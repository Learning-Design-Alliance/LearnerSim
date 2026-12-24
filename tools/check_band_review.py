#!/usr/bin/env python3
"""Fail a pull request that edits a band, a target or a fast-tier check without the `band-review` label.

A band is what a model output is judged against, so moving one can make any model look right. The rule (D0028): a
pull request that changes any of the guarded things below carries the label `band-review`, added once a band review is
linked from the pull request (the pull request template asks for the link): by the author where GitHub lets them (D0040),
else by a maintainer, since only people with write access can label. The label is the
reviewer's statement that the review exists; the check only reads it.

Guarded:
  model/targets.py                       the bands as the code holds them (any change)
  model/targets.yaml and its parts       an entry added or removed, or a change to an entry's band, band_from, type,
                                         role, or a clause's text or role. Other fields (an estimand filled, a
                                         source located, an age note) are not a band edit and need no label
  checks/fast-targets.yaml               the fast targets (any change)
  checks/fast-targets-sd.json            their seed SDs (any change)
  checks/plants.yaml                     the planted effects the fast tier must find (any change)
  checks/reference/                      the stored reference outputs (any change)

In a pull request (GitHub Actions sets GITHUB_EVENT_NAME=pull_request and GITHUB_EVENT_PATH), the change is the
diff from the merge base with the base branch, and the labels are read from the event; the workflow re-runs the
check when a label is added or removed. Anywhere else (a push, a local run) it reports the guarded changes since
--base (default origin/main) and exits 0, because a push carries no label: the merge that brought the change in was
where the label was required.

    python3 tools/check_band_review.py                    # local or push: report only
    python3 tools/check_band_review.py --base origin/main

Standard library and PyYAML (the target parts are compared parsed, through model/targets_files.py).
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
LABEL = "band-review"
WHOLE = ("model/targets.py", "checks/fast-targets.yaml", "checks/fast-targets-sd.json", "checks/plants.yaml")
PREFIX = ("checks/reference/",)
ENTRY_FIELDS = ("band", "band_from", "type", "role")
CLAUSE_FIELDS = ("text", "role")


def git(*args: str, check=True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=check)


def is_target_part(path: str) -> bool:
    name = Path(path).name
    return path.startswith("model/") and path.count("/") == 1 and (
        name == "targets.yaml" or (name.startswith("targets-") and name.endswith(".yaml")))


def target_view(ref: str | None) -> dict:
    """{key: the guarded fields} for every target entry at ref (None: the working tree)."""
    sys.path.insert(0, str(ROOT / "model"))
    import targets_files
    if ref is None:
        reg = targets_files.load(ROOT / "model")
    else:
        names = [p for p in git("ls-tree", "--name-only", ref, "model/").stdout.split() if is_target_part(p)]
        with tempfile.TemporaryDirectory(prefix="band-review-") as tmp:
            for p in names:
                (Path(tmp) / Path(p).name).write_text(git("show", f"{ref}:{p}").stdout, encoding="utf-8")
            reg = targets_files.load(Path(tmp)) if names else {"entries": []}
    out = {}
    for e in reg["entries"]:
        out[e["key"]] = {"entry": {f: e.get(f) for f in ENTRY_FIELDS},
                         "clauses": [{f: c.get(f) for f in ("id",) + CLAUSE_FIELDS} for c in e.get("clauses") or []]}
    return out


def guarded_changes(base: str) -> list[str]:
    files = git("diff", "--name-only", f"{base}...HEAD").stdout.split()
    files += git("diff", "--name-only", "HEAD").stdout.split()  # uncommitted, for a local run
    files = sorted(set(files))
    out = [f"{f}: changed" for f in files if f in WHOLE or f.startswith(PREFIX)]
    if any(is_target_part(f) for f in files):
        mb = git("merge-base", base, "HEAD").stdout.strip()
        before, after = target_view(mb), target_view(None)
        for k in sorted(set(before) | set(after)):
            if k not in before:
                out.append(f"target {k}: added")
            elif k not in after:
                out.append(f"target {k}: removed")
            elif before[k] != after[k]:
                fields = [f for f in ENTRY_FIELDS if before[k]["entry"][f] != after[k]["entry"][f]]
                if before[k]["clauses"] != after[k]["clauses"]:
                    fields.append("clauses (text or role)")
                out.append(f"target {k}: {', '.join(fields)} changed")
    return out


def pr_labels() -> list[str] | None:
    if os.environ.get("GITHUB_EVENT_NAME") not in ("pull_request", "pull_request_target"):
        return None
    ev = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())
    return [l["name"] for l in ev["pull_request"].get("labels") or []]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--base", default=None, help="the ref to compare with (default: the PR's base, else origin/main)")
    a = ap.parse_args()
    labels = pr_labels()
    base = a.base or (f"origin/{os.environ['GITHUB_BASE_REF']}" if os.environ.get("GITHUB_BASE_REF") else "origin/main")
    if git("rev-parse", "--verify", "--quiet", base, check=False).returncode != 0:
        print(f"check_band_review: base {base} not found; fetch it (CI checks out with fetch-depth: 0)")
        return 1 if labels is not None else 0
    changes = guarded_changes(base)
    for c in changes:
        print(f"  {c}")
    if labels is None:
        print(f"check_band_review: {len(changes)} guarded change(s) since {base} (report only outside a pull request)")
        return 0
    if changes and LABEL not in labels:
        print(f"check_band_review: FAILED: {len(changes)} guarded change(s) and no '{LABEL}' label. Link the band "
              f"review in the pull request. Then add the label; from a fork you cannot, so ask, and a maintainer adds it. "
              f"Nothing is wrong with your files (CONTRIBUTING.md, D0028, D0040)")
        return 1
    print(f"check_band_review: passed ({len(changes)} guarded change(s)"
          + (f", labelled '{LABEL}')" if changes else ")"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
