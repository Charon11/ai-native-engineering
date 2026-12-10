---
id: SPEC-001
type: specification
change: CHG-001
title: Search customers by email
status: APPROVED
version: 1.0
owner: a.martin
created: 2026-11-03
approved_by: a.martin
approved_at: 2026-11-04
---
# Engineering Specification

## Related Artefacts

| Artefact | Reference |
|---|---|
| Engineering Brief | [brief.md](brief.md) |

## 1. Context

See the approved Engineering Brief. The customer list screen exists and is protected by the `CUSTOMER_READ` permission.

## 2. Scope

### In Scope

- Email search on the customer list API and screen.

### Out of Scope

- Other search criteria.

## 3. Functional Requirements

| ID | Requirement | Priority | Source |
|---|---|---|---|
| REQ-001 | A user with `CUSTOMER_READ` can search customers by full or partial email address, ignoring case | Must | CHG-001 |
| REQ-002 | Search results are paginated with at most 20 customers per page and the total number of matches | Must | CHG-001 |
| REQ-003 | A search term shorter than 3 characters is rejected | Must | CHG-001 |

## 4. Non-Functional Requirements

| ID | Category | Requirement | Verification Method |
|---|---|---|---|
| NFR-001 | Performance | 95th percentile response time below 500 ms with 200,000 customers | Integration test on a seeded database |

## 5. Acceptance Criteria

| ID | Related Requirement | Acceptance Criterion | Verification Method |
|---|---|---|---|
| AC-001 | REQ-001 | Given a customer with email `Alice@Example.com`, when searching `alice@example`, then this customer is returned | Automated |
| AC-002 | REQ-001 | Given no customer matches, when searching `nobody@`, then an empty page is returned with status 200 | Automated |
| AC-003 | REQ-002 | Given 45 matching customers, when requesting page 0, then 20 customers and a total of 45 are returned | Automated |
| AC-004 | REQ-003 | Given the term `al`, when searching, then status 400 is returned with error code `SEARCH_TERM_TOO_SHORT` | Automated |
| AC-005 | REQ-001 | Given the customer list screen, when the agent types an email fragment, then the list shows the matching customers | Automated |

## 6. Expected Behaviour

### Standard Scenarios

The agent types at least 3 characters in the email field; the list refreshes with the matching customers, sorted by email.

### Edge Cases

| ID | Scenario | Expected Behaviour |
|---|---|---|
| EDGE-001 | Term contains `%` or `_` | Treated as literal characters, not wildcards |

### Error Handling

| ID | Error Scenario | Expected Behaviour |
|---|---|---|
| ERR-001 | Term shorter than 3 characters | 400, `SEARCH_TERM_TOO_SHORT` |

## 7. Data and Integration Requirements

New query parameter `email` on `GET /api/customers`. Existing parameters are unchanged.

## 8. Security and Privacy Considerations

The existing `CUSTOMER_READ` permission applies. The search term is not logged, as it may contain personal data.

## 9. Compatibility and Migration

Backward compatible: calls without `email` behave as today.

## 10. Constraints

| ID | Constraint | Impact |
|---|---|---|
| CON-001 | Reuse `CUSTOMER_READ` | No change to access rights |

## 11. Dependencies

| ID | Dependency | Description |
|---|---|---|
| DEP-001 | None | — |

## 12. Open Questions

| ID | Question | Impact | Status |
|---|---|---|---|
| Q-001 | None | — | Closed |

## 13. Traceability

| Requirement | Acceptance Criteria |
|---|---|
| REQ-001 | AC-001, AC-002, AC-005 |
| REQ-002 | AC-003 |
| REQ-003 | AC-004 |

## 14. Human Approval

| Field | Value |
|---|---|
| Reviewed by | a.martin |
| Decision | Approved |
| Date | 2026-11-04 |
| Comments | None |
