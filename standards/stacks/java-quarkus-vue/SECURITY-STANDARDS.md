# Security Standards — Java / Quarkus, Vue 3

**Document:** `standards/stacks/java-quarkus-vue/SECURITY-STANDARDS.md`  
**Version:** 1.0  
**Status:** Draft  
**Extends:** [`../../SECURITY-STANDARDS.md`](../../SECURITY-STANDARDS.md)

Reference-stack conventions extending the technology-independent [Security Standards](../../SECURITY-STANDARDS.md). The generic standard applies in full; this profile adds stack-specific rules.

## Backend Security — Java and Quarkus

### Authentication

Authentication must use established and supported mechanisms.

- Prefer standard identity protocols such as OpenID Connect or OAuth 2.0 when applicable.
- Use Quarkus-supported security extensions where appropriate.
- Avoid implementing custom authentication protocols.
- Validate credentials and tokens through trusted mechanisms.
- Verify token signature, issuer, audience, expiration, and relevant claims.
- Enforce appropriate authentication requirements on protected endpoints.
- Avoid trusting identity information supplied directly by the frontend.

Authentication configuration must be explicit and environment-aware.

The choice of identity provider and authentication flow must be defined by the project architecture.

### Authorization

Authorization must be enforced by the backend.

- Deny access by default.
- Apply explicit permissions to protected operations.
- Enforce authorization at appropriate application boundaries.
- Check access to individual resources, not only endpoint access.
- Prevent users from accessing resources belonging to other users or tenants.
- Avoid relying on frontend route guards or hidden UI elements as security controls.
- Apply consistent authorization rules across equivalent operations.

Quarkus mechanisms such as `@RolesAllowed`, `@Authenticated`, and permission-based authorization may be used where appropriate.

Authorization rules must be tested for both allowed and denied access.

### API Security

All exposed API endpoints must be evaluated for security.

- Require authentication where applicable.
- Enforce authorization for each protected operation.
- Validate all incoming data.
- Apply request size limits.
- Avoid mass assignment vulnerabilities.
- Use explicit request and response DTOs.
- Avoid exposing internal entities or sensitive fields.
- Apply pagination and limits to potentially expensive operations.
- Protect sensitive operations against abuse.
- Avoid exposing administrative operations unnecessarily.

API security must consider object-level and function-level authorization, not only endpoint authentication.

### Input Validation

All external input must be treated as untrusted.

Validate:

- HTTP request bodies.
- Path and query parameters.
- Headers.
- Uploaded files.
- External service responses.
- Message payloads.
- Configuration values originating outside the trusted environment.

Use Jakarta Bean Validation where appropriate.

Validation must include:

- Type and format constraints.
- Length and size limits.
- Allowed values.
- Business invariants.
- Cross-field constraints where relevant.

Validation is not a replacement for safe query construction or output encoding.

### Injection Prevention

Applications must prevent injection vulnerabilities.

- Use parameterized database queries.
- Avoid building SQL statements through unsafe string concatenation.
- Avoid passing untrusted input to shell commands.
- Validate and constrain dynamic query parameters.
- Use safe APIs for file access and path handling.
- Encode output according to its destination context.
- Avoid unsafe expression evaluation and dynamic code execution.

The use of an ORM does not automatically eliminate all injection risks.

### Cross-Site Request Forgery

CSRF protection must be evaluated according to the authentication mechanism.

When browser-managed credentials such as cookies are used:

- Apply appropriate CSRF protection.
- Configure cookie attributes such as `Secure`, `HttpOnly`, and `SameSite` according to the application flow.
- Validate request origins where appropriate.
- Protect state-changing operations.

Bearer tokens explicitly supplied in authorization headers have different CSRF characteristics, but still require protection against token theft and misuse.

The authentication architecture must document the selected approach.

### Cross-Origin Resource Sharing

CORS must be explicitly configured.

- Allow only required origins.
- Restrict methods and headers to those needed.
- Avoid wildcard origins when credentials are enabled.
- Do not use permissive development configuration in production.
- Keep environment-specific origins configurable.
- Review CORS changes as security-sensitive modifications.

CORS is a browser access policy, not an authentication or authorization mechanism.

### File Uploads and Downloads

Where file handling exists:

- Validate file size.
- Validate file type using content inspection where appropriate.
- Do not trust filenames or client-provided MIME types.
- Generate safe storage names.
- Prevent path traversal.
- Store uploaded files outside publicly executable locations.
- Apply access controls to downloads.
- Consider malware scanning where required.
- Avoid exposing storage paths or internal metadata.

### Sensitive Data and Cryptography

- Use established cryptographic libraries and protocols.
- Do not implement custom cryptographic algorithms.
- Use modern, approved algorithms and key sizes.
- Protect cryptographic keys.
- Avoid hardcoding encryption keys.
- Encrypt sensitive data in transit.
- Evaluate encryption at rest according to data classification and risk.
- Avoid storing passwords in reversible form.
- Use dedicated password hashing algorithms when password storage is required.

Cryptographic choices must follow applicable organizational and regulatory requirements.

### Error Handling

- Return safe and consistent error responses.
- Do not expose stack traces to clients.
- Do not reveal database structure or internal service details.
- Avoid disclosing whether sensitive accounts or credentials exist when this creates an enumeration risk.
- Log relevant technical details securely.
- Avoid returning sensitive information in validation messages.

### Resource Protection

Applications must protect against resource exhaustion.

Consider:

- Request size limits.
- Timeouts.
- Pagination.
- Rate limiting.
- Connection pool limits.
- Concurrency limits.
- Expensive query restrictions.
- Protection against repeated authentication attempts.

Controls must reflect the application architecture and operational environment.

## Frontend Security — Vue 3

### Frontend Trust Boundary

The Vue application runs in an environment controlled by the user.

Therefore:

- Frontend validation is not authoritative.
- Frontend authorization is not authoritative.
- Hidden controls do not protect backend operations.
- Client-side state must not be trusted for security decisions.
- All sensitive operations must be verified by the backend.

The frontend improves usability but does not establish trust.

### Cross-Site Scripting

Vue provides automatic escaping for ordinary template interpolation, but this protection can be bypassed.

- Avoid `v-html` unless explicitly required and justified.
- Never render untrusted HTML without appropriate sanitization.
- Avoid unsafe DOM manipulation.
- Do not construct executable JavaScript from untrusted input.
- Use safe rendering mechanisms.
- Validate content received from external sources before rendering it as rich HTML.

Any use of `v-html` with dynamic content requires explicit security review.

### Authentication and Token Handling

Authentication state must be handled according to the selected architecture.

- Prefer established authentication libraries and protocols.
- Avoid implementing custom token lifecycle mechanisms.
- Avoid storing sensitive credentials in application state longer than necessary.
- Do not store long-lived sensitive tokens in `localStorage` by default.
- Evaluate the security implications of cookies, session storage, and browser-managed credentials.
- Protect tokens against XSS and accidental exposure.
- Never include tokens in URLs.
- Never log tokens or credentials.
- Handle logout and session expiration explicitly.

The selected token storage strategy must be documented and reviewed.

### Route Protection

Vue Router guards may be used to improve navigation and user experience.

However:

- Route guards do not replace backend authorization.
- Protected API endpoints must independently verify permissions.
- Sensitive application state must not be exposed merely because a route is hidden.
- Authorization changes must be reflected consistently in the frontend.

### Sensitive Information

The frontend must not expose:

- Backend secrets.
- Private API keys.
- Internal infrastructure credentials.
- Administrative configuration.
- Sensitive personal data not required by the interface.
- Internal debugging information.

Anything included in a frontend build must be considered publicly accessible to users who can inspect the application.

### Content Security Policy

A Content Security Policy should be considered for applications exposed to untrusted environments.

The policy should:

- Restrict script sources.
- Restrict object and frame sources where appropriate.
- Avoid unsafe inline script execution when practical.
- Restrict connection destinations.
- Be compatible with the application's actual requirements.

CSP must be tested before enforcement in production.

It is a defense-in-depth control and does not replace secure coding.

### Browser Storage

Browser storage must be used carefully.

- Do not store secrets in persistent browser storage without an explicit security decision.
- Avoid storing unnecessary personal data.
- Consider the persistence and accessibility of stored values.
- Clear sensitive state when the session ends.
- Avoid trusting stored values for authorization decisions.
