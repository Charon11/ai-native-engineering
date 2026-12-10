---
id: DESIGN-001
type: technical-design
change: CHG-001
title: Email search on the customer list
status: APPROVED
version: 1.0
owner: l.bernard
created: 2026-11-04
approved_by: l.bernard
approved_at: 2026-11-05
---
# Technical Design

## Related Artefacts

| Artefact | Reference |
|---|---|
| Specification | [specification.md](specification.md) |

## 1. Context

Implements REQ-001 to REQ-003 and NFR-001.

## 2. Current State

`GET /api/customers` returns a paginated list sorted by name, served by `CustomerResource` and `CustomerRepository`.

## 3. Proposed Solution

Add an optional `email` query parameter. The repository filters with `lower(email) LIKE lower(:term) ESCAPE '\'`, after escaping `%` and `_`. A functional index on `lower(email)` keeps the query fast.

## 4. Architecture and Components

### Affected Components

| Component | Current Responsibility | Proposed Change |
|---|---|---|
| `CustomerResource` | List customers | Accept and validate `email` |
| `CustomerRepository` | Query customers | Add email filter |
| Database migration | Schema | Add index `idx_customer_email_lower` |
| `CustomerList.vue` | Display list | Add email search field |

### Architecture Diagram

Not needed: no new component or interaction.

## 5. Interfaces and Integrations

`GET /api/customers?email={term}&page={n}`. Error `400 SEARCH_TERM_TOO_SHORT` when the term has fewer than 3 characters.

## 6. Data Model and Persistence

Additive migration creating a functional index. No data change.

## 7. Security

No change. `CUSTOMER_READ` is already enforced on the resource. The term is excluded from access logs.

## 8. Compatibility and Migration

Backward compatible. Rollback: revert the application; the index can stay.

## 9. Alternatives Considered

| Option | Description | Advantages | Disadvantages |
|---|---|---|---|
| Option A | Functional index and `LIKE` | Simple, no dependency | Leading-wildcard searches are slower |
| Option B | Full-text search engine | Fast fuzzy search | New infrastructure, out of proportion |

## 10. Technical Decisions

| Decision | Rationale | ADR |
|---|---|---|
| Option A | Meets NFR-001 at the expected volume | N/A (not a lasting architectural decision) |

## 11. Risks and Mitigations

| ID | Risk | Impact | Mitigation |
|---|---|---|---|
| RISK-001 | Volume grows beyond the assumption | Medium | Performance test in CI on 200,000 rows |

## 12. Testing Strategy

| Test Level | Scope | Objective |
|---|---|---|
| Unit | Term escaping and validation | AC-004, EDGE-001 |
| Integration | Resource and repository on a test database | AC-001 to AC-003, NFR-001 |
| End-to-End | Customer list screen | AC-005 |
| Security | Existing permission tests | No regression |

## 13. Operational Considerations

No new configuration. The index is created online.

## 14. Human Approval

| Field | Value |
|---|---|
| Reviewed by | l.bernard |
| Decision | Approved |
| Date | 2026-11-05 |
| Comments | None |
