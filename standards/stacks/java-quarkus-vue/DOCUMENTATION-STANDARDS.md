# Documentation Standards — Java / Quarkus, Vue 3

**Document:** `standards/stacks/java-quarkus-vue/DOCUMENTATION-STANDARDS.md`  
**Version:** 1.0  
**Status:** Draft  
**Extends:** [`../../DOCUMENTATION-STANDARDS.md`](../../DOCUMENTATION-STANDARDS.md)

Reference-stack conventions extending the technology-independent [Documentation Standards](../../DOCUMENTATION-STANDARDS.md). The generic standard applies in full; this profile adds stack-specific rules.

## Backend Documentation — Java and Quarkus

### Code Documentation

Code should primarily communicate intent through meaningful names, structure, and simple design.

Comments should explain:

- Why a non-obvious decision exists.
- Important business or technical constraints.
- Non-trivial side effects.
- Complex algorithms.
- Security-sensitive behavior.
- Workarounds and known limitations.

Avoid comments that simply repeat the code.

### JavaDoc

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

### Quarkus Configuration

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

### REST API Documentation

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

### Business Rules

Important business rules should be documented at the appropriate level.

Prefer:

- Explicit specification requirements.
- Meaningful domain model names.
- Focused documentation near complex behavior.
- Tests that demonstrate expected behavior.

Avoid maintaining separate descriptions of business rules that can easily become inconsistent with implementation and tests.

## Frontend Documentation — Vue 3

### Component Documentation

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

### Composables

Reusable composables should document:

- Their purpose.
- Inputs and parameters.
- Returned values.
- Reactive behavior.
- Side effects.
- Lifecycle assumptions.
- Error handling.

Composables should expose clear and predictable contracts.

### Frontend Architecture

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

### User-Facing Documentation

When a feature changes user-visible behavior, update relevant user documentation where such documentation exists.

This may include:

- Usage instructions.
- Configuration guides.
- Help content.
- Release notes.
- Known limitations.
