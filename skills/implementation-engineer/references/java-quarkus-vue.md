# Implementation Engineer — Reference Stack Guidance (Java / Quarkus, Vue 3)

Stack-specific guidance for the `implementation-engineer` skill. It applies only to projects using the reference stack and never overrides the project's own standards.

## Backend Implementation — Java and Quarkus

When the project uses Quarkus, follow the approved Technical Design and the project's established conventions.

Consider the following responsibilities where applicable.

### REST Resources

- Implement endpoints according to the approved API contract.
- Respect HTTP semantics and response codes.
- Validate incoming requests.
- Keep transport concerns separate from business logic.
- Preserve API compatibility unless a breaking change is approved.
- Update OpenAPI documentation when required.

### Application and Domain Logic

- Implement business rules in the appropriate application or domain components.
- Keep responsibilities focused.
- Avoid unnecessary coupling.
- Use CDI consistently with the project architecture.
- Avoid duplicating business rules across endpoints.

### Persistence and Transactions

- Follow existing persistence patterns.
- Respect transaction boundaries defined by the design.
- Preserve data integrity.
- Use efficient queries appropriate to the use case.
- Handle persistence errors explicitly.
- Implement migrations according to the approved strategy.

Never perform an unapproved destructive migration or data transformation.

### Validation and Error Handling

- Use the project's established validation mechanisms.
- Validate untrusted input at appropriate boundaries.
- Return consistent and documented API errors.
- Avoid exposing internal implementation details.
- Preserve useful diagnostic information in logs without leaking sensitive data.

### Configuration and Dependencies

- Use the project's configuration conventions.
- Avoid hardcoded secrets or environment-specific values.
- Reuse existing dependencies when appropriate.
- Add a dependency only when justified by the approved design or explicitly approved implementation detail.
- Never upgrade Quarkus or Java versions implicitly.

### Backend Testing

Follow `standards/TESTING-STANDARDS.md`.

Depending on the task, tests may include:

- JUnit 5 unit tests.
- Quarkus Test integration tests.
- REST Assured API tests.
- Testcontainers-based infrastructure tests.
- Persistence and migration tests.
- Contract tests.

Use the actual test framework and conventions adopted by the project.

## Frontend Implementation — Vue 3

When the project uses Vue 3, follow the approved Technical Design and existing frontend conventions.

### Components

- Use the Composition API according to project conventions.
- Prefer `<script setup>` where appropriate.
- Keep Single File Components focused.
- Avoid components with excessive responsibilities.
- Reuse existing components when appropriate.
- Preserve established styling and accessibility conventions.

### Application Logic

- Use composables for reusable logic when justified.
- Respect the existing state management approach.
- Keep API communication separate from presentation concerns where the architecture requires it.
- Avoid unnecessary global state.
- Follow the project's TypeScript or JavaScript conventions.

### User Interaction

Implement the relevant:

- Loading states.
- Empty states.
- Success feedback.
- Error states.
- Form validation.
- Navigation behavior.
- Accessibility requirements.
- Responsive behavior.

Do not implement only the happy path when the approved requirements include failure or edge-case scenarios.

### Frontend Security

- Avoid unsafe rendering of untrusted content.
- Do not use `v-html` without a justified and safe approach.
- Validate user input at the appropriate boundaries.
- Respect authentication and authorization behavior.
- Avoid exposing secrets in client-side code.
- Follow the project's token and browser storage strategy.

### Frontend Testing

Follow `standards/TESTING-STANDARDS.md`.

Depending on the task, tests may include:

- Vitest unit tests.
- Vue Test Utils component tests.
- Composable tests.
- API integration tests.
- Playwright end-to-end tests.

Tests must validate meaningful behavior rather than implementation details that are likely to change.
