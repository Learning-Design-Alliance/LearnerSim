"""
Is a smaller world a usable wind tunnel? Compares every scalar statistic of patterns.py at N = 500 learners
against the full N = 1,500 runs, over five conditions (base on seeds 0-4; four ablations that moved
things, seeds 0-1). A statistic is safe for screening if the small world orders the conditions as the
full one does (r of condition means >= .8) and every ablation's effect keeps its sign where the full
world's effect exceeds its seed noise. Writes out/WINDTUNNEL.md.

    python3 windtunnel.py
"""
from __future__ import annotations

import json
import os
from pathlib import Path

import numpy as np

import consolidate as C

OUT = Path(__file__).with_name("out")
SFX = os.environ.get("WT_SFX", "")  # a re-validation on a later base: small tags wt500{SFX}-*, report WINDTUNNEL{SFX}.md
COND = {"base": C.BASE_SEEDS, "space_v7f": [0, 1], "space_off": [0, 1], "no_attribution": [0, 1], "no_coupling": [0, 1]}


def stats(tag, seeds):
    rows = []
    for s in seeds:
        p = OUT / f"patterns-v7k-ee-{tag}-seed{s}.json"
        if p.exists():
            d = json.loads(p.read_text())
            st = d.get("stats", d)
            rows.append({k: float(v) for k, v in st.items() if isinstance(v, (int, float)) and np.isfinite(v)})
    return rows


def main():
    full = {c: stats(c, s) for c, s in COND.items()}
    small = {c: stats(f"wt500{SFX}-{c}", s) for c, s in COND.items()}
    keys = sorted(set.intersection(*[set(r) for c in COND for r in full[c] + small[c]]))
    safe, unsafe, lines = [], [], []
    for k in keys:
        fm = np.array([np.mean([r[k] for r in full[c]]) for c in COND])
        sm = np.array([np.mean([r[k] for r in small[c]]) for c in COND])
        fsd = np.std([r[k] for r in full["base"]], ddof=1)
        ssd = np.std([r[k] for r in small["base"]], ddof=1)
        r = float(np.corrcoef(fm, sm)[0, 1]) if fm.std() > 0 and sm.std() > 0 else float("nan")
        signs = all(np.sign(sm[j] - sm[0]) == np.sign(fm[j] - fm[0]) for j in range(1, len(COND)) if abs(fm[j] - fm[0]) > 2 * fsd)
        ok = np.isfinite(r) and r >= 0.8 and signs
        (safe if ok else unsafe).append(k)
        lines.append(f"| {k} | {r:+.2f} | {ssd / fsd if fsd > 0 else float('nan'):.1f} | {'yes' if signs else 'no'} | {'**safe**' if ok else ''} |")
    text = ["# Wind tunnel: N = 500 against N = 1,500", "",
            f"{len(safe)} of {len(keys)} statistics are safe for screening (r of condition means ≥ .8 and every clear "
            "ablation effect keeps its sign). Seed-noise ratio: between-seed SD at N = 500 ÷ at N = 1,500 (base).", "",
            "| Statistic | r of condition means | Noise ratio | Signs kept | |", "|---|---|---|---|---|"] + lines
    (OUT / f"WINDTUNNEL{SFX}.md").write_text("\n".join(text) + "\n")
    print("\n".join(text[:3]))
    print("safe:", ", ".join(safe))


if __name__ == "__main__":
    main()
