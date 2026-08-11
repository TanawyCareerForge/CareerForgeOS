# PRD-500 Agents and SDK

**Version:** 0.1.0-alpha  
**Status:** Draft  
**Purpose:** Define product requirements for Kernel-mediated agents, SDK contracts, and reference examples.

## Responsibilities

- Define how plugin agents declare capabilities, permissions, inputs, outputs, and quality gates.
- Define SDK contract metadata for generated clients, adapters, and validation helpers.
- Ensure agents communicate through the Career Kernel instead of direct peer-to-peer channels.
- Provide provider-neutral examples that demonstrate truth-first agent and SDK integration.

## Dependencies

- RFC-100 Career Kernel
- RFC-200 Career Ontology
- RFC-300 Resume Intelligence
- RFC-400 ATS and Recruiter Intelligence
- ADR-0002 Kernel-Mediated Agents
- Quality gates standard
- Testing standard
- Schema registry

## Users

- Agent authors
- SDK maintainers
- Engine developers
- Enterprise integrators
- Governance reviewers

## Inputs

- Agent capability declarations
- Kernel workflow plans and approved task requests
- Schema registry references for inputs, outputs, and quality gates
- SDK language, transport, and runtime compatibility targets
- Permission, data access, and audit requirements

## Outputs

- Versioned agent manifests
- Versioned SDK contract descriptors
- Reference agent and SDK examples
- Validation tests for Kernel mediation, provider neutrality, and schema references

## Functional Requirements

- Every agent manifest must identify the agent, owner, supported capabilities, Kernel event contract, permissions, and quality gates.
- Agent manifests must not declare direct peer channels or unaudited agent-to-agent invocation paths.
- Every agent capability must identify input schema references, output schema references, required permissions, and required quality gates.
- SDK contracts must declare supported languages, transports, schema namespaces, compatibility policy, and validation entry points.
- SDK contracts must expose Kernel-mediated invocation semantics instead of bypassing Kernel approval.
- Examples must use non-personal placeholder data and must not fabricate user career facts.

## Non-Functional Requirements

- Agent and SDK schemas must remain provider-neutral and additive during `0.1.x` iterations.
- Permission declarations must be explicit enough for review, sandboxing, and audit trails.
- SDK contracts must be deterministic enough for compatibility tests and generated client validation.
- Examples must be minimal, auditable, and aligned with current schema capabilities.

## Validation Rules

- Reject agent manifests without schema version, agent ID, capabilities, Kernel event contract, permissions, quality gates, and audit metadata.
- Reject capabilities that omit input schemas, output schemas, required permissions, or quality gates.
- Reject any manifest that declares direct peer channels.
- Reject SDK contracts without supported languages, transports, schema namespaces, validation entry points, and compatibility policy.
- Reject schema text that names model providers or depends on provider-specific features.

## Examples

- A resume-review agent declares a `review_resume_artifact` capability with Resume and ATS schema references, but receives tasks only through the Kernel event contract.
- A TypeScript SDK contract declares Kernel request builders and schema validation helpers without embedding a provider-specific model client.

## Test Cases

- Verify all Agents schemas use `careerforge.agents.v0.1`.
- Verify all SDK schemas use `careerforge.sdk.v0.1`.
- Verify agent manifests require Kernel-mediated event contracts and do not allow peer channels.
- Verify SDK contracts require validation entry points and compatibility policy.
- Verify schema text remains provider-neutral.

## Success Metrics

- 100% of agent capabilities declare input/output schemas and quality gates.
- 100% of agent manifests route invocation through the Career Kernel.
- 100% of SDK contracts declare validation entry points and supported schema namespaces.
- 0 direct agent-to-agent channels accepted by validation.

## Revision History

| Version | Date | Notes |
| --- | --- | --- |
| 0.1.0-alpha | 2026-08-11 | Initial Sprint 5 Agents and SDK PRD. |
