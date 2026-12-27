# Review coverage without an orchestrator

Status: **guide** — applies "Review ranges and coverage" from the
[authority-centred delivery model](../model/authority-centred-delivery.md) in
the Git-only and harness-orchestrator profiles. An orchestration platform may
implement the same semantics natively.

## The rule

Risk classes are R0 (trivial, no meaningful risk), R1 (normal), and R2
(critical). **R = risk class (grows), P = finding severity (P0 most severe).**

For each repository, execution-unit branches are integrated into the packet
branch `pkt/<id>`. That branch is the pull request head, and review ranges are
defined on it. The main branch is `main`; the Human, or whoever holds merge
authority, accepts the packet by merging its pull request there.

Every line in a pull request lies inside a **reviewed range** of the packet
branch, with **no open P0/P1** findings. Resolve P2 findings or record explicit
acceptance before closure.

A reviewed range is `base..head` on `pkt/<id>`. The first range starts at the
branch base (baseline review); each later range starts at the head of the
previous one (delta review). Ranges must chain without gaps up to the pull
request head. Only commits integrated into the packet branch count toward
coverage.

## Defaults

| Topic | Default |
|---|---|
| R0 | The merge authority's review at merge counts as the covering review; no agent review required |
| R1 | One baseline per repository before the pull request, deltas for corrections |
| R2 | Checkpoints after tasks that others build on, plus a final delta |
| Size trigger | Review when the unreviewed range exceeds 800 changed lines or 25 files |
| Checkpoints | Continue independent work. Honour declared prerequisites. Coverage blocks merge. |
| Waivers | Only the assigned risk authority may waive P1 where policy permits. P0 cannot be waived. |
| Hand-made commits | Block coverage until an authority holder attributes them |
| History rewrite | Ranges no longer in the head's history stop counting; re-baselining is an owner decision |
| Reviewer | A new session without the producer's context; another model family is optional |

## Review record

Each review leaves one record, committed to `pkt/<id>` under
`.review/`, so it travels with the history and is attributable like any other
commit. JSON keeps the checker dependency-free:

```json
{
  "schema": 1,
  "packet": "PKT-001",
  "base": "<40-hex commit>",
  "head": "<40-hex commit>",
  "kind": "baseline",
  "reviewer": {"role": "reviewer", "model": "<model>", "run": "<run id>"},
  "findings": [
    {"id": "F-1", "severity": "P1", "location": "src/auth.py:120",
     "evidence": "test_scope_limit failed on the parent and passed at the reviewed head",
     "status": "fixed", "fixed_in": "<40-hex commit>"},
    {"id": "F-2", "severity": "P2", "location": "src/audit.py:40",
     "evidence": "Audit fixture run 32 omitted the label required by the UI",
     "status": "accepted", "reference": "<link to authority decision>"}
  ],
  "verdict": "GO",
  "not_proven": ["operational compatibility with the provider"]
}
```

Use one active record per range. A `NO-GO` identifies its blockers. Keep
the original verdict when a later delta resolves them. The generic checker
requires a final `GO` and all mandatory resolutions.

**If only the decision changed**, keep the same range. For example, when
the risk owner accepts the sole blocking P2 on that exact revision, the
assigned reviewer checks the decision, remaining findings and validity
of the evidence. If satisfied, the reviewer can record `accepted`, link
the decision and issue `GO` in the same record. Git preserves the original
`NO-GO`. No artificial code commit, empty delta or repeat of the baseline
is needed. Acceptance alone never converts a verdict. The same record
can also capture an independent refutation. Review new code as a delta.

| Status | Required evidence |
|---|---|
| `open` | [Repeatable observation](review-prerequisites.md#at-review) or the outstanding prerequisite below |
| `fixed` | `fixed_in` and independent confirmation of the original case |
| `refuted` | Independent `reference` to contrary evidence on the original head, with the working `control`. A failed retry alone is insufficient. |
| `accepted` | P2 or P3 with a decision `reference` |
| `waived` | P1 only. Name the risk holder in `authority` and supply the decision `reference` for this ID and revision. |

A refutation demonstrates that the reported violation was false. A waiver
accepts a real risk. Neither resolves a missing mandatory observation.
[Transferring proof to a later gate](../decisions/D008-bounded-delegation.md#set-the-boundary-during-design)
keeps the issue open. Such an exception requires separate project enforcement
and cannot pass the generic checker as a waiver.

Use full 40-character commit IDs. Both range endpoints must lie on the
first-parent history of `pkt/<id>`. For a merge, review the result from
the packet side, including conflict resolutions. A unit branch tip alone
cannot serve as a range endpoint off that line. Once the integration is
covered, `fixed_in` can name the original unit commit or the merge.
A commit that only edits review records cannot serve as a fix.
A cancelled repair never proves a fix. [Reconcile queued work](review-prerequisites.md#reconcile-corrections-before-starting-an-agent)
after independent confirmation.

An open finding can carry an optional `route` of `wait_for_evidence` or
`wait_for_design` and a nonempty `resume_when`. Keep `status` equal to
`open` while the prerequisite is missing. Remove the wait metadata when an
independent reviewer records a valid resolution. An open P0/P1 still blocks
coverage. An open P2 requires a fix or explicit acceptance before closure.
A routing label cannot stand in for the finding status.

## Who does what

**Harness orchestrator** (one agent harness coordinating others):

1. After each integration, the coordinator computes the unreviewed range per
   repository (`review_coverage.py` below) and applies the triggers.
2. When a trigger fires, it starts the reviewer in a **new session** with the
   packet, the range diff, the repository rules and the still-open findings,
   and nothing from the implementer's conversation.
3. The reviewer writes the record. The coordinator applies the
   [routing rules](review-prerequisites.md). Assign compatible repairs
   together to the authorised author. Record missing prerequisites and keep
   their finding IDs open. Escalate only a decision that needs authority.
4. Corrections land as new commits; the next delta range covers them and the
   reviewer updates finding status. Only the reviewer edits `.review/` records.

**Git-only** (agents launched by hand): the same steps, run by whoever
launches agents; the checker runs in CI on every pull request.

## Checker

[`tools/review_coverage.py`](../tools/review_coverage.py) uses only Git and
the Python standard library:

```bash
python3 tools/review_coverage.py --base origin/main --head pkt/PKT-001
```

For detached CI checkouts supply the PR head and packet ID from trusted
project inputs. Use the actual PR head with full history.

```bash
python3 tools/review_coverage.py --base origin/main --head "$PR_HEAD_SHA" --packet PKT-001
```

The checker derives the expected ID from a local `pkt/<id>` branch when
available and rejects conflicting IDs. It checks the schema, reviewer
fields, range chain, verdicts and recorded resolutions. Unchanged records
from the branch base are ignored. Use new paths for a new packet. Only
commits touching exclusively `.review/*.json` can follow the last reviewed
head without another review. The branch base must be an unambiguous merge
base on the packet's first-parent line. Re-establish the baseline if the
project changes the review base.

CI should require this check where range review applies. Under R0 the merge
authority can cover the change directly. A successful check alone cannot
authenticate reviewers, decisions or evidence, prove the quality of a
reproduction or grant merge authority. Check those obligations separately.
For older records, recover missing fields from the actual reviews or request
a fresh review if the provenance is unavailable.
