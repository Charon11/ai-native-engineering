# Engineering Standards

This directory contains the engineering standards applied to software developed under the AI-Native Engineering methodology.

These standards define concrete quality expectations for implementation, verification, security, documentation, and review.

## Available Standards

| Document | Scope | Status |
|---|---|---|
| [Code Quality Standards](CODE-QUALITY-STANDARDS.md) | Architecture, maintainability and code conventions | Draft |
| [Testing Standards](TESTING-STANDARDS.md) | Testing strategy, test levels, coverage and verification | Draft |
| [Security Standards](SECURITY-STANDARDS.md) | Application security, dependencies, secrets and vulnerabilities | Draft |
| [Documentation Standards](DOCUMENTATION-STANDARDS.md) | Code, API, architecture and operational documentation | Draft |

## Stack Profiles

The standards in this directory are technology-independent.

Technology-specific conventions are grouped in stack profiles under `stacks/`. A project adopts one profile, or defines its own, as part of methodology adoption.

| Profile | Stack | Status |
|---|---|---|
| [`stacks/java-quarkus-vue/`](stacks/java-quarkus-vue/README.md) | Java / Quarkus backend, Vue 3 frontend (reference stack) | Draft |

A stack profile extends the generic standards. It may add stricter rules but must not weaken them.

## Security Practices

Security must be considered throughout the engineering lifecycle.

Relevant practices include:

- Authentication and authorization.
- Input validation and output encoding.
- Secure API design.
- Secrets and configuration management.
- Dependency and supply chain security.
- Automated security testing.
- Vulnerability management.
- Security review of sensitive changes.

## Documentation Practices

Documentation must remain accurate, useful, and synchronized with implementation.

Relevant practices include:

- Project README and development guides.
- Architecture documentation and diagrams.
- Architecture Decision Records (ADRs).
- OpenAPI contracts.
- Code-level and component documentation where useful.
- Configuration and operational documentation.
- Documentation verification.

## Usage

Engineering agents and human contributors must:

1. Review the applicable standards before implementation.
2. Respect the existing project's conventions.
3. Apply the standards proportionally to the scope and risk.
4. Identify and document deviations.
5. Use the standards during implementation and code review.
6. Verify compliance through appropriate checks and evidence.

## Governance

These standards complement, but do not replace:

- The core methodology.
- The Phase Contracts.
- The Agent Operating Model.
- The engineering workflows.

Technology-specific standards must remain consistent with the general principles of AI-Native Engineering.

The standards directory may contain both technology-independent and technology-specific documents.