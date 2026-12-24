#!/usr/bin/env python3
"""An event that happens to some learners must leave every other learner's state exactly as it was.

Each event in EVENTS is run on a random few learners of a random world; every array with a row a learner is then compared
byte for byte on the other learners' rows. An attempt is made without help, since asking a classmate changes the helper.
Until #612 one learner's corrected error capped every learner's cue: the first planted fault below is that code.

    python3 checks/test_locality.py      # exit 1 if any test fails (Hypothesis, derandomized)

A function of world.py that takes learners (idx or i) and writes state must be reached by an event here or be listed in
SWITCHED_OFF or SOCIAL. Only the default switches are run.
"""
from __future__ import annotations

import ast
import copy
import sys
import traceback
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, Phase, given, settings
from hypothesis import strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import world as W  # noqa: E402

SET = settings(max_examples=6, deadline=None, derandomize=True, database=None, phases=[Phase.generate],
               suppress_health_check=[HealthCheck.too_slow, HealthCheck.data_too_large])
W.N_LEARNERS = 300                                            # twelve classes: the worlds are copied for every example
BASE = W.build(0)
W._g9_init(BASE)
N, K = BASE.theta.shape
SUBJECT = W.TAUGHT[0]


def a_world(rng):
    """BASE on a random day, with learners spread over the range each store can reach, cues above their cap included."""
    w = copy.deepcopy(BASE)
    w.rng = np.random.default_rng(int(rng.integers(2 ** 31)))
    w.day = int(rng.integers(1, 80))
    cal = W.calendar(w.day)
    w.decay_cal = cal
    w.theta = w.theta + rng.exponential(.7, w.theta.shape)
    w.peak = np.maximum(w.peak, w.theta)
    w.sc = rng.uniform(0, 2.5 * W.SC_MAX, w.sc.shape)
    w.prim = rng.random(w.prim.shape)
    w.prim_peak = np.maximum(w.prim, rng.random(w.prim.shape))
    w.last_prac = np.where(rng.random(w.theta.shape) < .3, -1, rng.integers(0, cal + 1, w.theta.shape))
    w.g9_ret = rng.uniform(.05, 1, w.theta.shape)
    w.g9_G = rng.exponential(.3, w.theta.shape) * (w.last_prac >= 0)
    w.stab = np.where(rng.random(w.stab.shape) < .5, rng.exponential(5, w.stab.shape), 0).astype(w.stab.dtype)
    return w


def _attempt(w, i, rng, **kw):
    k = rng.integers(0, W.PER_DOMAIN, len(i)) + W.PER_DOMAIN * SUBJECT
    W.attempt(w, i, SUBJECT, k, np.full(len(i), -1), help_ok=False, cued=np.zeros(len(i), bool), **kw)


def _composite(w, i, rng):
    mine = set(range(W.PER_DOMAIN * SUBJECT, W.PER_DOMAIN * (SUBJECT + 1)))
    e = next(e for e, h in enumerate(w.hyper) if set(h[1]) <= mine)
    W.attempt(w, i, SUBJECT, np.full(len(i), -1), np.full(len(i), e), help_ok=False)


def _trap(w, i, rng):
    k = rng.choice(np.flatnonzero(w.prim_of >= 0), len(i))
    W.correct_error(w, i, k, rng.integers(0, len(w.item_ctx), len(i)), rng.random(len(i)), w.limit())


KINDS = ("tell", "separate", "compare", "invent")
EVENTS = {
    "attempt": _attempt,
    "attempt without learning": lambda w, i, rng: _attempt(w, i, rng, learn=False),
    "attempt on a composite": _composite,
    "corrected error": _trap,
    "case lesson": lambda w, i, rng: W.case_lesson(w, i, int(rng.integers(K)), KINDS[rng.integers(4)]),
    "refutation lesson": lambda w, i, rng: W.refutation_lesson(w, i, int(rng.integers(K))),
    "lesson": lambda w, i, rng: W.lessons(w, i, [int(rng.integers(K))]),
    "restudy": lambda w, i, rng: W.restudy(w, i, int(rng.integers(K)), item_memory=True),
    "explaining an outcome": lambda w, i, rng: W.attribute(w, i, SUBJECT, rng.random(len(i)) < .3, rng.random(len(i)), rng.random(len(i))),
    "fact review": lambda w, i, rng: W.fact_update_stability(
        w, i, rng.integers(0, w.stab.shape[1], len(i)), rng.random(len(i)) < .5, rng.random(len(i)), W.calendar(w.day)),
}
SWITCHED_OFF = {                                              # reached only with a switch that is off by default
    "sit_mass", "copy_draws", "help_disp", "_g9_dl_mark", "_g9_cons_move", "_g9_cons_dol_mark", "_g9_cons_retr",
    "_g9_tt_chain", "_g9_f1_event", "_g9_f1_scale",
}
SOCIAL = {"who_knows", "_discussion_learning"}                # classmates by design
REACHED: set[str] = set()


def rows(w):
    return {n: v.copy() for n, v in vars(w).items() if isinstance(v, np.ndarray) and v.ndim and v.shape[0] == N}


def strangers_moved(w, event, i, rng):
    """The arrays in which a learner outside i changed."""
    before, others = rows(w), np.setdiff1d(np.arange(N), i)
    prev = sys.getprofile()
    sys.setprofile(lambda f, what, arg: REACHED.add(f.f_code.co_name) if what == "call" else None)
    try:
        event(w, i, rng)
    finally:
        sys.setprofile(prev)
    now = rows(w)

    def same(n, who):
        return np.array_equal(before[n][who], now[n][who], equal_nan=before[n].dtype.kind == "f")
    assert not all(same(n, i) for n in before), "the event changed nothing, so it tests nothing"
    return [n for n in before if not same(n, others)]


@SET
@given(seed=st.integers(0, 10 ** 6), n=st.integers(1, 12))
def _local(name, seed, n):
    rng = np.random.default_rng(seed)
    moved = strangers_moved(a_world(rng), EVENTS[name], rng.choice(N, n, replace=False), rng)
    assert not moved, f"{name}: learners who took no part changed in {moved}"


def test_events_are_local():
    """Every event leaves the learners who took no part unchanged."""
    for name in EVENTS:
        _local(name)


def learner_writers(source: str) -> set[str]:
    """Functions that take a world and learners and assign to the world's state."""
    def of_w(n):
        return any(isinstance(y, ast.Attribute) and isinstance(y.value, ast.Name) and y.value.id == "w" for y in ast.walk(n))
    out = set()
    for f in ast.parse(source).body:
        if not isinstance(f, ast.FunctionDef):
            continue
        args = [a.arg for a in f.args.args]
        if args[:1] != ["w"] or not {"idx", "i"} & set(args):
            continue
        for n in ast.walk(f):
            wrote = n.targets if isinstance(n, ast.Assign) else [n.target] if isinstance(n, ast.AugAssign) else []
            if isinstance(n, ast.Call):
                at = isinstance(n.func, ast.Attribute) and n.func.attr == "at"
                wrote = (n.args[:1] if at else []) + [k.value for k in n.keywords if k.arg == "out"]
            if any(of_w(t) for t in wrote):
                out.add(f.name)
    return out


def test_every_event_is_reached():
    """A function that takes learners and writes state is reached above or named with its reason (runs after the first)."""
    found = learner_writers((ROOT / "model/world.py").read_text())
    known = REACHED | SWITCHED_OFF | SOCIAL
    assert not found - known, f"no event here reaches {sorted(found - known)}"
    assert not (SWITCHED_OFF | SOCIAL) - found, f"listed, but gone: {sorted((SWITCHED_OFF | SOCIAL) - found)}"
    assert not SWITCHED_OFF & REACHED, f"reached now, so remove from SWITCHED_OFF: {sorted(SWITCHED_OFF & REACHED)}"


def test_planted_faults_are_caught():
    """The check can fail: #612's cap on every learner's cue, and a restudy that lifts the whole class."""
    correct, restudy = W.correct_error, W.restudy

    def cap_everyone(w, *a):
        correct(w, *a)
        np.minimum(w.sc, W.SC_MAX, out=w.sc)

    def lifts_all(w, i, k, **kw):
        restudy(w, i, k, **kw)
        w.fam[:, k] = np.maximum(w.fam[:, k], w.fam[i, k].mean())
    for name, attr, fault in (("corrected error", "correct_error", cap_everyone), ("restudy", "restudy", lifts_all)):
        real = getattr(W, attr)
        setattr(W, attr, fault)
        try:
            _local(name)
        except AssertionError as e:
            assert "took no part changed" in str(e), e
            continue
        finally:
            setattr(W, attr, real)
        raise AssertionError(f"a planted fault passed: {fault.__name__}")


TESTS = [test_events_are_local, test_every_event_is_reached, test_planted_faults_are_caught]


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
    print(f"LOCALITY {'PASS' if not bad else 'FAIL'}: {len(TESTS) - bad} of {len(TESTS)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
