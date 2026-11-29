"""Structure-only record of the re-flight split of KDD Cup Algebra I 2006-07 train (PROCESS 39 (4); registration
reviews/2026-11-06-bundle-preflight-registration.md s7 and s11 C4; reflight_split.py version 1).

DATA: reads `kddcup2010-algebra0607` (algebra_2006_2007_train.txt; DataShop terms: research use, no redistribution;
data/data-sources.json), and of it ONLY the learner column. The input is a file of `Anon Student Id` values, one per
data row, made by streaming the raw file through `tail -n +2 | cut -f2` (field 2 checked to be `Anon Student Id` on the
header line first), so no outcome byte (Correct First Attempt, Incorrects, Hints, Corrects, the times and durations)
reaches this process. The raw file is never stored: it was streamed once from Drive through md5sum, wc -c and cut. The
id file lives in a working copy only; this script writes aggregates only (learners and rows per half, the
rows-per-learner distribution per half), to out/reflight-split-structure.json.

What the counts are: raw data rows of the train file per learner, BEFORE any of Gervet's filters (KC-null rows, the
duplicate (learner, item, time) drop and the 10-row filter need columns this record does not read). `learners_ge10_raw`
is an upper bound on the learners the 10-row filter keeps. These counts are structure, never outcomes; they never
re-shape the H worlds already sealed for the bundle pre-flight (reflight_split.py docstring, Amendment 1 m8 (c)).

    python3 reflight_structure.py <ids-file> [--assign-check "<the dict reflight_split.py --assign printed>"]
"""
from __future__ import annotations

import ast
import json
import sys
from collections import Counter
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)
sys.path.insert(0, str(layout.repo(HERE)))
import reflight_split as RS  # noqa: E402
from shared import holdout  # noqa: E402  (the held-out budget, holdout.yaml; PROCESS 39)

OUT = HERE / "out" / "reflight-split-structure.json"
QS = (0, 5, 10, 25, 50, 75, 90, 95, 100)


def main(path: str, assign_check: str | None) -> int:
    holdout.require("kddcup2010-algebra0607")   # a registered corpus; this record reads its learner column only
    per = Counter()
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            x = line.rstrip("\n")
            assert x != RS.HEADER, "header line found: the id file must be made with tail -n +2"
            per[x] += 1
    halves = {"A": [], "B": []}
    for lid, n in per.items():
        halves[RS.half(lid)].append(n)
    rec = {"corpus": "kddcup2010-algebra0607", "file": RS.CORPUS_STEM + ".txt", "split_version": RS.VERSION,
           "read": "header line (names only) and field 2 (Anon Student Id) only; no outcome column",
           "rows_are": "raw data rows of the train file, before Gervet's filters",
           "total": {"learners": len(per), "rows": int(sum(per.values()))}, "halves": {}}
    for h, v in halves.items():
        a = np.array(v)
        rec["halves"][h] = {"reserved_for": RS.RESERVED[h], "learners": int(len(a)), "rows": int(a.sum()),
                            "rows_per_learner_quantiles": {f"p{q}": round(float(np.percentile(a, q)), 1) for q in QS},
                            "rows_per_learner_mean": round(float(a.mean()), 1),
                            "learners_ge10_raw": int((a >= 10).sum())}
    if assign_check:
        got = ast.literal_eval(assign_check)
        for h in ("A", "B"):
            assert got["learners"][h] == rec["halves"][h]["learners"], ("learner count differs from --assign", h)
            assert got["rows"][h] == rec["halves"][h]["rows"], ("row count differs from --assign", h)
        rec["assign_output"] = got
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(rec, indent=1))
    return 0


if __name__ == "__main__":
    if len(sys.argv) not in (2, 4) or (len(sys.argv) == 4 and sys.argv[2] != "--assign-check"):
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[3] if len(sys.argv) == 4 else None))
