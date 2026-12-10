# AI-Native Engineering

**An engineering methodology for building software with AI agents, under human ownership and control.**

| | |
|---|---|
| Version | 1.1 |
| Status | Draft for adoption |
| Scope | Software Engineering |
| Operating approach | Human-in-the-loop |
| Formalism | Balanced |
| Tooling | Model and tool agnostic |

## Overview

AI-Native Engineering is a structured software engineering methodology designed to integrate AI agents throughout the Software Development Life Cycle (SDLC).

It defines how humans and AI agents collaborate to analyze requirements, specify solutions, design systems, plan work, implement changes, verify results, and prepare deliveries.

The methodology aims to improve engineering productivity without compromising software quality, security, traceability, or human accountability.

AI agents are treated as engineering contributors operating within explicitly defined responsibilities, permissions, and validation rules.

**Humans retain ownership of engineering decisions and final approval.**

## Goals

- Integrate AI agents consistently across the engineering lifecycle.
- Establish a specification-first approach.
- Make engineering work reproducible and traceable.
- Ensure implementation is driven by explicit requirements and acceptance criteria.
- Verify changes through objective evidence.
- Define clear responsibilities between humans and agents.
- Support incremental delivery and continuous improvement.
- Remain independent of specific AI models, IDEs, and development tools.

## Core Principles

1. **Specification First** — Define what must be built before implementation begins.
2. **Human Ownership** — Humans remain accountable for engineering decisions and approvals.
3. **Context Before Execution** — Agents must understand the relevant project context before acting.
4. **Incremental Engineering** — Prefer small, controlled, verifiable changes.
5. **Verification by Evidence** — Claims of correctness must be supported by actual verification results.
6. **Explicit Decisions** — Significant technical decisions must be documented.
7. **Reproducibility** — Engineering work must be traceable and repeatable.
8. **Continuous Improvement** — The methodology evolves based on measurable feedback.

## Engineering Lifecycle

The methodology defines seven lifecycle phases:

| Phase | Purpose | Main deliverable |
|---|---|---|
| 1. Intake & Analysis | Understand and qualify the request | Engineering Brief |
| 2. Specification | Define expected behavior and acceptance criteria | Engineering Specification |
| 3. Technical Design | Define the technical solution | Technical Design / ADR |
| 4. Planning | Break the work into actionable tasks | Implementation Plan |
| 5. Implementation | Implement the approved solution | Code and implementation summary |
| 6. Verification | Verify the implementation against requirements | Verification Report |
| 7. Delivery | Prepare and record the delivery | Delivery Record |

Continuous Engineering Improvement applies across all phases.

## Work Classification

Engineering work is classified to determine the appropriate lifecycle depth.

| Type | Description |
|---|---|
| Feature | New functionality, generally requiring the complete lifecycle |
| Change | Modification of existing functionality, using a proportionate lifecycle |
| Bug Fix | Correction of an identified defect, including reproduction and regression verification |
| Technical Initiative | Technical improvement or structural work, generally requiring deeper analysis and design |

The work type selects the workflow. A separate **risk tier** sets the depth within it:

| Tier | When | Gates | Verification |
|---|---|---|---|
| R0 Low | One component, existing pattern, reversible, no contract/data/security impact | One combined approval (G1+G2+G4) on a Lightweight Change Record, then G5 (G6 combined) | Basic |
| R1 Standard | Several components, backward-compatible contract or schema change | G1, G2, G3 if a significant decision, G4, G5, G6 | Standard |
| R2 High | Security, sensitive data, migration, breaking change, architecture, production infrastructure | All gates, ADRs, rollback plan | Extended |

The full criteria are in [Methodology §4.5](methodology/AI-NATIVE-ENGINEERING-METHODOLOGY.md#45-risk-tiers). When in doubt, the higher tier applies.

## Human-in-the-Loop

AI agents can prepare, analyze, implement, and verify work within an explicitly authorized scope.

Human approval is required at defined decision points, including:

- Approval of the Engineering Brief.
- Approval of the Engineering Specification.
- Approval of significant technical decisions.
- Approval of the Implementation Plan.
- Review of the code changes and verification results (G5).
- Final delivery approval.

Agents must stop and escalate when they encounter ambiguity, scope expansion, unauthorized dependencies, sensitive security changes, destructive operations, or decisions outside their authority.

No production deployment is performed autonomously.

## Repository Structure

```text
ai-native-engineering/
├── README.md
├── methodology/
│   └── AI-NATIVE-ENGINEERING-METHODOLOGY.md
├── contracts/
│   └── PHASE-CONTRACTS.md
├── operating-model/
│   └── AGENT-OPERATING-MODEL.md
├── standards/
│   ├── README.md
│   ├── CODE-QUALITY-STANDARDS.md
│   ├── TESTING-STANDARDS.md
│   ├── SECURITY-STANDARDS.md
│   ├── DOCUMENTATION-STANDARDS.md
│   └── stacks/
│       └── java-quarkus-vue/     # Reference stack profile
├── workflows/
│   ├── README.md
│   ├── ENGINEERING-LIFECYCLE.md
│   ├── FEATURE-WORKFLOW.md
│   ├── CHANGE-WORKFLOW.md
│   ├── BUG-FIX-WORKFLOW.md
│   └── TECHNICAL-INITIATIVE-WORKFLOW.md
├── templates/
│   ├── README.md
│   ├── LIGHTWEIGHT-CHANGE.md      # R0 only
│   ├── ENGINEERING-BRIEF.md
│   ├── DIAGNOSTIC-REPORT.md
│   ├── ENGINEERING-SPECIFICATION.md
│   ├── TECHNICAL-DESIGN.md
│   ├── ADR.md
│   ├── IMPLEMENTATION-PLAN.md
│   ├── IMPLEMENTATION-SUMMARY.md
│   ├── VERIFICATION-REPORT.md
│   ├── DELIVERY-RECORD.md
│   ├── ESCALATION-REPORT.md
│   └── AGENTS.md                 # Project instruction file for agents
├── skills/
│   ├── README.md
│   └── <skill>/
│       ├── SKILL.md
│       └── references/           # Stack-specific guidance, loaded on demand
├── tooling/                      # Automated checks and metrics
│   ├── check_artefacts.py
│   └── github/                   # CI workflow and CODEOWNERS to copy
└── examples/
    ├── feature-r1/               # Feature, risk tier R1
    └── bugfix-r0/                # Bug Fix, risk tier R0
```

### Directory responsibilities

| Directory | Responsibility |
|---|---|
| `methodology/` | Defines the methodology, principles, lifecycle, and governance |
| `contracts/` | Defines phase inputs, outputs, responsibilities, and transition conditions |
| `operating-model/` | Defines how humans, orchestrators, and specialized agents collaborate |
| `standards/` | Defines technology-independent engineering standards, extended by stack profiles under `standards/stacks/` |
| `workflows/` | Describes operational workflows that orchestrate engineering activities |
| `templates/` | Provides standardized engineering artefacts |
| `skills/` | Contains reusable instructions and capabilities for AI agents |
| `tooling/` | Provides automated checks of artefacts, gates and traceability, and metrics |
| `examples/` | Provides worked examples, also used as tooling test fixtures |

## Automated Controls

Gates and traceability are enforced by checks, not only by discipline. [`tooling/check_artefacts.py`](tooling/README.md) validates artefact metadata, gate order per risk tier, requirement → acceptance criterion → task → test → verification traceability, and that every approval was given by a human who approved the pull request. It also computes the methodology metrics.

## Governance and Traceability

Engineering artefacts are the source of truth, not agent conversations.

All relevant artefacts should be versioned alongside the software project or in an associated engineering repository.

The methodology establishes traceability across:

**Requirement → Specification → Design → Task → Code/Test → Verification → Delivery**

Significant decisions, approvals, deviations, and verification evidence must be recorded.

## Quality and Continuous Improvement

The methodology encourages measurement of engineering effectiveness through indicators such as:

- First-pass verification rate.
- Rework rate.
- Acceptance criteria coverage.
- Escaped defects.
- Change failure rate.
- Engineering lead time.
- Agent intervention rate.

These indicators should be used to identify improvement opportunities, not as isolated productivity targets.

## Design Philosophy

AI-Native Engineering is:

- **Tool agnostic:** It does not depend on a specific AI provider or development environment.
- **Risk proportional:** Verification and approval depth should reflect the impact and risk of a change.
- **Incremental:** Work should be divided into manageable and verifiable units.
- **Human controlled:** AI autonomy is bounded by explicit permissions and approval gates.
- **Evidence driven:** Completion is demonstrated through artefacts and verification results.

## Getting Started

1. Read the methodology document, in particular the risk tiers (§4.5).
2. Understand the phase contracts and the agent operating model.
3. Look at the worked examples in [`examples/`](examples/README.md).

To adopt the methodology in a project:

1. Copy [`templates/AGENTS.md`](templates/AGENTS.md) to the project root and fill it in.
2. Choose or define a stack profile under `standards/stacks/`.
3. Install the skills in the project's agent tool (see [`skills/README.md`](skills/README.md#installation)).
4. Set up the automated checks, `CODEOWNERS` and required reviews ([`tooling/README.md`](tooling/README.md#adoption-in-a-project)).
5. Isolate the agents' execution environment ([Security Standards §11.4](standards/SECURITY-STANDARDS.md)).
6. Start with R0 and R1 changes, then review the metrics and improve the process.

## Status

This repository is the evolving reference for the AI-Native Engineering methodology.

Documents may evolve independently, but changes must remain consistent with the core principles, lifecycle, phase contracts, and operating model.