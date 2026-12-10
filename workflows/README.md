# Engineering Workflows

This directory contains the operational workflows of the AI-Native Engineering methodology.

Workflows describe how an engineering request moves through the lifecycle. They orchestrate the phases defined in the methodology and governed by the [Phase Contracts](../contracts/PHASE-CONTRACTS.md). They do not replace the contracts or the [Agent Operating Model](../operating-model/AGENT-OPERATING-MODEL.md).

## Available Workflows

| Workflow | Work type | Lifecycle path |
|---|---|---|
| [`ENGINEERING-LIFECYCLE.md`](ENGINEERING-LIFECYCLE.md) | All | End-to-end reference workflow: phases, gates, states, rework and traceability |
| [`FEATURE-WORKFLOW.md`](FEATURE-WORKFLOW.md) | Feature | Full lifecycle |
| [`CHANGE-WORKFLOW.md`](CHANGE-WORKFLOW.md) | Change | Proportionate lifecycle based on an impact assessment |
| [`BUG-FIX-WORKFLOW.md`](BUG-FIX-WORKFLOW.md) | Bug Fix | Reproduction, diagnosis, targeted correction and regression verification |
| [`TECHNICAL-INITIATIVE-WORKFLOW.md`](TECHNICAL-INITIATIVE-WORKFLOW.md) | Technical Initiative | Full lifecycle with deeper analysis and incremental delivery |

## Approval Gates

| Gate | Approval |
|---|---|
| G1 | Engineering Brief and work classification |
| G2 | Engineering Specification |
| G3 | Technical Design and significant decisions (ADRs) |
| G4 | Implementation Plan |
| G5 | Code review and Verification Report |
| G6 | Delivery readiness |

There is no separate gate between Implementation and Verification: the human reviews the code at G5, with the verification evidence available.

Gates may be lighter for low-risk work, but a mandatory gate is never silently bypassed. Any omitted activity must be documented with its rationale.

## Selecting a Workflow

1. The Intake Analyst proposes a work classification in the Engineering Brief.
2. The Human Owner confirms it at gate G1.
3. The Engineering Orchestrator follows the corresponding workflow.
4. If the nature or risk of the work changes, the work is reclassified with human approval.

## Related Documents

- [`../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md`](../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md)
- [`../contracts/PHASE-CONTRACTS.md`](../contracts/PHASE-CONTRACTS.md)
- [`../operating-model/AGENT-OPERATING-MODEL.md`](../operating-model/AGENT-OPERATING-MODEL.md)
- [`../templates/README.md`](../templates/README.md)
