#!/usr/bin/env python3
"""Automated checks for AI-Native Engineering artefacts.

Standard library only. Two commands:

  check      Validate the engineering artefacts of a repository: metadata,
             lifecycle order and approval gates per risk tier, traceability
             between requirements, acceptance criteria, tasks, tests and
             verification.

  metrics    Compute the methodology metrics (Methodology §10) from the
             artefacts' metadata.

  approvals  On a pull request, verify that every artefact newly set to
             APPROVED / ACCEPTED names an approver who actually approved
             the pull request.

Run `python3 check_artefacts.py <command> --help` for options.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import os
import re
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

# ---------------------------------------------------------------------------
# Methodology model (Methodology §4.5 — Risk Tiers)
# ---------------------------------------------------------------------------

DOC_STATUSES = {"DRAFT", "IN_REVIEW", "APPROVED", "REJECTED", "SUPERSEDED"}
STATUSES = {
    "adr": {"PROPOSED", "ACCEPTED", "REJECTED", "DEPRECATED", "SUPERSEDED"},
    "escalation-report": {"OPEN", "RESOLVED", "WITHDRAWN"},
    "implementation-summary": {"DRAFT", "COMPLETE"},
}
ID_PREFIX = {
    "brief": "CHG",
    "lightweight-change": "CHG",
    "diagnostic-report": "DIAG",
    "specification": "SPEC",
    "technical-design": "DESIGN",
    "adr": "ADR",
    "implementation-plan": "PLAN",
    "implementation-summary": "IMPL",
    "verification-report": "VERIFY",
    "delivery-record": "DELIVERY",
    "escalation-report": "ESC",
}
REQUIRED_FIELDS = ["id", "type", "change", "title", "status", "version", "owner", "created"]
EXTRA_FIELDS = {
    "brief": ["work_type", "risk_tier"],
    "lightweight-change": ["work_type", "risk_tier", "approved_gates"],
    "verification-report": ["verification_level", "result"],
    "delivery-record": ["delivery_status"],
}
ENUMS = {
    "work_type": {"FEATURE", "CHANGE", "BUG_FIX", "TECHNICAL_INITIATIVE"},
    "risk_tier": {"R0", "R1", "R2"},
    "verification_level": {"BASIC", "STANDARD", "EXTENDED"},
    "result": {"PENDING", "PASS", "PASS_WITH_EXCEPTIONS", "FAIL"},
    "delivery_status": {"PREPARED", "APPROVED_FOR_DELIVERY", "DELIVERED"},
    "reproduction": {"REPRODUCED", "PARTIALLY_REPRODUCED", "NOT_REPRODUCED", "BLOCKED"},
}
APPROVED = {"APPROVED", "ACCEPTED"}
NO_GATE = {"implementation-summary", "escalation-report"}
LEVEL_RANK = {"BASIC": 0, "STANDARD": 1, "EXTENDED": 2}
MIN_LEVEL = {"R0": "BASIC", "R1": "STANDARD", "R2": "EXTENDED"}

# Lifecycle order. An artefact may exist only once every required upstream
# artefact exists and has passed its gate.
STAGE = {
    "brief": 1,
    "lightweight-change": 1,
    "diagnostic-report": 2,
    "specification": 3,
    "technical-design": 4,
    "implementation-plan": 5,
    "implementation-summary": 6,
    "verification-report": 7,
    "delivery-record": 8,
}


def required_types(tier: str, work_type: str, present: set[str]) -> set[str]:
    if tier == "R0":
        return {"lightweight-change", "verification-report"}
    req = {"brief", "specification", "implementation-plan", "implementation-summary",
           "verification-report", "delivery-record"}
    if work_type == "BUG_FIX":
        req.add("diagnostic-report")
    if tier == "R2" or "technical-design" in present:
        req.add("technical-design")
    return req


# ---------------------------------------------------------------------------
# Parsing
# ---------------------------------------------------------------------------

FM_LINE = re.compile(r"^([A-Za-z_][A-Za-z0-9_]*)\s*:\s*(.*)$")


def _strip_value(raw: str) -> str:
    raw = raw.strip()
    if raw[:1] in ("'", '"'):
        quote = raw[0]
        end = raw.find(quote, 1)
        return raw[1:end] if end > 0 else raw[1:]
    return re.split(r"\s+#", raw, maxsplit=1)[0].strip()


def parse_front_matter(text: str) -> tuple[dict[str, str] | None, str]:
    lines = text.split("\n")
    if not lines or lines[0].strip() != "---":
        return None, text
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            meta = {}
            for line in lines[1:i]:
                if not line.strip() or line.lstrip().startswith("#"):
                    continue
                m = FM_LINE.match(line)
                if m:
                    meta[m.group(1)] = _strip_value(m.group(2))
            return meta, "\n".join(lines[i + 1:])
    return None, text


def table_rows(body: str, prefix: str) -> list[list[str]]:
    """Rows of Markdown tables whose first cell is an identifier with `prefix`."""
    rows = []
    for line in body.split("\n"):
        if not line.startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if cells and re.fullmatch(rf"{prefix}-\d+", cells[0]):
            rows.append(cells)
    return rows


def is_placeholder_row(cells: list[str]) -> bool:
    return any("[TODO" in c or c == "TODO" for c in cells)


# ---------------------------------------------------------------------------
# Model
# ---------------------------------------------------------------------------

@dataclass
class Artefact:
    path: Path
    meta: dict[str, str]
    body: str

    @property
    def type(self) -> str:
        return self.meta.get("type", "")

    @property
    def status(self) -> str:
        return self.meta.get("status", "")

    @property
    def approved(self) -> bool:
        return self.status in APPROVED

    @property
    def draft(self) -> bool:
        return self.status in ("DRAFT", "")


@dataclass
class Report:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)

    def error(self, where: str, msg: str) -> None:
        self.errors.append(f"ERROR   {where}: {msg}")

    def warn(self, where: str, msg: str) -> None:
        self.warnings.append(f"WARNING {where}: {msg}")


def rel(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


# ---------------------------------------------------------------------------
# Checks
# ---------------------------------------------------------------------------

DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def check_metadata(a: Artefact, where: str, change_id: str | None, cfg: dict, rep: Report) -> None:
    m = a.meta
    typ = a.type
    if typ not in ID_PREFIX:
        rep.error(where, f"unknown type '{typ}'")
        return
    for f in REQUIRED_FIELDS + EXTRA_FIELDS.get(typ, []):
        if not m.get(f):
            rep.error(where, f"missing front matter field '{f}'")
    allowed = STATUSES.get(typ, DOC_STATUSES)
    if a.status and a.status not in allowed:
        rep.error(where, f"invalid status '{a.status}' (allowed: {', '.join(sorted(allowed))})")
    for f, values in ENUMS.items():
        v = m.get(f)
        if v and v != "TODO" and v not in values:
            rep.error(where, f"invalid {f} '{v}' (allowed: {', '.join(sorted(values))})")
    if m.get("id") and not re.fullmatch(rf"{ID_PREFIX[typ]}-\d+", m["id"]):
        rep.error(where, f"id '{m['id']}' must match {ID_PREFIX[typ]}-<number>")
    if change_id and m.get("change") and m["change"] != change_id:
        rep.error(where, f"change '{m['change']}' does not match directory {change_id}")

    # Placeholders are allowed only while drafting.
    if not a.draft and a.status not in ("OPEN",):
        todo_fields = [k for k, v in m.items() if v == "TODO"]
        if todo_fields:
            rep.error(where, f"status {a.status} but fields still TODO: {', '.join(todo_fields)}")
        if "[TODO" in a.body:
            rep.error(where, f"status {a.status} but the document still contains [TODO] placeholders")

    # Approval record (Agent Operating Model §8.3).
    if typ not in NO_GATE:
        by, at = m.get("approved_by", ""), m.get("approved_at", "")
        if a.approved:
            if not by or not at:
                rep.error(where, f"status {a.status} requires approved_by and approved_at")
            if at and not DATE.match(at):
                rep.error(where, f"approved_at '{at}' must be YYYY-MM-DD")
            approvers = cfg.get("approvers") or []
            if by and approvers and by not in approvers:
                rep.error(where, f"approved_by '{by}' is not a declared approver")
        elif by or at:
            rep.warn(where, f"approved_by/approved_at set while status is {a.status}")


def check_change(change_dir: Path, root: Path, adrs: list[Artefact], cfg: dict, rep: Report) -> None:
    m = re.match(r"^(CHG-\d+)", change_dir.name)
    change_id = m.group(1) if m else None
    cwhere = rel(change_dir, root)
    if not change_id:
        rep.error(cwhere, "change directory name must start with CHG-<number>")

    arts: list[Artefact] = []
    for p in sorted(change_dir.rglob("*.md")):
        meta, body = parse_front_matter(p.read_text(encoding="utf-8"))
        where = rel(p, root)
        if meta is None:
            if p.name.lower() != "readme.md":
                rep.error(where, "missing YAML front matter")
            continue
        a = Artefact(p, meta, body)
        check_metadata(a, where, change_id, cfg, rep)
        arts.append(a)

    by_type: dict[str, Artefact] = {}
    escalations = []
    for a in arts:
        if a.type == "escalation-report":
            escalations.append(a)
        elif a.type == "adr":
            adrs.append(a)
        elif a.type in by_type:
            rep.error(rel(a.path, root), f"duplicate artefact of type {a.type}")
        else:
            by_type[a.type] = a

    roots = [t for t in ("brief", "lightweight-change") if t in by_type]
    if len(roots) != 1:
        rep.error(cwhere, "exactly one of brief.md (R1/R2) or change.md (R0, Lightweight Change Record) is required")
        return
    root_art = by_type[roots[0]]
    tier = root_art.meta.get("risk_tier", "")
    work_type = root_art.meta.get("work_type", "")
    if tier not in ENUMS["risk_tier"]:
        return  # already reported
    rwhere = rel(root_art.path, root)
    if root_art.type == "lightweight-change" and tier != "R0":
        rep.error(rwhere, f"the Lightweight Change Record is for R0 only (risk_tier is {tier})")
    if root_art.type == "brief" and tier == "R0":
        rep.warn(rwhere, "R0 work should use the Lightweight Change Record (change.md)")
    if work_type == "TECHNICAL_INITIATIVE" and tier == "R0":
        rep.error(rwhere, "a Technical Initiative is at least R1")

    present = set(by_type)
    required = required_types(tier, work_type, present)

    # Lifecycle order and gates.
    for a in by_type.values():
        stage = STAGE.get(a.type)
        if stage is None:
            continue
        for up in sorted(required, key=lambda t: STAGE[t]):
            if STAGE[up] >= stage:
                continue
            where = rel(a.path, root)
            if up not in by_type:
                rep.error(where, f"{a.type} exists but required upstream artefact '{up}' is missing ({tier})")
            elif up == "implementation-summary":
                if by_type[up].status != "COMPLETE":
                    rep.error(where, f"{a.type} exists but the implementation summary is not COMPLETE")
            elif not by_type[up].approved:
                rep.error(where, f"{a.type} exists but upstream '{up}' has not passed its gate "
                                 f"(status {by_type[up].status})")

    # Verification level and result.
    ver = by_type.get("verification-report")
    if ver:
        vwhere = rel(ver.path, root)
        level, result = ver.meta.get("verification_level", ""), ver.meta.get("result", "")
        if level in LEVEL_RANK and LEVEL_RANK[level] < LEVEL_RANK[MIN_LEVEL[tier]]:
            rep.error(vwhere, f"verification_level {level} is below the {MIN_LEVEL[tier]} minimum for {tier}")
        if ver.approved and result == "PENDING":
            rep.error(vwhere, "an approved Verification Report cannot have result PENDING")
    dlv = by_type.get("delivery-record")
    if dlv and ver and ver.meta.get("result") not in ("PASS", "PASS_WITH_EXCEPTIONS"):
        rep.error(rel(dlv.path, root), f"delivery requires a PASS or PASS_WITH_EXCEPTIONS verification "
                                       f"(result is {ver.meta.get('result')})")
    if dlv and dlv.approved:
        for e in escalations:
            if e.status == "OPEN":
                rep.error(rel(dlv.path, root), f"delivery approved while escalation {e.meta.get('id')} is OPEN")
    for e in escalations:
        if e.status == "OPEN":
            rep.warn(rel(e.path, root), "escalation is OPEN")

    check_traceability(by_type, tier, root, cfg, rep)
    check_adrs(by_type, adrs, root, rep)


def check_traceability(by_type: dict[str, Artefact], tier: str, root: Path, cfg: dict, rep: Report) -> None:
    source = by_type.get("lightweight-change") if tier == "R0" else by_type.get("specification")
    if not source:
        return
    swhere = rel(source.path, root)
    ac_rows = [r for r in table_rows(source.body, "AC") if not is_placeholder_row(r)]
    acs = {r[0]: r for r in ac_rows}
    if not source.draft and not acs:
        rep.error(swhere, "no acceptance criteria (AC-xxx) defined")

    if tier != "R0":
        reqs = {r[0] for r in table_rows(source.body, "REQ") if not is_placeholder_row(r)}
        if not source.draft:
            for ac, row in acs.items():
                linked = set(re.findall(r"REQ-\d+", " ".join(row[1:])))
                if not linked:
                    rep.error(swhere, f"{ac} is not linked to any requirement")
                for r in linked - reqs:
                    rep.error(swhere, f"{ac} references unknown requirement {r}")
            covered = {r for row in ac_rows for r in re.findall(r"REQ-\d+", " ".join(row[1:]))}
            for r in sorted(reqs - covered):
                rep.error(swhere, f"{r} has no acceptance criterion")
        plan = by_type.get("implementation-plan")
        if plan and not plan.draft:
            for r in sorted(reqs):
                if r not in plan.body:
                    rep.error(rel(plan.path, root), f"{r} is not covered by any task")
    else:
        task_rows = table_rows(source.body, "TASK")
        tasks_text = " ".join(" ".join(r) for r in task_rows)
        if not source.draft:
            for ac in acs:
                if ac not in tasks_text:
                    rep.error(swhere, f"{ac} is not covered by any task")

    ver = by_type.get("verification-report")
    if ver and not ver.draft:
        vwhere = rel(ver.path, root)
        ver_rows = {r[0]: r for r in table_rows(ver.body, "AC")}
        for ac in acs:
            if ac not in ver_rows:
                rep.error(vwhere, f"{ac} has no verification result")
            elif ver.meta.get("result") == "PASS" and len(ver_rows[ac]) > 2 \
                    and ver_rows[ac][2].lower() != "pass":
                rep.error(vwhere, f"overall result PASS but {ac} is '{ver_rows[ac][2]}'")

    # Acceptance criteria → automated tests (P3: tests derived from acceptance criteria).
    if "implementation-summary" in by_type or ver:
        globs = cfg.get("test_globs") or []
        if not globs:
            rep.warn(swhere, "test_globs not configured: acceptance-criteria-to-test traceability not checked")
            return
        test_text = read_tests(Path(cfg["_repo"]), globs)
        for ac, row in acs.items():
            if any(c.lower() == "manual" for c in row[1:]):
                continue
            if not re.search(rf"\b{re.escape(ac)}\b", test_text):
                rep.error(swhere, f"{ac} is not referenced by any automated test (searched: {', '.join(globs)})")


_TEST_CACHE: dict[tuple, str] = {}


def read_tests(repo: Path, globs: list[str]) -> str:
    key = (str(repo), tuple(globs))
    if key in _TEST_CACHE:
        return _TEST_CACHE[key]
    chunks = []
    for dirpath, dirnames, filenames in os.walk(repo):
        dirnames[:] = [d for d in dirnames if d not in (".git", "node_modules", "target", "build", "dist")]
        for fn in filenames:
            relpath = os.path.relpath(os.path.join(dirpath, fn), repo).replace(os.sep, "/")
            if any(fnmatch.fnmatch(relpath, g) for g in globs):
                try:
                    chunks.append(Path(dirpath, fn).read_text(encoding="utf-8", errors="ignore"))
                except OSError:
                    pass
    _TEST_CACHE[key] = "\n".join(chunks)
    return _TEST_CACHE[key]


def check_adrs(by_type: dict[str, Artefact], adrs: list[Artefact], root: Path, rep: Report) -> None:
    design = by_type.get("technical-design")
    if not design or not design.approved:
        return
    known = {a.meta.get("id"): a for a in adrs}
    for ref in sorted(set(re.findall(r"ADR-\d+", design.body)) - {"ADR-000"}):
        if ref not in known:
            rep.error(rel(design.path, root), f"references {ref}, which does not exist")
        elif not known[ref].approved:
            rep.error(rel(design.path, root), f"approved design references {ref}, which is not ACCEPTED")


def load_config(path: Path | None) -> dict:
    if path and path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return {}


def cmd_check(args: argparse.Namespace) -> int:
    repo = Path(args.repo).resolve()
    cfg_path = Path(args.config) if args.config else repo / "engineering" / "methodology.json"
    cfg = load_config(cfg_path if cfg_path.is_absolute() else repo / cfg_path)
    cfg["_repo"] = str(repo)
    eng = repo / cfg.get("engineering_dir", "engineering")
    rep = Report()
    if not eng.exists():
        print(f"No engineering directory at {eng}; nothing to check.")
        return 0
    adr_dir = eng / "adr"
    adrs = []
    for p in sorted(adr_dir.glob("*.md")) if adr_dir.exists() else []:
        meta, body = parse_front_matter(p.read_text(encoding="utf-8"))
        if meta is None:
            if p.name.lower() != "readme.md":
                rep.error(rel(p, repo), "missing YAML front matter")
            continue
        a = Artefact(p, meta, body)
        check_metadata(a, rel(p, repo), None, cfg, rep)
        adrs.append(a)
    changes = eng / "changes"
    dirs = sorted(d for d in changes.iterdir() if d.is_dir()) if changes.exists() else []
    for d in dirs:
        check_change(d, repo, adrs, cfg, rep)

    for line in rep.errors + (rep.warnings if not args.quiet else []):
        print(line)
    print(f"\n{len(dirs)} change(s), {len(adrs)} ADR(s): {len(rep.errors)} error(s), {len(rep.warnings)} warning(s).")
    return 1 if rep.errors or (args.strict and rep.warnings) else 0


# ---------------------------------------------------------------------------
# approvals: approved_by must match a human who approved the pull request
# ---------------------------------------------------------------------------

def git_show(rev: str, path: str, repo: Path) -> str | None:
    r = subprocess.run(["git", "show", f"{rev}:{path}"], cwd=repo, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else None


def cmd_approvals(args: argparse.Namespace) -> int:
    repo = Path(args.repo).resolve()
    reviewers = {r.strip() for r in args.reviewers.split(",") if r.strip()}
    diff = subprocess.run(["git", "diff", "--name-only", f"{args.base}...HEAD", "--", "*.md"],
                          cwd=repo, capture_output=True, text=True, check=True).stdout.split()
    errors = 0
    checked = 0
    for path in diff:
        full = repo / path
        if not full.exists():
            continue
        meta, _ = parse_front_matter(full.read_text(encoding="utf-8"))
        if not meta or meta.get("status") not in APPROVED:
            continue
        old = git_show(args.base, path, repo)
        old_meta = parse_front_matter(old)[0] if old else None
        if old_meta and old_meta.get("status") in APPROVED and \
                old_meta.get("version") == meta.get("version") and \
                old_meta.get("approved_by") == meta.get("approved_by"):
            continue  # approval unchanged
        checked += 1
        by = meta.get("approved_by", "")
        if by not in reviewers:
            errors += 1
            print(f"ERROR   {path}: approved_by '{by}' did not approve this pull request "
                  f"(approving reviewers: {', '.join(sorted(reviewers)) or 'none'})")
    print(f"{checked} newly approved artefact(s), {errors} error(s).")
    return 1 if errors else 0


# ---------------------------------------------------------------------------
# metrics (Methodology §10)
# ---------------------------------------------------------------------------

def _date(v: str):
    from datetime import date
    try:
        return date.fromisoformat(v)
    except (TypeError, ValueError):
        return None


def collect(repo: Path, cfg: dict) -> list[dict[str, Artefact | list]]:
    eng = repo / cfg.get("engineering_dir", "engineering") / "changes"
    changes = []
    for d in sorted(x for x in eng.iterdir() if x.is_dir()) if eng.exists() else []:
        arts: dict = {"escalations": [], "all": []}
        for p in sorted(d.rglob("*.md")):
            meta, body = parse_front_matter(p.read_text(encoding="utf-8"))
            if not meta:
                continue
            a = Artefact(p, meta, body)
            arts["all"].append(a)
            if a.type == "escalation-report":
                arts["escalations"].append(a)
            else:
                arts[a.type] = a
        changes.append(arts)
    return changes


def cmd_metrics(args: argparse.Namespace) -> int:
    from collections import Counter
    from statistics import median
    repo = Path(args.repo).resolve()
    cfg = load_config(repo / (args.config or "engineering/methodology.json"))
    changes = collect(repo, cfg)
    tiers, types = Counter(), Counter()
    approved_ver = first_pass = 0
    acs_total = acs_pass = 0
    lead_times = []
    rejected = gated = 0
    escalations = 0
    completed = 0
    for c in changes:
        root = c.get("lightweight-change") or c.get("brief")
        if not root:
            continue
        tier = root.meta.get("risk_tier", "?")
        tiers[tier] += 1
        types[root.meta.get("work_type", "?")] += 1
        escalations += len(c["escalations"])
        for a in c["all"]:
            if a.type not in NO_GATE:
                gated += 1
                rejected += a.status == "REJECTED"
        ver = c.get("verification-report")
        if ver and ver.approved:
            approved_ver += 1
            first_pass += ver.meta.get("version", "").split(".")[0] == "1"
            source = c.get("lightweight-change") if tier == "R0" else c.get("specification")
            acs = {r[0] for r in table_rows(source.body, "AC")} if source else set()
            rows = {r[0]: r for r in table_rows(ver.body, "AC")}
            acs_total += len(acs)
            acs_pass += sum(1 for a in acs if a in rows and len(rows[a]) > 2 and rows[a][2].lower() == "pass")
        end = c.get("delivery-record") if tier != "R0" else ver
        if end and end.approved:
            completed += 1
            start, stop = _date(root.meta.get("created")), _date(end.meta.get("approved_at"))
            if start and stop:
                lead_times.append((stop - start).days)
    pct = lambda n, d: f"{100 * n / d:.0f}%" if d else "n/a"
    result = {
        "changes": len(changes),
        "completed": completed,
        "by_risk_tier": dict(sorted(tiers.items())),
        "by_work_type": dict(sorted(types.items())),
        "first_pass_verification_rate": pct(first_pass, approved_ver),
        "verification_rework_rate": pct(approved_ver - first_pass, approved_ver),
        "acceptance_coverage": pct(acs_pass, acs_total),
        "escalations_per_change": f"{escalations / len(changes):.2f}" if changes else "n/a",
        "approval_rejection_rate": pct(rejected, gated),
        "median_lead_time_days": median(lead_times) if lead_times else "n/a",
    }
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        width = max(len(k) for k in result)
        for k, v in result.items():
            print(f"{k.ljust(width)}  {v}")
        print("\nMetrics are indicators for improvement, not targets (Methodology §10).")
    return 0


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)
    c = sub.add_parser("check", help="validate engineering artefacts")
    c.add_argument("--repo", default=".", help="repository root (default: current directory)")
    c.add_argument("--config", help="configuration file (default: engineering/methodology.json)")
    c.add_argument("--strict", action="store_true", help="treat warnings as errors")
    c.add_argument("--quiet", action="store_true", help="hide warnings")
    c.set_defaults(func=cmd_check)
    mt = sub.add_parser("metrics", help="compute methodology metrics from artefact metadata")
    mt.add_argument("--repo", default=".")
    mt.add_argument("--config")
    mt.add_argument("--json", action="store_true", help="JSON output")
    mt.set_defaults(func=cmd_metrics)
    a = sub.add_parser("approvals", help="check approvals against pull request reviewers")
    a.add_argument("--repo", default=".")
    a.add_argument("--base", required=True, help="base commit or branch of the pull request")
    a.add_argument("--reviewers", required=True, help="comma-separated logins that approved the pull request")
    a.set_defaults(func=cmd_approvals)
    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
