# Engineering Lifecycle Workflow

**Document:** `workflows/ENGINEERING-LIFECYCLE.md`  
**Version:** 1.0  
**Status:** Draft  
**Scope:** End-to-end engineering workflow

## 1. Purpose

This document defines the operational workflow used to execute engineering work under the AI-Native Engineering methodology.

It describes how an engineering request moves through the lifecycle, how the appropriate activities are selected, how agents collaborate, and where human approval is required.

The workflow orchestrates the phases defined in the methodology and governed by the Phase Contracts.

It does not replace the phase contracts or the Agent Operating Model.

## 2. Workflow Principles

The workflow follows these principles:

- Every engineering activity starts with an identified request.
- Work classification determines the appropriate lifecycle path.
- Each phase must satisfy its entry and exit conditions.
- Agents operate within their assigned responsibilities and permissions.
- Human approval gates cannot be bypassed.
- Deliverables are persisted as engineering artefacts.
- Work can return to an earlier phase when verification or review identifies issues.
- The workflow must preserve traceability throughout execution.

## 3. Workflow Overview

```mermaid
flowchart TD
    A[Engineering Request] --> B[Intake & Analysis]
    B --> C{Human approval G1}
    C -->|Approved| D[Specification]
    C -->|Rejected / Clarification| B
    D --> E{Human approval G2}
    E -->|Approved| F[Technical Design]
    E -->|Changes required| D
    F --> G{Design approval G3}
    G -->|Approved| H[Planning]
    G -->|Changes required| F
    H --> I{Plan approval G4}
    I -->|Approved| J[Implementation]
    I -->|Changes required| H
    J --> K[Verification]
    K --> L{Verification passed?}
    L -->|No| M[Rework / Escalation]
    L -->|Yes| N{Human approval G5<br/>code review + Verification Report}
    N -->|Approved| O[Delivery Preparation]
    N -->|Changes required| M
    M -->|Implementation defect| J
    M -->|Planning issue| H
    M -->|Design issue| F
    M -->|Specification gap| D
    M -->|Scope or intent issue| B
    O --> P{Delivery approval G6}
    P -->|Approved| Q[Delivery Record]
    P -->|Rejected| O
```

The diagram represents the full Feature lifecycle. Rework is routed to the phase where the issue originates (see Section 6.3); returning to an earlier phase requires the corresponding gate to be passed again. Other work classifications may use a reduced path as described in Section 5.

## 4. Workflow Execution

### 4.1 Request Intake

**Objective:** Establish a clear understanding of the requested engineering work.

The Engineering Orchestrator receives the request and assigns an identifier.

The Intake Analyst:

1. Reviews the request and available context.
2. Identifies the problem, expected outcome, and constraints.
3. Identifies missing or ambiguous information.
4. Determines the proposed work classification.
5. Identifies dependencies, risks, and relevant stakeholders.
6. Produces an Engineering Brief.

**Output:** Engineering Brief.

**Gate G1:** Human approval of the Engineering Brief and proposed work classification.

If the request is unclear, the workflow pauses until clarification is obtained.

### 4.2 Specification

**Objective:** Translate the approved request into explicit, testable requirements.

The Specification Engineer:

1. Reviews the approved Engineering Brief.
2. Identifies functional and non-functional requirements.
3. Defines acceptance criteria.
4. Identifies edge cases and constraints.
5. Checks consistency and completeness.
6. Produces the Engineering Specification.

Requirements and acceptance criteria must have stable identifiers.

**Output:** Engineering Specification.

**Gate G2:** Human approval of the specification.

The workflow must not proceed to implementation planning until the specification is sufficiently clear and approved.

### 4.3 Technical Design

**Objective:** Define an appropriate technical solution.

The Technical Architect:

1. Reviews the specification and existing architecture.
2. Identifies affected components and interfaces.
3. Evaluates relevant technical alternatives.
4. Identifies security, performance, operational, and migration concerns.
5. Documents significant decisions as ADRs.
6. Produces the Technical Design.

A separate Technical Design may be unnecessary for small changes where the existing architecture provides a clear solution. The rationale must still be recorded when relevant.

**Output:** Technical Design and applicable ADRs.

**Gate G3:** Human approval of significant technical decisions and the proposed design.

### 4.4 Planning

**Objective:** Translate the approved design into a controlled implementation plan.

The Planning Engineer:

1. Breaks the work into implementation tasks.
2. Defines task dependencies and execution order.
3. Links tasks to requirements and acceptance criteria.
4. Identifies expected code and test changes.
5. Identifies risks and verification activities.
6. Produces the Implementation Plan.

Tasks must be small enough to implement and verify independently whenever practical.

**Output:** Implementation Plan.

**Gate G4:** Human approval of the implementation plan.

### 4.5 Implementation

**Objective:** Implement the approved solution without exceeding its scope.

The Implementation Engineer:

1. Reviews the approved specification, design, and plan.
2. Loads the required project context.
3. Implements the assigned tasks incrementally.
4. Creates or updates automated tests.
5. Runs relevant local checks.
6. Records implementation decisions and deviations.
7. Produces an implementation summary.

The agent must not silently expand the scope or introduce unauthorized dependencies.

Any material deviation from the approved specification or design must be escalated.

**Output:** Source changes, tests, and implementation summary.

Implementation can be performed through multiple controlled iterations.

### 4.6 Verification

**Objective:** Establish whether the implementation satisfies the approved requirements.

The Verification Engineer:

1. Reviews the specification and acceptance criteria.
2. Reviews the implementation and associated tests.
3. Executes the applicable verification activities.
4. Checks functional behavior and regression risks.
5. Reviews relevant quality and security checks.
6. Records execution results and evidence.
7. Identifies failures, limitations, and residual risks.
8. Produces a Verification Report.

Verification must distinguish between:

- Checks actually executed.
- Checks not executed.
- Checks that passed.
- Checks that failed.
- Checks that could not be completed.

The agent must never report a successful test or check without execution evidence.

**Output:** Verification Report.

**Gate G5:** Human review of the code changes (typically the pull request) and approval of the verification results.

There is no separate gate between Implementation and Verification: the human reviews the code once, at G5, with the verification evidence available.

If verification fails, the workflow enters the rework process.

### 4.7 Delivery

**Objective:** Prepare and record a verified engineering change.

The Delivery Coordinator:

1. Reviews the approved Verification Report.
2. Checks that required artefacts are complete.
3. Confirms that known limitations and risks are documented.
4. Prepares the delivery summary.
5. Identifies any required release or deployment activities.
6. Produces the Delivery Record.

**Output:** Delivery Record.

**Gate G6:** Human approval of delivery readiness.

Production deployment remains subject to the organization's deployment and release processes. It is not performed autonomously by the agent workflow.

## 5. Work Classification and Lifecycle Paths

The orchestrator selects the lifecycle path according to the approved work classification and risk tier.

The work type selects the workflow. The risk tier (R0, R1, R2) selects the gates, artefacts and verification level within that workflow, as defined in [Methodology §4.5 — Risk Tiers](../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md#45-risk-tiers).

### 5.1 Feature

A Feature normally follows the complete lifecycle:

Intake → Specification → Technical Design → Planning → Implementation → Verification → Delivery.

All relevant approval gates apply.

### 5.2 Change

A Change follows a proportionate lifecycle.

Typical path:

Intake → Specification → Design (if required) → Planning → Implementation → Verification → Delivery.

The workflow may simplify or combine activities when the change is limited and well understood.

The reason for any omitted activity must be documented.

### 5.3 Bug Fix

A Bug Fix focuses on diagnosis, correction, and regression prevention.

Typical path:

1. Intake and classification.
2. Reproduction of the defect.
3. Diagnostic analysis.
4. Definition of expected behavior and acceptance criteria.
5. Correction planning.
6. Implementation.
7. Regression verification.
8. Delivery preparation.

A separate technical design may be unnecessary for a straightforward correction.

If the investigation reveals a broader architectural issue or scope expansion, the work must be reassessed and potentially reclassified.

### 5.4 Technical Initiative

A Technical Initiative may require deeper investigation and design before implementation.

Typical path:

Intake → Technical Analysis → Technical Design → Planning → Incremental Implementation → Verification → Delivery.

The initiative may be divided into smaller engineering changes, each with its own implementation and verification cycle.

## 6. Rework and Failure Handling

A workflow must support controlled rework without losing traceability.

### 6.1 Specification or Design Issues

If an issue is identified before implementation:

- Return to the relevant phase.
- Update the affected artefacts.
- Re-evaluate impacted decisions.
- Obtain the required approval again.

### 6.2 Implementation Issues

If implementation reveals a problem:

- Stop the affected task when necessary.
- Record the issue and its impact.
- Escalate scope or design changes.
- Update the implementation plan when approved.
- Resume implementation within the revised scope.

### 6.3 Verification Failure

When verification fails:

1. Record the failed checks and evidence.
2. Identify the affected requirements and tasks.
3. Determine whether the issue is an implementation defect, specification gap, design issue, or environment limitation.
4. Route the work to the appropriate phase.
5. Re-implement or correct the relevant artefacts.
6. Re-run the affected verification activities.
7. Produce an updated Verification Report.

A failed verification must never be converted into a successful result by simply omitting the failing check.

### 6.4 Blocked Execution

If an agent cannot proceed because of missing permissions, unavailable dependencies, insufficient context, or external constraints:

- Stop the affected activity.
- Record the blocking reason.
- Identify the required human decision or action.
- Resume only when the blocker has been resolved.

## 7. Approval Gates

| Gate | Approval | Required evidence |
|---|---|---|
| G1 | Engineering Brief | Scope, classification, constraints |
| G2 | Specification | Requirements and acceptance criteria |
| G3 | Technical Design | Design and significant technical decisions |
| G4 | Implementation Plan | Tasks, dependencies, and verification approach |
| G5 | Implementation review and Verification | Code changes (pull request), Verification Report and evidence |
| G6 | Delivery | Delivery readiness and Delivery Record |

Which gates apply, and which may be combined into one approval, depends on the risk tier (Methodology §4.5). At R0, G1, G2 and G4 are approved together on the Lightweight Change Record, and G6 may be combined with G5.

Approval must be explicit and attributable to a human owner.

An agent cannot approve its own work on behalf of the human owner.

## 8. Workflow State

The orchestrator maintains an explicit state for each engineering request.

Recommended states:

- `NEW`
- `IN_ANALYSIS`
- `AWAITING_G1_APPROVAL`
- `IN_SPECIFICATION`
- `AWAITING_G2_APPROVAL`
- `IN_DESIGN`
- `AWAITING_G3_APPROVAL`
- `IN_PLANNING`
- `AWAITING_G4_APPROVAL`
- `IN_IMPLEMENTATION`
- `IN_VERIFICATION`
- `AWAITING_G5_APPROVAL`
- `IN_DELIVERY_PREPARATION`
- `AWAITING_G6_APPROVAL`
- `BLOCKED`
- `REWORK_REQUIRED`
- `COMPLETED`
- `CANCELLED`

The state must reflect the actual workflow status and must not imply that an approval or activity has occurred when it has not.

## 9. Traceability

Each workflow execution must preserve the relationship between:

- Engineering request.
- Engineering Brief.
- Requirements and acceptance criteria.
- Technical Design and ADRs.
- Implementation tasks.
- Code changes and tests.
- Verification results.
- Delivery Record.
- Human approvals and documented decisions.

Artefacts must be versioned and linked through stable identifiers.

Agent conversations are not considered authoritative engineering records.

## 10. Workflow Completion Criteria

An engineering workflow is considered completed when:

- The approved scope has been addressed.
- Required engineering artefacts are available.
- Implementation tasks are completed or documented as outstanding.
- Applicable verification activities have been executed.
- Verification results and residual risks are documented.
- Required human approvals have been obtained.
- The Delivery Record is complete.
- Any follow-up work is explicitly identified.

Completion does not necessarily mean production deployment.

## 11. Related Documents

- `../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md`
- `../contracts/PHASE-CONTRACTS.md`
- `../operating-model/AGENT-OPERATING-MODEL.md`
- `../templates/README.md`
- `../templates/ENGINEERING-BRIEF.md`
- `../templates/ENGINEERING-SPECIFICATION.md`
- `../templates/TECHNICAL-DESIGN.md`
- `../templates/IMPLEMENTATION-PLAN.md`
- `../templates/VERIFICATION-REPORT.md`
- `../templates/DELIVERY-RECORD.md`

## 12. Evolution

This workflow is expected to evolve as the methodology is applied to real engineering work.

Changes must preserve consistency with the core methodology, phase contracts, and agent operating model.