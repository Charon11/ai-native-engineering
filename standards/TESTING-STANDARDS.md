# Testing Standards

**Document:** `standards/TESTING-STANDARDS.md`  
**Version:** 1.0  
**Status:** Draft  
**Technology Stack:** Java / Quarkus / Vue 3  
**Scope:** Backend, Frontend, Integration and End-to-End Testing

## 1. Purpose

This document defines the testing strategy and quality expectations for software developed under the AI-Native Engineering methodology.

It establishes how automated tests should be designed, implemented, executed, and evaluated.

The objective is to provide reliable evidence that software behaves according to its approved specification.

Testing must cover:

- Business rules and application logic.
- Backend services and REST APIs.
- Frontend components and interactions.
- Integration between system components.
- Critical end-to-end user journeys.
- Regression risks introduced by changes.

Testing is risk-based. The required testing depth depends on the impact, complexity, and criticality of the change.

## 2. Core Testing Principles

### 2.1 Requirements-driven Testing

Tests must be derived from requirements and acceptance criteria.

- Every applicable acceptance criterion must have a verification approach.
- Important business rules must have corresponding tests.
- Edge cases and failure scenarios must be considered.
- Tests must verify observable behavior rather than internal implementation details.
- Missing or ambiguous acceptance criteria must be escalated.

Tests should be traceable to requirement and acceptance criterion identifiers.

### 2.2 Risk-based Testing

Testing effort must be proportional to risk.

Consider:

- Business impact.
- Security and authorization implications.
- Data integrity.
- Complexity of the implementation.
- Number of affected components.
- External dependencies.
- Regression potential.
- Operational impact.

Critical behavior deserves stronger verification than simple presentation logic.

### 2.3 Test Independence

Tests should be independent and repeatable.

- Tests must not depend on execution order.
- Tests must not rely on uncontrolled external services.
- Test data must be isolated where practical.
- Tests must clean up resources they create.
- Tests must not depend on developer-specific local state.

### 2.4 Determinism

A test must produce predictable results under controlled conditions.

Avoid:

- Uncontrolled time dependencies.
- Random values without controlled seeds.
- Shared mutable test data.
- External network dependencies without explicit control.
- Timing assumptions and arbitrary sleeps.
- Tests that depend on execution order.

Use clocks, controlled fixtures, deterministic identifiers, and explicit synchronization where appropriate.

### 2.5 Meaningful Assertions

Tests must verify meaningful outcomes.

- Assert expected behavior explicitly.
- Include relevant negative scenarios.
- Verify important state changes.
- Avoid assertions that merely confirm an object was created.
- Avoid tests that pass without exercising the intended behavior.
- Avoid excessive assertions unrelated to the test objective.

A test should fail when the behavior it protects is broken.

## 3. Testing Levels

The methodology uses four complementary testing levels.

| Level | Main objective | Typical scope |
|---|---|---|
| Unit | Verify isolated logic | Methods, functions, domain rules |
| Integration | Verify collaboration between components | CDI, persistence, REST, external adapters |
| End-to-End | Verify complete user journeys | Browser and running application |
| Contract | Verify compatibility between system boundaries | API requests, responses, schemas |

Contract testing may be implemented within integration or end-to-end tests, or through dedicated tooling.

The levels are complementary. They must not be treated as interchangeable.

## 4. Backend Testing — Java and Quarkus

### 4.1 Unit Tests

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

### 4.2 Quarkus Component and Integration Tests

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

### 4.3 REST API Tests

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

### 4.4 Persistence Tests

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

### 4.5 External Dependencies

External integrations must be tested at the appropriate boundary.

- Unit tests may mock external adapters.
- Integration tests may use controlled containers or test services.
- HTTP integrations should verify request and response handling.
- Failure, timeout, and retry behavior should be tested where relevant.

Do not make automated tests depend on uncontrolled third-party services.

When a real external service cannot be used, the limitation must be documented and the integration boundary tested through a controlled alternative.

### 4.6 Quarkus Integration Tests

`@QuarkusIntegrationTest` can be used to verify the packaged application.

It is particularly relevant when validating:

- Packaging behavior.
- Runtime configuration.
- Native executable behavior, when applicable.
- Application startup and shutdown.
- Deployment-specific integration behavior.

These tests complement `@QuarkusTest`; they do not replace unit and component testing.

Use them selectively according to the deployment model and project risk.

### 4.7 Test Profiles and Configuration

Use Quarkus test profiles when different configuration or runtime conditions need to be verified.

- Keep test configuration separate from production configuration.
- Never expose production credentials in tests.
- Avoid duplicating configuration unnecessarily.
- Make environment assumptions explicit.
- Keep test profiles focused and understandable.

## 5. Frontend Testing — Vue 3

### 5.1 Unit Tests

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

### 5.2 Component Tests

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

### 5.3 Composables and State Management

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

### 5.4 Frontend API Integration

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

### 5.5 Accessibility Testing

Important interactive components should be tested for accessibility.

Consider:

- Semantic HTML.
- Accessible names.
- Keyboard navigation.
- Focus behavior.
- Form labels and validation messages.
- Appropriate roles and states.

Automated accessibility checks can be used to identify common problems, but they do not replace manual accessibility evaluation.

## 6. End-to-End Testing

### 6.1 Purpose

End-to-end tests verify complete user journeys across the frontend and backend.

Recommended tooling: Playwright.

Use end-to-end tests for critical user journeys, such as:

- Authentication and authorization flows.
- Creation and modification of important business entities.
- Critical workflows.
- Important validation and error scenarios.
- Interactions involving several system components.

### 6.2 Test Environment

End-to-end tests must run against a controlled application environment.

The environment should define:

- Application configuration.
- Backend and frontend versions.
- Database state.
- Test users and permissions.
- External service dependencies.
- Test data setup and cleanup.

Avoid executing end-to-end tests against uncontrolled production systems.

### 6.3 Test Design

- Focus on critical user journeys.
- Keep tests independent where practical.
- Use stable selectors, preferably accessible roles and labels.
- Avoid arbitrary sleeps.
- Wait for meaningful application conditions.
- Avoid coupling tests to visual implementation details.
- Capture useful diagnostic evidence when tests fail.

End-to-end tests should not attempt to duplicate every unit or component test.

### 6.4 Visual Testing

Visual regression testing may be introduced when visual consistency is important.

It should be used selectively and must account for:

- Dynamic content.
- Font and rendering differences.
- Viewport dimensions.
- Browser differences.
- Animations and asynchronous rendering.

Visual comparisons must not become a substitute for functional testing.

## 7. Contract Testing

### 7.1 API Contracts

The Quarkus backend and Vue frontend must agree on API contracts.

Contract verification should consider:

- Endpoint paths and HTTP methods.
- Request schemas.
- Response schemas.
- Required and optional fields.
- Nullable values.
- Enumerations.
- Error structures.
- Authentication requirements.

OpenAPI may serve as the shared API contract.

### 7.2 Compatibility

When an API changes, verify the impact on its consumers.

Changes to existing contracts must be evaluated for:

- Backward compatibility.
- Removed or renamed fields.
- Changed field types.
- Changed validation behavior.
- Changed status codes.
- Changed error semantics.

Breaking changes require an explicit migration strategy.

Generated API clients may be used when justified, but generated code must remain reproducible and must not be manually modified unless the project explicitly supports that approach.

## 8. Test Data and Test Fixtures

Test data must be explicit, controlled, and understandable.

- Prefer small, focused fixtures.
- Avoid large shared datasets.
- Use builders or factory methods when they improve readability.
- Make important test values visible.
- Avoid hidden global test state.
- Clean up data created by tests.
- Avoid using production data containing sensitive information.

Fixtures must represent realistic scenarios without introducing unnecessary complexity.

## 9. Coverage and Quality Metrics

### 9.1 Coverage

Code coverage is an indicator, not proof of correctness.

The methodology does not mandate one universal coverage percentage.

Projects may define thresholds based on:

- Business criticality.
- Risk.
- Existing code quality.
- Type of application.
- Regulatory or organizational requirements.

Coverage must not be increased through meaningless tests.

Priority should be given to testing:

- Critical business rules.
- Security-sensitive behavior.
- Complex logic.
- Important error paths.
- High-risk integrations.

### 9.2 Useful Metrics

The following indicators may be used:

- Unit test pass rate.
- Integration test pass rate.
- End-to-end test pass rate.
- Acceptance criteria verification coverage.
- Regression defects.
- Flaky test rate.
- Test execution duration.
- Coverage of critical business rules.

Metrics should support engineering improvement rather than encourage artificial optimization.

## 10. CI Quality Gates

Automated tests must be integrated into the project's CI pipeline.

A typical pipeline may include:

1. Code formatting checks.
2. Static analysis and linting.
3. Compilation and type checking.
4. Unit tests.
5. Backend integration tests.
6. Frontend component tests.
7. Contract checks.
8. End-to-end tests where appropriate.
9. Coverage reporting.
10. Build and packaging verification.

The exact pipeline depends on project architecture and execution cost.

A failed mandatory quality gate must be visible and must not be silently ignored.

Skipped or unavailable checks must be reported explicitly.

## 11. AI-Assisted Testing Rules

AI agents creating or executing tests must:

1. Identify the requirements and acceptance criteria being verified.
2. Inspect existing test conventions and infrastructure.
3. Select the appropriate testing level.
4. Test behavior rather than merely reproduce implementation details.
5. Include relevant positive and negative scenarios.
6. Avoid unnecessary mocks.
7. Keep tests deterministic and independent.
8. Use realistic and controlled test data.
9. Execute the tests they report as executed.
10. Report failures, skipped tests, and environmental limitations.
11. Avoid modifying tests simply to make an implementation pass.
12. Escalate when requirements are ambiguous or expected behavior is unclear.

An agent must never claim that a test passed unless it actually executed and observed a successful result.

### 11.1 Test Modification Restrictions

When an implementation causes a test failure, the agent must first investigate the failure.

It must not automatically:

- Remove the failing test.
- Weaken assertions.
- Skip the test.
- Change expected behavior without approval.
- Replace a meaningful test with a trivial assertion.

Changes to test expectations must be justified by the approved specification.

## 12. Verification Evidence

The Verification Report must record:

- Test level.
- Test command or execution method.
- Environment where applicable.
- Number of tests executed.
- Passed, failed, and skipped results.
- Relevant failure details.
- Links or references to logs and reports where available.
- Known limitations.

The report must distinguish between:

- `PASSED`: Executed successfully.
- `FAILED`: Executed and did not meet expectations.
- `SKIPPED`: Not executed by explicit decision or configuration.
- `BLOCKED`: Could not execute because of an external constraint.
- `NOT_APPLICABLE`: Not relevant to the change, with justification.

The absence of a test failure is not evidence that a test was executed.

## 13. Definition of Testing Quality

Testing is considered adequate when:

- Applicable acceptance criteria have verification coverage.
- Critical business rules are tested.
- Relevant integration boundaries are verified.
- Regression risks have been addressed.
- Tests are deterministic and maintainable.
- Mandatory CI quality gates have passed.
- Failures and limitations are documented.
- Verification evidence is available.

The appropriate depth of testing must be justified by the change's risk and impact.

## 14. Related Documents

- `../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md`
- `../contracts/PHASE-CONTRACTS.md`
- `../operating-model/AGENT-OPERATING-MODEL.md`
- `../workflows/ENGINEERING-LIFECYCLE.md`
- `CODE-QUALITY-STANDARDS.md`
- `SECURITY-STANDARDS.md`
- `DOCUMENTATION-STANDARDS.md`

## 15. Evolution

These standards are expected to evolve with the project's architecture, testing infrastructure, and engineering practices.

Tooling choices may change, but the principles of requirement traceability, risk-based testing, determinism, and evidence-based verification remain applicable.