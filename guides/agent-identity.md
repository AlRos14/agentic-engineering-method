# Agent identity

Status: **guide** — supports rule 8 of
[D004](../decisions/D004-authority-centred-delivery.md).

## The actual requirement

The record must show, for every authority-boundary act (scope approval,
merge, external-write authorisation, release), that **the assigned authority
holder** performed it, and for every other change **which agent** produced
it. Humans hold these authorities today; project policy may delegate some to
agents as trust and evidence grow. Delegation is recorded and reversible, and
does not change attribution or evidence requirements.

That requirement lives in **Git**, not in a hosting platform, so the baseline
must work on any host (GitHub, GitLab, Gitea, Bitbucket, a bare server).

## Two things that are not identity

- **Push credentials** are transport; the pusher is not the author of a
  decision.
- **Attribution trailers** (`Co-Authored-By: <model>`) record which model
  helped. Keep them for provenance; they prove nothing.

## Levels

### Level 1 — Attribution (adopted; no setup, any host)

Each agent commits with its own author identity, set by the orchestrator or
the run script:

```bash
git -c user.name="implementer (gpt-6.2-sol)" \
    -c user.email="agent+implementer@agents.invalid" commit ...
```

Plus trailers that identify the run:

```text
Agent-Role: implementer
Agent-Run: <run id>
Packet: <packet id>
```

Authority-boundary acts use a channel that identifies the current authority
holder: for example, that holder's own merge or review, or an orchestrator
decision record authenticated to the holder. This removes ambiguity from the
record. It does not prevent forgery (see
[known issue](#known-issue-attribution-is-not-proof)).

### Level 2 — Separate agent credentials (planned; where the host allows)

In order of preference:

1. **An account per agent (or per role) on the host** — a bot or service
   user. The host then records the agent as the actor of its pushes, PRs and
   comments, and branch rules can restrict merge to accounts assigned merge
   authority. Check the host's terms on machine accounts.
2. **Otherwise, a private token per agent** — each agent gets its own
   scoped, expiring token (only the repositories and permissions its runs
   need). It still acts as the owning account, so it does not change what the
   host displays, but each agent can be scoped and revoked independently and,
   where the host logs token identity, its actions can be traced.

Tokens are stored encrypted by the orchestrator and injected per run; never
in URLs, logs or committed files.

### Optional hardening — Signed authority-holder decisions

Git signs commits and tags with plain SSH keys (Git ≥ 2.34). A key for the
current authority holder that needs physical presence (FIDO2 `ed25519-sk`),
an `allowed_signers` registry in the repository, and decisions as signed merges or tags
(`git merge --no-ff -S`, `git tag -s approve/<packet>/<sha> <sha>`) verified in
CI make authority-boundary acts forgery-resistant on any host. Not required
by the method today.

## Known issue: attribution is not proof

With Level 1, and with Level 2 option 2, anything that runs as a user's
operating-system identity can write any author name and use any credential
available to that user. The record distinguishes the agent from the authority
holder, but does not *prove* the distinction.

This does not prevent the method from working: the failure it guards against
is an honest-but-fallible agent acting outside its role, which Level 1 makes
visible at review and merge. It becomes a blocker only when the record must
convince a third party (audit, regulated release) or when agents are not
trusted to follow their role. Then use Level 2 option 1 plus branch rules,
signed authority-holder decisions, or run agents under a separate OS user or
container.

## With an orchestrator

The orchestrator should set a distinct Git author and run trailers per agent
actor (Level 1) and, when available, inject that agent's own host account
token or private token (Level 2). It never borrows a Human's credentials;
delegated authority acts use the delegate's own identity and credentials.

## Appendix: GitHub App

A GitHub App is one way to get Level 2 option 1 on GitHub without creating
user accounts. Each adopter creates **their own** App from
[`github-app-manifest.json`](github-app-manifest.json); never share one App
across adopters (a central private key able to mint tokens for everyone's
repositories is an unacceptable trust dependency).

Manifest permissions: contents, pull requests and issues `write`; checks,
actions, statuses `read`; no administration (agents cannot change branch
rules) and no workflows (agents cannot weaken the CI that judges them).

Setup: submit the manifest to `https://github.com/settings/apps/new` (or the
organisation equivalent), exchange the code with
`POST /app-manifests/{code}/conversions` to obtain the App id and private key,
install on selected repositories, and mint a 1-hour, optionally downscoped
installation token per run (`POST /app/installations/{id}/access_tokens`).
Branch rules on private repositories depend on the GitHub plan.
