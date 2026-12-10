# Code Quality Standards

**Document:** `standards/CODE-QUALITY-STANDARDS.md`  
**Version:** 1.0  
**Status:** Draft  
**Technology Stack:** Technology-independent (reference stack profile: [`stacks/java-quarkus-vue/`](stacks/java-quarkus-vue/))  
**Scope:** Backend and Frontend Engineering

## 1. Purpose

This document defines the code quality standards for software developed using the AI-Native Engineering methodology.

It establishes common engineering expectations for:

- Backend development.
- Frontend development.
- Integration between backend and frontend components.

Technology-specific conventions are defined in stack profiles under `stacks/`.

These standards provide objective guidance for implementation, code review, and AI-assisted development.

They complement the methodology, phase contracts, workflows, and testing standards.

## 2. General Principles

All code must follow these principles:

### 2.1 Readability

Code must be understandable by another engineer without requiring extensive explanations.

- Prefer explicit and descriptive names.
- Avoid unnecessary complexity.
- Keep methods, components, and classes focused.
- Avoid deeply nested conditions.
- Prefer straightforward solutions over clever abstractions.
- Use comments to explain intent or non-obvious decisions, not to repeat the code.

### 2.2 Maintainability

Code must be designed to support future changes.

- Follow established project architecture.
- Keep responsibilities clearly separated.
- Avoid unnecessary coupling.
- Avoid duplication when a meaningful reusable abstraction exists.
- Do not introduce abstractions without a clear benefit.
- Prefer composition over inheritance where appropriate.

### 2.3 Consistency

- Follow existing project conventions.
- Use consistent naming and formatting.
- Use established framework patterns.
- Avoid introducing competing approaches for the same problem.
- Apply automated formatting and static analysis where configured.

### 2.4 Simplicity

- Implement only what is required by the approved specification.
- Avoid speculative features and premature optimization.
- Do not introduce dependencies without justification.
- Avoid unnecessary layers, interfaces, wrappers, and abstractions.
- Prefer framework-native capabilities when they provide a suitable solution.

### 2.5 Explicitness

- Make important behavior visible in the code.
- Handle errors explicitly.
- Avoid hidden side effects.
- Avoid implicit dependencies.
- Make configuration and environmental assumptions clear.

## 3. Technology-Specific Standards

This document defines technology-independent expectations. Stack-specific conventions are defined in stack profiles under `stacks/`.

For the reference stack (Java / Quarkus, Vue 3), see [`stacks/java-quarkus-vue/CODE-QUALITY-STANDARDS.md`](stacks/java-quarkus-vue/CODE-QUALITY-STANDARDS.md).

A project using another stack must adopt or define an equivalent profile.

## 4. Backend and Frontend Integration

The backend and frontend must maintain a clear and explicit contract.

### 4.1 API Contract

- API request and response structures must be documented.
- Changes to API contracts must be considered for backward compatibility.
- Error responses must follow a consistent format.
- Date, time, numeric, and enum representations must be explicit.
- Nullable and optional fields must have defined semantics.

OpenAPI may be used as the API contract source where appropriate.

### 4.2 Responsibility Boundaries

- Business rules must be enforced by the backend.
- The frontend may provide validation for usability.
- Authorization decisions must be enforced by the backend.
- The frontend must not duplicate authoritative business logic.
- The frontend should focus on presentation, interaction, and user experience.

### 4.3 Contract Evolution

API changes must be evaluated for their impact on frontend consumers.

Breaking changes require an explicit compatibility and migration strategy.

Generated API clients or shared contract artefacts may be introduced when justified by the project architecture.

## 5. Dependencies and Third-Party Libraries

- Prefer established and maintained dependencies.
- Avoid adding dependencies for trivial functionality.
- Evaluate security, licensing, maintenance, and compatibility.
- Use compatible and reproducible dependency versions.
- Avoid unnecessary overlapping libraries.
- Remove unused dependencies when within the approved scope.

Dependency upgrades must be deliberate and verified.

## 6. AI-Assisted Implementation Rules

AI agents implementing code under this methodology must:

1. Inspect the existing project structure and conventions before modifying code.
2. Respect the project's configured language, framework, and tooling versions.
3. Reuse existing patterns when they remain appropriate.
4. Avoid introducing new architectural patterns without justification.
5. Avoid unrelated refactoring.
6. Avoid unnecessary dependency changes.
7. Preserve existing behavior outside the approved scope.
8. Add or update tests according to the testing standards.
9. Execute applicable formatting, compilation, linting, and quality checks.
10. Report checks that were not executed.
11. Document relevant deviations and technical decisions.
12. Escalate when a requested change conflicts with established architecture or standards.

An agent must not claim that code is compliant merely because it follows its own generated implementation.

Compliance must be evaluated against the actual project and its applicable standards.

## 7. Code Review Expectations

A code review should evaluate:

- Correctness against the specification.
- Readability and maintainability.
- Architectural consistency.
- Appropriate framework usage.
- Error and edge-case handling.
- Security implications.
- Performance implications where relevant.
- Testability.
- Unnecessary complexity.
- Scope compliance.

Review feedback should identify concrete issues and their impact.

Style preferences that do not materially affect quality should not create unnecessary rework.

## 8. Definition of Code Quality

Code quality is considered acceptable when:

- The implementation follows the approved design and specification.
- Responsibilities are clear.
- Project conventions are respected.
- No unjustified complexity or dependency has been introduced.
- Error handling is appropriate.
- Relevant security and performance concerns have been considered.
- Code is formatted and passes configured static checks.
- Relevant tests have been added or updated.
- Known deviations are documented.

Passing automated checks alone does not guarantee acceptable code quality.

## 9. Related Documents

- `../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md`
- `../contracts/PHASE-CONTRACTS.md`
- `../operating-model/AGENT-OPERATING-MODEL.md`
- `../workflows/ENGINEERING-LIFECYCLE.md`
- `../workflows/FEATURE-WORKFLOW.md`
- `../workflows/CHANGE-WORKFLOW.md`
- `../workflows/BUG-FIX-WORKFLOW.md`
- `../workflows/TECHNICAL-INITIATIVE-WORKFLOW.md`
- `TESTING-STANDARDS.md`
- `SECURITY-STANDARDS.md`
- `DOCUMENTATION-STANDARDS.md`

## 10. Evolution

These standards are expected to evolve with the application architecture and engineering practices.

Technology-specific changes must be evaluated against the actual project stack.

The methodology remains independent of specific frameworks and tools, while stack profiles under `stacks/` define the technical conventions of each adopted stack.