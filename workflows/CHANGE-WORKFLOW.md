# Change Workflow

**Document:** `workflows/CHANGE-WORKFLOW.md`  
**Version:** 1.0  
**Status:** Draft  
**Work Type:** Change

## 1. Purpose

This workflow defines how modifications to existing software behavior or implementation are handled.

A Change modifies an existing capability without necessarily introducing an entirely new feature.

The workflow uses a proportionate engineering approach based on scope, complexity, and risk.

## 2. Entry Conditions

A Change workflow can start when:

- An existing system behavior or implementation has been identified for modification.
- The expected outcome can be described.
- A Human Owner has been identified.
- The affected project context is available or can be requested.

**Risk tier.** The risk tier (R0, R1, R2) is proposed in the Engineering Brief and confirmed at G1. It determines which gates, artefacts and verification level apply in this workflow ([Methodology §4.5](../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md#45-risk-tiers)). The impact assessment below is what determines the risk tier.

## 3. Impact Assessment

During Intake and Analysis, the Intake Analyst evaluates:

- Affected components and interfaces.
- Existing behavior that must be preserved.
- Dependencies and integration points.
- Data compatibility and migration implications.
- Security and operational impact.
- Potential regression areas.
- Scope and implementation complexity.

The assessment determines the risk tier, and therefore whether the Change follows the R0 lightweight path (Lightweight Change Record) or the R1/R2 path.

**Output:** Engineering Brief with impact assessment.

**Approval:** G1 — Engineering Brief and classification.

## 4. Workflow

### Step 1 — Specification

The Specification Engineer:

- Describes the current behavior where relevant.
- Defines the expected new behavior.
- Identifies behavior that must remain unchanged.
- Defines acceptance criteria.
- Identifies compatibility and regression requirements.

A complete specification may be unnecessary for a very small Change, but expected behavior and verification criteria must remain explicit.

**Approval:** G2 — Specification or documented lightweight equivalent.

### Step 2 — Technical Design

The Technical Architect evaluates whether a separate design is needed.

A lightweight design is generally sufficient when:

- The change follows established architecture.
- No significant architectural decision is introduced.
- No sensitive data or security boundary is affected.
- The impact is limited and well understood.

A full design and ADRs are required when the Change introduces significant technical decisions, complex dependencies, or material architectural impact.

**Approval:** G3 when a significant design decision is involved.

If design is not required, the rationale must be recorded.

### Step 3 — Planning

The Planning Engineer:

- Identifies the affected code and configuration.
- Defines implementation tasks.
- Identifies required tests.
- Defines regression coverage.
- Records dependencies and risks.

The plan may be lightweight for a small Change.

**Approval:** G4 — Implementation Plan or documented lightweight equivalent.

### Step 4 — Implementation

The Implementation Engineer:

- Modifies the existing implementation.
- Preserves unrelated behavior.
- Updates automated tests.
- Avoids unrelated refactoring.
- Documents any discovered scope or design issue.

Changes should remain focused and reviewable.

**Approval:** No separate gate. The code changes are reviewed by the human at G5, together with the Verification Report.

### Step 5 — Verification

The Verification Engineer:

- Verifies the changed behavior.
- Checks relevant existing behavior for regressions.
- Executes applicable automated tests.
- Reviews relevant quality and security checks.
- Records evidence and limitations.

Verification depth must reflect the impact assessment.

**Approval:** G5 — Code review and Verification Report.

### Step 6 — Delivery

The Delivery Coordinator:

- Confirms the scope and verification results.
- Checks required artefacts.
- Records known limitations.
- Prepares the Delivery Record.
- Identifies release or deployment prerequisites.

**Approval:** G6 — Delivery readiness.

## 5. Change-Specific Considerations

The impact assessment should explicitly consider:

- Backward compatibility.
- API or event contract changes.
- Database schema and data compatibility.
- Configuration changes.
- Existing integrations.
- Regression risks.
- Operational behavior.
- Rollback or recovery options.

A Change that breaks compatibility or requires a migration must be treated according to the corresponding risk, not merely its original classification.

## 6. Scope Control

The workflow must prevent unrelated modifications from being introduced during implementation.

If the agent identifies an opportunity for refactoring or improvement outside the approved scope:

- Record the observation.
- Do not implement it automatically.
- Propose a separate Change or Technical Initiative when appropriate.

## 7. Reclassification

Reclassification must be considered when:

- The Change introduces substantial new functionality.
- Investigation reveals an existing defect as the actual problem.
- The modification requires broad architectural or technical work.
- The scope or risk becomes materially larger than initially assessed.

The Human Owner approves the revised classification.

## 8. Completion Criteria

The Change workflow is complete when:

- The approved modification is implemented.
- Existing behavior that must be preserved has been considered.
- Applicable acceptance criteria are verified.
- Regression checks have been executed.
- Required approvals are obtained.
- Limitations and risks are documented.
- The Delivery Record is complete.

## 9. Related Documents

- `ENGINEERING-LIFECYCLE.md`
- `FEATURE-WORKFLOW.md`
- `../contracts/PHASE-CONTRACTS.md`
- `../operating-model/AGENT-OPERATING-MODEL.md`
- `../templates/ENGINEERING-BRIEF.md`
- `../templates/ENGINEERING-SPECIFICATION.md`
- `../templates/TECHNICAL-DESIGN.md`
- `../templates/IMPLEMENTATION-PLAN.md`
- `../templates/VERIFICATION-REPORT.md`
- `../templates/DELIVERY-RECORD.md`