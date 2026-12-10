# Tooling

Automated controls that turn the methodology's rules into checks a pull request must pass. Without them, gates and traceability rely on discipline alone.

`check_artefacts.py` uses only the Python standard library (Python 3.10 or later).

## What is checked

### `check` — artefacts, gates and traceability

Run on every pull request.

| Area | Rule | Source |
|---|---|---|
| Metadata | Front matter present, required fields, valid values, identifiers consistent with the change directory | `templates/README.md` |
| Placeholders | No `TODO` or `[TODO]` in an artefact that is `IN_REVIEW`, `APPROVED` or `COMPLETE` | Templates completion rules |
| Approval record | `APPROVED` / `ACCEPTED` requires `approved_by` and `approved_at`; `approved_by` must be a declared approver | Agent Operating Model §8.3 |
| Gate order | An artefact may exist only if every upstream artefact required for the risk tier exists and has passed its gate | Methodology §4.5, Phase Contracts |
| Risk tier | Lightweight Change Record for R0 only; Technical Initiative at least R1; Technical Design required at R2 | Methodology §4.5 |
| Verification | Verification level at least the tier minimum; no delivery after a failed verification; an approved PASS report has every acceptance criterion at Pass | Phase Contracts §8 |
| Traceability | Every requirement has an acceptance criterion; every acceptance criterion links to a known requirement; every requirement (or, at R0, criterion) is covered by a task; every criterion has a verification result | Methodology §7.2 |
| Tests | Every automated acceptance criterion (`AC-xxx`) is referenced by at least one test file | Phase Contracts §6, test-first rule |
| ADRs | An approved Technical Design only references ADRs that exist and are `ACCEPTED` | Phase Contracts §5 |
| Escalations | No approved delivery while an escalation is `OPEN` | Agent Operating Model §9 |

### `approvals` — approvals come from humans who reviewed

On a pull request, every artefact newly set to `APPROVED` or `ACCEPTED` must name in `approved_by` a GitHub login that approved the pull request. An agent writing `approved_by` itself therefore fails the check.

Combined with `CODEOWNERS` and "Require review from Code Owners", this makes a gate an enforced pull request review rather than a field in a document.

### `metrics` — methodology metrics

Computes the indicators of Methodology §10 from the artefacts' metadata: changes by tier and work type, first-pass verification rate, verification rework rate, acceptance coverage, escalations per change, approval rejection rate and median lead time.

Metrics are indicators for improvement, not targets.

## Adoption in a project

1. Copy `check_artefacts.py` to `tools/check_artefacts.py`.
2. Create `engineering/methodology.json`:

   ```json
   {
     "engineering_dir": "engineering",
     "test_globs": ["src/test/*", "frontend/tests/*"],
     "approvers": ["github-login-1", "github-login-2"]
   }
   ```

   - `test_globs`: where to look for acceptance criterion identifiers in tests (`fnmatch` patterns, relative to the repository root; `*` also matches `/`).
   - `approvers`: GitHub logins allowed to approve artefacts. Leave empty to accept any approver.

3. Copy `github/engineering-checks.yml` to `.github/workflows/`.
4. Copy `github/CODEOWNERS.example` to `.github/CODEOWNERS`, adapt the teams, and enable "Require review from Code Owners" in the branch protection rules.
5. Make the two checks required status checks.

## Usage

```bash
python3 tools/check_artefacts.py check            # validate artefacts
python3 tools/check_artefacts.py check --strict   # warnings fail too
python3 tools/check_artefacts.py metrics --json   # metrics
python3 tools/check_artefacts.py approvals --base origin/main --reviewers alice,bob
```

## Development

```bash
python3 -m unittest discover -s tooling/tests -v
```

The examples in `../examples/` are complete artefact sets and must pass `check --strict`. The tests mutate copies of them to verify that each rule reports violations.

## Limits

- The checks validate structure, gates and traceability. They do not judge whether a specification is good or a test is meaningful: that remains the human reviewer's job.
- `approvals` relies on GitHub logins in `approved_by`. Other platforms need an equivalent step.
- Traceability to tests is textual: a test must contain the `AC-xxx` identifier, for example in its name or display name.
