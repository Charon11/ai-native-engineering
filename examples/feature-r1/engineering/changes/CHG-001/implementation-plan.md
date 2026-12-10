---
id: PLAN-001
type: implementation-plan
change: CHG-001
title: Email search on the customer list
status: APPROVED
version: 1.0
owner: l.bernard
created: 2026-11-05
approved_by: l.bernard
approved_at: 2026-11-05
---
# Implementation Plan

## Related Artefacts

| Artefact | Reference |
|---|---|
| Specification | [specification.md](specification.md) |
| Technical Design | [technical-design.md](technical-design.md) |

## 1. Objective

Deliver email search on the customer list, backend and frontend.

## 2. Implementation Strategy

Acceptance tests first (TASK-001), then backend, then frontend. Each task ends with green tests.

## 3. Task Breakdown

### TASK-001 — Acceptance tests

**Objective**

Write the automated tests for AC-001 to AC-005, failing before implementation.

**Scope**

- Integration tests for AC-001 to AC-004.
- End-to-end test for AC-005.

**Affected Components**

- Test suites only.

**Dependencies**

- None

**Implementation Notes**

Each test names its acceptance criterion identifier.

**Verification Criteria**

- Tests compile and fail for the expected reason.

**Status:** Completed

---

### TASK-002 — Index migration

**Objective**

Add the functional index on `lower(email)` (REQ-001, NFR-001).

**Scope**

- One additive migration.

**Affected Components**

- Database migrations.

**Dependencies**

- None

**Implementation Notes**

Create the index concurrently.

**Verification Criteria**

- Migration applies on an empty and on a seeded database.

**Status:** Completed

---

### TASK-003 — Backend search

**Objective**

Implement the `email` parameter, validation and pagination (REQ-001, REQ-002, REQ-003).

**Scope**

- `CustomerResource`, `CustomerRepository`.

**Affected Components**

- Customer API.

**Dependencies**

- TASK-001, TASK-002

**Implementation Notes**

Escape `%` and `_` before building the pattern.

**Verification Criteria**

- AC-001 to AC-004 tests pass.

**Status:** Completed

---

### TASK-004 — Frontend search field

**Objective**

Add the email field to the customer list screen (REQ-001).

**Scope**

- `CustomerList.vue`.

**Affected Components**

- Back-office frontend.

**Dependencies**

- TASK-003

**Implementation Notes**

Debounce input by 300 ms; search only from 3 characters.

**Verification Criteria**

- AC-005 test passes.

**Status:** Completed

## 4. Task Dependencies

| Task | Depends On | Reason |
|---|---|---|
| TASK-003 | TASK-001, TASK-002 | Tests and index first |
| TASK-004 | TASK-003 | Needs the API |

## 5. Requirements Coverage

| Requirement | Related Tasks |
|---|---|
| REQ-001 | TASK-002, TASK-003, TASK-004 |
| REQ-002 | TASK-003 |
| REQ-003 | TASK-003 |

## 6. Testing Plan

| Test | Related Task | Type | Expected Result |
|---|---|---|---|
| TEST-001 | TASK-001 | Integration | AC-001 to AC-004 covered |
| TEST-002 | TASK-001 | End-to-End | AC-005 covered |

## 7. Migration and Configuration

One additive index migration. No configuration change.

## 8. Documentation

| Documentation | Required Update |
|---|---|
| OpenAPI contract | Add the `email` parameter and the 400 error |

## 9. Risks and Blockers

| ID | Risk / Blocker | Impact | Mitigation |
|---|---|---|---|
| RISK-001 | None identified beyond the design | — | — |

## 10. Completion Criteria

- [x] All authorised tasks are completed.
- [x] All required tests are implemented or updated.
- [x] Relevant local checks are executed.
- [x] Requirements coverage is established.
- [x] Documentation is updated.
- [x] Deviations are documented.
- [x] Implementation summary is available.

## 11. Human Approval

| Field | Value |
|---|---|
| Reviewed by | l.bernard |
| Decision | Approved |
| Date | 2026-11-05 |
| Comments | None |
