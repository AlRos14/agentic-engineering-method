# Authority-centred delivery

**Accepted, provisional** under [D004](../decisions/D004-authority-centred-delivery.md).
Use this guide for multi-step or multi-repository work. For a small change,
start with the [short workflow](../README.md#start-here). The
[delivery retrospective](../research/delivery-retrospective.md)
and [EXP-006](../experiments/EXP-006.md) explain why the team reuses
existing decisions and reports progress through working behaviour.

## From idea to product

The owner decides what should happen and which risks are acceptable.
Agents help explore options, identify trade-offs and implement the chosen
behaviour. Start with a concrete case. For example, should an
export include hidden rows? The owner settles the rule. The team tests
the result with and without a filter.

Use the existing repository scope, acceptance criteria and project rules.
For R2, the specification is required and the scope authority approves
its exact revision before implementation. Apply the project's engineering
rules in `AGENTS.md`. Reviewers check for reuse, small single-responsibility
modules, explicit interfaces with inward dependencies, updated tests for
each change and removal of dead code and speculative abstractions.

For each critical claim identify the smallest sufficient check, the
authorised evidence source, who can supply it and the earliest step it
blocks. Check feasibility before assigning dependent work. For repeatable
claims include a counterexample under [D007](../decisions/D007-executable-acceptance.md).
Keep this information with the criterion. A link to an existing test or
runbook can be sufficient.

## Risk and authority

| Class | Examples | Scope and review |
|---|---|---|
| R0 · trivial | Docs or refactors without contract change or meaningful risk | The merge authority can review the change directly. |
| R1 · normal | Features within existing authority | Check dependencies. Independently review the integrated change and subsequent corrections. |
| R2 · critical | Money, personal data, identity, security boundaries, external writes, destructive or irreversible actions | Approve exact scope first. Review critical dependencies and the final change independently. |

Risk class belongs with the scope. Classify up when uncertain. Review
changes to the level of autonomy against escaped defects across comparable
work. Tighten controls if escapes rise. Only change the policy deliberately.

Humans currently hold four authorities. **R2 scope approval** permits
work within the specification. **Merge** accepts an exact revision into
`main`. **External-write authorisation** permits a specific real operation
within its bounds. **Release GO** permits exposure to production or
customers. Each applies separately. Delegation requires an explicit,
reversible policy decision and preserves human accountability, evidence
and [attribution](../guides/agent-identity.md).

## When to ask

| Situation | What to do |
|---|---|
| A technical choice fits the agreed intent, scope, risk and permissions | Choose a conservative solution and continue. Explain material assumptions with the change. |
| The decision already exists | Check its scope, revision, validity and remaining limits. Reuse it while applicable, including after a restart. |
| A dependency or required observation is missing | Pause the dependent step. Identify what will unblock it and continue independent work. |
| Intent is unclear, scope or risk changes, or permission is missing | Ask the responsible owner once with the smallest actionable choice, recommendation and consequence of waiting. |

Group related choices when this helps the owner. Ask promptly when a
decision blocks progress. A PR description or existing decision channel
is enough. Include the exact revisions, relevant evidence and limits.
Keep each approval distinct and bound to its revision through the signed
merge or tag, platform review or orchestrator decision. The owner should
never have to transcribe a commit ID or confirm the same choice at each step.

Before every external write, including a test before merge, check current
scope and explicit operation authority. Reuse only a matching, enforceable
grant with remaining budget. A new permission, resource outside the
authorised set or relaxed limit needs a new decision. Follow
[D008](../decisions/D008-bounded-delegation.md) for run limits and changes
in accepted risk. Keep the project's stricter controls.

## Execution and evidence

Use one authoritative record of progress. Keep scope in the repository.
With Git, derive state from commits, PRs, reviews and CI. Retain lifecycle
fields where project validators already require them. With an orchestration
platform, use its linked execution and decision records. Avoid maintaining
a parallel status file. After an interruption check the actual revisions,
open work, decisions and pending evidence before dispatching more work.

Run independent work in isolated workspaces as its prerequisites are met.
Integrate units serially into each repository's `pkt/<id>` branch. A local
unit merge advances that branch. The packet reaches `main` when the merge
authority accepts all required component PRs. If follow-up work remains
open, show it alongside the earlier merges. See the [Git workflow](../guides/git-workflow.md).

**Test the behaviour across components as soon as the relevant pieces
can run together.** Reuse the nearest existing integration test. Exercise
the interaction that could break, including a case that should still be
rejected. For example, check that a filter chosen in the interface also
applies to the exported file. Include both a matching row and a row the
filter should exclude. Identify the revisions and environment tested.
Checks using a local substitute cover only that environment.

For R2 claims about external providers, require applicable recorded real
responses. Use existing authorised recordings or arrange a permitted run.
If proof is unavailable, keep the claim open at its assigned step. Moving
proof later requires the risk owner's explicit decision, an exit condition
and a verified block at the later step under
[D008](../decisions/D008-bounded-delegation.md#set-the-boundary-during-design).
Carry the missing proof forward. A simulation proves only the simulated case.

## Review ranges and coverage

Run applicable deterministic checks first. Review the integrated range
`base..head` of each packet branch. The execution unit, review range and
PR can differ in size. Follow the [range and trigger defaults](../guides/review-coverage.md#defaults)
and the project's required checkpoints. Independent work may continue
while review runs.

1. **Establish the baseline.** Where independent review applies, use a
   fresh session without the producer's context. Cover the design,
   contracts, threats, code and tests. A different model family is optional
   unless project policy requires it.
2. **Demonstrate the problem.** Before assigning a repair, require a
   [repeatable observation](../guides/review-prerequisites.md#at-review)
   on the reviewed revision. A hypothesis alone starts no repair or round.
   Preserve observed intermittent failures and missing mandatory evidence.
   [Reconcile queued work](../guides/review-prerequisites.md#reconcile-corrections-before-starting-an-agent)
   and group compatible repairs. Check the [verification method](../guides/review-prerequisites.md#check-the-verification-method)
   before expanding supporting tools.
3. **Review the delta.** Replay the failure and valid control. Cover fixes,
   regressions and affected invariants, including relevant unchanged paths.
   Re-establish the baseline if scope, contracts, authority, provenance or
   ancestry make earlier evidence unreliable. A change to the tested
   behaviour needs applicable evidence on the new revision.
4. **Stop when the criteria are met.** A round without new P0/P1 can end
   broad discovery. Finish targeted verification of outstanding findings
   and uncovered changes. Reuse valid evidence on unchanged inputs.
   A round count can neither grant GO nor require further discovery.

For ordinary merge, require complete review coverage on the exact candidate,
green CI, applicable evidence and project approvals. No open P0/P1. P0 can
never be waived. Only the assigned risk authority may waive a P1 where
policy permits, for the exact finding and revision. Resolve P2s or obtain
explicit authorised acceptance. Put P3s in the backlog without another
round. Preserve the technical verdict separately from the risk decision.
Follow the [review record rules](../guides/review-coverage.md#review-record)
for a decision on unchanged code. A release hold remains a separate control.

## Status on request

Lead with what someone can now do and where it worked. Distinguish work
on a branch, integration into main, acceptance of the behaviour and
release. Link the evidence and name the next milestone, deviations,
blockers and any decision that would change the outcome. Omit empty
categories. A useful update might read as follows.

> The exported file now contains only the filtered rows in the local
> integration test. The changes are in two open PRs. The next decision
> is whether to merge those revisions once the required checks pass.

## Metrics

For comparisons, start with time from the product decision to verified
behaviour, active human minutes where known and rework after later checks.
Separate waiting, integration and release dates. Count decisions separately
from visits and repeated requests. Messages alone cannot measure attention.

Use existing records for [review effort and escaped defects](../guides/review-prerequisites.md#measure-the-change).
Compare similar risks and tasks, including changes in scope and deferred
proof. Label estimates and unknowns. Keep measurement out of the acceptance
path unless project policy requires it.

## Known issues

Git authors and run trailers provide attribution. Processes sharing an OS
identity can impersonate one another. Where proof of identity matters,
use separate accounts or signed decisions. See [agent identity](../guides/agent-identity.md).
