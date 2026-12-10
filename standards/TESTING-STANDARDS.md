# Testing Standards

**Document:** `standards/TESTING-STANDARDS.md`  
**Version:** 1.0  
**Status:** Draft  
**Technology Stack:** Technology-independent (reference stack profile: [`stacks/java-quarkus-vue/`](stacks/java-quarkus-vue/))  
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

Tests must be traceable to acceptance criterion identifiers. Each automated acceptance test names the identifier it verifies (for example `AC-003` in the test name or display name), so that traceability can be checked automatically (`tooling/check_artefacts.py`).

### 2.1.1 Acceptance Tests First

Acceptance criteria are turned into executable tests before the implementation is written:

1. After plan approval (G4), the first implementation task writes the automated tests for the acceptance criteria in scope.
2. These tests are executed and must **fail for the expected reason** before the implementation starts. The failing run is recorded as evidence.
3. The implementation is then written to make them pass, without changing their expectations.
4. For a Bug Fix, the regression test must reproduce the defect before the correction.

Changing an acceptance test after it was written requires a change to the approved acceptance criterion, not just a code change.

When a test-first approach is impractical (for example exploratory UI work), the reason is recorded in the Implementation Summary, and the tests must still exist before verification.

### 2.1.2 Challenge Tests During Verification

The Verification Engineer does not rely only on the tests written by the Implementation Engineer, which share the implementer's assumptions.

The verifier designs additional test cases from the specification alone (boundaries, error paths, edge cases, misuse), without reading the implementation tests first:

| Risk tier | Challenge tests |
|---|---|
| R0 | Recommended for the changed behaviour |
| R1 | Required for each Must requirement |
| R2 | Required for every acceptance criterion, and for each security-relevant behaviour |

Challenge tests that reveal a defect are reported as findings and added to the test suite through the implementation task, so that the verifier does not silently modify the implementation.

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

## 4. Technology-Specific Standards

This document defines technology-independent expectations. Stack-specific conventions are defined in stack profiles under `stacks/`.

For the reference stack (Java / Quarkus, Vue 3), see [`stacks/java-quarkus-vue/TESTING-STANDARDS.md`](stacks/java-quarkus-vue/TESTING-STANDARDS.md).

A project using another stack must adopt or define an equivalent profile.

## 5. End-to-End Testing

### 5.1 Purpose

End-to-end tests verify complete user journeys across the frontend and backend.

Recommended tooling: Playwright.

Use end-to-end tests for critical user journeys, such as:

- Authentication and authorization flows.
- Creation and modification of important business entities.
- Critical workflows.
- Important validation and error scenarios.
- Interactions involving several system components.

### 5.2 Test Environment

End-to-end tests must run against a controlled application environment.

The environment should define:

- Application configuration.
- Backend and frontend versions.
- Database state.
- Test users and permissions.
- External service dependencies.
- Test data setup and cleanup.

Avoid executing end-to-end tests against uncontrolled production systems.

### 5.3 Test Design

- Focus on critical user journeys.
- Keep tests independent where practical.
- Use stable selectors, preferably accessible roles and labels.
- Avoid arbitrary sleeps.
- Wait for meaningful application conditions.
- Avoid coupling tests to visual implementation details.
- Capture useful diagnostic evidence when tests fail.

End-to-end tests should not attempt to duplicate every unit or component test.

### 5.4 Visual Testing

Visual regression testing may be introduced when visual consistency is important.

It should be used selectively and must account for:

- Dynamic content.
- Font and rendering differences.
- Viewport dimensions.
- Browser differences.
- Animations and asynchronous rendering.

Visual comparisons must not become a substitute for functional testing.

## 6. Contract Testing

### 6.1 API Contracts

The backend and frontend must agree on API contracts.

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

### 6.2 Compatibility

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

## 7. Test Data and Test Fixtures

Test data must be explicit, controlled, and understandable.

- Prefer small, focused fixtures.
- Avoid large shared datasets.
- Use builders or factory methods when they improve readability.
- Make important test values visible.
- Avoid hidden global test state.
- Clean up data created by tests.
- Avoid using production data containing sensitive information.

Fixtures must represent realistic scenarios without introducing unnecessary complexity.

## 8. Coverage and Quality Metrics

### 8.1 Coverage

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

### 8.2 Useful Metrics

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

## 9. CI Quality Gates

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

## 10. AI-Assisted Testing Rules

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
10. Write acceptance tests before the implementation and record that they failed first (§2.1.1).
11. Report failures, skipped tests, and environmental limitations.
12. Avoid modifying tests simply to make an implementation pass.
13. Escalate when requirements are ambiguous or expected behavior is unclear.

An agent must never claim that a test passed unless it actually executed and observed a successful result.

### 10.1 Test Modification Restrictions

When an implementation causes a test failure, the agent must first investigate the failure.

It must not automatically:

- Remove the failing test.
- Weaken assertions.
- Skip the test.
- Change expected behavior without approval.
- Replace a meaningful test with a trivial assertion.

Changes to test expectations must be justified by the approved specification.

## 11. Verification Evidence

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

## 12. Definition of Testing Quality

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

## 13. Related Documents

- `../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md`
- `../contracts/PHASE-CONTRACTS.md`
- `../operating-model/AGENT-OPERATING-MODEL.md`
- `../workflows/ENGINEERING-LIFECYCLE.md`
- `CODE-QUALITY-STANDARDS.md`
- `SECURITY-STANDARDS.md`
- `DOCUMENTATION-STANDARDS.md`

## 14. Evolution

These standards are expected to evolve with the project's architecture, testing infrastructure, and engineering practices.

Tooling choices may change, but the principles of requirement traceability, risk-based testing, determinism, and evidence-based verification remain applicable.