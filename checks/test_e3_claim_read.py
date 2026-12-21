#!/usr/bin/env python3
"""E3's claim read decays the evidence to the claim time by default (D0081; estimator.sites_at(read=...), CLAIM_READ,
CLAIM_READ_EARLIER): a claim reads each component's evidence decayed to its own time by the forgetting law, whatever the
filter did between answers. The behaviour before D0081 stays reachable byte for byte as read="filter".

    python3 checks/test_e3_claim_read.py          # exit 1 if any test fails

World: test_e3_format_offset's fixed world (Hypothesis draws its seed and the claim times). Tests:

  EARLIER    (Hypothesis) sites_at(read="filter") is sites_at before D0081 (estimator.py at the parent of the commit
             that added CLAIM_READ; HEAD while uncommitted), byte for byte, on a lazy run and on a decay_read run
  DEFAULT    (Hypothesis) sites_at() is sites_at(read="decayed"), and equals the earlier sites_at on the same run with
             decay_read set, byte for byte (the claim read of a decay_read run)
  DECAY-RUN  (Hypothesis) on a decay_read run the two reads are the same, byte for byte
  SHRINK     (Hypothesis) on a lazy run the decayed read scales each component's Q and Sv by one factor in (0, 1]
             (the forgetting law's discount from the last update) and leaves N unchanged; the factor is 1 where the
             component has no answer
  LATER      (Hypothesis) for claim times after every answer, the decayed Q never grows as the claim time moves later,
             and the lazy Q does not move
  GUARD      an unknown read raises ValueError; CLAIM_READ is "decayed" and CLAIM_READ_EARLIER is "filter"
Prints pass or fail and differences only.
"""
from __future__ import annotations

import importlib.util
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
sys.path.insert(0, str(MODEL))
sys.path.insert(0, str(ROOT / "checks"))
import estimator as E  # noqa: E402
from test_e3_format_offset import world  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def prop(name, fn, n=12):
    """fn(seed, frac) -> (ok, note); Hypothesis over world seeds and claim-time offsets, else three fixed cases."""
    try:
        from hypothesis import given, settings, strategies as hs

        @settings(max_examples=n, deadline=None, derandomize=True, database=None)
        @given(hs.integers(0, 10 ** 6), hs.floats(0.0, 1.0))
        def p(seed, frac):
            ok, note = fn(seed, frac)
            assert ok, note
        p()
        check(name, True, f"Hypothesis, {n} examples")
    except AssertionError as ex:
        check(name, False, f"counterexample: {str(ex)[:300]}")
    except ImportError:
        res = [fn(s, f) for s, f in ((1, 0.0), (2, 0.5), (3, 1.0))]
        check(name, all(r[0] for r in res), "hypothesis not installed: 3 fixed cases")


def load_pre():
    """estimator.py before D0081 (the parent of the commit that added CLAIM_READ; HEAD while uncommitted)."""
    add = subprocess.check_output(["git", "log", "-S", "CLAIM_READ = ", "--format=%H", "--", "model/estimator.py"],
                                  cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/estimator.py"], cwd=ROOT, text=True)
    assert "CLAIM_READ = " not in src, "the estimator before D0081 holds the default"
    tmp = MODEL / "_estimator_pre_claim_read_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("estimator_pre_claim_read", tmp)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["estimator_pre_claim_read"] = mod
        spec.loader.exec_module(mod)
    finally:
        tmp.unlink()
    return mod


PRE = load_pre()
_RUNS = {}


def runs(seed):
    """(at, m, lazy run, decay_read run) on the fixed world at this seed (cached)."""
    if seed not in _RUNS:
        at, m = world(seed=seed % 997 + 1, nl=16, days=20)
        _RUNS.clear()
        _RUNS[seed] = (at, m, E.run_filter(at, m, adf=True, decay_read=False),
                       E.run_filter(at, m, adf=True, decay_read=True))
    return _RUNS[seed]


def claim_times(at, frac, spread=60.0):
    """One claim time per learner: inside the learner's answers at frac 0-.5, after them (up to `spread` days) beyond."""
    t0, t1 = float(at.t.min()), float(at.t.max())
    if frac <= 0.5:
        return np.full(at.nl, t0 + (t1 - t0) * (0.2 + frac))
    return np.full(at.nl, t1 + 1.0 + (frac - 0.5) * 2 * spread * E.DAY)


def eq(a, b):
    return all(np.array_equal(x, y) for x, y in zip(a, b))


def earlier(seed, frac):
    at, m, lazy, dec = runs(seed)
    li, T = np.arange(at.nl), claim_times(at, frac)
    for o, nm in ((lazy, "lazy"), (dec, "decay_read")):
        if not eq(E.sites_at(o, li, T, m.K, read="filter"), PRE.sites_at(o, li, T, m.K)):
            return False, f"{nm} run at seed {seed}, frac {frac}"
    return True, ""


def default(seed, frac):
    at, m, lazy, _ = runs(seed)
    li, T = np.arange(at.nl), claim_times(at, frac)
    a = E.sites_at(lazy, li, T, m.K)
    if not eq(a, E.sites_at(lazy, li, T, m.K, read="decayed")):
        return False, "default differs from read='decayed'"
    if not eq(a, PRE.sites_at({**lazy, "decay_read": True}, li, T, m.K)):
        return False, "default differs from the earlier claim read of a decay_read run"
    return True, ""


def decay_run(seed, frac):
    at, m, _, dec = runs(seed)
    li, T = np.arange(at.nl), claim_times(at, frac)
    return eq(E.sites_at(dec, li, T, m.K, read="decayed"), E.sites_at(dec, li, T, m.K, read="filter")), ""


def shrink(seed, frac):
    at, m, lazy, _ = runs(seed)
    li, T = np.arange(at.nl), claim_times(at, frac)
    Qd, Sd, Nd = E.sites_at(lazy, li, T, m.K, read="decayed")
    Ql, Sl, Nl = E.sites_at(lazy, li, T, m.K, read="filter")
    if not np.array_equal(Nd, Nl):
        return False, "N moved"
    seen = Nl > 0
    if not np.all((Qd[~seen] == 0) & (Sd[~seen] == 0)):
        return False, "a component with no answer has evidence"
    f = Qd[seen] / Ql[seen]
    if not np.all((f > 0) & (f <= 1)):
        return False, f"factor outside (0, 1]: {f.min()} to {f.max()}"
    if not np.allclose(Sd[seen], f * Sl[seen], rtol=1e-12, atol=1e-300):
        return False, "Sv not scaled by Q's factor"
    return True, ""


def later(seed, frac):
    at, m, lazy, _ = runs(seed)
    li = np.arange(at.nl)
    T1 = claim_times(at, 0.51 + 0.49 * frac)  # strictly after every answer, so no answer enters between T1 and T2
    T2 = T1 + 7 * E.DAY
    Q1, _, _ = E.sites_at(lazy, li, T1, m.K, read="decayed")
    Q2, _, _ = E.sites_at(lazy, li, T2, m.K, read="decayed")
    L1, _, _ = E.sites_at(lazy, li, T1, m.K, read="filter")
    L2, _, _ = E.sites_at(lazy, li, T2, m.K, read="filter")
    if not np.all(Q2 <= Q1):
        return False, "decayed Q grew with a later claim time"
    return bool(np.array_equal(L1, L2)), "lazy Q moved"


def guard():
    at, m, lazy, _ = runs(5)
    try:
        E.sites_at(lazy, np.arange(at.nl), claim_times(at, 0.7), m.K, read="lazy-ish")
        raised = False
    except ValueError:
        raised = True
    check("GUARD", raised and E.CLAIM_READ == "decayed" and E.CLAIM_READ_EARLIER == "filter"
          and set(E.CLAIM_READS) == {"decayed", "filter"})


if __name__ == "__main__":
    prop("EARLIER", earlier)
    prop("DEFAULT", default)
    prop("DECAY-RUN", decay_run)
    prop("SHRINK", shrink)
    prop("LATER", later)
    guard()
    bad = [n for n, ok in RESULTS if not ok]
    print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} pass" + (f"; failed: {', '.join(bad)}" if bad else ""))
    sys.exit(1 if bad else 0)
