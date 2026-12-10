# Planning Engineer — Reference Stack Guidance (Java / Quarkus, Vue 3)

Stack-specific guidance for the `planning-engineer` skill. It applies only to projects using the reference stack and never overrides the project's own standards.

## Plan Backend Work — Java and Quarkus

When the project uses Quarkus, consider the implementation work required for:

- REST resources and endpoint contracts.
- Application or domain services.
- CDI wiring and component configuration.
- DTOs and validation.
- Persistence and repository changes.
- Transaction management.
- Exception handling and API error contracts.
- Authentication and authorization integration.
- Configuration and environment-specific settings.
- Messaging or asynchronous processing when applicable.
- Health checks, metrics, logging, and tracing.

Include the relevant testing work, potentially using:

- JUnit 5.
- Quarkus Test.
- REST Assured.
- Testcontainers.
- Project-adopted mocking and assertion libraries.

Use the actual project dependencies and conventions. Do not introduce a new library or change Quarkus versions implicitly.

## Plan Frontend Work — Vue 3

When the project uses Vue 3, consider:

- Component creation or modification.
- Composition API and Single File Components.
- Composables and reusable logic.
- TypeScript or JavaScript according to the project.
- Routing and navigation.
- State management using the existing solution.
- API client integration.
- Forms and validation.
- Loading, empty, success, and error states.
- Accessibility and responsive behavior.
- Frontend security constraints.

Include the relevant testing work, potentially using:

- Vitest.
- Vue Test Utils.
- Playwright.

Do not assume Pinia, a UI framework, or other dependencies are present. Inspect the project before planning work that depends on them.
