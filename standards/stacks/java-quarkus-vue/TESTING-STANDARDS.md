# Testing Standards — Java / Quarkus, Vue 3

**Document:** `standards/stacks/java-quarkus-vue/TESTING-STANDARDS.md`  
**Version:** 1.0  
**Status:** Draft  
**Extends:** [`../../TESTING-STANDARDS.md`](../../TESTING-STANDARDS.md)

Reference-stack conventions extending the technology-independent [Testing Standards](../../TESTING-STANDARDS.md). The generic standard applies in full; this profile adds stack-specific rules.

## Backend Testing — Java and Quarkus

### Unit Tests

Unit tests verify isolated business logic without starting the Quarkus application.

Recommended tooling:

- JUnit 5.
- AssertJ where adopted by the project.
- Mockito where mocking is justified.

Use unit tests for:

- Domain rules.
- Calculations and transformations.
- Validation logic.
- Decision-making algorithms.
- Pure application logic.
- Edge cases and error conditions.

Guidelines:

- Keep tests fast.
- Avoid loading the Quarkus runtime unnecessarily.
- Avoid mocking every dependency by default.
- Prefer testing real business behavior.
- Use parameterized tests when multiple inputs exercise the same rule.
- Keep test names descriptive.

A unit test should not require a database, network, or application server.

### Quarkus Component and Integration Tests

Use `@QuarkusTest` when behavior depends on the Quarkus runtime or its integrated components.

Typical use cases:

- CDI dependency injection.
- Application services requiring container-managed dependencies.
- Configuration behavior.
- Transactional behavior.
- Persistence integration.
- REST resource behavior.

Recommended tooling:

- Quarkus JUnit 5 integration.
- `@QuarkusTest`.
- REST Assured for HTTP endpoint testing.
- Testcontainers for dependencies requiring realistic infrastructure.

Tests should verify the behavior of integrated components rather than simply repeat unit tests with the runtime enabled.

### REST API Tests

REST endpoints must be tested at the HTTP boundary.

Verify where applicable:

- HTTP methods and status codes.
- Request validation.
- Response structure.
- Serialization and deserialization.
- Authentication and authorization.
- Error responses.
- Pagination and filtering.
- Content types.
- Compatibility with documented API contracts.

REST Assured is the recommended starting point for Quarkus REST endpoint tests.

Tests must not rely exclusively on calling resource methods directly. HTTP-level behavior must be verified.

### Persistence Tests

Persistence behavior must be verified against a suitable database environment.

Tests should cover where applicable:

- Repository operations.
- Transaction boundaries.
- Constraints and uniqueness.
- Entity relationships.
- Query behavior.
- Pagination.
- Data consistency.
- Migration compatibility.

Prefer a real database engine for integration tests when database-specific behavior matters.

Testcontainers may be used to provide reproducible database instances.

An in-memory database can be useful for fast tests, but it must not be assumed to behave identically to the production database.

Tests using mocks for repositories do not constitute persistence integration tests.

### External Dependencies

External integrations must be tested at the appropriate boundary.

- Unit tests may mock external adapters.
- Integration tests may use controlled containers or test services.
- HTTP integrations should verify request and response handling.
- Failure, timeout, and retry behavior should be tested where relevant.

Do not make automated tests depend on uncontrolled third-party services.

When a real external service cannot be used, the limitation must be documented and the integration boundary tested through a controlled alternative.

### Quarkus Integration Tests

`@QuarkusIntegrationTest` can be used to verify the packaged application.

It is particularly relevant when validating:

- Packaging behavior.
- Runtime configuration.
- Native executable behavior, when applicable.
- Application startup and shutdown.
- Deployment-specific integration behavior.

These tests complement `@QuarkusTest`; they do not replace unit and component testing.

Use them selectively according to the deployment model and project risk.

### Test Profiles and Configuration

Use Quarkus test profiles when different configuration or runtime conditions need to be verified.

- Keep test configuration separate from production configuration.
- Never expose production credentials in tests.
- Avoid duplicating configuration unnecessarily.
- Make environment assumptions explicit.
- Keep test profiles focused and understandable.

## Frontend Testing — Vue 3

### Unit Tests

Unit tests verify isolated frontend logic.

Recommended tooling:

- Vitest.
- TypeScript where adopted.
- Standard assertion and mocking facilities provided by the test framework.

Typical use cases:

- Composables.
- Utility functions.
- Formatting and transformation logic.
- Validation rules.
- Derived state.
- Complex state transitions.

Tests should focus on observable behavior and avoid coupling to implementation details.

### Component Tests

Vue components must be tested at the component boundary.

Recommended tooling:

- Vitest.
- Vue Test Utils.

Verify where applicable:

- Rendering based on props.
- User interactions.
- Emitted events.
- Conditional rendering.
- Loading and error states.
- Empty states.
- Accessibility-relevant behavior.
- Integration with composables or stores.

Guidelines:

- Test through the component's public interface.
- Prefer user-visible behavior over internal instance inspection.
- Avoid testing Vue implementation details.
- Keep component tests isolated.
- Mock external boundaries rather than the component behavior under test.

### Composables and State Management

Composables and shared state must have dedicated tests when they contain meaningful logic.

Verify:

- Initial state.
- State transitions.
- Derived values.
- Side effects.
- Error handling.
- Cleanup and lifecycle behavior.
- Interactions with dependencies.

Pinia stores should be tested according to their responsibilities.

Avoid testing simple state declarations that provide no meaningful behavior.

### Frontend API Integration

Frontend API integration must verify:

- Request construction.
- Response handling.
- Loading states.
- Error handling.
- Empty results.
- Authentication-related behavior where applicable.
- Serialization and data transformation.

Use controlled API responses in automated frontend tests.

Avoid relying on a live backend for ordinary component and unit tests.

### Accessibility Testing

Important interactive components should be tested for accessibility.

Consider:

- Semantic HTML.
- Accessible names.
- Keyboard navigation.
- Focus behavior.
- Form labels and validation messages.
- Appropriate roles and states.

Automated accessibility checks can be used to identify common problems, but they do not replace manual accessibility evaluation.
