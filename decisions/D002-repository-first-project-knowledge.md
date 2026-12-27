# D002 — Repository-first project knowledge

**Accepted · 31 August 2026.**

## Context

At the time of this decision, Forge treated its own project records such as
Delivery Brief, Product Spec, Design, Architecture, and Execution Plan as the
durable planning truth.

Real software repositories already contain technical knowledge in portable,
versioned forms:

```text
README.md
AGENTS.md
CLAUDE.md
CONTRIBUTING.md
ARCHITECTURE.md
docs/**
ADR directories
runbooks
API documentation
project metadata and source
```

Those files are reviewed with the code, tied to commits, available to humans
and every external harness, and already act as the source of truth in existing
projects.

EXP-003 also demonstrated that useful project-level architectural reasoning
required a repository-capable Task because Forge's Project Agent was
filesystem-denied. Maintaining a parallel Forge-only copy of the same
technical truth would create drift and couple project knowledge to one
orchestrator.

## Decision

Adopt **repository-first project knowledge**.

Repository-native files are the canonical source for technical project
knowledge. Forge may discover, index, classify, reference, snapshot, digest,
render, and govern those files, but should not require a second mutable copy of
the same technical truth in the Forge database.

The intended split is:

```text
Repository
  technical truth and engineering context
  - README / AGENTS / architecture / design
  - API docs / runbooks / ADRs
  - source and project metadata

Forge
  authority and execution truth
  - human approvals
  - grants and policy
  - Task lifecycle
  - execution state
  - evidence and validation
  - release decisions
  - provenance and immutable references
```

### Project Agent repository access

The Project Agent should be able to inspect project repositories read-only.

Its authority should be capability-scoped:

```text
Project Agent
  repository read:  allowed
  repository write: denied by default

Task Worker
  repository read:  allowed
  repository write: limited to the Task workspace / lease
```

The same logical identity may eventually serve different roles, but authority
must come from the execution role and capability grant rather than from a
blanket identity-level prohibition or permission.

### Repository knowledge index

Forge should surface the project's existing documentation rather than making
the user recreate it.

Initial discovery should recognize common sources such as:

- `AGENTS.md` and nested instruction files;
- `CLAUDE.md`;
- `README.md`;
- `CONTRIBUTING.md`;
- `ARCHITECTURE.md`;
- `docs/README.md`, `docs/INDEX.md`, and `docs/**`;
- common ADR/decision directories;
- relevant project metadata.

This is an index and navigation layer, not an instruction to place the whole
repository in every model prompt. The Project Agent should retrieve what it
needs.

Instruction-bearing files such as `AGENTS.md` deserve an explicit
"effective repository instructions" projection because their applicability may
depend on path and hierarchy.

### Forge-native artifacts

This decision does **not** ban Forge-native records.

Forge-native records remain appropriate when they represent Forge-specific
authority or execution state that does not already have a canonical
repository-native representation.

Where Forge needs approval or provenance over a repository document, prefer an
immutable reference such as:

```text
RepositoryDocumentRef {
  repo_id
  path
  commit_sha
  content_digest
}
```

rather than a second independently editable copy.

If an agent proposes a new technical architecture document, the preferred
destination is normally a repository file on a reviewable branch. Forge may
retain the proposal, approval, provenance, and digest around that file.

## Alternatives considered

### Make Forge Documents the canonical project documentation

Rejected for existing technical knowledge. It creates a second mutable truth,
is Forge-specific, and is unavailable to external harnesses unless explicitly
bridged.

### Give Project Agent unrestricted repository write access

Rejected. Orchestration knowledge and repository mutation are separate
capabilities.

### Put the entire repository into every Project Agent prompt

Rejected. Repository access should be retrieval-driven and bounded rather than
an unconditional context dump.

### Leave Project Agent repository-blind and use Tasks for every inspection

Rejected as the target model. It turns basic orchestration and architecture
understanding into disposable Task executions and prevents the durable
orchestrator from understanding the product it coordinates.

## Consequences

- Project knowledge becomes portable across Forge, Cursor, Codex, Claude, and
  future harnesses.
- Existing projects can be adopted without recreating their documentation
  inside Forge.
- Forge UI should evolve toward repository knowledge discovery and common-doc
  surfacing.
- Forge's digest/provenance machinery can still provide strong auditability
  around repository-native documents.
- Multi-repo projects can expose a project-wide read model while Tasks retain a
  narrower execution scope.
- The exact indexing, caching, and multi-repo implementation remain product
  design questions; this decision fixes the source-of-truth boundary, not every
  implementation detail.

## Evidence

- [EXP-003](../experiments/EXP-003.md) required a Task Workspace to inspect and
  cite architecture documentation in the source repositories.
- The [early Forge observations](../research/forge.md) describe the
  different access available to coordinators and task workers.
- The working model treats models and harnesses as replaceable implementation
  dependencies, which favors portable project knowledge over harness-specific
  storage.

## Revisit when

Revisit the boundary if:

- a Forge-native artifact provides a capability that cannot be represented
  safely or usefully by a repository-native source plus immutable provenance;
- repository-only documentation proves insufficient for a required
  human-approval or execution contract;
- experiments show that the dual model above creates more ambiguity rather
  than less.
