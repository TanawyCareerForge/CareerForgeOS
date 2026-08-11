# RFC-500 Agents and SDK

**Version:** 0.1.0-alpha  
**Status:** Draft  
**Purpose:** Define the Agents and SDK specification framework for Kernel-mediated extensions and developer integration contracts.

## Responsibilities

- Standardize agent manifests, capability declarations, permission scopes, Kernel event contracts, and audit metadata.
- Standardize SDK contract descriptors for languages, transports, schema namespaces, validation entry points, and compatibility policy.
- Connect agents and SDKs to Kernel workflows, ontology facts, resume artifacts, and ATS/recruiter quality gates.
- Preserve provider-neutral, truth-first, explainable extension points.

## Dependencies

- RFC-100 Career Kernel
- RFC-200 Career Ontology
- RFC-300 Resume Intelligence
- RFC-400 ATS and Recruiter Intelligence
- ADR-0002 Kernel-Mediated Agents
- Documentation standard
- Quality gates standard
- Schema registry

## Inputs

- Kernel task requests and workflow plans
- Agent capability declarations
- Permission and data-scope requirements
- JSON Schema references for extension inputs and outputs
- SDK language and transport support targets

## Outputs

- Agent manifest schema objects
- SDK contract schema objects
- Reference examples for agent manifests and SDK descriptors
- Validation tests for provider neutrality and Kernel mediation

## Validation Rules

- Agent manifests must declare Kernel event contracts and must not declare peer-to-peer channels.
- Agent capabilities must declare input schemas, output schemas, permissions, and quality gates.
- SDK contracts must declare validation entry points and compatibility policy before publication.
- Agent and SDK schemas must use provider-neutral identifiers and avoid vendor-specific runtime requirements.

## Examples

- A career coaching agent can request ontology summaries through Kernel tasks, emit recommendations back to the Kernel, and rely on quality gates before user-visible output.
- A Python SDK contract can expose schema validators and Kernel request builders while leaving model choice to the host application.

## Test Cases

- Verify agent manifest objects include identity, capabilities, permissions, Kernel event contract, quality gates, and audit metadata.
- Verify SDK contract objects include language support, transports, schema namespaces, validation entry points, and compatibility policy.
- Verify direct peer-channel fields are not accepted in agent manifests.

## Compatibility

Agents and SDK schemas are versioned and should prefer additive changes during the `0.1.x` line.

## Security Considerations

Agent manifests may request access to sensitive career artifacts. Implementations must enforce least-privilege permissions, Kernel-mediated invocation, audit trails, and data minimization.

## Explainability Considerations

Every agent capability and SDK helper must preserve schema references, rationale paths, and quality gate requirements so outputs remain reviewable by the Career Kernel.

## Revision History

| Version | Date | Notes |
| --- | --- | --- |
| 0.1.0-alpha | 2026-08-11 | Initial Sprint 5 Agents and SDK RFC draft. |
