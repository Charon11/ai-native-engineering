# Security Standards

**Document:** `standards/SECURITY-STANDARDS.md`  
**Version:** 1.0  
**Status:** Draft  
**Technology Stack:** Technology-independent (reference stack profile: [`stacks/java-quarkus-vue/`](stacks/java-quarkus-vue/))  
**Scope:** Application, API, Infrastructure and Software Supply Chain Security

## 1. Purpose

This document defines the security standards for software developed under the AI-Native Engineering methodology.

It establishes security expectations for:

- Backend applications.
- Frontend applications.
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

## 4. Technology-Specific Standards

This document defines technology-independent expectations. Stack-specific conventions are defined in stack profiles under `stacks/`.

For the reference stack (Java / Quarkus, Vue 3), see [`stacks/java-quarkus-vue/SECURITY-STANDARDS.md`](stacks/java-quarkus-vue/SECURITY-STANDARDS.md).

A project using another stack must adopt or define an equivalent profile.

## 5. Frontend and Backend Communication

### 5.1 Secure Communication

- Use HTTPS for communication outside trusted local development environments.
- Validate TLS certificates.
- Avoid disabling certificate verification.
- Protect credentials and tokens in transit.
- Use explicit API endpoints and trusted origins.
- Avoid mixed-content communication.

### 5.2 API Contract Security

The API contract must not expose internal or sensitive information unnecessarily.

- Define which fields are returned.
- Avoid returning complete persistence objects.
- Validate all incoming fields.
- Enforce authorization independently of frontend behavior.
- Keep error structures safe.
- Review API changes for data exposure.

### 5.3 Authentication Consistency

The backend remains the authority for identity and access decisions.

The frontend may display information according to user permissions, but the backend must independently enforce those permissions on every protected operation.

## 6. Secrets and Configuration Management

### 6.1 Secrets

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

### 6.2 Configuration

- Separate configuration by environment.
- Avoid insecure production defaults.
- Validate critical security configuration at startup.
- Restrict configuration access.
- Review changes to authentication, CORS, TLS, and authorization settings.
- Do not disable security controls to resolve unrelated development problems.

### 6.3 Secret Exposure

If a secret is exposed:

1. Stop further exposure.
2. Notify the appropriate human owner.
3. Revoke or rotate the affected secret.
4. Identify the exposure scope.
5. Review logs and affected systems.
6. Record the incident according to organizational procedures.

Deleting the exposed value from the latest commit is not sufficient if it remains in repository history or external systems.

## 7. Dependency and Supply Chain Security

### 7.1 Dependency Selection

- Prefer maintained and reputable dependencies.
- Evaluate known vulnerabilities.
- Review licensing requirements.
- Avoid unnecessary dependencies.
- Avoid abandoned or unmaintained packages.
- Prefer official framework extensions where appropriate.

### 7.2 Dependency Updates

- Keep dependencies reasonably up to date.
- Review security advisories.
- Apply security updates according to severity and exposure.
- Verify compatibility through automated tests.
- Avoid uncontrolled major-version upgrades.
- Record significant dependency changes.

### 7.3 Software Supply Chain

Where supported by the project infrastructure, use:

- Dependency vulnerability scanning.
- Static Application Security Testing (SAST).
- Secret scanning.
- Software Bill of Materials (SBOM).
- Artifact integrity verification.
- Trusted package repositories.
- Build provenance and artifact signing.

Security checks must be integrated into the development and CI process according to project risk.

## 8. Security Testing

Security verification must be proportional to the risk of the change.

### 8.1 Backend Security Tests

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

### 8.2 Frontend Security Tests

Verify where applicable:

- Untrusted content rendering.
- Safe handling of authentication state.
- Absence of sensitive information in browser storage.
- Safe route behavior.
- Error handling without data leakage.
- Relevant CSP behavior.

### 8.3 Integration Security Tests

Verify where applicable:

- Authentication propagation.
- API authorization.
- Secure communication.
- CORS behavior.
- Contract-level data exposure.
- Session expiration and logout.
- Security behavior across frontend and backend boundaries.

### 8.4 Automated Security Checks

Use appropriate automated tools, such as:

- Static analysis.
- Dependency scanning.
- Secret scanning.
- Container image scanning.
- Dynamic application security testing.
- Infrastructure configuration scanning.

Automated tools provide evidence but do not guarantee that an application is secure.

Security findings must be assessed, prioritized, and tracked.

## 9. Logging, Monitoring and Auditability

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

## 10. Security Vulnerability Management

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

## 11. AI-Assisted Security Rules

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

## 12. Security Definition of Done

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

## 13. Related Documents

- `../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md`
- `../contracts/PHASE-CONTRACTS.md`
- `../operating-model/AGENT-OPERATING-MODEL.md`
- `../workflows/ENGINEERING-LIFECYCLE.md`
- `CODE-QUALITY-STANDARDS.md`
- `TESTING-STANDARDS.md`
- `DOCUMENTATION-STANDARDS.md`

## 14. Evolution

These standards must evolve with the application architecture, threat landscape, security tooling, and organizational requirements.

Technology-specific security practices must remain consistent with the general principles of AI-Native Engineering.

The project must apply stricter organizational or regulatory security requirements whenever they exceed the baseline defined here.