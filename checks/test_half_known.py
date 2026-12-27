"""HALF_KNOWN, half-known methods: 0 (the default) is byte-identical to the code before the switch, and its invariants hold as
property tests (Hypothesis).

OFF     a world of 300 learners after twelve school days, and a mixed test on it, equal the pre-switch world.py's (git show of
        the parent of the commit that added the switch; HEAD until it is first committed), every array, the log and the main
        stream's state byte for byte. On, they differ (the comparison can fail).
SHARE   half_known_share: between 0 and 1; exactly 0 where the setting is 0, no neighbour is alike or no neighbour is known at
        all; exactly 1/2 for two equally known, identical methods at the setting 1; no lower when a neighbour is known better,
        is more alike or the setting is higher, no higher when the learner's own level is higher (each within 4 units in the
        last place, the rounding of one sum and one division); equal to the ratio in exact fractions within the same bound.
        Seven deliberately broken versions each fail.
WORLD   half_known: the same share for a learner and skill in any shape; equal to a sum over neighbours done by hand; the first
        and the last skill of a subject have one neighbour, never one in another subject; a setting below 0 or not finite is refused.
ANSWER  in attempt, test_score, the evaluator's copy of it, answer_short and answer_kind, the switch takes exactly the share
        half_known gives from the unsure part of the answer, whether or not the question names its skill, and draws no random
        number of its own. The chance of a right answer is never above the chance without it and never below what the learners who
        know the method give. A version that acts only on unnamed questions fails.
LOPSIDED  of two alike skills, the better known one's method takes the larger share of the other's answers.

    python3 checks/test_half_known.py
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

LINE = "HALF_KNOWN = 0.0"
Q = settings(max_examples=500, derandomize=True, database=None, deadline=None, report_multiple_bugs=False,
             suppress_health_check=list(HealthCheck))
SEEN = {"own 0": 0, "near 0": 0, "setting 0": 0, "tiny": 0, "near above 1": 0}
ULPS = 4
level = st.one_of(st.floats(0, 1), st.sampled_from([0.0, 1e-300, 1e-12, .5, 1.0]))


class put:
    """Set constants of world.py for the length of a block."""
    def __init__(self, **kw):
        self.kw = kw

    def __enter__(self):
        self.old = {k: getattr(W, k) for k in self.kw}
        for k, v in self.kw.items():
            setattr(W, k, v)

    def __exit__(self, *a):
        for k, v in self.old.items():
            setattr(W, k, v)


# ---------------------------------------------------------------------------------------------------------------- OFF
def load_pre():
    add = subprocess.check_output(["git", "log", "-S", LINE, "--format=%H", "--", "model/world.py"], cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    assert "HALF_KNOWN" not in src
    tmp = MODEL / "_world_pre_half_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_half", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_half"] = m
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
    assert W.HALF_KNOWN == 0.0 and isinstance(W.HALF_KNOWN, float)
    ref = run(load_pre())
    assert run(W) == ref, "HALF_KNOWN 0 differs from the pre-switch code"
    with put(HALF_KNOWN=1.0):
        assert run(W) != ref, "HALF_KNOWN 1 changed nothing: the comparison cannot fail"


# -------------------------------------------------------------------------------------------------------------- SHARE
def check_share(f):
    """The SHARE properties of a share(own, near) function; raises AssertionError where one fails."""
    def at(h, own, near):
        with put(HALF_KNOWN=h):
            v = np.asarray(f(np.array([own]), np.array([near])))
        assert v.shape == (1,)
        return float(v[0])

    @Q
    @given(level, level, st.floats(0, 2), st.floats(0, 2), level, level)
    def t(own_a, own_b, near_a, near_b, h_a, h_b):
        (lo, hi), (n0, n1), (h0, h1) = sorted((own_a, own_b)), sorted((near_a, near_b)), sorted((h_a, h_b))
        v = at(h1, lo, n1)
        assert 0 <= v <= 1
        assert at(0.0, lo, n1) == 0 and at(h1, lo, 0.0) == 0
        slack = ULPS * np.spacing(1.0)
        assert at(h1, hi, n1) <= v * (1 + slack)
        assert at(h1, lo, n0) <= v * (1 + slack) and at(h0, lo, n1) <= v * (1 + slack)
        w = h1 * n1
        if w > 0:  # in exact fractions, from the rounded weight
            exact = Fraction(w) / (Fraction(lo) + Fraction(w))
            assert abs(Fraction(v) - exact) <= exact * Fraction(slack)
        if lo > 0:
            assert at(1.0, lo, lo) == .5
        SEEN["own 0"] += lo == 0
        SEEN["near 0"] += n0 == 0
        SEEN["setting 0"] += h0 == 0
        SEEN["tiny"] += 0 < lo < 1e-9
        SEEN["near above 1"] += n1 > 1
    t()


def _ratio(own, w):
    own, w = np.broadcast_arrays(np.asarray(own, float), np.asarray(w, float))
    return np.divide(w, own + w, out=np.zeros(own.shape), where=w > 0)


BROKEN = {"own level ignored": lambda own, near: _ratio(1.0, W.HALF_KNOWN * near),
          "the setting ignored": lambda own, near: _ratio(own, near),
          "the other way round": lambda own, near: _ratio(W.HALF_KNOWN * near, own),
          "the setting outside the weight": lambda own, near: W.HALF_KNOWN * _ratio(own, near),
          "never above a half": lambda own, near: np.minimum(.5, _ratio(own, W.HALF_KNOWN * near)),
          "squared weights": lambda own, near: _ratio(own ** 2, (W.HALF_KNOWN * near) ** 2),
          "a small floor": lambda own, near: np.maximum(1e-6, _ratio(own, W.HALF_KNOWN * near))}


def test_share():
    check_share(W.half_known_share)
    assert min(SEEN.values()) > 0, SEEN
    for name, f in BROKEN.items():
        try:
            check_share(f)
        except AssertionError:
            continue
        raise SystemExit(f"SHARE accepts a broken rule: {name}")


# -------------------------------------------------------------------------------------------------------------- WORLD
def world(n=200, seed=0):
    W.N_LEARNERS = n
    w = W.build(seed)
    g = np.random.default_rng([seed, 5])
    w.theta[:] = g.random(w.theta.shape) * w.k_tilde * 1.1
    return w


def by_hand(w, i, k, L):
    own = min(max(w.theta[i, k] / L[i, k], 0), 1)
    near = 0.0
    for j in (k - 1, k + 1):
        if 0 <= j < W.K and j // W.PER_DOMAIN == k // W.PER_DOMAIN:
            near += w.sim[min(j, k)] * min(max(w.theta[i, j] / L[i, j], 0), 1)
    near *= W.HALF_KNOWN
    return near / (own + near) if near > 0 else 0.0


def test_world():
    w = world()
    L = w.limit()
    idx = np.arange(W.N_LEARNERS)
    grid = np.broadcast_to(np.arange(W.K), (len(idx), W.K))
    for h in (.3, 1.0):
        with put(HALF_KNOWN=h):
            full = W.half_known(w, idx[:, None], grid, L)
            assert full.max() > .3
            for k in range(W.K):
                assert np.array_equal(W.half_known(w, idx, np.full(len(idx), k), L), full[:, k])
                assert np.array_equal(W.half_known(w, idx, k, L), full[:, k])
                for i in range(0, len(idx), 40):
                    assert abs(full[i, k] - by_hand(w, i, k, L)) < 1e-12
    P = W.PER_DOMAIN
    with put(HALF_KNOWN=1.0):  # a subject's first skill does not hear of the one before it, nor its last of the one after
        a = W.half_known(w, idx, P, L), W.half_known(w, idx, P - 1, L)
        w.sim[P - 1] = 1.0
        assert np.array_equal(a[0], W.half_known(w, idx, P, L)) and np.array_equal(a[1], W.half_known(w, idx, P - 1, L))
    for bad in (-.1, float("nan"), float("inf")):
        with put(HALF_KNOWN=bad):
            try:
                W.half_known(w, idx, 0, L)
            except ValueError:
                continue
        raise SystemExit(f"HALF_KNOWN {bad} is not refused")


# ------------------------------------------------------------------------------------------------------------- ANSWER
def calls(f):
    """The (chance when not sure, chance of being sure) pairs respond() is asked for while f runs."""
    got, real = [], W.respond

    def spy(q, kn):
        got.append((np.array(q, float), np.array(kn, float)))
        return real(q, kn)
    W.respond = spy
    try:
        f()
    finally:
        W.respond = real
    return got


def readers(w):
    n = W.N_LEARNERS
    idx, k = np.arange(n), 3
    L = w.limit()
    items = W.comp(W.MATHS, 0) + np.random.default_rng(3).integers(0, W.PER_DOMAIN, n)

    def att(cued):
        return lambda b: W._attempt_direct(b, idx, W.MATHS, items, np.full(n, -1), learn=False, help_ok=False,
                                           cued=np.full(n, cued))

    def score(select):
        return lambda b: W.test_score(b, W.MATHS, 16, form=77, upto=5, select=select)
    own = lambda: W.half_known(w, idx, items, L)
    grid = np.broadcast_to(np.random.default_rng(77).integers(0, 6, 16), (n, 16)) + W.comp(W.MATHS, 0)
    on_grid = lambda: W.half_known(w, idx[:, None], grid, L)
    return {"attempt, named": (att(True), own), "attempt, not named": (att(False), own),
            "test_score, named": (score(False), on_grid), "test_score, not named": (score(True), on_grid),
            "answer_short": (lambda b: W.answer_short(b, idx, 0, k * W.ITEMS_PER_COMP), lambda: W.half_known(w, idx, k, L)),
            "answer_kind": (lambda b: W.answer_kind(b, idx, 0, k * W.ITEMS_PER_COMP), lambda: W.half_known(w, idx, k, L))}


def check_answers(w):
    for name, (ask, share) in readers(w).items():
        with put(HALF_KNOWN=1.0):
            pairs, b = calls(lambda: ask(W.branch(w))), share()
        assert len(pairs) >= 2 and len(pairs) % 2 == 0, (name, len(pairs))
        for (q0, kn0), (q1, kn1) in zip(pairs[::2], pairs[1::2]):
            assert np.array_equal(kn0, kn1) and np.array_equal(q1, (1 - b) * q0), name
            on, off = W.respond(q1, kn1), W.respond(q0, kn0)
            assert (on <= off).all() and (on >= kn0 * (1 - W.SLIP)).all() and (on < off).any(), name


def test_answers():
    w = world()
    check_answers(w)
    real = W.half_known

    def unnamed_only(w_, idx, k, L):  # the planted case: naming the skill cures it, as it does LearnerSim's confusion
        import inspect
        fr = inspect.currentframe().f_back.f_locals
        named = np.all(fr["cued"]) if fr.get("cued") is not None else not fr.get("select", True)
        return real(w_, idx, k, L) * (0.0 if named else 1.0)
    W.half_known = unnamed_only
    try:
        check_answers(w)
    except AssertionError as e:
        assert "named" in str(e)
    else:
        raise SystemExit("ANSWER accepts a rule that naming the skill cures")
    finally:
        W.half_known = real
    # no draw of its own: a test's main stream ends in the same state on and off
    ends = []
    for h in (0.0, 1.0):
        b = W.branch(w)
        with put(HALF_KNOWN=h):
            W.test_score(b, W.MATHS, 16)
        ends.append(repr(b.rng.bit_generator.state))
    assert ends[0] == ends[1]
    # the evaluator's own copy of the scoring
    n, m = W.N_LEARNERS, 12
    pool = np.arange(W.comp(W.MATHS, 0), W.comp(W.MATHS, 5) + 1)
    with put(HALF_KNOWN=1.0):
        a, b = W.branch(w), W.branch(w)
        k1 = pool[np.random.default_rng(77).integers(0, len(pool), m)]
        f = np.random.default_rng(77)
        f.integers(0, len(pool), size=m)
        item = k1 * W.ITEMS_PER_COMP + f.integers(0, W.ITEMS_PER_COMP, size=m)
        delta = np.broadcast_to(w.delta_item[item], (n, m))
        a_it = np.broadcast_to(w.item_a[item], (n, m)) if W.OBS_2PL else None
        y = W.test_score(a, W.MATHS, m, comps=pool, form=77, item_table=True, raw=True)[0]
        z = WA._score(W, b, W.MATHS, np.broadcast_to(k1, (n, m)), delta, a_it, 77, "cr", 0.0, True, True, 4, pool)
        z = z[0] if isinstance(z, tuple) else z
    assert np.array_equal(y, z), "the evaluator's copy of test_score answers differently"


def test_lopsided():
    w = world()
    w.sim[:] = 0
    w.sim[0] = 1.0
    L, idx = w.limit(), np.arange(W.N_LEARNERS)
    lev = np.clip(w.theta / L, 0, 1)
    weak_first = lev[:, 0] < lev[:, 1]
    with put(HALF_KNOWN=1.0):
        on0, on1 = W.half_known(w, idx, 0, L), W.half_known(w, idx, 1, L)
    assert weak_first.any() and (~weak_first).any()
    assert (on0 > on1)[weak_first].all() and (on0 <= on1)[~weak_first].all()


if __name__ == "__main__":
    for f in (test_off, test_share, test_world, test_answers, test_lopsided):
        f()
        print("PASS", f.__name__, flush=True)
    print("reach", SEEN)
