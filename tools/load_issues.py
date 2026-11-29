#!/usr/bin/env python3
"""Open the GitHub issues listed in contributing/open-issues.json, plus the hand-written proposed studies, once each.

A maintainer's step at the V1 release (D0028), run after tools/create_labels.py so every label exists. Each
issue body ends with a hidden marker `<!-- issue-id: <id> -->`; an issue whose marker is already on the repository
(open or closed) is skipped, so the script can be re-run after a failure or when the list grows. It never edits or
closes an issue.

    python3 tools/create_labels.py && python3 tools/load_issues.py --dry-run    # print what would be opened
    python3 tools/load_issues.py                                                # open them (gh, write access)
    python3 tools/load_issues.py --limit 20                                     # open the first 20 only

The body is built from the list's own fields: the registry entry it comes from, the template to use, and every
recorded fact (current rung, blockers, next step, source, missing pieces). Standard library and the gh command.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = "Learning-Design-Alliance/LearnerSim"
LIST = ROOT / "contributing" / "open-issues.json"
STUDIES = ROOT / "model" / "diag"  # every *-PROPOSED-STUDY.md is one hand-written issue, label kind:experiment
MARK = "<!-- issue-id: {} -->"
SKIP = {"id", "kind", "title", "labels", "template", "entry"}


def body(x: dict) -> str:
    lines = []
    e = x.get("entry") or {}
    if e:
        lines.append(f"**Registry entry:** `{e.get('file', '')}`, `{e.get('id', '')}`")
    if x.get("template"):
        lines.append(f"**Template:** `.github/ISSUE_TEMPLATE/{x['template']}`")
    lines.append("")
    for k, v in x.items():
        if k in SKIP or v in (None, "", [], {}):
            continue
        if isinstance(v, (list, dict)):
            v = json.dumps(v, ensure_ascii=False)
        lines.append(f"- **{k.replace('_', ' ')}:** {v}")
    lines += ["", "Read CONTRIBUTING.md first. Anyone may take this issue; no approval is needed to begin. "
              "Pre-register before reading any result.", "", MARK.format(x["id"])]
    return "\n".join(lines)


def study_issues() -> list:
    out = []
    for f in sorted(STUDIES.glob("*-PROPOSED-STUDY.md")):
        t = f.read_text(encoding="utf-8")
        m = re.search(r"^# (.+)$", t, re.M)
        stem = f.name[: -len("-PROPOSED-STUDY.md")].lower()
        out.append({"id": f"experiment/{stem}-proposed-study", "title": m.group(1).strip() if m else f"Proposed study ({stem})",
                    "labels": ["kind:experiment"], "text": t})
    return out


def existing(repo: str) -> set:
    r = subprocess.run(["gh", "issue", "list", "--repo", repo, "--state", "all", "--limit", "5000", "--json", "body"],
                       capture_output=True, text=True)
    if r.returncode != 0:
        sys.exit(f"cannot list issues: {r.stderr.strip()}")
    return {m for x in json.loads(r.stdout) for m in re.findall(r"<!-- issue-id: (.+?) -->", x.get("body") or "")}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--repo", default=REPO)
    ap.add_argument("--limit", type=int, default=0)
    a = ap.parse_args()
    items = json.loads(LIST.read_text(encoding="utf-8"))["issues"]
    todo = [(x["id"], x["title"], x["labels"], body(x)) for x in items]
    for s in study_issues():
        todo.append((s["id"], s["title"], s["labels"], s["text"].rstrip() + "\n\n" + MARK.format(s["id"])))
    ids = [t[0] for t in todo]
    if len(ids) != len(set(ids)):
        sys.exit("duplicate issue ids in the list; regenerate it with tools/issue_list.py")
    have = set() if a.dry_run else existing(a.repo)
    todo = [t for t in todo if t[0] not in have]
    if a.limit:
        todo = todo[:a.limit]
    n_ok = n_fail = 0
    for iid, title, labels, text in todo:
        if a.dry_run:
            print(f"open: {title}  [{', '.join(labels)}]")
            continue
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write(text)
        cmd = ["gh", "issue", "create", "--repo", a.repo, "--title", title, "--body-file", f.name]
        for lab in labels:
            cmd += ["--label", lab]
        r = subprocess.run(cmd, capture_output=True, text=True)
        Path(f.name).unlink(missing_ok=True)
        if r.returncode == 0:
            n_ok += 1
        else:
            n_fail += 1
            print(f"FAILED: {iid}: {r.stderr.strip()}")
    print(f"{len(have)} already open, {n_ok} opened, {n_fail} failed, {len(todo) - n_ok - n_fail} listed"
          + (" (dry run: nothing changed)" if a.dry_run else ""))
    return 1 if n_fail else 0


if __name__ == "__main__":
    sys.exit(main())
