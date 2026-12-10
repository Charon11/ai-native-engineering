---
id: CHG-000
type: brief
change: CHG-000
title: TODO
status: DRAFT  # DRAFT | IN_REVIEW | APPROVED | REJECTED | SUPERSEDED
version: 1.0
owner: TODO
created: TODO  # YYYY-MM-DD
work_type: TODO  # FEATURE | CHANGE | BUG_FIX | TECHNICAL_INITIATIVE
risk_tier: TODO  # R0 | R1 | R2 (R0 uses LIGHTWEIGHT-CHANGE.md)
requester: TODO
approved_by: ""  # set by the human approver only
approved_at: ""  # YYYY-MM-DD, set by the human approver only
---
# Engineering Brief

## 1. Original Request

[Describe the original request. Preserve its intent without introducing additional requirements.]

## 2. Problem or Objective

[Explain the problem to solve or the objective to achieve.]

## 3. Expected Outcome

[Describe the expected result from the engineering perspective.]

## 4. Scope

### In Scope

- [TODO]

### Out of Scope

- [TODO]

## 5. Constraints

| ID | Constraint | Source |
|---|---|---|
| CON-001 | [TODO] | [TODO] |

## 6. Assumptions

| ID | Assumption | Validation Required |
|---|---|---|
| ASM-001 | [TODO] | Yes / No |

## 7. Open Questions

| ID | Question | Impact | Resolution |
|---|---|---|---|
| Q-001 | [TODO] | [TODO] | Open |

## 8. Dependencies

| ID | Dependency | Description | Status |
|---|---|---|---|
| DEP-001 | [TODO] | [TODO] | Unknown |

## 9. Initial Risks

| ID | Risk | Impact | Proposed Mitigation |
|---|---|---|---|
| RISK-001 | [TODO] | Low / Medium / High / Critical | [TODO] |

## 10. Work Classification

**Selected classification:** [Feature / Change / Bug Fix / Technical Initiative]

**Justification:**

[Explain why this classification was selected.]

## 11. Risk Tier

**Proposed tier:** R0 / R1 / R2 (definitions: Methodology §4.5)

Check every criterion that applies. The highest matching tier wins.

| Criterion | Tier | Applies |
|---|---|---|
| Changes authentication, authorisation or a security boundary | R2 | [ ] |
| Processes personal or sensitive data in a new way | R2 | [ ] |
| Data migration, destructive or irreversible operation | R2 | [ ] |
| Breaking change to a public API, event or data contract | R2 | [ ] |
| New technology, framework or significant dependency | R2 | [ ] |
| Architectural or module/service boundary change | R2 | [ ] |
| Production infrastructure or configuration change | R2 | [ ] |
| Significant financial, legal or operational consequence on failure | R2 | [ ] |
| Affects several components | R1 | [ ] |
| Backward-compatible API, event or schema change | R1 | [ ] |
| Minor new dependency | R1 | [ ] |
| Significant user-visible behaviour change | R1 | [ ] |
| Regression risk not fully covered by existing tests | R1 | [ ] |

If no criterion applies, the work is R0 only if it is limited to one component, follows an existing pattern, is easily reversible and is covered by automated tests. An R0 request should use `templates/LIGHTWEIGHT-CHANGE.md` instead of this template.

**Justification:**

[Explain the selected tier.]

## 12. Initial Assessment

[Summarise the request, its complexity, uncertainties and recommended next steps.]

## 13. Human Approval

| Field | Value |
|---|---|
| Reviewed by | [TODO] |
| Decision | Pending / Approved / Rejected |
| Date | [TODO] |
| Comments | [TODO] |

Approval confirms that the request has been correctly understood and that the proposed scope is acceptable.