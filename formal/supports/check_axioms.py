#!/usr/bin/env python3
"""The axiom audit for formal/supports: every theorem named in Audit.lean depends on Lean's standard axioms only.

Reads the output of `lake env lean Audit.lean` (a file, or stdin) and fails unless every `#print axioms` line in
Audit.lean produced a report and no report names an axiom outside propext, Classical.choice and Quot.sound
(so no sorryAx and no added axiom). Standard library only.

    lake env lean Audit.lean > axioms.txt && python3 check_axioms.py axioms.txt
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

STANDARD = {"propext", "Classical.choice", "Quot.sound"}
HERE = Path(__file__).resolve().parent


def main() -> int:
    text = Path(sys.argv[1]).read_text() if len(sys.argv) > 1 else sys.stdin.read()
    wanted = re.findall(r"^#print axioms (\S+)", (HERE / "Audit.lean").read_text(), re.M)
    seen, bad = {}, []
    for line in text.splitlines():
        m = re.match(r"'([^']+)' (?:does not depend on any axioms|depends on axioms: \[(.*)\])", line.strip())
        if not m:
            continue
        axioms = {a.strip() for a in (m.group(2) or "").split(",") if a.strip()}
        seen[m.group(1)] = axioms
        if axioms - STANDARD:
            bad.append(f"{m.group(1)}: {sorted(axioms - STANDARD)}")
    missing = [n for n in wanted if n not in seen]
    for n in wanted:
        if n in seen:
            print(f"{n}: {', '.join(sorted(seen[n])) or 'no axioms'}")
    if missing:
        print("no axiom report for: " + ", ".join(missing))
    if bad:
        print("non-standard axioms: " + "; ".join(bad))
    ok = bool(wanted) and not missing and not bad
    print(f"AXIOM AUDIT {'PASSES' if ok else 'FAILS'}: {len(seen)} of {len(wanted)} theorems reported")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
