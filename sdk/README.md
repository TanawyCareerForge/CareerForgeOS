# SDK

**Version:** 0.1.0-alpha  
**Status:** Sprint 5 Draft  
**Purpose:** Define the home for CareerForge SDK contracts, generated clients, and validation helper specifications.

## Responsibilities

- Host provider-neutral SDK contract descriptors and examples.
- Preserve Kernel-mediated invocation semantics for all generated clients.
- Document language, transport, schema namespace, validation, and compatibility requirements.

## Dependencies

- RFC-500 Agents and SDK
- SDK contract schema
- Career Kernel schemas

## Validation Rules

- SDK contracts must use `careerforge.sdk.v0.1`.
- SDK contracts must declare validation entry points and compatibility policy.
- SDK helpers must submit work through Kernel request and approved-output contracts.

## Examples

- See `examples/sdk/typescript-sdk.contract.json` for a TypeScript SDK contract descriptor.
