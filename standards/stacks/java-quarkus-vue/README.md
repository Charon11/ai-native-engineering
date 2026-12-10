# Stack Profile — Java / Quarkus, Vue 3

**Status:** Draft  
**Role:** Reference stack profile

This profile defines the technology-specific conventions of the reference stack. It extends the technology-independent standards in [`standards/`](../../README.md) and the skills' generic instructions.

A project using this stack adopts this profile. A project using another stack defines an equivalent profile with the same structure.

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

## Profile Contents

| Document | Extends |
|---|---|
| [`CODE-QUALITY-STANDARDS.md`](CODE-QUALITY-STANDARDS.md) | [`../../CODE-QUALITY-STANDARDS.md`](../../CODE-QUALITY-STANDARDS.md) |
| [`TESTING-STANDARDS.md`](TESTING-STANDARDS.md) | [`../../TESTING-STANDARDS.md`](../../TESTING-STANDARDS.md) |
| [`SECURITY-STANDARDS.md`](SECURITY-STANDARDS.md) | [`../../SECURITY-STANDARDS.md`](../../SECURITY-STANDARDS.md) |
| [`DOCUMENTATION-STANDARDS.md`](DOCUMENTATION-STANDARDS.md) | [`../../DOCUMENTATION-STANDARDS.md`](../../DOCUMENTATION-STANDARDS.md) |

Stack-specific skill guidance is in `skills/<skill>/references/java-quarkus-vue.md`.
