-- Bind :task_id and an exclusive ISO-8601 :cutoff with timezone.
-- One aggregate row for an existing task. No row for an absent task or invalid date.
-- Use a read-only Forge snapshot. Keep questions, instructions and IDs private.
WITH scope AS (
    SELECT id, julianday(:cutoff) AS until_day
    FROM task WHERE id = :task_id AND julianday(created_at) < julianday(:cutoff)
), decisions AS (
    SELECT d.id, julianday(d.answered_at) < s.until_day AS answered
    FROM human_decision_request d JOIN scope s ON s.id = d.task_id
    WHERE julianday(d.created_at) < s.until_day
), waits AS (
    SELECT w.request_id, w.finding_id, w.authorization_version, w.disposition, w.instructions
    FROM review_finding_wait w JOIN scope s ON s.id = w.task_id
    WHERE julianday(w.created_at) < s.until_day
), conditions AS (
    SELECT DISTINCT finding_id, authorization_version, disposition, instructions
    FROM waits
), mixed AS (
    SELECT DISTINCT r.request_id
    FROM review_finding_routes r JOIN scope s ON s.id = r.task_id
    WHERE julianday(r.created_at) < s.until_day
      AND r.request_id IN (SELECT request_id FROM waits)
      AND NOT EXISTS (
          SELECT 1 FROM waits w
          WHERE w.request_id = r.request_id AND w.finding_id = r.finding_id
      )
)
SELECT (SELECT count(*) FROM decisions) AS requests_created,
       (SELECT count(*) FROM decisions WHERE answered) AS answers_recorded,
       (SELECT count(*) FROM waits) AS wait_rows,
       (SELECT count(DISTINCT finding_id) FROM waits) AS waiting_findings,
       (SELECT count(*) FROM conditions) AS distinct_conditions,
       (SELECT count(*) FROM waits WHERE disposition = 'wait_for_evidence') AS evidence_rows,
       (SELECT count(*) FROM waits WHERE disposition = 'wait_for_design') AS design_rows,
       (SELECT count(DISTINCT request_id) FROM waits) AS requests_with_waits,
       (SELECT count(*) FROM mixed) AS mixed_requests
FROM scope;
