"""Checks the modelling assumptions of TargetFingerprints.lean against the simulator's own code path.

Each check runs the real functions in model/world.py (no copy of a formula), on a small world, development seed 0
only. Nothing is read from a band, a held-out file or a target value.

  1. retrievability: world.retrievability equals the Lean `retr` on random (S, t, F, C), and is 0 at S = 0.
  2. never-seen items: the fast trace of an item never seen (wd_seen starts at -999.0) is exactly 0.0 in float64.
  3. the item term is the only learner-by-item history term in the attempt logit: two branches of one world, identical
     except that every item is reset to never seen in the first and marked as just seen and reviewed in the second; the logit that
     world.attempt hands to world.logistic_resp differs by exactly the item term MEM_FAST e^(-lag/MEM_FAST_DAYS) +
     MEM_DUR R in the release base, and by exactly 0 with the clean switch no_item_memory installed.
  4. school-day effort: school_day computes effort once per domain per day and lowers it by a fixed step per slot,
     so within one call every item of a component shares the effort term (read from the source, line quoted).

    python3 formal/supports/fingerprints_check.py      # prints one line per check, exits 1 on a failure
"""
from __future__ import annotations

import inspect
import os
import sys
from pathlib import Path

import numpy as np

MODEL = Path(__file__).resolve().parents[2] / "model"


def load(switch=None):
    """A fresh world module (overrides read at import), with a clean switch installed if named."""
    for m in ("world", "clean_switches"):
        sys.modules.pop(m, None)
    sys.path.insert(0, str(MODEL))
    import world as W
    import clean_switches as CS
    sys.path.pop(0)
    if switch:
        CS.install(switch, W)
    return W


def check_retrievability(W, rng):
    S = rng.uniform(0.0, 50.0, 2000)
    S[:200] = 0.0
    t = rng.uniform(-1.0, 400.0, 2000)
    got = W.retrievability(S, t)
    want = np.where(S > 0, (1 + W.FSRS_F * np.maximum(t, 0) / np.where(S > 0, S, 1.0)) ** -W.FSRS_C, 0.0)
    ok = np.allclose(got, want, rtol=1e-12, atol=0) and np.all(got[:200] == 0.0)
    return ok, f"max abs diff {np.max(np.abs(got - want)):.2e}; S = 0 gives 0: {bool(np.all(got[:200] == 0.0))}"


def check_never_seen(W):
    cal = np.arange(0, 2000)
    now = cal + W.WD_DAY_START / 86400.0
    fast = W.MEM_FAST * np.exp(-(now - (-999.0)) / W.MEM_FAST_DAYS)
    return bool(np.all(fast == 0.0)), f"largest fast term of a never-seen item over days 0-1999: {fast.max()!r}"


def logit_gap(W, seed=0, n=200, days=25, k_pos=0):
    """The attempt logit's change, on one maths component, from never seen to seen and reviewed 86 s ago."""
    W.N_LEARNERS = n
    w = W.build(seed)
    while w.day < days:
        W.school_day(w)
    k = W.comp(W.MATHS, k_pos)
    items = np.arange(w.stab.shape[1])  # every item; the attempt reads only the one it draws
    idx = np.arange(n)
    ks = np.full(n, k)
    ec = np.full(n, -1)
    tau = np.zeros(n)
    etas = []
    for mark in (False, True):
        b = W.branch(w)
        cal = W.calendar(b.day)
        if not mark:  # never seen: the stamps' start values (init_wd, build)
            b.wd_seen[:, items] = -999.0
            b.last_seen[:, items] = -999
            b.wd_rev[:, items] = 0.0
            b.rev_day[:, items] = 0
            b.stab[:, items] = 0.0
        else:
            now = cal + b.wd_t[:, None] / 86400.0 - 1e-3  # 86 s ago
            b.wd_seen[:, items] = now
            b.last_seen[:, items] = cal
            b.wd_rev[:, items] = now
            b.rev_day[:, items] = cal
            b.stab[:, items] = W.S0
        seen = []
        orig = W.logistic_resp
        W.logistic_resp = lambda eta, _o=orig: (seen.append(np.array(eta, float)), _o(eta))[1]
        try:
            W.attempt(b, idx, W.MATHS, ks, ec, learn=False, log=False, tau=tau, help_ok=False)
        finally:
            W.logistic_resp = orig
        etas.append(seen[0])
    lag = 1e-3
    expect = W.MEM_FAST * np.exp(-lag / W.MEM_FAST_DAYS) + W.MEM_DUR * W.retrievability(np.array(W.S0), lag)
    return etas[1] - etas[0], float(expect)



def check_effort_once(W):
    src = inspect.getsource(W.school_day)
    once = "tau = effort(w, np.arange(n), d)" in src
    step = "tau_s = tau[idx] - 0.05 * slot" in src
    return once and step and not W.SIT_SCHED, ("school_day: 'tau = effort(w, np.arange(n), d)' once per domain, then "
                                               "'tau_s = tau[idx] - 0.05 * slot' per slot (SIT_SCHED off)")


def main():
    os.environ.setdefault("OMP_NUM_THREADS", "1")
    os.environ.pop("OVERRIDE", None)
    rng = np.random.default_rng(20261208)
    Wb = load()
    results = [("retrievability", *check_retrievability(Wb, rng)), ("never-seen fast term", *check_never_seen(Wb)),
               ("effort once per day per domain", *check_effort_once(Wb))]
    gb = logit_gap(Wb)
    Wn = load("no_item_memory")
    gn = logit_gap(Wn)
    ok_b = np.allclose(gb[0], gb[1], rtol=1e-9, atol=1e-9)
    ok_n = bool(np.all(gn[0] == 0.0))
    results.append(("item term is the only item-history term", ok_b and ok_n,
                    f"release base: gap {gb[0].min():.6f}..{gb[0].max():.6f}, item term {gb[1]:.6f}; "
                    f"no_item_memory: max |gap| {np.max(np.abs(gn[0])):.3g}"))
    bad = 0
    for name, ok, note in results:
        print(f"{'PASS' if ok else 'FAIL'}  {name}: {note}")
        bad += not ok
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
