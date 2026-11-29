"""
Row 429a: re-read the deranged REL-against-REL control of rows 417, 425 and 426 with a derangement that can fail.

WHY. An independent code review (26 Nov) found that the control these rows used cannot fail. It paired each seed with
the next seed in its own set (S8, C8, A15), cyclically, so over any of those sets the mean paired difference
REL[s] - REL[pair[s]] telescopes to exactly zero; the committed reports show D = 0 or about 1e-18. Their "no candidate"
floors were therefore empty. This re-reads those floors from the kept per-seed records; nothing is re-run.

THE DERANGEMENT (fixed here). pair[ALL[i]] = ALL[(i + k) % 31] over the full ordered list of the 31 spent seeds
(0-31 less 12), for k in 5, 10, 15, 20 and 25: five derangements. No search or confirmation set (S8, C8, S16, A15) maps
onto itself under any k, so their mean differences do not telescope. The full 31-seed set does map onto itself, so the
31-seed statistics (FR31's SE apart) still telescope to zero under any derangement of these seeds: the CANDIDATE31
part of the rule cannot be tested by a REL-against-REL control on the same seeds, and this is reported as a limitation,
not a pass.

WHAT IS READ, per row and per k, with each row's own rule unchanged:
  row 417: row417_e7_31.advice(REL, REL, pair) - E1, E2, E3, E6, E8, E9 on S8 then C8; E7 on S16 then A15.
  row 425: row425_split_half.advice(REL, REL, pair) - every comparison on S16 then A15.
  row 426: row426_e7_variance.e7_rule(REL, REL, pair) at N 1600 - E7 on S16 then A15.
  A candidate is counted only from the parts that can fail (the S8/S16 searches and the C8/A15 confirmations), not
  from CANDIDATE31.

VERDICT (fixed here). Per row: "ROW 429A <row>: CONTROL PASSES (no candidate on any of 5 derangements)" when no
comparison reads a search-set candidate under any k; otherwise "ROW 429A <row>: CONTROL FAILS (<k: comparisons>)",
and that row's floor is read as failed: its verdicts become NOT READ until a new control passes. Beside, per row:
every comparison's D and z on S16 or S8 at each k (the null's spread), and the plain statement that CANDIDATE31 is not
testable this way.

Records: row 417's (and row 425's, which are row 417's) under LDA_SCRATCH_DIR/row417; row 426's under
LDA_SCRATCH_DIR/row426. Spent seeds only; no held-out target, no corpus. Output: diag/out/row429a/report.json.

    LDA_SCRATCH_DIR=<dir holding row417/> python3 diag/row429a_control_reread.py 417
    LDA_SCRATCH_DIR=<dir holding row426/> python3 diag/row429a_control_reread.py 426
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
OUT = HERE / "out" / "row429a"
KS = (5, 10, 15, 20, 25)


def shift(all_seeds, k):
    a = list(all_seeds)
    return {a[i]: a[(i + k) % len(a)] for i in range(len(a))}


def part_417_425() -> dict:
    import row417_e7_31 as R417
    import row425_split_half as R425
    L = R417.lab()
    rel = R417._by_seed(R417._load(L, "REL", R417.ALL))
    assert sorted(rel) == sorted(R417.ALL), "row 417's REL records are incomplete"
    out = {}
    for name, fn in (("417", R417.advice), ("425", R425.advice)):
        per, cands = {}, {}
        for k in KS:
            a = fn(rel, rel, pair=shift(R417.ALL, k))
            per[k] = {c: {"status": v["status"], "search_D": v["search"]["D"], "search_z": v["search"].get("z"),
                          "search_candidate": bool(v["search"]["candidate"])} for c, v in a["comps"].items()}
            hit = [c for c, v in a["comps"].items() if v["search"]["candidate"]]
            if hit:
                cands[k] = hit
        out[name] = {"per_k": per, "candidates": cands}
    return out


def part_426() -> dict:
    import row426_e7_variance as R426
    L = R426.lab()
    rel = R426._load(L, R426.B426, "REL", R426.ALL)
    assert sorted(rel) == sorted(R426.ALL), "row 426's REL records are incomplete"
    per, cands = {}, {}
    for k in KS:
        a = R426.e7_rule(rel, rel, pair=shift(R426.ALL, k))
        per[k] = {"E7": {"status": a["status"], "search_D": a["S16"]["D"], "search_z": a["S16"].get("z"),
                         "search_candidate": bool(a["S16"]["candidate"])}}
        if a["S16"]["candidate"]:
            cands[k] = ["E7"]
    return {"426": {"per_k": per, "candidates": cands}}


def main():
    which = sys.argv[1]
    res = part_417_425() if which == "417" else part_426()
    OUT.mkdir(parents=True, exist_ok=True)
    p = OUT / "report.json"
    old = json.loads(p.read_text()) if p.exists() else {}
    old.update(res)
    lines = []
    for row in ("417", "425", "426"):
        if row not in old:
            continue
        c = old[row]["candidates"]
        lines.append(f"ROW 429A {row}: CONTROL PASSES (no candidate on any of 5 derangements)" if not c else
                     f"ROW 429A {row}: CONTROL FAILS ({'; '.join(f'k {k}: ' + ', '.join(v) for k, v in c.items())})")
    lines.append("ROW 429A: CANDIDATE31 IS NOT TESTABLE BY A REL-AGAINST-REL CONTROL ON THE SAME 31 SEEDS")
    old["verdicts"] = lines
    p.write_text(json.dumps(old, indent=1, default=float, sort_keys=True) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
