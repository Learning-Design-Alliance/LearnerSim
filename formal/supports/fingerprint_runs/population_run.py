"""README §25 run: DV1_r_maths_verbal and V8F_TE1_r_effort_score after one school year of the real code.
Usage: population_run.py SPEC SEED N OUTDIR; population_run.py summary OUTDIR. SPEC names a set of constants (SPECS
below), set through OVERRIDE before world is imported. Writes OUTDIR/<SPEC>-<SEED>.json (skipped when present).
Development seeds only; reads no band; neither target is held out.

DV1 here is read on the latent self-concepts (w.beta) at the end of the school year; the registered readout adds
independent noise per domain (patterns: observed at reliability .80), which scales the correlation and cannot move it
off or onto 0. V8F_TE1 is patterns.v8f_stats's formula (readout of the motive, stream seed + 7793) against the
end-of-year maths test, as patterns.main computes it.
"""
import json
import os
import sys
from pathlib import Path

SPECS = {
    "base": "",
    # DV1: self-concept's far comparison off; the shared learner factor of the ceilings and the coupling off; both
    "A0": "V8E2_A=0.0",
    "gen0": "CEIL_B=0.0,CEIL_H=0.0,C_COUPLING=0.05",
    "A0_gen0": "V8E2_A=0.0,CEIL_B=0.0,CEIL_H=0.0,C_COUPLING=0.05",
    # V8F_TE1: the test-importance trait off (its test effort and its part of the motive); then value's routes too
    "bi0": "V8F_BI=0.0",
    "bi0_val0": "V8F_BI=0.0,V8F_AV=0.0,V8F_CA=0.0,AB_BETA=0.0",
}


def summary(outdir):
    import numpy as np
    rows = [json.loads(p.read_text()) for p in sorted(Path(outdir).glob("*.json"))]
    for spec in SPECS:
        r = [x for x in rows if x["spec"] == spec]
        if not r:
            continue
        line = [f"{spec}: seeds {len(r)}"]
        for k in ("DV1_lat", "V8F_TE1"):
            v = np.array([x[k] for x in r])
            se = v.std(ddof=1) / np.sqrt(len(v)) if len(v) > 1 else float("nan")
            line.append(f"{k} {v.mean():+.3f} (seed SE {se:.3f})")
        print("; ".join(line))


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
post = W.test_score(W.branch(w), W.MATHS)
M = W.MATHS
zv = (w.value[:, M] - w.value[:, M].mean()) / w.value[:, M].std()
mot = W.V8F_BV * zv + W.V8F_BI * w.f_m if W.V8F else W.V8E2_BV * zv
rng = np.random.default_rng(seed + 7793)
ter = mot + rng.normal(scale=mot.std() * np.sqrt((1 - 0.80) / 0.80), size=len(mot))  # patterns.readout
res = {"spec": spec, "seed": seed, "n": n,
       "DV1_lat": float(np.corrcoef(w.beta[:, M], w.beta[:, W.VERBAL])[0, 1]),
       "V8F_TE1": float(np.corrcoef(ter, post)[0, 1])}
outdir.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(res))
