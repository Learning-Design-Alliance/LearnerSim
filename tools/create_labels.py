#!/usr/bin/env python3
"""Create or update every label in .github/labels.json on the GitHub repository, before the issues are opened.

GitHub does not read labels.json: the issue templates, the issue list and the checks name these labels, and an issue
opened before its label exists loses it. Run this once before the first issues are loaded (a maintainer's step at the
release), and again whenever labels.json changes. It creates a missing label and updates the colour and description of
an existing one; it never deletes a label.

    python3 tools/create_labels.py --dry-run    # print what would change
    python3 tools/create_labels.py              # apply (needs gh, authenticated with write access)

Standard library and the gh command.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REPO = "Learning-Design-Alliance/LearnerSim"


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--repo", default=REPO)
    a = ap.parse_args()
    want = json.loads((ROOT / ".github" / "labels.json").read_text(encoding="utf-8"))["labels"]
    have = {}
    if not a.dry_run or subprocess.run(["gh", "auth", "status"], capture_output=True).returncode == 0:
        out = subprocess.run(["gh", "label", "list", "--repo", a.repo, "--limit", "500", "--json",
                              "name,color,description"], capture_output=True, text=True)
        if out.returncode == 0:
            have = {x["name"]: x for x in json.loads(out.stdout)}
    n_new = n_upd = 0
    too_long = [x["name"] for x in want if len(x["description"]) > 100]
    if too_long:
        print(f"descriptions over GitHub's 100-character limit: {', '.join(too_long)}")
        return 1
    for lab in want:
        cur = have.get(lab["name"])
        if cur and cur["color"].lower() == lab["color"].lower() and (cur.get("description") or "") == lab["description"]:
            continue
        verb = "update" if cur else "create"
        n_upd += bool(cur)
        n_new += not cur
        print(f"{verb}: {lab['name']}")
        if not a.dry_run:
            cmd = ["gh", "label", "create", lab["name"], "--repo", a.repo, "--color", lab["color"],
                   "--description", lab["description"], "--force"]
            r = subprocess.run(cmd, capture_output=True, text=True)
            if r.returncode != 0:
                print(f"  FAILED: {lab['name']}: {r.stderr.strip()}")
    print(f"{n_new} to create, {n_upd} to update, {len(want) - n_new - n_upd} already as listed"
          + (" (dry run: nothing changed)" if a.dry_run else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
