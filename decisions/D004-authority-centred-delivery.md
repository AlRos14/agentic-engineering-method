# D004 — Authority-centred delivery

Status: **accepted, provisional**. [EXP-006](../experiments/EXP-006.md)
shows delivery outside Forge. Comparative effects remain inconclusive.
[D005](D005-review-convergence.md) refines review and evidence planning.
Date: 2026-11-25

## Clarification · 27 December 2026

Use the existing PR, review and decision records. A short recommendation
on the PR can carry the decision request. A separate card, assumption
log or scheduled meeting is optional. Derive progress from the work and
state which behaviour was verified, on which revision and in which
environment. Preserve the project's existing gates. [EXP-006](../experiments/EXP-006.md)
motivates this simplification.

## Context

An earlier delivery pilot showed that agents could implement, test and
review while coordination remained costly. The team copied approval
references, maintained duplicate status records, repeated reviews of
unchanged work and interrupted the owner at routine transitions. The
orchestrator reproduced this overhead and added another approval. A
shared account made the author of decisions hard to verify.

Evidence: [Delivery retrospective](../research/delivery-retrospective.md).

## Decision

Apply [authority-centred delivery](../model/authority-centred-delivery.md)
to new work under the following policy.

1. Keep scope, authority, evidence and decisions distinct. When an
   orchestrator records the lifecycle, the packet carries only scope.
2. Four policy-assigned authority boundaries govern scope approval for R2
   (critical), merge, external-write authorisation, and release GO. Humans
   hold these authorities today. Project policy may delegate some to agents
   as trust and evidence grow.
3. Match the process to risk, from R0 (trivial) through R1 (normal) to
   R2 (critical). Adjust autonomy based on measured escaped defects.
4. Agents decide and continue within approved intent, scope, authority and
   risk. Explain consequential assumptions alongside the change.
5. Group related requests when useful. Each approval binds to the exact
   commit through a signed merge or tag, a platform-native review or the
   orchestrator's decision. Reuse that record directly.
6. Review the baseline and subsequent deltas against explicit closure
   criteria. Check R2 work on external providers against recorded real
   responses. A different model family for the reviewer is optional.
7. Return changes in intent, scope, accepted risk or authority to their owner.
   Review commit ranges on each repository's packet branch `pkt/<id>`.
   Before the merge authority merges the PR into `main`, every line must
   be covered by a reviewed range with no open P0/P1.
8. Use distinct Git authors and run trailers for attribution (level 1).
   Separate host accounts or private tokens per agent provide stronger
   attribution (level 2). See the [agent identity guide](../guides/agent-identity.md).

## Alternatives considered

- **Automate around the existing ceremony** (generated approval comments,
  evidence manifests, derived status views, four GO categories, three hotfix
  classes). Each item is reasonable; together they add process and a second
  workflow implementation inside the governance repository. Rejected as the
  primary lever; individual items survive where they remove human work
  (decision cards, delta review).
- **Cap review rounds.** Rejected: a real vulnerability in round four must be
  fixed. Closure criteria replace the cap.
- **Remove scope approval entirely.** Rejected for R2: authority changes need
  a prior decision from the scope authority (held by a Human today).

## Consequences

- Aim for one R2 scope PR plus one PR per component repository. R0 and R1
  ordinarily need only merges. External writes and release retain their
  own decisions. The effect on human effort remains unmeasured.
- The governance repository's Definition of Ready/Done must change for new
  packets; in-flight packets keep their rules until closed.
- Orchestrators must not require a second approval for a decision already
  made in the ledger, and must perform administrative steps
  deterministically instead of as agent work.
- Principle 4 is unchanged: independence is a new session without the
  producer's context. A different model family adds diversity but was not
  shown to catch what recorded provider responses catch; it stays optional
  (amended 2026-11-25).
- Packet YAML lifecycle fields remain valid in the Git-only profile.
- Known issue: agent identity is attributable, not provable, until level 2
  host accounts or signed authority-holder decisions are used.

## Evidence

- Delivery retrospective (analyses A and B).
- In a Forge pilot, 3 of 8 planned WorkUnits were administrative.
  The coordinator could not verify the approval it was asked to verify.

## Revisit when

Revisit if comparable work shows repeated requests for unchanged decisions,
increased human effort or lead time, or more escaped defects in any risk class.
