"""
v7p4/v7p5: fit the judgement layer of srl.py to TC1 and J1-J4 on one seed (PREREGISTRATION.md, v7p4, v7p5).

    python3 srl_fit.py --seed 0 --draws 300
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np

import facts as F
import srl as S
import world as W

RANGES = {"S_RET": (0.2, 1.0), "K_O": (0.5, 3.0), "ENC": (0.0, 0.6), "ANCHOR": (0.2, 0.8),
          "BIAS_MU": (0.0, 1.5), "BIAS_SD": (0.2, 1.2), "J_SD": (0.3, 1.2)}
# statistic: (target, tolerance)
TARGETS = {"TC1_c_given_c": (0.71, 0.05), "TC1_c_given_e": (0.09, 0.05),
           "J1_gamma_imm": (0.38, 0.08), "J1_gamma_del": (0.85, 0.08),
           "J2_over_c1": (0.08, 0.04), "J2_over_c2": (-0.10, 0.04),
           "J3_bottom": (61, 4), "J3_top": (73, 4), "J3_mean": (66, 4), "J4_beta": (0.0, 0.08)}


def loss(out):
    out = dict(out, J3_bottom=out["J3_by_quartile"][0][1], J3_top=out["J3_by_quartile"][3][1])
    return float(sum(((out[k] - t) / tol) ** 2 for k, (t, tol) in TARGETS.items())), out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--draws", type=int, default=300)
    args = ap.parse_args()
    w = W.build(args.seed)
    ability = F.learners(w)
    rng = np.random.default_rng(9300)
    rows = []
    for k in range(args.draws):
        p = {name: float(rng.uniform(lo, hi)) for name, (lo, hi) in RANGES.items()}
        S.set_params(p)
        L, out = loss(S.judgement_stats(ability, w, args.seed))
        rows.append({"loss": L, "params": p, "stats": {t: out[t] for t in TARGETS}})
        if k % 25 == 0:
            best = min(rows, key=lambda r: r["loss"])
            print(k, round(best["loss"], 2), {a: round(b, 3) for a, b in best["stats"].items()}, flush=True)
    rows.sort(key=lambda r: r["loss"])
    Path(__file__).with_name("out").joinpath("srl-fit-v7p5.json").write_text(json.dumps(
        {"seed": args.seed, "draws": args.draws, "best": rows[0]["params"], "best_loss": rows[0]["loss"],
         "best_stats": rows[0]["stats"], "top10": rows[:10]}, indent=1))
    print("best", rows[0])


if __name__ == "__main__":
    main()
