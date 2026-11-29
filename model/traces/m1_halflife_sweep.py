"""Which effective half-life does SU5 need? r5 stack, M1F on, success growth off (SP_G2 0), so every component keeps its
starting half-life KC_HALF; KC_HALF swept. Expected-score statistics as traces/m1s_grid.py. Feasibility only, spent
seeds, N 500. Reads: does SU5_true_r reach -.65 to -.20 at any half-life, and at what half-life against the sources'
6.5 months (~198 calendar days, H2 3.2)?

    python3 traces/m1_halflife_sweep.py <seed> [KC_HALF ...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE / "traces"))
import world as W  # noqa: E402
import m1s_grid as G  # noqa: E402


def main():
    seed = int(sys.argv[1])
    halves = [float(x) for x in sys.argv[2:]] or [20.0, 50.0, 100.0, 198.0]
    sp_g2, kc = W.SP_G2, W.KC_HALF
    out = {}
    for h in halves:
        W.SP_G2, W.KC_HALF = 0.0, h
        out[str(h)] = G.run(seed, (1, 0), 0.0)
        print(seed, h, {k: round(v, 3) for k, v in out[str(h)].items()}, flush=True)
    W.SP_G2, W.KC_HALF = sp_g2, kc
    (HERE / "traces" / f"m1_halflife_sweep_seed{seed}.json").write_text(__import__("json").dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
