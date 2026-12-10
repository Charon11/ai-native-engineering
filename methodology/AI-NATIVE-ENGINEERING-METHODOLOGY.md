# AI-Native Engineering Methodology

**Version:** 1.1  
**Status:** Draft for adoption  
**Scope:** Software Engineering  
**Approach:** Human-in-the-loop  
**Formality:** Balanced  
**Applicability:** Reusable across software projects

---

# 1. Purpose

## 1.1 Objective

The AI-Native Engineering Methodology defines a standardized, repeatable and technology-independent approach to software engineering assisted by AI agents.

Its purpose is to improve:

- Software quality and reliability.
- Engineering productivity.
- Consistency across projects.
- Traceability of engineering decisions.
- Reproducibility of development activities.
- Maintainability of software systems.
- Effectiveness and controllability of AI agents.

The methodology treats AI agents as engineering assistants operating within a controlled process, rather than autonomous decision-makers.

## 1.2 Scope

The methodology covers the engineering lifecycle, starting when a functional or technical requirement is ready to be addressed by software engineering.

It includes:

- Requirement analysis.
- Technical specification.
- Technical design.
- Implementation planning.
- Software implementation.
- Testing and verification.
- Delivery preparation.
- Continuous engineering improvement.

The following activities are outside its scope:

- Product strategy and market research.
- Business prioritization and roadmap ownership.
- Organizational management.
- Enterprise portfolio governance.
- Production operations beyond the engineering delivery boundary.

These activities may provide inputs to the engineering lifecycle but are not defined by this methodology.

## 1.3 Applicability

The methodology is designed to be reusable across different:

- Programming languages.
- Frameworks and technology stacks.
- Software architectures.
- Development environments.
- AI models and agent orchestration platforms.
- Project sizes and team structures.

Project-specific standards may extend this methodology but must not silently contradict its fundamental principles.

---

# 2. Fundamental Principles

The following principles govern all engineering activities.

## P01 — Specification First

Changes must be sufficiently specified before implementation begins.

The specification defines expected behavior, constraints and acceptance criteria independently of implementation details.

The level of specification must remain proportional to the complexity and risk of the change.

## P02 — Human Ownership

A human remains accountable for engineering decisions and delivered changes.

AI agents may analyze, propose, implement and verify changes, but cannot independently approve architectural decisions, accept significant risks or authorize production delivery.

## P03 — Context Before Execution

AI agents must receive the relevant project context before executing engineering tasks.

This includes applicable instructions, standards, specifications, architecture documentation and existing implementation patterns.

Agents must not assume missing project context.

## P04 — Incremental Engineering

Implementation must be divided into small, manageable and verifiable units.

Each unit should have a clear objective, limited scope and observable completion criteria.

## P05 — Verification by Evidence

Claims of correctness must be supported by evidence.

Examples include:

- Successful compilation.
- Automated test results.
- Static analysis reports.
- Acceptance test results.
- Security scan results.
- Human review findings.

An agent's statement that a task is complete is not sufficient evidence.

## P06 — Explicit Decisions

Significant technical decisions must be documented.

The rationale, alternatives and consequences of architectural decisions must remain accessible beyond the conversation in which they were made.

## P07 — Reproducibility

Engineering activities must be repeatable whenever reasonably possible.

Builds, tests, validation procedures and delivery preparation should rely on versioned configuration and documented commands.

## P08 — Continuous Improvement

The methodology must evolve based on actual engineering experience.

Recurring failures, agent limitations and process inefficiencies should result in measurable improvements to standards, templates, workflows or automation.

---

# 3. Engineering Lifecycle

The lifecycle consists of seven phases and one continuous improvement activity.

1. Intake & Analysis
2. Specification
3. Technical Design
4. Planning
5. Implementation
6. Verification
7. Delivery

Continuous Engineering Improvement applies across all phases.

Each phase defines:

- Objective.
- Required inputs.
- Activities.
- Expected outputs.
- Exit criteria.
- Human approval requirements.

A phase is considered complete only when its applicable exit criteria are satisfied.

## 3.1 Phase 1 — Intake & Analysis

### Objective

Understand and qualify an engineering request before defining its implementation.

### Inputs

- Functional or technical request.
- Existing project documentation.
- Existing source code.
- Relevant incidents or defects.
- Project constraints.

### Activities

1. Identify the request category.
2. Understand the current behavior.
3. Identify the problem or expected change.
4. Define scope and exclusions.
5. Inspect relevant project components.
6. Identify constraints and dependencies.
7. Identify ambiguities and missing information.
8. Assess preliminary technical risks.

### Output

**Engineering Brief**

The Engineering Brief must contain:

- Request description.
- Context.
- Problem statement.
- Objectives.
- In-scope items.
- Out-of-scope items.
- Known constraints.
- Dependencies.
- Open questions.
- Preliminary risks.

### Exit Criteria

- The request is understood.
- The scope is sufficiently clear.
- Blocking ambiguities have been resolved or explicitly escalated.
- Relevant project context has been identified.

### Human Approval

The human approves the Engineering Brief before proceeding.

---

## 3.2 Phase 2 — Specification

### Objective

Define the expected behavior and constraints in a precise and verifiable manner.

### Inputs

- Approved Engineering Brief.
- Existing specifications.
- Relevant project standards.

### Activities

1. Define functional requirements.
2. Define relevant non-functional requirements.
3. Describe expected scenarios.
4. Identify edge cases.
5. Describe error and failure behavior.
6. Define acceptance criteria.
7. Identify required tests.
8. Identify assumptions and exclusions.

### Output

**Engineering Specification**

The specification should contain:

- Context and objectives.
- Functional requirements.
- Non-functional requirements, when relevant.
- Business or technical rules.
- Expected scenarios.
- Error handling.
- Acceptance criteria.
- Constraints.
- Assumptions.
- Out-of-scope items.

Acceptance criteria should be objectively verifiable.

Given / When / Then is recommended for scenario-based requirements.

### Exit Criteria

- Requirements are sufficiently precise.
- Acceptance criteria are testable.
- Relevant edge cases are covered.
- Assumptions and exclusions are explicit.
- No unresolved ambiguity prevents implementation.

### Human Approval

The human approves the specification before technical design and planning are finalized.

---

## 3.3 Phase 3 — Technical Design

### Objective

Define the technical solution that satisfies the approved specification.

### Inputs

- Approved Engineering Specification.
- Existing architecture documentation.
- Existing source code.
- Project technical standards.

### Activities

1. Inspect the existing architecture.
2. Identify impacted components.
3. Define proposed changes.
4. Identify API and integration impacts.
5. Identify data model and migration impacts.
6. Evaluate security and performance implications.
7. Identify technical alternatives.
8. Document significant decisions.
9. Define the testing approach.

### Output

**Technical Design**

The design should contain, where applicable:

- Context.
- Goals and non-goals.
- Existing architecture.
- Proposed solution.
- Components impacted.
- Data model changes.
- API and integration changes.
- Security considerations.
- Performance considerations.
- Testing strategy.
- Risks and trade-offs.

**Architecture Decision Records (ADRs)** must be created for significant architectural decisions.

An ADR should include:

- Context.
- Decision.
- Alternatives considered.
- Consequences.
- Status.

Not every implementation change requires an ADR.

### Exit Criteria

- The solution satisfies the specification.
- Impacted components are identified.
- Important technical risks are understood.
- Significant decisions are documented.
- The design is consistent with project standards.

### Human Approval

The human approves significant technical decisions and the proposed design.

---

## 3.4 Phase 4 — Planning

### Objective

Translate the approved design into small, executable and verifiable implementation tasks.

### Inputs

- Approved Engineering Specification.
- Approved Technical Design.
- Project standards.

### Activities

1. Decompose the implementation into tasks.
2. Identify task dependencies.
3. Define expected results.
4. Identify impacted components and files where possible.
5. Define task-level verification criteria.
6. Identify implementation risks.
7. Determine execution order.

### Output

**Implementation Plan**

Each task must define:

- Unique identifier.
- Objective.
- Description.
- Related requirements.
- Expected result.
- Relevant components.
- Dependencies.
- Verification criteria.

Tasks should be sufficiently small to allow independent review.

The plan must not introduce new requirements or architectural decisions without returning to the appropriate phase.

### Exit Criteria

- All relevant implementation work is represented.
- Dependencies are explicit.
- Tasks are actionable.
- Verification criteria exist.
- The plan is consistent with the approved design.

### Human Approval

The human approves the implementation plan.

---

## 3.5 Phase 5 — Implementation

### Objective

Implement the approved solution while respecting specifications, technical design and project standards.

### Inputs

- Approved Engineering Specification.
- Approved Technical Design.
- Approved Implementation Plan.
- Applicable project instructions and skills.

### Activities

For each implementation task:

1. Load relevant context.
2. Inspect existing implementation patterns.
3. Confirm task scope.
4. Write the acceptance tests for the task's acceptance criteria and confirm that they fail.
5. Implement the required change until these tests pass, and add the other relevant tests.
6. Execute relevant local checks.
7. Analyze and resolve implementation failures.
8. Report changes and evidence.

### Output

- Source code changes.
- Automated tests.
- Necessary documentation updates.
- Implementation summary.
- Identified deviations or unresolved issues.

### Rules

- Implementation must remain within the approved scope.
- Existing conventions must be respected.
- Unnecessary refactoring must be avoided.
- New dependencies must be justified.
- Changes to approved specifications or designs must be escalated.
- Acceptance tests are written before the implementation and fail first, unless the reason they cannot is recorded.
- Tests must not be weakened simply to make a build pass.
- Existing unrelated modifications must be preserved.

### Exit Criteria

- Planned tasks are completed or explicitly reported as incomplete.
- Code and relevant tests have been created.
- Local verification has been executed.
- Deviations are documented.
- No unresolved implementation blocker remains.

### Human Approval

There is no separate approval gate after implementation. The changes are made available for review (typically as a pull request) and proceed directly to independent verification.

The human review of the code changes takes place at gate G5, together with the Verification Report, so that the human reviews the code once, with the verification evidence available.

---

## 3.6 Phase 6 — Verification

### Objective

Demonstrate that the implementation satisfies the specification and project quality requirements.

### Inputs

- Approved Engineering Specification.
- Technical Design.
- Implementation Plan.
- Source code changes.
- Automated tests.
- Project quality standards.

### Verification Dimensions

| Dimension | Examples |
|---|---|
| Static Analysis | Linting, formatting, static code analysis |
| Build | Compilation, packaging |
| Unit Testing | Component and unit behavior |
| Integration Testing | Database, API and external integrations |
| Acceptance Testing | Acceptance criteria validation |
| Security | Secrets, dependencies, vulnerabilities |
| Architecture | Compliance with architectural constraints |
| Regression | Existing behavior remains valid |

Verification depth must be proportional to change complexity and risk.

### Independence

Verification should be performed independently from implementation whenever practical.

The verification role must evaluate the actual changes and evidence rather than relying solely on the implementation agent's conclusions.

It also designs challenge tests from the specification alone, without relying on the implementation's tests, at the depth required by the risk tier (Testing Standards §2.1.2).

### Output

**Verification Report**

The report must include:

- Verification scope.
- Checks executed.
- Test results.
- Acceptance criteria status.
- Defects identified.
- Unresolved issues.
- Risks and limitations.
- Deviations and justifications.

### Exit Criteria

- Applicable automated checks have been executed.
- Acceptance criteria have been verified.
- Failures have been resolved or explicitly assessed.
- Residual risks are documented.
- Evidence is available for human review.

### Human Approval

The human reviews the code changes and the Verification Report together, then accepts or rejects them (gate G5).

A failed verification returns the work to the appropriate earlier phase.

---

## 3.7 Phase 7 — Delivery

### Objective

Prepare an approved engineering change for integration and delivery.

### Inputs

- Approved implementation.
- Accepted Verification Report.
- Project release and delivery standards.

### Activities

1. Review repository status.
2. Check documentation changes.
3. Validate configuration and migrations.
4. Prepare release notes where applicable.
5. Prepare pull request or integration changes.
6. Verify CI/CD requirements.
7. Document deployment considerations.
8. Document rollback considerations when relevant.

### Output

**Delivery Record**

The record should include:

- Change summary.
- Related requirements.
- Relevant implementation references.
- Verification evidence.
- Release notes.
- Migration considerations.
- Deployment considerations.
- Known limitations.
- Rollback considerations.

### Exit Criteria

- Required delivery artifacts are prepared.
- Required CI/CD checks are satisfied.
- The change has received the required human approval.
- The delivery status is traceable.

### Human Approval

The human authorizes integration and delivery according to project rules.

AI agents must not independently authorize production deployment.

---

# 4. Work Classification

All engineering requests must be classified before execution, by work type (§4.1–4.4) and by risk tier (§4.5).

## 4.1 Feature

A new capability or significant new behavior.

**Default lifecycle:** Full lifecycle.

## 4.2 Change

A modification to an existing capability.

**Default lifecycle:** Simplified Intake, Specification, Design when necessary, Planning, Implementation, Verification and Delivery.

## 4.3 Bug Fix

Correction of an existing defect.

**Default lifecycle:**

1. Reproduce the problem.
2. Analyze the root cause.
3. Define expected corrected behavior.
4. Plan the correction.
5. Implement the fix.
6. Add regression tests.
7. Verify the correction.
8. Prepare delivery.

A bug fix must not be considered complete without a reproducible verification strategy.

## 4.4 Technical Initiative

A cross-cutting technical evolution, migration, refactoring or architectural change.

**Default lifecycle:** Full lifecycle with more detailed analysis, architecture and planning.

Large initiatives may be divided into independently deliverable engineering increments.

## 4.5 Risk Tiers

Work classification describes the **nature** of the work. The risk tier describes its **potential impact**. Both are recorded in the Engineering Brief and confirmed by the human at G1.

The risk tier determines which approval gates, artefacts and verification level apply. This section is the single reference for lifecycle proportionality: other documents refer to it rather than defining their own rules.

### Tier criteria

Assign the **highest** tier whose criteria match. Any single criterion is sufficient.

| Tier | Name | Criteria |
|---|---|---|
| **R2** | High | Changes authentication, authorisation or another security boundary · Processes personal or sensitive data in a new way · Requires a data migration, a destructive operation or an irreversible change · Breaks a public API, event or data contract · Introduces a new technology, framework or significant external dependency · Changes the architecture or module/service boundaries · Changes production infrastructure or configuration · Has significant financial, legal or operational consequences on failure |
| **R1** | Standard | Not R2, and: affects several components · Changes an API, event or schema in a backward-compatible way · Adds a minor dependency · Changes user-visible behaviour significantly · Has a regression risk not fully covered by existing tests |
| **R0** | Low | None of the above, and all of: limited to one component · follows an existing pattern · easily reversible · no contract, data or security impact · no new dependency · behaviour covered by existing or new automated tests |

Rules:

- When in doubt, choose the higher tier.
- The human may raise the tier at any time. Lowering it requires a documented rationale approved by the human.
- If new information changes the tier during execution, the agent escalates. Moving to a higher tier reopens the gates and artefacts the new tier requires.
- A Technical Initiative is at least R1.

### Gates per tier

| Gate | R0 | R1 | R2 |
|---|---|---|---|
| G1 Brief | Single combined approval of the Lightweight Change Record (G1–G4) | Required (may be combined with G2 in one review) | Required |
| G2 Specification | Combined | Required | Required |
| G3 Design | Not required (rationale in the change record) | Required when a significant technical decision is made | Required, with ADRs |
| G4 Plan | Combined | Required | Required |
| G5 Code review + Verification | Required | Required | Required, plus a security reviewer when security-sensitive |
| G6 Delivery | Combined with G5 when there is no deployment prerequisite | Required | Required, with a documented rollback plan |

A **combined gate** is one explicit human approval that covers several gates. It must name every gate it covers (for example `G1+G2+G4`). Combining gates never removes the approval itself.

### Artefacts per tier

| Artefact | R0 | R1 | R2 |
|---|---|---|---|
| Lightweight Change Record | Required (replaces Brief, Specification and Plan) | — | — |
| Engineering Brief | — | Required | Required |
| Diagnostic Report (Bug Fix) | In the change record | Required | Required |
| Engineering Specification | — | Required | Required |
| Technical Design | — | When G3 applies | Required |
| ADR | — | Per significant decision | Per significant decision |
| Implementation Plan | — | Required | Required |
| Implementation Summary | Optional (may be the pull request description) | Required | Required |
| Verification Report | Required | Required | Required |
| Delivery Record | — (G6 combined with G5) | Required | Required |

### Verification per tier

| | R0 | R1 | R2 |
|---|---|---|---|
| Minimum verification level | Basic | Standard | Extended |
| Independence | Separate verification run with a fresh context | Separate agent instance | Separate agent instance, and the human reviews the evidence itself, not only the summary |

Acceptance criteria are verified at every tier. No tier allows an acceptance criterion to be left without evidence.

---

# 5. Human-in-the-Loop Governance

## 5.1 Responsibility Model

The human is accountable for the engineering outcome.

AI agents are responsible for executing explicitly assigned activities within approved boundaries.

| Activity | AI Agent | Human |
|---|---|---|
| Analyze request | Execute | Review |
| Draft specification | Execute | Approve |
| Propose architecture | Execute | Decide |
| Create implementation plan | Execute | Approve |
| Implement code | Execute | Review (at G5) |
| Execute tests | Execute | Review evidence |
| Perform independent verification | Execute | Accept or reject |
| Prepare delivery | Execute | Authorize |
| Production deployment | Assist where authorized | Authorize |

## 5.2 Mandatory Human Approval Points

Human approval is required at:

- Engineering Brief acceptance.
- Specification approval.
- Significant technical design decisions.
- Implementation Plan approval.
- Implementation review and verification acceptance (G5).
- Delivery authorization.

The gates that apply, and which of them may be combined, depend on the risk tier (§4.5). A gate is never skipped silently: a gate that does not apply is recorded as not applicable, with the tier that justifies it.

The human may delegate preparation and analysis, but not accountability.

## 5.3 Escalation Conditions

Agents must stop and request human intervention when:

- Requirements are ambiguous or contradictory.
- The implementation requires scope expansion.
- An architectural decision is necessary.
- A new external dependency is required and not authorized.
- Data migration or destructive operations are involved.
- Security-sensitive behavior is modified.
- Verification cannot establish correctness.
- Unexpected changes outside the approved scope are detected.
- A proposed action exceeds the agent's permissions.

---

# 6. Engineering Quality Framework

## 6.1 Definition of Done

A change is considered engineering-complete when all applicable conditions are satisfied:

1. The request and scope are documented.
2. Acceptance criteria are defined.
3. Technical design has been reviewed when necessary.
4. Planned implementation tasks are completed or deviations documented.
5. Code complies with project standards.
6. Relevant tests are implemented and executed.
7. Applicable quality and security checks pass.
8. Acceptance criteria have been verified.
9. Required documentation is updated.
10. Residual risks are identified.
11. Human review and approvals are completed.
12. Delivery preparation is complete.

Non-applicable items must be identified rather than silently ignored.

## 6.2 Quality Gates

Each lifecycle phase has an explicit exit gate.

A gate must evaluate evidence and deliverables, not merely task completion status.

A failed gate returns the change to the appropriate lifecycle phase.

## 6.3 Risk-Based Verification

Verification depth must be adapted to:

- Complexity.
- Impact.
- Security sensitivity.
- Data integrity.
- Public API compatibility.
- Operational criticality.
- Potential consequences of failure.

High-risk changes require stronger verification and more explicit human review.

The minimum verification level and the required independence for each risk tier are defined in §4.5.

---

# 7. Engineering Artifacts and Traceability

## 7.1 Standard Artifacts

| Artifact | Purpose |
|---|---|
| Engineering Brief | Qualify the request |
| Engineering Specification | Define expected behavior |
| Technical Design | Define the technical solution |
| ADR | Record significant architectural decisions |
| Implementation Plan | Define executable tasks |
| Source Code and Tests | Implement the solution |
| Verification Report | Demonstrate compliance |
| Delivery Record | Record delivery preparation and approval |

Not every change requires every artifact. The workflow determines which are mandatory.

## 7.2 Traceability

Engineering changes should maintain traceability across:

**Requirement → Specification → Design → Task → Code/Test → Verification → Delivery**

Traceability must be sufficient to answer:

- Why was this change made?
- Which requirements does it satisfy?
- Which components were modified?
- Which tests validate the change?
- What evidence demonstrates compliance?
- Who approved the change?

## 7.3 Source of Truth

Version-controlled project artifacts are the durable source of engineering knowledge.

AI conversations and temporary agent sessions are not authoritative project documentation.

When an important decision is made during a conversation, it must be transferred into the appropriate artifact.

---

# 8. AI Agent Operating Standards

All agents operating under this methodology must follow these rules.

## 8.1 Before Execution

Agents must:

- Identify the current lifecycle phase.
- Read applicable project instructions.
- Load relevant specifications and design documents.
- Understand the assigned task.
- Identify execution constraints.
- Confirm that required approvals exist.

## 8.2 During Execution

Agents must:

- Stay within the assigned scope.
- Prefer existing project conventions.
- Avoid unnecessary modifications.
- Preserve unrelated work.
- Execute relevant verification.
- Report unexpected findings.
- Request approval when necessary.

## 8.3 After Execution

Agents must provide:

- Summary of work performed.
- Files or components modified.
- Tests and checks executed.
- Results and evidence.
- Deviations from the plan.
- Known limitations.
- Required follow-up actions.

Agents must never claim a test or validation succeeded if it was not actually executed.

## 8.4 Model Independence

The methodology must not depend on a specific AI model or provider.

Model-specific configuration, tool compatibility and agent orchestration belong to the implementation layer, not the methodological core.

---

# 9. Continuous Engineering Improvement

The methodology must be continuously improved based on engineering evidence.

Improvement inputs include:

- Implementation failures.
- Verification failures.
- Defects discovered after delivery.
- Agent misinterpretations.
- Repeated human interventions.
- Process bottlenecks.
- Unnecessary documentation.
- Security and quality findings.

Possible improvements include:

- Updating standards.
- Improving templates.
- Refining workflows.
- Creating or improving agent skills.
- Adding automated controls.
- Updating the methodology itself.

Changes to the methodology must be versioned and documented.

A local incident must not automatically result in a global rule. Improvements should be evaluated for their broader applicability.

---

# 10. Metrics and Continuous Assessment

The following indicators are recommended:

| Metric | Definition |
|---|---|
| First-pass verification rate | Changes accepted without returning to implementation |
| Rework rate | Work requiring significant reimplementation |
| Acceptance coverage | Acceptance criteria with recorded verification evidence |
| Escaped defects | Defects discovered after delivery |
| Change failure rate | Delivered changes causing incidents or rollbacks |
| Engineering lead time | Time from engineering intake to delivery |
| Agent intervention rate | Unplanned human interventions during agent execution |

Metrics must be collected consistently before targets are introduced. `tooling/check_artefacts.py metrics` computes them from the artefacts' metadata, so that collection requires no extra reporting effort.

Productivity must not be evaluated solely through code volume, token consumption or number of agent tasks.

Quality, maintainability and delivery reliability remain primary objectives.

---

# 11. Methodology Governance

## 11.1 Methodology Ownership

The methodology has a single maintained reference version.

Project-specific adaptations must be documented.

## 11.2 Versioning

The methodology follows semantic versioning principles:

- Major: fundamental lifecycle or governance changes.
- Minor: new practices, phases or substantial capabilities.
- Patch: clarifications and non-breaking corrections.

## 11.3 Project Adoption

Each project adopting the methodology must define:

- Applicable engineering standards.
- Technical architecture.
- Required verification levels.
- Delivery constraints.
- Agent operating instructions, in a project instruction file at the repository root (`templates/AGENTS.md`).
- The adopted stack profile (`standards/stacks/`).
- Approvers and automated checks (`tooling/`).
- Project-specific exceptions.

Project rules may strengthen controls but should not weaken core human accountability and verification principles without an explicit, documented decision.

---

# 12. Initial Adoption Strategy

The methodology should be adopted incrementally.

### Stage 1 — Foundation

- Establish project instructions (`AGENTS.md`).
- Adopt standard engineering artifacts.
- Define project quality standards and the stack profile.
- Configure the automated artefact checks, `CODEOWNERS` and required reviews (`tooling/README.md`).
- Configure the agent execution environment: sandbox, network allowlist, tool permissions (Security Standards §11.4).

### Stage 2 — Workflow Adoption

- Apply the lifecycle to real engineering changes.
- Use the four work classifications.
- Enforce approval gates.
- Maintain traceability.

### Stage 3 — Agent Enablement

- Define agent responsibilities.
- Create reusable engineering skills.
- Automate repeatable activities.
- Introduce independent verification.

### Stage 4 — Continuous Improvement

- Collect quality and productivity metrics (`tooling/check_artefacts.py metrics`).
- Analyze process friction.
- Improve templates and workflows.
- Version the methodology.

---

# 13. Final Methodological Rule

The fundamental rule of the AI-Native Engineering Methodology is:

**AI agents may accelerate engineering execution, but engineering correctness must be established through specifications, controlled implementation, independent verification and human accountability.**

The methodology is successful when it produces software that is understandable, maintainable, testable, traceable and reliable, regardless of which AI model or development tool is used.