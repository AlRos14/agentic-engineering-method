# D001 — Adopt Forge as an operational downstream fork

**Accepted · 31 August 2026.** This decision concerns the environment used
for the experiments. Teams can apply the working model with their own tools.

## Context

Forge provided isolated worktrees, task tracking, review and execution
records. The [early experiments](../research/forge.md) showed gaps in what
people could see when approving a plan, which roles could inspect project
knowledge and which evidence survived cleanup.

## Decision

Maintain a downstream fork of [Forge](https://github.com/ForgeAILab/forge)
for the experiments. Keep the upstream relationship and licence lineage.
Track intentional differences and integrate upstream changes when their
value justifies the cost. Offer small, generally useful changes upstream
when practical.

## Alternatives and consequences

Waiting for upstream changes would have made experiments depend on
another project's priorities. A second orchestration layer would have
added another place to track authority and task state. Full separation
would have increased maintenance work.

Revisit the choice if upstream covers the requirements, maintaining the
fork costs more than the value it adds, or another tool fits better.
See [EXP-006](../experiments/EXP-006.md) for a later trial outside Forge.
