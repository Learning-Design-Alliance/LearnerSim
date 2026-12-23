"""The invariants of D0085 (six base values moved into their sources' ranges) and D0086 (KPc_second_ord).

    python3 checks/test_base_six_values.py      # exit 1 if any test fails (Hypothesis, derandomized)

D0085: each of the six defaults lies inside its registered range, the release base carries it, and a success
never lowers stability anywhere in G_STAB's range. D0086: the statistic is in [0, 1], does not depend on the order of
learners or on which model is called which, is the inverse of the old one wherever that is defined, and its band is the
old band inverted. Prints pass or fail; never a target's value. Needs hypothesis (requirements-spec.txt).
"""
from __future__ import annotations

import sys
import traceback
import types
from pathlib import Path

import numpy as np
import yaml
from hypothesis import given, settings
from hypothesis import strategies as st
from hypothesis.extra.numpy import arrays

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import patterns as P  # noqa: E402
import release_base as RB  # noqa: E402
import targets as T  # noqa: E402
import world as W  # noqa: E402
from earlier_defaults import BEFORE_D0085 as EARLIER  # noqa: E402

SIX = ("GAMMA_R", "G_STAB", "PROF0", "SOC_SD", "STATE_SD", "TAKEOVER")
CONST = {e["name"]: e for e in yaml.safe_load((ROOT / "model" / "constants.yaml").read_text())["entries"]}
CFG = settings(max_examples=300, derandomize=True, deadline=None)
KINDS = arrays(np.int64, st.tuples(st.integers(1, 40), st.just(5)), elements=st.integers(0, 2))


def in_range(name, x):
    r = CONST[name]["range"]
    return r["low"] <= x <= r["high"]


def test_defaults_are_inside_their_ranges():
    for k in SIX + ("ZETA",):
        assert CONST[k]["value"] == getattr(W, k), k
        assert in_range(k, getattr(W, k)), k
        assert not CONST[k]["range"].get("value_outside"), k
    for k in SIX:
        assert RB.REL[k] == getattr(W, k) and RB.SOURCES[k] == "D0085", k
        assert not in_range(k, EARLIER[k]), f"{k}: the earlier value was outside, or this change had no reason"


def after(g, s0, success, p):
    """update_stability itself, on one learner's first review of the day of one item at stability s0, G_STAB at g."""
    w = types.SimpleNamespace(stab=np.array([[s0]]), rev_day=np.zeros((1, 1)), wd_rev=np.zeros((1, 1)),
                              r401_grev=np.full((1, 1), -1.0), wd_t=np.zeros(1))
    one = np.array([0])
    keep, W.G_STAB = W.G_STAB, g
    try:
        W.update_stability(w, one, one, np.array([success]), np.array([p]), 1.0)
    finally:
        W.G_STAB = keep
    return float(w.stab[0, 0])


@CFG
@given(st.floats(CONST["G_STAB"]["range"]["low"], CONST["G_STAB"]["range"]["high"]), st.floats(1e-3, 1e4),
       st.floats(1e-3, 1e4), st.floats(0, 1), st.floats(0, 1))
def test_success_never_lowers_stability(g, s1, s2, p1, p2):
    """A success leaves at least the stability it found, grows it by a smaller factor when it was higher or the success
    was likelier, and a failure's result does not read G_STAB."""
    f = lambda s, p: after(g, s, True, p) / s
    assert f(s1, p1) >= 1 - 1e-12
    assert f(max(s1, s2), p1) <= f(min(s1, s2), p1) * (1 + 1e-12)
    assert f(s1, max(p1, p2)) <= f(s1, min(p1, p2)) * (1 + 1e-12)
    assert after(g, s1, False, p1) == after(3.0, s1, False, p1) <= s1


@CFG
@given(KINDS, st.randoms(use_true_random=False), st.permutations([0, 1, 2]))
def test_second_ratio(kinds, rnd, relabel):
    x = P.eigen_ratio(kinds)
    assert -1e-12 <= x <= 1 + 1e-12
    order = list(range(len(kinds)))
    rnd.shuffle(order)
    assert abs(P.eigen_ratio(kinds[order]) - x) < 1e-9
    assert abs(P.eigen_ratio(np.asarray(relabel)[kinds]) - x) < 1e-9
    ev = P.density(kinds)[1]
    assert ev[0] >= 1 / 3 - 1e-12, "no pole"
    if ev[1] > 1e-9:
        assert abs(x * (ev[0] / ev[1]) - 1) < 1e-9


@CFG
@given(st.integers(1, 40), st.lists(st.integers(0, 2), min_size=5, max_size=5))
def test_one_mix_of_models_gives_zero(n, row):
    assert abs(P.eigen_ratio(np.tile(row, (n, 1)))) < 1e-12


@CFG
@given(st.floats(0.05, 100))
def test_band_is_the_old_band_inverted(r):
    b = T.current()
    (lo, hi), (a, z) = b["KPc_ratio"], b["KPc_second_ord"]
    near_edge = min(abs(r / lo - 1), abs(r / hi - 1)) < 1e-9
    assert near_edge or (lo <= r <= hi) == (a <= 1 / r <= z)
    assert "KPc_second_ord" in T.bands() and "KPc_ratio" not in T.bands()


if __name__ == "__main__":
    bad = 0
    for name, f in [(k, v) for k, v in list(globals().items()) if k.startswith("test_")]:
        try:
            f()
            print("PASS", name)
        except Exception:
            bad += 1
            print("FAIL", name)
            traceback.print_exc(limit=-2)
    sys.exit(1 if bad else 0)
