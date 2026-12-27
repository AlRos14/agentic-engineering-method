# D008 — Ask once for a bounded decision

**Accepted for the delivery pilot · 22 December 2026.** Extends
[D004](D004-authority-centred-delivery.md) and
[D007](D007-executable-acceptance.md). Each project retains its own approvals and operating limits.

## Decision

The product owner settles intent, trade-offs and residual risk. The coordinator
chooses how to implement, correct, test and gather evidence within the design,
assigned authority and safety limits. A P1 tells the team how urgently to
respond. It does not identify a decision for the product owner.

| Situation | Coordinator action |
|---|---|
| A local test, fixture, implementation or tool failed | Repair it within scope, run the relevant checks and request independent delta review. |
| A required observation is missing | Search existing evidence, name the release condition and continue independent work. |
| The exact external operation is already covered | Have the executor verify the current grant and remaining limits before use. |
| Only a run grant has expired or been consumed | Stop that operation. Ask the grant owner once for renewal if project scope allows another run. |
| Product intent, accepted risk or approved scope must change | Present the smallest change, consequence, alternative and recommendation to the relevant owner. |

Combine related decisions in one visit while keeping independent approvals
distinct. Show prior answers. Reopen a question only when the relevant
facts or authority change. An invalid report goes back to its producer.
Keep merge, independent review, destructive operations, release and production
under their existing controls.

## Set the boundary during design

For each proof that needs another person or system, add one sentence to the
existing acceptance criterion. Name the earliest step it blocks, the person
or system that can supply it, the event that will resume work and the work
that can safely continue. Keep the project's current acceptance rule when
the boundary is unclear. The coordinator checks feasibility before dispatch.

For example, “A provider observation blocks acceptance of this packet.
The authorised operator supplies the result. Resume when the independent
reviewer verifies the six cases. Continue the unrelated client tests.”

Moving a requirement to a later step changes accepted risk. Obtain the
responsible owner's explicit decision, record its scope and expiry or exit
condition, and verify that the later gate rejects a premature approval
before relying on it. Carry the open finding, owner and required proof.
A single exception neither changes the default nor renews an operation.

## What the owner sees

Start with the choice and the team's recommendation. Give the consequence
of declining and the precise change since any prior answer. Link the
evidence. If all the team needs is an unchanged prerequisite, show who
is waiting for what and the work still moving. Keep it out of the owner's
decision queue. Reuse an answer only while its original binding is valid.
A related answer in history provides context alone.

## Development labs

A project may explicitly delegate repeated operations with synthetic data
in an isolated lab. Use the existing approval record. Bind the eligible
work and revisions, principal, environment, resources, allowed operations,
evidence, expiry, revocation, retention and shared limits on calls, cost,
resources and retries. Default to single use without retries or cleanup.
Cleanup requires its own explicit bounds. A lab grant excludes changes
to its own privileges, real data and production.

The executor must enforce the intersection of current policy, scope,
grant and available budget before each operation. Account for use across
agents, retries and restarts. Stop on missing enforcement, drift, expiry,
revocation or uncertainty. Reconcile ambiguous writes through authorised
reads only. Never replay them. A plan, a grant description or a prior
success cannot supply a missing permission. The stricter local rule wins.

## Example and evaluation

In the first identity packet, choosing a simpler way to compare existing
sanitised responses belongs to the team. Changing the required proof or
adding a provider permission requires its owner. A one-shot session stays
consumed after a replan or a documentation change.

Use the [pilot baseline and measurement procedure](../experiments/EXP-004-owner-decisions.md).
For the next comparable packets, report owner decisions, repeated requests
for the same decision, active human minutes, elapsed delivery time and
escaped defects by risk class. Count independent decisions in a batch
separately. Label estimates and unknowns. Keep waiting time separate.
Revisit the delegation if it fails to reduce interruptions or weakens a
control. Suspend affected grants immediately on an enforcement failure.
