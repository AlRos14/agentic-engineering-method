"""Run with python3 -m unittest discover -s tools."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from review_coverage import finding_problems


class FindingRoutes(unittest.TestCase):
    def problems(self, severity="P1", status="open", **extras):
        finding = dict(id="F1", severity=severity, status=status, **extras)
        return list(finding_problems("report", finding, "head"))

    def test_wait_never_grants_acceptance(self):
        for route in ("wait_for_design", "wait_for_evidence"):
            with self.subTest(route=route):
                self.assertTrue(self.problems(route=route, resume_when="Recorded evidence arrives"))
                self.assertTrue(self.problems(status=route))
                self.assertTrue(self.problems("P3", route=route, resume_when=" "))
                self.assertTrue(self.problems("P2", "accepted", route=route, reference="decision"))

    def test_approval_scope(self):
        self.assertTrue(self.problems("P0", "waived", reference="approval"))
        self.assertTrue(self.problems("P1", "accepted", reference="approval"))
        self.assertTrue(self.problems("P1", "waived", reference=" "))
        self.assertTrue(self.problems("P1", "waived", reference="decision"))
        self.assertTrue(self.problems("P1", "waived", reference="decision", authority=" "))
        self.assertFalse(self.problems("P1", "waived", reference="decision", authority="risk owner"))
        self.assertTrue(self.problems("P2"))
        self.assertTrue(self.problems("P2", "accepted"))
        self.assertFalse(self.problems("P2", "accepted", reference="decision"))
        self.assertFalse(self.problems("P3"))

    def test_refutation_requires_a_control_and_cannot_replace_a_wait(self):
        proof = dict(reference="Independent recheck on the original revision",
                     control="Wrong source rejected, correct source accepted")
        self.assertTrue(self.problems(status="refuted", reference="could not repeat"))
        self.assertTrue(self.problems(status="refuted", control="valid case"))
        self.assertTrue(self.problems(status="refuted", route="wait_for_evidence", **proof))
        self.assertFalse(self.problems(status="refuted", **proof))

    def test_unknown_status_or_priority_fails_closed(self):
        self.assertTrue(self.problems(status="pending"))
        self.assertTrue(self.problems(status=None))
        self.assertTrue(self.problems(severity="minor"))

    @patch("review_coverage.is_ancestor")
    def test_fix_must_be_in_history(self, ancestor):
        ancestor.return_value = True
        self.assertFalse(self.problems(status="fixed", fixed_in="a" * 40))
        ancestor.assert_called_once_with("a" * 40, "head")
        ancestor.return_value = False
        self.assertTrue(self.problems(status="fixed", fixed_in="a" * 40))
        self.assertTrue(self.problems(status="fixed", fixed_in="a" * 40, route="wait_for_design"))

    @patch("review_coverage.is_ancestor", return_value=True)
    def test_fixed_requires_a_reviewed_commit_and_exact_id(self, ancestor):
        for ref in ("HEAD", "main", "a" * 7, None):
            self.assertTrue(self.problems(status="fixed", fixed_in=ref))
        ancestor.assert_not_called()
        fix = "a" * 40
        row = dict(id="F1", severity="P2", status="fixed", fixed_in=fix)
        self.assertTrue(list(finding_problems("report", row, "head", set())))
        with patch("review_coverage.touches_only_records", return_value=False):
            self.assertFalse(list(finding_problems("report", row, "head", {fix})))
        for invalid in (None, {}, dict(row, id=" "), dict(row, status="cancelled")):
            self.assertTrue(list(finding_problems("report", invalid, "head", {fix})))


class ReviewHistory(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.git("init", "--quiet")
        self.git("config", "user.name", "Reviewer fixture")
        self.git("config", "user.email", "fixture@example.invalid")
        self.git("config", "commit.gpgsign", "false")
        self.base = self.commit("app", "base")
        self.git("checkout", "-qb", "pkt/PKT-001")
        self.first = self.commit("app", "defect")
        self.fix = self.commit("app", "correction")

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.root, capture_output=True,
                              check=True, text=True).stdout.strip()

    def commit(self, path, text):
        target = self.root / path
        target.parent.mkdir(exist_ok=True)
        target.write_text(text)
        self.git("add", path)
        self.git("commit", "-m", path)
        return self.git("rev-parse", "HEAD")

    def record(self, **fields):
        record = dict(schema=1, packet="PKT-001", base=self.base, head=self.fix,
                      kind="baseline", verdict="GO", findings=[],
                      reviewer=dict(role="reviewer", model="test", run="run-1"))
        return {**record, **fields}

    def write_record(self, name="main", **fields):
        return self.commit(f".review/{name}.json", json.dumps(self.record(**fields)))

    def check(self, code, message, *args):
        checker = Path(__file__).with_name("review_coverage.py").resolve()
        result = subprocess.run([sys.executable, checker, "--base", self.base, *args],
                                cwd=self.root, capture_output=True, text=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        self.assertIn(message, result.stdout + result.stderr)

    def test_delta_closes_fix_independent_of_filename_order(self):
        finding = dict(id="F1", severity="P2", status="fixed", fixed_in=self.fix)
        report = self.record(head=self.first, verdict="NO-GO", findings=[finding])
        self.commit(".review/Z baseline.json", json.dumps(report))
        self.check(1, "fix needs independent review coverage")
        delta = self.record(base=self.first, kind="delta")
        self.commit(".review/02 delta.json", json.dumps(delta))
        self.check(0, "COVERAGE: OK")
        finding["fixed_in"] = "HEAD"
        self.commit(".review/Z baseline.json", json.dumps(report))
        self.check(1, "full fix commit")

    def test_incomplete_or_unpinned_record_cannot_cover_work(self):
        self.commit(".review/report.json", "{")
        self.check(1, "expected a review record")
        self.commit(".review/report.json", json.dumps(dict(base=self.base, head="HEAD", findings=[])))
        self.check(1, "invalid or unrelated review range")

    def test_record_contract_and_terminal_go(self):
        for fields, reason in [
            (dict(packet="PKT-002"), "expected packet"),
            (dict(packet=None), "expected packet"),
            (dict(kind="delta"), "expected baseline"),
            (dict(schema=True), "schema 1"),
            (dict(reviewer={}), "missing reviewer"),
            (dict(verdict=None), "unknown review verdict"),
            (dict(verdict="pass"), "unknown review verdict"),
            (dict(verdict="NO-GO"), "NO-GO needs"),
            (dict(verdict="NO-GO", findings=[dict(id="F1", severity="P1", status="fixed",
                                                  fixed_in=self.fix)]), "end in GO"),
        ]:
            with self.subTest(fields=fields):
                self.write_record(**fields)
                self.check(1, reason)
        self.write_record()
        self.check(0, "COVERAGE: OK")
        self.check(2, "expected --packet", "--packet", "PKT-002")

    def test_explicit_packet_for_detached_ci(self):
        sha = self.write_record()
        self.check(2, "expected --packet", "--head", sha)
        self.check(0, "COVERAGE: OK", "--head", sha, "--packet", "PKT-001")
        self.check(1, "expected packet", "--head", sha, "--packet", "OTHER")

    def test_unrelated_records_inherited_from_main_do_not_count(self):
        self.base = self.write_record(packet="PREVIOUS")
        self.fix = self.commit("app", "new work")
        self.check(1, "uncovered commit")
        self.write_record("new")
        self.check(0, "COVERAGE: OK")

    def test_overlap_gap_and_unreviewed_tail(self):
        last = self.commit("app", "new change")
        self.write_record(head=self.first)
        self.write_record("next", kind="delta", base=self.fix, head=last)
        self.check(1, "expected delta")
        self.write_record("next", kind="delta", base=self.base, head=last)
        self.check(1, "expected delta")
        self.write_record("next", kind="delta", base=self.first, head=last)
        self.check(0, "COVERAGE: OK")
        self.commit(".review/other.py", "not a review")
        self.check(1, "uncovered commit")

    def test_merge_requires_packet_diff_and_accepts_original_unit_fix(self):
        # Both refs must coexist. The second parent already contains pricing,
        # so the diff from that parent would omit a file in the PR.
        self.git("checkout", "-qb", "unit/PKT-001/01", self.base)
        unit = self.commit("pricing", "correction")
        self.git("checkout", "-q", "pkt/PKT-001")
        self.git("merge", "-q", "--no-ff", "-m", "integrate", "unit/PKT-001/01")
        merge = self.git("rev-parse", "HEAD")
        self.assertEqual(self.git("diff", "--name-only", unit, merge), "app")
        self.assertEqual(self.git("diff", "--name-only", self.base, merge), "app\npricing")
        self.write_record(base=unit, head=merge)
        self.check(1, "first-parent history")
        self.write_record(head=unit)
        self.check(1, "first-parent history")
        finding = dict(id="F1", severity="P1", status="fixed", fixed_in=unit)
        self.write_record(verdict="NO-GO", findings=[finding])
        self.check(1, "fix needs independent review coverage")
        self.write_record("next", kind="delta", base=self.fix, head=merge)
        self.check(0, "COVERAGE: OK")
        self.write_record(verdict="NO-GO", findings=[dict(finding, fixed_in=merge)])
        self.check(0, "COVERAGE: OK")
        self.write_record(verdict="NO-GO", findings=[dict(finding, fixed_in=self.base)])
        self.check(1, "fix needs independent review coverage")

    def test_go_does_not_close_a_carried_wait(self):
        wait = dict(id="F1", severity="P1", status="open",
                    route="wait_for_evidence", resume_when="Recorded response verified")
        self.write_record(head=self.first, verdict="NO-GO", findings=[wait])
        self.write_record("next", kind="delta", base=self.first)
        self.check(1, "F1 P1 is open")

    def test_refutation_rechecks_the_same_revision_without_a_fake_fix(self):
        finding = dict(id="F1", severity="P1", status="open")
        self.write_record(verdict="NO-GO", findings=[finding])
        self.check(1, "F1 P1 is open")
        finding.update(status="refuted", reference="review run 2 on the original head")
        self.write_record(findings=[finding])
        self.check(1, "working control")
        finding["control"] = "Valid input still passes and the invalid input is rejected"
        self.write_record(findings=[finding])
        self.check(0, "COVERAGE: OK")
        self.assertEqual(self.git("diff", "--name-only", self.fix, "HEAD"), ".review/main.json")

    def test_review_record_is_not_a_fix(self):
        finding = dict(id="F1", severity="P1", status="open")
        record = self.write_record(verdict="NO-GO", findings=[finding])
        self.write_record("delta", kind="delta", base=self.fix, head=record)
        self.write_record(verdict="NO-GO", findings=[dict(finding, status="fixed", fixed_in=record)])
        self.check(1, "record-only fix")
