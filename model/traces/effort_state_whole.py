"""The whole model on the effort-persistence target. Rule and prior: traces/effort_state_rig.md, section "The
whole model on the effort-persistence target", written before any run.

    OVERRIDE=<f1occ model switches>[,STATE_HL_SHORT=x] python3 traces/effort_state_whole.py --record <seed> <name>
        -> $SCRATCH-free: traces/effort_state_rig/whole-<name>-seed<seed>.npy (learners x school days; ignored by git)
    python3 traces/effort_state_whole.py --hashcheck      # recording leaves the live run unchanged (N 200, 60 days)
    python3 traces/effort_state_whole.py --read <name>... # read each condition with the estimator -> whole.json

Recording reads world.py's effort() on a view of the live world whose stream returns zeros (no draw, no write).
Reads the effort-persistence structure and cleaning mask as rig 1 did; no real response time enters a reading.
"""
from __future__ import annotations

import hashlib
import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path[:0] = [str(WM), str(HERE)]
OUT = HERE / "effort_state_rig"
DAYS = 270  # >= the assist2012 weekday span (checked in --read)


class ZeroRNG:
    def normal(self, loc=0.0, scale=1.0, size=None):
        return np.zeros(size) + loc

    def __getattr__(self, name):
        raise AttributeError(f"effort() asked the stream for {name}: the recorder only zeroes normal()")


def _hash(w):
    h = hashlib.sha256()
    for a in ("theta", "state", "engage", "value", "helpless", "goal_state"):
        h.update(np.ascontiguousarray(getattr(w, a)).tobytes())
    h.update(repr(w.rng.bit_generator.state).encode())
    return h.hexdigest()


def run(seed, days, record=True):
    import world as W
    import windtunnel_block as WB
    w = W.build(seed)
    idx = np.arange(W.N_LEARNERS)
    rec = np.empty((W.N_LEARNERS, days)) if record else None
    for t in range(days):
        if record:
            rec[:, t] = W.effort(WB.Shim(w, {}, ZeroRNG()), idx, W.MATHS)
        W.school_day(w)
    return rec, _hash(w)


def hashcheck():
    os.environ["OVERRIDE"] = ",".join(filter(None, [os.environ.get("OVERRIDE", ""), "N_LEARNERS=200"]))
    _, a = run(0, 60, record=True)
    _, b = run(0, 60, record=False)
    print("recording leaves the run unchanged:", a == b)
    return a == b


def record(seed, name):
    rec, _ = run(seed, DAYS)
    OUT.mkdir(exist_ok=True)
    np.save(OUT / f"whole-{name}-seed{seed}.npy", rec)
    print("saved", rec.shape)


def read(names, model_seeds=(0, 1)):
    import effort_state_rig as R
    ep = R.ep
    s, _, _, _ = ep.real_setup()
    assert R.check_plant(s)
    out = json.loads((OUT / "whole.json").read_text()) if (OUT / "whole.json").exists() else {}
    for name in names:
        mats = [np.load(OUT / f"whole-{name}-seed{m}.npy") for m in model_seeds]
        res = {}
        for label, use in (("pooled", list(range(len(mats)))), *[(f"model_seed{m}", [i]) for i, m in enumerate(model_seeds)]):
            X = np.vstack([mats[i] for i in use])  # slots x days
            n_slots = X.shape[0]

            def dc(ud, rng, X=X, n_slots=n_slots):
                users = ud.u.to_numpy()
                wd = R.weekday_index(ud.d.to_numpy())
                t = wd - wd.min()
                assert t.max() < X.shape[1], "model run shorter than the calendar"
                uu, uk = np.unique(users, return_inverse=True)
                slot = (pd.util.hash_array(uu.astype(np.int64), hash_key="0123456789abcdef").astype(np.uint64) * np.uint64(7311)
                        % np.uint64(n_slots)).astype(np.int64)
                Y = X[:, : t.max() + 1]
                Yc = Y - Y.mean(1, keepdims=True)
                scale = np.sqrt(ep.DAYVAR / Yc.var())
                return Yc[slot[uk], t] * scale
            per = [R_read(s, dc, sd, ep) for sd in R.SEEDS] if label == "pooled" else [R_read(s, dc, sd, ep, nb=0) for sd in list(R.SEEDS)[:3]]
            agg = {k: float(np.mean([p[k] for p in per])) for k in per[0]}
            agg["lag1_seed_sd"] = float(np.std([p["lag1"] for p in per], ddof=1))
            agg["verdict"] = "CONSISTENT" if agg["lag1"] <= R.BAND[1] else "ABOVE"
            res[label] = agg
            print(name, label, round(agg["lag1"], 3), agg["verdict"], flush=True)
        out[name] = res
    (OUT / "whole.json").write_text(json.dumps(out, indent=1) + "\n")


def R_read(s, dc, seed, ep, nb=200):
    import effort_state_rig as R
    y = R.plant(s, dc, R.Q, seed)
    r, ok = ep.residualise(y, s)
    ps, P = ep.pair_sets(s), s["pairs"]
    di, dj = s["cell_day"][P["i"]], s["cell_day"][P["j"]]
    wk = (((di + 3) % 7) < 5) & (((dj + 3) % 7) < 5)
    si = s["cell_setting"][P["i"]]
    sets = {"lag1": ps["lag1"], "lag21": ps["lag21"], "lag1_school": ps["lag1"] & (si == 0), "lag1_home": ps["lag1"] & (si == 1),
            "lag1_weekday_pairs": ps["lag1"] & wk}
    return {k: ep.read_P(r, ok, s, sets=(m,), nb=0)["custom"]["P_c"] for k, m in sets.items()}


if __name__ == "__main__":
    a = sys.argv[1]
    if a == "--hashcheck":
        hashcheck()
    elif a == "--record":
        record(int(sys.argv[2]), sys.argv[3])
    elif a == "--read":
        read(sys.argv[2:])
