"""Tests for check_artefacts.py. Run: python3 -m unittest discover -s tooling/tests"""

import contextlib
import io
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import check_artefacts as ca  # noqa: E402

EXAMPLES = HERE.parent.parent / "examples"
CHG1 = "engineering/changes/CHG-001"


def run(*argv):
    out = io.StringIO()
    ca._TEST_CACHE.clear()
    with contextlib.redirect_stdout(out):
        rc = ca.main(list(argv))
    return rc, out.getvalue()


class ExampleRepo(unittest.TestCase):
    """Copies examples/feature-r1 to a temporary directory for mutation."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.repo = self.tmp / "repo"
        shutil.copytree(EXAMPLES / "feature-r1", self.repo)

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def edit(self, rel, old, new):
        p = self.repo / rel
        s = p.read_text()
        self.assertIn(old, s)
        p.write_text(s.replace(old, new, 1))

    def check(self):
        return run("check", "--repo", str(self.repo))

    def assertError(self, pattern):
        rc, out = self.check()
        self.assertEqual(rc, 1, out)
        self.assertRegex(out, pattern)


class TestExamples(unittest.TestCase):
    def test_examples_pass(self):
        for name in ("feature-r1", "bugfix-r0"):
            rc, out = run("check", "--repo", str(EXAMPLES / name), "--strict")
            self.assertEqual(rc, 0, f"{name}:\n{out}")


    def test_metrics(self):
        rc, out = run("metrics", "--repo", str(EXAMPLES / "feature-r1"), "--json")
        self.assertEqual(rc, 0)
        self.assertIn('"acceptance_coverage": "100%"', out)
        self.assertIn('"median_lead_time_days": 8', out)


    def test_templates_have_valid_front_matter(self):
        templates = HERE.parent.parent / "templates"
        for t in sorted(templates.glob("*.md")):
            if t.name in ("README.md", "AGENTS.md"):
                continue
            meta, _ = ca.parse_front_matter(t.read_text())
            self.assertIsNotNone(meta, t.name)
            self.assertIn(meta["type"], ca.ID_PREFIX, t.name)
            for f in ca.REQUIRED_FIELDS + ca.EXTRA_FIELDS.get(meta["type"], []):
                self.assertIn(f, meta, f"{t.name}: {f}")


class TestChecks(ExampleRepo):
    def test_downstream_requires_approved_upstream(self):
        self.edit(f"{CHG1}/specification.md", "status: APPROVED", "status: IN_REVIEW")
        self.assertError(r"implementation-plan exists but upstream 'specification' has not passed its gate")

    def test_approval_requires_approver(self):
        self.edit(f"{CHG1}/brief.md", "approved_by: a.martin", 'approved_by: ""')
        self.assertError(r"requires approved_by and approved_at")

    def test_unknown_approver(self):
        self.edit(f"{CHG1}/brief.md", "approved_by: a.martin", "approved_by: some-agent")
        self.assertError(r"'some-agent' is not a declared approver")

    def test_placeholder_in_approved_document(self):
        self.edit(f"{CHG1}/specification.md", "Other search criteria.", "[TODO]")
        self.assertError(r"still contains \[TODO\]")

    def test_acceptance_criterion_without_test(self):
        self.edit("frontend/tests/customer-search.spec.ts", "AC-005", "AC-999")
        self.assertError(r"AC-005 is not referenced by any automated test")

    def test_requirement_without_acceptance_criterion(self):
        self.edit(f"{CHG1}/specification.md", "| AC-004 | REQ-003 |", "| AC-004 | REQ-001 |")
        self.assertError(r"REQ-003 has no acceptance criterion")

    def test_unverified_acceptance_criterion(self):
        self.edit(f"{CHG1}/verification-report.md", "| AC-005 | End-to-end test | Pass |", "| AC-005 | End-to-end test | Not Executed |")
        self.assertError(r"overall result PASS but AC-005 is 'Not Executed'")

    def test_verification_level_below_tier(self):
        self.edit(f"{CHG1}/verification-report.md", "verification_level: STANDARD", "verification_level: BASIC")
        self.assertError(r"BASIC is below the STANDARD minimum for R1")

    def test_delivery_after_failed_verification(self):
        self.edit(f"{CHG1}/verification-report.md", "result: PASS", "result: FAIL")
        self.assertError(r"delivery requires a PASS")

    def test_r2_requires_design(self):
        self.edit(f"{CHG1}/brief.md", "risk_tier: R1", "risk_tier: R2")
        (self.repo / CHG1 / "technical-design.md").unlink()
        self.assertError(r"required upstream artefact 'technical-design' is missing \(R2\)")

    def test_r2_requires_extended_verification(self):
        self.edit(f"{CHG1}/brief.md", "risk_tier: R1", "risk_tier: R2")
        self.assertError(r"STANDARD is below the EXTENDED minimum for R2")

    def test_lightweight_record_only_for_r0(self):
        root = self.tmp / "r0"
        shutil.copytree(EXAMPLES / "bugfix-r0", root)
        p = root / "engineering/changes/CHG-002/change.md"
        p.write_text(p.read_text().replace("risk_tier: R0", "risk_tier: R1"))
        rc, out = run("check", "--repo", str(root))
        self.assertEqual(rc, 1)
        self.assertIn("Lightweight Change Record is for R0 only", out)

    def test_invalid_enum(self):
        self.edit(f"{CHG1}/brief.md", "work_type: FEATURE", "work_type: EPIC")
        self.assertError(r"invalid work_type 'EPIC'")

    def test_open_escalation_blocks_delivery(self):
        (self.repo / CHG1 / "escalations").mkdir()
        (self.repo / CHG1 / "escalations" / "ESC-001.md").write_text(
            "---\nid: ESC-001\ntype: escalation-report\nchange: CHG-001\ntitle: t\nstatus: OPEN\n"
            "version: 1.0\nowner: x\ncreated: 2026-11-09\n---\n# Escalation\n")
        self.assertError(r"delivery approved while escalation ESC-001 is OPEN")

    def test_front_matter_parsing(self):
        meta, body = ca.parse_front_matter('---\na: x  # comment\nb: "q # not a comment"\n---\nbody')
        self.assertEqual(meta, {"a": "x", "b": "q # not a comment"})
        self.assertEqual(body, "body")


class TestApprovals(ExampleRepo):
    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.repo, check=True, capture_output=True)

    def test_approver_must_have_approved_the_pull_request(self):
        self.git("init", "-q")
        self.git("-c", "user.email=t@t", "-c", "user.name=t", "add", ".")
        self.edit(f"{CHG1}/specification.md", "status: APPROVED", "status: IN_REVIEW")
        self.git("-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qam", "base", "--allow-empty")
        self.git("add", ".")
        self.git("-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qam", "base2", "--allow-empty")
        self.git("tag", "base")
        self.edit(f"{CHG1}/specification.md", "status: IN_REVIEW", "status: APPROVED")
        self.git("-c", "user.email=t@t", "-c", "user.name=t", "commit", "-qam", "approve")

        rc, out = run("approvals", "--repo", str(self.repo), "--base", "base", "--reviewers", "l.bernard")
        self.assertEqual(rc, 1, out)
        self.assertIn("approved_by 'a.martin' did not approve", out)

        rc, out = run("approvals", "--repo", str(self.repo), "--base", "base", "--reviewers", "a.martin,l.bernard")
        self.assertEqual(rc, 0, out)


if __name__ == "__main__":
    unittest.main()
