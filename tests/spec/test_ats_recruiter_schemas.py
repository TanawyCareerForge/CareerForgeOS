import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCHEMA_DIR = ROOT / "schemas" / "ats-recruiter"


def load_schema(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def test_ats_recruiter_schemas_are_valid_json():
    schema_paths = sorted(SCHEMA_DIR.glob("*.schema.json"))
    assert schema_paths, "expected ATS and Recruiter schemas"
    for schema_path in schema_paths:
        schema = load_schema(schema_path)
        assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
        assert schema["$id"].startswith("https://careerforge.dev/schemas/ats-recruiter/")


def test_ats_recruiter_schemas_use_provider_neutral_version():
    for schema_path in SCHEMA_DIR.glob("*.schema.json"):
        schema = load_schema(schema_path)
        assert schema["properties"]["schema_version"]["const"] == "careerforge.ats_recruiter.v0.1"
        serialized = json.dumps(schema).lower()
        for provider_name in ("openai", "anthropic", "gemini", "claude", "llama"):
            assert provider_name not in serialized


def test_scorecards_require_dimensions_findings_and_summary():
    schema = load_schema(SCHEMA_DIR / "scorecard.schema.json")
    required = set(schema["required"])
    assert {"reviewed_artifact_ids", "dimensions", "findings", "summary"}.issubset(required)
    finding_required = set(schema["$defs"]["finding"]["required"])
    assert {"severity", "category", "rationale", "evidence_refs", "remediation"}.issubset(finding_required)
    assert schema["$defs"]["finding"]["properties"]["evidence_refs"]["minItems"] == 1


def test_quality_gate_results_include_blocking_controls():
    schema = load_schema(SCHEMA_DIR / "quality-gate-result.schema.json")
    required = set(schema["required"])
    assert {"status", "reviewed_scorecard_ids", "reviewed_artifact_ids", "blocking_finding_ids", "explanation"}.issubset(required)
    blocking_rule = schema["allOf"][0]
    assert blocking_rule["if"]["properties"]["status"]["const"] == "block"
    assert blocking_rule["then"]["properties"]["blocking_finding_ids"]["minItems"] == 1
