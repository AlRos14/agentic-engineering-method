# EXP-004 — Executable acceptance comparison

## Observation before activation

The observation covers a single open R2 packet before activation of
the new checks. The original snapshot stays with the operator.

| Stored record | Count | Interpretation |
|---|---:|---|
| Independent range reports | 114 | 75 backend and 39 infrastructure |
| Change requests | 113 | 11 introduced no new finding. Carried findings may legitimately block approval |
| Passing reports | 1 | Does not establish packet acceptance |
| Findings | 223 | 216 recorded as fixed. Seven remained open |
| Project catalog definitions | 0 | No executable definition to select |
| Task validation requests and runs | 0 | Agents also ran tests in their own sessions. Those are outside this count |

Count one report per report artifact, one finding per ledger ID and one
resolution per resolved finding. Join new findings by their originating
report. Count validation requests and runs by task, definitions by project.
Do not count retry attempts as reviews or infer time spent from report counts.
All backend reports had one base, as did all infrastructure reports. In 54
reviewer prompts Forge directed attention to a comparable delta. An unchanged
base alone cannot tell us how much code an agent examined.

## Reproduce the baseline

Run the [read-only SQLite query](EXP-004-acceptance.sql) on a Forge
snapshot with the V219 or V220 schema. Bind `:task_id` to the packet
and `:cutoff` to the exclusive observation time in UTC. Use the cutoff retained
with the original snapshot. The output contains internal
repository IDs and revisions. Keep it with the operator.

| Repository | Changed integrations | With a report before the next change or cutoff | Reports in those windows | Median minutes to first report |
|---|---:|---:|---:|---:|
| Backend | 94 | 48 | 48 | 9.49 |
| Infrastructure | 36 | 33 | 36 | 6.42 |

The clock starts at successful integration. A newer revision in the same
repository closes the window. A no-op does not restart the clock. Count
a report only if its checkpoint was created in that window on that head
and the report arrived in time. Keep rows without results and omit them
from the latency median. These windows account for 84 of the 114 reports.
The other 30 remain part of the packet cost. Several changes can share a
later review. A missing result in a window says nothing about approval.

Check time measures the first recorded candidate pass or failure. The
query excludes start failures and cannot infer whether a selected command
was required before review. Verify the recorded authorization and check
version when selecting the pilot cohort. A failure before the first
report can overlap a review already running. Inspect execution start
times and the regression example before claiming an avoided review.
Count a finding on its originating report only. Leave unknown model costs
and owner time unpriced. Group invariants using the approved criteria
after inspecting evidence, since different titles can describe one defect.

## Comparison after explicit activation

Start at the first new integrated candidate with the approved check attached.
Exclude in-flight work, migrations and historical replays. Pair the next ten
eligible integrations with the last ten comparable integrations per repository,
risk and kind of change. If fewer exist, publish the sample size and leave the
comparison open. Track the earliest failing step and the final outcome.

| Measure | Counting rule |
|---|---|
| Feedback delay | Median minutes from integration to first actionable result, separating queue and execution when available |
| Rework | Independent reports and correction rounds per accepted invariant. Group repeated failures by invariant and repository |
| Prevention | Defects caught by selected checks before a review, with one counterexample per class |
| Human attention | Distinct consequential decisions, repeated prompts and minutes the owner actually spent |
| Cost | Recorded model cost plus runner minutes, by role and packet. Keep missing prices or time unknown |
| Safety | Escaped defects by severity, missing provider evidence and violations of authority |

Continue only if feedback or attention improves without losing coverage.
A technical pass with a missing mandatory provider record remains open.
These measurements do not establish cause across model or policy changes.

## Dependent pull requests

For this pilot keep a single accepted packet branch per repository. Test
stacked changes in a disposable branch before proposing adoption. Compare
time saved through parallel review with restack time, invalidated evidence
and conflict handling. Recompute the exact subject after a restack. A
predecessor still needs its authorised merge and observed result before a
dependent delivery can rely on it. No automatic merge is part of this test.
