# PRD-400 ATS and Recruiter Intelligence

**Version:** 0.1.0-alpha  
**Status:** Draft  
**Purpose:** Define product requirements for ATS and Recruiter Intelligence quality gates and scoring specifications.

## Responsibilities

- Evaluate resume artifacts for ATS readability, keyword alignment, recruiter clarity, and truth-preserving relevance.
- Separate machine-readability signals from human recruiter review signals.
- Preserve source references, explanations, and fact-state constraints for every score and finding.
- Produce provider-neutral quality gate results that can be reviewed by the Career Kernel before approval.

## Dependencies

- RFC-100 Career Kernel
- RFC-200 Career Ontology
- RFC-300 Resume Intelligence
- RFC-400 ATS and Recruiter Intelligence
- Quality gates standard
- Testing standard
- Schema registry

## Users

- End users
- Resume engine authors
- ATS intelligence engine authors
- Recruiter intelligence engine authors
- Enterprise integrators

## Inputs

- Resume draft sections and recommendations
- Target role, job description, and user constraints
- Verified ontology entities and relationship references
- Kernel workflow plan and quality gate requirements
- Formatting, parsing, and recruiter review policies

## Outputs

- ATS scorecards with parseability, keyword, structure, and compliance findings
- Recruiter scorecards with clarity, relevance, impact, seniority fit, and risk findings
- Quality gate results for approval, warning, or blocking decisions
- Explainable remediation recommendations that do not introduce fabricated facts

## Functional Requirements

- The ATS and Recruiter Intelligence engines must evaluate resume artifacts without changing source facts.
- ATS scoring must distinguish parseability, structure, keyword alignment, and required-field coverage.
- Recruiter scoring must distinguish clarity, relevance, impact, chronology, seniority fit, and credibility risk.
- Every finding must include severity, rationale, evidence references, and a remediation path.
- Blocking findings must identify whether user confirmation, ontology evidence, or resume restructuring is required.
- Scores must be explainable and must not depend on a model provider or vendor-specific ATS behavior.

## Non-Functional Requirements

- Scorecards must remain provider-neutral and compatible with Kernel quality gate workflows.
- Scores must be deterministic enough for audit, regression testing, and release comparison.
- Scoring schemas must support additive evolution during `0.1.x` iterations.
- Sensitive personal data must not be exposed in findings unless required for the reviewed artifact.

## Validation Rules

- Reject scorecards without schema version, scorecard ID, artifact references, scoring dimensions, findings, and summary.
- Reject findings that omit severity, category, rationale, evidence references, and remediation guidance.
- Reject quality gate results that approve artifacts with unresolved blocking truthfulness or provenance findings.
- Reject any recommendation that fabricates credentials, employers, dates, metrics, or responsibilities.

## Examples

- An ATS scorecard can warn that a section heading may reduce parseability while preserving the original verified work-experience facts.
- A recruiter scorecard can flag weak impact language and request a metric as a gap question instead of inventing quantified results.

## Test Cases

- Verify ATS and recruiter schemas use `careerforge.ats_recruiter.v0.1`.
- Verify scorecards require scoring dimensions, findings, evidence references, and summary metadata.
- Verify quality gate results include status, blocking findings, reviewed artifact IDs, and explanation metadata.
- Verify schema text remains provider-neutral.

## Success Metrics

- 100% of blocking findings include remediation guidance.
- 100% of scorecards include explainable dimensions and evidence references.
- 0 fabricated facts introduced by ATS or recruiter remediation recommendations.

## Revision History

| Version | Date | Notes |
| --- | --- | --- |
| 0.1.0-alpha | 2026-08-09 | Initial Sprint 4 ATS and Recruiter Intelligence PRD. |
