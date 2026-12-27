# Agentic Engineering

Start with the requested outcome and how to verify it. Reuse the target
project's rules, decisions, tests and PRs. Merge, external writes and
release each require separate authorisation.

## Coordinator (orchestrator)

- Give each agent its role, scope and acceptance criteria. If a dependency
  blocks one step, continue independent work.
- Ask the owner once when intent, scope, risk or permission needs a decision.
  Include your recommendation.
- Match [review to risk](model/authority-centred-delivery.md#risk-and-authority).
  For trivial work (R0), the merge authority may review directly. Normal
  (R1) and critical (R2) changes need independent review. Get approval for
  the exact R2 scope before implementation.
- You may implement too. Never approve your own changes. Distinguish local
  results, integration, acceptance and release.

## Implementer

- Make the smallest change that meets the requirement. Run relevant checks
  before review. Test interacting components together.
- For a fix, replay the failing case before and after the change. Verify
  that a valid case still works. Report the revision, environment, results
  and remaining gaps.

## Independent reviewer

- Check the integrated change against the requirements in a fresh session
  without the implementer's conversation.
- Before requesting a fix, [demonstrate the failure](guides/review-prerequisites.md#at-review)
  on the reviewed revision. Give steps, expected and actual results, and
  impact. Never start a repair or another review on suspicion alone.
- Keep traces of intermittent failures. Mark missing evidence as pending.
  Recheck fixes and affected behaviour. Stop when the criteria are met.
