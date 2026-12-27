# Decisions

This directory records decisions that materially change the working model or the way experiments are conducted.

Use lightweight ADR-style records when a decision is worth preserving.

Suggested format:

```markdown
# DNNN — Decision title

Status: proposed | accepted | superseded

## Context

## Decision

## Alternatives considered

## Consequences

## Evidence

## Revisit when
```

## What belongs here

Examples:

- changing the human authority model;
- adopting a required evidence gate;
- choosing Forge as the current reference environment;
- deciding whether raw intent must be persisted;
- introducing or removing a mandatory review stage;
- forking or replacing Forge because of a demonstrated limitation.

## What does not belong here

Routine runtime changes such as:

- changing a model version;
- changing a provider;
- adjusting a temporary prompt;
- swapping one equivalent harness for another.

Those are implementation details unless they reveal a durable methodological constraint.


## Recorded decisions

- [D001 — Adopt Forge as an operational downstream fork](D001-operational-forge-fork.md)
- [D002 — Repository-first project knowledge](D002-repository-first-project-knowledge.md)
- [D003 — Plan review is optional and reuses the reviewer role](D003-optional-plan-review.md)
- [D004 — Authority-centred delivery](D004-authority-centred-delivery.md) (accepted, provisional)
- [D005 — Route findings by what can close them](D005-review-convergence.md) (accepted for the pilot)
- [D006 — Bound the work needed to verify a claim](D006-verification-scope.md) (accepted for the pilot)
- [D007 — Make recurring acceptance criteria executable](D007-executable-acceptance.md) (accepted for the pilot)
- [D008 — Ask once for a bounded decision](D008-bounded-delegation.md) (accepted for the pilot)
