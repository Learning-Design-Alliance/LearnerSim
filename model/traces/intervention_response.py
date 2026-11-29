"""Intervention-response trace (David via ChatGPT, 3 Nov 2026; EQUATION-AUDIT section 1 addendum 2): does coupling make
a boost persist and spread (mutualism), or do correlated levels come from a shared cause or shared history?

A one-unit boost: extra practice on maths component 1 (6 attempts on 3 school days in 5) during its teaching window,
days 45-89, as a better teacher for one unit. Paired branches from the same day-45 state (treated, control), followed to
the end of year 2 and a second summer. Effect = mean treated - control latent theta, in control SD, at checkpoints, for:
the boosted component; its task partners (maths 0, 2, 3: HYPER (0,1), (1,2,3)); distant maths (5, 6, 7); verbal (0-7).

Arms: as_is; mutualism_only (k_tilde's shared term .25b + .15h divided out of every ceiling and the start level, so no
common cause in the ceilings); common_cause_only (C_COUPLING 0: M = 0, no mutual influence). Base stack, spent seeds,
N 1500. Reads against: K56 OTL-1 (a one-year effect keeps ~.53 / .36 / .25 at +1/+2/+3 years, Chetty 2014), OTL-2
(fade-out mostly by control catch-up), K55-a (an untaught neighbour gains .25-.80 of direct teaching).

    python3 traces/intervention_response.py <arm> <seed>

CONFOUNDED ARM (noted 10 Nov 2026, Denver; item coupling-zero-ablation-confound). common_cause_only sets
C_COUPLING exactly 0.0, which also switches off lesson anchor encoding (anchor_strength = 0/1e-9 = 0: encoding falls to
about .358 and forgetting half-lives shrink .74x). So its outputs (traces/intervention_common_cause_only_seed{0,1}.json)
remove encoding as well as growth coupling. They are kept, not deleted. Re-derived with rival_coupling_cc.install's
switches (GROWTH_COUP 0, ANCHOR 1, C_COUPLING .80) on the same seeds 0-1 and code (as_is and common_cause_only
reproduce their files bit for bit): boost kept at day 359 .548 (seeds .556, .540) against as_is .464 and the old
arm's .531. Recorded in mechanisms.yaml coupling tests_run; script traces/coupling_zero_rederive.py, outputs out/coupling-items/.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import world as W  # noqa: E402

CHECK = (89, 134, 179, 180, 270, 359)
BOOST_K, BOOST_DAYS = 1, (45, 90)


def build(arm, seed):
    W.C_COUPLING = 0.0 if arm == "common_cause_only" else 0.80
    w = W.build(seed)
    if arm == "mutualism_only":
        g = np.exp(0.25 * w.b + 0.15 * w.h)[:, None]
        for a in ("k_tilde", "theta", "theta0", "peak"):
            setattr(w, a, getattr(w, a) / g)
    return w


def snapshot(w):
    k0m, k0v = W.comp(W.MATHS, 0), W.comp(W.VERBAL, 0)
    th = w.theta
    return {"boosted": th[:, k0m + BOOST_K], "partners": th[:, [k0m + q for q in (0, 2, 3)]].mean(1),
            "distant": th[:, [k0m + q for q in (5, 6, 7)]].mean(1), "verbal": th[:, k0v:k0v + W.PER_DOMAIN].mean(1),
            "maths_mean": th[:, k0m:k0m + W.PER_DOMAIN].mean(1)}


def main():
    arm, seed = sys.argv[1], int(sys.argv[2])
    W.N_LEARNERS = 1500
    w = build(arm, seed)
    for _ in range(BOOST_DAYS[0]):
        W.school_day(w)
    N = W.N_LEARNERS
    every = np.arange(N)
    k = W.comp(W.MATHS, BOOST_K)
    res = {}
    snaps = {}
    for cond in ("control", "treated"):
        b = W.branch(w)
        day = [0]

        def unit(x):
            day[0] += 1
            if cond == "treated" and b.day < BOOST_DAYS[1] and day[0] % 5 in (1, 3, 0):
                for _ in range(6):
                    W.attempt(x, every, W.MATHS, np.full(N, k), np.full(N, -1), log=False)
        snaps[cond] = {}
        for d in range(BOOST_DAYS[0], W.SCHOOL_DAYS):
            if d == W.SUMMER_AT:
                W.decay_to(b, W.calendar(d))
            W.school_day(b, extra=unit)
            if d in CHECK:
                snaps[cond][d] = snapshot(b)
        s2 = W.branch(b)
        W.decay_to(s2, W.calendar(W.SCHOOL_DAYS - 1) + W.SUMMER_DAYS)
        snaps[cond]["after_summer2"] = snapshot(s2)
    for t in snaps["control"]:
        res[str(t)] = {g: float((snaps["treated"][t][g].mean() - snaps["control"][t][g].mean()) / snaps["control"][t][g].std(ddof=1))
                       for g in snaps["control"][t]}
    end = res[str(BOOST_DAYS[1] - 1)]["boosted"]
    res["persistence_boosted"] = {t: (res[t]["boosted"] / end if end else None) for t in list(res)}
    res["spill_ratio_partners"] = {t: (res[t]["partners"] / res[t]["boosted"] if res[t]["boosted"] else None)
                                   for t in list(res) if t not in ("persistence_boosted",)}
    print(arm, seed, json.dumps({t: {g: round(v, 3) for g, v in r.items()} for t, r in res.items() if isinstance(r, dict) and t[0].isdigit() or t == "after_summer2"}), flush=True)
    (HERE / "traces" / f"intervention_{arm}_seed{seed}.json").write_text(json.dumps(res, indent=1) + "\n")


if __name__ == "__main__":
    main()
