"""
Fix-queue row 28, next step for T-CHUNK-RT (19 Nov 2026): COUNT, on KDD Cup Algebra I 2006-07 half A,
the learners who could answer T-CHUNK-RT. A POSITIVITY COUNT, NOT AN OUTCOME READ. Written and committed alone, before
the corpus is fetched or opened in this session: this docstring is the pre-registration of the count rule.

WHY: on bridge06 T-CHUNK-RT was UNANSWERABLE (diag/out/row28-35/chunk-bridge06.json: 160 learners with >= 10 clean
composite and >= 10 clean single-KC steps, against the rule of 200). ROW28-35-TARGETS.md section 2 names "KDD half A
(spent; same structure, check the count first)" as the next data.

CORPUS (licence: data/data-sources.json, entry kddcup2010-algebra0607, DataShop terms; raw file on the session scratch
only, only the aggregate below is committed): kddcup2010-algebra0607, $KDD_ALGEBRA0607. holdout.yaml: part A (647
learners, 1,071,313 raw rows) spent by the re-flight; part B spent by flight 2. This script reads PART A
ONLY, as instructed, and never counts part B.

THE SPLIT (reflight_split.py rule v1; out/reflight-split-structure.json). Two passes, as reflight_loader.py streams:
  pass 1  `tail -n +2 FILE | cut -f2 | sort -u`: Python sees the distinct learner ids only (no row counts, no other
          field) and keeps those with reflight_split.half(id) == "A".
  pass 2  awk keeps the header and every row whose field 2 is a kept id, then `cut` keeps the fields below, then
          pandas parses. No part B row reaches Python. Asserts: rows parsed == 1,071,313 and learners == 647 (the
          committed split record's part A), and the parsed learner set equals the kept set.
  The header is checked against the 19-column KDD step format first (as reflight_loader does).
Fields parsed: Anon Student Id, Step Duration (sec), Correct First Attempt, Hints, KC(Default).

ONE STRUCTURAL DIFFERENCE FROM BRIDGE06, stated before the run: algebra0607 carries one KC model, KC(Default)
(data-sources.json notes), not KC(SubSkills). The composite rule is applied to KC(Default) unchanged: a step's KC count
is (number of "~~") + 1 when the field is non-empty; steps with no KC are dropped; composite = >= 2 KCs, single =
exactly 1. So "composite" here means multi-KC under the Default model, which is not the SubSkills model bridge06 used.

CLEANING AND THE RULE (row28_data.chunk, the same lines): clean = Correct First Attempt == 1 and Hints == 0; Step
Duration finite and > 0. Per learner, count clean composite and clean single steps. QUALIFIES when >= 10 of each.
The counting is done by row28_data.chunk_rt itself (imported, not copied), called with n_boot = 0 and with the duration
REPLACED BY AN INDICATOR (1.0 where Step Duration is finite and > 0, else NaN). chunk_rt's row mask and per-learner
counts depend only on which durations are finite and positive, so the counts are exactly the bridge06 rule's, and its
medians are of the indicator (1.0 / 1.0): NO RESPONSE-TIME MEDIAN OR RATIO IS COMPUTED. The pooled and per-learner
ratio keys it returns are dropped before writing and never printed.

WHY NO RATIO: row28_data.py's pre-registration fixes T-CHUNK-RT's verdict string for bridge06 only ("T-CHUNK-RT = <x>
[<lo>, <hi>] (bridge06)"). It does not cover half A. Reading the ratio here needs its own registration (David's call).

ALSO REPORTED (structure, not outcome): the multi-KC share (composite / (composite + single)) over all KC-tagged steps
and over clean steps; the duration grain: the share of finite, positive Step Duration values that are not whole
numbers, and their smallest positive fractional part (over all part A rows with a KC, not split by composite).

VERDICT STRINGS (fixed here):
  "T-CHUNK-RT POSITIVITY ON algebra0607 half A: PASS (<n> learners >= 200)"
  "T-CHUNK-RT POSITIVITY ON algebra0607 half A: FAIL (<n> learners < 200): UNANSWERABLE"

    KDD_ALGEBRA0607=... python3 diag/row28_chunk_halfa.py
Output: diag/out/row28-35/chunk-algebra0607-halfA-count.json (beside chunk-bridge06.json).
"""
from __future__ import annotations

import io
import json
import os
import shlex
import subprocess
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
sys.path.insert(0, str(HERE))
import reflight_split as RS  # noqa: E402
from row28_data import chunk_rt, OUT, SCR  # noqa: E402

HEADER = ["Row", "Anon Student Id", "Problem Hierarchy", "Problem Name", "Problem View", "Step Name",
          "Step Start Time", "First Transaction Time", "Correct Transaction Time", "Step End Time",
          "Step Duration (sec)", "Correct Step Duration (sec)", "Error Step Duration (sec)", "Correct First Attempt",
          "Incorrects", "Hints", "Corrects", "KC(Default)", "Opportunity(Default)"]
FIELDS = ["Anon Student Id", "Step Duration (sec)", "Correct First Attempt", "Hints", "KC(Default)"]
A_LEARNERS, A_ROWS = 647, 1_071_313
RULE = 200


def main():
    path = Path(os.environ["KDD_ALGEBRA0607"])
    split = json.loads((WM / "out" / "reflight-split-structure.json").read_text())
    assert split["split_version"] == RS.VERSION == "1"
    assert split["halves"]["A"]["learners"] == A_LEARNERS and split["halves"]["A"]["rows"] == A_ROWS
    head = subprocess.run(["head", "-n", "1", str(path)], capture_output=True, check=True).stdout.decode(
        "utf-8").rstrip("\r\n").split("\t")
    assert head == HEADER, head
    q = shlex.quote(str(path))

    p1 = subprocess.run(f"tail -n +2 {q} | cut -f2 | LC_ALL=C sort -u", shell=True, capture_output=True, check=True)
    kept = sorted(x for x in p1.stdout.decode("utf-8").split("\n") if x and RS.half(x) == "A")
    assert len(kept) == A_LEARNERS, len(kept)
    ids = SCR / "row28" / "halfA-ids.txt"
    ids.parent.mkdir(parents=True, exist_ok=True)
    ids.write_text("".join(x + "\n" for x in kept))

    cols = ",".join(str(head.index(c) + 1) for c in FIELDS)
    cmd = (f"awk -F'\\t' 'NR==FNR{{k[$0]=1;next}} FNR==1 || ($2 in k)' {shlex.quote(str(ids))} {q} "
           f"| cut -f {cols}")
    proc = subprocess.Popen(cmd, shell=True, stdout=subprocess.PIPE)
    d = pd.read_csv(io.TextIOWrapper(proc.stdout, encoding="utf-8"), sep="\t", dtype=str, quoting=3,
                    keep_default_na=False, na_values=[""])
    assert proc.wait() == 0 and list(d.columns) == FIELDS, list(d.columns)
    assert len(d) == A_ROWS, len(d)
    assert set(d["Anon Student Id"].unique()) == set(kept)

    # row28_data.chunk's cleaning, KC(Default) in place of KC(SubSkills)
    kc = d["KC(Default)"]
    nkc = kc.fillna("").str.count("~~") + kc.notna().astype(int)
    d = d[nkc >= 1]
    nkc = nkc[nkc >= 1]
    clean = ((pd.to_numeric(d["Correct First Attempt"], errors="coerce") == 1)
             & (pd.to_numeric(d["Hints"], errors="coerce") == 0)).values
    dur = pd.to_numeric(d["Step Duration (sec)"], errors="coerce").values.astype(float)
    learner = pd.factorize(d["Anon Student Id"])[0]
    comp = (nkc >= 2).values
    pos = np.isfinite(dur) & (dur > 0)
    indicator = np.where(pos, 1.0, np.nan)          # no RT value enters chunk_rt
    r = chunk_rt(learner, indicator, comp, clean, n_boot=0)
    n = r["learners_10_each"]

    m = clean & pos
    lc = pd.DataFrame({"l": learner[m], "c": comp[m]}).groupby("l").c.agg(["sum", "size"])
    n_comp, n_single = lc["sum"], lc["size"] - lc["sum"]
    frac = np.mod(dur[pos], 1.0)
    nonint = frac > 1e-9
    out = {
        "corpus": "kddcup2010-algebra0607", "part": "A", "split": "reflight_split.py rule v1",
        "rows_parsed": A_ROWS, "learners_parsed": A_LEARNERS,
        "kc_model": "KC(Default) (bridge06 used KC(SubSkills))",
        "steps_with_kc": int(len(d)), "composite_steps": int(comp.sum()),
        "multi_kc_share_all": float(comp.mean()),
        "clean_steps": int(r["rows"]), "clean_composite_steps": int(r["composite_rows"]),
        "multi_kc_share_clean": float(r["composite_rows"] / r["rows"]) if r["rows"] else None,
        "learners_with_any_clean": int(len(lc)),
        "learners_10_each": int(n), "rule": RULE,
        "learners_10_composite": int((n_comp >= 10).sum()), "learners_10_single": int((n_single >= 10).sum()),
        "clean_composite_per_learner_quantiles": {f"p{int(p*100)}": float(np.quantile(n_comp, p))
                                                  for p in (.1, .25, .5, .75, .9)},
        "duration_grain": {"finite_positive": int(pos.sum()), "non_integer": int(nonint.sum()),
                           "share_non_integer": float(nonint.mean()) if pos.any() else None,
                           "smallest_fraction": float(frac[nonint].min()) if nonint.any() else None},
        "ratio_computed": False,
        "verdict": (f"T-CHUNK-RT POSITIVITY ON algebra0607 half A: PASS ({n} learners >= {RULE})" if n >= RULE else
                    f"T-CHUNK-RT POSITIVITY ON algebra0607 half A: FAIL ({n} learners < {RULE}): UNANSWERABLE"),
    }
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "chunk-algebra0607-halfA-count.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
