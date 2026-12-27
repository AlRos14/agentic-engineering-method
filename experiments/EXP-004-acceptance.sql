-- EXP-004. Bind :task_id and an ISO-8601 :cutoff with timezone.
-- One row per changed integration, including candidates without feedback.
-- Keep earlier check authorizations visible so they can be excluded by hand.
WITH changed AS (
  SELECT i.id, i.task_id, i.repo_id, i.target_workspace_id AS workspace_id,
         i.target_after_sha AS head, i.finished_at AS integrated_at,
         julianday(i.finished_at) AS start_day,
         lead(julianday(i.finished_at), 1, julianday(:cutoff)) OVER (
           PARTITION BY i.task_id, i.repo_id ORDER BY julianday(i.finished_at), i.id
         ) AS end_day
  FROM work_unit_repository_integration i
  WHERE i.task_id = :task_id AND i.outcome = 'success'
    AND i.target_after_sha IS NOT NULL AND i.target_before_sha <> i.target_after_sha
    AND julianday(i.finished_at) < julianday(:cutoff)
), reports AS (
  SELECT i.id, r.report_artifact_id, r.verdict, c.policy_revision,
         julianday(r.created_at) AS report_day,
         row_number() OVER (
           PARTITION BY i.id ORDER BY julianday(r.created_at), r.report_artifact_id
         ) AS ordinal,
         (SELECT count(*) FROM review_finding f
          WHERE f.task_id = i.task_id AND f.repo_id = i.repo_id
            AND f.report_artifact_id = r.report_artifact_id) AS new_findings
  FROM changed i
  JOIN review_checkpoint c ON c.task_id = i.task_id AND c.repo_id = i.repo_id
    AND c.head_commit = i.head AND julianday(c.created_at) >= i.start_day
  JOIN review_range_report r ON r.task_id = i.task_id AND r.repo_id = i.repo_id
    AND r.checkpoint_id = c.id AND julianday(r.created_at) >= i.start_day
    AND julianday(r.created_at) < i.end_day
), results AS (
  SELECT i.id, q.authorization_version, q.check_definition_id, v.status,
         julianday(v.finished_at) AS result_day,
         row_number() OVER (
           PARTITION BY i.id ORDER BY julianday(v.finished_at), v.id
         ) AS ordinal
  FROM changed i
  JOIN validation_check_request q ON q.task_id = i.task_id
    AND q.subject_kind = 'task_integration' AND q.subject_id = i.task_id
    AND q.trigger_kind = 'after_integration' AND q.baseline = 0
    AND q.workspace_id = i.workspace_id AND q.commit_sha = i.head
    AND julianday(q.created_at) >= i.start_day AND q.state = 'completed'
  JOIN workspace w ON w.id = i.workspace_id AND w.task_id = i.task_id AND w.repo_id = i.repo_id
  JOIN validation_run v ON v.task_id = q.task_id
    AND v.id = q.candidate_run_id AND v.check_request_id = q.id
    AND v.workspace_id = q.workspace_id AND v.commit_sha = q.commit_sha
    AND v.workspace_snapshot_digest = q.workspace_snapshot_digest
    AND v.catalog_check_id = q.check_definition_id AND v.definition_digest = q.definition_digest
    AND v.status IN ('passed', 'failed')
    AND julianday(v.finished_at) >= i.start_day AND julianday(v.finished_at) < i.end_day
)
SELECT i.repo_id, i.head, i.integrated_at, r.policy_revision,
       (SELECT count(*) FROM reports x WHERE x.id = i.id) AS report_count,
       (SELECT sum(new_findings) FROM reports x WHERE x.id = i.id) AS new_findings,
       r.verdict AS first_verdict, round((r.report_day - i.start_day) * 1440, 2) AS review_minutes,
       (SELECT count(*) FROM results x WHERE x.id = i.id) AS check_count,
       v.authorization_version, v.check_definition_id AS first_definition, v.status AS first_result,
       round((v.result_day - i.start_day) * 1440, 2) AS check_minutes,
       (SELECT count(*) FROM results x WHERE x.id = i.id AND x.status = 'failed'
          AND (r.report_day IS NULL OR x.result_day < r.report_day)) AS failures_before_first_report
FROM changed i
LEFT JOIN reports r ON r.id = i.id AND r.ordinal = 1
LEFT JOIN results v ON v.id = i.id AND v.ordinal = 1
ORDER BY i.repo_id, i.start_day, i.id;
