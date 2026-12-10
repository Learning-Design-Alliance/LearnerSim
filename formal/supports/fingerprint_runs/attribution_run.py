"""README §25 run: AT1_d and AT2_r (patterns.v6b_end's formulas) after one school year of the real code.
Usage: attribution_run.py SPEC SEED [N] OUTDIR. SPEC names a set of constants (SPECS below), set through OVERRIDE before
world is imported. Writes OUTDIR/<SPEC>-<SEED>.json (skipped when present). Development seeds only; reads no band.
AT1_d is held out: its value goes only to OUTDIR (keep it outside the repository); `summary` prints, for it, only
whether the seed mean is more than three seed SEs from 0.

    python3 attribution_run.py SPEC SEED N OUTDIR
    python3 attribution_run.py summary OUTDIR
"""
import json
import os
import sys
from pathlib import Path

SPECS = {
    "base": "",
    # AT1: the outcome, confidence and success-chance terms off (the literal 0.5 success bias stays)
    "at1_three": "STAB_W=0.0,SSB=0.0,TASK_W=0.0",
    # AT2: every term shared between domains off (failures carry no success bias)
    "at2_shared": "STAB_W=0.0,TASK_W=0.0,MS_W=0.0,CLIM_W=0.0,STYLE_GEN=0.0",
}


def summary(outdir):
    import numpy as np
    rows = [json.loads(p.read_text()) for p in sorted(Path(outdir).glob("*.json"))]
    for spec in SPECS:
        r = [x for x in rows if x["spec"] == spec]
        if not r:
            continue
        a2 = np.array([x["AT2_r"] for x in r])
        a1 = np.array([x["AT1_d"] for x in r])
        se = lambda v: v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else float("nan")
        print(f"{spec}: seeds {len(r)}; AT2_r {a2.mean():+.3f} (seed SE {se(a2):.3f}); "
              f"AT1_d more than 3 SE from 0: {bool(abs(a1.mean()) > 3 * se(a1))}")


if sys.argv[1] == "summary":
    summary(sys.argv[2])
    sys.exit(0)
spec, seed, n, outdir = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), Path(sys.argv[4])
out = outdir / f"{spec}-{seed}.json"
if out.exists():
    sys.exit(0)
if SPECS[spec]:
    os.environ["OVERRIDE"] = SPECS[spec]
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "model"))
import numpy as np
import world as W

W.N_LEARNERS = n
w = W.build(seed)
while w.day < W.SCHOOL_DAYS:
    W.school_day(w)
c = w.attr_counts
weight = np.array([2.0, 1.0, 0.5])
comp = lambda o: (c[:, W.MATHS, o] * weight).sum(1) / np.maximum(c[:, W.MATHS, o].sum(1), 1)
ok = (c[:, W.MATHS, 0].sum(1) > 5) & (c[:, W.MATHS, 1].sum(1) > 5)
s_, f_ = comp(1)[ok], comp(0)[ok]
ab_share = lambda d: c[:, d, 0, 0] / np.maximum(c[:, d, 0].sum(1), 1)
res = {"spec": spec, "seed": seed, "n": n,
       "AT1_d": float((s_.mean() - f_.mean()) / np.sqrt((s_.var(ddof=1) + f_.var(ddof=1)) / 2)),
       "AT2_r": float(np.corrcoef(ab_share(W.MATHS), ab_share(W.VERBAL))[0, 1])}
outdir.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(res))
