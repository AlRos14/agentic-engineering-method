# Git workflow

Status: **guide** — defines tool-independent branch, commit, review, and
release rules for packet delivery.

## Branches

Each repository uses the same branch roles:

- `main` is the main branch. The Human, or whoever holds merge authority,
  accepts the packet by merging its pull request into `main`.
- `pkt/<id>` is the packet branch. Execution units are integrated here,
  review ranges are defined on it, and it is the pull request head.
- `unit/<id>/<unit>` is an execution-unit branch. Each unit works in its own
  worktree and branch, created from the current packet-branch head.

Use separate prefixes so that Git can store both refs. For example, create
`unit/PKT-001/01` from `pkt/PKT-001`. An executor in another worktree
can use the unit branch while the coordinator holds the packet branch.

Only the orchestrator integrates unit branches into `pkt/<id>`, one at a
time. Only commits integrated into the packet branch count toward review
coverage. See the [review coverage guide](review-coverage.md).

## Commits

- Keep commits small and atomic. Each commit must build and include its tests.
- Use a Conventional Commit message that explains why the change is needed,
  for example `fix(auth): reject requests without a required scope`.
- Set the commit author to the producing agent's identity and include these
  trailers:

  ```text
  Agent-Role: implementer
  Agent-Run: <run id>
  Packet: <packet id>
  ```

- Do not commit secrets or generated binaries.

## Agent restrictions

Agents must not:

- push or merge to `main` unless they hold merge authority;
- force-push or rewrite history on `pkt/<id>`; reviewed ranges that leave the
  packet head's history stop counting;
- amend or rebase commits already integrated into `pkt/<id>`;
- use `--no-verify`;
- change CI, governance, or permissions outside the agreed scope, because
  that widens authority;
- edit `.review/` records unless acting as the assigned reviewer.

Corrections are always new commits on top of the current packet branch. The
next delta range covers those commits.

## Acceptance and release

Merge the packet pull request into `main` with a merge commit, not a squash,
so every commit retains its author, message, and trailers.

Tags and releases are allowed. Creating a release tag or a release is a
release act and is gated by the release-GO authority. Today that authority is
held by a Human; project policy may delegate it to an agent.
