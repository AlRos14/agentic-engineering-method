# D007 — Make recurring acceptance criteria executable

**Accepted for the delivery pilot · 16 December 2026.** Extends
[D005](D005-review-convergence.md) and [D006](D006-verification-scope.md).
Inspired by [Lauren Tan’s work on verifiable agent environments](../research/lauren-tan-agent-verification.md).

## Decision

1. The coordinator links each critical claim in the approved design to
   the smallest sufficient proof, repository, owner and point of use.
   Check the availability of the tool, fixture and access before assigning
   dependent work. Record a precise wait for any missing prerequisite.
2. Where a claim is mechanically decidable, prefer a design that excludes
   invalid states. Otherwise reuse an executable check. Identify its exact
   version, success condition and a counterexample it must reject. The
   first implementation can include this check when none exists.
3. For selected checks, run them against the exact integrated candidate
   before automatic review. A failed check goes to the responsible team.
   A missing tool or invalid fixture needs a prerequisite repair. Keep
   unrelated branches moving. A repeated failure with identical inputs
   reuses the recorded result. Resume when the relevant input changes.
4. When the same invariant fails again, inspect the shared interface and
   the real CI entry point. Record the prevention applied or why independent
   judgement is still needed. Require a regression example for a mechanical
   defect. Avoid a new tool or workflow stage for each finding.
5. The independent reviewer examines changed behaviour, affected invariants
   and remaining risks. A changed baseline, policy, evidence source or scope
   can require wider inspection. Keep R2 checkpoints, required provider proof
   and the full coverage rule. A check passing cannot grant acceptance.

## Authority and exceptions

A product owner approves intent, consequential scope changes and risk.
The project authority approves executable commands and their scope.
External actions, merge and release retain their existing decisions.
For claims involving judgement, state the evidence and reviewer directly.
A specific missing permission is presented once with the effect of granting
it and the alternative. Evidence waits are team work.

## Alternatives and evaluation

Increasing review budgets leaves recurring work intact. Requiring every
possible check on every revision wastes time on unrelated work. Start with
the checks that would have caught a real defect. Evaluate the
[paired comparison](../experiments/EXP-004-acceptance.md) before generalising
the policy. Revisit it if verification cost increases, a new delay blocks
unrelated work or an escaped defect exposes a gap.
