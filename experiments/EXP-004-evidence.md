# EXP-004 — Review time and the cost of collecting evidence

**Anonymised first comparison. Delivery was still open at this observation.**
The [initial observation](EXP-004.md) led to [D005](../decisions/D005-review-convergence.md).
Keep the focused review instructions. Reassess the scope of the recorder
under [D006](../decisions/D006-verification-scope.md). Nothing in this
observation authorises a managed run, changes a task instruction or grants GO.

## What changed

Compare the last ten reports before a change to the review instructions
with the first ten reports from new review executions after the change.
Both groups contain six backend and four infrastructure reports with
the same R2 policy and reviewer model. Each report used a distinct session.
All ten new prompts included the previous inspection and the current range.
All twenty verdicts requested changes.

| Measure | Reports 50–59 | Reports 60–69 |
|---|---:|---:|
| Median minutes per successful review execution | 10.5 | 8.1 |
| Median minutes in backend / infrastructure | 12.1 / 5.2 | 9.1 / 5.2 |
| New P2 / independently fixed P2 | 21 / 15 | 19 / 18 |
| Open P2 at start → end | 20 → 26 | 26 → 27 |
| Open P1 at start → end | 1 → 1 | 1 → 1 |
| Rework rounds linked to these reports | 4 | 8 |
| Distinct correction units linked to these reports | 11 | 10 |
| Median minutes from finding to verified fix, closed cases only | 123.0 | 110.2 |
| Elapsed minutes in window | 116.7 | 143.7 |
| Reviewer / implementer / coordinator minutes in window | 93.8 / 111.3 / 31.1 | 90.2 / 140.5 / 33.7 |
| Decisions answered | 0 | 0 |

The median completed review took about 23% less time. Total elapsed time
rose by 27 minutes. Summing overlapping attempts gives 236.2 and 264.4
agent minutes, respectively. Effort per verified closure was approximately
15.7 and 14.7 agent minutes. These intervals include previously assigned
work. The second includes a failed review attempt that was retried. Time
per closure mixes different cohorts of findings. The implementation harness
did not report token usage. Total cost and owner attention are unknown.
This sequential comparison cannot establish causation, unchanged detection
quality or a reduction in delivery time.

### Where work accumulated

Infrastructure closed ten P2s and added six, leaving two. Backend closed
eight and added thirteen, leaving 25. The thirteen new backend findings
concerned the evidence recorder. Of the 25 open backend P2s at report
69, 24 related to that work. One concerned an incorrect interpretation of
a stored result. Preserve the product fix and its own verification
independently of any recorder decision. The separate P1 still required
real provider responses.

## Which requirement needs the recorder?

The project required independent comparison with real provider responses.
Local substitutes were permitted for integration tests. The scope did not
require a permanent collection service. The owner had selected a method
and held the outstanding finding open through verification. Changing the
method would require reconciling that decision. A real operation still
needed explicit authority.

### What a smaller procedure must still prove

The original acceptance criteria covered successful operations, duplicate
requests, stale inputs, pagination and atomic updates. Independent local
tests exercised these behaviours. A provider observation still had to
bind the relevant request to its response and the resulting state change
on the intended resource.

An application exception alone cannot identify which provider action failed.
A valid-looking response from an earlier request cannot establish the latest
result. Preserve the request/response association, operation order, expected
state change, sanitised origin, exact revision and independent review.
Keep the detailed scenarios and their expected results in the source project.

## Feasibility and choice

Supporting evidence work accounted for about 60% of the changed lines
in one component. Static inspection identified a possible separation
between this work and the product checks. It did not test dynamic
dependencies, demonstrate that checks could be discarded safely or
establish achievable savings.

| Option | Assessment |
|---|---|
| Reuse an existing recording | First choice if a verifier confirms applicability. No matching managed storage recording was identified in the inspected repositories. |
| Keep extending the current tool | Retains the implemented local protections. Further local fixes alone cannot produce the outstanding observation. |
| Reuse the scenarios and narrow the collector | Preferred design for evaluation. Keep local acceptance tests, the evidence contract and necessary validation. Use an approved operator procedure for a single bounded observation where equivalent controls can be demonstrated. |
| Drop the proof or run the local suite against the live service | Reject. Local tests assume disposable local resources and include cleanup. The R2 claim and authority restrictions remain in force. |

### Transition if the method changes

1. Reconcile the proposal with the recorded owner decision. Preserve each
   active result and original finding. Identify queued work for reassessment
   before modifying its scope. Keep independent product work moving.
2. Keep the existing scenario definitions and request checks. Move a
   capability out of the helper only if the approved procedure can demonstrate
   equivalent identity binding, credential isolation, endpoint and time
   bounds, resource ownership, retry safety, redaction and cleanup. Otherwise
   retain its protection or keep execution blocked. A generic manual checklist
   is insufficient.
3. Before any managed use, verify retained checks offline against valid,
   missing, mismatched and partial evidence. Include a wrong-resource
   response, an earlier cancellation, a split transaction and an incomplete
   manifest. Require a failed result in every misleading case. Run the
   ordinary local suites and CI on the proposed head. Update the supporting
   documents and the plan together.
4. Require the authorised source and independent review of the exact results.
   Verify each retired path is unreachable before resolving its findings.
   Preserve the security review, fixed-head coverage and all remaining gates.

The comparison itself changed no product code and called no provider.

## Follow-up

After a separate instruction to simplify the recorder, the team removed
the executable recorder and its dedicated tests. The R2 requirement for
recorded provider responses remained open. The independent report
confirmed **23 P2 fixes** and reported two new P2s. Its verdict was
**request changes**. The report could therefore resolve
individual findings without accepting the range.

A subsequent manual reconciliation through Forge retired
ten unstarted corrections linked to 15 already fixed findings. The
remaining work kept its ordering dependency on another correction.
Count unique correction units, linked IDs and actual execution starts
separately. There were zero starts for the ten units. This observation
measures redundant work in the queue. It cannot establish how long those
units would have taken, or validate automated retirement.

To reproduce, join the correction links with finding resolutions and the
reviewed repository heads as of that interval. Check ancestry, cancellation
times and execution history. Keep the original comparison windows below
unchanged. See the [queue rule](../guides/review-prerequisites.md#reconcile-corrections-before-starting-an-agent).

## Reproduction

Use the [original measurement procedure](EXP-004.md#reproducing-the-observation)
on the original private snapshot. Use the timestamp of report 49 and the
deployment of the new instructions as the respective start points. End
the windows at reports 59 and 69. Intersect each attempt with the time
window, including failed attempts. Use only report-producing executions
for review medians. Match fixes by finding ID and resolution report.
Count correction rounds and distinct correction units by source report,
including the final triage after the last verdict.

For the structural comparison, count text additions and deletions with
external diff, text conversion and renames disabled. Check references
outside the supporting files before proposing a change. Retain the
source revisions and original cutoffs in the authorised environment.
