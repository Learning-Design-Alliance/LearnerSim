"""G9_TT_RHO_A and G9_TT_RHO_U, the durable share of what is gained from answering, with and without the answer shown: -1 (the default) is
byte-identical to the code before them, and their invariants hold as property tests (Hypothesis).

OFF     worlds of 300 learners after eight school days, four rounds of questions and a gap equal the pre-switch world.py's (git show of the
        parent of the commit that added the switches; HEAD until it is first committed), byte for byte: with G9_TT 0, and with G9_TT 2 and
        one share for all. On, they differ (the comparison can fail).
SPLIT   the labile trace rises by (1 - share) x gain / ret, the share being the one for that kind of event: a lesson or a reread G9_TT_RHO,
        an answer with the answer shown G9_TT_RHO_A, one without G9_TT_RHO_U; within 8 ulps of the parts added.
NOW     at the moment of the event the shares change neither the level nor any draw: only what is left later differs.
LATER   a larger share never leaves less of the level, at any gap, and a share of 1 leaves nothing in the labile trace from that event.
OTHERS  the share for one kind of event changes nothing after an event of another kind.
STUDIED with R55_WE 2 a worked example that is studied takes the share for reading.
REFUSED a share outside [0, 1], and either share without G9_TT 2.
Each invariant is also run on a broken version of the rule, which must fail it. Questions on several skills are in OFF, SPLIT and NOW.

Not claimed: that learning is split this way, or any share.

    python3 checks/test_split_shares.py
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
from hypothesis import HealthCheck, Phase, given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

Q = settings(max_examples=40, derandomize=True, database=None, deadline=None, report_multiple_bugs=False, phases=[Phase.generate],
             suppress_health_check=list(HealthCheck))
LINE, N = "G9_TT_RHO_A, G9_TT_RHO_U = -1.0, -1.0", 200
OFF = {"G9_TT": 0, "G9_TT_RHO": 0.0, "G9_TT_RHO_A": -1.0, "G9_TT_RHO_U": -1.0, "R55_WE": 0}


def load(src, name):
    tmp = MODEL / f"_{name}_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location(name, tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules[name] = m
        spec.loader.exec_module(m)
    finally:
        tmp.unlink()
    return m


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", LINE, "--format=%H", "--", "model/world.py"], cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    assert "G9_TT_RHO_A" not in src
    return load(src, "world_pre_split")


class switched:
    def __init__(self, M, **sets):
        self.M, self.sets = M, sets

    def __enter__(self):
        for k, v in self.sets.items():
            setattr(self.M, k, v)

    def __exit__(self, *a):
        for k in self.sets:
            setattr(self.M, k, OFF[k])


def state(w):
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    out |= {f"log {k}": np.concatenate(v).tobytes() if v else b"" for k, v in w.log.items()}
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def test_off():
    def run(M, **sets):
        with switched(M, **sets):
            M.N_LEARNERS = 300
            w = M.build(0)
            for _ in range(8):
                M.school_day(w)
            for fb in ("none", "correct_answer", "kr", None):
                M.attempt(w, np.arange(300), 0, np.where(np.arange(300) % 2, 0, -1), np.where(np.arange(300) % 2, -1, 0), feedback=fb)
                w.day += 2
                M.decay_to(w, M.calendar(w.day))
            return state(w)
    pre = load_pre()
    assert (W.G9_TT, W.G9_TT_RHO_A, W.G9_TT_RHO_U) == (0, -1, -1)
    assert run(W) == run(pre), "off differs from the pre-switch code"
    one = run(pre, G9_TT=2, G9_TT_RHO=.3)
    assert run(W, G9_TT=2, G9_TT_RHO=.3) == one, "one share for all differs from the pre-switch code"
    for name in ("G9_TT_RHO_A", "G9_TT_RHO_U"):
        assert run(W, G9_TT=2, G9_TT_RHO=.3, **{name: .8}) != one, f"{name} changed nothing: the comparison cannot fail"


_BASE = {}


def base(M, seed):
    """Learners a few days after lessons and practice."""
    if (M.__name__, seed) not in _BASE:
        M.N_LEARNERS = N
        w = M.build(seed)
        for _ in range(3):
            M.school_day(w)
        w.day += 3
        M.decay_to(w, M.calendar(w.day))
        _BASE[M.__name__, seed] = w
    return _BASE[M.__name__, seed]


EVENTS = ("lesson", "reread", "shown", "not shown", "several, shown", "several, not shown")


def after(M, w0, event, read, a, u, assist=False, we=0):
    """The world after one event for everybody under SPLIT with these three shares, and the skills it was about."""
    w, n, none = M.branch(w0), np.arange(N), np.full(N, -1)
    with switched(M, G9_TT=2, G9_TT_RHO=read, G9_TT_RHO_A=a, G9_TT_RHO_U=u, R55_WE=we):
        if event == "lesson":
            M.case_lesson(w, n, 0, "tell")
        elif event == "reread":
            M.restudy(w, n, 0)
        else:
            many = event.startswith("several")
            M.attempt(w, n, 0, none if many else np.zeros(N, int), np.zeros(N, int) if many else none, help_ok=False, fmt=None if many else "cr",
                      assist=np.full(N, assist), feedback="none" if "not" in event else "correct_answer")
    return w, (list(w.hyper[0][1]) if event.startswith("several") else [0])


def own(event, read, a, u):
    return read if event in ("lesson", "reread") else (u if "not" in event else a)


SHARE, SEEDS, EVENT = st.floats(0, 1), st.integers(0, 1), st.sampled_from(EVENTS)


def split(M):
    @Q
    @given(SEEDS, EVENT, SHARE, SHARE, SHARE)
    def t(seed, event, read, a, u):
        w0 = base(M, seed)
        w, ks = after(M, w0, event, read, a, u)
        all_in, _ = after(M, w0, event, 0.0, 0.0, 0.0)                                # nothing durable: the whole gain is in the trace
        G0, G, G_all = (np.asarray(x.g9_G[:, ks], np.longdouble) for x in (w0, w, all_in))
        want = G0 + (1 - np.longdouble(own(event, read, a, u))) * (G_all - G0)
        assert (np.abs(G - want) <= 8 * np.spacing(np.float64(G_all) + 1e-300)).all()
        assert (G_all > G0).any(), "nothing was gained: the check says nothing"
    t()


def now(M):
    @Q
    @given(SEEDS, EVENT, SHARE, SHARE, SHARE)
    def t(seed, event, read, a, u):
        x, y = (after(M, base(M, seed), event, *s)[0] for s in ((read, a, u), (0.0, 0.0, 0.0)))
        sx, sy = state(x), state(y)
        sx.pop("g9_G"), sy.pop("g9_G")
        assert sx == sy
    t()


def later(M):
    @Q
    @given(SEEDS, st.sampled_from(("shown", "not shown")), SHARE, SHARE, st.integers(0, 120))
    def t(seed, event, s1, s2, gap):
        w0, (lo, hi) = base(M, seed), sorted((s1, s2))
        a, b, full = (after(M, w0, event, .3, s, s)[0] for s in (lo, hi, 1.0))
        assert np.array_equal(full.g9_G[:, 0], w0.g9_G[:, 0])
        with switched(M, G9_TT=2):
            for x in (a, b):
                M.decay_to(x, M.calendar(x.day) + gap)
        assert (b.theta[:, 0] >= a.theta[:, 0] - 1e-12).all()
    t()


def others(M):
    @Q
    @given(SEEDS, EVENT, SHARE, SHARE, SHARE, SHARE)
    def t(seed, event, read, s, x, y):
        w0 = base(M, seed)
        if event in ("lesson", "reread"):
            one, two = (after(M, w0, event, read, v, v)[0] for v in (x, y))
        elif "not" in event:
            one, two = (after(M, w0, event, v, v, s)[0] for v in (x, y))
        else:
            one, two = (after(M, w0, event, v, s, v)[0] for v in (x, y))
        assert state(one) == state(two)
    t()


def studied(M):
    @Q
    @given(SEEDS, st.sampled_from(("shown", "several, shown")), SHARE, SHARE, SHARE)
    def t(seed, event, read, a, b):
        w0 = base(M, seed)
        one, two = (after(M, w0, event, read, v, v, assist=True, we=2)[0] for v in (a, b))
        assert state(one) == state(two)
    t()


# What a broken version does, the code it changes, and the invariant that must catch it.
OWN = "own = G9_TT_RHO_A if shown else G9_TT_RHO_U"
BROKEN = [
    ("the two shares are swapped", OWN, "own = G9_TT_RHO_U if shown else G9_TT_RHO_A", split),
    ("a recall takes the share for reading", OWN, "own = -1", split),
    ("the share is what enters the labile trace", "share = 1.0 - rho if G9_TT == 2 else 1.0", "share = rho if G9_TT == 2 else 1.0", later),
    ("a question on several skills has no share of its own", "w.theta[i, kc] - th[:, c_], split_share(shown, assist[m] & (R55_WE >= 2)))", "w.theta[i, kc] - th[:, c_])", split),
    ("the durable share is lost at once", "        share = 1.0 - rho if G9_TT == 2 else 1.0", "        w.theta[i, k] -= rho * dg[up] * (G9_TT == 2)\n        share = 1.0 - rho if G9_TT == 2 else 1.0", now),
    ("a studied example takes the share for recall", "np.where(studied, G9_TT_RHO, own", "np.where(False, G9_TT_RHO, own", studied),
    ("a lesson takes the share for recall", "G9_TT_RHO if rho is None else rho", "max(G9_TT_RHO_A, 0) if rho is None else rho", others),
]


def test_invariants():
    for f in (split, now, later, others, studied):
        f(W)


def test_refused():
    for sets in ({"G9_TT": 2, "G9_TT_RHO_A": 1.5}, {"G9_TT": 2, "G9_TT_RHO_U": -.5}, {"G9_TT": 2, "G9_TT_RHO_A": float("nan")},
                 {"G9_TT_RHO_A": .3}, {"G9_TT": 1, "G9_TT_RHO_U": .3}):
        with switched(W, **sets):
            W.N_LEARNERS = 60
            try:
                W.build(0)
            except W.ConfigError as e:
                assert "G9_TT_RHO_" in str(e), str(e)
            else:
                raise AssertionError(f"{sets} was built")


def test_broken_versions_are_caught():
    src = (MODEL / "world.py").read_text()
    for j, (what, old, new, f) in enumerate(BROKEN):
        assert src.count(old) == 1, f"{what}: the code it changes is there {src.count(old)} times"
        bad = load(src.replace(old, new), f"world_broken_split_{j}")
        try:
            f(bad)
        except AssertionError:
            continue
        finally:                                              # its worlds are large
            sys.modules.pop(bad.__name__)
            for key in [k for k in _BASE if k[0] == bad.__name__]:
                del _BASE[key]
        raise AssertionError(f"not caught: {what}")


def main() -> int:
    bad, tests = 0, [test_off, test_invariants, test_refused, test_broken_versions_are_caught]
    for t in tests:
        try:
            t()
            print(f"PASS  {t.__name__}")
        except AssertionError as e:
            bad += 1
            print(f"FAIL  {t.__name__}: {str(e)[:900]}")
    print(f"SPLIT SHARES {'PASS' if not bad else 'FAIL'}: {len(tests) - bad} of {len(tests)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
