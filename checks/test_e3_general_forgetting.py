#!/usr/bin/env python3
"""E3's general_forgetting option (run_filter(spare_general=True, general_forgetting=law); off by default): the general
factor's evidence store decays by its own stateless law, so the shared factor and the component-specific part forget
at two rates.

    python3 checks/test_e3_general_forgetting.py      # exit 1 if any test fails

Invariants (Hypothesis property tests on seeded random small worlds, with a fixed-case fallback when hypothesis is not
installed), under both reads (lazy and decay_read):

  OFF        general_forgetting=None, and a model whose meta has none, give E3's outputs (spare_general as before)
  NONE-LAW   general_forgetting=NoForget equals spare_general alone, bit for bit (the store never decays)
  SAME-LAW   general_forgetting equal to FORGET (an Expo law installed with set_forgetting) equals E3 without
             spare_general, bit for bit (both stores receive the same sites and the same discounts)
  NO-TIME    every answer at one timestamp: any general law changes nothing, bit for bit
  MONOTONE   earlier answers at one time, then one answer after a gap: the gapped answer's predictive variance is
             non-increasing in the general law's time constant (more general precision kept), and its first answer
             is unchanged (decay_read)
  REFUSES    a stateful law, a law without spare_general, and the K16 / graph options raise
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

RESULTS = []
OUT = ("P", "m", "v", "J")


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def same(o1, o2):
    return (all(np.array_equal(o1[k], o2[k]) for k in OUT)
            and np.array_equal(o1["hist"]["q"], o2["hist"]["q"]) and np.array_equal(o1["hist"]["s"], o2["hist"]["s"]))


def small(seed, flat=False, gap_last=None):
    """A random small world and model from a seed. flat: every answer at one time; gap_last (days): every answer but
    the last at one time, the last that many days later (one learner)."""
    rng = np.random.default_rng(seed)
    K, n_items = int(rng.integers(1, 4)), 12
    nl = 1 if gap_last is not None else 5
    item_k = np.arange(n_items) % K
    prior = GS.Prior("dense", rng.normal(0, .5, K), rng.uniform(.05, 1, K), W=rng.uniform(0, 1.5, (K, 1)), name="r")
    m = E.Model(K=K, a=rng.uniform(.3, 2, n_items), b=rng.normal(0, 1, n_items), c=np.full(n_items, .02),
                d=np.full(n_items, .97), beta=.15, prior=prior, a_ref=np.ones(K), b_ref=np.zeros(K), c_cr=.02, d_cr=.97)
    n = int(rng.integers(5, 40))
    it = rng.integers(0, n_items, n)
    t = np.sort(rng.uniform(0, 60, n)) * E.DAY
    if flat:
        t[:] = t.min()
    if gap_last is not None:
        t[:] = 0.0
        t[-1] = gap_last * E.DAY
    ob = E.Obs(rng.integers(0, nl, n).astype(np.int64), it.astype(np.int64), item_k[it].astype(np.int64),
               (rng.random(n) < .6).astype(float), t, np.zeros(n, bool), np.zeros(n, np.int8))
    return E.Att(ob), m


def prop_case(seed, T):
    """All the bit-for-bit invariants on one random world; T the Expo time constant (days)."""
    ok = True
    for dr in (False, True):
        at, m = small(seed)
        E.set_forgetting(FL.Expo(T=T))
        base = E.run_filter(at, m, decay_read=dr)
        spare = E.run_filter(at, m, decay_read=dr, spare_general=True)
        ok &= same(E.run_filter(at, m, decay_read=dr, general_forgetting=None), base)                    # OFF
        ok &= same(E.run_filter(at, m, decay_read=dr, spare_general=True, general_forgetting=FL.NoForget()),
                   spare)                                                                                 # NONE-LAW
        ok &= same(E.run_filter(at, m, decay_read=dr, spare_general=True, general_forgetting=FL.Expo(T=T)),
                   base)                                                                                  # SAME-LAW
        fa, mf = small(seed, flat=True)
        ok &= same(E.run_filter(fa, mf, decay_read=dr, spare_general=True, general_forgetting=FL.Expo(T=T / 7)),
                   E.run_filter(fa, mf, decay_read=dr))                                                   # NO-TIME
    E.set_forgetting(None)
    return bool(ok)


def mono_case(seed, gap):
    at, m = small(seed, gap_last=gap)
    E.set_forgetting(FL.Expo(T=5.0))
    vs, p0 = [], []
    for TG in (1.0, 10.0, 100.0, 1e4):
        o = E.run_filter(at, m, decay_read=True, spare_general=True, general_forgetting=FL.Expo(T=TG))
        vs.append(o["v"][-1])
        p0.append(o["P"][0])
    E.set_forgetting(None)
    return bool(all(b <= a + 1e-15 for a, b in zip(vs, vs[1:])) and len(set(p0)) == 1)


def run_prop(name, fn, strategies, fixed):
    try:
        from hypothesis import given, settings
        @settings(max_examples=40, deadline=None)
        @given(*strategies)
        def prop(a, b):
            assert fn(a, b)
        prop()
        check(name, True, "Hypothesis, 40 examples")
    except AssertionError:
        check(name, False, "a counterexample was found")
    except ImportError:
        check(name, all(fn(*x) for x in fixed), f"hypothesis not installed: {len(fixed)} fixed cases")


def main():
    try:
        from hypothesis import strategies as st
        S1 = (st.integers(0, 10 ** 6), st.sampled_from([0.5, 3.0, 30.3, 400.0]))
        S2 = (st.integers(0, 10 ** 6), st.sampled_from([0.5, 3.0, 30.0, 200.0]))
    except ImportError:
        S1 = S2 = ()
    run_prop("OFF, NONE-LAW, SAME-LAW, NO-TIME (both reads)", prop_case, S1,
             [(s, T) for s in range(10) for T in (0.5, 30.3)])
    run_prop("MONOTONE", mono_case, S2, [(s, g) for s in range(10) for g in (0.5, 30.0)])

    at, m = small(1)
    m.meta["general_forgetting"] = None
    check("OFF (meta None)", same(E.run_filter(at, m), E.run_filter(at, E.Model(**{k: getattr(m, k) for k in (
        "K", "a", "b", "c", "d", "beta", "prior", "a_ref", "b_ref", "c_cr", "d_cr")}))))
    bad = 0
    for kw in ({"spare_general": True, "general_forgetting": FL.ACTR()},
               {"general_forgetting": FL.Expo(T=3.0)},
               {"spare_general": True, "general_forgetting": FL.Expo(T=3.0), "graph": {"B": np.zeros((m.K, 1)), "w": 1.}}):
        try:
            E.run_filter(at, m, **kw)
        except (ValueError, NotImplementedError):
            bad += 1
    check("REFUSES", bad == 3, f"{bad} of 3 raised")
    fails = [n for n, ok in RESULTS if not ok]
    print("ALL PASS" if not fails else f"FAILED: {fails}")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
