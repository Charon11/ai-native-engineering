# Documentation Standards

**Document:** `standards/DOCUMENTATION-STANDARDS.md`  
**Version:** 1.0  
**Status:** Draft  
**Technology Stack:** Java / Quarkus / Vue 3  
**Scope:** Code, API, Architecture, Project and Operational Documentation

## 1. Purpose

This document defines documentation standards for software developed under the AI-Native Engineering methodology.

Documentation is an engineering deliverable. It must help developers, reviewers, operators, and AI agents understand the system, its behavior, its constraints, and its design decisions.

Documentation must remain consistent with the actual implementation.

## 2. Documentation Principles

### 2.1 Documentation as Part of Engineering

Documentation must be considered throughout the engineering lifecycle.

- Identify documentation needs during specification.
- Include documentation tasks in implementation plans.
- Update documentation alongside relevant code changes.
- Verify documentation during review and delivery.
- Avoid postponing required documentation until the end of a project.

### 2.2 Single Source of Truth

Each piece of information should have a clear authoritative location.

Examples:

- API contracts: OpenAPI specifications.
- Architectural decisions: ADR documents.
- Project setup: project README.
- Engineering process: methodology and workflow documents.
- Runtime configuration: version-controlled configuration and deployment documentation, excluding secrets.
- Implementation behavior: source code and tests.

Avoid duplicating information across documents without a clear reason.

When duplication is necessary, identify the authoritative source and keep references consistent.

### 2.3 Accuracy and Maintainability

Documentation must describe the current system, not an outdated intended design.

- Remove obsolete instructions.
- Update examples when behavior changes.
- Verify commands before documenting them.
- Avoid unsupported assumptions.
- Identify known limitations.
- Keep documentation concise and actionable.

### 2.4 Audience and Purpose

Documentation must identify its intended audience.

Typical audiences include:

- Developers.
- Technical leads and architects.
- Test engineers.
- Operators and support teams.
- Security reviewers.
- AI engineering agents.

Write at the appropriate level of detail for the intended audience.

### 2.5 Documentation as Verifiable Evidence

Where possible, documentation should be supported by verifiable sources:

- Automated tests.
- OpenAPI specifications.
- Configuration files.
- Architecture decision records.
- Build and deployment pipelines.
- Executable examples.

Do not claim that a process, feature, or configuration works without appropriate evidence.

## 3. Documentation Structure

The following structure is recommended for projects using this methodology:

```text
project/
├── README.md
├── docs/
│   ├── architecture/
│   │   ├── overview.md
│   │   ├── diagrams/
│   │   └── decisions/
│   ├── development/
│   │   ├── setup.md
│   │   └── conventions.md
│   ├── operations/
│   │   ├── deployment.md
│   │   ├── configuration.md
│   │   └── troubleshooting.md
│   └── security/
│       └── security-overview.md
├── backend/
└── frontend/
```

This structure is a recommendation, not a mandatory repository layout.

Projects may adapt it according to their architecture and complexity.

## 4. Project README

Every project must have a README that provides a useful entry point.

The README should include, where applicable:

- Project purpose.
- Main capabilities.
- High-level architecture.
- Technology stack.
- Prerequisites.
- Local development setup.
- Build and test commands.
- Configuration requirements.
- Links to detailed documentation.
- Known limitations or important warnings.

The README must not become a copy of the complete technical documentation.

It should help a new contributor understand the project and get started.

## 5. Architecture Documentation

### 5.1 Architecture Overview

Projects should document their architecture at a level appropriate to their complexity.

The overview should describe:

- Main components.
- Component responsibilities.
- Communication between components.
- External dependencies.
- Data flows.
- Important trust boundaries.
- Deployment boundaries where relevant.

Architecture documentation must reflect the actual implementation.

### 5.2 Diagrams

Diagrams should be used when they improve understanding.

Recommended diagram types include:

- System context diagrams.
- Container and component diagrams.
- Sequence diagrams.
- Data flow diagrams.
- Deployment diagrams.
- Entity relationship diagrams.

Use text-based diagrams such as Mermaid when they are practical to maintain in version control.

Diagrams must:

- Have a clear purpose.
- Use consistent terminology.
- Identify important boundaries.
- Remain synchronized with the implementation.
- Avoid unnecessary detail.

### 5.3 Architecture Decision Records

Significant technical decisions must be documented as ADRs.

An ADR should include:

- Identifier.
- Title.
- Date.
- Status.
- Context.
- Decision.
- Alternatives considered.
- Consequences.
- Relevant references.

Recommended statuses:

- PROPOSED
- ACCEPTED
- REJECTED
- SUPERSEDED
- DEPRECATED

Example naming convention:

`ADR-001-use-openid-connect.md`

ADRs should document decisions, not implementation tasks.

Once accepted, an ADR should not be silently rewritten to change the historical decision. A new ADR should supersede it when necessary.

### 5.4 When an ADR Is Required

An ADR is recommended for decisions that have significant or long-term impact, including:

- Architectural patterns.
- Framework or major technology choices.
- Authentication and authorization architecture.
- Data persistence strategy.
- API versioning strategy.
- Integration patterns.
- Distributed system design.
- Significant infrastructure choices.
- Major security or performance trade-offs.

Minor implementation choices do not require an ADR.

## 6. Backend Documentation — Java and Quarkus

### 6.1 Code Documentation

Code should primarily communicate intent through meaningful names, structure, and simple design.

Comments should explain:

- Why a non-obvious decision exists.
- Important business or technical constraints.
- Non-trivial side effects.
- Complex algorithms.
- Security-sensitive behavior.
- Workarounds and known limitations.

Avoid comments that simply repeat the code.

### 6.2 JavaDoc

JavaDoc should be used where it adds value, particularly for:

- Public APIs.
- Reusable libraries.
- Complex public interfaces.
- Non-obvious contracts.
- Important extension points.

JavaDoc should explain:

- Purpose.
- Expected behavior.
- Parameters and constraints.
- Return values.
- Relevant exceptions.
- Important side effects.

Avoid generating verbose documentation for every private method when the code is already clear.

### 6.3 Quarkus Configuration

Document relevant application configuration.

For important configuration properties, identify:

- Property name.
- Purpose.
- Whether it is mandatory.
- Default behavior, if any.
- Environment-specific considerations.
- Whether it contains sensitive information.

Never document actual secret values.

Quarkus configuration examples should be consistent with the project's configuration conventions.

### 6.4 REST API Documentation

REST APIs should be documented through OpenAPI when appropriate.

The API contract should describe:

- Endpoints and HTTP methods.
- Request parameters.
- Request and response schemas.
- Authentication requirements.
- Authorization expectations where relevant.
- HTTP status codes.
- Error response formats.
- Pagination and filtering behavior.
- Important constraints and examples.

OpenAPI documentation must reflect the actual API behavior.

Generated API documentation should be reviewed when API contracts change.

### 6.5 Business Rules

Important business rules should be documented at the appropriate level.

Prefer:

- Explicit specification requirements.
- Meaningful domain model names.
- Focused documentation near complex behavior.
- Tests that demonstrate expected behavior.

Avoid maintaining separate descriptions of business rules that can easily become inconsistent with implementation and tests.

## 7. Frontend Documentation — Vue 3

### 7.1 Component Documentation

Vue components should be understandable through their public interface.

For reusable or complex components, document:

- Purpose.
- Props.
- Events.
- Slots.
- Important state behavior.
- Dependencies.
- Accessibility expectations.
- Usage examples where useful.

Avoid documenting trivial internal components unnecessarily.

### 7.2 Composables

Reusable composables should document:

- Their purpose.
- Inputs and parameters.
- Returned values.
- Reactive behavior.
- Side effects.
- Lifecycle assumptions.
- Error handling.

Composables should expose clear and predictable contracts.

### 7.3 Frontend Architecture

Document important frontend architecture decisions, such as:

- Application structure.
- Routing strategy.
- State management.
- API communication.
- Authentication integration.
- Error handling.
- Shared component conventions.
- Design system integration.

Documentation should reflect the actual Vue 3 application structure.

### 7.4 User-Facing Documentation

When a feature changes user-visible behavior, update relevant user documentation where such documentation exists.

This may include:

- Usage instructions.
- Configuration guides.
- Help content.
- Release notes.
- Known limitations.

## 8. Configuration and Operational Documentation

Operational documentation must allow authorized contributors to understand and operate the application.

Where applicable, document:

- Required runtime configuration.
- Environment variables and their purpose.
- External service dependencies.
- Database requirements.
- Deployment prerequisites.
- Health and readiness endpoints.
- Logging and monitoring expectations.
- Backup and recovery considerations.
- Troubleshooting procedures.
- Operational limitations.

Never include credentials, tokens, private keys, or sensitive infrastructure details.

Commands must be verified against the actual project and deployment environment.

## 9. Development Documentation

Development documentation should help contributors work consistently.

It may include:

- Local setup.
- Build commands.
- Test commands.
- Debugging instructions.
- Coding conventions.
- Branching and contribution rules.
- Dependency management.
- Local service requirements.
- Development environment constraints.

Commands should be copyable and executable whenever possible.

If a command depends on an environment or profile, document that dependency explicitly.

## 10. Documentation and Testing

Documentation must be verified as part of engineering verification.

Depending on the change, verification may include:

- Markdown formatting and linting.
- Link validation.
- OpenAPI validation.
- Code example compilation or execution.
- Diagram consistency.
- Configuration example validation.
- Review against actual implementation.
- Verification that documented commands work.

Documentation tests should be automated where practical.

A passing documentation lint check does not prove that the documented behavior is correct.

## 11. AI-Generated Documentation

AI agents may generate and update documentation, but must follow strict accuracy rules.

Agents must:

- Use the actual source code and project configuration as evidence.
- Distinguish implemented behavior from intended behavior.
- Avoid inventing endpoints, commands, configuration properties, or dependencies.
- Avoid inventing successful test or deployment results.
- Preserve the history of accepted architectural decisions.
- Update all affected references when moving or renaming documents.
- Use consistent terminology.
- Identify assumptions and unresolved questions.
- Avoid copying secrets or sensitive data into documentation.

When implementation evidence is incomplete, the agent must mark the relevant information as unknown or request clarification.

Agents must not silently change approved architecture decisions through documentation edits.

## 12. Documentation Definition of Done

A change requiring documentation is considered complete when:

- Relevant documentation needs have been identified.
- Required documents have been created or updated.
- Documentation reflects the implemented behavior.
- API contracts are synchronized where applicable.
- Significant technical decisions are recorded.
- Examples and commands have been verified where practical.
- Links and references are valid.
- No secrets or sensitive information have been exposed.
- Documentation verification has been performed.
- Required human review has been obtained.

Documentation that is not applicable to a change does not need to be created artificially.

## 13. Documentation Lifecycle

Documentation must follow the same general lifecycle as other engineering artifacts.

Recommended statuses:

- DRAFT: being prepared.
- IN_REVIEW: awaiting review.
- APPROVED: accepted as authoritative.
- SUPERSEDED: replaced by a newer document or decision.
- DEPRECATED: no longer recommended but retained for historical reference.

Documents should include an owner or responsible team when their maintenance is important.

Documentation must be reviewed when relevant changes affect its accuracy.

## 14. Related Documents

- `../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md`
- `../contracts/PHASE-CONTRACTS.md`
- `../operating-model/AGENT-OPERATING-MODEL.md`
- `../workflows/ENGINEERING-LIFECYCLE.md`
- `CODE-QUALITY-STANDARDS.md`
- `TESTING-STANDARDS.md`
- `SECURITY-STANDARDS.md`

## 15. Evolution

Documentation standards must evolve with project complexity, architecture, development practices, and operational needs.

The objective is not to maximize the volume of documentation.

The objective is to maintain accurate, useful, discoverable, and verifiable engineering knowledge.