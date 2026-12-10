# Engineering Standards

This directory contains the engineering standards applied to software developed under the AI-Native Engineering methodology.

These standards define concrete quality expectations for implementation, verification, security, documentation, and review.

## Available Standards

| Document | Scope | Status |
|---|---|---|
| [Code Quality Standards](CODE-QUALITY-STANDARDS.md) | Java, Quarkus, Vue 3, architecture and maintainability | Draft |
| [Testing Standards](TESTING-STANDARDS.md) | Testing strategy, test levels, coverage and verification | Draft |
| [Security Standards](SECURITY-STANDARDS.md) | Application security, dependencies, secrets and vulnerabilities | Draft |
| [Documentation Standards](DOCUMENTATION-STANDARDS.md) | Code, API, architecture and operational documentation | Draft |

## Technology Stack

The current reference stack is:

| Area | Technology |
|---|---|
| Backend | Java / Quarkus |
| Frontend | Vue 3 |
| Frontend language | TypeScript recommended |
| Backend API | REST / OpenAPI where applicable |
| Dependency injection | CDI |
| Validation | Jakarta Bean Validation |

Exact versions and additional technology choices are defined by the application project.

## Testing Tooling

| Scope | Recommended tooling |
|---|---|
| Backend unit tests | JUnit 5 |
| Backend assertions | AssertJ, where adopted |
| Backend mocking | Mockito, where justified |
| Quarkus integration tests | Quarkus Test |
| REST API tests | REST Assured |
| Infrastructure dependencies | Testcontainers, where appropriate |
| Frontend unit and component tests | Vitest |
| Vue component testing | Vue Test Utils |
| End-to-end tests | Playwright |
| API contract | OpenAPI, where applicable |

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
- JavaDoc and Vue component documentation where useful.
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