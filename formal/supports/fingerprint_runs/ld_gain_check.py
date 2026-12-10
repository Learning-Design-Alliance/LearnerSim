"""README §22 check: LD's gain path, paired. The same learners on two branches of one world make patterns.ld_practice's
6 cued, unaided practice attempts on a maths component, all recall ('cr') on one branch and all recognition ('mc') on
the other; the statistic is the mean gain in theta (cr minus mc), with each setting's constants applied for the call.
Usage: ld_gain_check.py SEED N DAY. Development seeds only."""
import json, sys
from pathlib import Path
seed, n, day = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
M = str(Path(__file__).resolve().parents[3] / "model"); sys.path.insert(0, M)
import numpy as np
import world as W
import patterns as P
W.N_LEARNERS = n
w = W.build(seed)
while w.day < day:
    W.school_day(w)
every = np.arange(n)


def gain(fmt, k):
    b = W.branch(w)
    th0 = b.theta[:, k].copy()
    for _ in range(6):
        W.attempt(b, every, W.MATHS, np.full(n, k), np.full(n, -1), **P._no_help(), cued=np.ones(n, bool), fmt=fmt,
                  log=False)
    return b.theta[:, k] - th0


SET = {"base": "", "flat (RE_C 0, FAIL_LEARN 1)": "RE_C=0.0,FAIL_LEARN=1.0", "RE_C 0": "RE_C=0.0",
       "FAIL_LEARN 1": "FAIL_LEARN=1.0", "no familiarity, no elimination": "FAM_REC=0.0,USE_ELIM=0",
       "flat + no familiarity, no elimination": "RE_C=0.0,FAIL_LEARN=1.0,FAM_REC=0.0,USE_ELIM=0"}
out = {}
for tag, ov in SET.items():
    old = {}
    for pair in filter(None, ov.split(",")):
        name, v = pair.split("=")
        old[name] = getattr(W, name)
        setattr(W, name, type(old[name])(v))
    try:
        for kname, k in (("high", W.comp(W.MATHS, 2)), ("low", W.comp(W.MATHS, 7))):
            d = gain("cr", k) - gain("mc", k)
            out[f"{tag} | {kname}"] = {"mean_gap": float(d.mean()), "max_abs_gap": float(np.abs(d).max())}
    finally:
        for name, v in old.items():
            setattr(W, name, v)
print(json.dumps({"seed": seed, "n": n, "day": day, **out}, indent=1))
