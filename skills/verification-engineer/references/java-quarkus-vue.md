# Verification Engineer — Reference Stack Guidance (Java / Quarkus, Vue 3)

Stack-specific guidance for the `verification-engineer` skill. It applies only to projects using the reference stack and never overrides the project's own standards.

## Backend Verification — Java and Quarkus

When the project uses Quarkus, verify applicable areas such as:

- REST endpoint behavior.
- Request validation.
- Business rules.
- CDI component integration.
- Transaction behavior.
- Persistence and data integrity.
- API error responses.
- Authentication and authorization.
- Configuration.
- Asynchronous or messaging behavior.
- Health and observability endpoints.

Use the testing conventions adopted by the project, potentially including:

- JUnit 5.
- Quarkus Test.
- REST Assured.
- Testcontainers.
- Project-adopted assertion and mocking libraries.

A successful compilation does not prove that runtime behavior is correct.

A passing unit test suite does not prove that persistence, API integration, or external dependencies behave correctly.

## Frontend Verification — Vue 3

When the project uses Vue 3, verify applicable areas such as:

- Component rendering and interaction.
- Composition API behavior.
- Form validation.
- State management.
- Routing.
- API integration.
- Error and loading states.
- Accessibility.
- Security-sensitive rendering.
- Responsive behavior.

Use the project's adopted testing tools, potentially including:

- Vitest.
- Vue Test Utils.
- Playwright.

Verify both expected and unexpected user interactions where relevant.
