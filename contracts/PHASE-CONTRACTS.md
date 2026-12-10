# Engineering Phase Contracts

**AI-Native Engineering Methodology**

| Property | Value |
|---|---|
| Document | Engineering Phase Contracts |
| Version | 1.0 |
| Status | Draft for adoption |
| Methodology | AI-Native Engineering |
| Governance | Human-in-the-loop |

## 1. Purpose

This document defines the operational contracts governing each phase of the AI-Native Engineering lifecycle.

A phase contract establishes:

- Entry conditions.
- Required inputs.
- Agent responsibilities and permissions.
- Expected outputs.
- Quality and validation criteria.
- Human approval requirements.
- Exit conditions and transition rules.

The purpose is to make engineering activities predictable, verifiable and reproducible, regardless of the AI model, agent framework or development environment.

A phase is considered complete only when its exit criteria are satisfied and the required approval has been obtained.

## 2. General contract rules

All phases must comply with the following rules.

### 2.1 Source of truth

Versioned engineering artefacts are the source of truth.

Agent conversations, temporary notes and undocumented assumptions must never replace validated artefacts.

### 2.2 Explicit inputs and outputs

Agents must identify the inputs they use and the outputs they produce.

Missing information must be reported rather than silently invented.

### 2.3 Scope control

Agents must remain within the approved scope.

Any proposed scope expansion must be documented and submitted for human approval before execution.

### 2.4 Evidence-based completion

Agents must distinguish between:

- Work completed.
- Work attempted.
- Work verified.
- Work not verified.

An agent must never claim that a test, build, inspection or validation succeeded unless it actually executed the relevant check and observed its result.

### 2.5 Human approval

Approval gates are explicit.

An agent may prepare an artefact and recommend approval, but cannot approve its own work on behalf of the human owner.

### 2.6 Risk-proportionate execution

The level of analysis, documentation and verification must be proportional to the complexity and risk of the change.

A small bug fix does not require the same documentation effort as a major architectural initiative.

Proportionality is not left to the agent's judgement: it is set by the risk tier confirmed at G1 ([Methodology §4.5 — Risk Tiers](../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md#45-risk-tiers)).

However, no phase may silently bypass a mandatory security, safety or acceptance requirement.

### 2.7 Failure and rework

If a phase fails its exit criteria:

1. The agent reports the unmet criteria.
2. The agent identifies the cause, where possible.
3. The agent proposes corrective actions.
4. The work returns to the appropriate phase.
5. The affected artefacts are updated.

A failed transition must never be hidden by marking the phase as completed.

---

# 3. Phase 1 — Intake & Analysis

## Objective

Understand the engineering request, establish its boundaries and determine whether it is sufficiently defined to proceed to specification.

This phase transforms an initial request into a structured Engineering Brief.

## Entry conditions

- A functional or technical request has been provided.
- The request is within the software engineering scope.
- The request has an identifiable owner or requester.

The request may initially be incomplete or ambiguous.

## Inputs

- Original request.
- Available project context.
- Existing documentation.
- Relevant technical constraints.
- Existing implementation, where applicable.
- Known dependencies and limitations.

## Agent responsibilities

The agent must:

1. Understand the underlying problem or requested change.
2. Identify the expected outcome.
3. Identify stakeholders or affected system components when relevant.
4. Identify assumptions and missing information.
5. Identify functional and technical constraints.
6. Identify potential dependencies and impacts.
7. Classify the work:
   - Feature.
   - Change.
   - Bug Fix.
   - Technical Initiative.
8. Identify initial risks and uncertainties.
9. Produce an Engineering Brief.

## Restrictions

The agent must not:

- Invent missing business requirements.
- Expand the request beyond its original intent.
- Make architectural decisions.
- Start implementation.
- Assume that an undocumented behaviour is intentional.
- Resolve important ambiguities without confirmation.

## Deliverable: Engineering Brief

The Engineering Brief must contain:

| Section | Description |
|---|---|
| Request | Original request and its context |
| Problem / Objective | What needs to be addressed |
| Expected Outcome | Intended result |
| Scope | Included work |
| Out of Scope | Explicit exclusions |
| Constraints | Known functional and technical constraints |
| Assumptions | Assumptions requiring validation |
| Open Questions | Missing or ambiguous information |
| Dependencies | Known external or internal dependencies |
| Initial Risks | Potential impacts and uncertainties |
| Work Classification | Feature, Change, Bug Fix or Technical Initiative |

## Validation criteria

- The request is correctly understood.
- The objective is explicit.
- The scope and exclusions are identified.
- Important constraints are documented.
- Ambiguities are visible.
- The work classification is justified.
- No unsupported assumptions are presented as facts.

## Human approval

**Mandatory approval gate: G1.**

The human owner must validate the Engineering Brief.

Approval confirms that the request has been understood correctly and that the proposed scope is acceptable.

## Exit conditions

The phase can transition to Specification when:

- The Engineering Brief is complete.
- Critical ambiguities have been resolved or explicitly accepted for investigation.
- Scope has been approved.
- The work classification is established.

**Output:** Approved Engineering Brief.

---

# 4. Phase 2 — Specification

## Objective

Translate the approved Engineering Brief into a precise and testable engineering specification.

The specification defines what the system must do without prematurely prescribing how it must be implemented.

## Entry conditions

- An approved Engineering Brief exists.
- The scope is sufficiently understood.
- Relevant project context is available.

## Inputs

- Approved Engineering Brief.
- Existing functional documentation.
- Existing API contracts and domain models.
- Relevant source code and tests.
- Known system constraints.

## Agent responsibilities

The agent must:

1. Translate the expected outcomes into explicit requirements.
2. Identify functional requirements.
3. Identify non-functional requirements when relevant.
4. Define acceptance criteria.
5. Identify expected behaviours and edge cases.
6. Describe error handling and exceptional scenarios.
7. Identify compatibility requirements.
8. Identify data and integration requirements.
9. Identify security and privacy implications.
10. Identify requirements that cannot yet be validated.
11. Establish traceability to the Engineering Brief.

Acceptance criteria should be measurable or objectively verifiable whenever possible.

## Restrictions

The agent must not:

- Introduce requirements unrelated to the approved scope.
- Prescribe implementation details without justification.
- Ignore existing system behaviour.
- Hide uncertainty behind vague requirements.
- Treat assumptions as validated requirements.
- Begin implementation.

## Deliverable: Engineering Specification

The Engineering Specification must contain:

| Section | Description |
|---|---|
| Context | Reference to the Engineering Brief |
| Scope | Confirmed functional and technical scope |
| Functional Requirements | Expected system behaviour |
| Non-functional Requirements | Performance, reliability, security and other relevant qualities |
| Acceptance Criteria | Conditions required for acceptance |
| Edge Cases | Exceptional and boundary scenarios |
| Error Handling | Expected failure behaviour |
| Compatibility | Backward compatibility and migration considerations |
| Dependencies | Required integrations and external conditions |
| Constraints | Technical and operational limitations |
| Open Questions | Remaining unresolved matters |
| Traceability | Mapping to the original request |

Requirements should use stable identifiers when traceability across artefacts is needed, for example `REQ-001`.

Acceptance criteria should use stable identifiers such as `AC-001`.

## Validation criteria

- All relevant requirements are explicit.
- Requirements are consistent and non-contradictory.
- Acceptance criteria are testable.
- Edge cases have been considered.
- Security and compatibility implications have been assessed where relevant.
- Scope remains aligned with the approved Engineering Brief.
- Open questions are documented.
- Traceability is established.

## Human approval

**Mandatory approval gate: G2.**

The human owner must approve the Engineering Specification.

Approval confirms that the expected behaviour and acceptance criteria are correct.

## Exit conditions

The phase can transition to Technical Design when:

- The specification is complete.
- Acceptance criteria are sufficiently precise.
- Critical questions have been resolved.
- Requirements are approved.

**Output:** Approved Engineering Specification.

---

# 5. Phase 3 — Technical Design

## Objective

Define a technically sound solution that satisfies the approved specification while respecting the existing architecture and engineering constraints.

The depth of design must be proportional to the impact and complexity of the change.

## Entry conditions

- An approved Engineering Specification exists.
- Relevant architectural and technical context is available.
- Existing implementation has been inspected where necessary.

## Inputs

- Approved Engineering Specification.
- Existing architecture documentation.
- Relevant source code.
- Existing technical standards.
- Infrastructure and deployment constraints.
- Known technical dependencies.

## Agent responsibilities

The agent must:

1. Inspect the existing architecture and implementation.
2. Identify affected components.
3. Propose a technical solution.
4. Identify relevant design alternatives.
5. Explain important trade-offs.
6. Identify API, data model and integration impacts.
7. Assess compatibility and migration requirements.
8. Identify security and reliability implications.
9. Identify technical risks.
10. Determine whether an Architecture Decision Record (ADR) is required.
11. Produce a Technical Design.

## Restrictions

The agent must not:

- Introduce unnecessary architectural complexity.
- Redesign unrelated components.
- Change architectural conventions without justification.
- Introduce dependencies without authorisation.
- Make irreversible or destructive design decisions without approval.
- Assume that a proposed architecture has been accepted.

## Deliverable: Technical Design

The Technical Design should contain:

| Section | Description |
|---|---|
| Context | Reference to the specification |
| Current State | Relevant existing architecture |
| Proposed Solution | Description of the intended implementation |
| Components | Affected and newly introduced components |
| Interfaces | API, messaging and integration changes |
| Data | Data model and persistence implications |
| Security | Relevant security considerations |
| Compatibility | Backward compatibility and migration |
| Alternatives | Relevant alternative approaches |
| Trade-offs | Advantages and disadvantages |
| Risks | Technical risks and mitigation |
| Testing Strategy | High-level verification approach |
| ADR References | Links to significant architectural decisions |

### Architecture Decision Records

An ADR should be created when a decision:

- Has a significant architectural impact.
- Introduces a new technology or dependency.
- Changes an established engineering convention.
- Has long-term consequences.
- Is difficult or expensive to reverse.

Small implementation choices do not require an ADR.

Template: `templates/ADR.md`.

## Validation criteria

- The proposed design satisfies the specification.
- The existing architecture has been considered.
- Impacts and dependencies are identified.
- Significant trade-offs are documented.
- Risks and migration implications are understood.
- Security implications are considered.
- Required ADRs are documented.
- The design is implementable within the approved scope.

## Human approval

**Mandatory approval gate: G3.**

The human owner must approve significant technical decisions and the Technical Design.

The level of approval may be lighter for low-risk changes, but architectural decisions must never be silently accepted by an agent.

## Exit conditions

The phase can transition to Planning when:

- The Technical Design is complete at the required level of detail.
- Significant decisions have been approved.
- Relevant risks are documented.
- The implementation approach is sufficiently clear.

**Output:** Approved Technical Design and applicable ADRs.

---

# 6. Phase 4 — Planning

## Objective

Translate the approved Technical Design into an executable and verifiable Implementation Plan.

The plan defines how the work will be delivered incrementally.

## Entry conditions

- An approved Engineering Specification exists.
- A Technical Design exists at the required level of detail.
- Significant technical decisions have been approved.

## Inputs

- Engineering Specification.
- Technical Design.
- Approved ADRs.
- Existing project structure.
- Engineering standards.
- Available test infrastructure.

## Agent responsibilities

The agent must:

1. Identify the implementation tasks.
2. Organise tasks into logical increments.
3. Identify dependencies between tasks.
4. Define the expected outcome of each task.
5. Identify files, modules or components likely to be affected.
6. Identify required tests, and plan the acceptance tests as the first task (tests first, failing before implementation).
7. Identify migration and compatibility tasks.
8. Identify documentation updates.
9. Identify potential risks and blockers.
10. Define completion criteria for each task.
11. Estimate complexity where useful, without presenting estimates as guarantees.

Tasks should be sufficiently small to be implemented and verified independently whenever practical.

## Restrictions

The agent must not:

- Start implementation before plan approval.
- Add work outside the approved specification.
- Hide dependencies.
- Define tasks with vague or unverifiable outcomes.
- Assume access to unauthorised infrastructure or services.
- Commit to delivery dates without an explicit basis.

## Deliverable: Implementation Plan

The Implementation Plan must contain:

| Section | Description |
|---|---|
| Objective | Intended implementation outcome |
| References | Specification, design and ADRs |
| Tasks | Ordered list of implementation tasks |
| Dependencies | Task relationships and prerequisites |
| Affected Components | Expected areas of modification |
| Testing | Required unit, integration and other tests |
| Migration | Required data or configuration changes |
| Documentation | Documentation updates |
| Risks | Known blockers and risks |
| Completion Criteria | Conditions for considering the plan complete |

Each task should have:

- A unique identifier, such as `TASK-001`.
- A clear objective.
- A defined scope.
- Relevant dependencies.
- Expected implementation outcome.
- Verification criteria.

## Validation criteria

- All specification requirements are covered by tasks.
- Tasks are consistent with the approved design.
- Dependencies are explicit.
- Verification activities are included.
- Migration and documentation impacts are addressed.
- No unapproved scope expansion is present.
- The plan is actionable.

## Human approval

**Mandatory approval gate: G4.**

The human owner must approve the Implementation Plan before implementation begins.

Approval authorises the agent to execute the defined tasks within their agreed boundaries.

## Exit conditions

The phase can transition to Implementation when:

- The plan is complete.
- Dependencies and execution order are clear.
- Verification activities are defined.
- The plan has been approved.

**Output:** Approved Implementation Plan.

---

# 7. Phase 5 — Implementation

## Objective

Implement the approved solution according to the specification, design and Implementation Plan.

Implementation must be incremental, controlled and traceable.

## Entry conditions

- An approved Implementation Plan exists.
- The development environment is available.
- Required permissions and dependencies are in place.
- The agent has access to the relevant project context.

## Inputs

- Engineering Brief.
- Engineering Specification.
- Technical Design.
- ADRs.
- Approved Implementation Plan.
- Existing codebase.
- Engineering standards.
- Existing tests and development tooling.

## Agent responsibilities

The agent must:

1. Understand the relevant existing implementation.
2. Follow the approved Implementation Plan.
3. Implement tasks incrementally.
4. Respect existing coding conventions.
5. Write the acceptance tests first and confirm they fail for the expected reason, then write or update the other automated tests.
6. Keep changes focused and scoped.
7. Execute relevant local checks.
8. Report implementation decisions.
9. Identify deviations from the approved design.
10. Update relevant documentation.
11. Maintain traceability between tasks and implementation.

The agent should prefer small, understandable and reviewable changes over large uncontrolled modifications.

## Restrictions

The agent must not:

- Modify unrelated components.
- Expand the approved scope.
- Introduce unauthorised dependencies.
- Perform destructive operations without approval.
- Modify secrets, credentials or sensitive configuration without explicit authorisation.
- Disable existing tests or quality checks to obtain a successful build.
- Change acceptance criteria to match the implementation.
- Claim that unexecuted tests have passed.
- Deploy to production autonomously.

If an implementation requires a significant design change, the agent must stop and return to Technical Design.

## Deliverable: Implementation

The implementation output consists of:

- Source code changes.
- New or updated tests.
- Configuration changes, when approved.
- Documentation updates.
- Implementation summary.
- List of deviations and unresolved issues.
- Evidence of executed checks.

### Implementation Summary

Template: `templates/IMPLEMENTATION-SUMMARY.md`.

The summary should contain:

| Section | Description |
|---|---|
| Completed Tasks | Tasks implemented |
| Modified Components | Files and components changed |
| Behaviour Changes | Relevant functional changes |
| Tests Added | New or updated tests |
| Checks Executed | Commands and results |
| Deviations | Differences from the approved plan |
| Known Issues | Remaining problems |
| Risks | Identified implementation risks |

## Validation criteria

- All authorised tasks are implemented or explicitly reported as incomplete.
- Changes remain within scope.
- Code follows applicable engineering standards.
- Tests have been added or updated where appropriate.
- Relevant local checks have been executed.
- Deviations are documented.
- No known critical issue is hidden.
- The implementation is ready for independent verification.

## Human approval

There is no separate approval gate at the end of Implementation.

The human owner retains responsibility for reviewing the implementation. This code review is performed at gate G5, together with the Verification Report.

The implementation phase does not authorise the agent to approve its own delivery.

## Exit conditions

The phase can transition to Verification when:

- Implementation tasks are completed or explicitly reported as incomplete.
- The implementation summary is available.
- Relevant local checks have been executed.
- Changes are available for review.
- No unresolved blocker prevents verification.

**Output:** Implemented changes and Implementation Summary.

---

# 8. Phase 6 — Verification

## Objective

Independently verify that the implementation satisfies the approved specification and quality requirements.

Verification must rely on evidence, not on the implementation agent's assertions.

## Entry conditions

- An implementation is available.
- The Engineering Specification is approved.
- Acceptance criteria are defined.
- The implementation summary is available.
- The required verification environment is available.

## Inputs

- Engineering Specification.
- Technical Design.
- Implementation Plan.
- Implemented code and tests.
- Implementation Summary.
- Engineering standards.
- Existing quality and security checks.

## Agent responsibilities

The verification agent must:

1. Review the implementation against the approved scope.
2. Map acceptance criteria to verification evidence.
3. Execute relevant automated tests.
4. Execute build and quality checks.
5. Verify expected behaviour.
6. Review edge cases.
7. Assess regression risks.
8. Inspect relevant security and dependency findings.
9. Identify missing or insufficient tests.
10. Record all failures and warnings.
11. Produce a Verification Report.

Whenever practical, verification should be performed by an agent or process independent from the implementation agent.

The verification agent must have access to the actual implementation and test results, not just a description of the work.

The verification agent designs challenge tests from the specification alone, as required by the risk tier (Testing Standards §2.1.2).

## Verification levels

Verification depth must be proportional to risk.

| Level | Typical activities |
|---|---|
| Basic | Compilation, targeted unit tests, acceptance checks |
| Standard | Basic checks, integration tests, regression checks, code quality |
| Extended | Standard checks, security analysis, performance or compatibility tests, additional integration validation |

The minimum level is set by the risk tier: Basic for R0, Standard for R1, Extended for R2 (see [Methodology §4.5 — Risk Tiers](../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md#45-risk-tiers)). A higher level may be chosen; a lower one may not.

A higher-risk change must not be verified using only basic checks.

## Restrictions

The verification agent must not:

- Assume that implementation claims are correct.
- Modify the implementation silently.
- Change acceptance criteria.
- Ignore failed tests.
- Report checks as successful when they were not executed.
- Conceal environmental limitations.
- Approve unresolved critical findings.

If a correction is required, the implementation must return to the Implementation phase.

If the issue reveals a specification or design problem, the relevant earlier phase must be reopened.

## Deliverable: Verification Report

The Verification Report must contain:

| Section | Description |
|---|---|
| Scope | Changes and requirements verified |
| Verification Strategy | Checks performed |
| Acceptance Coverage | Mapping between criteria and evidence |
| Test Results | Executed tests and outcomes |
| Quality Checks | Build, static analysis and other checks |
| Security Findings | Relevant security results |
| Defects | Identified issues and severity |
| Limitations | Checks not executed and reasons |
| Residual Risks | Remaining known risks |
| Recommendation | Pass, Pass with Exceptions or Fail |

Every test result should identify the command or procedure used, the execution outcome and relevant evidence.

### Verification status

**PASS**

All mandatory acceptance criteria and verification requirements are satisfied.

**PASS WITH EXCEPTIONS**

The implementation is acceptable with explicitly documented limitations or non-critical findings. Human approval is required for the exceptions.

**FAIL**

One or more mandatory criteria are not satisfied, or a critical issue remains unresolved.

## Human approval

**Mandatory approval gate: G5.**

The human owner must review the code changes (typically the pull request) and the Verification Report, and approve both.

A Pass with Exceptions requires explicit acceptance of the documented exceptions.

A Fail cannot transition to Delivery.

## Exit conditions

The phase can transition to Delivery when:

- All mandatory acceptance criteria are verified.
- Required quality checks have been completed.
- No unresolved critical finding remains.
- Exceptions are documented and explicitly accepted.
- The Verification Report is approved.

**Output:** Approved Verification Report.

---

# 9. Phase 7 — Delivery

## Objective

Prepare and document the completed engineering change so that it can be handed over, integrated or released through the authorised delivery process.

Delivery readiness does not automatically imply production deployment.

## Entry conditions

- An approved Verification Report exists.
- The implementation is complete.
- Known limitations and accepted exceptions are documented.
- The required delivery artefacts are available.

## Inputs

- Engineering Brief.
- Engineering Specification.
- Technical Design.
- Implementation Plan.
- Implementation Summary.
- Verification Report.
- Relevant release and integration requirements.

## Agent responsibilities

The agent must:

1. Consolidate the engineering artefacts.
2. Prepare a delivery summary.
3. Identify relevant code changes and references.
4. Document migration and configuration requirements.
5. Document compatibility considerations.
6. Identify known limitations.
7. Confirm that required documentation is updated.
8. Prepare release notes when applicable.
9. Identify any remaining delivery prerequisites.
10. Produce a Delivery Record.

## Restrictions

The agent must not:

- Deploy to production without explicit authorisation.
- Publish or release artefacts without approval.
- Perform destructive migrations without approval.
- Change verified implementation after approval without re-verification.
- Hide known limitations or accepted exceptions.
- Claim that a deployment has occurred when only delivery preparation has been completed.

Any code or configuration modification after verification must trigger appropriate re-verification.

## Deliverable: Delivery Record

The Delivery Record must contain:

| Section | Description |
|---|---|
| Summary | Description of the delivered engineering change |
| Scope | Final scope delivered |
| Requirements | References to approved requirements |
| Implementation | Relevant code changes and references |
| Verification | Approved Verification Report |
| Migration | Migration and configuration instructions |
| Compatibility | Known compatibility considerations |
| Documentation | Updated documentation references |
| Limitations | Known issues and accepted exceptions |
| Delivery Prerequisites | Remaining actions before release |
| Approval | Human delivery approval |
| Status | Delivery preparation status |

## Validation criteria

- The delivered scope matches the approved scope.
- Verification has been approved.
- Required documentation is available.
- Migration and configuration instructions are documented.
- Known limitations are visible.
- Remaining prerequisites are explicit.
- Delivery status is accurately represented.

## Human approval

**Mandatory approval gate: G6.**

The human owner must approve delivery readiness.

Any actual release or production deployment remains subject to the applicable release governance and explicit authorisation.

## Exit conditions

The lifecycle can be considered complete when:

- The Delivery Record is complete.
- Delivery readiness has been approved.
- All relevant artefacts are versioned and accessible.
- Outstanding actions are documented.
- The delivery status is unambiguous.

**Output:** Approved Delivery Record.

---

# 10. Continuous Engineering Improvement

Continuous improvement is not a separate delivery phase.

It applies across the entire lifecycle.

## Objectives

- Identify recurring inefficiencies.
- Improve agent instructions and workflows.
- Improve the quality of engineering artefacts.
- Reduce unnecessary human intervention without weakening governance.
- Improve verification effectiveness.
- Identify recurring defects and sources of rework.

## Inputs

- Phase outcomes.
- Verification reports.
- Delivery records.
- Human feedback.
- Engineering metrics.
- Agent execution observations.

## Activities

The methodology owner may periodically:

1. Review phase effectiveness.
2. Identify recurring failures.
3. Analyse rework and intervention patterns.
4. Improve templates and contracts.
5. Refine workflows and agent responsibilities.
6. Update engineering standards.
7. Propose methodology changes.

## Governance

Changes to the methodology must be versioned and reviewed.

Changes to a contract must not silently invalidate artefacts or workflows that depend on it.

**Output:** Versioned improvements to the methodology.

---

# 11. Lifecycle transition model

The default lifecycle is sequential.

```text
Intake & Analysis
       |
       v
  Specification
       |
       v
 Technical Design
       |
       v
    Planning
       |
       v
 Implementation
       |
       v
  Verification
       |
       v
    Delivery
       |
       v
  Lifecycle Complete

Continuous Engineering Improvement
applies across all phases.
```

## Rework and backward transitions

The lifecycle is not strictly linear.

A phase may be reopened when new information or a validation failure requires it.

| Situation | Return to |
|---|---|
| Scope or intent is incorrect | Intake & Analysis |
| Requirement or acceptance criteria are incomplete | Specification |
| Technical solution is insufficient | Technical Design |
| Tasks or dependencies are incorrect | Planning |
| Implementation defect | Implementation |
| Verification failure | Implementation or an earlier relevant phase |
| Delivery documentation is incomplete | Delivery |

The agent must explain why a transition backwards is necessary and identify which artefacts need updating.

Any change to an approved requirement, design decision or implementation plan must be reflected in the corresponding artefact and re-approved when materially significant.

---

# 12. Work classification and lifecycle adaptation

The seven phases provide a common framework, but not every change requires the same depth of execution.

| Work type | Lifecycle approach |
|---|---|
| Feature | Full lifecycle |
| Change | Proportionate lifecycle with all relevant approval gates |
| Bug Fix | Reproduction, diagnosis, targeted specification, correction and regression verification |
| Technical Initiative | Full lifecycle, potentially with multiple implementation and verification increments |

The depth of execution is set by the **risk tier** (R0 Low, R1 Standard, R2 High), defined with its gates, artefacts and verification level in [Methodology §4.5 — Risk Tiers](../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md#45-risk-tiers). Work type and risk tier are independent: a Bug Fix can be R0 or R2.

At R0, the Brief, Specification and Plan are replaced by a single Lightweight Change Record (`templates/LIGHTWEIGHT-CHANGE.md`), approved once for G1, G2 and G4.

A phase may be lightweight when its activities are genuinely unnecessary.

However:

- Scope must always be understood.
- Acceptance must always be defined.
- Relevant technical decisions must be controlled.
- Changes must be verified.
- Delivery must be documented.

Skipping a phase must be an explicit, justified decision rather than an implicit agent shortcut.

---

# 13. Traceability requirements

The methodology requires traceability across the engineering lifecycle.

The expected relationship is:

```text
Engineering Brief
       |
       v
Engineering Specification
       |
       v
Technical Design / ADR
       |
       v
Implementation Plan
       |
       v
Implementation Tasks
       |
       v
Code Changes / Tests
       |
       v
Verification Evidence
       |
       v
Delivery Record
```

Identifiers should be used consistently where useful:

- `REQ-xxx`: Engineering requirements.
- `AC-xxx`: Acceptance criteria.
- `ADR-xxx`: Architecture decisions.
- `TASK-xxx`: Implementation tasks.
- `TEST-xxx`: Verification references, when applicable.

Traceability must make it possible to understand why a change exists, what it modifies, how it was verified and under which approval it was delivered.

---

# 14. Contract compliance

Every phase execution must produce enough information to establish:

- Which contract was applied.
- Which inputs were used.
- Which outputs were generated.
- Which checks were executed.
- Which criteria were satisfied.
- Which approvals were obtained.
- Which deviations or exceptions remain.

The methodology owner is responsible for maintaining the contracts and ensuring that workflows, templates and agent instructions remain consistent with them.

## Final principle

**AI agents execute engineering activities within explicit contracts. Humans own the decisions, approvals and outcomes.**

The methodology is successful when engineering work becomes more reliable, traceable and repeatable — not simply when more code is generated by AI.