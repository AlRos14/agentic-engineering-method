# What the early Forge experiments taught us

Forge was the orchestration tool used in the first experiments. These
observations describe the versions and configuration used at the time.
They explain the decisions in this repository. Current versions may
behave differently.

## What to preserve

- **The scope a person saw and approved.** The approval view could omit
  part of the plan, and workspace cleanup deleted the checklist. The team
  captured both the plan and the completed checklist in
  [EXP-002](../experiments/EXP-002.md).
- **The source of a claim.** In [EXP-003](../experiments/EXP-003.md) a
  worker could consult architecture documents that the project coordinator
  could not read. Keep technical knowledge in the repository and grant
  read access where the work requires it. See [D002](../decisions/D002-repository-first-project-knowledge.md).
- **The actual outcome.** In [EXP-001](../experiments/EXP-001.md) a merge
  left the branch unchanged. In EXP-003 cancellation followed a successful
  briefing. Check the result against the request before interpreting the
  workflow status.
- **The conditions of review.** A reviewer role alone tells us little about
  independence. Check whether a fresh session assessed the change without
  the producer's transcript. [D003](../decisions/D003-optional-plan-review.md)
  also distinguishes plan review from implementation review.

## Where the method goes beyond one tool

[D001](../decisions/D001-operational-forge-fork.md) explains the choice to
adapt Forge for the pilots. [EXP-004](../experiments/EXP-004.md) examines
review and decision costs in a larger run. [EXP-006](../experiments/EXP-006.md)
follows two direct sessions outside Forge. The studies differ in scope and
do not establish which tool delivers faster.

This summary omits installation details, raw plans and execution records.
