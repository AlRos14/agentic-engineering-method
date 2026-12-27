# EXP-004 · Which decisions needed a person?

**Baseline before the proposed change.** One paused implementation
task observed before the intervention. Its history spans several
changes to the coordinator. The count covers only activity in Forge.

| Observation | Count | Interpretation |
|---|---:|---|
| Human requests created | 30 | The system recorded a question. Visibility and time spent are unknown. |
| Recorded answers | 9 | One answer can cover several findings. Other decisions may have occurred outside Forge. |
| Wait records | 60 | 51 required evidence and 9 required design input. |
| Different findings with waits | 7 | One finding can recur in several reports. |
| Different recorded conditions | 9 | Exact finding, authorization version, disposition and resume instructions. |
| Triage requests carrying waits | 35 | 33 also routed other findings. Only two carried waits alone. |

The most promising change is to carry a still valid prerequisite through
a mixed review. The coordinator can address the new defect straight away.
Dropping the entire review would also lose its other findings. Matching
words cannot prove that evidence, authority or review inputs stayed the same.
The 51 repeated condition records are neither proven interruptions nor a
count of coordinator turns that could have been saved.

## Reproduce the baseline

Run [the aggregate query](EXP-004-owner-decisions.sql) on a read-only
snapshot of a Forge database with the finding wait and route ledgers.
Bind the local Task ID to `:task_id` and an exclusive timestamp with offset
to `:cutoff`. Use the cutoff retained with the private snapshot.
The query counts recorded events before the cutoff. It avoids projecting
today's mutable request states into the past. No row means the Task or
cutoff could not be matched. Keep private records and raw text local.

## Test the change on the next packet

1. Use a fresh Task. Record the deployed versions, risk, repositories,
   planned milestones and the first boundary each proof blocks. Keep the
   original Task available for comparison.
2. Run the query again for that Task at the same milestone. A retained wait
   can still produce a ledger row. Inspect the corresponding coordinator
   responses to distinguish a carried wait from a rewritten instruction.
3. For each owner question compare the requested choice, scope, inputs and
   authority with the last answer. Count unchanged questions separately.
   Include decisions made outside the tool once. Report active human minutes
   only if measured. Record elapsed time and external waiting separately.
4. Compare the [review outcomes](../guides/review-prerequisites.md#measure-the-change)
   alongside owner effort. A missed blocker, an automatic permission or a
   weakened release check disqualifies the change. A different risk profile
   or missing observations make a speed comparison inconclusive.

Human minutes, unique product decisions and time saved remain unknown in
this baseline. Keep the implementation and release outcomes separate.
