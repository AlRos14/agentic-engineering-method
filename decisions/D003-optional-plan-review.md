# D003 — Plan review is optional and reuses the reviewer role

**Accepted · 6 September 2026.** [D004](D004-authority-centred-delivery.md)
amended the scope approval rule on 25 November 2026. R2 work requires
human approval of the exact scope. R0 and R1 ordinarily proceed without it.

## Context

The original workflow sent an approved plan straight to the implementer.
A second opinion could catch a costly design mistake. Requiring that
extra step on every task would also delay routine work.

## Decision

Leave independent plan review off by default. When warranted, give the
plan to the existing reviewer in a fresh session. The reviewer returns
findings to the planner, who revises the plan as needed. Resolve material
plan questions before seeking any required scope approval.

Implementation review remains separate. Use a fresh session with the
plan, changes and check results, without the producer's working context.
Apply the project's independence requirements.

## Alternatives and consequences

The team rejected a compulsory extra review and a dedicated plan reviewer
role. A team can request advice on a difficult design without changing its
usual staffing or approval process.

Revisit the default if repeated implementation defects trace back to
plans that independent review could have challenged.
