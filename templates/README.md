# Engineering Templates

This directory contains the standard templates used by the AI-Native Engineering Methodology.

Each template defines the expected structure of an engineering artefact produced during the Software Development Lifecycle.

## Templates

| Template | Lifecycle phase | Purpose |
|---|---|---|
| `LIGHTWEIGHT-CHANGE.md` | Intake to Planning (R0 only) | Replace Brief, Specification and Plan for low-risk work, with one approval for G1+G2+G4 |
| `ENGINEERING-BRIEF.md` | Intake & Analysis | Capture and qualify an engineering request |
| `ENGINEERING-SPECIFICATION.md` | Specification | Define requirements and acceptance criteria |
| `DIAGNOSTIC-REPORT.md` | Intake & Analysis (Bug Fix) | Record reproduction, analysis and root cause of a defect |
| `TECHNICAL-DESIGN.md` | Technical Design | Describe the proposed technical solution |
| `ADR.md` | Technical Design | Record a significant architectural decision |
| `IMPLEMENTATION-PLAN.md` | Planning | Define implementation tasks and dependencies |
| `IMPLEMENTATION-SUMMARY.md` | Implementation | Report implemented tasks, changes, checks and deviations |
| `VERIFICATION-REPORT.md` | Verification | Record verification activities and evidence |
| `DELIVERY-RECORD.md` | Delivery | Document delivery readiness and final outcome |
| `ESCALATION-REPORT.md` | Any phase | Stop execution and request a human decision |
| `AGENTS.md` | Project adoption | Project instruction file for agents, copied once to the repository root (no front matter) |

## Usage

Templates are intended to be copied into the relevant engineering project and completed during the corresponding lifecycle phase.

They should not be modified to bypass methodology requirements.

### Completion rules

- Replace all `[TODO]` placeholders with relevant information.
- Remove optional sections only when they are genuinely not applicable.
- Use `N/A` with a short explanation when a section is not applicable.
- Do not leave unresolved questions hidden in the document.
- Use stable identifiers for requirements, acceptance criteria, decisions and tasks.
- Reference related engineering artefacts using relative paths or permanent links.
- Record human approvals explicitly.

### Document status

Use one of the following statuses:

- `DRAFT`: Work in progress.
- `IN_REVIEW`: Submitted for human review.
- `APPROVED`: Explicitly approved by the responsible human.
- `REJECTED`: Reviewed and rejected.
- `SUPERSEDED`: Replaced by a newer version.

An agent must never set a document to `APPROVED` on behalf of the human owner.

### Metadata (YAML front matter)

Every template starts with a YAML front matter block. It is the machine-readable source of the artefact's metadata and is read by the automated checks in [`../tooling/`](../tooling/README.md).

| Field | Required in | Description |
|---|---|---|
| `id` | All | Stable identifier (`CHG-`, `DIAG-`, `SPEC-`, `DESIGN-`, `ADR-`, `PLAN-`, `IMPL-`, `VERIFY-`, `DELIVERY-`, `ESC-`) |
| `type` | All | Artefact type, fixed by the template |
| `change` | All | Related change identifier (`CHG-xxx`) |
| `title` | All | Short title |
| `status` | All | Document status (see above; ADRs, escalations and implementation summaries have their own values) |
| `version` | All | Artefact version; a material change after approval increments it and resets approval |
| `owner` | All | Responsible human or role |
| `created` | All | Creation date (`YYYY-MM-DD`) |
| `work_type`, `risk_tier` | Brief, Lightweight Change Record | Classification confirmed at G1 |
| `approved_gates` | Lightweight Change Record | Gates covered by the combined approval |
| `verification_level`, `result` | Verification Report | Level applied and overall result |
| `delivery_status` | Delivery Record | Delivery state |
| `approved_by`, `approved_at` | Artefacts with a gate | Filled in **only by the human approver**, in the same commit that sets `status: APPROVED` |

Write values on one line, without YAML lists or nested objects. Remove the inline comments (`# ...`) when filling in a template, or leave them: the checks ignore them.

## Naming conventions

Use the following naming conventions for generated engineering artefacts:

```text
engineering/
├── brief.md
├── specification.md
├── technical-design.md
├── implementation-plan.md
├── implementation-summary.md
├── verification-report.md
└── delivery-record.md
```

For projects containing multiple engineering changes, use a dedicated directory per change:

```text
engineering/
└── changes/
    └── CHG-001/
        ├── change.md                 # R0 only: replaces brief, specification and plan
        ├── brief.md
        ├── diagnostic-report.md      # Bug Fix only
        ├── specification.md
        ├── technical-design.md
        ├── implementation-plan.md
        ├── implementation-summary.md
        ├── verification-report.md
        ├── delivery-record.md
        └── escalations/
            └── ESC-001.md
```

ADRs have a lasting scope beyond a single change. Store them in a project-level directory:

```text
engineering/
└── adr/
    ├── ADR-001-<short-title>.md
    └── ADR-002-<short-title>.md
```

Only create artefacts required by the work classification and approved lifecycle.

## Approval record

Every template ends with a Human Approval section. It must contain the fields required by the Agent Operating Model (§8.3):

| Field | Description |
|---|---|
| Artefact identifier and version | Approval applies to one specific version |
| Approver | The human who made the decision |
| Decision | Approved / Rejected / Changes Requested |
| Date | Timestamp of the decision |
| Comments or conditions | Conditions attached to the approval |

When artefacts are versioned in Git, an approved pull request review by the designated owner is a valid approval record, provided it identifies the artefact version (commit).

A material change to an approved artefact invalidates its approval.

## Related documentation

- [AI-Native Engineering Methodology](../methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md)
- [Phase Contracts](../contracts/PHASE-CONTRACTS.md)
- [Agent Operating Model](../operating-model/AGENT-OPERATING-MODEL.md)
- [Engineering Lifecycle](../workflows/ENGINEERING-LIFECYCLE.md)
