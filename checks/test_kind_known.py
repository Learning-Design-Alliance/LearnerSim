"""KIND_KNOWN, the kind known and its method half-known: 0 (the default) is byte-identical to the code before the switch, and
its invariants hold as property tests (Hypothesis).

OFF     a world of 300 learners after twelve school days, and a mixed test on it, equal the pre-switch world.py's (git show of
        the parent of the commit that added the switch; HEAD until it is first committed), every array, the log and the main
        stream's state byte for byte. On, they differ (the comparison can fail).
RULE    kind_keep: from 1 - KIND_KNOWN to 1; exactly 1 where the setting is 0 or the link is 1; no lower with a stronger link,
        no higher with a higher setting. kind_grow: stays in [0, 1]; never below the link it started from; no change at KIND_G 0
        or at link 1; equal to 1 - (1 - link)(1 - KIND_G) in exact fractions within 4 units in the last place of 1. Seven
        deliberately broken versions each fail.
SOURCE  the three printed recall rates give .12, .22 and .31, and recall at once gives less than .01.
ANSWER  in attempt, test_score, the evaluator's copy of it, answer_short and answer_kind, the switch multiplies the chance of a
        right answer by exactly kind_keep, whether or not the question names its skill, and draws no random number of its own.
VIEW    in practice, a question after one on the same skill that day whose answer was shown is untouched and teaches the link
        nothing; after another skill, on a new day, or where no answer was shown, the method is fetched. A worked example, a hint
        and a given answer are no fetch. With no answer shown, only a right answer teaches the link. Guesses teach it nothing.
FADE    over days without practice the link keeps the share the skill's own curve gives, and never rises.
PLANT   made by hand: two skills alike or not, 6 questions each in one day. Mixed practice ends with the stronger links and
        blocked practice with exactly one fetch for each skill. Four broken worlds (a same-skill question also teaches; a switch
        does not; a weak link costs nothing; lessons leave it alone) each fail.

    python3 checks/test_kind_known.py
"""
import importlib.util
import os
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
for p in (MODEL / "evaluator", MODEL):
    sys.path.insert(0, str(p))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
import workarounds as WA  # noqa: E402
from hypothesis import HealthCheck, given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

LINE = "KIND_KNOWN, KIND_G = 0.0, 0.22"
Q = settings(max_examples=500, derandomize=True, database=None, deadline=None, report_multiple_bugs=False,
             suppress_health_check=list(HealthCheck))
SEEN = {"link 0": 0, "link 1": 0, "setting 0": 0, "setting 1": 0, "tiny": 0}
unit = st.one_of(st.floats(0, 1), st.sampled_from([0.0, 1e-300, 1e-12, .5, float(np.nextafter(1, 0)), 1.0]))


class put:
    """Set names of world.py for the length of a block."""
    def __init__(self, **kw):
        self.kw = kw

    def __enter__(self):
        self.old = {k: getattr(W, k) for k in self.kw}
        for k, v in self.kw.items():
            setattr(W, k, v)

    def __exit__(self, *a):
        for k, v in self.old.items():
            setattr(W, k, v)


def fails(f, *a):
    """Whether a check refuses what it is given."""
    try:
        f(*a)
    except AssertionError:
        return True
    return False


# ---------------------------------------------------------------------------------------------------------------- OFF
def load_pre():
    add = subprocess.check_output(["git", "log", "-S", LINE, "--format=%H", "--", "model/world.py"], cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    assert "KIND_KNOWN" not in src
    tmp = MODEL / "_world_pre_kind_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_kind", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_kind"] = m
        spec.loader.exec_module(m)
    finally:
        tmp.unlink()
    return m


def state(w):
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    out |= {f"log {k}": np.concatenate(v).tobytes() if v else b"" for k, v in w.log.items()}
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def run(M, n=300, days=12):
    M.N_LEARNERS = n
    w = M.build(0)
    for _ in range(days):
        M.school_day(w)
    y = M.test_score(w, M.MATHS, 12, raw=True)[0]
    return state(w) | {"test": np.asarray(y).tobytes()}


def test_off():
    assert W.KIND_KNOWN == 0.0 and isinstance(W.KIND_KNOWN, float)
    ref = run(load_pre())
    assert run(W) == ref, "KIND_KNOWN 0 differs from the pre-switch code"
    with put(KIND_KNOWN=1.0):
        on = run(W)
    assert {k: on[k] for k in ref} != ref, "KIND_KNOWN 1 changed nothing: the comparison cannot fail"


# --------------------------------------------------------------------------------------------------------------- RULE
def check_keep(f):
    def at(s, a):
        with put(KIND_KNOWN=s):
            return float(np.asarray(f(np.array([a])))[0])

    @Q
    @given(unit, unit, unit, unit)
    def t(a, b, s, r):
        (a0, a1), (s0, s1) = sorted((a, b)), sorted((s, r))
        v = at(s1, a0)
        assert 1 - s1 <= v <= 1
        assert at(0.0, a0) == 1 and at(s1, 1.0) == 1 and at(s1, 0.0) == 1 - s1
        assert at(s1, a1) >= v and at(s0, a0) >= v
        SEEN["link 0"] += a0 == 0
        SEEN["link 1"] += a1 == 1
        SEEN["setting 0"] += s0 == 0
        SEEN["setting 1"] += s1 == 1
        SEEN["tiny"] += 0 < a0 < 1e-9
    t()


def check_grow(f):
    def at(g, a):
        with put(KIND_G=g):
            return float(np.asarray(f(np.array([a])))[0])

    @Q
    @given(unit, unit)
    def t(a, g):
        v = at(g, a)
        assert a <= v <= 1 and at(0.0, a) == a and at(g, 1.0) == 1
        assert abs(Fraction(v) - (1 - (1 - Fraction(a)) * (1 - Fraction(g)))) <= Fraction(4 * float(np.spacing(1.0)))
    t()


BROKEN_KEEP = {"the setting ignored": lambda a: a, "the link ignored": lambda a: 1 - W.KIND_KNOWN * np.ones_like(a),
               "the wrong way round": lambda a: 1 - W.KIND_KNOWN * a, "never a full loss": lambda a: np.maximum(.01, 1 - W.KIND_KNOWN * (1 - a))}
BROKEN_GROW = {"a fixed step": lambda a: np.minimum(1, a + W.KIND_G), "a share of the link": lambda a: a + W.KIND_G * a * (1 - a),
               "fades instead": lambda a: a * (1 - W.KIND_G)}


def test_rule():
    check_keep(W.kind_keep)
    check_grow(W.kind_grow)
    assert min(SEEN.values()) > 0, SEEN
    for check, broken in ((check_keep, BROKEN_KEEP), (check_grow, BROKEN_GROW)):
        for name, f in broken.items():
            if not fails(check, f):
                raise SystemExit(f"RULE accepts a broken rule: {name}")
    w = world()
    for bad in (dict(KIND_KNOWN=-.1), dict(KIND_KNOWN=1.1), dict(KIND_KNOWN=float("nan")), dict(KIND_G=2.0), dict(KIND_G=float("nan"))):
        with put(**bad):
            try:
                W.kind_link(w)
            except ValueError:
                continue
        raise SystemExit(f"{bad} is not refused")


def test_source():
    g = [1 - ((1 - later) / (1 - .25)) ** (1 / 3) for later in (.49, .64, .75, .26)]
    assert [round(x, 2) for x in g[:3]] == [.12, .22, .31] and 0 < g[3] < .01 and W.KIND_G == round(g[1], 2)


# -------------------------------------------------------------------------------------------------------------- ANSWER
def world(n=200, seed=0, links=None):
    W.N_LEARNERS = n
    w = W.build(seed)
    g = np.random.default_rng([seed, 5])
    w.theta[:] = g.random(w.theta.shape) * w.k_tilde * 1.1
    if links is not None:
        with put(KIND_KNOWN=1.0):
            W.kind_link(w)[:] = g.random(w.theta.shape) if links == "any" else links
    return w


def observed(f):
    """The chances of a right answer that RSP.observed is given while f runs."""
    got, real = [], W.RSP.observed

    def spy(q, *a, **k):
        got.append(np.array(q, float))
        return real(q, *a, **k)
    W.RSP.observed = spy
    try:
        f()
    finally:
        W.RSP.observed = real
    return got


def readers(w):
    n = W.N_LEARNERS
    idx, k = np.arange(n), 3
    items = W.comp(W.MATHS, 0) + np.random.default_rng(3).integers(0, W.PER_DOMAIN, n)
    grid = np.broadcast_to(np.random.default_rng(77).integers(0, 6, 16), (n, 16)) + W.comp(W.MATHS, 0)

    def att(cued):
        return lambda b: W._attempt_direct(b, idx, W.MATHS, items, np.full(n, -1), learn=False, help_ok=False, cued=np.full(n, cued))

    def score(select):
        return lambda b: W.test_score(b, W.MATHS, 16, form=77, upto=5, select=select)
    a = w.kind_a
    return {"attempt, named": (att(True), a[idx, items]), "attempt, not named": (att(False), a[idx, items]),
            "test_score, named": (score(False), np.take_along_axis(a, grid, 1)),
            "test_score, not named": (score(True), np.take_along_axis(a, grid, 1)),
            "answer_short": (lambda b: W.answer_short(b, idx, 0, k * W.ITEMS_PER_COMP), a[idx, k]),
            "answer_kind": (lambda b: W.answer_kind(b, idx, 0, k * W.ITEMS_PER_COMP), a[idx, k])}


def check_answers(w, half):
    for name, (ask, link) in readers(w).items():
        with put(HALF_KNOWN=half, KIND_KNOWN=0.0):
            off = observed(lambda: ask(W.branch(w)))[-1]
        with put(HALF_KNOWN=half, KIND_KNOWN=.7):
            on, keep = observed(lambda: ask(W.branch(w)))[-1], W.kind_keep(link)
        assert np.allclose(on, off * keep, rtol=1e-13, atol=0), name
        assert (on <= off).all() and (on < off).any() and (on >= .3 * off * (1 - 1e-13)).all(), name


def test_answers():
    w = world(links="any")
    check_answers(w, 0.0)
    check_answers(w, .5)  # beside the other rival
    real = W.kind_keep

    def unnamed_only(link):  # the planted case: naming the skill cures it, as it does LearnerSim's confusion
        import inspect
        fr = inspect.currentframe().f_back.f_locals
        named = np.all(fr["cued"]) if fr.get("cued") is not None else not fr.get("select", True)
        return np.ones_like(np.asarray(link, float)) if named else real(link)
    with put(kind_keep=unnamed_only):
        for name, (ask, link) in readers(w).items():
            if name.endswith(", named"):
                with put(KIND_KNOWN=.7):
                    on = observed(lambda: ask(W.branch(w)))[-1]
                off = observed(lambda: ask(W.branch(w)))[-1]
                assert not np.allclose(on, off * real_keep(real, link)), "ANSWER accepts a rule that naming the skill cures"
    ends = []  # no draw of its own
    for s in (0.0, 1.0):
        b = W.branch(w)
        with put(KIND_KNOWN=s):
            W.test_score(b, W.MATHS, 16)
        ends.append(repr(b.rng.bit_generator.state))
    assert ends[0] == ends[1]
    n, m = W.N_LEARNERS, 12  # the evaluator's own copy of the scoring
    pool = np.arange(W.comp(W.MATHS, 0), W.comp(W.MATHS, 5) + 1)
    with put(KIND_KNOWN=1.0):
        a, b = W.branch(w), W.branch(w)
        f = np.random.default_rng(77)
        k1 = pool[f.integers(0, len(pool), size=m)]
        item = k1 * W.ITEMS_PER_COMP + f.integers(0, W.ITEMS_PER_COMP, size=m)
        delta = np.broadcast_to(w.delta_item[item], (n, m))
        a_it = np.broadcast_to(w.item_a[item], (n, m)) if W.OBS_2PL else None
        y = W.test_score(a, W.MATHS, m, comps=pool, form=77, item_table=True, raw=True)[0]
        z = WA._score(W, b, W.MATHS, np.broadcast_to(k1, (n, m)), delta, a_it, 77, "cr", 0.0, True, True, 4, pool)[0]
    assert np.array_equal(y, z), "the evaluator's copy of test_score answers differently"


def real_keep(real, link):
    with put(KIND_KNOWN=.7):
        return real(link)


# ---------------------------------------------------------------------------------------------------------------- VIEW
def ask(w, k, **kw):
    """One question on skill k of maths for everyone, no help asked for; returns the change in the links of k."""
    n = W.N_LEARNERS
    c = W.comp(W.MATHS, k)
    before = W.kind_link(w)[:, c].copy()
    kw = {"help_ok": False, "cued": np.ones(n, bool), "tau": np.full(n, 3.0)} | kw
    y = W._attempt_direct(w, np.arange(n), W.MATHS, np.full(n, c), np.full(n, -1), **kw)
    return w.kind_a[:, c] - before, before, y


def test_view():
    n = 200
    with put(KIND_KNOWN=1.0):
        w = world(n, links=.2)
        grow = float(W.kind_grow(.2)) - .2
        d, _, _ = ask(w, 0)
        assert np.allclose(d, grow, atol=1e-12)                       # the day's first question is a fetch
        with put(KIND_KNOWN=0.0):
            off = observed(lambda: ask(W.branch(w), 0))[-1]
        same = observed(lambda: ask(W.branch(w), 0))[-1]
        assert np.array_equal(same, off)                              # in view: the answer is untouched
        assert (ask(W.branch(w), 0)[0] == 0).all()                    # and nothing is learned
        assert np.allclose(ask(W.branch(w), 1)[0], grow, atol=1e-12)  # a switch is a fetch
        b = W.branch(w)
        b.day += 1
        assert (ask(b, 0)[0] > 0).all()                               # so is a new day
        for sup in (W.HINT, W.HINT_AI, W.ANSWER_AI):                  # a hint or a given answer is not
            assert (ask(W.branch(w), 1, support=np.full(n, sup))[0] == 0).all()
        assert (ask(W.branch(w), 1, assist=np.ones(n, bool))[0] == 0).all()
        assert (ask(W.branch(w), 1, tau=np.full(n, -9.0))[0] == 0).all()  # nor a guess
        hidden = next(f for f in W.FEEDBACK_TYPES if not W.feedback_shows_answer(f))
        b = W.branch(w)
        w1 = W.kind_link(b)
        w1[:] = .9
        d, _, y = ask(b, 1, feedback=hidden)                          # no answer shown: only a right answer teaches
        assert y.any() and (~y).any() and (d[y] > 0).all() and (d[~y] == 0).all()
        d, _, y = ask(b, 1, feedback=hidden)                          # and the method is not in view afterwards
        assert (d[y] > 0).all()


# ---------------------------------------------------------------------------------------------------------------- FADE
def test_fade():
    with put(KIND_KNOWN=1.0):
        w = world(links="any")
        a0, cal = w.kind_a.copy(), W.calendar(w.day)
        w.last_prac[:, ::2] = cal
        w.last_prac[:, 1::2] = -1
        w.decay_cal = cal
        steps = W.branch(w)
        W.decay_to(w, cal + 30)
        for t in range(1, 31):
            before = steps.kind_a.copy()
            W.decay_to(steps, cal + t)
            assert (steps.kind_a <= before).all()
        want = a0 / (1 + 30 / w.half)
        assert np.allclose(w.kind_a[:, ::2], want[:, ::2], rtol=1e-12) and np.array_equal(w.kind_a[:, 1::2], a0[:, 1::2])
        assert np.allclose(steps.kind_a, w.kind_a, rtol=1e-12)        # in one jump or day by day


# --------------------------------------------------------------------------------------------------------------- PLANT
def day_of(order, like):
    """The links of two skills, and the share right on a named test, after a lesson and 6 questions each."""
    w = world(150, seed=1, links=0.0)
    w.sim[W.comp(W.MATHS, 0)] = like
    W.kind_link(w)
    W._lesson_targeted(w, np.arange(150), [W.comp(W.MATHS, 0), W.comp(W.MATHS, 1)])
    for k in order:
        ask(w, k, cued=np.full(150, order == BLOCKED))
    y = W.test_score(w, W.MATHS, 40, form=5, comps=np.array([W.comp(W.MATHS, 0), W.comp(W.MATHS, 1)]), select=False)
    return w.kind_a[:, [W.comp(W.MATHS, 0), W.comp(W.MATHS, 1)]], float(np.mean(y))


BLOCKED, MIXED = [0] * 6 + [1] * 6, [0, 1] * 6


def check_plant():
    with put(KIND_KNOWN=1.0):
        for like in (0.0, .9):
            (a, right_a), (b, right_b) = day_of(BLOCKED, like), day_of(MIXED, like)
            assert np.allclose(a, 1 - (1 - W.KIND_G) ** 2, atol=1e-12), "blocked: one lesson and one fetch"
            assert np.allclose(b, 1 - (1 - W.KIND_G) ** 7, atol=1e-12), "mixed: one lesson and six fetches"
            assert right_b > right_a, "mixed practice does not win on the named test"
    with put(KIND_KNOWN=0.0):
        assert day_of(MIXED, .9)[1] <= day_of(BLOCKED, .9)[1] + .02, "without the rival mixed wins on a named test"


def test_plant():
    check_plant()
    view = W.kind_in_view
    broken = {"a same-skill question also teaches": dict(kind_in_view=lambda w, idx, k, cal: view(w, idx, k, cal) & False),
              "a switch does not": dict(kind_in_view=lambda w, idx, k, cal: view(w, idx, k, cal) | (w.kind_prev_cal[idx] == cal)),
              "a weak link costs nothing": dict(kind_keep=lambda a: np.ones_like(np.asarray(a, float))),
              "lessons leave the link alone": dict(kind_lesson=lambda w, ix: None)}
    for name, kw in broken.items():
        with put(**kw):
            if not fails(check_plant):
                raise SystemExit(f"PLANT accepts a broken world: {name}")


if __name__ == "__main__":
    for f in (test_off, test_rule, test_source, test_answers, test_view, test_fade, test_plant):
        f()
        print("PASS", f.__name__, flush=True)
    print("reach", SEEN)
