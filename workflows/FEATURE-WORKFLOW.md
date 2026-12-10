# Feature Workflow

**Document:** `workflows/FEATURE-WORKFLOW.md`  
**Version:** 1.0  
**Status:** Draft  
**Work Type:** Feature

## 1. Purpose

This workflow defines how new functionality is engineered using the AI-Native Engineering methodology.

A Feature introduces new behavior, capabilities, or user-facing functionality into an existing software system.

The workflow normally follows the complete engineering lifecycle.

## 2. Entry Conditions

A Feature workflow can start when:

- An engineering request has been submitted.
- The expected business or technical outcome can be described.
- A Human Owner has been identified.
- Relevant project context is accessible or can be requested.

The request does not need to contain a complete technical solution. Defining that solution is part of the workflow.

**Risk tier.** The risk tier (R0, R1, R2) is proposed in the Engineering Brief and confirmed at G1. It determines which gates, artefacts and verification level apply in this workflow ([Methodology §4.5](../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md#45-risk-tiers)). A Feature is normally R1 or R2. A very small, isolated Feature may be R0 when it matches every R0 criterion.

## 3. Workflow

### Step 1 — Intake and Analysis

The Intake Analyst:

- Clarifies the expected outcome.
- Identifies users or systems affected.
- Defines the initial scope and exclusions.
- Identifies constraints, dependencies, and risks.
- Proposes the Feature classification.
- Produces the Engineering Brief.

**Approval:** G1 — Engineering Brief.

### Step 2 — Specification

The Specification Engineer:

- Defines functional requirements.
- Defines relevant non-functional requirements.
- Identifies normal, alternative, and error scenarios.
- Defines measurable acceptance criteria.
- Identifies compatibility and backward-compatibility expectations.
- Identifies requirements requiring clarification.

Each requirement and acceptance criterion receives a stable identifier.

**Approval:** G2 — Engineering Specification.

### Step 3 — Technical Design

The Technical Architect:

- Reviews the current architecture and affected components.
- Identifies integration points and data flows.
- Evaluates relevant technical alternatives.
- Defines the proposed solution.
- Identifies security, performance, scalability, and operational concerns.
- Documents significant decisions through ADRs.

A design review must consider maintainability and consistency with existing engineering standards.

**Approval:** G3 — Technical Design and significant ADRs.

### Step 4 — Planning

The Planning Engineer:

- Breaks the Feature into implementation tasks.
- Establishes dependencies and execution order.
- Links tasks to requirements and acceptance criteria.
- Identifies expected code and test changes.
- Defines the verification strategy.
- Identifies incremental delivery opportunities.

**Approval:** G4 — Implementation Plan.

### Step 5 — Implementation

The Implementation Engineer:

- Implements the approved tasks incrementally.
- Follows existing project conventions.
- Adds or updates automated tests.
- Keeps changes within the approved scope.
- Reports deviations and blockers.
- Produces an implementation summary.

Implementation should favor independently verifiable increments.

**Approval:** No separate gate. The code changes are reviewed by the human at G5, together with the Verification Report.

### Step 6 — Verification

The Verification Engineer:

- Verifies all applicable acceptance criteria.
- Executes relevant automated tests.
- Checks regression risks.
- Reviews relevant quality and security checks.
- Records evidence and outstanding limitations.

**Approval:** G5 — Code review and Verification Report.

### Step 7 — Delivery

The Delivery Coordinator:

- Checks required artefacts and approvals.
- Prepares the delivery summary.
- Documents residual risks and known limitations.
- Identifies release and deployment prerequisites.
- Produces the Delivery Record.

**Approval:** G6 — Delivery readiness.

## 4. Feature-Specific Considerations

The following topics should be evaluated when relevant:

- User experience and usability.
- API and integration compatibility.
- Data model changes.
- Security and authorization.
- Performance and scalability.
- Observability and operational support.
- Configuration and feature flags.
- Documentation and support requirements.
- Migration and rollback strategy.

Not every Feature requires every consideration. Applicability must be assessed rather than assumed.

## 5. Incremental Delivery

A Feature may be split into smaller increments when this reduces risk or enables earlier verification.

Each increment must:

- Have a clear scope.
- Be traceable to approved requirements.
- Be independently verifiable where practical.
- Preserve the integrity of the overall solution.

Splitting implementation does not automatically authorize partial production delivery.

## 6. Reclassification

Reclassification must be considered when:

- The Feature is discovered to be a small modification of existing behavior.
- The request is actually a defect correction.
- The work expands into a broader technical initiative.
- The scope or risk changes materially.

The Human Owner approves the new classification and any resulting workflow changes.

## 7. Completion Criteria

The Feature workflow is complete when:

- Approved requirements are addressed.
- Applicable acceptance criteria are verified.
- Required technical decisions are documented.
- Implementation and tests are available.
- Verification evidence is recorded.
- Known limitations and risks are documented.
- Required human approvals are obtained.
- The Delivery Record is complete.

## 8. Related Documents

- `ENGINEERING-LIFECYCLE.md`
- `CHANGE-WORKFLOW.md`
- `BUG-FIX-WORKFLOW.md`
- `TECHNICAL-INITIATIVE-WORKFLOW.md`
- `../contracts/PHASE-CONTRACTS.md`
- `../operating-model/AGENT-OPERATING-MODEL.md`
- `../templates/ENGINEERING-BRIEF.md`
- `../templates/ENGINEERING-SPECIFICATION.md`
- `../templates/TECHNICAL-DESIGN.md`
- `../templates/IMPLEMENTATION-PLAN.md`
- `../templates/VERIFICATION-REPORT.md`
- `../templates/DELIVERY-RECORD.md`