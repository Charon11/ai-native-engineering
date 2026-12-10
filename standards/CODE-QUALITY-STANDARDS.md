# Code Quality Standards

**Document:** `standards/CODE-QUALITY-STANDARDS.md`  
**Version:** 1.0  
**Status:** Draft  
**Technology Stack:** Java / Quarkus / Vue 3  
**Scope:** Backend and Frontend Engineering

## 1. Purpose

This document defines the code quality standards for software developed using the AI-Native Engineering methodology.

It establishes common engineering expectations and technology-specific conventions for:

- Backend development with Java and Quarkus.
- Frontend development with Vue 3.
- Integration between backend and frontend components.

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

## 3. Backend Standards — Java and Quarkus

### 3.1 General Java Guidelines

Backend code must follow modern Java practices compatible with the project's configured Java version.

Standards:

- Use meaningful package, class, method, and variable names.
- Prefer immutable data structures and values where practical.
- Use `final` where it improves clarity and prevents unintended reassignment.
- Prefer constructor injection and explicit dependencies.
- Avoid unnecessary mutable state.
- Use Java records for suitable immutable data carriers.
- Use `Optional` primarily for return values representing possible absence, not as a general replacement for nullable fields or parameters.
- Avoid raw types and unchecked casts.
- Use streams when they improve readability, not simply to avoid loops.
- Avoid unnecessary inheritance and overly generic abstractions.
- Keep methods focused on a single responsibility.

The project must define its Java version and use it consistently across development, CI, and runtime environments.

### 3.2 Quarkus and CDI

Quarkus-native mechanisms should be preferred when appropriate.

- Use CDI for dependency injection.
- Prefer constructor injection for required dependencies.
- Use appropriate CDI scopes.
- Avoid unnecessary application-wide state.
- Keep business logic independent from transport and infrastructure concerns where practical.
- Avoid using dependency injection as a substitute for clear architecture.
- Avoid unnecessary bean indirection.

Example:

```java
@ApplicationScoped
public class CustomerService {

    private final CustomerRepository repository;

    public CustomerService(CustomerRepository repository) {
        this.repository = repository;
    }

    public Customer findById(Long id) {
        return repository.findById(id);
    }
}
```

The example is illustrative. Actual repository and return types must reflect the project's domain model and persistence strategy.

### 3.3 Layering and Responsibilities

The backend should maintain clear separation between responsibilities.

A typical organization may include:

| Layer | Responsibility |
|---|---|
| REST Resource | HTTP endpoints and request handling |
| Application Service | Application use cases and orchestration |
| Domain | Business rules and domain behavior |
| Repository | Persistence access |
| Infrastructure | External integrations and technical concerns |
| DTO | Data exchanged across application boundaries |

This organization is a guideline, not a mandatory number of layers.

Do not create empty or unnecessary layers simply to reproduce a predefined architecture.

Business rules must not be scattered across REST resources, persistence entities, and frontend components.

### 3.4 REST API Design

REST resources should:

- Expose explicit and consistent endpoints.
- Use appropriate HTTP methods and status codes.
- Validate incoming requests.
- Return stable API contracts.
- Avoid exposing persistence entities directly.
- Avoid leaking internal implementation details.
- Use consistent naming and error response structures.

Examples of expected behavior:

| Operation | Typical HTTP method |
|---|---|
| Retrieve a resource | GET |
| Create a resource | POST |
| Replace a resource | PUT |
| Partially update a resource | PATCH |
| Delete a resource | DELETE |

Use appropriate HTTP semantics rather than selecting methods based only on implementation convenience.

### 3.5 DTOs and Domain Models

- Use explicit request and response DTOs at API boundaries.
- Keep domain models independent from external API representations where practical.
- Avoid exposing internal persistence structures.
- Validate incoming DTOs using Jakarta Bean Validation where appropriate.
- Avoid unnecessary mapping layers for trivial structures.
- Keep mapping logic consistent and testable.

DTOs must not become containers for unrelated business logic.

### 3.6 Validation and Error Handling

- Validate inputs at application boundaries.
- Use Bean Validation annotations where appropriate.
- Enforce business invariants within the appropriate business layer.
- Do not rely exclusively on frontend validation.
- Handle expected errors explicitly.
- Avoid catching exceptions without a meaningful recovery or translation strategy.
- Do not silently ignore failures.
- Do not expose stack traces or sensitive internal information through API responses.

Use consistent exception handling and error response formats across the application.

### 3.7 Transactions and Persistence

- Use transaction boundaries appropriate to the business operation.
- Keep transactions as short as practical.
- Avoid performing slow external calls inside database transactions unless explicitly justified.
- Avoid mixing persistence concerns with transport-layer responsibilities.
- Use the persistence strategy selected by the project consistently.
- Avoid unnecessary database queries and N+1 access patterns.
- Make pagination explicit for potentially large result sets.

Quarkus transaction management should use the supported Jakarta Transactions mechanisms where applicable.

The choice between Hibernate ORM, Hibernate Reactive, Panache, or another persistence approach must be defined by the project architecture rather than introduced independently by an agent.

### 3.8 Configuration and Secrets

- Externalize environment-specific configuration.
- Use Quarkus configuration mechanisms.
- Do not hardcode secrets, credentials, tokens, or environment-specific endpoints.
- Do not commit secrets to source control.
- Use appropriate secret management mechanisms in deployment environments.
- Provide safe defaults where appropriate.
- Validate critical configuration during startup when possible.

Configuration changes must be documented when they affect deployment or operations.

### 3.9 Asynchronous Processing

- Use asynchronous execution only when there is a clear requirement.
- Prefer the execution model appropriate to the selected Quarkus stack.
- Avoid blocking event-loop threads.
- Do not introduce unmanaged threads.
- Handle failures and cancellation explicitly.
- Make concurrency assumptions clear.
- Avoid unnecessary reactive abstractions.

The use of imperative or reactive programming must remain consistent with the project's architecture and runtime model.

### 3.10 Logging and Observability

- Use structured logging where supported.
- Include useful contextual information.
- Avoid logging credentials, tokens, personal data, or sensitive payloads.
- Use appropriate log levels.
- Avoid excessive logging inside high-frequency operations.
- Preserve correlation identifiers where relevant.
- Make failures observable without exposing sensitive implementation details.

Logging must support diagnosis and operational monitoring.

## 4. Frontend Standards — Vue 3

### 4.1 Vue 3 Development Model

Vue 3 development should use:

- Composition API.
- Single File Components (SFC).
- `<script setup>` where appropriate.
- TypeScript by default for new projects, unless the project explicitly adopts JavaScript.
- Explicit component interfaces.
- Reactive state with appropriate Vue primitives.

The Options API may remain in existing code where migration is not part of the approved scope.

New components should follow the project's established Composition API conventions.

### 4.2 Component Design

Components must have clear responsibilities.

- Prefer small, focused components.
- Separate reusable UI components from application-specific behavior.
- Keep business and application logic out of presentation components where practical.
- Avoid components with excessive responsibilities.
- Use props to define inputs.
- Use emits to communicate events to parent components.
- Avoid implicit communication through unrelated global state.
- Avoid direct manipulation of the DOM when Vue provides an appropriate abstraction.

Components should be reusable when there is a genuine reuse requirement, not merely because code can technically be extracted.

### 4.3 Composition API and Reactivity

- Use `ref()` for reactive values.
- Use `reactive()` for suitable reactive objects.
- Use `computed()` for derived state.
- Use `watch()` and `watchEffect()` only when side effects or explicit observation are required.
- Prefer computed values over manually synchronized derived state.
- Avoid unnecessary watchers.
- Avoid deeply nested reactive structures when simpler state models are sufficient.
- Keep side effects explicit and controlled.

Example:

```vue
<script setup lang="ts">
import { computed, ref } from 'vue'

const quantity = ref(1)
const unitPrice = ref(10)

const total = computed(() => quantity.value * unitPrice.value)
</script>

<template>
  <div>
    <p>Quantity: {{ quantity }}</p>
    <p>Total: {{ total }}</p>
  </div>
</template>
```

### 4.4 TypeScript

For projects using TypeScript:

- Avoid `any` unless explicitly justified.
- Prefer explicit types for public component interfaces.
- Use interfaces or type aliases consistently.
- Model API responses explicitly.
- Avoid unsafe type assertions.
- Handle nullable and optional values explicitly.
- Prefer discriminated unions for complex state variants when appropriate.
- Keep shared types organized and reusable.

Type definitions must represent actual runtime contracts and must not be used to hide missing validation.

### 4.5 Component Interfaces

Component inputs and outputs must be explicit.

- Define props with appropriate types.
- Use emits for component events.
- Avoid mutating props.
- Avoid overly generic component interfaces.
- Provide defaults where they improve usability.
- Document complex or non-obvious component contracts.

For TypeScript-based components, use Vue's typed `defineProps` and `defineEmits` mechanisms.

### 4.6 State Management

- Use local component state for local behavior.
- Use composables for reusable stateful logic.
- Use Pinia when application-wide or cross-component state management is justified.
- Avoid introducing a global store for simple local state.
- Keep server data and UI state conceptually distinct.
- Avoid duplicating state unnecessarily.
- Define ownership and lifecycle of shared state.

The choice of state management must be consistent across the project.

### 4.7 Routing

When using Vue Router:

- Define routes explicitly.
- Use route-level components appropriately.
- Avoid embedding navigation logic throughout unrelated components.
- Use route metadata where useful.
- Protect routes through centralized authorization mechanisms when required.
- Handle unknown routes and navigation failures appropriately.

Frontend route protection must never replace backend authorization.

### 4.8 API Integration

- Centralize API communication in a dedicated layer.
- Avoid scattering direct HTTP calls across components.
- Use typed request and response models where possible.
- Handle loading, success, empty, and error states explicitly.
- Avoid exposing backend implementation details to presentation components.
- Keep authentication and authorization concerns centralized.
- Avoid hardcoded environment-specific API URLs.

The frontend must not be considered a trusted security boundary.

### 4.9 Styling and UI Consistency

- Follow the project's selected styling approach.
- Use shared design tokens and components where available.
- Avoid unnecessary inline styling.
- Keep CSS scoped or otherwise clearly organized.
- Avoid excessive specificity and conflicting selectors.
- Ensure responsive behavior where required.
- Maintain visual consistency across the application.

Do not introduce a second UI framework or styling system without an explicit architectural decision.

### 4.10 Accessibility

Components must consider accessibility from the beginning.

- Use semantic HTML elements.
- Associate form labels with their inputs.
- Provide accessible names for interactive controls.
- Ensure keyboard navigation.
- Provide meaningful alternative text for relevant images.
- Preserve visible focus indicators.
- Avoid communicating information through color alone.
- Use appropriate ARIA attributes when native HTML semantics are insufficient.

Accessibility requirements must be verified proportionally to the component's importance and use.

## 5. Backend and Frontend Integration

The Quarkus backend and Vue frontend must maintain a clear and explicit contract.

### 5.1 API Contract

- API request and response structures must be documented.
- Changes to API contracts must be considered for backward compatibility.
- Error responses must follow a consistent format.
- Date, time, numeric, and enum representations must be explicit.
- Nullable and optional fields must have defined semantics.

OpenAPI may be used as the API contract source where appropriate.

### 5.2 Responsibility Boundaries

- Business rules must be enforced by the backend.
- The frontend may provide validation for usability.
- Authorization decisions must be enforced by the backend.
- The frontend must not duplicate authoritative business logic.
- The frontend should focus on presentation, interaction, and user experience.

### 5.3 Contract Evolution

API changes must be evaluated for their impact on frontend consumers.

Breaking changes require an explicit compatibility and migration strategy.

Generated API clients or shared contract artefacts may be introduced when justified by the project architecture.

## 6. Dependencies and Third-Party Libraries

- Prefer established and maintained dependencies.
- Avoid adding dependencies for trivial functionality.
- Evaluate security, licensing, maintenance, and compatibility.
- Use compatible and reproducible dependency versions.
- Avoid unnecessary overlapping libraries.
- Remove unused dependencies when within the approved scope.

Dependency upgrades must be deliberate and verified.

## 7. AI-Assisted Implementation Rules

AI agents implementing code under this methodology must:

1. Inspect the existing project structure and conventions before modifying code.
2. Respect the project's configured Java, Quarkus, Vue, and TypeScript versions.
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

## 8. Code Review Expectations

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

## 9. Definition of Code Quality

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

## 10. Related Documents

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

## 11. Evolution

These standards are expected to evolve with the application architecture and engineering practices.

Technology-specific changes must be evaluated against the actual project stack.

The methodology remains independent of specific frameworks and tools, while this document defines the current technical conventions for Java, Quarkus, and Vue 3.