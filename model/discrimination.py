"""
Discrimination audit (PROCESS strategy note "Discriminating targets over more mechanisms"; David, 2026-11-02: shift
effort to patterns that discriminate mechanisms). Exploration on spent seeds; no counted statistic, no new run.

DIAGNOSTICITY.md counts pass-rate flips under the ablations. That is coarse: a statistic can move far without its
pattern flipping, and a flip does not say WHICH mechanism did it. Here, per statistic and per ablation (consolidate.ABLATIONS,
seeds 0-1, current base): the paired mean shift (ablation - base, same seeds) in units of the base's between-seed SD
(seeds 0-4). |z| >= 3 counts as "moved" (the paired mean of two seeds has an SE of about one base SD when seeds are
independent, so 3 is about 3 SE; pairing usually makes it tighter).

Outputs (out/DISCRIMINATION.md):
1. per mechanism: how many statistics it moves, how many of them carry a sourced band (targets.bands), and its
   fingerprint: statistics moved by it and at most one other mechanism;
2. the separation matrix: pairs of mechanisms that NO banded statistic separates (moved by one and not the other):
   the current targets cannot tell those mechanisms apart, however many patterns pass;
3. candidate discriminating targets: specific statistics (moved by 1-2 mechanisms) with no band yet, ranked by shift
   size: where a sourced target would buy the most identification.
"""
from __future__ import annotations

import json
import math
import os
from itertools import combinations
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

import consolidate as C
import targets as T

OUT = Path(__file__).with_name("out")
BASE_SEEDS, ABL_SEEDS = [0, 1, 2, 3, 4], list(C.ABLATION_SEEDS)
Z = 3.0
SPECIFIC = 2  # moved by at most this many mechanisms


def stats(tag, s):
    return json.loads(C.out_path(tag, s).read_text())["stats"]


def scalar(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def main():
    base = {s: stats("base", s) for s in BASE_SEEDS}
    keys = sorted(k for k in base[0] if all(scalar(base[s].get(k)) for s in BASE_SEEDS))
    sd = {k: float(np.std([base[s][k] for s in BASE_SEEDS], ddof=1)) for k in keys}
    keys = [k for k in keys if sd[k] > 0]
    mechs = [m for m in C.ABLATIONS if m != "base" and all(C.out_path(m, s).exists() for s in ABL_SEEDS)]
    z = {}
    for m in mechs:
        a = {s: stats(m, s) for s in ABL_SEEDS}
        for k in keys:
            if all(scalar(a[s].get(k)) for s in ABL_SEEDS):
                z[(m, k)] = float(np.mean([a[s][k] - base[s][k] for s in ABL_SEEDS])) / sd[k]
    bands = T.bands()
    banded = {k for k in keys if k in bands}
    moved = {m: {k for k in keys if abs(z.get((m, k), 0)) >= Z} for m in mechs}
    by = {k: [m for m in mechs if k in moved[m]] for k in keys}
    L = ["# Discrimination audit (exploration; ablations on seeds 0-1 against the base on 0-4, current base)", "",
         f"{len(keys)} scalar statistics with seed variance; {len(banded)} carry a sourced band; {len(mechs)} ablations. "
         f"Moved: |paired shift| >= {Z:g} base SDs. Specific: moved by at most {SPECIFIC} ablations.", "",
         "## 1. What each mechanism moves", "",
         "| Ablation | Statistics moved | Of them banded | Banded fingerprint (moved by it and ≤ 1 other) | Unbanded fingerprint, largest |",
         "|---|---|---|---|---|"]
    for m in sorted(mechs, key=lambda m: -len(moved[m])):
        fp = sorted((k for k in moved[m] if len(by[k]) <= SPECIFIC), key=lambda k: -abs(z[(m, k)]))
        fb = [f"{k} {z[(m, k)]:+.0f}" for k in fp if k in banded]
        fu = [f"{k} {z[(m, k)]:+.0f}" for k in fp if k not in banded][:5]
        L.append(f"| {m} | {len(moved[m])} | {len(moved[m] & banded)} | {', '.join(fb) or '—'} | {', '.join(fu) or '—'} |")
    # 2. separation by banded statistics
    unsep = []
    for a, b in combinations(mechs, 2):
        sep = [k for k in banded if (k in moved[a]) != (k in moved[b])
               or (k in moved[a] and k in moved[b] and np.sign(z[(a, k)]) != np.sign(z[(b, k)]))]
        if not sep:
            unsep.append((a, b))
    silent = [m for m in mechs if not (moved[m] & banded)]
    L += ["", "## 2. Mechanisms the banded statistics cannot tell apart", "",
          f"Ablations that move **no** banded statistic (the targets cannot see them at all): {', '.join(silent) or 'none'}.", "",
          f"Pairs no banded statistic separates (neither moved-by-one-only nor opposite signs): {len(unsep)} of "
          f"{len(mechs) * (len(mechs) - 1) // 2}: " + ("; ".join(f"{a} / {b}" for a, b in unsep) or "none") + "."]
    # 3. candidate discriminating targets
    cand = sorted(((k, by[k]) for k in keys if k not in banded and 1 <= len(by[k]) <= SPECIFIC),
                  key=lambda kb: -max(abs(z[(m, kb[0])]) for m in kb[1]))
    L += ["", "## 3. Candidate discriminating targets (specific, no band yet; a sourced band here identifies a mechanism)", "",
          "| Statistic | Moved by (shift in base SDs) | Base mean |", "|---|---|---|"]
    for k, ms in cand[:40]:
        L.append(f"| {k} | {', '.join(f'{m} {z[(m, k)]:+.1f}' for m in ms)} | {np.mean([base[s][k] for s in BASE_SEEDS]):+.3f} |")
    banded_specific = sorted(k for k in banded if 1 <= len(by[k]) <= SPECIFIC)
    banded_none = sorted(k for k in banded if not by[k])
    banded_many = sorted(k for k in banded if len(by[k]) > SPECIFIC)
    L += ["", "## 4. The banded statistics by specificity", "",
          f"- Specific (1–{SPECIFIC} mechanisms; these identify): {len(banded_specific)}: " +
          ", ".join(f"{k} ({'/'.join(by[k])})" for k in banded_specific),
          f"- Moved by many (> {SPECIFIC}; general health, weak identification): {len(banded_many)}",
          f"- Moved by none (no ablation reaches them: insensitive to the mechanisms tested): {len(banded_none)}: "
          + ", ".join(banded_none)]
    # 5. bands that judge between the base and an ablation (pooled means on opposite sides of the band)
    import score as SC
    inb = lambda k, x: bands[k][0] <= x <= bands[k][1]
    L += ["", "## 5. Where a sourced band judges a mechanism (the strong test)", "",
          "Base mean (seeds 0-4) and ablation mean (seeds 0-1) on opposite sides of the band, and moved (|z| >= 3). "
          "**needed**: base in band, ablation out (the source says the mechanism is needed); **opposed**: base out, "
          "ablation in (the source prefers the world without it). Pattern credit from score.py.", "",
          "| Ablation | needed (credited pattern) | needed (not credited / failing / excluded) | opposed |", "|---|---|---|---|"]
    judged = {}
    b5 = SC.load("base", BASE_SEEDS)
    dashed = {p.replace("-", ""): p for p in b5[0][1]}
    credited_set = {p for p in SC.carried(b5, BASE_SEEDS) if p not in SC.NOT_CREDITED}
    L.insert(L.index("| Ablation | needed (credited pattern) | needed (not credited / failing / excluded) | opposed |"),
             f"Credited carried patterns: {', '.join(sorted(credited_set))}.\n")
    for m in mechs:
        a = {s: stats(m, s) for s in ABL_SEEDS}
        need_c, need_o, opp = [], [], []
        for k in sorted(banded & moved[m]):
            bm, am = np.mean([base[s][k] for s in BASE_SEEDS]), np.mean([a[s][k] for s in ABL_SEEDS])
            pid = SC._pid(k)
            credited = dashed.get(pid) in credited_set
            if inb(k, bm) and not inb(k, am):
                (need_c if credited else need_o).append(f"{k} {z[(m, k)]:+.0f}")
            elif not inb(k, bm) and inb(k, am):
                opp.append(f"{k} {z[(m, k)]:+.0f}")
        judged[m] = (need_c, need_o, opp)
        L.append(f"| {m} | {', '.join(need_c) or '—'} | {', '.join(need_o) or '—'} | {', '.join(opp) or '—'} |")
    none = [m for m, (a_, b_, c_) in judged.items() if not a_ and not c_]
    L += ["", f"Ablations no credited band judges either way (the evidence neither needs nor opposes them): "
          f"{', '.join(none) or 'none'}."]
    (OUT / "DISCRIMINATION.md").write_text("\n".join(L) + "\n")
    json.dump({"z": {f"{m}|{k}": v for (m, k), v in z.items()}, "moved": {m: sorted(v) for m, v in moved.items()}},
              open(OUT / "discrimination.json", "w"))
    print("\n".join(L[:4] + L[L.index("## 2. Mechanisms the banded statistics cannot tell apart"):][:5]))


if __name__ == "__main__":
    main()
