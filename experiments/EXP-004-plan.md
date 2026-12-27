# EXP-004 plan — Authority-centred delivery pilot

Status: **implementation integrated, release held** · [outcome and measurement limits](EXP-004.md#implementation-outcome)

This anonymised summary preserves the planned workflow. The original
project rules governed the run. The interim record identifies deviations.

Route: larger implementation workflow (multi-repository, risk class R2).
Tests: [D004](../decisions/D004-authority-centred-delivery.md).

## Human intent

Deliver a critical change across three repositories under the proposed
model. Other repositories were available for read-only context.

## Setup

- Orchestrated profile: Forge 0.9.2 (multi-repository Tasks) is the ledger.
- Agents commit with distinct per-role Git authors and run trailers
  ([agent identity, level 1](../guides/agent-identity.md)); level 2 per-agent
  accounts or tokens if available before the run.
- Team: coordinator and implementer on one model; reviewer in a new session
  (a different family is used here as optional diversity, not a rule).
- No external writes, deploys, real cloud identity resources or merges by
  agents.

## Prerequisites

1. Per-role agent Git authors and run trailers configured in the orchestrator.
2. Project readiness and completion criteria amended for new packets (scope-only YAML
   under the orchestrated profile; derived status).
3. Forge: single human gate per Task, deterministic administrative steps, no
   re-authorisation when a team only narrows.

## Measurements

Record from the first scope decision to the last merge:

| Metric | How |
|---|---|
| Human touchpoints | every human act, with timestamp and kind |
| Human attention minutes | self-reported per touchpoint |
| Lead time | scope decision → last component merge |
| Review rounds and material defects | from review reports |
| Defects found after technical GO | issues opened after GO |
| Agent cost | per-run usage from the harnesses |
| Assumptions logged | count, and how many the human overturned |

The [retrospective](../research/delivery-retrospective.md) describes the
two earlier changes selected for comparison.

## Success criteria

- Fewer human touchpoints and lower lead time than the baseline.
- No authority-boundary act skipped or performed by the agent identity.
- No increase in defects found after the technical GO.

## Record

Record interim observations and final results in [EXP-004](EXP-004.md).
