# Engineering Skills

**Version:** 1.0  
**Status:** Draft

This directory contains the specialized agent skills used to operate and continuously improve the AI-Native Engineering Methodology.

Each skill defines a role, its responsibilities, inputs, outputs, constraints, escalation conditions, and handoff expectations.

Skills are model- and tool-agnostic. They rely on the methodology, phase contracts, operating model, workflows, templates, and standards as their sources of authority.

## Available Skills

| Skill | Path | Responsibility | Status |
|---|---|---|---|
| Engineering Orchestrator | `engineering-orchestrator/SKILL.md` | Coordinates the engineering lifecycle and delegates work | Draft |
| Intake Analyst | `intake-analyst/SKILL.md` | Analyses incoming requests and prepares the Engineering Brief | Draft |
| Specification Engineer | `specification-engineer/SKILL.md` | Produces the Engineering Specification | Draft |
| Technical Architect | `technical-architect/SKILL.md` | Produces the Technical Design and relevant ADRs | Draft |
| Planning Engineer | `planning-engineer/SKILL.md` | Produces the Implementation Plan | Draft |
| Implementation Engineer | `implementation-engineer/SKILL.md` | Implements approved tasks and provides implementation evidence | Draft |
| Verification Engineer | `verification-engineer/SKILL.md` | Independently verifies the implementation and produces the Verification Report | Draft |
| Delivery Coordinator | `delivery-coordinator/SKILL.md` | Prepares delivery packages and coordinates delivery readiness | Draft |
| Methodology Steward | `methodology-steward/SKILL.md` | Maintains and improves the engineering methodology | Draft |

## Installation

Each skill is a directory with a `SKILL.md` file (YAML front matter `name` and `description`, then instructions) and, where needed, a `references/` directory loaded on demand.

- **Claude Code:** copy the skill directories to `.claude/skills/` in the project (or `~/.claude/skills/` for personal use).
- **Other agent tools:** use their equivalent skill or instruction mechanism; the format is plain Markdown.

Install only the stack references that match the project's stack. Skills refer to the methodology documents by repository path: keep those documents available to the agents (for example as a Git submodule or a copied `methodology/` directory).

## Authority and Precedence

Skills describe how agents perform their assigned responsibilities. They do not override the methodology or its governance.

When instructions conflict, apply the precedence defined in [Agent Operating Model, §6.2](../operating-model/AGENT-OPERATING-MODEL.md#62-context-priority). Skills come last among methodology documents.

An agent must escalate conflicting instructions rather than silently choosing one.

## Skill Design Principles

Every skill should:

- Define a clear and limited responsibility.
- Identify required inputs and expected outputs.
- Reference authoritative methodology artefacts.
- Define permitted actions and explicit restrictions.
- Preserve human approval gates.
- Require evidence for claims and completion statements.
- Define escalation conditions.
- Specify handoff expectations.
- Avoid assumptions about a particular AI model or execution platform.

## Role Separation

The skills represent logical responsibilities, not necessarily separate runtime agents.

Multiple skills may be executed by the same agent or orchestrated across multiple agents, provided that responsibility boundaries and approval requirements remain explicit.

Important separation rules:

- The Implementation Engineer performs implementation and self-review.
- The Verification Engineer performs independent verification.
- The Delivery Coordinator assesses delivery readiness and prepares the delivery package.
- The human release owner retains release authorization.
- The Engineering Orchestrator coordinates lifecycle progression and closure.
- The Methodology Steward proposes and maintains methodology improvements, subject to human approval.

Combining execution roles must not eliminate required independent verification or human approval.

## Technology Context

Skills are technology-independent. Stack-specific guidance is kept in each skill's `references/` directory and loaded only when the project uses that stack.

The reference stack profile is Java / Quarkus with Vue 3 (`references/java-quarkus-vue.md`, and [`standards/stacks/java-quarkus-vue/`](../standards/stacks/java-quarkus-vue/README.md)).

Skills must follow the actual project's technology choices and standards. They must not impose additional frameworks, infrastructure, or tooling without project approval.

## Status Definitions

| Status | Meaning |
|---|---|
| Planned | Role identified but skill not yet defined. |
| Draft | Initial skill definition available for review. |
| Reviewed | Skill reviewed and accepted for use. |
| Deprecated | Skill replaced or no longer recommended. |

## Governance

Skills are version-controlled alongside the methodology.

Changes to a skill should be reviewed when they affect:

- Role responsibilities.
- Approval gates.
- Agent permissions.
- Handoffs.
- Evidence requirements.
- Security or operational constraints.
- Lifecycle transitions.

A skill must remain consistent with the methodology and phase contracts.

## Continuous Improvement

The Methodology Steward maintains the consistency and evolution of the methodology.

Improvements must be evidence-based and follow a human-approved change process.

Relevant inputs include:

- Engineering retrospectives.
- Verification and delivery outcomes.
- Recurring escalations.
- Workflow metrics.
- Quality and security findings.
- Agent execution feedback.

Methodology changes must be reflected in all affected artefacts, with versioning and migration guidance where necessary.

## Next Steps

All currently identified skills have an initial Draft definition.

The next activity is a cross-document consistency review covering:

- Role responsibilities and boundaries.
- Approval gates and decision ownership.
- Phase transitions and handoffs.
- Artefact inputs and outputs.
- Evidence requirements.
- Agent permissions and escalation rules.
- Consistency between workflows, templates, standards, and skills.

The Draft status does not imply that the skills have already been validated as a complete operating model.
