"""Regression cases for the read-only Forge owner-effort measurement."""
from pathlib import Path
import sqlite3
import unittest

SQL = (Path(__file__).resolve().parents[1] / "experiments" / "EXP-004-owner-decisions.sql").read_text()


class OwnerDecisions(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE task(id, created_at);
            CREATE TABLE human_decision_request(id, task_id, created_at, answered_at);
            CREATE TABLE review_finding_wait(task_id, request_id, finding_id,
                authorization_version, disposition, instructions, created_at);
            CREATE TABLE review_finding_routes(task_id, request_id, finding_id, created_at);
            INSERT INTO task VALUES ('A','2026-01-01'),('B','2026-01-01');
        """)

    def report(self, task="A", cutoff="2026-02-01T00:00:00Z"):
        self.db.execute("PRAGMA query_only=ON")
        return self.db.execute(SQL, {"task_id": task, "cutoff": cutoff}).fetchone()

    def test_missing_is_different_from_no_activity(self):
        self.assertIsNone(self.report("missing"))
        self.assertIsNone(self.report(cutoff="unknown"))
        self.assertIsNone(self.report(cutoff="2025-12-01"))
        self.assertEqual(self.report(), (0,) * 9)

    def test_only_answers_already_recorded_at_cutoff(self):
        self.db.executescript("""
            INSERT INTO human_decision_request VALUES
              ('a','A','2026-01-02','2026-01-03'),
              ('b','A','2026-01-02',NULL),
              ('c','A','2026-01-02','2026-02-01T01:00:00+01:00'),
              ('d','A','2026-02-02','2026-02-03'),
              ('e','B','2026-01-02','2026-01-03');
        """)
        self.assertEqual(self.report(), (3, 1) + (0,) * 7)

    def test_waits_are_neither_owner_answers_nor_savings(self):
        self.db.executescript("""
            INSERT INTO review_finding_wait VALUES
              ('A','r1','f',1,'wait_for_evidence','same','2026-01-02'),
              ('A','r2','f',1,'wait_for_evidence','same','2026-01-03'),
              ('A','r2','g',1,'wait_for_design','same','2026-01-03'),
              ('A','r3','f',2,'wait_for_evidence','same','2026-01-04'),
              ('A','r4','f',2,'wait_for_evidence','changed','2026-01-05'),
              ('A','r5','f',2,'wait_for_design','changed','2026-01-06'),
              ('A','r6','f',2,'wait_for_design','later','2026-02-01'),
              ('B','r7','k',1,'wait_for_design','other','2026-01-05');
            INSERT INTO review_finding_routes
              SELECT task_id, request_id, finding_id, created_at FROM review_finding_wait;
            INSERT INTO review_finding_routes VALUES
              ('A','r2','x','2026-01-03'),('A','r2','y','2026-01-03'),
              ('B','r3','z','2026-01-04'),('A','r1','w','2026-02-01');
        """)
        self.assertEqual(self.report(), (0, 0, 6, 2, 5, 4, 2, 5, 1))
