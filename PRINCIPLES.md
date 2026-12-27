# Principles

These principles are the most stable part of the current working model.

## 1. Human accountability

Humans retain accountability for:

- product intent;
- scope;
- policy;
- risk tolerance;
- outcomes, including release and acceptance.

Humans hold the scope-approval, merge, external-write, and release-GO
authorities today. These are policy assignments rather than permanent Human
roles; project policy may delegate some to agents as trust and evidence grow.
Delegation does not change human accountability or the evidence and attribution
requirements.

## 2. Ask only when a decision is needed

Resolve routine engineering problems within the approved design. Reuse
an applicable decision and continue independent work. If product intent,
scope, policy, permissions or accepted risk need a decision, bring the
specific choice to its owner. Group related requests when useful.

### Protect the approved design

Before assigning a repair, the coordinator asks whether a perfect change
within the approved design, resources and permissions could close this exact
finding. If proof or a contract is missing, record the prerequisite and the
event that would satisfy it. Keep independent work moving. An open blocker
can prevent acceptance without creating any implementation work.

Keep verification work tied to the claim it proves. Reuse an approved
method when it suffices. Before expanding a supporting tool, identify
the evidence or safety property that requires the change. Preserve that
property through any simplification. See [D006](decisions/D006-verification-scope.md).

## 3. Evidence before judgment

Run applicable deterministic checks before model review. When a user
journey spans components, test their interaction. State what worked,
where it ran and which revision it covered. Keep implementation,
integration, acceptance and release distinguishable.

A reviewer requesting a repair should be able to show the failure on
the reviewed revision. Keep observations, hypotheses and missing proof
distinct. See the [pilot procedure](guides/review-prerequisites.md#at-review).

## 4. Independent verification

The producer of an artifact should not be the only authority deciding whether that artifact is correct.

Independence may be provided by:

- deterministic systems;
- another agent;
- a **new session** of the same model and harness that does not see the
  producer's transcript or working context;
- another model or harness (optional; diversity, not a requirement);
- a human reviewer;
- a combination of these.

The required level of independence should be proportional to risk.

## 5. Proportional process

Match the work to ambiguity, impact, reversibility and risk. Reuse the
project's existing checks, PR and decisions. A separate form or meeting
needs a reason. Keep the required evidence and approvals intact.

## 6. Agents and harnesses are replaceable

The operating model must not depend on a particular model, vendor, or harness.

External agents are execution dependencies. They may change faster than the methodology.

## 7. Intent and implementation are different artifacts

The system should preserve what the human intended separately from what an agent decided to implement when that distinction materially improves traceability.

An implementation must remain explainable against the intent that caused it.

## 8. Learn from real work

No workflow rule should become permanent merely because it sounds theoretically correct.

The operating model evolves from:

```text
real tasks
→ observed behavior
→ evidence
→ explicit decision
→ updated model
```

## Status

These principles are provisional, but changes to them should require stronger evidence than changes to tooling, runtime configuration, or a specific workflow.
