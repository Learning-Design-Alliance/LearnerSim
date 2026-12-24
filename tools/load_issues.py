#!/usr/bin/env python3
"""Open the issues that contributing/backlog.yaml names and that GitHub does not have yet, once each.

A maintainer's step, run after tools/create_labels.py so every label exists. Only a row of backlog.yaml with no issue
number is opened; the rest of the registries' gaps stay rows in contributing/open-issues.md, and a study written in
model/diag/*-PROPOSED-STUDY.md is opened by giving it a row there. The body ends with a hidden marker
`<!-- issue-id: <id> -->`: a row whose marker is already on the repository, open or closed, is skipped, and so is one
whose title is close to an open issue's (tools/backlog.py). The new number is written into backlog.yaml.

    python3 tools/load_issues.py --dry-run      # print what would be opened
    python3 tools/load_issues.py                # open them (gh, write access), then run tools/backlog.py --write
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import backlog as B  # noqa: E402

MARK = "<!-- issue-id: {} -->"
SKIP = {"id", "kind", "title", "labels", "template", "entry"}


def body(r: dict, entry: dict | None) -> str:
    """The row's four fields, then what the registry records about the entry, then the marker."""
    lines = [B.glance(r), ""]
    if entry:
        e = entry.get("entry") or {}
        if e:
            lines.append(f"**Registry entry:** `{e.get('file', '')}`, `{e.get('id', '')}`")
        if entry.get("template"):
            lines.append(f"**Template:** `.github/ISSUE_TEMPLATE/{entry['template']}`")
        lines.append("")
        for k, v in entry.items():
            if k not in SKIP and v not in (None, "", [], {}):
                v = json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v
                lines.append(f"- **{k.replace('_', ' ')}:** {v}")
        lines.append("")
    if r["group"] == "ways-in":
        lines += [f"This one issue stands for every row of [the table]({B.URL}/blob/dev/contributing/open-issues.md). It "
                  "stays open. Say in a comment which row you are taking, and name the row in your pull request.", ""]
    lines += ["Read CONTRIBUTING.md first. Anyone may take this; no approval is needed to begin. Pre-register before "
              "reading any result.", "", MARK.format(r["id"])]
    return "\n".join(lines)


def record(rid: str, number: int) -> None:
    """Write the number into the row, leaving every other byte of backlog.yaml as it is."""
    s = B.SOURCE.read_text(encoding="utf-8")
    old = f"- id: {rid}\n"
    if s.count(old) != 1:
        sys.exit(f"opened #{number} for {rid}, but its row was not found: add `issue: {number}` to backlog.yaml by hand")
    B.SOURCE.write_text(s.replace(old, f"- issue: {number}\n  id: {rid}\n"), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--repo", default=B.REPO)
    a = ap.parse_args()
    d = B.load()
    bad = B.problems(d, B.table_ids())
    if bad:
        sys.exit("fix contributing/backlog.yaml first:\n" + "\n".join(bad))
    entries = {i["id"]: i for i in json.loads(B.TABLE.read_text(encoding="utf-8"))["issues"]}
    todo = [r for r in d["issues"] if not r.get("issue")]
    seen = B.github(None, a.repo, "all") if todo else []
    have = {m: i["number"] for i in seen for m in re.findall(r"<!-- issue-id: (.+?) -->", i.get("body") or "")}
    live = [(i["number"], i["title"]) for i in seen if i["state"] == "open"]
    refused = 0
    for r in todo:
        twin = B.near(r["title"], live)
        if r["id"] in have or twin:
            refused += 1
            print(f"not opened: {r['id']}: " + (f"already #{have[r['id']]}" if r["id"] in have
                                                else f"much the same as #{twin[0][1]}, {twin[0][2]}"))
            continue
        labels = list(r.get("labels") or (entries.get(r["id"]) or {}).get("labels") or [])
        labels += [B.PICKS[r["pick"]]] if r.get("pick") else []
        if a.dry_run:
            print(f"would open: {r['title']}  [{', '.join(labels)}]")
            continue
        c = subprocess.run(["gh", "api", "-X", "POST", f"repos/{a.repo}/issues", "--input", "-", "--jq", ".number"],
                           input=json.dumps({"title": r["title"], "body": body(r, entries.get(r["id"])), "labels": labels}),
                           capture_output=True, text=True)
        if c.returncode:
            sys.exit(f"FAILED: {r['id']}: {c.stderr.strip()}")
        record(r["id"], int(c.stdout))
        live.append((int(c.stdout), r["title"]))
        print(f"opened #{int(c.stdout)}: {r['title']}")
    return 1 if refused else 0


if __name__ == "__main__":
    sys.exit(main())
