# Multi-repository delivery retrospective

**Anonymised evidence record** for [D004](../decisions/D004-authority-centred-delivery.md).
The project used work packets with dependencies, independent reviewers
and human merge authority.

Two analyses informed this record.

- **A.** An independent audit of conversations, project rules, PR history
  and a recovery exercise. The figures are reported as observed in the audit.
- **B.** Observations from a multi-repository Forge run, checked against
  the project repositories.

## Headline finding

Agents implemented, tested and reviewed with substantial autonomy. The
owner found repeated approvals costly enough to bypass part of the process
during one exercise. The data did not establish savings over the previous
workflow. A control that people cannot follow reliably gives a misleading
record of what was actually checked.

## Observed friction

### Authority and identity

- Agents and the human product owner act through **the same GitHub
  account**. A PR comment or merge cannot prove that a human made the
  decision. (A)
- A scope approval was posted **after** the merge it approved
  and required a separate ratification. (A)
- Agents report "GO" for code readiness; product, security, external-write
  and release approvals are then missing or conflated. (A)
- Scope approval of a packet was treated in places as acceptance of its
  final implementation; no human security sign-off on the final head was
  found for one component. (A)

### Administrative ceremony

The Definition of Ready/Done in force requires, for one packet touching two
component repositories:

1. a scope PR, a human approval comment, and its merge;
2. the approval reference (comment URL + reviewed HEAD) copied by hand into
   the packet YAML;
3. a separate *packet record PR* whose **first commit** performs the
   `shaped → ready` transition and role assignment, with governance CI green
   before any component merge;
4. one PR per component repository, each citing the record PR URL and the
   transition commit SHA;
5. a final commit on the record PR listing each component merge SHA and
   proposing `integrated`; the record PR merged last.

That is four PRs and about five human acts per packet before counting
re-approvals. Lifecycle state was duplicated between YAML, PRs and planning
documents and drifted (a packet shown `shaped` while its components were
merged). (A, B)

When the same packet was given to an orchestrator (Forge), the coordinator
agent faithfully translated this ceremony into work: **3 of 8 planned
WorkUnits were administrative** (verify approval, record the transition,
disposition). It was also asked to verify a GitHub approval comment it could
not read, because external access was correctly disabled. The orchestrator
then asked for its *own* plan approval on top. Two governance systems were
gating the same act, and neither could verify the other. (B)

### Review

- A recovery exercise reached 22 review rounds before its first real attempt; a
  documentation PR reached 20. Many rounds found real defects; the waste was
  re-walking unchanged ground to confirm earlier fixes still held. (A)
- Reviewers shared the implementer's wrong assumptions about provider
  behaviour. Several GO verdicts preceded new compatibility failures. (A)
- A verifier failed against a correct operation because its fixtures shared
  the producer's assumptions. (A)

### External operations

- Provider behaviour repeatedly diverged from mocks. (A)
- An interrupted operation restarted from zero. Resources left after
  a stop needed separate cleanup. (A)

### Coordination and context

- Product decisions arrived late (after extensive implementation); deferred
  obligations surfaced at closure. (A)
- Evidence is scattered across PR bodies (editable), comments, CI runs and
  local worktree directories. (A)
- Parallelism was under-used; work ran mostly sequentially. (A)
- Context, session and quota limits forced handoffs and account switches. (A)

## What worked and must be kept

- Agents never approve their own changes; merge stays human.
- Independent review found real defects, including blocking ones.
- Authority limits and stop conditions on external operations halted the run when
  reality diverged from tests — the safety control worked.
- Design, contracts and responsibility boundaries were respected.
- Implementation, integration and production authorisation stayed distinct.

## Interpretation

The controls that protect money, privacy, security, authority and recovery
are sound. The cost is in **how** they are satisfied: hand-copied references,
duplicated lifecycle state, uniform ceremony regardless of risk, unbounded
review re-walks, and human interruption as the default escalation.

Proposal: [D004 — Authority-centred delivery](../decisions/D004-authority-centred-delivery.md).
