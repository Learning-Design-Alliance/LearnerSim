#!/usr/bin/env python3
"""How calibrate sets E3's nested learner level (estimator.calibrate(nest=..., nest_select=...), E3_NEST, NEST_DEFAULT,
NEST_OFF, E3_BEFORE_NEST, E3_WITH_NEST, claim_level, CLAIM_LEVEL). The level is off by default (D0090). nest="on" is
D0080's default, byte for byte: NEST on for the model calibrate returns, at the variances select_nest picks on
selection learners, else at NEST_DEFAULT, with claims that add the shared level.

    python3 checks/test_e3_nest_default.py          # exit 1 if any test fails

Worlds: test_e3_pool_k16p's cal_world (E3's own law, skewed item exposure; Hypothesis draws the seed) for calibrate,
and test_e3_format_offset's fixed world (both answer formats, a learner trait on constructed answers) for the filter
and the claims. Tests:

All with fading=None, so that only the level is compared (the fading read has checks/test_e3_fading.py).

  IDENTITY   (Hypothesis) calibrate(nest=None) is the calibrate before D0080 (estimator.py at the parent of the commit
             that added NEST_DEFAULT; HEAD while uncommitted), byte for byte: every model field, m.meta, and
             run_filter's P, m, v, J and evidence history on the model; E3_BEFORE_NEST and E3_EARLIER likewise
  DEFAULT    (Hypothesis) calibrate() is calibrate(nest=None) and the calibrate() before D0080, byte for byte: every field,
             m.meta and the filter. With nest_select it differs only by a note that the learners were not used
  ON         (Hypothesis) calibrate(nest="on") equals calibrate(nest=None) in every field but m.meta's "nest" and
             "nest_default" (NEST is set on the finished model); m.meta["nest"] is NEST_DEFAULT (source "fallback"); with
             nest_select it is pick_nest of select_nest on those learners (source "select"), and run_filter on that model
             equals run_filter(nest=those variances) on the model without it, exactly
  ON-D0080   (Hypothesis) calibrate(nest="on") is the calibrate() before D0090 (estimator.py at the parent of the commit
             that added E3_NEST; HEAD while uncommitted), byte for byte, with and without nest_select; E3_WITH_NEST likewise
  OFF        run_filter(nest=NEST_OFF) on a model with NEST on is E3 on the model without NEST, byte for byte
  CORNER-ONE (Hypothesis) a model with NEST on, at sd2 0, runs the single learner level (re joint, sw2 0) exactly
  CORNER-FO  (Hypothesis) a model with NEST on, at su2 0, runs the format offset exactly
  SHRINK     (Hypothesis) the default claim rule's added variance lies in [0, su2] and never grows with the claim time
             for a learner; before any answer it is su2 with mean 0
  CLAIM-MONO (Hypothesis) the default claim rule adds nest_claim's level exactly ("component" adds nothing, a run without
             NEST adds re_claim's); the claim probability P(s^ > cut) rises with the added mean and, for a claim
             above its cut on average, falls as the added variance rises
  RESOLVE    "default" is off with no note, beside every option; "on" resolves to off with a note under the graph prior,
             K16, item variances, a grading likelihood and the gap term; variances set by hand where NEST is not built
             raise, and so does an unknown word; at run time a NEST turned on by "on" beside the format offset, the
             random-effect option or K16 resolves to off (out["nest_off"]) and equals that option on the model
             without NEST, while variances set by hand there still raise
  GRID       NEST_DEFAULT is a point of select_nest's grid, and NEST_OFF is E3's corner
Prints pass or fail and differences only.
"""
from __future__ import annotations

import copy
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
import e3_core as GS  # noqa: E402
import e3_forgetting_laws as FL  # noqa: E402
import estimator as E  # noqa: E402
from test_e3_format_offset import world  # noqa: E402
from test_e3_pool_k16p import cal_world  # noqa: E402

RESULTS = []
Q = lambda *a: None  # noqa: E731


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def same(o1, o2):
    return all(np.array_equal(o1[k], o2[k]) for k in ("P", "m", "v", "J")) and all(
        np.array_equal(o1["hist"][k], o2["hist"][k]) for k in ("q", "s", "key", "t"))


def one(su2):
    return {"mode": "joint", "su2": su2, "sw2": 0.0, "rho": 0.0, "qu": 0.0}


def prop(name, fn, cases, fixed, n=12):
    """fn(seed, *vals) -> (ok, note); Hypothesis over seeds and the sampled values, else the fixed cases."""
    try:
        from hypothesis import given, settings, strategies as hs

        @settings(max_examples=n, deadline=None, derandomize=True, database=None)
        @given(hs.integers(0, 10 ** 6), hs.tuples(*[hs.sampled_from(c) for c in cases]))
        def p(seed, vals):
            ok, note = fn(seed, *vals)
            assert ok, note
        p()
        check(name, True, f"Hypothesis, {n} examples")
    except AssertionError as ex:
        check(name, False, f"counterexample: {str(ex)[:300]}")
    except ImportError:
        res = [fn(*c) for c in fixed]
        check(name, all(r[0] for r in res), f"hypothesis not installed: {len(fixed)} fixed cases")


def load_pre(mark, name):
    """estimator.py before the commit that added the line starting with mark (its parent; HEAD while uncommitted):
    "NEST_DEFAULT = " for D0080, "E3_NEST = " for D0090."""
    add = subprocess.check_output(["git", "log", "-S", mark, "--format=%H", "--", "model/estimator.py"],
                                  cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/estimator.py"], cwd=ROOT, text=True)
    assert mark not in src, f"the earlier estimator holds {mark}"
    tmp = MODEL / f"_{name}_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location(name, tmp)
        mod = importlib.util.module_from_spec(spec)
        sys.modules[name] = mod
        spec.loader.exec_module(mod)
    finally:
        tmp.unlink()
    return mod


def same_fields(m1, m2, meta=True):
    for f in ("a", "b", "c", "d", "a_ref", "b_ref"):
        if not np.array_equal(getattr(m1, f), getattr(m2, f)):
            return False, f
    if not (m1.beta == m2.beta and m1.c_cr == m2.c_cr and m1.d_cr == m2.d_cr):
        return False, "beta or the CR asymptotes"
    for f in ("W", "D", "mu"):
        if not np.array_equal(getattr(m1.prior, f), getattr(m2.prior, f)):
            return False, f"prior.{f}"
    if pickle.dumps(m1.bkt) != pickle.dumps(m2.bkt) or pickle.dumps(m1.elo_c) != pickle.dumps(m2.elo_c):
        return False, "bkt or elo"
    if meta and pickle.dumps(m1.meta) != pickle.dumps(m2.meta):
        return False, f"meta {sorted(m1.meta)} vs {sorted(m2.meta)}"
    return True, ""


def as_ob(Mod, ob):
    return Mod.Obs(ob.l, ob.i, ob.k, ob.y, ob.t, ob.mc, ob.help, ob.S, ob.gap)


def as_att(Mod, ob):
    return Mod.Att(as_ob(Mod, ob))


def main() -> int:
    PRE = load_pre("NEST_DEFAULT = ", "estimator_pre_nest_default")
    PRE89 = load_pre("E3_NEST = ", "estimator_pre_nest_off")

    # IDENTITY: nest=None, E3_BEFORE_NEST and E3_EARLIER against the estimator before D0080
    def identity(seed):
        ob, ic, mc, K = cal_world(seed)
        for Mod in (E, PRE):
            Mod.set_forgetting(None)
        pairs = ((dict(nest=None, fading=None), {}), (E.E3_BEFORE_NEST, {}),
                 (E.E3_EARLIER, {"item_pool": "centre", "loadings_tau": None}))
        for kw_now, kw_pre in pairs:
            mn = E.calibrate(ob, ic, mc, K, log=Q, **kw_now)
            mp = PRE.calibrate(ob, ic, mc, K, log=Q, **kw_pre)
            ok, why = same_fields(mn, mp)
            if not ok:
                return False, f"seed {seed} {kw_now}: {why}"
            if not same(E.run_filter(E.Att(ob), mn), PRE.run_filter(as_att(PRE, ob), mp)):
                return False, f"seed {seed} {kw_now}: run_filter differs"
        return True, ""
    prop("IDENTITY", lambda seed, _: identity(seed), [(0,)], [(s, 0) for s in (1, 2, 3)], n=5)

    # DEFAULT: off, and the calibration before D0080
    def default(seed, use_sel):
        ob, ic, mc, K = cal_world(seed)
        for Mod in (E, PRE):
            Mod.set_forgetting(None)
        md = E.calibrate(ob, ic, mc, K, log=Q, fading=None, nest_select=E.Att(ob) if use_sel else None)
        if use_sel:
            nt = md.meta.pop("calibrate_defaults")
            if len(nt) != 1 or "nest_select is not used" not in nt[0]:
                return False, f"seed {seed}: notes {nt}"
        for what, m in (("nest=None", E.calibrate(ob, ic, mc, K, log=Q, nest=None, fading=None)), ("before D0080", PRE.calibrate(as_ob(PRE, ob), ic, mc, K, log=Q))):
            ok, why = same_fields(md, m)
            if not ok:
                return False, f"seed {seed}: not {what} ({why})"
        return "nest" not in md.meta and "nest" not in E.run_filter(E.Att(ob), md), "the default model has NEST"
    prop("DEFAULT", default, [(False, True)], [(s, u) for s in (1, 2) for u in (False, True)], n=6)

    # ON-D0080: nest="on" is the default before D0090
    def on_d0080(seed, use_sel):
        ob, ic, mc, K = cal_world(seed)
        for Mod in (E, PRE89):
            Mod.set_forgetting(None)
        mp = PRE89.calibrate(as_ob(PRE89, ob), ic, mc, K, log=Q, nest_select=as_att(PRE89, ob) if use_sel else None)
        for kw in ({"nest": "on"}, E.E3_WITH_NEST):
            mn = E.calibrate(ob, ic, mc, K, log=Q, nest_select=E.Att(ob) if use_sel else None, **kw)
            ok, why = same_fields(mn, mp)
            if not ok or "nest" not in mn.meta:
                return False, f"seed {seed} {kw}: {why or 'NEST is not on'}"
            if not same(E.run_filter(E.Att(ob), mn), PRE89.run_filter(as_att(PRE89, ob), mp)):
                return False, f"seed {seed} {kw}: run_filter differs"
        return True, ""
    prop("ON-D0080", on_d0080, [(False, True)], [(1, False), (2, True)], n=4)

    # ON: the fallback and the selection
    def on(seed, use_sel):
        ob_all, ic, mc, K = cal_world(seed)
        half = np.median(np.unique(ob_all.l))
        ob, sel_ob = ob_all.subset(ob_all.l < half), ob_all.subset(ob_all.l >= half)   # calibration, selection learners
        E.set_forgetting(None)
        m0 = E.calibrate(ob, ic, mc, K, log=Q, nest=None, fading=None)
        if use_sel:
            sel = E.Att(sel_ob)
            md = E.calibrate(ob, ic, mc, K, log=Q, nest="on", nest_select=sel)
            best, _ = E.select_nest(sel, m0)
            want, src = {"su2": best[0], "sd2": best[1]}, "select"
        else:
            md = E.calibrate(ob, ic, mc, K, log=Q, nest="on")
            want, src = E.NEST_DEFAULT, "fallback"
        ok, why = same_fields(md, m0, meta=False)
        rest = {k: v for k, v in md.meta.items() if k not in ("nest", "nest_default")}
        if not ok or pickle.dumps(rest) != pickle.dumps(m0.meta):
            return False, f"seed {seed}: calibration moved ({why})"
        if md.meta["nest"] != want or md.meta["nest_default"]["source"] != src:
            return False, f"seed {seed}: {md.meta['nest']} {md.meta['nest_default']['source']}, want {want} {src}"
        at = E.Att(ob)
        if not same(E.run_filter(at, md), E.run_filter(at, m0, nest=want)):
            return False, f"seed {seed}: the model's filter is not NEST at its variances"
        return True, ""
    prop("ON", on, [(False, True)], [(s, u) for s in (1, 2) for u in (False, True)], n=6)

    E.set_forgetting(FL.make("pow", u=10.0, b=0.5))
    at, m0 = world()

    def _marked(ns):
        m = copy.deepcopy(m0)
        m.meta["nest"] = dict(ns)
        m.meta["nest_default"] = {"source": "select"}
        return m

    md = E._apply_nest(copy.deepcopy(m0), "fallback", [], None)
    check("OFF", same(E.run_filter(at, md, nest=E.NEST_OFF), E.run_filter(at, m0)) and
          "nest" not in E.run_filter(at, md, nest=E.NEST_OFF) and "nest" in E.run_filter(at, md))

    grid = [v for v in E.NEST_GRID_U if v > 0]
    prop("CORNER-ONE", lambda s, su2: (same(E.run_filter(at, _marked({"su2": su2, "sd2": 0.0})),
                                            E.run_filter(at, m0, re=one(su2))), f"su2 {su2}"),
         [grid], [(0, v) for v in grid])
    prop("CORNER-FO", lambda s, sd2: (same(E.run_filter(at, _marked({"su2": 0.0, "sd2": sd2})),
                                           E.run_filter(at, m0, format_offset=sd2)), f"sd2 {sd2}"),
         [grid], [(0, v) for v in grid])

    def shrink(seed, su2, sd2):
        m = _marked({"su2": su2, "sd2": sd2})
        o = E.run_filter(at, m)
        rng = np.random.default_rng(seed)
        li = np.arange(at.nl)
        T0 = rng.uniform(0, 5, at.nl) * E.DAY
        prev = None
        for step in range(6):
            T = T0 + step * 6.0 * E.DAY
            am, av = E.claim_level(o, at, li, T)
            if not (np.all(av >= 0) and np.all(av <= su2 + 1e-15)):
                return False, f"variance outside [0, su2] at step {step}"
            if prev is not None and np.any(av > prev + 1e-15):
                return False, f"variance grew at step {step}"
            prev = av
        am, av = E.claim_level(o, at, li, np.full(at.nl, -1.0))
        return bool(not am.any() and np.all(av == su2)), "prior before any answer"
    prop("SHRINK", shrink, [grid, [0.0] + grid], [(0, u, d) for u in grid for d in (0.0, .1)])

    def claim_mono(seed, su2, sd2):
        m = _marked({"su2": su2, "sd2": sd2})
        o = E.run_filter(at, m)
        rng = np.random.default_rng(seed)
        li = np.arange(at.nl)
        T = rng.uniform(0, 40, at.nl) * E.DAY
        am, av = E.claim_level(o, at, li, T)
        nm, nv = E.nest_claim(o, at, li, T)
        cm, cv = E.claim_level(o, at, li, T, rule="component")
        ro = E.run_filter(at, m0, re=one(su2))
        rm, rv = E.claim_level(ro, at, li, T)
        qm, qv = E.re_claim(ro, at, li, T)
        if not (np.array_equal(am, nm) and np.array_equal(av, nv) and not cm.any() and not cv.any()
                and np.array_equal(rm, qm) and np.array_equal(rv, qv)):
            return False, "the default rule is not nest_claim (or component, re_claim)"
        k = np.zeros(at.nl, np.int64)
        base_m, base_v = rng.normal(0, 1, at.nl), rng.uniform(.05, 1, at.nl)
        cut = 0.0
        P = [E.gauss_summary(m, base_m + s, base_v + av, k, cut)["P"] for s in (-.5, 0.0, .5)]
        if not (np.all(P[0] <= P[1]) and np.all(P[1] <= P[2])):
            return False, "P(claim) does not rise with the added mean"
        above = base_m + am > E.ref_cut(m, cut, k)
        Pa = E.gauss_summary(m, base_m + am, base_v, k, cut)["P"]
        Pb = E.gauss_summary(m, base_m + am, base_v + av + .1, k, cut)["P"]
        return bool(np.all(Pb[above] <= Pa[above] + 1e-15)), "P(claim) above the cut rises with the added variance"
    prop("CLAIM-MONO", claim_mono, [grid, [0.0] + grid], [(0, u, d) for u in grid for d in (0.0, .1)])

    # RESOLVE
    notes = []
    for kw in ({"graph": {"B": np.zeros((2, 1)), "w": .5}}, {"loadings_tau": .15}, {"item_unc": "ab"},
               {"lik": True}, {"gap_term": "step+dose"}):
        lik = kw.pop("lik", False)
        spec, nt = E.e3_nest_default("on", None, lik=lik, **kw)
        notes.append(spec is None and len(nt) == 1 and nt[0].startswith("nest off"))
        notes.append(E.e3_nest_default("default", None, lik=lik, **kw) == (None, []))
    raised = []
    for kw in ({"graph": {"B": np.zeros((2, 1)), "w": .5}}, {"loadings_tau": .15}, {"item_unc": "ab"}):
        try:
            E.e3_nest_default({"su2": .1, "sd2": 0.0}, None, **kw)
            raised.append(False)
        except ValueError:
            raised.append(True)
    for word in ("off", "select", ""):
        try:
            E.e3_nest_default(word)
            raised.append(False)
        except ValueError:
            raised.append(True)
    ok_defaults = (E.e3_nest_default("on") == ("fallback", []) and E.e3_nest_default("on", nest_select=at) == ("select", [])
                   and E.e3_nest_default(None) == (None, []) and E.e3_nest_default("default") == (None, []))
    rt = []
    for kw in ({"format_offset": .1}, {"re": one(.1)}):
        o = E.run_filter(at, md, **kw)
        rt.append("nest_off" in o and "nest" not in o and same(o, E.run_filter(at, m0, **kw)))
        try:
            E.run_filter(at, md, nest=E.NEST_DEFAULT, **kw)
            rt.append(False)
        except NotImplementedError:
            rt.append(True)
    lo = E.k16_identity(len(m0.a), at.S.shape[1])
    o = E.run_filter(at, md, loadings=lo)
    ol = E.run_filter(at, m0, loadings=lo)       # K16's run keeps no evidence history: compare its forecasts
    rt.append("nest_off" in o and all(np.array_equal(o[k], ol[k]) for k in ("P", "m", "v", "J")))
    check("RESOLVE", all(notes) and all(raised) and ok_defaults and all(rt),
          f"notes {notes} raised {raised} defaults {ok_defaults} run time {rt}")

    check("GRID", E.NEST_DEFAULT["su2"] in E.NEST_GRID_U and E.NEST_DEFAULT["sd2"] in E.NEST_GRID_D
          and E.NEST_OFF == {"su2": 0.0, "sd2": 0.0} and E.CLAIM_LEVEL == "shared" and E.E3_NEST is None)

    bad = [n for n, ok in RESULTS if not ok]
    print(f"\n{len(RESULTS) - len(bad)} of {len(RESULTS)} pass" + (f"; FAILED: {bad}" if bad else ""))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
