# Bug Fix Workflow

**Document:** `workflows/BUG-FIX-WORKFLOW.md`  
**Version:** 1.0  
**Status:** Draft  
**Work Type:** Bug Fix

## 1. Purpose

This workflow defines how software defects are investigated, corrected, and verified.

A Bug Fix addresses behavior that does not conform to an expected or specified result.

The workflow emphasizes reproducibility, evidence-based diagnosis, targeted correction, and regression prevention.

## 2. Entry Conditions

A Bug Fix workflow can start when:

- A defect has been reported or identified.
- The affected application or component is known, at least approximately.
- A Human Owner has been identified.
- Available reproduction information, logs, or other evidence can be provided or collected.

A complete root-cause analysis is not required to start.

**Risk tier.** The risk tier (R0, R1, R2) is proposed in the Engineering Brief and confirmed at G1. It determines which gates, artefacts and verification level apply in this workflow ([Methodology §4.5](../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md#45-risk-tiers)). A Bug Fix may be at any tier. A defect affecting security, data integrity or a public contract is R2, however small the correction.

## 3. Workflow

### Step 1 — Intake and Qualification

The Intake Analyst:

- Describes the observed behavior.
- Identifies the expected behavior, if known.
- Records reproduction steps and available evidence.
- Identifies the affected version and environment.
- Evaluates severity and potential impact.
- Identifies possible security, data integrity, or availability implications.
- Produces the Engineering Brief.

**Approval:** G1 — Engineering Brief and Bug Fix classification.

Urgent or high-impact defects may require immediate escalation through the organization's incident management process. This workflow does not replace incident response.

### Step 2 — Reproduction

The diagnostic activity attempts to reproduce the defect.

The responsible agent:

- Reviews the reproduction steps.
- Identifies required environment and configuration.
- Executes the reproduction where possible.
- Records observed results.
- Captures relevant logs, traces, or test evidence.
- Determines whether the issue is reproducible.

Possible outcomes:

- `REPRODUCED`: The defect has been reproduced.
- `NOT_REPRODUCED`: The reported behavior could not be reproduced.
- `PARTIALLY_REPRODUCED`: The behavior is reproduced only under certain conditions.
- `BLOCKED`: Reproduction is prevented by missing access, environment, or information.

A failure to reproduce does not mean the defect is invalid.

If reproduction is blocked, the workflow must request the missing information or escalate.

### Step 3 — Diagnosis

The diagnostic agent:

- Examines the available evidence.
- Identifies potential causes.
- Inspects relevant code paths and dependencies.
- Checks recent changes where relevant.
- Distinguishes confirmed facts from hypotheses.
- Identifies the likely root cause and confidence level.
- Evaluates potential side effects of a correction.

The diagnosis must not present an unverified hypothesis as a confirmed root cause.

**Output:** Diagnostic Report (`templates/DIAGNOSTIC-REPORT.md`) linked to the Engineering Brief.

If the diagnosis reveals a broader architectural issue, security problem, or scope expansion, the work must be escalated and potentially reclassified.

### Step 4 — Correction Specification

The Specification Engineer defines:

- The defective behavior.
- The expected corrected behavior.
- The conditions under which the defect occurs.
- The acceptance criteria.
- The regression scenarios.
- Any compatibility constraints.

The correction must address the defect without unnecessarily changing unrelated behavior.

**Approval:** G2 — Correction specification.

For a very small and unambiguous defect, the diagnostic findings and acceptance criteria may be documented in a lightweight specification.

### Step 5 — Technical Design

A separate design is required when the correction:

- Changes architectural behavior.
- Affects multiple components or contracts.
- Introduces a significant technical decision.
- Requires a data migration.
- Changes a security boundary or authorization model.

For a straightforward correction, a short technical rationale is sufficient.

**Approval:** G3 when significant design decisions are involved.

### Step 6 — Planning

The Planning Engineer:

- Defines the correction tasks.
- Identifies the affected components.
- Defines the regression tests.
- Identifies required test environments.
- Records risks and dependencies.

**Approval:** G4 — Implementation Plan or documented lightweight equivalent.

### Step 7 — Implementation

The Implementation Engineer:

- Implements the targeted correction.
- Adds or updates a regression test.
- Avoids unrelated refactoring.
- Preserves existing behavior outside the approved scope.
- Records any deviations.

Whenever practical, the regression test should demonstrate the defect before the correction and pass after the correction.

**Approval:** No separate gate. The code changes are reviewed by the human at G5, together with the Verification Report.

### Step 8 — Verification

The Verification Engineer:

- Confirms the original defect is no longer reproducible.
- Executes the regression test.
- Executes relevant automated tests.
- Evaluates potential side effects.
- Reviews applicable quality and security checks.
- Records the verification evidence.

**Approval:** G5 — Code review and Verification Report.

If the original defect cannot be reproduced in the verification environment, this limitation must be explicitly recorded. It must not be reported as a confirmed correction without sufficient alternative evidence.

### Step 9 — Delivery

The Delivery Coordinator:

- Reviews the correction and verification evidence.
- Records the root cause when established.
- Documents any residual uncertainty.
- Identifies affected versions and release considerations.
- Produces the Delivery Record.

**Approval:** G6 — Delivery readiness.

## 4. Bug Fix-Specific Considerations

The workflow should consider:

- Data corruption or integrity risks.
- Security vulnerabilities.
- Production availability and service impact.
- Reproducibility across environments.
- Regression potential.
- Existing monitoring and alerting.
- Hotfix and rollback requirements.
- Whether an incident or problem management record is required.

Security vulnerabilities and high-impact production incidents must follow the relevant organizational processes in parallel.

## 5. Reclassification

A Bug Fix must be reassessed when:

- The reported behavior is actually an expected but undocumented behavior change.
- The issue requires a new capability rather than a correction.
- The root cause requires substantial architectural remediation.
- The investigation identifies several independent defects.

The Human Owner approves any reclassification.

## 6. Completion Criteria

The Bug Fix workflow is complete when:

- The defect and expected behavior are documented.
- The diagnosis is recorded, including uncertainty where applicable.
- The correction is implemented.
- A regression test or justified alternative verification exists.
- Relevant verification activities have been executed.
- Residual risks are documented.
- Required human approvals are obtained.
- The Delivery Record is complete.

## 7. Related Documents

- `ENGINEERING-LIFECYCLE.md`
- `CHANGE-WORKFLOW.md`
- `TECHNICAL-INITIATIVE-WORKFLOW.md`
- `../contracts/PHASE-CONTRACTS.md`
- `../operating-model/AGENT-OPERATING-MODEL.md`
- `../templates/ENGINEERING-BRIEF.md`
- `../templates/ENGINEERING-SPECIFICATION.md`
- `../templates/TECHNICAL-DESIGN.md`
- `../templates/IMPLEMENTATION-PLAN.md`
- `../templates/VERIFICATION-REPORT.md`
- `../templates/DELIVERY-RECORD.md`