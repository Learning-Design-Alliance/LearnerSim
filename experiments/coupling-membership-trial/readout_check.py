"""EXPLORATORY, run after the result was read (not in preregistration.md; it changes no verdict). A direct test of the
README's reading that T is negative because answers read the known state from theta / L.

    cd model && OMP_NUM_THREADS=1 python3 ../experiments/coupling-membership-trial/readout_check.py run
    ... readout_check.py table          # one learner: theta fixed, the ceiling raised 10%
    ... readout_check.py job NAME SEED PER_DAY

Each job rebuilds a COUPLED world exactly as trial.py does (same seed, groups, streams and extra practice) up to the
start of school day 135, then sits the two member forms several times on copies of that one state, with the same test
draws, changing only what the answer rule reads:

  as_shipped        nothing changed: trial.py's T (must equal out/runs/COUPLED-s<seed>.json; asserted at full dose)
  no_known_state    USE_KNOWN 0 during the sitting only: answers come from logistic(1.6 log theta - ...) alone
  ceiling_k_tilde   the sitting reads k_tilde for the ceiling, rescaled so the member skills' mean ceiling is unchanged;
                    theta kept. The ceiling then carries nothing of what was practised.

FULL: 8 extra attempts a day (the study's dose), seeds 0-9. QUARTER: 2 a day, on the subject's first two skills, seeds
0-5: the same reads at a quarter of the attempts. Standard errors are between seeds (SD / root of the seeds).
Design and first run: an independent review of this study; this file is that script cleaned, rerun here.
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import trial as X  # noqa: E402

OUT = X.OUT / "exploratory-readout"
SETS = {"FULL": (8, list(range(10))), "QUARTER": (2, list(range(6)))}
READS = ("as_shipped", "no_known_state", "ceiling_k_tilde")


def setup():
    os.environ["OVERRIDE"] = ""
    os.chdir(X.MODEL)
    sys.path.insert(0, str(X.MODEL))
    import numpy as np
    import world as W
    import stats as S
    return np, W, S


def job(name, seed, per_day):
    np, W, S = setup()
    n = X.N
    W.N_LEARNERS = n
    w = W.build(seed)
    g = np.random.default_rng([seed, 5610]).permutation(n) % 2
    own = np.random.default_rng([seed, 5611])
    who = [np.flatnonzero(g == 0), np.flatnonzero(g == 1)]

    def practise(x):
        main, x.rng = x.rng, own
        for idx, d in zip(who, (W.MATHS, W.VERBAL)):
            for q in range(per_day):
                W.attempt(x, idx, d, np.full(len(idx), W.comp(d, q)), np.full(len(idx), -1), log=False)
        x.rng = main

    for _ in range(X.DAY_A):
        W.school_day(w, extra=practise)
    ks = [W.comp(W.SCIENCE, q) for q in (0, 1, 2)]
    kh = [W.comp(W.HISTORY, q) for q in (0, 1, 2)]
    L0 = w.limit()
    Lk = w.k_tilde * (L0[:, ks + kh].mean() / w.k_tilde[:, ks + kh].mean())
    assert abs(Lk[:, ks + kh].mean() - L0[:, ks + kh].mean()) < 1e-9

    def T(L, use_known):
        b = W.branch(w)
        b.rng = np.random.default_rng([seed, 5612, X.DAY_A])
        W.new_sitting(b)
        keep, keep_u = W.World.limit, W.USE_KNOWN
        W.World.limit, W.USE_KNOWN = (lambda self: L), use_known
        try:
            a = W.test_score(b, W.SCIENCE, 60, comps=ks, form=X.FORM + 1)
            h = W.test_score(b, W.HISTORY, 60, comps=kh, form=X.FORM + 2)
        finally:
            W.World.limit, W.USE_KNOWN = keep, keep_u
        return S.arm_gap(a - h, g)[0]

    out = {"name": name, "seed": seed, "per_day": per_day, "as_shipped": T(L0, W.USE_KNOWN),
           "no_known_state": T(L0, 0), "ceiling_k_tilde": T(Lk, W.USE_KNOWN),
           "mean_theta_over_L_members": float((w.theta[:, ks + kh] / L0[:, ks + kh]).mean())}
    if per_day == X.PER_DAY:  # the same world and sitting as the study's run
        ref = json.loads((X.RUNS / f"COUPLED-s{seed}.json").read_text())["T"]["value"]
        assert abs(out["as_shipped"] - ref) < 1e-12, (out["as_shipped"], ref)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"{name}-s{seed}.json").write_text(json.dumps(out) + "\n")


def table():
    """One learner on one item of average difficulty, nothing else in the logit: theta fixed, the ceiling 1.46
    (the members' mean at day 135) and 10% higher."""
    np, W, _ = setup()
    L, rows = 1.46, []
    for frac in (0.4, 0.5, 0.6, 0.65, 0.7, 0.75, 0.8, 0.9):
        th = frac * L
        q = float(W.logistic_resp(W.ability(th)))
        p = [float(W.respond(q, W.known(th / x))) for x in (L, 1.1 * L)]
        rows.append({"theta_over_L": frac, "theta": th, "p": p[0], "p_ceiling_up_10pct": p[1], "change": p[1] - p[0]})
    return {"SLIP": W.SLIP, "KN_K": W.KN_K, "AUTOMATED": W.AUTOMATED, "rows": rows}


def run():
    import subprocess
    from concurrent.futures import ThreadPoolExecutor
    import numpy as np
    jobs = [(name, s, per) for name, (per, seeds) in SETS.items() for s in seeds
            if not (OUT / f"{name}-s{s}.json").exists()]
    env = {**os.environ, "OMP_NUM_THREADS": "1"}

    def one(j):
        r = subprocess.run([sys.executable, str(Path(__file__).resolve()), "job", *map(str, j)], env=env,
                           capture_output=True, text=True)
        if r.returncode:
            raise RuntimeError(r.stderr[-2000:])

    with ThreadPoolExecutor(2) as ex:
        list(ex.map(one, jobs))
    res = {"note": "exploratory; run after the result; changes no verdict", "sets": {}}
    for name, (per, seeds) in SETS.items():
        rs = [json.loads((OUT / f"{name}-s{s}.json").read_text()) for s in seeds]
        res["sets"][name] = {"per_day": per, "seeds": seeds, **{k: {
            "value": float(np.mean([r[k] for r in rs])), "se": float(np.std([r[k] for r in rs], ddof=1) / len(rs) ** .5),
            "per_seed": [r[k] for r in rs]} for k in READS},
            "mean_theta_over_L_members": float(np.mean([r["mean_theta_over_L_members"] for r in rs]))}
    res["one_learner"] = table()
    (X.OUT / "exploratory-readout.json").write_text(json.dumps(res, indent=1) + "\n")
    for name, v in res["sets"].items():
        print(name, " ".join(f"{k} {v[k]['value']:+.4f} ({v[k]['se']:.4f})" for k in READS))
    for r in res["one_learner"]["rows"]:
        print(f"{r['theta_over_L']:.2f} {r['p']:.3f} {r['p_ceiling_up_10pct']:.3f} {r['change']:+.4f}")


if __name__ == "__main__":
    if sys.argv[1] == "run":
        run()
    elif sys.argv[1] == "table":
        print(json.dumps(table(), indent=1))
    else:
        job(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
