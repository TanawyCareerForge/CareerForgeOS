# RFC-400 ATS and Recruiter Intelligence

**Version:** 0.1.0-alpha  
**Status:** Draft  
**Purpose:** Define the ATS and Recruiter Intelligence specification framework for explainable scoring and quality gates.

## Responsibilities

- Standardize ATS scorecards, recruiter scorecards, quality gate results, findings, evidence references, and JSON Schema references.
- Connect resume review findings to Career Ontology facts, Resume Intelligence artifacts, and Kernel approval workflows.
- Support human-first, truth-first optimization for machine parsing and recruiter review.

## Dependencies

- RFC-100 Career Kernel
- RFC-200 Career Ontology
- RFC-300 Resume Intelligence
- Documentation standard
- Quality gates standard
- Schema registry

## Inputs

- Kernel workflow plans
- Resume draft sections and recommendations
- Career ontology entities and relationships
- Target role and job description context
- User constraints and review policies

## Outputs

- ATS scorecard schema objects
- Recruiter scorecard schema objects
- Quality gate result schema objects
- Explainable findings and remediation guidance

## Validation Rules

- Every scorecard must identify reviewed artifacts, scoring dimensions, findings, and summary.
- Every finding must include severity, category, rationale, evidence references, and remediation guidance.
- Quality gate approval requires no unresolved blocking findings.
- Remediation guidance must not change fact state or invent missing user evidence.

## Examples

- If a resume uses a complex table layout, ATS Intelligence can produce a parseability warning and recommend a simpler structure.
- If a target role requires a skill absent from verified ontology facts, Recruiter Intelligence should flag a relevance gap and route it to a user question.

## Test Cases

- Verify scorecard objects include artifact references, scoring dimensions, findings, and summary fields.
- Verify quality gate results include gate status, reviewed scorecards, blocking findings, and explanation metadata.

## Compatibility

ATS and recruiter schemas are versioned and should prefer additive changes during the `0.1.x` line.

## Security Considerations

Scorecards may reference personal career artifacts. Implementations must minimize sensitive data exposure and retain provenance controls.

## Explainability Considerations

Every score, finding, and gate status must provide a trace from reviewed artifact to rationale, evidence, and remediation guidance.

## Revision History

| Version | Date | Notes |
| --- | --- | --- |
| 0.1.0-alpha | 2026-08-09 | Initial Sprint 4 ATS and Recruiter Intelligence RFC draft. |
