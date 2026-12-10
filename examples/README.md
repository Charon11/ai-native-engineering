# Examples

Worked examples of the methodology applied end to end. Each example is a minimal repository layout: engineering artefacts, configuration and excerpts of the tests that trace acceptance criteria.

Both examples pass `tooling/check_artefacts.py check --strict`. They also serve as reference fixtures for the tooling tests.

| Example | Work type | Risk tier | What it shows |
|---|---|---|---|
| [`feature-r1/`](feature-r1/engineering/changes/CHG-001/brief.md) | Feature | R1 | Full artefact chain: Brief, Specification, optional Technical Design, Plan with test-first task, Implementation Summary, Verification Report, Delivery Record; G1 and G2 reviewed together; G5 covers the code review |
| [`bugfix-r0/`](bugfix-r0/engineering/changes/CHG-002/change.md) | Bug Fix | R0 | Lightweight Change Record with one approval for G1+G2+G4; regression test failing before the fix; G6 combined with G5 |

```bash
python3 tooling/check_artefacts.py check --repo examples/feature-r1
python3 tooling/check_artefacts.py metrics --repo examples/feature-r1
```

The application code is not included: test files are illustrative excerpts showing how tests reference acceptance criteria. Names, logins and pull request numbers are fictitious.

Examples are illustrative. They must not be treated as project requirements.
