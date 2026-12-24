#!/usr/bin/env python3
"""E3's configuration for corpora of XES3G5M's grain (estimator.e3_item_count, E3_ITEM_COUNT_DAYS): it is the settings it
names, and it changes no default.

    python3 checks/test_e3_item_count_config.py       # exit 1 if any test fails

  NAMED     calibrate(**e3_item_count(I)) is calibrate with each setting written out, bit for bit: EB pooling, no K16,
            NEST on at NEST_DEFAULT, no fading read (fading None, decay_read False, no gap term), the prior from
            every answer (first_encounter 0), practice on the questions with a half-life of 2 days
  PINNED    a changed default of nest, fading, item_pool or loadings_tau does not move it: it names each one
  DEFAULTS  calibrate with nothing asked for has none of it: no practice nodes, no half-life, no nested level
  READ      the docstring's two lines run; the count is practice_count's at 2 days; answers without the count, or with one
            that never fades, are refused
  SELECT    nest_select beside it chooses NEST's variances, on answers that carry the count, and nothing else moves
  FRESH     each call returns a new dict: changing one changes neither the next nor E3_WITH_NEST
"""
from __future__ import annotations

import inspect
import math
import sys
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "checks"))
import estimator as E  # noqa: E402
from test_e3_practice_nodes import refuses, same, world  # noqa: E402

SET = dict(max_examples=5, deadline=None, derandomize=True, database=None, suppress_health_check=[HealthCheck.too_slow])


def cal(w, **kw):
    ob, _, ic, K, I, _ = w
    E.set_forgetting(None)
    return E.calibrate(ob, ic, np.zeros(I, bool), K, log=lambda *a: None, **kw)


@given(seed=st.integers(0, 10 ** 6))
@settings(**SET)
def test_named(seed):
    w = world(seed)
    I = w[4]
    m = cal(w, **E.e3_item_count(I))
    by_hand = cal(w, item_pool=("eb", 1), loadings_tau=None, nest="on", fading=None, decay_read=False,
                  gap_term=None, first_encounter=0, practice=np.arange(I), practice_half_life=2.0)
    same(m, by_hand)
    assert m.meta.keys() == by_hand.meta.keys()
    assert m.meta["nest"] == E.NEST_DEFAULT and m.meta["practice_half_life"] == 2.0
    assert np.array_equal(m.meta["practice"], np.arange(I)[:, None])


def test_pinned():
    kw = E.e3_item_count(5)
    assert (kw["item_pool"], kw["loadings_tau"], kw["nest"]) == (("eb", 1), None, "on")
    assert kw["fading"] is None and kw["decay_read"] is False and kw["gap_term"] is None and kw["first_encounter"] == 0
    defaults = {k for k, v in inspect.signature(E.calibrate).parameters.items() if v.default == "default"}
    assert defaults <= kw.keys(), f"settings left to a default: {sorted(defaults - kw.keys())}"
    m = cal(world(11), **E.e3_item_count(world(11)[4]))
    assert "calibrate_defaults" not in m.meta and "fade_rate" not in m.meta and not m.meta["decay_read"]


def test_defaults():
    p = {k: v.default for k, v in inspect.signature(E.calibrate).parameters.items()}
    assert p["practice"] is None and p["practice_half_life"] == math.inf and p["nest"] == "default" and E.E3_NEST is None
    assert E.e3_item_count(3).keys() <= p.keys()
    assert not {"practice", "practice_half_life", "nest"} & cal(world(4)).meta.keys()


def test_read():
    w = world(7)
    ob, _, ic, K, I, _ = w
    m = cal(w, **E.e3_item_count(len(ic)))
    at = E.Att(E.practice_obs(ob, m.meta["practice"], m.meta["practice_half_life"]))
    o = E.run_filter(at, m)
    assert np.isfinite(o["P"]).all() and "nest" in o
    assert np.array_equal(at.x, E.practice_count(at.l, at.i[:, None], at.t, 2.0))
    refuses(lambda: E.run_filter(E.Att(ob), m))
    refuses(lambda: E.run_filter(E.Att(E.practice_obs(ob, np.arange(I)[:, None])), m))


def test_select():
    w = world(9)
    I = w[4]
    sel = E.Att(E.practice_obs(world(10)[0], np.arange(I)[:, None], E.E3_ITEM_COUNT_DAYS))
    m = cal(w, **E.e3_item_count(I), nest_select=sel)
    assert m.meta["nest_default"]["source"] == "select"
    same(m, cal(w, **E.e3_item_count(I)))


def test_fresh():
    a = E.e3_item_count(5)
    a["nest"], a["practice"][0] = None, 4
    b = E.e3_item_count(5)
    assert b["nest"] == E.E3_WITH_NEST["nest"] == "on" and np.array_equal(b["practice"], np.arange(5))


TESTS = [test_named, test_pinned, test_defaults, test_read, test_select, test_fresh]

if __name__ == "__main__":
    fails = 0
    for f in TESTS:
        try:
            f()
            print(f"  PASS  {f.__name__}")
        except Exception as err:                          # noqa: BLE001
            fails += 1
            print(f"  FAIL  {f.__name__}: {type(err).__name__} {str(err)[:600]}")
    print("E3 ITEM-COUNT CONFIGURATION: " + ("all pass" if not fails else f"{fails} failed"))
    sys.exit(1 if fails else 0)
