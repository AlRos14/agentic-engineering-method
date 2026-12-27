# Plan evidence and route findings

This is the operating guide for [D005](../decisions/D005-review-convergence.md).
Apply the stricter project policy wherever it requires additional proof,
reviewer independence or approval. Keep the approved design and permissions
fixed until the relevant authority changes them.

## Example of an executable acceptance criterion

Under [D007](../decisions/D007-executable-acceptance.md), add this information
to the existing criterion. The coordinator prepares it and the operator
authorises a check once for its scope.

| Field | Example |
|---|---|
| Claim | The committed evidence validator rejects an inconsistent assurance level |
| Required before work | The actual CI entry point, a local runtime and a synthetic fixture are available |
| Check | Run the approved infrastructure check on the integrated revision |
| Positive and negative controls | Accept the valid fixture. Reject an inconsistent level even with recalculated hashes |
| Remaining proof | The authorised recording still needs to show the request and its matching response |
| Recovery | Fix the shared validator or CI invocation, rerun the counterexample, then independently inspect the change |

## Before assigning work

The coordinator turns acceptance criteria into executable checks. For each
critical claim, record one short entry in the existing plan. Reuse the
project's tests, evidence and runbooks first.

| Question | Example for a storage contract |
|---|---|
| Which approved claim must hold? | A duplicate write leaves one active assignment. |
| What proves the local implementation? | A deterministic test checks both returned status and persisted count. |
| What does that test leave unproven? | How the managed service reports a transaction cancellation. |
| What would prove that behaviour? | A sanitised recording of the expected request, response and cancellation reason with applicable version and origin. |
| When is proof mandatory? | Before acceptance of this provider claim under the R2 project rules. |
| Who can supply and verify it? | The authorised operator supplies the recording. An independent reviewer verifies it. |
| Can it be obtained under current permissions? | Check approved recordings first. A new external write requires explicit authorisation and any required scope amendment. |
| Which work can continue? | Independent code and tests whose prerequisites are satisfied. |

Check the plan for circular dependencies. If a necessary pre-merge recording
would require a post-merge operation, identify the gap immediately. Prepare a
bounded decision only when the owner can change the outcome. Include existing
alternatives, what is blocked, exact scope and risk, the authority required,
cost or time limits and responsibility for cleanup. Never quietly relocate a
pre-merge criterion to release or run an external operation to find out.

## When a report repeats an unresolved prerequisite

For projects piloting [D008](../decisions/D008-bounded-delegation.md), have
the coordinator compare the exact finding, authorization, review context
and evidence with the latest applicable route. Carry a still valid wait and
its resume condition. Inspect each new finding in the report. A later
decision or a new observation triggers reassessment of the affected item.
Never resurrect an old wait over a newer correction or owner decision.

For example, one report repeats a missing provider recording and adds a
local parsing defect. Fix and independently review the parser. Keep the
recording pending. Ask the owner only if collection requires a concrete
change in authority or accepted risk. A new review alone gives the owner
nothing to decide. Use the [measurement guide](../experiments/EXP-004-owner-decisions.md)
to distinguish retained waits from repeated owner requests.

## Check the verification method

Apply [D006](../decisions/D006-verification-scope.md) when proposing a tool
or repairing it. The coordinator can usually record the answer in one line
of the existing plan. For example, “Duplicate admission must leave one
assignment. Retain the local counter test. Require a recorded cancellation
from this request, matched to its failed action. Await an authorised
observation. An independent reviewer checks both results before acceptance.”

| What the coordinator finds | Action |
|---|---|
| An approved recording covers the exact behaviour | Check origin, applicability, redaction and integrity. Reuse it if valid. |
| Only a provider operation could supply the missing observation | Record the wait and its release condition. Check authority before scheduling. |
| The helper can leak data, alter the wrong resource or certify a false result | Block unsafe use. Repair the required path or demonstrate its removal under independent review. |
| The proposed repair adds another subsystem | Compare the permitted existing procedure with the added capability. Explain which indispensable claim or safety control justifies the extra work. |
| A simpler method would supersede a binding owner choice | Prepare the exact change once, with preserved checks and affected work. Keep the current decision until its replacement is recorded. |

Before retiring a helper, identify the affected findings and work already in
flight. Verify the replacement against both a known valid example and a
misleading one, such as a prior response with the right shape and a different
request. Check that the product tests, safety controls and independent
evidence remain sufficient. A missing observation stays open.

## Collect missing evidence with the team

1. The coordinator groups the current evidence waits by repository and
   subject. Check the existing evidence inventory, permitted pinned references
   and sanitised recordings. Ask an independent reviewer to verify relevant
   records and identify any gaps. Use the existing review budget.
2. Record the sources checked, exact observation, environment, applicable
   revision and provenance for each finding. A summary of a successful
   operation alone cannot establish what the provider returned. Keep partial
   evidence visible and the original finding open.
3. Reuse this search across subsequent reports. Ask for another inspection
   when a relevant input changes or a documented review error warrants it.
   Continue unrelated authorised work. A saved design may unblock a local
   documentation repair without permitting deployment.
4. Escalate only a decision that changes what the team can do. For example,
   if local records cannot substantiate a provider claim, describe the gap,
   the least read access required, the environment, duration, cost, data
   exposure and alternative. Explain whether a current observation could
   establish the historical claim. Verify existing explicit operation
   authority before requesting more access. In the
   [D008 pilot](../decisions/D008-bounded-delegation.md), reuse a matching
   development grant only within its enforced limits. A new permission,
   uncovered write or deployment requires its own decision. Preserve the existing wait if no permitted action or
   owner decision can supply the missing observation.

In progress reports separate the owner's unanswered decisions, saved inputs
awaiting verification, and technical evidence owned by the team. Show a
queued search, active review, recorded result or specific blocker according
to the available records. A team assignment alone cannot establish activity.

## At review

**Demonstrate the failure before assigning a repair.** The reviewer
reuses an existing test, trace or recording when it already proves the
claim. For a cross-component failure, use the smallest journey that
exercises the interaction. See [EXP-005](../experiments/EXP-005.md)
and [EXP-006](../experiments/EXP-006.md).

> On the exact reviewed revision, show one permitted input or reachable
> state, the requirement it violates, how to repeat the check, the expected
> and observed results, and the impact. Include a working control where
> the setup could explain the failure. Link the evidence. Report only
> demonstrated defects as repair requests.

For runtime behaviour, run the smallest safe scenario. For a structural
claim, give a repeatable inspection, such as a schema comparison that
shows a required field is missing. A predicted runtime effect still needs
runtime evidence. Show why the input belongs to the supported contract or
an explicit resilience requirement. Rarity alone does not determine severity.

| Result | Next action |
|---|---|
| Demonstrated violation | Assign the smallest repair with this reproduction. Preserve the finding ID. |
| Hypothesis without an observed failure or unmet criterion | End the inquiry after a bounded check. Keep a short note only if useful. No defect ticket, repair or extra round. Revisit on new evidence. |
| Observed intermittent failure | Preserve the trace, environment and frequency. Identify the next discriminating observation. Keep any affected gate open until its criterion is met. |
| Required proof missing, unsafe to obtain or outside authority | Keep the exact prerequisite open with its owner and resume event. Never run a live operation just to reproduce a report. |
| An existing allegation is contradicted | Independently repeat the check on the original revision with a valid control. Record the contrary evidence against the same ID. A single unsuccessful retry cannot refute it. |

**Close the loop.** Replay the same check on the integrated fix. Where
possible show it failed for the intended reason before the fix and passes
afterwards. Verify that the valid control still works. If it passes on both,
strengthen the check or state what remains unproved. A new review session
uses the delta, open findings and affected invariants. Include unchanged
callers where relevant. Repeat the baseline when its scope is unreliable.

When no new P0/P1 warrants broader discovery, finish the outstanding
verification and stop. A correction that changes behaviour can justify
a new targeted case. Preserve the required range, CI, provider proof,
independence and project approvals. No fixed round count grants GO.

## Before generating a correction

Ask whether perfect implementation of the proposed change, under the
approved design and available permissions, could close this finding now.

| Situation | Coordinator action | End condition |
|---|---|---|
| Local defect | Assign the smallest authorised correction and its check. | Independent confirmation on the applicable revision. |
| Missing proof | Record `wait_for_evidence`. The coordinator owns the search and names the exact missing observation. | Admissible proof reaches the reviewer and the claim is verified. |
| Missing design contract | Record `wait_for_design`. Prepare a scoped clarification or a permitted replan. | A binding design or contract removes the ambiguity. Reassess the original issue. |
| A decision changes authority, scope or risk | Prepare one decision for the assigned authority. | An applicable decision is recorded. Reuse it until the binding changes. |
| Optional improvement | Keep P3 in the backlog. | A future scope explicitly includes it. |

An independent recheck is appropriate when new evidence warrants another
inspection or a concrete review error is reproducible. Never use a recheck
as a timer for a missing prerequisite. A wait keeps the issue open and grants
no execution, waiver or approval. Severity and disposition answer different
questions. A P1 can block acceptance while requiring zero coding work.

Group compatible repairs by repository, authorised author and behaviour.
Preserve separate checks and ownership for every ID. Reconcile current work
and results before dispatching more. Respect explicit dependency barriers.
If a repair would create a new service, harness or resource, first show why
the existing contract requires it and why reuse is insufficient.

## Reconcile corrections before starting an agent

After a review and again before dispatch, compare the queued work with the
latest integrated revision in the same repository. Use finding IDs, the
resolving report and the reviewed commit. Never match by title. Check each
ID even when the report asks for other changes.

| Queue state | Action |
|---|---|
| All linked IDs independently fixed at the current commit or proven ancestors | Retire the untouched automatic correction. Record the IDs, reports and revision. Preserve consumed work. |
| Some IDs still open or evidence has uncertain ancestry | Keep the unit. Address surviving defects within scope. Recheck uncertain evidence. |
| Work already attempted, manually directed or needed for a separate result | Preserve the work and its history. Review the outstanding obligation separately. |
| A later unit depends on this work | Preserve genuine prerequisites. Remove only generated ordering edges after earlier prerequisites have landed. |

For example, one change removes a helper that caused findings F1 and F2.
The reviewer confirms both fixes but finds a new defect F3 in the adapter.
Skip the unstarted F1/F2 repair, retain the review and assign F3. The
original missing provider response still blocks the relevant gate. Skipping
a repair grants no approval and calls for no empty commit, artificial test
result or extra coordinator turn.

## Measure the change

Use this sampling procedure for the D005 comparison. Ordinary delivery
can use existing PRs, checks and review records without a separate report.

Compare ten consecutive reports before and after the intervention, separately
by repository and risk where possible. Record the version and start time.
Exclude pre-deployment sessions from the new group and keep the IDs of all
carried findings. Count each new finding once and each verified closure once.
Report any reopened or waived issues separately.

| Outcome | Measure |
|---|---|
| Progress | Open P0/P1/P2 at start and end, new and closed by severity, planned milestones accepted. |
| Rework | Corrections and rechecks per verified closure, repeated corrections for identical open IDs, new infrastructure added for evidence. |
| Time | Median minutes to an applicable verdict and to verified closure, external wait time separately. Mark unfinished items as pending. |
| Owner effort | Decisions actually answered, repeats on unchanged evidence and reported attention minutes. |
| Quality | Escaped defects after GO, missed blockers, false approvals and changes in reviewer independence. |

Report raw counts and denominators. A zero denominator leaves the rate
undefined. A smaller diff, more completed jobs or fewer findings alone cannot
establish improvement. Keep the existing acceptance policy throughout the
comparison. Ten reports are an observation window, never a stopping rule.
