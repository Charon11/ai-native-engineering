---
id: CHG-000
type: lightweight-change
change: CHG-000
title: TODO
status: DRAFT  # DRAFT | IN_REVIEW | APPROVED | REJECTED | SUPERSEDED
version: 1.0
owner: TODO
created: TODO  # YYYY-MM-DD
work_type: TODO  # FEATURE | CHANGE | BUG_FIX
risk_tier: R0
requester: TODO
approved_gates: G1+G2+G4
approved_by: ""  # set by the human approver only
approved_at: ""  # YYYY-MM-DD, set by the human approver only
---
# Lightweight Change Record

For **R0 (Low risk)** work only. This single record replaces the Engineering Brief, the Engineering Specification and the Implementation Plan. One human approval covers gates G1, G2 and G4 (Methodology §4.5).

If any R1 or R2 criterion applies, or appears during the work, stop and switch to the full templates.

## 1. Request

[Describe the request and its intent, without adding requirements.]

## 2. Scope

### In Scope

- [TODO]

### Out of Scope

- [TODO]

## 3. R0 Eligibility

All of the following must be true:

- [ ] Limited to one component.
- [ ] Follows an existing pattern.
- [ ] Easily reversible.
- [ ] No API, event, data or security impact.
- [ ] No new dependency.
- [ ] Behaviour covered by existing or new automated tests.
- [ ] No R1 or R2 criterion applies (see the checklist in `ENGINEERING-BRIEF.md`, §11).

## 4. Diagnosis (Bug Fix only)

| Item | Value |
|---|---|
| Observed behaviour | [TODO or N/A] |
| Expected behaviour | [TODO or N/A] |
| Reproduction | REPRODUCED / PARTIALLY_REPRODUCED / NOT_REPRODUCED / BLOCKED / N/A |
| Root cause | [TODO or N/A] (confidence: Confirmed / Likely / Unknown) |

## 5. Acceptance Criteria

| ID | Acceptance Criterion | Verification Method |
|---|---|---|
| AC-001 | [Given / When / Then] | Automated / Manual |

Every acceptance criterion must be referenced by at least one automated test, or justified as manual.

## 6. Technical Rationale

[Explain why no separate Technical Design is needed: which existing pattern is reused and which components are touched.]

## 7. Tasks

| ID | Task | Related Acceptance Criteria | Verification |
|---|---|---|---|
| TASK-001 | [TODO] | AC-001 | [TODO] |

## 8. Human Approval (G1 + G2 + G4)

| Field | Value |
|---|---|
| Reviewed by | [TODO] |
| Decision | Pending / Approved / Rejected |
| Date | [TODO] |
| Comments | [TODO] |

Approval confirms the scope, the R0 tier, the acceptance criteria and the tasks, and authorises implementation. G5 (code review and Verification Report) remains required. G6 may be combined with G5 when there is no deployment prerequisite.
