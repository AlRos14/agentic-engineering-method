# D006 — Bound the work needed to verify a claim

**Accepted for the delivery pilot · 15 December 2026.** This extends
[D005](D005-review-convergence.md). It governs how agents choose and
maintain verification tools. Each project's acceptance rules still apply.

## Context

A missing provider response can generate a second engineering project.
The team builds a recorder, then spends successive reviews fixing its
resource handling, authentication, deadlines and output. Even a perfect
recorder cannot supply a response until the authorised observation exists.
In [EXP-004](../experiments/EXP-004-evidence.md), all 13 new backend
findings in the comparison window concerned that supporting work.

## Decision

1. **Start from the claim.** In the existing plan, name the behaviour,
   observable result, minimum acceptable source, verifier and point at
   which proof is due. Identify which results local tests can establish.
   Record any mandated method or existing owner decision as a constraint.
2. **Choose the smallest sufficient method.** Check applicable recorded
   evidence, then existing approved tests and operating procedures. Prefer
   a bounded observation using those facilities when it meets every
   requirement. A new helper needs a specific gap, a permitted way to
   obtain the result and an explicit stopping condition. If only permission
   or the observation is missing, record the prerequisite under D005.
3. **Revisit scope before assigning a repair to the helper.** Trace it to a
   required claim, safe execution or evidence integrity. A change that adds
   credentials, networking, resource management, persistent state or a
   second implementation of a product rule requires this check again.
   Decide whether to retain and repair, simplify, or retire the affected
   capability. Record the reason in the existing plan or triage record.
   Continue independent product work whose prerequisites are met.
4. **Preserve safety while reducing scope.** Treat a reachable defect in
   the tool as real. Prevent unsafe use. Removing a safeguard while keeping
   its capability is a change in risk. Preserve the invariant with evidence,
   or remove the capability and independently verify absence of every
   affected path. Reconcile callers, tests, documents, queued work and each
   finding on the new revision. Preserve prior evidence and active work.
   Keep any surviving product defect or missing proof open.
5. **Keep the decision with its owner.** The coordinator handles equivalent
   changes inside the approved scope. A conflicting instruction, wider
   authority, different acceptance or new residual risk requires one
   prepared decision under the project's policy. A helper with a lasting,
   independent operational purpose needs its own owner, scope and acceptance
   before expanding. Splitting work never moves a required gate or grants
   permission to act.

## Consequences

Use the [short procedure](../guides/review-prerequisites.md#check-the-verification-method)
in the existing workflow. No separate approval is needed for routine tests.
Size and review counts indicate where to investigate. Neither can cancel
work, dismiss a finding or establish safety. Approval of this rule changes
no existing task instruction, project permission or review verdict.

## Revisit

Compare total elapsed time, agent effort, verified closures, owner attention
and missed defects across comparable packets. Reconsider the selected method
when the provider contract changes, proof cannot be reproduced safely, or
an operational need for maintained tooling emerges.
