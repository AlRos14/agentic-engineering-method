#!/usr/bin/env python3
"""Check one packet's review chain and recorded resolutions using Git."""

import argparse
import json
import re
import subprocess
import sys

RECORD_DIR = ".review"


def git(*args):
    return subprocess.run(["git", *args], check=True, capture_output=True, text=True).stdout.rstrip("\n")


def is_record(path):
    return path.startswith(RECORD_DIR + "/") and path.endswith(".json")


def touches_only_records(commit):
    # Compare a merge against its first parent, including any conflict resolution.
    files = git("diff", "--no-renames", "--name-only", "-z", commit + "^1", commit).split("\0")[:-1]
    return bool(files) and all(map(is_record, files))


def is_ancestor(a, b):
    return subprocess.run(["git", "merge-base", "--is-ancestor", a, b]).returncode == 0


def load_records(base, head):
    # Unchanged records inherited from main belong to earlier packets.
    paths = git("diff", "--name-only", "--no-renames", "-z", base, head, "--", RECORD_DIR + "/")
    for path in filter(is_record, paths.split("\0")):
        try:
            record = json.loads(git("show", f"{head}:{path}"))
        except (json.JSONDecodeError, subprocess.CalledProcessError):
            record = None  # Missing or deleted records fail validation too.
        yield path, record


def pinned(value):
    return isinstance(value, str) and re.fullmatch(r"[a-f0-9]{40}", value) is not None


def present(value):
    return isinstance(value, str) and bool(value.strip())


def finding_problems(path, finding, head, covered=None):
    """Routing records describe outstanding work. Only a valid resolution closes it."""
    if not isinstance(finding, dict) or not present(finding.get("id")):
        yield f"{path}: missing finding identity"
        return
    severity, status = finding.get("severity"), finding.get("status")
    label = f"{path}: {finding.get('id')} {severity}"
    route = finding.get("route")
    if severity not in ("P0", "P1", "P2", "P3"):
        yield f"{label} has unknown severity"
    if route in ("wait_for_evidence", "wait_for_design"):
        if status != "open" or not present(finding.get("resume_when")):
            yield f"{label} requires an open status and an explicit resume condition"
    elif route is not None or "resume_when" in finding:
        yield f"{label} has invalid wait metadata"
    if status == "open":
        if severity in ("P0", "P1", "P2"):
            yield f"{label} is open ({finding.get('location')})"
    elif status == "fixed":
        fix = finding.get("fixed_in")
        if not pinned(fix) or not is_ancestor(fix, head):
            yield f"{label} needs a full fix commit in the history of {head[:12]}"
        elif covered is not None and fix not in covered:
            yield f"{label} fix needs independent review coverage"
        elif covered is not None and touches_only_records(fix):
            yield f"{label} record-only fix cannot resolve a defect"
    elif status == "refuted":
        if not present(finding.get("reference")) or not present(finding.get("control")):
            yield f"{label} refutation needs contrary evidence and a working control"
    elif status in ("accepted", "waived"):
        allowed = ("P2", "P3") if status == "accepted" else ("P1",)
        if severity not in allowed or not present(finding.get("reference")):
            yield f"{label} invalid {status} status or missing decision reference"
        if status == "waived" and not present(finding.get("authority")):
            yield f"{label} P1 waiver needs the assigned risk authority"
    else:
        yield f"{label} has unknown status {status!r}"


def record_problem(rec, packet, positions):
    if not isinstance(rec, dict) or not isinstance(rec.get("findings"), list):
        return "expected a review record with a findings list"
    rb, rh = rec.get("base"), rec.get("head")
    if not (pinned(rb) and pinned(rh) and rb in positions and rh in positions
            and positions[rb] < positions[rh]):
        return "invalid or unrelated review range on the packet's first-parent history"
    if type(rec.get("schema")) is not int or rec["schema"] != 1:
        return "expected review schema 1"
    if rec.get("packet") != packet:
        return f"expected packet {packet}"
    reviewer = rec.get("reviewer")
    if not isinstance(reviewer, dict) or not all(present(reviewer.get(k)) for k in ("role", "model", "run")):
        return "missing reviewer role, model or run"
    if rec.get("verdict") not in ("GO", "NO-GO"):
        return "missing or unknown review verdict"
    if rec["verdict"] == "NO-GO" and not any(
        isinstance(f, dict) and f.get("severity") in ("P0", "P1", "P2") for f in rec["findings"]
    ):
        return "NO-GO needs the blocking findings"
    return None


def coverage_problems(base, head, packet):
    line = git("rev-list", "--first-parent", "--reverse", f"{base}..{head}").split()
    if not line or git("rev-parse", line[0] + "^1") != base:
        yield "expected a nonempty packet with the branch base on its first-parent history"
        return
    positions = {sha: i for i, sha in enumerate([base, *line])}
    records = []
    for path, rec in load_records(base, head):
        problem = record_problem(rec, packet, positions)
        if problem:
            yield f"{path}: {problem}"
        else:
            records.append((path, rec))

    # Order by integration, never by filename. A side parent cannot start a range.
    records.sort(key=lambda item: positions[item[1]["head"]])
    cursor = base
    for path, rec in records:
        expected = "baseline" if cursor == base else "delta"
        if rec.get("kind") != expected or rec["base"] != cursor:
            yield f"{path}: expected {expected} starting at {cursor[:12]}"
            return
        cursor = rec["head"]
    if not records or records[-1][1]["verdict"] != "GO":
        yield "the current review chain must end in GO"
    for sha in line[positions[cursor]:]:
        if not touches_only_records(sha):
            yield f"uncovered commit {sha[:12]} {git('log', '-1', '--format=%s', sha)}"

    # Only after checking the chain, include merged unit commits for fixed_in.
    covered = set(git("rev-list", f"{base}..{cursor}").split())
    for path, rec in records:
        for finding in rec["findings"]:
            yield from finding_problems(path, finding, head, covered)


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--base", required=True, help="branch base, e.g. origin/main")
    ap.add_argument("--head", default="HEAD")
    ap.add_argument("--packet", help="expected packet ID, required outside pkt/<id>")
    args = ap.parse_args()
    try:
        branch = git("rev-parse", "--abbrev-ref", args.head)
        inferred = branch.removeprefix("pkt/") if branch.startswith("pkt/") else None
        packet = args.packet if args.packet is not None else inferred
        if not present(packet) or "/" in packet or (inferred and inferred != packet):
            ap.error("supply the expected --packet matching pkt/<id>")
        head = git("rev-parse", "--verify", args.head + "^{commit}")
        base = git("merge-base", "--all", args.base, head)
        if not pinned(base):
            ap.error("expected a single unambiguous merge base")
        problems = list(coverage_problems(base, head, packet))
    except subprocess.CalledProcessError:
        print("REVIEW COVERAGE: FAIL (cannot resolve Git history)", file=sys.stderr)
        return 1

    if problems:
        print("REVIEW COVERAGE: FAIL")
        print("\n".join("  - " + p for p in problems))
        return 1
    print(f"REVIEW COVERAGE: OK ({packet} {base[:12]}..{head[:12]})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
