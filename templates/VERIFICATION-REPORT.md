---
id: VERIFY-000
type: verification-report
change: CHG-000
title: TODO
status: DRAFT  # DRAFT | IN_REVIEW | APPROVED | REJECTED | SUPERSEDED
version: 1.0
owner: TODO
created: TODO  # YYYY-MM-DD
verification_level: TODO  # BASIC | STANDARD | EXTENDED (minimum: R0 BASIC, R1 STANDARD, R2 EXTENDED)
result: PENDING  # PENDING | PASS | PASS_WITH_EXCEPTIONS | FAIL
approved_by: ""  # set by the human approver only
approved_at: ""  # YYYY-MM-DD, set by the human approver only
---
# Verification Report

## Related Artefacts

| Artefact | Reference |
|---|---|
| Verification Agent / Reviewer | [TODO] |
| Specification | [Link] |
| Implementation Summary | [Link] |

## 1. Verification Scope

[Describe the implementation and requirements being verified.]

## 2. Verification Strategy

**Verification level:** Basic / Standard / Extended

**Rationale:**

[Explain why this verification level is appropriate.]

## 3. Acceptance Criteria Coverage

| Criterion | Verification Method | Result | Evidence |
|---|---|---|---|
| AC-001 | [TODO] | Pass / Fail / Not Executed | [Link or reference] |

### Challenge Tests

Test cases designed by the verifier from the specification alone (Testing Standards §2.1.2).

| ID | Scenario | Related Criterion | Result | Evidence |
|---|---|---|---|---|
| CHAL-001 | [TODO] | AC-001 | Pass / Fail / Not Executed | [TODO] |

## 4. Automated Tests

| Test Suite | Command | Result | Evidence |
|---|---|---|---|
| Unit Tests | [TODO] | Pass / Fail / Not Executed | [TODO] |
| Integration Tests | [TODO] | Pass / Fail / Not Executed | [TODO] |

Include actual execution results. Do not report unexecuted tests as passed.

## 5. Build and Quality Checks

| Check | Command / Procedure | Result | Details |
|---|---|---|---|
| Build | [TODO] | Pass / Fail / Not Executed | [TODO] |
| Static Analysis | [TODO] | Pass / Fail / Not Executed | [TODO] |
| Dependency Analysis | [TODO] | Pass / Fail / Not Executed | [TODO] |

## 6. Security Verification

[Describe relevant security checks and their results.]

## 7. Regression Verification

[Describe the regression tests performed and their results.]

## 8. Findings

| ID | Finding | Severity | Status |
|---|---|---|---|
| FIND-001 | [TODO] | Critical / High / Medium / Low | Open / Resolved / Accepted |

## 9. Verification Limitations

[Document checks that could not be performed and explain why.]

## 10. Residual Risks

[Describe known risks remaining after verification.]

## 11. Verification Summary

**Overall result:** PASS / PASS WITH EXCEPTIONS / FAIL

**Summary:**

[Explain the overall outcome.]

**Recommendation:**

[Recommend whether the change is ready for delivery.]

## 12. Human Approval

| Field | Value |
|---|---|
| Reviewed by | [TODO] |
| Code review | [Pull request / review reference] |
| Decision | Pending / Approved / Rejected |
| Date | [TODO] |
| Accepted Exceptions | [TODO or None] |
| Comments | [TODO] |

Gate G5 covers both the human review of the code changes and the acceptance of this report.

A PASS WITH EXCEPTIONS requires explicit human acceptance of all documented exceptions.