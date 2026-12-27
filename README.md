# Agentic Engineering

How can a team let coding agents keep working without asking a person
to approve every step? This working model gives agents room to implement
and test changes. People decide what the product should do, which risks
to accept and when to release.

Give your agent the [instructions for each role](AGENTS.md) and a concrete
goal. For example, “Coordinate this change so the CSV export includes
every row matching the active filter.”

**[Guía visual en español · decisiones, revisión y DAG interactivo](figures/authority-centred-delivery.html)**.
Download the HTML file and open it in a browser. It works offline.

## Start here

Use the project's existing specification, pull request (PR) and checks.

1. **Agree on the outcome.** What should a user be able to do, and how
   will we know it works? For critical work (R2), get approval for the
   exact scope first. Identify the earliest step each required proof blocks.
2. **Continue within authority.** Use decisions already in force. Work on
   independent tasks as their prerequisites are met. Ask once when intent,
   scope, risk or permission needs a decision. Group related choices in the
   PR or existing decision channel.
3. **Show the behaviour.** Run the relevant checks. When components interact,
   test the journey across them. For trivial work (R0) the merge authority
   can review directly. For R1 (normal) and R2 work, use independent
   review. Require a [demonstrable failure](guides/review-prerequisites.md#at-review) before
   assigning a fix. Recheck the fix and its effects. Keep missing proof open.
4. **Say what passed and where.** Link the exact revision and evidence.
   Separate local integration, merge to main, acceptance and release. Humans
   currently hold R2 scope, merge, external-write and release authority.
   Each decision applies only within its own bounds.

For example, an export must include the last row. Use a two-row input
to show the failure. Verify that both rows survive the fix and that a
single-row export still works.

## What the evidence supports

[EXP-006](experiments/EXP-006.md) documents delivery in two direct Claude
Code sessions. In Case A the team integrated 12 more work packages across
repositories. In Case B the team integrated 14 units locally and tested
in several environments. These are different milestones. The cases
support using the model outside Forge, the orchestration tool used in
earlier experiments. Cost, time saved, escaped defects and production
outcomes remain open.

[EXP-005](experiments/EXP-005.md) examines review convergence in the same
sessions. [EXP-004](experiments/EXP-004.md#implementation-outcome) records
an earlier implementation and its release hold.

## Where to go next

| Need | Start with |
|---|---|
| Understand the approach | [Principles](PRINCIPLES.md) and [working model](model/working-model.md) |
| Coordinate several repositories | [Delivery, risk and decisions](model/authority-centred-delivery.md) |
| Review a change or dispute a finding | [Reproduction and routing](guides/review-prerequisites.md#at-review) |
| Apply the method with Git | [Git workflow](guides/git-workflow.md), [review coverage](guides/review-coverage.md) and [agent identity](guides/agent-identity.md) |
| Trace a rule to evidence | [Decisions](decisions/README.md) and [experiments](experiments/README.md) |
| Explore the background | [Landscape](research/landscape.md), [Lauren Tan](research/lauren-tan-agent-verification.md), [delivery retrospective](research/delivery-retrospective.md) and [Lessons from Forge](research/forge.md) |

The model is provisional. The [experiments](experiments/README.md) include
anonymised observations, measurement methods and limits. Source records
stay with the teams that produced them.

## Run the checks

Run the local checks with `python3 -B -m unittest discover -s tools -v`.
They use Git, Python and temporary repositories.

## Licences

- [CC BY 4.0](LICENSE-CC-BY-4.0) covers the written method, agent
  instructions, guides, decisions, experiment reports, research notes
  and diagrams, including the text and diagrams in the interactive guide.
- [MIT](LICENSE-MIT) covers the code, including Python tools and tests,
  SQL queries, configuration examples, code snippets and the interactive
  guide's HTML, CSS and JavaScript.

When sharing or adapting the documentation, credit
[Agentic Engineering by AlRos14 and contributors](https://github.com/AlRos14/agentic-engineering-method),
link to [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and indicate
any changes. Keep the MIT copyright and permission notice with copies or
substantial portions of the code. Third-party material retains its own terms.
