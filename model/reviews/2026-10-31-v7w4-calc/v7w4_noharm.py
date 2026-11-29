"""v7w4 review: the 19 carried patterns on seeds 0-4, base vs the v7w3 setting (sandbox reruns of patterns.py).
For every banded statistic: base mean and SD over seeds, distance to the nearer edge in base SDs (edge-sitting if < 1),
paired shift toward that edge in base SDs, and pass counts. Order checks are reported as margins.
P13 is shown under the old (.03-.20) and corrected (.05-.35) bands."""
import json
from pathlib import Path
import numpy as np
import consolidate as C  # noqa: run with PYTHONPATH=code

D = Path(__file__).with_name("code") / "out"
SEEDS = [0, 1, 2, 3, 4]
load = lambda tag, s: json.loads((D / f"patterns-v7k-ee{('-' + tag) if tag else ''}-seed{s}.json").read_text())
base = [load("", s) for s in SEEDS]
cand = [load("sc", s) for s in SEEDS]
BANDED = {"AT3": ["AT3_quit", "AT3_beta"], "AT4": ["AT4_r"], "KP-g": ["KPg_gap"], "LA": ["LA_diff", "LA_r"], "LF": ["LF_rt"],
          "M3": ["M3_pairs", "M3_wrong_hub", "M3_right_hub"], "N1": ["N1_low", "N1_high"], "N2": ["N2_overall", "N2_bottom"],
          "P13": ["P13_summer_loss"], "P3": ["P3_d10"], "P6": ["P6_support"], "S1": ["S1_harvesters"], "TG": ["TG_routine", "TG_ratio"],
          "TK": ["TK_trap"]}
ORDER = {"B2r": [("B2r_teacher", "B2r_peer")], "EE3": [("EE3_correct", "EE3_popular"), ("EE3_popular", "EE3_other")],
         "IL3": [("IL3_high", "IL3_low")], "PS4": [("PS4_other", "PS4_helpless")], "N2": [("N2_overall", "N2_top")],
         "TK": [("TK_trap", "TK_other")]}
bands = base[0]["bands"]
bands_new = dict(bands) | {"P13_summer_loss": [0.05, 0.35]}
pc = lambda runs, pid: sum(C.latest(C.checks_of(r))[pid][1] for r in runs)
print(f"{'ID':5s} {'stat':18s} {'band':>16s} {'base mean':>9s} {'base sd':>8s} {'edge dist/sd':>12s} {'shift/sd':>9s} {'cand mean':>9s}  pass b/c (stat)")
for pid in sorted(set(BANDED) | set(ORDER)):
    for k in BANDED.get(pid, []):
        for bb, lab in ((bands, ""), (bands_new, " (new band)")) if k == "P13_summer_loss" else ((bands, ""),):
            lo, hi = bb[k]
            b = np.array([r["stats"][k] for r in base]); c = np.array([r["stats"][k] for r in cand])
            m, s = b.mean(), b.std(ddof=1)
            dlo, dhi = (m - lo) / s, (hi - m) / s
            edge, dist = ("lo", dlo) if dlo < dhi else ("hi", dhi)
            shift = (c - b).mean() / s * (1 if edge == "hi" else -1)  # positive = toward the nearer edge
            pb = int(((b >= lo) & (b <= hi)).sum()); pcand = int(((c >= lo) & (c <= hi)).sum())
            print(f"{pid:5s} {k + lab:18s} {lo:7.3g}..{hi:<7.3g} {m:9.3f} {s:8.4f} {dist:12.2f} {shift:9.2f} {c.mean():9.3f}  {pb}/{pcand}"
                  f"{'  EDGE-SITTING' if dist < 1 else ''}{'  >2 SD toward edge' if shift > 2 else ''}")
    for a, z in ORDER.get(pid, []):
        b = np.array([r["stats"][a] - r["stats"][z] for r in base]); c = np.array([r["stats"][a] - r["stats"][z] for r in cand])
        s = b.std(ddof=1)
        print(f"{pid:5s} {a + '-' + z:30s} margin base {b.mean():.3f} (sd {s:.3f}, {b.mean() / s:.1f} sd from 0) cand {c.mean():.3f} shift {(c - b).mean() / s:+.2f} sd")
    print(f"{pid:5s} check passes base {pc(base, pid)} cand {pc(cand, pid)}")
print("\nper-seed LA_diff base", np.round([r["stats"]["LA_diff"] for r in base], 3), "cand", np.round([r["stats"]["LA_diff"] for r in cand], 3))
print("per-seed LA_r    base", np.round([r["stats"]["LA_r"] for r in base], 3), "cand", np.round([r["stats"]["LA_r"] for r in cand], 3))
print("per-seed P13     base", np.round([r["stats"]["P13_summer_loss"] for r in base], 3), "cand", np.round([r["stats"]["P13_summer_loss"] for r in cand], 3))
