# Security Standards

**Document:** `standards/SECURITY-STANDARDS.md`  
**Version:** 1.0  
**Status:** Draft  
**Technology Stack:** Java / Quarkus / Vue 3  
**Scope:** Application, API, Infrastructure and Software Supply Chain Security

## 1. Purpose

This document defines the security standards for software developed under the AI-Native Engineering methodology.

It establishes security expectations for:

- Backend applications developed with Java and Quarkus.
- Frontend applications developed with Vue 3.
- Communication between frontend and backend.
- Application configuration and secrets.
- Third-party dependencies and software supply chains.
- Build, testing, and delivery processes.
- AI-assisted engineering activities.

Security must be considered throughout the engineering lifecycle, not only during final verification.

These standards complement the organization's security policies, regulatory requirements, and infrastructure controls. Where stricter requirements exist, those requirements take precedence.

## 2. Security Principles

### 2.1 Secure by Design

Security requirements must be considered during specification and technical design.

- Identify sensitive data and security boundaries.
- Identify authentication and authorization requirements.
- Consider threats and abuse cases.
- Minimize attack surfaces.
- Prefer established security mechanisms over custom implementations.
- Define secure defaults.
- Document significant security decisions.

Security must not be added as an afterthought.

### 2.2 Defense in Depth

Security must rely on multiple complementary controls.

Examples include:

- Authentication.
- Authorization.
- Input validation.
- Output encoding.
- Network protection.
- Secure configuration.
- Dependency scanning.
- Logging and monitoring.
- Automated security testing.

No single control should be assumed to provide complete protection.

### 2.3 Least Privilege

Every user, service, process, and agent must receive only the permissions required for its responsibilities.

- Deny access by default.
- Grant permissions explicitly.
- Avoid broad administrative roles.
- Separate privileged operations from ordinary application behavior.
- Review permissions when responsibilities change.
- Avoid using service credentials with unnecessary privileges.

### 2.4 Fail Securely

When a security check fails or cannot be completed, the system must not silently grant access.

- Authorization failures must deny the operation.
- Invalid authentication credentials must not be accepted.
- Missing security configuration must not silently disable protection.
- Sensitive operations must not proceed when required controls are unavailable.
- Error responses must not expose internal implementation details.

### 2.5 Data Minimization

Applications must only collect, process, store, and expose data required by their approved purpose.

- Avoid unnecessary sensitive data.
- Limit data exposure in API responses.
- Avoid logging personal or confidential information.
- Apply appropriate retention and deletion policies.
- Protect sensitive data throughout its lifecycle.

## 3. Security Requirements and Threat Analysis

### 3.1 Security Requirements

Security requirements must be identified during specification when relevant.

They may include:

- Authentication requirements.
- Authorization and access control.
- Data confidentiality and integrity.
- Data isolation.
- Secure communication.
- Auditability.
- Session management.
- Availability and abuse protection.
- Privacy and data retention.
- Compliance obligations.

Security acceptance criteria must be explicit and verifiable.

### 3.2 Threat Analysis

A threat assessment should be performed when a change introduces meaningful security impact.

Consider:

- Assets and sensitive data.
- Trust boundaries.
- Entry points and exposed interfaces.
- Potential attackers and abuse scenarios.
- Existing security controls.
- Potential impact and likelihood.
- Mitigation strategies.

A structured approach such as STRIDE may be used where appropriate.

The level of analysis must be proportional to the risk.

### 3.3 Security Escalation

Human review or security specialist involvement is required when a change:

- Introduces or modifies authentication.
- Changes authorization rules or access boundaries.
- Handles credentials, tokens, or cryptographic material.
- Exposes a new external interface.
- Processes sensitive or regulated data.
- Changes encryption or key management.
- Introduces a significant security dependency.
- Modifies security infrastructure or deployment controls.

## 4. Backend Security — Java and Quarkus

### 4.1 Authentication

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

### 4.2 Authorization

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

### 4.3 API Security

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

### 4.4 Input Validation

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

### 4.5 Injection Prevention

Applications must prevent injection vulnerabilities.

- Use parameterized database queries.
- Avoid building SQL statements through unsafe string concatenation.
- Avoid passing untrusted input to shell commands.
- Validate and constrain dynamic query parameters.
- Use safe APIs for file access and path handling.
- Encode output according to its destination context.
- Avoid unsafe expression evaluation and dynamic code execution.

The use of an ORM does not automatically eliminate all injection risks.

### 4.6 Cross-Site Request Forgery

CSRF protection must be evaluated according to the authentication mechanism.

When browser-managed credentials such as cookies are used:

- Apply appropriate CSRF protection.
- Configure cookie attributes such as `Secure`, `HttpOnly`, and `SameSite` according to the application flow.
- Validate request origins where appropriate.
- Protect state-changing operations.

Bearer tokens explicitly supplied in authorization headers have different CSRF characteristics, but still require protection against token theft and misuse.

The authentication architecture must document the selected approach.

### 4.7 Cross-Origin Resource Sharing

CORS must be explicitly configured.

- Allow only required origins.
- Restrict methods and headers to those needed.
- Avoid wildcard origins when credentials are enabled.
- Do not use permissive development configuration in production.
- Keep environment-specific origins configurable.
- Review CORS changes as security-sensitive modifications.

CORS is a browser access policy, not an authentication or authorization mechanism.

### 4.8 File Uploads and Downloads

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

### 4.9 Sensitive Data and Cryptography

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

### 4.10 Error Handling

- Return safe and consistent error responses.
- Do not expose stack traces to clients.
- Do not reveal database structure or internal service details.
- Avoid disclosing whether sensitive accounts or credentials exist when this creates an enumeration risk.
- Log relevant technical details securely.
- Avoid returning sensitive information in validation messages.

### 4.11 Resource Protection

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

## 5. Frontend Security — Vue 3

### 5.1 Frontend Trust Boundary

The Vue application runs in an environment controlled by the user.

Therefore:

- Frontend validation is not authoritative.
- Frontend authorization is not authoritative.
- Hidden controls do not protect backend operations.
- Client-side state must not be trusted for security decisions.
- All sensitive operations must be verified by the backend.

The frontend improves usability but does not establish trust.

### 5.2 Cross-Site Scripting

Vue provides automatic escaping for ordinary template interpolation, but this protection can be bypassed.

- Avoid `v-html` unless explicitly required and justified.
- Never render untrusted HTML without appropriate sanitization.
- Avoid unsafe DOM manipulation.
- Do not construct executable JavaScript from untrusted input.
- Use safe rendering mechanisms.
- Validate content received from external sources before rendering it as rich HTML.

Any use of `v-html` with dynamic content requires explicit security review.

### 5.3 Authentication and Token Handling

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

### 5.4 Route Protection

Vue Router guards may be used to improve navigation and user experience.

However:

- Route guards do not replace backend authorization.
- Protected API endpoints must independently verify permissions.
- Sensitive application state must not be exposed merely because a route is hidden.
- Authorization changes must be reflected consistently in the frontend.

### 5.5 Sensitive Information

The frontend must not expose:

- Backend secrets.
- Private API keys.
- Internal infrastructure credentials.
- Administrative configuration.
- Sensitive personal data not required by the interface.
- Internal debugging information.

Anything included in a frontend build must be considered publicly accessible to users who can inspect the application.

### 5.6 Content Security Policy

A Content Security Policy should be considered for applications exposed to untrusted environments.

The policy should:

- Restrict script sources.
- Restrict object and frame sources where appropriate.
- Avoid unsafe inline script execution when practical.
- Restrict connection destinations.
- Be compatible with the application's actual requirements.

CSP must be tested before enforcement in production.

It is a defense-in-depth control and does not replace secure coding.

### 5.7 Browser Storage

Browser storage must be used carefully.

- Do not store secrets in persistent browser storage without an explicit security decision.
- Avoid storing unnecessary personal data.
- Consider the persistence and accessibility of stored values.
- Clear sensitive state when the session ends.
- Avoid trusting stored values for authorization decisions.

## 6. Frontend and Backend Communication

### 6.1 Secure Communication

- Use HTTPS for communication outside trusted local development environments.
- Validate TLS certificates.
- Avoid disabling certificate verification.
- Protect credentials and tokens in transit.
- Use explicit API endpoints and trusted origins.
- Avoid mixed-content communication.

### 6.2 API Contract Security

The API contract must not expose internal or sensitive information unnecessarily.

- Define which fields are returned.
- Avoid returning complete persistence objects.
- Validate all incoming fields.
- Enforce authorization independently of frontend behavior.
- Keep error structures safe.
- Review API changes for data exposure.

### 6.3 Authentication Consistency

The backend remains the authority for identity and access decisions.

The frontend may display information according to user permissions, but the backend must independently enforce those permissions on every protected operation.

## 7. Secrets and Configuration Management

### 7.1 Secrets

Secrets include:

- Passwords.
- API keys.
- Access tokens.
- Private keys.
- Database credentials.
- Signing keys.
- Encryption keys.
- Certificates containing private material.

Secrets must:

- Be stored in approved secret management systems.
- Never be committed to source control.
- Never be embedded in frontend bundles.
- Never be included in logs or reports.
- Be accessible only to authorized processes and users.
- Be rotated according to organizational requirements.

### 7.2 Configuration

- Separate configuration by environment.
- Avoid insecure production defaults.
- Validate critical security configuration at startup.
- Restrict configuration access.
- Review changes to authentication, CORS, TLS, and authorization settings.
- Do not disable security controls to resolve unrelated development problems.

### 7.3 Secret Exposure

If a secret is exposed:

1. Stop further exposure.
2. Notify the appropriate human owner.
3. Revoke or rotate the affected secret.
4. Identify the exposure scope.
5. Review logs and affected systems.
6. Record the incident according to organizational procedures.

Deleting the exposed value from the latest commit is not sufficient if it remains in repository history or external systems.

## 8. Dependency and Supply Chain Security

### 8.1 Dependency Selection

- Prefer maintained and reputable dependencies.
- Evaluate known vulnerabilities.
- Review licensing requirements.
- Avoid unnecessary dependencies.
- Avoid abandoned or unmaintained packages.
- Prefer official framework extensions where appropriate.

### 8.2 Dependency Updates

- Keep dependencies reasonably up to date.
- Review security advisories.
- Apply security updates according to severity and exposure.
- Verify compatibility through automated tests.
- Avoid uncontrolled major-version upgrades.
- Record significant dependency changes.

### 8.3 Software Supply Chain

Where supported by the project infrastructure, use:

- Dependency vulnerability scanning.
- Static Application Security Testing (SAST).
- Secret scanning.
- Software Bill of Materials (SBOM).
- Artifact integrity verification.
- Trusted package repositories.
- Build provenance and artifact signing.

Security checks must be integrated into the development and CI process according to project risk.

## 9. Security Testing

Security verification must be proportional to the risk of the change.

### 9.1 Backend Security Tests

Verify where applicable:

- Authentication success and failure.
- Authorization success and denial.
- Resource-level access restrictions.
- Tenant and user isolation.
- Input validation.
- Injection prevention.
- Sensitive data exposure.
- CSRF protection where applicable.
- File upload restrictions.
- Rate limiting and resource protection.

### 9.2 Frontend Security Tests

Verify where applicable:

- Untrusted content rendering.
- Safe handling of authentication state.
- Absence of sensitive information in browser storage.
- Safe route behavior.
- Error handling without data leakage.
- Relevant CSP behavior.

### 9.3 Integration Security Tests

Verify where applicable:

- Authentication propagation.
- API authorization.
- Secure communication.
- CORS behavior.
- Contract-level data exposure.
- Session expiration and logout.
- Security behavior across frontend and backend boundaries.

### 9.4 Automated Security Checks

Use appropriate automated tools, such as:

- Static analysis.
- Dependency scanning.
- Secret scanning.
- Container image scanning.
- Dynamic application security testing.
- Infrastructure configuration scanning.

Automated tools provide evidence but do not guarantee that an application is secure.

Security findings must be assessed, prioritized, and tracked.

## 10. Logging, Monitoring and Auditability

Security-relevant events should be logged where appropriate.

Examples:

- Authentication failures.
- Authorization failures.
- Privileged operations.
- Sensitive configuration changes.
- Administrative actions.
- Security control failures.

Logs must:

- Avoid credentials and sensitive payloads.
- Use consistent event formats.
- Include useful context.
- Protect integrity and access.
- Follow retention requirements.
- Avoid unnecessary personal data.

Audit events should allow relevant actions to be attributed to an identity without exposing authentication secrets.

## 11. Security Vulnerability Management

Security findings must be classified according to severity, exposure, and business impact.

A finding should include:

- Description.
- Affected component.
- Evidence.
- Potential impact.
- Severity.
- Recommended remediation.
- Owner.
- Status.

Critical or actively exploited vulnerabilities must follow the organization's incident and vulnerability response processes.

False positives must be documented with a reasoned justification rather than silently ignored.

Accepted security risks require explicit human approval and an appropriate review or expiration date.

## 12. AI-Assisted Security Rules

AI agents must treat security-related changes as high-impact engineering work.

Agents must never autonomously:

- Disable authentication or authorization.
- Weaken access control.
- Disable TLS or certificate validation.
- Remove security tests or quality gates.
- Expose secrets or credentials.
- Introduce hardcoded credentials.
- Weaken input validation.
- Change cryptographic algorithms or key management.
- Modify production security configuration.
- Introduce a new authentication mechanism without approval.

When a security issue is identified, the agent must:

1. Record the evidence.
2. Identify the affected components.
3. Assess the potential impact within its authorized scope.
4. Propose a remediation.
5. Escalate sensitive decisions.
6. Verify approved changes.
7. Document remaining risks.

Security-sensitive modifications require human approval before implementation when they alter security boundaries, policies, or controls.

Agents must never use real production secrets in prompts, source files, test fixtures, or generated documentation.

## 13. Security Definition of Done

A change with applicable security impact is considered security-verified when:

- Relevant security requirements are identified.
- Authentication and authorization implications are evaluated.
- Input validation and data exposure are reviewed.
- Relevant security tests are executed.
- Applicable automated security checks are completed.
- Findings are resolved or formally accepted.
- Sensitive configuration changes are reviewed.
- Residual risks are documented.
- Required human approvals are obtained.

The absence of detected vulnerabilities is not proof of complete security.

## 14. Related Documents

- `../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md`
- `../contracts/PHASE-CONTRACTS.md`
- `../operating-model/AGENT-OPERATING-MODEL.md`
- `../workflows/ENGINEERING-LIFECYCLE.md`
- `CODE-QUALITY-STANDARDS.md`
- `TESTING-STANDARDS.md`
- `DOCUMENTATION-STANDARDS.md`

## 15. Evolution

These standards must evolve with the application architecture, threat landscape, security tooling, and organizational requirements.

Technology-specific security practices must remain consistent with the general principles of AI-Native Engineering.

The project must apply stricter organizational or regulatory security requirements whenever they exceed the baseline defined here.