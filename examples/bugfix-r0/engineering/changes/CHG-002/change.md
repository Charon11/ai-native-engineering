---
id: CHG-002
type: lightweight-change
change: CHG-002
title: Order date filter excludes orders placed on the end date
status: APPROVED
version: 1.0
owner: l.bernard
created: 2026-11-12
work_type: BUG_FIX
risk_tier: R0
requester: Customer support team
approved_gates: G1+G2+G4
approved_by: l.bernard
approved_at: 2026-11-12
---
# Lightweight Change Record

For **R0 (Low risk)** work only. This single record replaces the Engineering Brief, the Engineering Specification and the Implementation Plan. One human approval covers gates G1, G2 and G4 (Methodology §4.5).

## 1. Request

Filtering orders from 1 to 10 November does not show orders placed on 10 November.

## 2. Scope

### In Scope

- Inclusive end date in the order date filter.

### Out of Scope

- Time zone handling, unchanged.

## 3. R0 Eligibility

- [x] Limited to one component.
- [x] Follows an existing pattern.
- [x] Easily reversible.
- [x] No API, event, data or security impact.
- [x] No new dependency.
- [x] Behaviour covered by existing or new automated tests.
- [x] No R1 or R2 criterion applies.

## 4. Diagnosis (Bug Fix only)

| Item | Value |
|---|---|
| Observed behaviour | Orders on the end date are excluded |
| Expected behaviour | The end date is inclusive, as documented in the user guide |
| Reproduction | REPRODUCED (new test fails before the fix) |
| Root cause | `OrderRepository` compares `placedAt < endDate` at midnight (confidence: Confirmed) |

## 5. Acceptance Criteria

| ID | Acceptance Criterion | Verification Method |
|---|---|---|
| AC-001 | Given an order placed on 10 November at 15:00, when filtering from 1 to 10 November, then the order is returned | Automated |
| AC-002 | Given an order placed on 11 November at 00:00, when filtering from 1 to 10 November, then the order is not returned | Automated |

## 6. Technical Rationale

One query in `OrderRepository` changes to `placedAt < endDate + 1 day`. Same pattern as the invoice filter.

## 7. Tasks

| ID | Task | Related Acceptance Criteria | Verification |
|---|---|---|---|
| TASK-001 | Add regression tests, failing first | AC-001, AC-002 | Tests fail before the fix |
| TASK-002 | Fix the end-date comparison | AC-001, AC-002 | Tests pass after the fix |

## 8. Human Approval (G1 + G2 + G4)

| Field | Value |
|---|---|
| Reviewed by | l.bernard |
| Decision | Approved |
| Date | 2026-11-12 |
| Comments | R0 confirmed |
