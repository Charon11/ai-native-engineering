# Changelog

Methodology versions follow Methodology §11.2: major for fundamental lifecycle or governance changes, minor for new practices or capabilities, patch for clarifications.

## 1.1 — Draft

### Added

- **Risk tiers R0, R1, R2** (Methodology §4.5): objective criteria, gates, artefacts, verification level and verification independence per tier. Single source of lifecycle proportionality.
- **Lightweight Change Record** (`templates/LIGHTWEIGHT-CHANGE.md`) for R0 work, with one combined approval for G1+G2+G4.
- **Machine-readable YAML front matter** in every artefact template.
- **Automated controls** (`tooling/`): artefact, gate-order and traceability checks; approvals checked against pull request reviewers; methodology metrics; CI workflow and `CODEOWNERS` to copy.
- **Acceptance tests first** and **challenge tests** during verification (Testing Standards §2.1.1–2.1.2).
- **AI-agent security rules** (Security Standards §11.1–11.5): untrusted content and prompt injection, hallucinated dependencies, secrets in agent context, execution isolation and tool permissions, review of generated code.
- **Project instruction file** template (`templates/AGENTS.md`) and skill installation guidance.
- **Worked examples** (`examples/feature-r1`, `examples/bugfix-r0`), also used as tooling test fixtures.
- Templates: ADR, Implementation Summary, Escalation Report, Diagnostic Report.
- `workflows/README.md`; stack profile `standards/stacks/java-quarkus-vue/`.

### Changed

- The human review of the implementation takes place at G5, together with the Verification Report; there is no separate gate after implementation.
- Rework in the lifecycle diagram returns to the phase where the issue originates.
- Single precedence order, defined in Agent Operating Model §6.2.
- Standards and skills are technology-independent; Java / Quarkus / Vue 3 guidance moved to stack profiles and skill references.
- "Workflow Orchestrator" renamed "Engineering Orchestrator".
- All skills have YAML front matter (`name`, `description`).

### Fixed

- `FEATURE-WORKFLOW.md` was a copy of the Change workflow.
- Truncated link in `templates/README.md`; stray `<required>` tags in the phase contracts.

## 1.0 — Draft

Initial version.
