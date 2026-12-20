#!/usr/bin/env python3
"""The nested learner level, NEST, an option in E3's filter (estimator.run_filter(nest=...), set_nest, select_nest,
pick_nest, nest_claim, NEST_GRID_U, NEST_GRID_D): off, E3 is unchanged; on, its corners reduce exactly and its
invariants hold.

    python3 checks/test_e3_nest.py          # exit 1 if any test fails

The fixed world of checks/test_e3_format_offset.py (learners, components, items of both formats, a learner trait on
constructed answers; E3's model set by hand, forgetting pow (u 10, b 0.5)). Tests:

  OFF        nest None with no "nest" in m.meta, and (su2, sd2) = (0, 0), give E3's outputs exactly (byte for byte)
  META       the option set by set_nest runs the same code as nest=... in the call: outputs equal exactly
  CORNER-ONE (Hypothesis) sd2 0 is the single learner level, run_filter(re={"mode": "joint", "su2": su2, "sw2": 0,
             "rho": 0, "qu": 0}): P, m, v, J and the evidence history equal exactly
  CORNER-FO  (Hypothesis) su2 0 is the format offset, run_filter(format_offset=sd2): equal exactly, and the format
             levels' posterior variances equal exactly
  ONE-LABEL  (Hypothesis) with every answer given one format label, NEST at (su2, sd2) is the single level at
             su2 + sd2 (to 1e-10: the same algebra summed in another order)
  SHRINK     (Hypothesis) the shared level's posterior variance after each answer is <= the one before and <= su2;
             and (joint) each learner's final covariance is symmetric positive semidefinite with Var(u + d_f) <=
             su2 + sd2 in both formats
  CLAIMS     the option's output carries no "re" key (re_claim adds nothing: claims read the component posterior
             alone); nest_claim gives the shared level's mean and variance (the prior su2 before any answer)
  SELECT     select_nest returns a grid point, and pick_nest ties to the smaller su2 + sd2, then the smaller sd2
  GUARDS     the option refuses the random-effect option, the format offset, the graph prior, K16 loadings and a
             negative or non-finite variance
Prints pass or fail and differences only.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "checks"))
import e3_forgetting_laws as FL  # noqa: E402
import estimator as E  # noqa: E402
from test_e3_format_offset import world  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def same(o1, o2):
    return all(np.array_equal(o1[k], o2[k]) for k in ("P", "m", "v", "J")) and all(
        np.array_equal(o1["hist"][k], o2["hist"][k]) for k in ("q", "s"))


def one(su2):
    return {"mode": "joint", "su2": su2, "sw2": 0.0, "rho": 0.0, "qu": 0.0}


def prop(name, fn, cases, fixed):
    """fn(seed, *vals) -> (ok, note); Hypothesis over seeds and the sampled values, else the fixed cases."""
    try:
        from hypothesis import given, settings, strategies as hs

        @settings(max_examples=20, deadline=None)
        @given(hs.integers(0, 10 ** 6), hs.tuples(*[hs.sampled_from(c) for c in cases]))
        def p(seed, vals):
            ok, note = fn(seed, *vals)
            assert ok, note
        p()
        check(name, True, "Hypothesis, 20 examples")
    except AssertionError as ex:
        check(name, False, f"counterexample: {ex}")
    except ImportError:
        res = [fn(*c) for c in fixed]
        check(name, all(r[0] for r in res), f"hypothesis not installed: {len(fixed)} fixed cases")


def main() -> int:
    E.set_forgetting(FL.make("pow", u=10.0, b=0.5))
    at, m = world()
    y0 = at.y.copy()
    mc0 = np.asarray(at.ob.mc).copy()
    o0 = E.run_filter(at, m)
    oz = E.run_filter(at, m, nest={"su2": 0.0, "sd2": 0.0})
    check("OFF", same(o0, E.run_filter(at, m, nest=None)) and same(o0, oz) and "nest" not in oz)

    o1 = E.run_filter(at, m, nest={"su2": 0.1, "sd2": 0.05})
    m2 = E.Model(**{f: getattr(m, f) for f in m.__dataclass_fields__})
    m2.meta = dict(m.meta)
    E.set_nest(m2, 0.1, 0.05)
    o2 = E.run_filter(at, m2)
    check("META", same(o1, o2) and np.array_equal(o1["nest"]["hu"], o2["nest"]["hu"]))

    def answers(seed):
        rng = np.random.default_rng(seed)
        at.y[:] = (rng.random(at.n) < rng.uniform(0.3, 0.9)).astype(float)

    VARS = [0.0125, 0.05, 0.2, 1.0]
    FIX = [(s, v) for s in range(5) for v in VARS]

    def corner_one(seed, su2):
        answers(seed)
        a, b = E.run_filter(at, m, nest={"su2": su2, "sd2": 0.0}), E.run_filter(at, m, re=one(su2))
        ok = same(a, b) and np.array_equal(a["nest"]["hu"][:, :2], b["re"]["hu"][:, :2])
        return ok, f"seed {seed} su2 {su2} max |dP| {np.max(np.abs(a['P'] - b['P'])):.2e}"
    prop("CORNER-ONE", corner_one, [VARS], FIX)

    def corner_fo(seed, sd2):
        answers(seed)
        a, b = E.run_filter(at, m, nest={"su2": 0.0, "sd2": sd2}), E.run_filter(at, m, format_offset=sd2)
        ok = same(a, b) and np.array_equal(a["nest"]["hu"][:, 3], b["format_offset"]["hu"][:, 1])
        return ok, f"seed {seed} sd2 {sd2} max |dP| {np.max(np.abs(a['P'] - b['P'])):.2e}"
    prop("CORNER-FO", corner_fo, [VARS], FIX)

    def one_label(seed, su2, sd2):
        answers(seed)
        at.ob.mc = np.full(at.n, bool(seed % 2))
        try:
            a, b = E.run_filter(at, m, nest={"su2": su2, "sd2": sd2}), E.run_filter(at, m, re=one(su2 + sd2))
        finally:
            at.ob.mc = mc0.copy()
        d = max(float(np.max(np.abs(a[k] - b[k]))) for k in ("P", "m", "v", "J"))
        d = max(d, float(np.max(np.abs(a["hist"]["s"] - b["hist"]["s"]))))
        return d < 1e-10, f"seed {seed} ({su2}, {sd2}) max diff {d:.2e}"
    prop("ONE-LABEL", one_label, [VARS, VARS], [(s, u, d) for s in range(3) for u in VARS for d in VARS])

    oo = np.lexsort((np.arange(at.n), at.l))
    same_l = at.l[oo][1:] == at.l[oo][:-1]

    def shrink(seed, su2, sd2):
        answers(seed)
        hu = E.run_filter(at, m, nest={"su2": su2, "sd2": sd2})["nest"]["hu"]
        Pu = hu[:, 1][oo]
        ok = bool((Pu <= su2 + 1e-12).all() and (Pu[1:][same_l] <= Pu[:-1][same_l] + 1e-12).all())
        return ok, f"seed {seed} ({su2}, {sd2})"
    prop("SHRINK", shrink, [VARS, VARS], [(s, u, d) for s in range(3) for u in VARS for d in VARS])
    at.y[:] = y0

    # the joint covariance at the end of a run (read through the state _nest_init hands the filter)
    st = E._nest_init(at.nl, {"su2": 0.2, "sd2": 0.1}, at)
    orig = E._nest_init
    E._nest_init = lambda nl, ns, at_: st
    try:
        E.run_filter(at, m, nest={"su2": 0.2, "sd2": 0.1})
    finally:
        E._nest_init = orig
    Pc = st["Pc"]
    ev = np.linalg.eigvalsh(0.5 * (Pc + np.transpose(Pc, (0, 2, 1))))
    tot = np.maximum(Pc[:, 0, 0] + Pc[:, 1, 1] + 2 * Pc[:, 0, 1], Pc[:, 0, 0] + Pc[:, 2, 2] + 2 * Pc[:, 0, 2])
    check("SHRINK (joint)", bool(np.allclose(Pc, np.transpose(Pc, (0, 2, 1))) and (ev > -1e-12).all()
                                 and (tot <= 0.3 + 1e-12).all()), f"min eigenvalue {ev.min():.2e}")

    li = np.arange(at.nl)
    add_m, add_v = E.re_claim(o1, at, li, np.full(at.nl, 40.0 * E.DAY))
    nm, nv = E.nest_claim(o1, at, li, np.full(at.nl, 40.0 * E.DAY))
    pm, pv = E.nest_claim(o1, at, li, np.full(at.nl, -1.0))
    last = np.r_[np.flatnonzero(np.diff(at.l)), at.n - 1]
    check("CLAIMS", "re" not in o1 and not add_m.any() and not add_v.any()
          and np.array_equal(nm, o1["nest"]["hu"][last, 0]) and np.array_equal(nv, o1["nest"]["hu"][last, 1])
          and not pm.any() and bool(np.all(pv == 0.1)) and not E.nest_claim(o0, at, li, np.zeros(at.nl))[0].any())

    s, sc = E.select_nest(at, m, grid_u=(0.0, 0.05), grid_d=(0.0, 0.05))
    t1 = E.pick_nest({(0.0, 0.0): -0.5, (0.1, 0.0): -0.5, (0.0, 0.1): -0.5})
    t2 = E.pick_nest({(0.1, 0.0): -0.5, (0.0, 0.1): -0.5, (0.05, 0.05): -0.5})
    check("SELECT", s in sc and len(sc) == 4 and t1 == (0.0, 0.0) and t2 == (0.1, 0.0), f"chosen {s}")

    bad = 0
    for kw in ({"re": "EB"}, {"format_offset": 0.1}, {"graph": {"B": np.zeros((m.K, 2)), "w": 0.5}},
               {"loadings": E.k16_identity(len(m.a), 1)}):
        try:
            E.run_filter(at, m, nest={"su2": 0.1, "sd2": 0.1}, **kw)
        except NotImplementedError:
            bad += 1
    for ns in ({"su2": -0.1, "sd2": 0.1}, {"su2": 0.1, "sd2": float("nan")}):
        try:
            E.run_filter(at, m, nest=ns)
        except ValueError:
            bad += 1
    check("GUARDS", bad == 6, f"{bad} of 6 refused")

    fails = [n for n, ok in RESULTS if not ok]
    print(f"\n{len(RESULTS) - len(fails)} of {len(RESULTS)} pass" + (f"; FAIL: {', '.join(fails)}" if fails else ""))
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
