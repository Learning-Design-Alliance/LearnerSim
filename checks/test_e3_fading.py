#!/usr/bin/env python3
"""E3's fading read (D0090; estimator.calibrate(fading=..., fade_select=...), run_filter(fade_rate=...), FADE_RATES,
FADING_FIT, select_fade_rate, e3_fading, sites_at): the default when calibrate is given selection learners, and the lazy
read, byte for byte the code before, when it is not.

    python3 checks/test_e3_fading.py          # exit 1 if any test fails

Worlds: test_e3_pool_k16p's cal_world (Hypothesis draws the seed). The code before D0090 is estimator.py at the parent
of the commit that added FADE_RATES (HEAD while uncommitted). Tests:

  OFF       (Hypothesis) calibrate() with no selection learners, and fading=None, are the code before: every model field,
            m.meta, the filter's outputs and the evidence a claim reads. The one thing added is a note in m.meta's
            "calibrate_defaults", for the first and not the second, that old evidence does not fade
  ON        (Hypothesis) calibrate(fade_select=...) is the code before with FADING_FIT's settings given by hand, in every
            field, plus m.meta's "fade_rate" and "fading" (so its prior is of first_encounter 3); the rate is the best of FADE_RATES on the selection learners;
            E3_POOL_FADING is the same calibration; a rate by hand is kept
  PRIOR     first_encounter "default" is 3 with the fading read and 0 without it, and a number given wins; learners of one
            component at 0 get a note, and at 3 none; any other word raises
  LAW       (Hypothesis, over rates) run_filter(fade_rate=k) is run_filter under a law whose retention is raised to k,
            exactly, with and without decay_read, and so is the evidence a claim reads
  CORNERS   rate 1 is the filter without the option, byte for byte, and reports nothing; rate 0 is no forgetting
  MONOTONE  (Hypothesis) a claim's evidence never grows with a later claim time or with a larger rate
  TIES      a tie goes to the larger rate
  RESOLVE   "default" with selection learners is off, with one note, where the read was not read; "on" and a rate raise
            there; "on" without selection learners, an unknown word and a rate outside [0, 1] raise
  SAID      with no selection learners calibrate logs that forecasts do not fade (E3_FADING_NO_SELECT, None), once, and
            not when they are given, when fading is None or a rate, or when the read is set by hand
Prints pass or fail and differences only.
"""
from __future__ import annotations

import importlib.util
import pickle
import subprocess
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
sys.path.insert(0, str(MODEL))
sys.path.insert(0, str(ROOT / "checks"))
import e3_forgetting_laws as FL  # noqa: E402
import estimator as E  # noqa: E402
from test_e3_nest_default import as_att, as_ob, same, same_fields  # noqa: E402
from test_e3_pool_k16p import cal_world  # noqa: E402

RESULTS = []
Q = lambda *a: None  # noqa: E731


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def prop(name, fn, strat, n):
    """fn(seed, value) -> (ok, note), Hypothesis over seeds and strat's values."""
    from hypothesis import given, settings, strategies as hs

    @settings(max_examples=n, deadline=None, derandomize=True, database=None)
    @given(hs.integers(0, 10 ** 6), strat)
    def p(seed, v):
        ok, note = fn(seed, v)
        assert ok, note
    try:
        p()
        check(name, True, f"Hypothesis, {n} examples")
    except AssertionError as ex:
        check(name, False, f"counterexample: {str(ex)[:300]}")


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", "FADE_RATES = ", "--format=%H", "--", "model/estimator.py"],
                                  cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/estimator.py"], cwd=ROOT, text=True)
    assert "FADE_RATES = " not in src, "the earlier estimator holds the fading read"
    tmp = MODEL / "_estimator_pre_fading_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("estimator_pre_fading", tmp)
        mod = importlib.util.module_from_spec(spec)
        sys.modules["estimator_pre_fading"] = mod
        spec.loader.exec_module(mod)
    finally:
        tmp.unlink()
    return mod


class Scaled(FL.ACTR):
    """ACT-R's law with its retention raised to a power, in the filter and in a claim."""
    k = 1.0

    def r_rows(self, st, l, dt, t):
        return super().r_rows(st, l, dt, t) ** self.k

    def claim(self, hist, pp, ok, TT):
        return super().claim(hist, pp, ok, TT) ** self.k


def halves(ob):
    cut = np.median(np.unique(ob.l))
    return ob.subset(ob.l < cut), ob.subset(ob.l >= cut)


def times(at, seed):
    return np.arange(at.nl), np.random.default_rng(seed).uniform(0, 60, at.nl) * E.DAY


def main() -> int:
    from hypothesis import strategies as hs
    PRE = load_pre()

    def off(seed, how):
        ob, ic, mc, K = cal_world(seed)
        for Mod in (E, PRE):
            Mod.set_forgetting(None)
        mn, mp = E.calibrate(ob, ic, mc, K, log=Q, **how), PRE.calibrate(as_ob(PRE, ob), ic, mc, K, log=Q)
        said = mn.meta.pop("calibrate_defaults", None)
        if said != (None if how else [E.NO_SELECT_NOTE]):
            return False, f"seed {seed} {how}: notes {said}"
        ok, why = same_fields(mn, mp)
        at, ap = E.Att(ob), as_att(PRE, ob)
        on, op = E.run_filter(at, mn), PRE.run_filter(ap, mp)
        li, T = times(at, seed)
        ev = all(np.array_equal(a, b) for a, b in zip(E.sites_at(on, li, T, K), PRE.sites_at(op, li, T, K)))
        return ok and same(on, op) and set(on) == set(op) and ev, f"seed {seed} {how}: {why or 'the filter or a claim differs'}"
    prop("OFF", off, hs.sampled_from([{}, {"fading": None}]), 6)

    def on(seed, how):
        ob_all, ic, mc, K = cal_world(seed)
        ob, sel = halves(ob_all)
        for Mod in (E, PRE):
            Mod.set_forgetting(None)
        mp = PRE.calibrate(as_ob(PRE, ob), ic, mc, K, log=Q, **E.FADING_FIT)
        ats = E.Att(sel)
        mn = E.calibrate(ob, ic, mc, K, log=Q, **({"fading": .3} if how == "rate" else {"fade_select": ats, **(E.E3_POOL_FADING if how == "dict" else {})}))
        rate, how_set = mn.meta.pop("fade_rate"), mn.meta.pop("fading")
        ok, why = same_fields(mn, mp)
        if not ok:
            return False, f"seed {seed} {how}: {why}"
        if how == "rate":
            return rate == .3 and how_set == {"source": "by hand"}, f"seed {seed}: rate {rate} {how_set}"
        P = {k: np.clip(E.run_filter(ats, mn, fade_rate=k)["P"], 1e-9, 1 - 1e-9) for k in E.FADE_RATES}
        ll = {k: float((ats.y * np.log(p) + (1 - ats.y) * np.log(1 - p)).mean()) for k, p in P.items()}
        best = max(k for k in ll if ll[k] == max(ll.values()))
        return rate == best and how_set["scores"] == ll and how_set["n_rows"] == ats.n, f"seed {seed}: rate {rate}, best {best}"
    prop("ON", on, hs.sampled_from(["default", "dict", "rate"]), 6)

    ob_all, ic, mc, K = cal_world(7)
    E.set_forgetting(None)
    ob, sel = halves(ob_all)
    ats, lone = E.Att(sel), ob.subset(np.asarray(ob.k) == 0)
    fit = lambda o, **kw: E.calibrate(o, ic, mc, K, log=Q, **kw).meta                                          # noqa: E731
    bad = 0
    for v in ("on", "3"):
        try:
            fit(ob, first_encounter=v)
        except ValueError:
            bad += 1
    notes = [fit(lone).get("calibrate_defaults"), fit(lone, first_encounter=3).get("calibrate_defaults"), fit(ob).get("calibrate_defaults")]
    fe = [fit(ob, fade_select=ats)["first_encounter"], fit(ob, fading=.5)["first_encounter"], fit(ob)["first_encounter"], fit(ob, fading=None)["first_encounter"],
          fit(ob, fade_select=ats, first_encounter=0)["first_encounter"], fit(ob, first_encounter=2)["first_encounter"]]
    check("PRIOR", fe == [3, 3, 0, 0, 0, 2] and bad == 2 and E.one_component(lone) and not E.one_component(ob)
          and notes == [[E.NO_SELECT_NOTE, E.ONE_COMPONENT_NOTE], [E.NO_SELECT_NOTE], [E.NO_SELECT_NOTE]], f"{fe} {bad} {notes}")

    ob, ic, mc, K = cal_world(5)
    E.set_forgetting(None)
    m = E.calibrate(ob, ic, mc, K, log=Q, fading=.5)
    at = E.Att(ob)

    def law(seed, v):
        k, dec = v
        L = Scaled()
        L.k = k
        a = E.run_filter(at, m, fade_rate=k, decay_read=dec)
        li, T = times(at, seed)
        sa = E.sites_at(a, li, T, K)
        E.set_forgetting(L)
        try:
            b = E.run_filter(at, m, fade_rate=1.0, decay_read=dec)
            sb = E.sites_at(b, li, T, K)
        finally:
            E.set_forgetting(None)
        moved = k == 1.0 or not np.array_equal(a["P"], E.run_filter(at, m, fade_rate=1.0, decay_read=dec)["P"])
        return same(a, b) and all(np.array_equal(x, y) for x, y in zip(sa, sb)) and moved, f"rate {k}, decay_read {dec}"
    prop("LAW", law, hs.tuples(hs.sampled_from([0.0, .1, .25, .37, .5, .9, 1.0]), hs.booleans()), 12)

    bare = pickle.loads(pickle.dumps(m))
    bare.meta.pop("fade_rate")
    o1, o0 = E.run_filter(at, m, fade_rate=1.0), E.run_filter(at, bare)
    zero = E.run_filter(at, m, fade_rate=0.0)
    E.set_forgetting(FL.make("none"))
    try:
        none = E.run_filter(at, bare)
    finally:
        E.set_forgetting(None)
    check("CORNERS", same(o1, o0) and set(o1) == set(o0) and "fade_rate" not in o1 and zero["fade_rate"] == 0.0
          and all(np.array_equal(zero[k], none[k]) for k in ("P", "m", "v", "J")) and E.run_filter(at, m)["fade_rate"] == .5)

    def monotone(seed, v):
        k, more, later = v
        li, T = times(at, seed)
        o = E.run_filter(at, m, fade_rate=k)
        last = T + 61 * E.DAY + at.t.max()                    # after every answer: the same evidence, only older
        q0, _, n0 = E.sites_at(o, li, last, K)
        q1, _, n1 = E.sites_at(o, li, last + later * E.DAY, K)
        q2, _, _ = E.sites_at({**o, "fade_rate": min(1.0, k + more)}, li, last, K)
        return bool(np.array_equal(n0, n1) and np.all(q1 <= q0) and np.all(q2 <= q0) and np.all(q0 >= 0)), f"rate {k} + {more}, {later} days later"
    prop("MONOTONE", monotone, hs.tuples(hs.floats(0, 1), hs.floats(0, 1), hs.floats(0, 400)), 25)

    keep = E.run_filter
    E.run_filter = lambda a, m_, fade_rate, **kw: {"P": np.full(a.n, .7 if fade_rate in (.5, .1) else .5)}
    try:
        y = at.y.copy()
        at.y[:] = 1.0
        tie = E.select_fade_rate(at, m)[0]
        at.y[:] = y
    finally:
        E.run_filter = keep
    check("TIES", tie == .5, f"rate {tie}")

    S, bad, res = at, [], []
    for kw in ({"decay_read": True}, {"gap_term": "step+dose"}, {"lik": True}, {"graph": {"B": 0}}, {"loadings_tau": .15}, {"item_unc": "ab"}, {"units": [0]},
               {"practice": [0]}, {"nest": "on"}, {"nest": {"su2": .1, "sd2": 0.}}, {"stage2": "mml"}, {"cycles": 2}):
        spec, nt = E.e3_fading("default", S, **kw)
        res.append(spec is None and len(nt) == 1 and nt[0].startswith("fading off") and E.e3_fading("default", None, **kw) == (None, [])      # their own reason is said elsewhere, or set by hand
                   and E.e3_fading(None, None, **kw) == (None, []))
        bad += [("on", S, kw), (.5, None, kw)]
    bad += [("on", None, {}), ("yes", S, {}), (1.5, None, {}), (-.1, None, {}), (float("nan"), None, {}), (True, None, {})]
    raised = []
    for f, s, kw in bad:
        try:
            E.e3_fading(f, s, **kw)
            raised.append(False)
        except ValueError:
            raised.append(True)
    plain = E.e3_fading("default", S, nest="default") == ("select", []) == E.e3_fading("on", S) and E.e3_fading(0, None) == (0.0, [])
    check("RESOLVE", all(res) and all(raised) and plain and len(E.e3_fading(None, S)[1]) == 1
          and E.e3_fading("default", None) == (None, [E.NO_SELECT_NOTE]), f"{res} {raised} {plain}")

    ob, ic, mc, K = cal_world(6)
    cal, sel = halves(ob)
    said = {}
    for nm, kw in (("none", {}), ("given", {"fade_select": E.Att(sel)}), ("off", {"fading": None}), ("rate", {"fading": .5}), ("by hand", {"decay_read": True})):
        L = []
        E.calibrate(cal, ic, mc, K, log=lambda *a: L.append(" ".join(map(str, a))), **kw)
        said[nm] = sum("E3_FADING_NO_SELECT" in x for x in L)
    check("SAID", E.E3_FADING_NO_SELECT is None and said == {"none": 1, "given": 0, "off": 0, "rate": 0, "by hand": 0}, str(said))

    fails = [n for n, ok in RESULTS if not ok]
    print(f"\n{len(RESULTS) - len(fails)} of {len(RESULTS)} pass" + (f"; FAILED: {fails}" if fails else ""))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
