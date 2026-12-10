# Code Quality Standards — Java / Quarkus, Vue 3

**Document:** `standards/stacks/java-quarkus-vue/CODE-QUALITY-STANDARDS.md`  
**Version:** 1.0  
**Status:** Draft  
**Extends:** [`../../CODE-QUALITY-STANDARDS.md`](../../CODE-QUALITY-STANDARDS.md)

Reference-stack conventions extending the technology-independent [Code Quality Standards](../../CODE-QUALITY-STANDARDS.md). The generic standard applies in full; this profile adds stack-specific rules.

## Backend Standards — Java and Quarkus

### General Java Guidelines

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

### Quarkus and CDI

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

### Layering and Responsibilities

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

### REST API Design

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

### DTOs and Domain Models

- Use explicit request and response DTOs at API boundaries.
- Keep domain models independent from external API representations where practical.
- Avoid exposing internal persistence structures.
- Validate incoming DTOs using Jakarta Bean Validation where appropriate.
- Avoid unnecessary mapping layers for trivial structures.
- Keep mapping logic consistent and testable.

DTOs must not become containers for unrelated business logic.

### Validation and Error Handling

- Validate inputs at application boundaries.
- Use Bean Validation annotations where appropriate.
- Enforce business invariants within the appropriate business layer.
- Do not rely exclusively on frontend validation.
- Handle expected errors explicitly.
- Avoid catching exceptions without a meaningful recovery or translation strategy.
- Do not silently ignore failures.
- Do not expose stack traces or sensitive internal information through API responses.

Use consistent exception handling and error response formats across the application.

### Transactions and Persistence

- Use transaction boundaries appropriate to the business operation.
- Keep transactions as short as practical.
- Avoid performing slow external calls inside database transactions unless explicitly justified.
- Avoid mixing persistence concerns with transport-layer responsibilities.
- Use the persistence strategy selected by the project consistently.
- Avoid unnecessary database queries and N+1 access patterns.
- Make pagination explicit for potentially large result sets.

Quarkus transaction management should use the supported Jakarta Transactions mechanisms where applicable.

The choice between Hibernate ORM, Hibernate Reactive, Panache, or another persistence approach must be defined by the project architecture rather than introduced independently by an agent.

### Configuration and Secrets

- Externalize environment-specific configuration.
- Use Quarkus configuration mechanisms.
- Do not hardcode secrets, credentials, tokens, or environment-specific endpoints.
- Do not commit secrets to source control.
- Use appropriate secret management mechanisms in deployment environments.
- Provide safe defaults where appropriate.
- Validate critical configuration during startup when possible.

Configuration changes must be documented when they affect deployment or operations.

### Asynchronous Processing

- Use asynchronous execution only when there is a clear requirement.
- Prefer the execution model appropriate to the selected Quarkus stack.
- Avoid blocking event-loop threads.
- Do not introduce unmanaged threads.
- Handle failures and cancellation explicitly.
- Make concurrency assumptions clear.
- Avoid unnecessary reactive abstractions.

The use of imperative or reactive programming must remain consistent with the project's architecture and runtime model.

### Logging and Observability

- Use structured logging where supported.
- Include useful contextual information.
- Avoid logging credentials, tokens, personal data, or sensitive payloads.
- Use appropriate log levels.
- Avoid excessive logging inside high-frequency operations.
- Preserve correlation identifiers where relevant.
- Make failures observable without exposing sensitive implementation details.

Logging must support diagnosis and operational monitoring.

## Frontend Standards — Vue 3

### Vue 3 Development Model

Vue 3 development should use:

- Composition API.
- Single File Components (SFC).
- `<script setup>` where appropriate.
- TypeScript by default for new projects, unless the project explicitly adopts JavaScript.
- Explicit component interfaces.
- Reactive state with appropriate Vue primitives.

The Options API may remain in existing code where migration is not part of the approved scope.

New components should follow the project's established Composition API conventions.

### Component Design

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

### Composition API and Reactivity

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

### TypeScript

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

### Component Interfaces

Component inputs and outputs must be explicit.

- Define props with appropriate types.
- Use emits for component events.
- Avoid mutating props.
- Avoid overly generic component interfaces.
- Provide defaults where they improve usability.
- Document complex or non-obvious component contracts.

For TypeScript-based components, use Vue's typed `defineProps` and `defineEmits` mechanisms.

### State Management

- Use local component state for local behavior.
- Use composables for reusable stateful logic.
- Use Pinia when application-wide or cross-component state management is justified.
- Avoid introducing a global store for simple local state.
- Keep server data and UI state conceptually distinct.
- Avoid duplicating state unnecessarily.
- Define ownership and lifecycle of shared state.

The choice of state management must be consistent across the project.

### Routing

When using Vue Router:

- Define routes explicitly.
- Use route-level components appropriately.
- Avoid embedding navigation logic throughout unrelated components.
- Use route metadata where useful.
- Protect routes through centralized authorization mechanisms when required.
- Handle unknown routes and navigation failures appropriately.

Frontend route protection must never replace backend authorization.

### API Integration

- Centralize API communication in a dedicated layer.
- Avoid scattering direct HTTP calls across components.
- Use typed request and response models where possible.
- Handle loading, success, empty, and error states explicitly.
- Avoid exposing backend implementation details to presentation components.
- Keep authentication and authorization concerns centralized.
- Avoid hardcoded environment-specific API URLs.

The frontend must not be considered a trusted security boundary.

### Styling and UI Consistency

- Follow the project's selected styling approach.
- Use shared design tokens and components where available.
- Avoid unnecessary inline styling.
- Keep CSS scoped or otherwise clearly organized.
- Avoid excessive specificity and conflicting selectors.
- Ensure responsive behavior where required.
- Maintain visual consistency across the application.

Do not introduce a second UI framework or styling system without an explicit architectural decision.

### Accessibility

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
