# D005 — Route findings by what can close them

**Accepted for the EXP-004 pilot · 15 December 2026.** This refines
[D004](D004-authority-centred-delivery.md). The [working procedure](../guides/review-prerequisites.md)
applies during planning, implementation and triage. The project keeps its
approved specification, required evidence and authority boundaries. Adoption
does not authorise an external operation, waive a defect or relax a Gate.

The intervention changes how the coordinator assigns work. A separate
experiment evaluates whether evidence supports changing review coverage in
the future. Until then every verdict retains its full required scope.

## Pilot refinement · 27 December 2026

[EXP-005](../experiments/EXP-005.md) adds one question to the existing
review. Can another reviewer repeat the observation that justifies this
repair? Apply the [demonstration rule](../guides/review-prerequisites.md#at-review)
before dispatch. Unsupported conjecture alone creates no repair or round.
Preserve observed incidents, mandatory proof and existing blockers.
This is a pilot change to assignment, with no new approval stage. Revisit
if it suppresses a real failure or costs more than the rework avoided.

In the same sessions [EXP-006](../experiments/EXP-006.md) found merged
changes whose reviews retained a NO-GO after P2 acceptance. Keep the
reviewer's judgement and the owner's risk decision distinguishable.
On unchanged code, [resolve the existing record](../guides/review-coverage.md#review-record)
under project policy. Preserve any required final GO and outstanding proof.

## Why test this

[EXP-004](../experiments/EXP-004.md) recorded 30 consecutive change requests.
They added 66 findings and closed 61. The review ranges often repeated
earlier work. A narrower review still needs context. One P1 concerned an
unchanged file, and a separate P1 needed real provider evidence. The
[delivery retrospective](../research/delivery-retrospective.md)
also describes repeated inspection and incorrect provider assumptions.

## Decision

1. **Name what must be proved at planning time.** For each security or
   provider boundary, state the claim, minimum evidence, permitted source,
   owner and exact condition for acceptance. Identify any missing permission
   before building a capture tool. Use existing authorised and sanitised
   evidence only if its provenance and applicability can be established.
   Keep the claim open if the evidence is missing. Do not expand a tool's
   capabilities to work around an authority boundary. Apply
   [D006](D006-verification-scope.md) to changes to the verification tool itself.
2. **Do one complete independent baseline per repository and relevant
   contract.** Record the reviewed commits, checks, outstanding findings and
   the invariants each touches. Bind observations to the packet revision,
   repository, policy, source ancestry, exact head and evidence. A failed
   report can inform the next reviewer. It grants no acceptance.
3. **Batch related repairs.** The coordinator groups work by repository,
   authorised author, affected behaviour and compatible scope. Include all
   original finding IDs and one independent verification condition per
   finding. Respect existing execution limits and checkpoints. Recheck which
   findings remain open before dispatch. Preserve completed results and
   running work. Use separate workspaces for independent changes and
   serialise integration into each repository.
4. **Review the change and its consequences.** Start a fresh independent
   session. Include the delta from the previous valid observation, unresolved
   items, the affected contracts, callers, tests and neighbouring paths.
   Check implementation and test assumptions against independent evidence.
   Inspect unchanged code when new evidence implicates it. Record the reason
   for expanding the review. Uncertain reach, missing coverage or provenance,
   changed authority, policy, trust boundaries or incompatible ancestry
   require a fresh baseline over the affected scope. Fall back to the full
   repository range if that scope is uncertain.
5. **Keep acceptance independent.** For each repository show both the last
   inspected head and the head with complete, passing evidence. A late report
   covers its own inputs only. Carry the remaining delta forward. A round
   without new P0/P1 can end broad discovery. It cannot resolve earlier
   findings, replace provider evidence, waive a P2 or open a dependency.
   Continue targeted verification of the outstanding work. P3 goes to the
   backlog. Require accepted coverage on the exact current head, CI, no
   outstanding P0/P1, P2 fixes or explicit authorised acceptance and the
   project's manual approvals. Retain all existing prerequisite checks.
6. **Bring the owner a decision only when it changes the outcome.** Persist
   a hold with its exact finding, evidence, decision and authority. Reuse it
   only while that binding is valid. Surface material changes, expiry,
   revocation or a new boundary to the correct authority. Bundle compatible
   decisions and provide the consequences of waiting. Status changes and
   repeated appearances of the same evidence belong in the activity log.

### Who owns missing evidence

The coordinator owns collection through independent verification. A person
with permission to attach material can volunteer it. That permission alone
never assigns the search to that person. Use one bounded inspection of
available, authorised records for compatible findings. Preserve each ID,
the sources checked and the exact missing observation. If only an authority
change can unblock collection, present the smallest actionable decision
once. Keep existing holds and design decisions visible and applicable
within their original scope. A saved design can enable a documentation
correction while its independent verification remains outstanding.

### Worked example

A storage correction changes how a response is interpreted. The reviewer
receives the prior report, the changed code, the assignment invariant and
the provider response contract. They check that the evidence can only refer
to the intended caller, service and resource, even when the capture code did
not change. A missing real response stays visible once, with a precise wait
condition. Local fixtures can prove that malformed evidence is rejected.
They cannot demonstrate how the managed service actually responded.

If the approved packet forbids external writes, the coordinator can inventory
existing evidence and prepare a bounded proposal for the missing evidence.
Any increase in authority follows the project's amendment and separate
authorisation rules. The coordinator cannot grant itself access. A human
security review, component merge and release remain independent decisions.

## How to measure the pilot and test future coverage changes

- **Offline replay first.** Reconstruct the exact range sequence in EXP-004.
  Compare proposed review inputs with the original findings, including the
  unchanged provider endpoint, the held provider claim, a repeated tree, an
  integration during review and an old authorisation. Include synthetic
  missing-link, rebase, reverted fix and permission-change cases. Hide later
  findings from the evaluator. Check for coverage gaps and false approvals.
  A path match alone cannot demonstrate detection.
- **Shadow comparison.** On comparable R2 work, keep the current process as
  authority and evaluate the proposed inputs independently. Preselect ten
  consecutive reports per condition and record scope, repository, session,
  model, risk and wait reasons. Compare new and fixed findings by severity,
  reopened issues, time to a current verdict, human decisions and attention
  minutes, measured usage, and defects escaping review. Track CI and
  external waits separately. Ten reports are a diagnostic window, never a
  review budget or a reason to grant GO.
- **Stop and investigate** any missed P0/P1, false acceptance, unaccounted
  change, repeated decision for unchanged valid authority, or loss of
  reviewer independence. Retain the current path whenever equivalence is
  uncertain. Record a proposal for adoption only after equal safety evidence,
  lower review effort and fewer unnecessary interruptions are demonstrated.
  Repeat on a second packet before changing defaults.

## Alternatives and costs

Round caps can strand unresolved defects. Increasing budgets alone leaves the
same review pattern intact. A changed-file filter omits relevant evidence.
The procedure adds bookkeeping for scope and invalidation. The
coordinator and the ledger should do this work. Asking the product owner to
maintain another checklist would defeat the experiment.
