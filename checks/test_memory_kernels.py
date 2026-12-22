#!/usr/bin/env python3
"""The memory kernels against their one source, their contracts, their proved relations and the executable Lean.

`model/memory_kernels.py` and `formal/LearnerSimBridge/MemoryKernels.lean` are printed from one tree per kernel
(`formal/bridge/memory_spec.py`), whose ℝ form is the body of the proved definition in
`formal/supports/LearnerSimSpec/Memory.lean`. These tests are the second check on each line of the kernels:

  - test_generated       the committed Python and Lean are the printed text, and each ℝ text is in Memory.lean
  - test_contracts       each kernel's pre/postconditions (its docstring) hold on Hypothesis draws, as doubles, with
                         no tolerance; a bound rounding can break says so in ulps (le_ulps), never with 1e-9
  - test_relations       the proved relations between calls (ret_antitone, factor_mul, setRet_fall_eq), in floats
  - test_world_glue      world.py's memory functions are the spec's composition of the kernels, bit for bit, on a
                         real world: decay_to is Memory.decayTo (g9Decay, compStep, famStep), the M1 event is
                         Memory.event, _g9_add is Memory.g9Add, space is Memory.space (the code around the kernels:
                         masks, arguments, which cells, in what order)
  - test_bridge          the Lean kernels, compiled and run (`memory-bridge`), give the Python's doubles on the same
                         inputs: bit for bit, or, for a kernel that calls exp (libm's exp and numpy's vector exp may
                         differ in the last place), within that ulp carried through the formula (BRIDGE_BOUND)

    python3 checks/test_memory_kernels.py      # exit 1 on a failure; the bridge needs Lean (formal/lean-toolchain)

Without a Lean toolchain test_bridge reports SKIP and passes, unless BRIDGE_REQUIRED=1 (CI's formal job sets it).
"""
from __future__ import annotations

import math
import os
import shutil
import struct
import subprocess
import sys
import traceback
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, assume, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
sys.path.insert(0, str(ROOT / "formal" / "bridge"))
import copy  # noqa: E402
import functools  # noqa: E402

import memory_kernels as MK  # noqa: E402
import memory_spec as SPEC  # noqa: E402
import generate as GEN  # noqa: E402

SET = settings(max_examples=300, deadline=None, derandomize=True, database=None,
               suppress_health_check=[HealthCheck.too_slow, HealthCheck.filter_too_much])
# The bridge's bound per kernel, in units in the last place. 0 is bit for bit; exp's kernels allow 1 (numpy's vector
# exp against the C library's, on the same double). A wider bound is a weakening and says why here.
# exp is the only operation whose result may differ (the C library's against numpy's vector exp, 1 ulp). In ret that
# is the result. In new_s it is Rt, and 1 - Rt cancels when Rt is near 1 (a same-day event), so the bound is Rt's ulp
# carried through the formula's sensitivity to Rt: S (m - 1) / (1 - e^-1) after a later success, T1 AS otherwise.
def _new_s_bound(a, y):
    if not a["seen"] or (a["success"] and not a["succ"]):
        return 0
    sens = a["S"] * (a["m"] - 1) / (1 - math.exp(-1)) if a["success"] else a["T1"] * a["AS"]
    rt = math.exp(-max(a["cal"] - a["tev"], 0) / max(a["S"], a["eps"]))
    return 1 + math.ceil(sens * math.ulp(rt) / math.ulp(y))


BRIDGE_BOUND = {"ret": lambda a, y: 1, "new_s": _new_s_bound}   # ulps; every other kernel 0 (bit for bit)
KERNEL = {k.name: k for k in SPEC.KERNELS}


def ulps(a: float, b: float) -> int:
    """Distance between two doubles in representable steps (NaN equals NaN; +0 and -0 are 0 apart)."""
    if math.isnan(a) or math.isnan(b):
        return 0 if math.isnan(a) and math.isnan(b) else 1 << 62

    def key(x):
        i = struct.unpack("<q", struct.pack("<d", x))[0]
        return i if i >= 0 else -(i & 0x7FFFFFFFFFFFFFFF)
    return abs(key(a) - key(b))


def bits(x: float) -> int:
    return struct.unpack("<Q", struct.pack("<d", float(x)))[0]


def _strategy(k):
    parts = {}
    for v in k.params:
        if v.kind == "bool":
            parts[v.name] = st.booleans()
        else:
            lo, hi = k.dom[v.name]
            parts[v.name] = st.just(float(lo)) if lo == hi else \
                st.one_of(st.sampled_from([float(lo), float(hi)]), st.floats(lo, hi, allow_nan=False))
    return st.fixed_dictionaries(parts)


def _ns(args, ret=None):
    ns = {"math": math, "np": np, "le_ulps": MK.le_ulps, **args}
    if ret is not None:
        ns["__return__"] = ret
    return ns


# ------------------------------------------------------------------------------------------------ the tests
def test_generated():
    bad = GEN.check()
    assert not bad, bad


def _contract_test(k):
    @SET
    @given(args=_strategy(k))
    def t(args):
        for c in k.pre:
            assume(eval(c, _ns(args)))                                     # noqa: S307 (our own spec text)
        r = float(getattr(MK, k.name)(**args))
        for c in k.post:
            assert eval(c, _ns(args, r)), (k.name, c, args, r)          # noqa: S307
    t.__name__ = f"contracts_{k.name}"
    return t


def test_contracts():
    failed = []
    for k in SPEC.KERNELS:
        try:
            _contract_test(k)()
        except AssertionError as e:
            failed.append(str(e)[:400])
    assert not failed, failed


@SET
@given(cal=st.floats(-10, 3000), dt=st.floats(0, 3000), tev=st.floats(0, 2000), S=st.floats(1e-12, 1e4))
def test_ret_antitone(cal, dt, tev, S):
    """Memory.ret_antitone in floats, on the vector path world.py runs: a later time never has a higher ret."""
    r = MK.ret(np.array([cal, cal + dt]), np.array([tev, tev]), np.array([S, S]), 1e-9)
    assert r[1] <= r[0], (cal, dt, tev, S, r)


@SET
@given(a=st.floats(0, 300), b=st.floats(0, 300), c=st.floats(0, 300), h=st.floats(0.01, 1000))
def test_factor_mul(a, b, c, h):
    """Memory.factor_mul: factor(a, b) factor(b, c) = factor(a, c) over ℝ; in floats, within 4 ulps (two roundings in
    each factor and one in the product)."""
    a, b, c = sorted((a, b, c))
    lhs = float(MK.factor(a, b, h) * MK.factor(b, c, h))
    rhs = float(MK.factor(a, c, h))
    assert ulps(lhs, rhs) <= 4, (a, b, c, h, lhs, rhs, ulps(lhs, rhs))


@SET
@given(theta=st.floats(-3, 3), lo=st.floats(-3, 3), L=st.floats(-3, 6), G=st.floats(0, 5), ret=st.floats(0, 1),
       new=st.floats(0, 1))
def test_set_ret_fall_eq(theta, lo, L, G, ret, new):
    """Memory.setRet_fall_eq: away from the clip a fall moves theta by exactly d = G (new - ret), in floats the
    rounded sum theta + d."""
    d = G * (new - ret)
    assume(d < 0 and theta + d >= min(theta, lo))
    assert float(MK.set_ret_theta(theta, lo, L, G, ret, new)) == theta + d


def test_relations():
    test_ret_antitone()
    test_factor_mul()
    test_set_ret_fall_eq()


@functools.lru_cache(maxsize=None)
def _world(seed: int, days: int):
    import world as W
    w = W.build(seed)
    for _ in range(days):
        W.school_day(w)
    for key in w.log:
        w.log[key] = []
    return w


GLUE = settings(max_examples=12, deadline=None, derandomize=True, database=None,
                suppress_health_check=[HealthCheck.too_slow])


@GLUE
@given(seed=st.integers(0, 1), days=st.sampled_from((4, 12)), extra=st.one_of(st.floats(0.25, 400.0),
       st.sampled_from([1.0, 30.0, 2000.0])))
def _glue_decay(seed, days, extra):
    import world as W
    w0 = _world(seed, days)
    dc = float(w0.decay_cal)
    cal = dc + extra
    th, G, ret, fam = w0.theta, w0.g9_G, w0.g9_ret, w0.fam
    pos = G > 0                                                           # Memory.g9Decay
    newr = np.minimum(ret, MK.ret(cal, w0.g9_tev, w0.g9_S, 1e-9))
    th1 = np.where(pos, MK.set_ret_theta(th, w0.theta0, w0.limit(), G, ret, newr), th)
    ret1 = np.where(pos, newr, ret)
    lp = w0.last_prac
    used = lp >= 0
    tp, tn = np.maximum(0, dc - lp), np.maximum(0, cal - lp)
    f = MK.factor(tp, tn, w0.half)                                        # Memory.compStep
    F = MK.floor_of(w0.theta0, w0.peak, W.FLOOR_FRAC)
    above = used & (F < th1)
    G2 = np.where(above, G * f, G)
    th2 = np.where(above, MK.toward(F, th1, f), th1)
    ff = MK.factor(tp, tn, W.FAM_HALF_X * w0.half)                       # Memory.famStep
    Ff = MK.fam_floor(W.FLOOR_FRAC, W.ROLE_FLOOR_FAM, w0.fam_peak)
    fam2 = np.where(used & (Ff < fam), MK.toward(Ff, fam, ff), fam)
    w = copy.deepcopy(w0)
    W.decay_to(w, cal)
    for name, want in (("theta", th2), ("g9_G", G2), ("g9_ret", ret1), ("fam", fam2)):
        assert np.array_equal(getattr(w, name), want), (name, extra)
    assert w.decay_cal == cal
    w2 = copy.deepcopy(w)
    W.decay_to(w2, cal - 0.5)                                             # not past the clock: nothing moves
    assert np.array_equal(w2.theta, w.theta) and np.array_equal(w2.fam, w.fam) and w2.decay_cal == cal


@GLUE
@given(seed=st.integers(0, 1), days=st.sampled_from((4, 12)), k=st.integers(0, 7),
       kinds=st.lists(st.sampled_from([0, 1, 2]), min_size=1, max_size=40), late=st.floats(0, 30))
def _glue_event(seed, days, k, kinds, late):
    import world as W
    w0 = _world(seed, days)
    n = min(len(kinds), w0.theta.shape[0])
    i = np.arange(n)
    kk = np.full(n, k)
    kind = np.array(kinds[:n])
    cal = float(w0.decay_cal) + late
    S, tev, seen, succ = w0.g9_S[i, k], w0.g9_tev[i, k], w0.g9_seen[i, k], w0.g9_succ[i, k]
    success = kind == 1                                                   # Memory.event
    wantS = MK.new_s(S, tev, cal, seen, succ, success, 1e-9, W.G9_T1, W.G9_M1_S1, W.G9_M1_M, W.G9_R102_AS)
    wantT = MK.set_ret_theta(w0.theta[i, k], w0.theta0[i, k], w0.limit()[i, k], w0.g9_G[i, k], w0.g9_ret[i, k], 1.0)
    w = copy.deepcopy(w0)
    W._g9_event(w, i, kk, kind, np.full(n, 0.5), cal)
    assert np.array_equal(w.g9_S[i, k], wantS)
    assert np.array_equal(w.theta[i, k], wantT)
    assert (w.g9_ret[i, k] == 1).all() and (w.g9_tev[i, k] == cal).all() and w.g9_seen[i, k].all()
    assert np.array_equal(w.g9_succ[i, k], succ | success)
    others = np.ones(w.theta.shape, bool)
    others[i, k] = False
    assert np.array_equal(w.g9_S[others], w0.g9_S[others]) and np.array_equal(w.theta[others], w0.theta[others])


@GLUE
@given(seed=st.integers(0, 1), days=st.sampled_from((4, 12)), k=st.integers(0, 7),
       dgs=st.lists(st.floats(-0.2, 0.5), min_size=1, max_size=40))
def _glue_add(seed, days, k, dgs):
    import world as W
    w0 = _world(seed, days)
    n = min(len(dgs), w0.theta.shape[0])
    i, kk, dg = np.arange(n), np.full(n, k), np.array(dgs[:n])
    want = np.where(dg > 0, MK.g9_add(w0.g9_G[i, k], dg, w0.g9_ret[i, k], 1e-6), w0.g9_G[i, k])   # Memory.g9Add
    w = copy.deepcopy(w0)
    W._g9_add(w, i, kk, dg)
    assert np.array_equal(w.g9_G[i, k], want)
    assert np.array_equal(w.theta, w0.theta) and np.array_equal(w.g9_ret, w0.g9_ret)


@GLUE
@given(seed=st.integers(0, 1), days=st.sampled_from((4, 12)), k=st.integers(0, 7), oks=st.lists(st.booleans(),
       min_size=1, max_size=40), late=st.sampled_from([0.0, 0.5, 1.0, 3.0, 40.0]))
def _glue_space(seed, days, k, oks, late):
    import world as W
    w0 = _world(seed, days)
    n = min(len(oks), w0.theta.shape[0])
    i, kk, y = np.arange(n), np.full(n, k), np.array(oks[:n])
    cal = float(w0.decay_cal) + late
    lp, h = w0.last_prac[i, k], w0.half[i, k]
    gap = cal - lp
    new = (lp >= 0) & (gap >= 1)                                          # Memory.space
    want = np.where(new, np.minimum(W.HALF_MAX, h * MK.space_mult(h, gap, y, W.SP_G2, W.SP_FAIL)), h)
    w = copy.deepcopy(w0)
    W.space(w, i, kk, cal, y)
    assert np.array_equal(w.half[i, k], want)


def test_world_glue():
    _glue_decay()
    _glue_event()
    _glue_add()
    _glue_space()


def _bridge_inputs(k, n=400, seed=20261221):
    """n draws in the kernel's ranges meeting its preconditions, and the ranges' corners."""
    rng = np.random.default_rng(seed)
    rows = []
    corners = [{v.name: (bool(j % 2) if v.kind == "bool" else float(k.dom[v.name][j % 2]))
                for v in k.params} for j in range(2)]
    tries = 0
    while len(rows) < n and tries < 50 * n:
        tries += 1
        if corners:
            a = corners.pop()
        else:
            a = {v.name: (bool(rng.integers(2)) if v.kind == "bool" else float(rng.uniform(*k.dom[v.name])))
                 for v in k.params}
            if "cal" in a and "tev" in a and len(rows) % 2:
                # same-day events: half the draws put cal within two days of tev, where max(cal - tev, 0) binds and
                # a uniform draw over the whole range almost never lands (a reach gap the mutation score found)
                a["cal"] = a["tev"] + float(rng.uniform(-0.5, 2.0))
        if all(eval(c, _ns(a)) for c in k.pre):                               # noqa: S307
            rows.append(a)
    return rows


def _lake():
    lake = shutil.which("lake") or str(Path.home() / ".elan" / "bin" / "lake")
    return lake if Path(lake).exists() else None


def test_bridge():
    lake = _lake()
    if lake is None:
        if os.environ.get("BRIDGE_REQUIRED") == "1":
            raise AssertionError("BRIDGE_REQUIRED=1 and no Lean toolchain")
        print("SKIP  test_bridge: no Lean toolchain (formal/lean-toolchain); CI's formal job runs it")
        return
    subprocess.run([lake, "build", "memory-bridge"], cwd=ROOT / "formal", check=True, capture_output=True)
    exe = ROOT / "formal" / ".lake" / "build" / "bin" / "memory-bridge"
    lines, want, names, args = [], [], [], []
    for k in SPEC.KERNELS:
        rows = _bridge_inputs(k)
        cols = {v.name: np.array([r[v.name] for r in rows]) for v in k.params}
        py = np.asarray(getattr(MK, k.name)(**cols), float)               # the vector call world.py makes
        for r, y in zip(rows, py):
            lines.append(k.name + " " + " ".join(str(int(r[v.name])) if v.kind == "bool" else str(bits(r[v.name]))
                                                  for v in k.params))
            want.append(float(y))
            names.append(k.name)
            args.append(r)
    out = subprocess.run([str(exe)], input="\n".join(lines) + "\n", capture_output=True, text=True, check=True)
    got = out.stdout.split()
    assert len(got) == len(want), (len(got), len(want))
    worst, off, bad = {}, {}, {}
    for name, g, w, a in zip(names, got, want, args):
        assert g != "error", name
        lean = struct.unpack("<d", struct.pack("<Q", int(g)))[0]
        u = ulps(lean, w)
        worst[name] = max(worst.get(name, 0), u)
        off[name] = off.get(name, 0) + (u > 0)
        if u > BRIDGE_BOUND.get(name, lambda a, y: 0)(a, w):
            bad.setdefault(name, []).append((u, a))
    print("      bridge:", ", ".join(f"{n} max {worst[n]} ulp ({off[n]} of {names.count(n)} off)" for n in worst))
    assert not bad, f"Lean and Python differ beyond the bound: { {n: v[:3] for n, v in bad.items()} }"


TESTS = [test_generated, test_contracts, test_relations, test_world_glue, test_bridge]


def main() -> int:
    bad = 0
    for t in TESTS:
        try:
            t()
            print(f"PASS  {t.__name__}")
        except Exception:
            bad += 1
            print(f"FAIL  {t.__name__}")
            traceback.print_exc(limit=3)
    print(f"MEMORY KERNEL TESTS {'PASS' if not bad else 'FAIL'}: {len(TESTS) - bad} of {len(TESTS)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
