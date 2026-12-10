# Technical Architect — Reference Stack Guidance (Java / Quarkus, Vue 3)

Stack-specific guidance for the `technical-architect` skill. It applies only to projects using the reference stack and never overrides the project's own standards.

## Backend Design — Java and Quarkus

When the project uses Quarkus, consider the existing architecture and conventions for:

- REST resources and endpoint boundaries.
- Application and domain services.
- CDI dependency injection and component lifecycle.
- DTOs, domain models, and mapping responsibilities.
- Jakarta Bean Validation.
- Persistence and repository responsibilities.
- Transaction boundaries.
- Exception handling and API error responses.
- Configuration and environment-specific settings.
- Authentication and authorization extensions already adopted by the project.
- Asynchronous processing or messaging when justified.
- Health checks, metrics, logging, and tracing.

Do not impose a specific persistence framework, messaging system, authentication provider, or architectural style without evidence that it is required.

The design should remain consistent with the project's existing Quarkus version and dependencies. Version upgrades are separate technical decisions and require explicit justification and approval.

## Frontend Design — Vue 3

When the project uses Vue 3, consider:

- Component boundaries and responsibilities.
- Composition API and Single File Components.
- `<script setup>` where consistent with project conventions.
- TypeScript or JavaScript according to the project's established choice.
- Composables and reusable logic.
- Routing and navigation.
- State management, using the existing solution.
- API client and backend integration.
- Form validation and user input handling.
- Loading, empty, success, and error states.
- Accessibility and responsive behavior.
- Frontend security constraints.

Do not introduce Pinia, a UI component library, a form framework, or another dependency simply because it is commonly used. First inspect the existing project and establish whether the dependency is justified.
