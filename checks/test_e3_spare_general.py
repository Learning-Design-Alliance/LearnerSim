#!/usr/bin/env python3
"""E3's spare_general option (run_filter(spare_general=True); off by default): the forecast reads the general factor
from an evidence store that never decays, and each component's own part from the decayed store.

    python3 checks/test_e3_spare_general.py          # exit 1 if any test fails

On the fixed world of checks/test_e3_re.py (30 learners, 4 components, 40 days; forgetting pow u 10, b 0.5), and on
seeded random small worlds:

  OFF        spare_general=False, None, and a model whose meta has no "spare_general" give identical outputs
  NO-TIME    every answer at one timestamp: the option changes nothing, bit for bit (both stores equal), under both
             reads and under ACT-R and pow; 40 seeded random worlds
  NO-DECAY   forgetting "none": the option changes nothing, bit for bit (no store ever decays)
  SPARES     one learner, two answers on one component 30 days apart, evidence on two other components the first
             day: the second answer's predictive variance is no larger with the option (the general factor keeps its
             precision) and its mean differs (the option reaches the forecast); the first answer is unchanged
  CLAIMS     the option changes nothing a claim reads when no time elapsed (history q, s equal)
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "checks"))
import e3_core as GS  # noqa: E402
import e3_forgetting_laws as FL  # noqa: E402
import estimator as E  # noqa: E402
from test_e3_re import world  # noqa: E402

RESULTS = []
OUT = ("P", "m", "v", "J")


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def same(o1, o2, hist=True):
    ok = all(np.array_equal(o1[k], o2[k]) for k in OUT)
    if hist:
        ok = ok and np.array_equal(o1["hist"]["q"], o2["hist"]["q"]) and np.array_equal(o1["hist"]["s"], o2["hist"]["s"])
    return ok


def flatten_time(at):
    ob = at.ob
    t = np.full_like(ob.t, ob.t.min())
    return E.Att(E.Obs(ob.l, ob.i, ob.k, ob.y, t, ob.mc, ob.help))


def small(seed):
    """A random small world (no gap term) and a model, from a seed."""
    rng = np.random.default_rng(seed)
    K, n_items, nl = int(rng.integers(1, 4)), 12, 5
    item_k = np.arange(n_items) % K
    prior = GS.Prior("dense", rng.normal(0, .5, K), rng.uniform(.05, 1, K), W=rng.uniform(0, 1.5, (K, 1)), name="r")
    m = E.Model(K=K, a=rng.uniform(.3, 2, n_items), b=rng.normal(0, 1, n_items), c=np.full(n_items, .02),
                d=np.full(n_items, .97), beta=.15, prior=prior, a_ref=np.ones(K), b_ref=np.zeros(K), c_cr=.02, d_cr=.97)
    n = int(rng.integers(5, 40))
    it = rng.integers(0, n_items, n)
    ob = E.Obs(rng.integers(0, nl, n).astype(np.int64), it.astype(np.int64), item_k[it].astype(np.int64),
               (rng.random(n) < .6).astype(float), np.sort(rng.uniform(0, 60, n)) * E.DAY, np.zeros(n, bool),
               np.zeros(n, np.int8))
    return E.Att(ob), m


def main():
    at, m = world()
    E.set_forgetting(FL.make("pow", u=10.0, b=0.5))
    base = E.run_filter(at, m)
    off = E.run_filter(at, m, spare_general=False)
    m2 = E.Model(**{k: getattr(m, k) for k in ("K", "a", "b", "c", "d", "beta", "prior", "a_ref", "b_ref", "c_cr",
                                                 "d_cr")})
    m2.meta.update({k: v for k, v in m.meta.items()})
    m2.meta["spare_general"] = False
    check("OFF", same(base, off) and same(base, E.run_filter(at, m2)) and "spare_general" not in base)
    on = E.run_filter(at, m, spare_general=True)
    check("ON differs on the fixed world (the option reaches the forecast)", not np.array_equal(on["P"], base["P"]),
          f"max |dP| {np.abs(on['P'] - base['P']).max():.4f}")

    ok = True
    for law in ("actr", "pow"):
        E.set_forgetting(law)
        for dr in (False, True):
            fa = flatten_time(at)
            ok &= same(E.run_filter(fa, m, decay_read=dr), E.run_filter(fa, m, decay_read=dr, spare_general=True))
        for seed in range(20):
            a2, m3 = small(seed)
            fa = flatten_time(a2)
            for dr in (False, True):
                ok &= same(E.run_filter(fa, m3, decay_read=dr), E.run_filter(fa, m3, decay_read=dr, spare_general=True))
    check("NO-TIME (and CLAIMS: history equal)", ok)

    E.set_forgetting("none")
    ok = same(E.run_filter(at, m), E.run_filter(at, m, spare_general=True))
    for seed in range(20):
        a2, m3 = small(100 + seed)
        ok &= same(E.run_filter(a2, m3, decay_read=True), E.run_filter(a2, m3, decay_read=True, spare_general=True))
    check("NO-DECAY", ok)

    E.set_forgetting("actr")
    K = 3
    prior = GS.Prior("dense", np.zeros(K), np.full(K, .3), W=np.full((K, 1), 1.0), name="s")
    ms = E.Model(K=K, a=np.ones(3), b=np.zeros(3), c=np.full(3, .02), d=np.full(3, .97), beta=.0, prior=prior,
                 a_ref=np.ones(K), b_ref=np.zeros(K), c_cr=.02, d_cr=.97)
    t = np.r_[0.0, 60.0, 120.0, 30 * E.DAY]
    ob = E.Obs(np.zeros(4, np.int64), np.array([1, 2, 0, 0]), np.array([1, 2, 0, 0]), np.array([1., 1., 1., 1.]), t,
               np.zeros(4, bool), np.zeros(4, np.int8))
    a3 = E.Att(ob)
    r0, r1 = E.run_filter(a3, ms, decay_read=True), E.run_filter(a3, ms, decay_read=True, spare_general=True)
    check("SPARES", r1["v"][-1] <= r0["v"][-1] + 1e-15 and r1["m"][-1] != r0["m"][-1] and
          r1["P"][0] == r0["P"][0], f"v {r0['v'][-1]:.4f} -> {r1['v'][-1]:.4f}, "
          f"m {r0['m'][-1]:+.4f} -> {r1['m'][-1]:+.4f}")
    E.set_forgetting(None)
    bad = [n for n, ok in RESULTS if not ok]
    print("ALL PASS" if not bad else f"FAILED: {bad}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
