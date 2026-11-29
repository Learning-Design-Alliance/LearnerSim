#!/usr/bin/env python3
"""Fail when a study's result was committed before its pre-registration.

A contributed study lives in `experiments/<study>/` (experiments/README.md) and holds:

  preregistration.md (or .yaml)   the plan: question, arms, targets, the planted detection floor, the verdict strings
  amendment-<n>.md                any later change to the plan, each committed before the results it governs
  out/ and result*.* files        what the run produced

The rule (D0028): the commit that first added the pre-registration is a strict ancestor of the commit that first added
each result file. The same commit, or a later one, fails. Ancestry is used rather than commit dates, because dates are
set by the committer and ancestry is not. A result file present on disk but not yet committed fails too when the
pre-registration is not committed, so the check also catches the order before a push.

An edit to the pre-registration itself after the first result is reported (a NOTE, not a failure): a change to a
plan after its results is an amendment, and belongs in its own `amendment-<n>.md`, whose commit must likewise precede
the results it governs. Studies recorded before the kit (`model/diag/`, the earlier history) are not in
`experiments/` and are not read here; their order is recorded in their own commit history.

This needs the full git history: a shallow clone cannot show which commit came first, so the check refuses one
whenever there is a study to check (CI checks out with fetch-depth 0).

    python3 tools/check_prereg.py           # exit 1 with one line per problem
    python3 tools/check_prereg.py --list    # each study, its plan commit and its result count

Standard library only.
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STUDIES = ROOT / "experiments"
PLAN_NAMES = ("preregistration.md", "preregistration.yaml", "preregistration.yml")
SKIP = {"README.md", "_template"}  # the folder's own guide and the template are not studies


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout.strip()


def first_add(path: Path) -> str | None:
    """The commit that first added this path (following no renames), or None when it was never committed."""
    rel = path.relative_to(ROOT).as_posix()
    out = git("log", "--diff-filter=A", "--format=%H", "--", rel)
    return out.splitlines()[-1] if out else None


def ancestor(a: str, b: str) -> bool:
    """True when a is a strict ancestor of b."""
    if a == b:
        return False
    return subprocess.run(["git", "merge-base", "--is-ancestor", a, b], cwd=ROOT).returncode == 0


def is_result(p: Path, study: Path) -> bool:
    rel = p.relative_to(study)
    return p.is_file() and (rel.parts[0] == "out" or p.name.startswith("result"))


def check_study(study: Path) -> tuple[list[str], list[str], dict]:
    problems, notes = [], []
    name = study.relative_to(ROOT).as_posix()
    plans = [study / n for n in PLAN_NAMES if (study / n).exists()]
    results = sorted(p for p in study.rglob("*") if is_result(p, study))
    info = {"study": name, "plan": None, "results": len(results)}
    if not plans:
        if results:
            problems.append(f"{name}: {len(results)} result file(s) and no preregistration.md")
        return problems, notes, info
    plan = plans[0]
    pc = first_add(plan)
    info["plan"] = pc[:12] if pc else "not committed"
    first_result = None
    for r in results:
        rc = first_add(r)
        rel = r.relative_to(ROOT).as_posix()
        if pc is None:
            problems.append(f"{rel}: a result exists and {plan.name} is not committed")
        elif rc is None:
            continue  # on disk only: it will be committed after the plan, which is already in history
        elif not ancestor(pc, rc):
            how = "in the same commit as" if rc == pc else "before (or not after)"
            problems.append(f"{rel}: committed {how} {plan.relative_to(ROOT).as_posix()}; the plan must come first")
        else:
            if first_result is None or ancestor(rc, first_result):
                first_result = rc
    if pc and first_result:
        later = git("log", "--format=%H", f"{first_result}..HEAD", "--", plan.relative_to(ROOT).as_posix())
        if later:
            notes.append(f"{plan.relative_to(ROOT).as_posix()}: edited in {len(later.splitlines())} commit(s) after "
                         "the first result; a change to a plan after its results belongs in an amendment-<n>.md")
    return problems, notes, info


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    studies = sorted(p for p in STUDIES.iterdir() if p.is_dir() and p.name not in SKIP) if STUDIES.exists() else []
    if studies and git("rev-parse", "--is-shallow-repository") == "true":
        print("check_prereg: this clone is shallow, so the order of commits cannot be read; fetch the full history "
              "(git fetch --unshallow, or actions/checkout with fetch-depth: 0)")
        return 1
    problems, notes = [], []
    for s in studies:
        p, n, info = check_study(s)
        problems += p
        notes += n
        if a.list:
            print(f"{info['study']}: plan {info['plan']}, {info['results']} result file(s)")
    for n in notes:
        print(f"NOTE {n}")
    for p in problems:
        print(p)
    print(f"check_prereg: {len(studies)} stud{'y' if len(studies) == 1 else 'ies'}, {len(problems)} problem(s)")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
