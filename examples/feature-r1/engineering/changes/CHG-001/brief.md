---
id: CHG-001
type: brief
change: CHG-001
title: Search customers by email in the back-office
status: APPROVED
version: 1.0
owner: a.martin
created: 2026-11-02
work_type: FEATURE
risk_tier: R1
requester: Customer support team
approved_by: a.martin
approved_at: 2026-11-03
---
# Engineering Brief

## 1. Original Request

Customer support agents need to find a customer from the email address given on the phone. Today they must scroll the full customer list, sorted by name.

## 2. Problem or Objective

Finding a customer takes several minutes and causes errors when two customers have similar names.

## 3. Expected Outcome

Support agents can type all or part of an email address in the back-office and get the matching customers within a second.

## 4. Scope

### In Scope

- Search by full or partial email address, case-insensitive.
- Paginated results in the existing customer list screen.

### Out of Scope

- Search by name, phone or order number.
- Changes to access rights: the existing customer list permission applies.

## 5. Constraints

| ID | Constraint | Source |
|---|---|---|
| CON-001 | Reuse the existing customer list permission (`CUSTOMER_READ`) | Security policy |
| CON-002 | No new external dependency | Project standards |

## 6. Assumptions

| ID | Assumption | Validation Required |
|---|---|---|
| ASM-001 | The customer table holds fewer than 200,000 rows | No (confirmed from production statistics) |

## 7. Open Questions

| ID | Question | Impact | Resolution |
|---|---|---|---|
| Q-001 | Minimum number of characters before searching? | Performance | Resolved: 3 characters (support team, 2026-11-03) |

## 8. Dependencies

| ID | Dependency | Description | Status |
|---|---|---|---|
| DEP-001 | None | — | N/A |

## 9. Initial Risks

| ID | Risk | Impact | Proposed Mitigation |
|---|---|---|---|
| RISK-001 | Partial-match query slow on large tables | Medium | Index on the lower-cased email column |

## 10. Work Classification

**Selected classification:** Feature

**Justification:**

New capability for support agents; no existing behaviour is modified.

## 11. Risk Tier

**Proposed tier:** R1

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
| Affects several components | R1 | [x] |
| Backward-compatible API, event or schema change | R1 | [x] |
| Minor new dependency | R1 | [ ] |
| Significant user-visible behaviour change | R1 | [ ] |
| Regression risk not fully covered by existing tests | R1 | [ ] |

**Justification:**

Backend, database index and frontend are affected, with a new API endpoint and an additive index. Email addresses are already displayed in the customer list, so they are not processed in a new way.

## 12. Initial Assessment

Small, well-understood feature. A short Technical Design is useful for the index and the query.

## 13. Human Approval

| Field | Value |
|---|---|
| Reviewed by | a.martin |
| Decision | Approved |
| Date | 2026-11-03 |
| Comments | R1 confirmed. G1 and G2 may be reviewed together. |
