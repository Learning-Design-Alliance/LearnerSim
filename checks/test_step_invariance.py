#!/usr/bin/env python3
"""Idle time taken in one call or in several must leave a learner in the same state.

Every state update that takes a duration is run over random learners twice: the whole gap in one call, and the same days
in two calls or day by day. The states must agree to rounding. A gap the caller happens to split differently (a school
day loop, a delayed check that jumps) then cannot change an answer.

    python3 checks/test_step_invariance.py      # exit 1 if any test fails (Hypothesis, derandomized)

Known failures are listed in KNOWN with their issue and are strict: the test fails if a listed form stops failing, so
the entry is removed with the fix, and it fails if a form fails anywhere the entry does not cover. A new function in
world.py or facts.py that takes a time and writes state must be placed in ELAPSES or EVENTS below. Cuts are whole days:
a fix that steps day by day passes. Not covered: state written only through another function or numpy's `.at`.
"""
from __future__ import annotations

import ast
import collections
import contextlib
import copy
import sys
import traceback
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, Phase, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import facts as FACTS  # noqa: E402
import world as W  # noqa: E402

SET = settings(max_examples=8, deadline=None, derandomize=True, database=None, phases=[Phase.generate],
               suppress_health_check=[HealthCheck.too_slow, HealthCheck.data_too_large])
T0 = 400                                                      # the calendar day every idle gap starts from
STATE = ("theta", "fam", "g9_G", "g9_ret", "r30_lab")         # what an idle gap may change (decay_cal is checked too)
TOL = 1e-10                                                   # relative; 200 daily calls round about 200 times (4e-14)

# The memory forms decay_to is built for: the default first, then each switch that changes how it steps.
FORMS = {
    "default": {}, "G9_GFIX 0": {"G9_GFIX": 0}, "G9_GFIX 2": {"G9_GFIX": 2}, "G9_GFIX 3": {"G9_GFIX": 3},
    "DUR_FORM 1": {"DUR_FORM": 1}, "DUR_FORM 2": {"DUR_FORM": 2}, "NO_DECAY": {"NO_DECAY": 1},
    "G9_CONS 1": {"G9_CONS": 1, "G9_CONS_K": .1}, "G9_CONS 2": {"G9_CONS": 2, "G9_CONS_K": .1},
    "G9_CONS 3": {"G9_CONS": 3, "G9_CONS_K": .1}, "G9_CONS 4": {"G9_CONS": 4, "G9_CONS_K": .1},
    "G9_TT 1": {"G9_TT": 1, "G9_TT_MU": .03}, "G9_DL 1": {"G9_DL": 1, "G9_DL_PHI": .1}, "G9 1": {"G9": 1},
    "one store": {"G9": 0}, "MEM_FLOOR 2": {"G9": 0, "MEM_FLOOR": 2, "MEM_C": .5}, "MEM_INTF": {"G9": 0, "MEM_INTF": 1},
    "R30_LAB_DAYS": {"G9": 0, "R30_LAB_DAYS": 10.0},
}
FLOOR = "#665: slow fading is skipped for the whole call when the short-lived loss carries ability through the floor"
RULE = "this rule and slow fading act on each other, so where the gap is cut matters above the floor too (off by default)"
# form -> (where it may fail, why). FLOOR entries may fail only on learners whose short-lived loss crosses the floor.
KNOWN = {f: ("crossing", FLOOR) for f in FORMS if f not in ("NO_DECAY", "one store", "MEM_FLOOR 2", "MEM_INTF")}
KNOWN |= {f: ("anywhere", RULE) for f in ("G9_GFIX 0", "G9_GFIX 2", "G9_GFIX 3", "G9_CONS 1", "G9_CONS 3", "G9_CONS 4",
                                         "R30_LAB_DAYS")}

# Functions that take a time and write state. ELAPSES: time passing alone moves the state; each is reached by a test here
# (the test's name). EVENTS: something happens to the learner at that time.
ELAPSES = {
    "world.decay_to": "test_decay_to", "world._no_decay": "test_decay_to", "world._mem_decay": "test_decay_to",
    "world._ic_extend": "test_decay_to", "world._g9_decay": "test_decay_to", "world.day_start": "test_two_store_day_start",
    "facts.drift": "test_fact_drift",
}
EVENTS = {
    "world." + f for f in (
        "stamp_seen", "route_gains", "day_end", "space", "update_stability", "fact_update_stability", "practice_game",
        "_g9_dl_mark", "_g9_tick", "_g9_cons_retr", "_r56_mark", "_g9_f1_event", "_g9_f1_scale", "_g9_m1_event")
} | {"facts.study", "facts.retrieve"}
TIMES = {"cal", "now", "t", "t_now", "day", "days", "dt", "gap", "gap_days", "elapsed", "hours"}


@contextlib.contextmanager
def switches(**kw):
    old = {k: getattr(W, k) for k in kw}
    try:
        for k, v in kw.items():
            setattr(W, k, v)
        W._check_memory_config()
        yield
    finally:
        for k, v in old.items():
            setattr(W, k, v)


def _few(w, n=100):
    """The same world with its first n learners only: enough pairs, and the daily route stays quick."""
    full = w.theta.shape[0]
    for name, v in list(vars(w).items()):
        if isinstance(v, np.ndarray) and v.ndim and v.shape[0] == full:
            setattr(w, name, v[:n].copy())
    return w


BASE = _few(W.build(0))


def learners(seed: int):
    """A world whose memory state is random but reachable: ability above its start, the short-lived part within the gain,
    each trace at the age its last practice gives it. 100 learners, every component, under the switches set now."""
    rng = np.random.default_rng(seed)
    w = copy.copy(BASE)
    s = w.theta.shape
    w.decay_cal, w.su_done = T0, True
    w.theta0 = rng.uniform(0, 1, s)
    gain = rng.exponential(.5, s)
    w.theta = w.theta0 + gain
    w.peak = w.theta * rng.uniform(1, 1.3, s)
    w.half = rng.uniform(20, W.HALF_MAX, s)
    ago = rng.integers(0, 60, s) * (rng.random(s) < .7)
    w.last_prac = np.where(rng.random(s) < .1, -1, T0 - ago)
    used = w.last_prac >= 0
    w.fam_peak = rng.random(s)
    w.fam = w.fam_peak * rng.random(s)
    if W.G9:
        W._g9_init(w)
        w.g9_tev = np.where(used, w.last_prac, 0).astype(float)
        w.g9_S = np.exp(rng.uniform(0, np.log(100), s))
        if W.G9 == 1:
            w.g9_ss = np.exp(rng.uniform(0, 2, s))
        i, k = np.indices(s).reshape(2, -1)
        w.g9_ret = np.minimum(1.0, W._G9_FORMS[W.G9]["ret"](w, i, k, T0).reshape(s))
        w.g9_G = np.where(used, gain * rng.random(s) / np.maximum(w.g9_ret, 1e-3), 0.0)
    if W.G9_DL:
        w.dl_n, w.dl_top = rng.integers(0, 5, s).astype(float), w.theta.copy()
    if W.G9_CONS:
        w.cons_cal, w.cons_c = T0, rng.random(s)
    if W.R30_LAB_DAYS:
        w.r30_lab = .5 * gain * rng.random(s)
    return w


STEP = W.decay_to                                             # the update under test


def after(w, days, step=None):
    """A copy of w after `step` (decay_to) is called at each of `days` (days since T0)."""
    w = copy.copy(w)
    for name, v in list(vars(w).items()):
        if isinstance(v, np.ndarray) and v.shape == w.theta.shape:
            setattr(w, name, v.copy())
    for d in days:
        (step or STEP)(w, T0 + d)
    return w


def differ(a, b, names=STATE):
    """Learner-component pairs whose state differs by more than rounding."""
    bad = np.zeros(a.theta.shape, bool)
    for name in names:
        x, y = getattr(a, name, None), getattr(b, name, None)
        if x is not None:
            assert np.isfinite(x).all() and np.isfinite(y).all(), name
            bad |= np.abs(x - y) > TOL * np.maximum(1.0, np.maximum(np.abs(x), np.abs(y)))
    return bad


def crossing(w, end):
    """Pairs above the forgetting floor whose short-lived loss over the gap reaches it (#665's case)."""
    if not W.G9:
        return np.zeros(w.theta.shape, bool)
    floor = np.maximum(w.theta0, W.FLOOR_FRAC * w.peak)
    if W.G9_DL:
        floor = np.maximum(floor, W._g9_dl_floor(w))
    return (w.theta > floor) & (w.theta - w.g9_G * (w.g9_ret - end.g9_ret) <= floor * (1 + 1e-12))


HITS: collections.Counter = collections.Counter()             # form -> pairs that failed, summed over the examples


@SET
@given(seed=st.integers(0, 10 ** 6), gap=st.integers(2, 200), cut=st.floats(0.01, 0.99))
def _decay_to(form, seed, gap, cut):
    w = learners(seed)
    once = after(w, [gap])
    routes = {"two calls": [min(max(1, round(cut * gap)), gap - 1), gap], "day by day": range(1, gap + 1)}
    for route, days in routes.items():
        other = after(w, days)
        bad = differ(once, other)
        HITS[form] += int(bad.sum())
        where = KNOWN.get(form, ("nowhere", ""))[0]
        if where == "crossing":
            bad &= ~crossing(w, once)
        if where != "anywhere":
            i, k = np.argwhere(bad)[0] if bad.any() else (0, 0)
            assert once.decay_cal == other.decay_cal == T0 + gap, "the clock did not move with the fading"
            assert not bad.any(), (f"{form}, {gap} days, one call against {route}: {bad.sum()} learner-component pairs "
                                   f"differ; ability {once.theta[i, k]:.6f} against {other.theta[i, k]:.6f}")


def test_decay_to():
    """decay_to over a gap is the same in one call, in two and day by day, in every built memory form."""
    for form, kw in FORMS.items():
        with switches(**kw):
            _decay_to(form)
        if form in KNOWN:
            assert HITS[form], f"{form} no longer depends on the steps: remove it from KNOWN ({KNOWN[form][1]})"
            print(f"        known failure  {form}: {KNOWN[form][1]}")


@SET
@given(seed=st.integers(0, 10 ** 6), gap=st.integers(1, 400))
def test_idle_is_quiet(seed, gap):
    """At the default, an idle gap raises no store, and a second call for a day already reached changes nothing."""
    w = learners(seed)
    a = after(w, [gap])
    for name in ("theta", "fam", "g9_G", "g9_ret"):
        assert (getattr(a, name) <= getattr(w, name)).all(), name
    assert (a.theta >= w.theta0).all()
    b = after(w, [gap, gap, gap - 1, 0])
    assert b.decay_cal == a.decay_cal
    for name in ("theta", "fam", "g9_G", "g9_ret"):
        assert np.array_equal(getattr(a, name), getattr(b, name)), name


@SET
@given(seed=st.integers(0, 10 ** 6), gap=st.integers(2, 200), cut=st.floats(0.01, 0.99))
def test_two_store_day_start(seed, gap, cut):
    """TWO_STORE: the day's opening step over an idle gap, in one call and in two."""
    with switches(G9=0, TWO_STORE=True):
        w = learners(seed)
        rng = np.random.default_rng(seed)
        W.init_stores(w)
        w.lab = rng.random(w.theta.shape)
        w.lab_S = np.exp(rng.uniform(0, 4, w.theta.shape))
        w.lab_t = np.full(w.theta.shape, T0)
        w.dur = w.theta.copy()
        w.theta = w.dur + W.lab_retained(w, T0)
        w.theta_last = w.theta.copy()
        c = min(max(1, round(cut * gap)), gap - 1)
        bad = differ(after(w, [gap], W.day_start), after(w, [c, gap], W.day_start), ("theta", "dur", "fam"))
        assert not bad.any(), f"{bad.sum()} pairs differ"


@SET
@given(a=st.floats(0.01, 60), b=st.floats(0.01, 60))
def test_fact_drift(a, b):
    """facts.drift is random, so its law is compared: the weight on the old state and the variance added."""
    def law(times):
        f = FACTS.Facts.__new__(FACTS.Facts)
        f.u, f.u_t = np.zeros((1, len(times) + 1)), 0.0
        f.u[0, 0] = 1.0                                       # column 0 follows the old state; column j the j-th draw
        calls = iter(range(1, len(times) + 1))

        class Draws:
            def normal(self, mean, sd, size):
                out = np.zeros(size)
                out[0, next(calls)] = sd
                return out
        f.rng = Draws()
        for t in times:
            f.drift(t)
        return f.u[0, 0], float((f.u[0, 1:] ** 2).sum())
    old, FACTS.U_SD = FACTS.U_SD, 1.3
    try:
        np.testing.assert_allclose(law([a, a + b]), law([a + b]), rtol=1e-9, atol=1e-12)
    finally:
        FACTS.U_SD = old


def timed_writers(name: str, source: str) -> set[str]:
    """Functions of a module that take a time and assign to an attribute of an argument."""
    out = set()
    for fn in ast.walk(ast.parse(source)):
        if not isinstance(fn, ast.FunctionDef):
            continue
        args = {a.arg for a in fn.args.posonlyargs + fn.args.args + fn.args.kwonlyargs}
        if not args & TIMES:
            continue
        for n in ast.walk(fn):
            targets = n.targets if isinstance(n, ast.Assign) else [n.target] if isinstance(n, (ast.AugAssign, ast.AnnAssign)) else []
            if any(isinstance(y, ast.Attribute) and isinstance(y.value, ast.Name) and y.value.id in args
                   for t in targets for y in ast.walk(t)):
                out.add(f"{name}.{fn.name}")
    return out


def test_every_timed_update_is_listed():
    """A function that takes a time and writes state is tested here (ELAPSES) or named as an event (EVENTS)."""
    found = {f for m in ("world", "facts") for f in timed_writers(m, (ROOT / f"model/{m}.py").read_text())}
    listed = set(ELAPSES) | EVENTS
    assert not found - listed, f"place in ELAPSES (with a test) or EVENTS: {sorted(found - listed)}"
    assert not listed - found, f"listed, but gone or no longer timed: {sorted(listed - found)}"
    assert all(callable(globals().get(t)) for t in ELAPSES.values())
    assert timed_writers("m", "def fade(w, days):\n    w.theta[:] *= .9 ** days\n") == {"m.fade"}


def test_a_planted_fault_is_caught():
    """The check can fail: a step that fades but leaves the clock behind, and one that takes a fixed loss a call."""
    global STEP
    real = STEP

    def clock_left_behind(w, cal):
        real(w, cal)
        w.decay_cal = T0

    def per_call(w, cal):
        real(w, cal)
        w.fam = w.fam * .99
    for fault in (clock_left_behind, per_call):
        STEP = fault
        try:
            _decay_to("default")
        except AssertionError:
            continue
        finally:
            STEP = real
        raise AssertionError(f"a planted step fault passed: {fault.__name__}")


TESTS = [test_decay_to, test_idle_is_quiet, test_two_store_day_start, test_fact_drift, test_every_timed_update_is_listed,
         test_a_planted_fault_is_caught]


def main() -> int:
    bad = 0
    for t in TESTS:
        try:
            t()
            print(f"PASS  {t.__name__}")
        except Exception:
            bad += 1
            print(f"FAIL  {t.__name__}")
            traceback.print_exc(limit=2)
    print(f"STEP INVARIANCE {'PASS' if not bad else 'FAIL'}: {len(TESTS) - bad} of {len(TESTS)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
