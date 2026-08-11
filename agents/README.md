# Agents

**Version:** 0.1.0-alpha  
**Status:** Sprint 5 Draft  
**Purpose:** Define the home for CareerForge plugin agent manifests and Kernel-mediated agent protocol examples.

## Responsibilities

- Host provider-neutral agent manifest specifications and examples.
- Require all agent invocation to flow through the Career Kernel.
- Document capability, permission, quality gate, and audit expectations for plugin agents.

## Dependencies

- ADR-0002 Kernel-Mediated Agents
- RFC-500 Agents and SDK
- Agent manifest schema

## Validation Rules

- Agent manifests must use `careerforge.agents.v0.1`.
- Agent manifests must not declare direct peer channels.
- Agent capabilities must identify input schemas, output schemas, permissions, and quality gates.

## Examples

- See `examples/agents/resume-review-agent.manifest.json` for a Kernel-mediated resume review agent manifest.
