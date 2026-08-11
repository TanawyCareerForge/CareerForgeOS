import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
AGENTS_SCHEMA_DIR = ROOT / "schemas" / "agents"
SDK_SCHEMA_DIR = ROOT / "schemas" / "sdk"


def load_schema(path: Path) -> dict:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def test_agents_schemas_are_valid_json():
    schema_paths = sorted(AGENTS_SCHEMA_DIR.glob("*.schema.json"))
    assert schema_paths, "expected Agents schemas"
    for schema_path in schema_paths:
        schema = load_schema(schema_path)
        assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
        assert schema["$id"].startswith("https://careerforge.dev/schemas/agents/")


def test_sdk_schemas_are_valid_json():
    schema_paths = sorted(SDK_SCHEMA_DIR.glob("*.schema.json"))
    assert schema_paths, "expected SDK schemas"
    for schema_path in schema_paths:
        schema = load_schema(schema_path)
        assert schema["$schema"] == "https://json-schema.org/draft/2020-12/schema"
        assert schema["$id"].startswith("https://careerforge.dev/schemas/sdk/")


def test_agents_and_sdk_schemas_use_provider_neutral_versions():
    expected_versions = {
        AGENTS_SCHEMA_DIR: "careerforge.agents.v0.1",
        SDK_SCHEMA_DIR: "careerforge.sdk.v0.1",
    }
    for schema_dir, expected_version in expected_versions.items():
        for schema_path in schema_dir.glob("*.schema.json"):
            schema = load_schema(schema_path)
            assert schema["properties"]["schema_version"]["const"] == expected_version
            serialized = json.dumps(schema).lower()
            for provider_name in ("openai", "anthropic", "gemini", "claude", "llama"):
                assert provider_name not in serialized


def test_agent_manifest_requires_kernel_mediation_and_no_peer_channels():
    schema = load_schema(AGENTS_SCHEMA_DIR / "agent-manifest.schema.json")
    required = set(schema["required"])
    assert {"capabilities", "kernel_event_contract", "permissions", "quality_gates", "audit"}.issubset(required)
    assert schema["properties"]["kernel_event_contract"]["properties"]["requires_kernel_approval"]["const"] is True
    assert schema["not"]["required"] == ["peer_channels"]
    capability_required = set(schema["$defs"]["capability"]["required"])
    assert {"input_schema_refs", "output_schema_refs", "required_permissions", "required_quality_gates"}.issubset(capability_required)


def test_sdk_contract_requires_validation_and_compatibility_controls():
    schema = load_schema(SDK_SCHEMA_DIR / "sdk-contract.schema.json")
    required = set(schema["required"])
    assert {"supported_languages", "transports", "schema_namespaces", "validation_entry_points", "kernel_invocation", "compatibility_policy"}.issubset(required)
    assert schema["properties"]["kernel_invocation"]["properties"]["uses_kernel_requests"]["const"] is True
    assert schema["properties"]["kernel_invocation"]["properties"]["requires_approved_outputs"]["const"] is True
    assert schema["properties"]["compatibility_policy"]["properties"]["additive_changes_only"]["const"] is True
