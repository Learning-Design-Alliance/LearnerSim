"""Rule 8 for M1F with SP_G2 calibrated (memory.md section 13): r5, M1F on, KC_HALF as built, SP_G2 swept; reads the
median half-life of practised maths components at the summer (calibration target ~198 days, H2 3.2) and SU5 on the
expected score. Spent seeds, N 500.

    python3 traces/m1_spg2_grid.py <seed> [SP_G2 ...]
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
    gs = [float(x) for x in sys.argv[2:]] or [0.1, 0.2, 0.35, 0.5]
    keep = W.SP_G2
    out = {}
    for g in gs:
        W.SP_G2 = g
        out[str(g)] = G.run(seed, (1, 0), 0.0)
        print(seed, g, {k: round(v, 3) for k, v in out[str(g)].items()}, flush=True)
    W.SP_G2 = keep
    (HERE / "traces" / f"m1_spg2_grid_seed{seed}.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main()
