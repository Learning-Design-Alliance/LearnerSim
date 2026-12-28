"""START_SKILL_SD, starts that differ from skill to skill: 0 (the default) is byte-identical to the code before the switch, and
its invariants hold as property tests (Hypothesis).

OFF     a world of 300 learners as built and after three school days equals the pre-switch world.py's (git show of the parent of
        the commit that added the switch; HEAD until it is first committed), every array, the log and the main stream's state
        byte for byte. On, they differ (the comparison can fail).
RULE    spread_start, for any starts, offsets and limits: each learner's sum is what it was, to 1e-9 of it; no start is below 0
        or above its cap; two skills that are not at their caps keep the ratio of their starts times the ratio of their offsets;
        a higher offset never lowers its own skill's start nor raises another's; equal offsets change nothing. Seven
        deliberately broken versions each fail.
WORLD   on, every learner's mean start in every subject is what it was to 1e-12, no start passes the learner's limit, and nothing
        else in the new world differs but what is worked out from the starts (STARTS); no other random number moves. One offset a
        skill serves every learner. START_SKILL_Z replaces the draw, and turned round it turns the gap round.
REFUSED settings outside their range, and a START_SKILL_Z of the wrong length.
EVALUATE the design evaluator's install sets both.

    python3 checks/test_start_by_skill.py
"""
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
from hypothesis import HealthCheck, given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

LINE = "START_SKILL_SD, START_SKILL_Z = 0.0, ()"
Q = settings(max_examples=400, derandomize=True, database=None, deadline=None, report_multiple_bugs=False,
             suppress_health_check=list(HealthCheck))
SEEN = {"a skill at its cap": 0, "two at their caps": 0, "none at a cap": 0, "cap equal to the start": 0, "offsets far apart": 0}
STARTS = {"theta", "theta0", "peak", "fam", "fam_peak", "dur", "theta_last"}  # the starts, and what build works out from them
H = 2 ** -.5
PAIRS = (H, -H) * 4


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
    assert "START_SKILL_SD" not in src
    tmp = MODEL / "_world_pre_start_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_start", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_start"] = m
        spec.loader.exec_module(m)
    finally:
        tmp.unlink()
    return m


def state(w):
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    out |= {f"log {k}": np.concatenate(v).tobytes() if v else b"" for k, v in w.log.items()}
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def run(M, n=300, days=3):
    M.N_LEARNERS = n
    w = M.build(0)
    out = {f"built {k}": v for k, v in state(w).items()}
    for _ in range(days):
        M.school_day(w)
    return out | state(w)


def test_off():
    assert W.START_SKILL_SD == 0.0 and isinstance(W.START_SKILL_SD, float) and W.START_SKILL_Z == ()
    ref = run(load_pre())
    assert run(W) == ref, "START_SKILL_SD 0 differs from the pre-switch code"
    with put(START_SKILL_Z=PAIRS):
        assert run(W) == ref, "START_SKILL_Z alone, with START_SKILL_SD 0, changes something"
    with put(START_SKILL_SD=.45):
        on = run(W)
    assert on != ref, "START_SKILL_SD .45 changed nothing: the comparison cannot fail"


# --------------------------------------------------------------------------------------------------------------- RULE
level = st.floats(.01, 3)


@st.composite
def cases(draw):
    """One learner's starts, offsets (log scale) and caps, on 2 to 8 skills."""
    k = draw(st.integers(2, 8))
    x = np.array(draw(st.lists(level, min_size=k, max_size=k)))
    z = np.array(draw(st.lists(st.one_of(st.floats(-3, 3), st.sampled_from([0., -10., 10.])), min_size=k, max_size=k)))
    room = np.array(draw(st.lists(st.one_of(st.floats(1, 12), st.just(1.)), min_size=k, max_size=k)))
    return x, z, x * room


def check_spread(f):
    def one(x, z, cap):
        return np.asarray(f(x[None], np.exp(z), cap[None]))[0]

    @Q
    @given(cases(), st.integers(0, 7), st.floats(.01, 2))
    def t(c, j, up):
        x, z, cap = c
        y, tol = one(x, z, cap), 1e-9 * x.sum()
        assert abs(y.sum() - x.sum()) <= tol
        assert (y >= 0).all() and (y <= cap).all()
        free = y < cap
        r = y[free] / (x * np.exp(z))[free]
        if free.sum() > 1 and y[free].min() > 1e-6 * x.sum():  # below that what is left over is rounding
            assert r.max() - r.min() <= 1e-6 * r.max()
        j %= len(x)
        z2 = z.copy()
        z2[j] += up
        y2 = one(x, z2, cap)
        assert y2[j] >= y[j] - tol and (np.delete(y2, j) <= np.delete(y, j) + tol).all()
        assert np.allclose(one(x, np.full(len(x), z[0]), cap), x, rtol=1e-12, atol=0)
        SEEN["a skill at its cap"] += (~free).any()
        SEEN["two at their caps"] += (~free).sum() > 1
        SEEN["none at a cap"] += free.all()
        SEEN["cap equal to the start"] += (cap == x).any()
        SEEN["offsets far apart"] += np.ptp(z) > 10
    t()


def scaled(x, m):
    return x * m * (x.sum(1) / (x * m).sum(1))[:, None]


BROKEN = {"not scaled back": lambda x, m, cap: np.minimum(x * m, cap),
          "scaled by the offsets' mean, not the learner's": lambda x, m, cap: np.minimum(x * m / m.mean(), cap),
          "no cap": lambda x, m, cap: scaled(x, m),
          "cut at the cap and lost": lambda x, m, cap: np.minimum(scaled(x, m), cap),
          "what is cut goes to all alike": lambda x, m, cap: (lambda y: np.minimum(y + (x - y).sum(1, keepdims=True) / x.shape[1], cap))(np.minimum(scaled(x, m), cap)),
          "the offsets turned round": lambda x, m, cap: W.spread_start(x, 1 / m, cap),
          "nothing done": lambda x, m, cap: x.copy()}


def test_rule():
    check_spread(W.spread_start)
    assert min(SEEN.values()) > 0, SEEN
    for name, f in BROKEN.items():
        if not fails(check_spread, f):
            raise SystemExit(f"RULE accepts a broken rule: {name}")
    y = W.spread_start(np.array([[.1, .1, .1, .1]]), np.array([4., 2., 1., 1.]), np.array([[.15, 1., 1., 1.]]))  # by hand
    assert np.allclose(y, [[.15, .125, .0625, .0625]], rtol=1e-12)


# -------------------------------------------------------------------------------------------------------------- WORLD
def built(n=300, seed=0, **kw):
    W.N_LEARNERS = n
    with put(**kw):
        return W.build(seed)


def by_subject(x):
    return x.reshape(len(x), W.N_DOMAINS, W.PER_DOMAIN)


def check_world():
    for seed in (0, 1):
        off = built(seed=seed)
        for kw in ({"START_SKILL_SD": .45}, {"START_SKILL_SD": 2.0}, {"START_SKILL_SD": .7, "START_SKILL_Z": PAIRS}):
            on = built(seed=seed, **kw)
            assert np.allclose(by_subject(on.theta).mean(2), by_subject(off.theta).mean(2), rtol=1e-12, atol=0), "a learner's mean start moved"
            assert (on.theta <= on.k_tilde).all() and (on.theta <= on.limit()).all() and (on.theta > 0).all()
            a, b = state(off), state(on)
            assert a.keys() == b.keys() and {k for k in a if a[k] != b[k]} <= STARTS, {k for k in a if a[k] != b[k]} - STARTS
            assert a["theta"] != b["theta"]


def test_world():
    check_world()
    real = W.start_by_skill
    broken = {"one more number drawn for the learners": dict(start_by_skill=lambda t, k, s: t * np.exp(.45 * np.random.default_rng(s).standard_normal(t.shape))),
              "the subject's mean over the class, not each learner's": dict(start_by_skill=lambda t, k, s: real(t, k, s) * (1 + 1e-6 * np.arange(len(t)))[:, None]),
              "the limits moved too": dict(start_by_skill=lambda t, k, s: (k.__imul__(1.001), real(t, k, s))[1])}
    for name, kw in broken.items():
        with put(**kw):
            if not fails(check_world):
                raise SystemExit(f"WORLD accepts a broken world: {name}")
    off = built()
    on = built(START_SKILL_SD=.45)
    r = by_subject(np.log(on.theta / off.theta))
    r = r - r[:, :, :1]                                               # one offset a skill, the same for every learner not at a limit
    assert (np.ptp(r, axis=0) < 1e-9).mean() > .9
    a, b = (built(START_SKILL_SD=.7, START_SKILL_Z=z) for z in (PAIRS, tuple(-x for x in PAIRS)))
    k = W.comp(W.MATHS, 5)
    free = (a.theta < a.k_tilde).all(1) & (b.theta < b.k_tilde).all(1)
    gap = lambda w: np.log(w.theta[free, k + 1] / w.theta[free, k])  # noqa: E731
    base = np.log(off.theta[free, k + 1] / off.theta[free, k])
    assert free.mean() > .9 and np.allclose(gap(a) - base, 2 ** .5 * .7) and np.allclose(gap(b) - base, -2 ** .5 * .7)
    draws = np.array([by_subject(np.log(built(50, s, START_SKILL_SD=.3).theta) - np.log(built(50, s).theta))[0] for s in range(12)])
    assert abs(draws.std(axis=2, ddof=1).mean() / .3 - .965) < .1    # the spread asked for (a normal SD from 8 reads .965 of it)


def test_refused():
    for bad in (dict(START_SKILL_SD=-.1), dict(START_SKILL_SD=2.1), dict(START_SKILL_SD=float("nan")), dict(START_SKILL_SD=.3, START_SKILL_Z=(1., -1.)),
                dict(START_SKILL_SD=.3, START_SKILL_Z=(6.,) * 8), dict(START_SKILL_SD=.3, START_SKILL_Z=(float("nan"),) * 8)):
        try:
            built(50, **bad)
        except W.ConfigError:
            continue
        raise SystemExit(f"{bad} is not refused")


def test_evaluate():
    code = ("import sys; sys.path[:0] = ['evaluator', '.']; import evaluate as E; "
            f"W = E.install('x', 50, {{'worlds': {{'x': {{'set': {{'START_SKILL_SD': 1, 'START_SKILL_Z': {list(PAIRS)}}}}}}}}}); "
            f"assert W.START_SKILL_SD == 1.0 and W.START_SKILL_Z == {PAIRS}; W.build(0)")
    subprocess.run([sys.executable, "-c", code], cwd=MODEL, check=True)


if __name__ == "__main__":
    for f in (test_off, test_rule, test_world, test_refused, test_evaluate):
        f()
        print("PASS", f.__name__, flush=True)
    print("reach", SEEN)
