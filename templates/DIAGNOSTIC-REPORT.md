---
id: DIAG-000
type: diagnostic-report
change: CHG-000
title: TODO
status: DRAFT  # DRAFT | IN_REVIEW | APPROVED | REJECTED | SUPERSEDED
version: 1.0
owner: TODO
created: TODO  # YYYY-MM-DD
reproduction: TODO  # REPRODUCED | PARTIALLY_REPRODUCED | NOT_REPRODUCED | BLOCKED
approved_by: ""  # set by the human approver only
approved_at: ""  # YYYY-MM-DD, set by the human approver only
---
# Diagnostic Report

Used by the Bug Fix workflow (reproduction and diagnosis steps).

## Related Artefacts

| Artefact | Reference |
|---|---|
| Engineering Brief | [Link] |

## 1. Observed Behaviour

[Describe the defect as reported and as observed.]

## 2. Expected Behaviour

[Describe the expected behaviour and its source: specification, documentation, previous behaviour or requester.]

## 3. Environment

| Item | Value |
|---|---|
| Affected version | [TODO] |
| Environment | [TODO] |
| Configuration | [TODO] |
| Data conditions | [TODO] |

## 4. Reproduction

**Result:** REPRODUCED / PARTIALLY_REPRODUCED / NOT_REPRODUCED / BLOCKED

### Steps

1. [TODO]

### Evidence

[Logs, traces, failing test, screenshots or command output. Do not include secrets or personal data.]

A failure to reproduce does not mean the defect is invalid.

## 5. Analysis

### Confirmed Facts

- [TODO]

### Hypotheses

| ID | Hypothesis | Evidence For | Evidence Against | Status |
|---|---|---|---|---|
| HYP-001 | [TODO] | [TODO] | [TODO] | Open / Confirmed / Rejected |

## 6. Root Cause

**Confidence:** Confirmed / Likely / Unknown

[Describe the root cause. Do not present an unverified hypothesis as a confirmed root cause.]

## 7. Impact and Side Effects

[Affected components, data integrity, security and availability implications, potential side effects of a correction.]

## 8. Reclassification Assessment

[State whether the work remains a Bug Fix, or should be reassessed as a Change, Feature or Technical Initiative, and why.]

## 9. Recommended Correction Approach

[Outline the targeted correction and the regression test that should demonstrate the defect before the fix and pass after it.]
