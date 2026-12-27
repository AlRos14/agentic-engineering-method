# Research Landscape

This repository sits within a rapidly evolving family of AI-native software-engineering approaches.

The current working model should be compared against existing ideas rather than presented as novel by default.

## Agile

Useful principles that remain relevant:

- rapid feedback;
- incremental delivery;
- adaptation to change;
- working software as evidence of progress;
- collaboration with stakeholders.

Some Agile mechanics may be less fundamental when implementation throughput is primarily agentic.

## Agentic-Agile

Notable ideas:

- specifications and contracts over open-ended prompts;
- human-agent partnership;
- independent parallel work;
- built-in governance;
- continuous measurement;
- independent review.

It is best understood as an evolution of Agile for agentic teams rather than a rejection of Agile.

## Agent-Driven Development (ADD)

Relevant ideas:

- agents perform much of the development work;
- humans retain architecture, decisions, and verification;
- cycles can be bounded by validation rather than arbitrary sprint timers;
- rigor can increase with maturity and risk.

The trust-gradient concept is particularly relevant to future experiments.

## Spec-Driven Agentic Development (SDAD)

A close methodological relative to the current working model.

Representative lifecycle:

```text
intent capture
→ formal specification
→ agentic synthesis
→ independent verification
→ human sign-off
```

Relevant concepts include:

- specification fidelity;
- ambiguity as a measurable cost;
- explicit human authority;
- independent verification.

## AI-Native SDLC

A practical industry direction in which:

```text
human idea
→ intent artifact
→ requirements/design
→ implementation
→ continuous evals
→ review
→ human judgment gates
→ deployment
→ production feedback
```

The important idea is not a particular vendor implementation but the shift of human effort toward intent, governance, and judgment.

## Current position

Our working model currently appears to belong to the same family:

> human-governed, evidence-driven, agentic software engineering.

It is not yet clear whether a distinct methodology such as AHDD is justified.

Any future claim of methodological novelty should be supported by repeated real-world differences from these existing approaches.

## Harness effects

A separate research observation is that effective agent performance depends not only on the model but also on the harness, context policy, tools, and task.

This repository records that as a selection concern, not as a commitment to build custom harnesses.

Default position:

> use the best available external harness and keep it replaceable.

See the [lessons from Forge](forge.md) for examples. A missing model
picker in a harness UI is a tooling finding until repeated experiments
show it forces a methodological rule.
