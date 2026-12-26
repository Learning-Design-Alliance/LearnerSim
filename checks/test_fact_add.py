"""FACT_ADD, added recall in the fact engine: 0 (the default) is byte-identical to the code before the switch, and its
invariants hold as property tests (Hypothesis), each shown to fail on a deliberately broken rule.

OFF      with the switch off, random sequences of fact events give the pre-switch world.py's stability, clocks and recall byte
         for byte, and no added-recall state is made (the earlier code is git show of the parent of the commit that added the
         switch; HEAD until it is first committed). On, a second study changes recall (the comparison can fail).
FIRST    a first study, and a failure with no answer shown, change nothing: recall and state are the switch-off ones.
CLOSED   after any sequence the added recall is the sum written out here, to 4 units in the last place per event.
BOUND    it never falls, and never passes (STUDY + GUESS) / (1 - RATIO), with one ulp a term for rounding; no NaN or infinity.
FLAT     one more study moves recall's log-odds by FACT_ADD_STUDY at every delay from minutes to a year.
ORDER    for the day's first graded event on a fact, at any later time: a recall leaves at least the recall that a failure with the
         answer shown leaves, and that at least a restudy's, which is at least no event's.
SAMEDAY  the same day, minutes after any other events, a recall leaves at least a restudy's log-odds plus FACT_ADD_GUESS x RATIO^n
         (n earlier times in mind), at every later delay, and a restudy leaves FACT_ADD_STUDY x RATIO^(n-1) more than no event.
         So a restudy never passes a recall. This is weaker than "a restudy stays below a recall": with FACT_ADD_GUESS 0 the
         two are equal (TIE) once the fact has been tried that day, because the engine's same-day rule (R401_SD) then leaves
         a stability above about 2 days as it was. Not claimed: that a failure with the answer shown beats a restudy that
         day. After an earlier try the same day the engine's rule for failures (R401_SDF) can leave less.
SIX      six more studies after six add at most .20 log-odds (.05 in recall at most) while FACT_ADD_RATIO is at most .58, for
         every FACT_ADD_STUDY in its range; at the defaults they add .16. At the top of both ranges (1.13, .9) they add 3.1.
GUESS    a wrong guess and then the answer beats reading the answer by exactly FACT_ADD_GUESS log-odds; with GUESS 0, by nothing.
ALONE    an event on one learner's fact moves no other learner or fact.
CONFIG   unbuilt settings are refused when the world is built; a new curriculum starts with no added recall.
MUTANTS  every broken rule below fails at least one property, and every property that a rule can break fails on at least one.
    python3 checks/test_fact_add.py
"""
import importlib.util
import math
import os
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
from hypothesis import HealthCheck, Phase, given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

LINE = "FACT_ADD, FACT_ADD_STUDY, FACT_ADD_RATIO, FACT_ADD_GUESS = 0,"
Q = settings(max_examples=150, derandomize=True, database=None, deadline=None, suppress_health_check=list(HealthCheck))
NO_SHRINK = settings(Q, phases=(Phase.explicit, Phase.generate))  # the same cases; a planted fault need not be made minimal
KINDS = ("study", "recall", "shown", "unshown")  # shown, unshown: a failure with and without the answer
EVENTS = st.lists(st.tuples(st.sampled_from(KINDS), st.integers(0, 40)), min_size=1, max_size=14)
CONST = dict(b=st.floats(0, 3), r=st.floats(0, .95), g=st.floats(0, 2))
EPS = np.finfo(float).eps


class put:
    """Module constants set for a block, then restored."""
    def __init__(self, **kw):
        self.kw = kw

    def __enter__(self):
        self.old = {k: getattr(W, k) for k in self.kw}
        for k, v in self.kw.items():
            setattr(W, k, v)

    def __exit__(self, *a):
        for k, v in self.old.items():
            setattr(W, k, v)


def on(b=.86, r=.6, g=.45):
    return put(FACT_ADD=1, FACT_ADD_STUDY=b, FACT_ADD_RATIO=r, FACT_ADD_GUESS=g)


def stub(n=2, items=2):
    """Only the state that the fact engine reads, for n learners, at 15:00."""
    z = lambda v: np.full((n, items), float(v))
    return SimpleNamespace(stab=z(0), rev_day=z(0), last_seen=z(-999), r401_grev=z(-2 ** 30), r401_un=np.zeros((n, items), bool),
                           wd_rev=z(0), wd_seen=z(-999), wd_t=np.full(n, 54000.), wd_bd=np.full(n, 77400.), wd_wk=np.full(n, 24600.),
                           theta=np.zeros((n, 1)), seed=0)


I, J = np.array([0]), np.array([0])


def recall(w, t, m=W, diff=2.0, i=I, j=J):
    return m.fact_recall_p(w, i, j, np.full(len(i), diff), t)


def do(w, kind, t, m=W):
    p = recall(w, t, m)
    if kind == "study":
        m.fact_update_stability(w, I, J, None, p, t, study=True)
    else:
        m.fact_update_stability(w, I, J, np.array([kind == "recall"]), p, t, feedback=kind == "shown")
    m.stamp_seen(w, I, J, t)


def run(events, m=W):
    w, t = stub(), 0
    for kind, gap in events:
        t += gap
        do(w, kind, t, m)
    return w, t


def logit(p):
    return np.log(p / (1 - p))


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", LINE, "--format=%H", "--", "model/world.py"], cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    assert "FACT_ADD" not in src
    tmp = MODEL / "_world_pre_fact_add_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_fact_add", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_fact_add"] = m
        spec.loader.exec_module(m)
    finally:
        tmp.unlink()
    return m


def same(a, b):
    for k in ("stab", "rev_day", "last_seen", "r401_grev", "r401_un", "wd_rev", "wd_seen", "wd_t"):
        assert np.array_equal(getattr(a, k), getattr(b, k)), k


def test_off():
    pre = load_pre()

    @Q
    @given(EVENTS, st.integers(0, 400))
    def t(ev, lag):
        (a, ta), (b, tb) = run(ev), run(ev, pre)
        same(a, b)
        assert not hasattr(a, "fact_add")
        assert np.array_equal(recall(a, ta + lag), recall(b, tb + lag, pre))
    t()
    with on():
        assert recall(run([("study", 0), ("study", 0)])[0], 1) > recall(run([("study", 0), ("study", 0)], pre)[0], 1, pre)


def p_first(b, r, g, ev, lag):
    unshown = [("unshown", k) for _, k in ev]
    with on(b, r, g):
        for seq in ([("study", 0)], [("study", 0)] + unshown, unshown):
            w, t = run(seq)
            x = recall(w, t + lag)
            with put(FACT_ADD=0):
                v, _ = run(seq)
                assert np.array_equal(x, recall(v, t + lag)), seq
            same(w, v)
            assert (w.fact_add == 0).all()


def total(ev, b, r, g):
    """The added recall written out: the k-th time in mind (k from 0) adds b r^(k-1) from the second on, and g r^k if tried."""
    terms, k = [], 0
    for kind, _ in ev:
        if kind == "unshown":
            continue
        terms += [b * r ** (k - 1)] if k else []
        terms += [g * r ** k] if kind != "study" else []
        k += 1
    return math.fsum(terms), k


def p_closed(b, r, g, ev):
    with on(b, r, g):
        w, _ = run(ev)
    want, k = total(ev, b, r, g)
    assert w.fact_n[0, 0] == k
    assert abs(w.fact_add[0, 0] - want) <= 4 * len(ev) * EPS * max(want, 0.0), (w.fact_add[0, 0], want)


def p_bound(b, r, g, ev):
    with on(b, r, g):
        w, t, last = stub(), 0, 0.0
        for kind, gap in ev:
            t += gap
            do(w, kind, t)
            a = w.fact_add[0, 0]
            assert math.isfinite(a) and a >= last
            last = a
        assert last <= (b + g) / (1 - r) * (1 + 4 * (len(ev) + 1) * EPS)
        assert np.isfinite(recall(w, t + 1)).all()


def p_flat(b, r, g, lag):
    with on(b, r, g):
        one, two = run([("study", 0)])[0], run([("study", 0), ("study", 0)])[0]
        d = logit(recall(two, lag)) - logit(recall(one, lag))
    assert abs(d[0] - b) < 1e-9, d  # weaker than exact: the log-odds are recovered from a rounded probability


def p_order(b, r, g, ev, gap, lag):
    ev = [("study", 0)] + [(k, x + 1) for k, x in ev]  # at most one graded event a day before the one compared
    with on(b, r, g):
        out = {}
        for kind in ("recall", "shown", "study", None):
            w, t = run(ev)
            t += gap + 1
            if kind:
                do(w, kind, t)
            out[kind] = recall(w, t + lag)[0]
    tol = 1e-12  # weaker than exact: equal log-odds reached by different sums may differ in the last places
    assert out["recall"] >= out["shown"] - tol and out["shown"] >= out["study"] - tol and out["study"] >= out[None] - tol, out


def p_sameday(b, r, g, days, ev, gaps, lag):
    with on(b, r, g):
        out, n = {}, 0.
        for kind in ("recall", "study", None):
            w, t = run([("study", 0)] + [(k, x + 1) for k, x in days])
            t += 1
            for k, mins in zip([(k, False) for k in ev] + ([(kind, True)] if kind else []), gaps):
                w.wd_t += 60. * mins
                if k == ("study", True):
                    n = w.fact_n[0, 0]
                do(w, k[0], t)
            w.wd_t[:] = 77400. if lag == 0 else 54000.  # the test: 21:30 the same day, or 15:00 on a later one
            out[kind] = logit(recall(w, t + lag))[0]
    tol = 1e-9  # weaker than exact: the log-odds are recovered from a rounded probability
    assert out["recall"] >= out["study"] + g * r ** n - tol and out["study"] >= out[None] + b * r ** (n - 1) - tol, (out, n)


def six_after_six(b, r):
    """What the 7th to 12th study of a fact add to recall's log-odds, through the engine."""
    with on(b, r, 0.):
        six, twelve = run([("study", 0)] * 6)[0], run([("study", 0)] * 12)[0]
        return float(logit(recall(twelve, 7))[0] - logit(recall(six, 7))[0])


def p_six(b, r):
    assert six_after_six(b, r) <= .20


def test_six():
    for (b, r), want in {(.86, .6): .16, (1.13, .9): 3.13}.items():
        assert abs(six_after_six(b, r) - want) < .005, (b, r)


def test_tie():
    """With no guess gain, a second recall the same day leaves exactly what a restudy leaves; with one, more."""
    for g, more in ((0., 0.), (.45, .45 * .6 ** 2)):
        with on(g=g):
            d = [logit(recall(run([("study", 0), ("recall", 1), (k, 0)])[0], 8))[0] for k in ("recall", "study")]
        assert abs(d[0] - d[1] - more) < 1e-9, (g, d)


def p_guess(b, r, g, lag):
    with on(b, r, g):
        d = logit(recall(run([("shown", 0)])[0], lag)) - logit(recall(run([("study", 0)])[0], lag))
    assert abs(d[0] - g) < 1e-9, d


def p_alone(b, r, g, ev):
    with on(b, r, g):
        w, t = run([("study", 0)] + ev)
        rest = np.ones(w.stab.shape, bool)
        rest[0, 0] = False
        assert (w.fact_add[rest] == 0).all() and (w.fact_n[rest] == 0).all()


LAG = st.integers(0, 365)
PROPS = {
    "FIRST": (p_first, dict(CONST, ev=EVENTS, lag=LAG)),
    "CLOSED": (p_closed, dict(CONST, ev=EVENTS)),
    "BOUND": (p_bound, dict(CONST, ev=EVENTS)),
    "FLAT": (p_flat, dict(CONST, lag=LAG)),
    "ORDER": (p_order, dict(CONST, ev=st.lists(st.tuples(st.sampled_from(KINDS), st.integers(0, 20)), max_size=5), gap=st.integers(0, 60), lag=LAG)),
    "SAMEDAY": (p_sameday, dict(CONST, days=st.lists(st.tuples(st.sampled_from(KINDS), st.integers(0, 20)), max_size=3),
                                ev=st.lists(st.sampled_from(KINDS), max_size=5), gaps=st.lists(st.integers(0, 60), min_size=6, max_size=6), lag=LAG)),
    "SIX": (p_six, dict(b=st.floats(.63, 1.13), r=st.floats(0, .58))),
    "GUESS": (p_guess, dict(CONST, lag=LAG)),
    "ALONE": (p_alone, dict(CONST, ev=EVENTS)),
}


def check(name, how=Q):
    f, strat = PROPS[name]
    how(given(**strat)(f))()


def test_config():
    for kw in (dict(FACT_ADD=2), dict(FACT_ADD=1, FACT_FIX=0), dict(FACT_ADD=1, FACT_ADD_RATIO=1.0), dict(FACT_ADD=1, FACT_ADD_RATIO=-.1),
               dict(FACT_ADD=1, FACT_ADD_STUDY=-1.0), dict(FACT_ADD=1, FACT_ADD_GUESS=float("nan")), dict(FACT_ADD=1, FACT_ADD_STUDY=float("inf"))):
        with put(**kw):
            try:
                W._check_fact_add()
            except W.ConfigError:
                continue
        raise AssertionError(f"not refused: {kw}")
    old = W.N_LEARNERS
    W.N_LEARNERS = 60
    try:
        with on():
            w = W.build(0)
            every, item = np.arange(60), np.zeros(60, int)
            for _ in range(2):
                W.fact_update_stability(w, every, item, None, np.zeros(60), 0, study=True)
            assert np.allclose(w.fact_add[:, 0], .86) and np.array_equal(W.branch(w).fact_add, w.fact_add)
            W.start_adolescence(w, 0)
            W.new_cycle(w)
            assert w.fact_add is None and (W._fact_add_state(w)[0] == 0).all()
    finally:
        W.N_LEARNERS = old


def _step(first=False, unshown=False, guess_all=False, grow=False, fade=False, late=False, spill=False, no_recall=False, swap=False):
    """fact_add_step with one fault."""
    def step(add, n, seen, tried):
        B, r, G = W.FACT_ADD_STUDY, W.FACT_ADD_RATIO, W.FACT_ADD_GUESS
        if swap:
            B, G = G, B
        base = np.where((n >= 1) | first, B * (r ** -np.maximum(n - 1., 0) if grow and r > 0 else r ** np.maximum(n - (0. if late else 1.), 0)), 0.)
        gain = base + (G * r ** n if tried or guess_all else 0.)
        if no_recall and tried:
            gain = 0. * gain
        if fade:
            add = add * .9
        if spill:
            W._leak()
        return np.where(np.asarray(seen) | unshown, add + gain, add), np.where(np.asarray(seen) | unshown, n + 1., n)
    return step


MUTANTS = {"a first study gains": dict(first=True), "an unshown failure gains": dict(unshown=True), "reading earns the guess gain": dict(guess_all=True),
           "gains grow": dict(grow=True), "gains fade at each event": dict(fade=True), "the count is one late": dict(late=True),
           "attempts earn nothing": dict(no_recall=True), "the two gains swapped": dict(swap=True), "the gain reaches other facts": dict(spill=True)}


def test_mutants():
    good, state, killed = W.fact_add_step, W._fact_add_state, {}
    try:
        for name, kw in MUTANTS.items():
            W.fact_add_step = _step(**kw)
            if kw.get("spill"):
                box = {}

                def leaky(w):
                    box["w"] = w
                    return state(w)
                W._fact_add_state = leaky
                W._leak = lambda: box["w"].fact_add.__setitem__((1, 1), 1.0)
            for prop in PROPS:
                try:
                    check(prop, NO_SHRINK)
                except Exception:  # noqa: BLE001  the property fails on the broken rule
                    killed.setdefault(name, []).append(prop)
            W._fact_add_state = state
    finally:
        W.fact_add_step, W._fact_add_state = good, state
    for name in MUTANTS:
        print("   ", name, "->", ", ".join(killed.get(name, ["SURVIVED"])))
    assert set(killed) == set(MUTANTS), set(MUTANTS) - set(killed)
    assert set(sum(killed.values(), [])) == set(PROPS), set(PROPS) - set(sum(killed.values(), []))


if __name__ == "__main__":
    test_off()
    print("PASS OFF")
    for name_ in PROPS:
        check(name_)
        print("PASS", name_)
    test_tie()
    print("PASS TIE")
    test_six()
    print("PASS SIX AT THE DEFAULTS AND THE TOP")
    test_config()
    print("PASS CONFIG")
    test_mutants()
    print("PASS MUTANTS")
