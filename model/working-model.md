# Working model

**Provisional.** A person defines the outcome and the limits. The team
chooses how to deliver it, tests the result and brings back any decision
that needs authority. The [delivery guide](authority-centred-delivery.md)
applies this relationship across repositories.

## Who does what

| Responsibility | Work |
|---|---|
| Product and policy owners | Set intent, constraints and risk tolerance. Humans retain accountability and currently hold scope, merge, external-write and release authority. |
| Coordinator | Select the shortest route that satisfies the project rules. Reuse earlier decisions, resolve dependencies, preserve evidence and continue independent work. |
| Implementer | Investigate, design, change, test and correct the product within scope. |
| Independent reviewer | Check the relevant behaviour and its evidence. Demonstrate defects and verify corrections. State the limits of the verdict. |
| Deterministic systems | Run reproducible checks and enforce the controls that can be automated. |

These responsibilities can fit a direct session, a team of agents or an
orchestration platform. The coordinator can implement changes. Where
independent review applies, another reviewer must verify those changes
without the producer's working context. A fresh session can provide that
separation. Apply the project's independence requirements.

## Choose a route

- **Question or investigation.** Answer from sources, state uncertainty
  and stop at the agreed scope.
- **Small change.** Use the project's ordinary change and checks. For
  trivial work, the merge authority may review directly.
- **Multi-step delivery.** Start eligible work, test the affected journey
  and review integrated changes. Reuse the repository's existing plan.
  Use a separate [plan review](../decisions/D003-optional-plan-review.md)
  only where justified.
- **Critical change.** Secure approval of the exact scope first. Confirm
  that the required evidence can be obtained within current permissions.
  Keep external operations and release under their own controls.

When a decision is missing, [pause the affected action](authority-centred-delivery.md#when-to-ask).
When evidence is missing, the team looks for it and keeps the prerequisite
open. When a defect is demonstrated, the team fixes it and verifies the
result. An ordinary transition between these activities needs no owner
confirmation.

## What remains open

[EXP-006](../experiments/EXP-006.md) shows that the approach can run outside
Forge. We still need comparable work to estimate owner effort, total cost,
time to verified behaviour and defects that escape review. How much to
automate, when to separate architecture and how many reviewers to use
remain questions for experiments. Preserve [project knowledge](../decisions/D002-repository-first-project-knowledge.md)
so that changing tools does not discard the intent or evidence.
