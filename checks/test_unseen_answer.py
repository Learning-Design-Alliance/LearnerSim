"""UNSEEN_NO_EVENT, a wrong answer whose right one is never seen is no memory event: 0 (the default) is byte-identical to the code before
the switch, and its invariants hold as property tests (Hypothesis).

OFF     a world of 300 learners after eight school days and four rounds of questions, answers shown or not, equals the pre-switch
        world.py's (git show of the parent of the commit that added the switch; HEAD until it is first committed), every array, the log
        and the main stream's state byte for byte. On, it differs (the comparison can fail).
LEFT    on, with nothing shown, learners who answer wrong keep the skill's memory exactly as learners who were never asked, at once and
        after any gap: level, quick part, stability, half-life, last practice day and familiarity, bit for bit.
RIGHT   on and off are the same, bit for bit, for learners who answer right.
SHOWN   on and off are the same world, byte for byte, when the feedback shows the answer.
GIVEN   on and off are the same for learners who get the answer another way: the last hint, or somebody supplies it.
COUNTED on and off count the same number of tries and leave the same mark for the next study of the skill (R56_POT); no draw differs.
SCOPE   a question on several skills is untouched by the switch: a wrong answer to one still teaches, so it stays an event.
Each invariant is also run on a broken version of the rule, which must fail it. LEFT, RIGHT and SHOWN run on the one-store rule (G9 0) too.

Not claimed: that the rule is right about learners, or any size. The memory of the question itself and facts are not covered.

    python3 checks/test_unseen_answer.py
"""
import collections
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

Q = settings(max_examples=40, derandomize=True, database=None, deadline=None, suppress_health_check=list(HealthCheck))
NAME, LINE, N = "UNSEEN_NO_EVENT", "UNSEEN_NO_EVENT = 0", 200
MEMORY = ("theta", "peak", "g9_G", "g9_ret", "g9_S", "g9_tev", "g9_seen", "g9_succ", "half", "last_prac", "fam", "fam_peak")
SEEN: collections.Counter = collections.Counter()              # that the cases each invariant is about were met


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
    assert NAME not in src
    return load(src, "world_pre_unseen")


def state(w):
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    out |= {f"log {k}": np.concatenate(v).tobytes() if v else b"" for k, v in w.log.items()}
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def test_off():
    def run(M):
        M.N_LEARNERS = 300
        w = M.build(0)
        for _ in range(8):
            M.school_day(w)
        for fb in ("none", "correct_answer", "kr", None):
            M.attempt(w, np.arange(300), 0, np.zeros(300, int), np.full(300, -1), feedback=fb)
            w.day += 2
            M.decay_to(w, M.calendar(w.day))
        return state(w)
    ref = run(load_pre())
    assert W.UNSEEN_NO_EVENT == 0
    assert run(W) == ref, "off differs from the pre-switch code"
    W.UNSEEN_NO_EVENT = 1
    try:
        assert run(W) != ref, "on changed nothing: the comparison cannot fail"
    finally:
        W.UNSEEN_NO_EVENT = 0


_BASE = {}


def base(M, seed, g9):
    """Learners a few days after lessons and practice, so that every memory array holds something."""
    key = (M.__name__, seed, g9)
    if key not in _BASE:
        M.N_LEARNERS, M.G9 = N, g9
        w = M.build(seed)
        for _ in range(3):
            M.school_day(w)
        w.day += 3
        M.decay_to(w, M.calendar(w.day))
        _BASE[key] = w
    M.G9 = g9
    return _BASE[key]


def ask(M, w0, on, k, fb, support=None, several=False):
    """One question to everybody, with the switch on or off, on a copy of the world."""
    w = M.branch(w0)
    n, none = np.arange(N), np.full(N, -1)
    ks, es = (none, np.zeros(N, int)) if several else (np.full(N, k), none)
    M.UNSEEN_NO_EVENT = on
    try:
        y = M.attempt(w, n, k // M.PER_DOMAIN, ks, es, help_ok=False, fmt=None if several else "cr", feedback=fb,
                      support=None if support is None else np.full(N, support))
    finally:
        M.UNSEEN_NO_EVENT = 0
    return w, np.asarray(y, bool).copy()


def equal(a, b, who, k):
    """The memory arrays of skill k that differ between two worlds, for the learners in who."""
    return [m for m in MEMORY if getattr(a, m, None) is not None and not np.array_equal(getattr(a, m)[who, k], getattr(b, m)[who, k])]


KS, SEEDS, UNSHOWN, G9S = st.integers(0, 2), st.integers(0, 1), st.sampled_from(("none", "kr")), st.sampled_from((5, 0))


def left(M):
    @Q
    @given(SEEDS, KS, UNSHOWN, G9S, st.integers(0, 90))
    def t(seed, k, fb, g9, gap):
        w0 = base(M, seed, g9)
        never, (w, y) = M.branch(w0), ask(M, w0, 1, k, fb)
        SEEN["wrong"] += int((~y).sum())
        assert not equal(never, w, ~y, k)
        for x in (never, w):
            M.decay_to(x, M.calendar(x.day) + gap)
        assert not equal(never, w, ~y, k)
    t()


def right(M):
    @Q
    @given(SEEDS, KS, UNSHOWN, G9S)
    def t(seed, k, fb, g9):
        w0 = base(M, seed, g9)
        (a, y), (b, y2) = ask(M, w0, 0, k, fb), ask(M, w0, 1, k, fb)
        SEEN["right"] += int(y.sum())
        assert np.array_equal(y, y2) and not equal(a, b, y, k)
    t()


def shown(M):
    @Q
    @given(SEEDS, KS, st.sampled_from((None, "correct_answer", "elaborated")), G9S)
    def t(seed, k, fb, g9):
        w0 = base(M, seed, g9)
        assert state(ask(M, w0, 0, k, fb)[0]) == state(ask(M, w0, 1, k, fb)[0])
    t()


def another_way(M):
    @Q
    @given(SEEDS, KS, UNSHOWN, st.sampled_from(("HINT", "ANSWER_AI")))
    def t(seed, k, fb, way):
        w0 = base(M, seed, 5)
        (a, y), (b, _) = ask(M, w0, 0, k, fb, getattr(M, way)), ask(M, w0, 1, k, fb, getattr(M, way))
        SEEN[way] += int((~y).sum())
        assert state(a) == state(b)
    t()


def counted(M):
    @Q
    @given(SEEDS, KS, UNSHOWN)
    def t(seed, k, fb):
        w0 = base(M, seed, 5)
        (a, _), (b, _) = ask(M, w0, 0, k, fb), ask(M, w0, 1, k, fb)
        assert np.array_equal(a.prac_n, b.prac_n) and np.array_equal(a.r56_day, b.r56_day)
        assert repr(a.rng.bit_generator.state) == repr(b.rng.bit_generator.state)
    t()


def scope(M):
    @Q
    @given(SEEDS, UNSHOWN)
    def t(seed, fb):
        w0 = base(M, seed, 5)
        (a, y), (b, _) = ask(M, w0, 0, 0, fb, several=True), ask(M, w0, 1, 0, fb, several=True)
        SEEN["several"] += int((~y).sum())
        assert state(a) == state(b)
    t()


# What a broken version does, the code it changes, and the invariant that must catch it.
RULE = "~np.asarray(right, bool) & ~np.asarray(given, bool) & (not shown)"
BROKEN = [
    ("the switch does nothing", RULE, "np.zeros(len(right), bool)", left),
    ("a right answer is no event either", RULE, "~np.asarray(given, bool) & (not shown)", right),
    ("an answer that was shown is ignored", RULE, "~np.asarray(right, bool) & ~np.asarray(given, bool)", shown),
    ("the last hint and a supplied answer are ignored", RULE, "~np.asarray(right, bool) & (not shown)", another_way),
    ("the quick part still sees an event", "ev = r & ~guess[is_short]", "ev = retr[is_short] & ~guess[is_short]", left),
    ("the days since practice still start again", "w.last_prac[ir, kr] = cal\n            w.prac_n",
     "w.last_prac[i[retr[is_short]], k[retr[is_short]]] = cal\n            w.prac_n", left),
    ("the half-life still changes", "space(w, ir, kr, cal, yr, g[r])",
     "r_ = retr[is_short]; space(w, i[r_], k[r_], cal, y[is_short][r_], g[r_])", left),
    ("the try is not counted", "w.prac_n[i[left], k[left]] += 1", "pass", counted),
    ("the next study no longer gains from the try", "f_ = f_ | (left & ~guess[is_short] & ~assist[is_short])", "pass", counted),
]


def test_invariants():
    for law in (left, right, shown, another_way, counted, scope):
        law(W)
    print("        learners met:", dict(SEEN))
    assert min(SEEN[s] for s in ("wrong", "right", "HINT", "ANSWER_AI", "several")) > 100, f"a case was hardly met: {dict(SEEN)}"


def test_broken_versions_are_caught():
    src = (MODEL / "world.py").read_text()
    for j, (what, old, new, law) in enumerate(BROKEN):
        assert src.count(old) == 1, f"{what}: the code it changes is there {src.count(old)} times"
        bad = load(src.replace(old, new), f"world_broken_unseen_{j}")
        try:
            law(bad)
        except AssertionError:
            continue
        raise AssertionError(f"not caught: {what}")


def main() -> int:
    bad, tests = 0, [test_off, test_invariants, test_broken_versions_are_caught]
    for t in tests:
        try:
            t()
            print(f"PASS  {t.__name__}")
        except AssertionError as e:
            bad += 1
            print(f"FAIL  {t.__name__}: {str(e)[:600]}")
    print(f"UNSEEN ANSWER {'PASS' if not bad else 'FAIL'}: {len(tests) - bad} of {len(tests)}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
