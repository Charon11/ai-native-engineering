# Technical Initiative Workflow

**Document:** `workflows/TECHNICAL-INITIATIVE-WORKFLOW.md`  
**Version:** 1.0  
**Status:** Draft  
**Work Type:** Technical Initiative

## 1. Purpose

This workflow defines how significant technical improvements and structural engineering initiatives are investigated, designed, planned, and delivered.

A Technical Initiative addresses a technical objective that may span multiple components, systems, or engineering iterations.

Examples include:

- Architectural modernization.
- Framework or platform upgrades.
- Technical debt reduction.
- Infrastructure or deployment improvements.
- Performance and scalability initiatives.
- Security architecture improvements.
- Major internal refactoring.
- Cross-cutting engineering standards.

The workflow emphasizes technical investigation, explicit trade-offs, incremental execution, and measurable outcomes.

## 2. Entry Conditions

A Technical Initiative can start when:

- A technical problem or improvement opportunity has been identified.
- The expected technical outcome can be described.
- A Human Owner has been identified.
- Relevant system and architecture context is available or can be requested.

The initial request may describe a problem rather than a predefined solution.

**Risk tier.** The risk tier (R0, R1, R2) is proposed in the Engineering Brief and confirmed at G1. It determines which gates, artefacts and verification level apply in this workflow ([Methodology §4.5](../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md#45-risk-tiers)). A Technical Initiative is at least R1. Each increment may be assessed separately, but never below the tier of the initiative without a documented decision.

## 3. Workflow

### Step 1 — Intake and Technical Assessment

The Intake Analyst:

- Describes the technical problem or opportunity.
- Identifies affected systems and components.
- Collects available technical evidence.
- Identifies constraints and dependencies.
- Evaluates risks and expected impact.
- Defines initial objectives and exclusions.
- Proposes the Technical Initiative classification.

**Output:** Engineering Brief.

**Approval:** G1 — Engineering Brief.

### Step 2 — Technical Investigation

The Technical Architect leads the investigation.

Activities may include:

- Current-state architecture analysis.
- Dependency and integration analysis.
- Codebase and configuration assessment.
- Performance or reliability investigation.
- Security and operational assessment.
- Identification of technical constraints.
- Evaluation of alternative approaches.
- Estimation of complexity and migration risks.

The investigation must distinguish:

- Confirmed facts.
- Assumptions.
- Open questions.
- Risks.
- Recommendations.

The investigation must not silently commit the project to a particular solution.

### Step 3 — Target State and Technical Specification

The Specification Engineer and Technical Architect collaborate to define:

- Technical objectives.
- Expected target state.
- Functional implications, if any.
- Non-functional requirements.
- Constraints and compatibility requirements.
- Measurable acceptance criteria.
- Migration and transition expectations.
- Success indicators.

The specification should define what constitutes a successful initiative, even when the work is primarily internal or infrastructural.

**Approval:** G2 — Engineering Specification.

### Step 4 — Technical Design

The Technical Architect:

- Defines the proposed target architecture.
- Evaluates viable alternatives.
- Documents significant trade-offs.
- Identifies affected components and interfaces.
- Defines migration and transition strategy.
- Evaluates operational and security implications.
- Identifies rollback or recovery considerations.
- Documents significant decisions through ADRs.

For substantial initiatives, the design should explicitly describe the current state and target state.

**Approval:** G3 — Technical Design and ADRs.

### Step 5 — Initiative Planning

The Planning Engineer:

- Breaks the initiative into deliverable increments.
- Identifies dependencies and sequencing.
- Defines milestones where useful.
- Identifies technical prerequisites.
- Defines validation activities for each increment.
- Identifies migration and rollout constraints.
- Establishes measurable completion criteria.

The plan should avoid creating a single large implementation task for a broad initiative.

**Approval:** G4 — Implementation Plan.

### Step 6 — Incremental Implementation

The Implementation Engineer executes the approved plan in controlled increments.

Each increment must:

- Have a clearly defined scope.
- Reference the relevant initiative requirements.
- Be independently reviewable where practical.
- Include applicable tests and verification.
- Document deviations and newly discovered constraints.

Where an increment can be represented as a separate Change or Feature, the corresponding workflow may be used.

The parent Technical Initiative retains overall coordination and traceability.

**Approval:** No separate gate. The code changes are reviewed by the human at G5, together with the Verification Report.

### Step 7 — Increment Verification

The Verification Engineer verifies each increment according to its scope and risk.

Verification may include:

- Automated tests.
- Integration and compatibility tests.
- Performance measurements.
- Security checks.
- Migration validation.
- Operational readiness checks.
- Architecture conformance.

Each increment must have recorded verification evidence.

Failed verification returns the affected increment to the appropriate rework activity.

### Step 8 — Initiative-Level Verification

After the planned increments are complete, the Verification Engineer evaluates the overall initiative.

The assessment checks:

- Target-state objectives.
- Cross-component integration.
- System-wide compatibility.
- Operational behavior.
- Residual technical debt or known limitations.
- Achievement of defined success indicators.

**Approval:** G5 — Code review and Initiative Verification Report.

### Step 9 — Delivery and Closure

The Delivery Coordinator:

- Reviews all increment records.
- Confirms the overall initiative objectives.
- Checks required documentation and approvals.
- Records outstanding work and residual risks.
- Documents operational or maintenance implications.
- Produces the final Delivery Record.

**Approval:** G6 — Delivery readiness.

A Technical Initiative may be completed without a production deployment, depending on its nature.

## 4. Initiative Management

### 4.1 Parent and Child Work

A Technical Initiative may contain multiple child engineering work items.

For example:

```text
Technical Initiative
├── Change A: Upgrade shared framework
├── Change B: Migrate service configuration
├── Feature C: Introduce new observability capability
└── Change D: Remove deprecated integration
```

Each child work item must have:

- Its own identifier.
- A clearly defined scope.
- A link to the parent initiative.
- Applicable engineering artefacts.
- Verification evidence.
- A recorded completion status.

Child items may follow Feature, Change, or Bug Fix workflows where appropriate.

### 4.2 Incremental Progress

The initiative must remain traceable as increments are delivered.

The parent Implementation Plan should be updated when:

- New dependencies are discovered.
- Priorities within the approved technical scope change.
- An increment is blocked.
- A technical assumption is invalidated.
- A significant design decision changes.

Material changes require Human Owner review.

## 5. Technical Initiative-Specific Considerations

The workflow should consider:

- Current and target architecture.
- Compatibility across system boundaries.
- Migration complexity.
- Deployment and rollback strategy.
- Operational impact.
- Long-term maintainability.
- Security and compliance constraints.
- Resource and infrastructure implications.
- Dependent teams and systems.
- Technical success indicators.

## 6. Reclassification

A Technical Initiative may be split or reclassified when:

- An identified increment becomes an independent Feature or Change.
- A specific defect requires a Bug Fix.
- The initiative is smaller than initially assessed.
- The technical scope expands materially.
- The original objective is no longer valid.

The Human Owner approves changes to the initiative structure and scope.

## 7. Completion Criteria

The Technical Initiative workflow is complete when:

- The technical objectives are addressed or explicitly documented as incomplete.
- The target state is evaluated against the approved specification.
- All planned increments have a recorded status.
- Applicable verification evidence is available.
- Significant technical decisions are documented.
- Residual risks and follow-up work are recorded.
- Required approvals are obtained.
- The final Delivery Record is complete.

## 8. Related Documents

- `ENGINEERING-LIFECYCLE.md`
- `FEATURE-WORKFLOW.md`
- `CHANGE-WORKFLOW.md`
- `BUG-FIX-WORKFLOW.md`
- `../contracts/PHASE-CONTRACTS.md`
- `../operating-model/AGENT-OPERATING-MODEL.md`
- `../templates/ENGINEERING-BRIEF.md`
- `../templates/ENGINEERING-SPECIFICATION.md`
- `../templates/TECHNICAL-DESIGN.md`
- `../templates/IMPLEMENTATION-PLAN.md`
- `../templates/VERIFICATION-REPORT.md`
- `../templates/DELIVERY-RECORD.md`