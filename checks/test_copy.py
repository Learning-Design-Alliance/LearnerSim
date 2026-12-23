"""COPY, answers copied from a person or the web: 0 (the default) is byte-identical to the code before the switch, and its
invariants hold as property tests (Hypothesis).

OFF     a world of 300 learners after twelve school days equals the pre-switch world.py's (git show of the parent of the commit
        that added the switch; HEAD until it is first committed), every array, the log and the main stream's state byte for
        byte. On, it differs (the comparison can fail).
CHANCE  copy_chance is a chance, never lower for a learner of higher standing; on the logit, high school adds COPY_HS and a quiz or
        an exam adds its own term, whatever the standing (1e-9, for the rounding of the logistic and its inverse).
LOGGED  in a world with the switch on, copied attempts are behaviour 5: a guess, never a misconception error, never on an attempt
        with help, 5 to 15 s long, and right as often as COPY_RIGHT says (4 standard errors).
RATE    the share of attempts copied, among those free to be, is the mean of copy_chance over their learners (4 standard errors);
        an attempt that is gamed, careless, harvested or a protest stays that, even when everybody would copy.
LEARN   when everybody copies and COPY_LEARN is 0, no knowledge, item memory or practice count moves. With it above 0 knowledge rises
        in proportion to it, and still no memory or count moves.
TEST    a test with no stakes named is the switch-off test byte for byte, the main stream too. With stakes named: nobody copying is
        the same test, everybody copying rightly is a full score, and the main stream is untouched.
    python3 checks/test_copy.py
"""
import importlib.util
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "")
for p in (MODEL / "lab", MODEL / "emulator", MODEL):
    sys.path.insert(0, str(p))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
sys.path.insert(0, str(ROOT / "checks"))
from earlier_defaults import take_d0085, take_d0087  # noqa: E402
from hypothesis import HealthCheck, given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

LINE = "COPY, COPY_SCHOOL = 0, 0"
NAMES = ("COPY", "COPY_SCHOOL", "COPY_BASE", "COPY_DISP_SD", "COPY_HS", "COPY_QUIZ", "COPY_EXAM", "COPY_RIGHT", "COPY_LEARN")
BASE = {k: getattr(W, k) for k in NAMES}
Q = settings(max_examples=200, derandomize=True, database=None, deadline=None, suppress_health_check=list(HealthCheck))
FEW = settings(Q, max_examples=8)


class put:
    """The switch's constants set for a block, then restored."""
    def __init__(self, **kw):
        self.kw = kw

    def __enter__(self):
        for k, v in self.kw.items():
            setattr(W, k, v)

    def __exit__(self, *a):
        for k, v in BASE.items():
            setattr(W, k, v)


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", LINE, "--format=%H", "--", "model/world.py"], cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    assert "COPY_SCHOOL" not in src
    tmp = MODEL / "_world_pre_copy_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_copy", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_copy"] = m
        spec.loader.exec_module(m)
        take_d0087(m, W)  # D0087: the earlier code has FAM_HALF_X 3
    finally:
        tmp.unlink()
    take_d0085(m, W)  # D0085: that code has the six base values before their move
    return m


def state(w):
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray) and not k.startswith("_cp")}
    out |= {f"log {k}": np.concatenate(v).tobytes() if v else b"" for k, v in w.log.items()}
    out["edges"] = b"".join(np.asarray(e).tobytes() for e in w.help_edges)
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def world(M, n=300, days=12):
    M.N_LEARNERS = n
    w = M.build(0)
    for _ in range(days):
        M.school_day(w)
    return w


def test_off():
    assert BASE["COPY"] == 0
    ref = state(world(load_pre()))
    assert state(world(W)) == ref, "COPY 0 differs from the pre-switch code"
    with put(COPY=1):
        assert state(world(W)) != ref, "COPY 1 changed nothing: the comparison cannot fail"


def test_chance():
    F = st.floats
    lo = lambda p: np.log(p) - np.log1p(-p)  # noqa: E731

    @Q
    @given(F(-4, 4), F(-4, 4), F(-8, 0), F(0, 3), F(-1, 3), F(-3, 1), F(-3, 1))
    def t(z1, z2, base, sd, hs, quiz, exam):
        z = np.sort([z1, z2])
        kw = dict(COPY_BASE=base, COPY_DISP_SD=sd, COPY_HS=hs, COPY_QUIZ=quiz, COPY_EXAM=exam)
        with put(**kw):
            c = W.copy_chance(z)
            q, e = W.copy_chance(z, "quiz"), W.copy_chance(z, "exam")
        with put(**kw, COPY_SCHOOL=1):
            h = W.copy_chance(z)
        assert ((c > 0) & (c < 1)).all() and c[0] <= c[1]
        for other, term in ((q, quiz), (e, exam), (h, hs)):
            assert np.allclose(lo(other) - lo(c), term, rtol=0, atol=1e-9)
    t()
    for bad in (-1, 2, 0.5):
        with put(COPY_SCHOOL=bad):
            try:
                W.copy_chance(0.0)
            except ValueError:
                continue
            raise AssertionError(f"COPY_SCHOOL {bad} was accepted")


def test_logged():
    keep = W.GUESS_NO_RETRIEVAL
    for g in (0, keep):  # 0: a guess may carry a misconception error, a copied answer still may not
        W.GUESS_NO_RETRIEVAL = g
        try:
            logged()
        finally:
            W.GUESS_NO_RETRIEVAL = keep


def logged():
    with put(COPY=1):
        W.N_LEARNERS = 600
        w = W.build(0)
        w.day = 45  # the first component with trap items is practised
        for _ in range(12):
            W.school_day(w)
        chance = W.copy_chance(w._cp_z)
    assert w.item_trap[np.concatenate(w.log["item"]).astype(int)].any()
    lg = {k: np.concatenate(w.log[k]) for k in ("behav", "guess", "miserr", "help", "rt", "correct", "learner")}
    c = lg["behav"] == 5
    assert c.sum() > 500
    assert lg["guess"][c].all() and not lg["miserr"][c].any() and not (lg["help"][c] > 0).any()
    assert (lg["rt"][c] >= 5).all() and (lg["rt"][c] <= 15).all()
    r = BASE["COPY_RIGHT"]
    assert abs(lg["correct"][c].mean() - r) <= 4 * np.sqrt(r * (1 - r) / c.sum())
    free = c | ((lg["behav"] == 0) & (lg["help"] == 0))
    # weaker than RATE's equality: a friend's or parent's bare answer is logged with help 0 and is not free, so the bound is one-sided
    assert c.sum() <= chance[lg["learner"][free]].sum() + 4 * np.sqrt((chance * (1 - chance))[lg["learner"][free]].sum())


def one(k, days=6, n=2000):
    """A world and one attempt per learner on component k, before it is made."""
    w = world(W, n, days)
    idx = np.arange(n)
    return w, idx, np.full(n, k), np.full(n, -1)


def test_rate():
    w, idx, k, e = one(int(W.comp(W.TAUGHT[0], 0)))
    with put(COPY=1):
        W.attempt(w, idx, W.TAUGHT[0], k, e, hints=False)
        p = W.copy_chance(w._cp_z)
    b = w.log["behav"][-1]
    free = (b == 0) | (b == 5)
    assert free.sum() > 1500
    assert abs((b == 5).sum() - p[free].sum()) <= 4 * np.sqrt((p * (1 - p))[free].sum())
    seen = []
    for on in (0, 1):
        w, idx, k, e = one(int(W.comp(W.TAUGHT[0], 0)))
        w.harv_disp[:] = 6.0  # about half the attempts are harvested
        with put(COPY=on, COPY_BASE=60.0):
            W.attempt(w, idx, W.TAUGHT[0], k, e, hints=False)
        seen.append(w.log["behav"][-1])
    other = ~np.isin(seen[0], (0, 5))
    assert other.sum() > 300 and np.array_equal(seen[1][other], seen[0][other]) and (seen[1] == 5).sum() > 300


def test_learn():
    k0 = int(W.comp(W.TAUGHT[0], 0))

    def gain(learn):
        w, idx, k, e = one(k0, n=300)
        th, sb, pn, st_ = w.theta.copy(), w.stab.copy(), w.prac_n.copy(), repr(w.rng.bit_generator.state)
        with put(COPY=1, COPY_BASE=60.0, COPY_LEARN=learn):
            W.attempt(w, idx, W.TAUGHT[0], k, e, hints=False)
        c = w.log["behav"][-1] == 5
        assert c.sum() > 250 and repr(w.rng.bit_generator.state) != st_
        assert np.array_equal(w.stab[c], sb[c]) and np.array_equal(w.prac_n[c], pn[c])
        d = (w.theta - th)[c].astype(float)
        assert not np.delete(d, k0, 1).any()
        return d[:, k0]
    assert not gain(0.0).any()
    ref = gain(1.0)
    assert (ref > 0).all()

    @FEW
    @given(st.floats(.05, 1))
    def t(s):
        assert np.allclose(gain(s), s * ref, rtol=1e-3, atol=1e-6)  # theta is stored in single precision
    t()


def test_test():
    d = W.TAUGHT[0]

    def score(stakes=None, **kw):
        w = world(W, 300, 6)
        with put(**kw):
            y = W.test_score(w, d, raw=True, stakes=stakes)[0]
        return y, repr(w.rng.bit_generator.state)
    y0, r0 = score()
    for stakes, kw in ((None, dict(COPY=1, COPY_BASE=60.0)), ("exam", dict(COPY=0)), ("exam", dict(COPY=1, COPY_BASE=-60.0))):
        y, r = score(stakes, **kw)
        assert np.array_equal(y, y0) and r == r0
    y, r = score("quiz", COPY=1, COPY_BASE=60.0, COPY_RIGHT=1.0)
    assert y.all() and r == r0 and not y0.all()
    hw, ex = (score(s, COPY=1)[0].mean() for s in ("homework", "exam"))
    assert hw > ex > y0.mean()


TESTS = [test_off, test_chance, test_logged, test_rate, test_learn, test_test]

if __name__ == "__main__":
    for t_ in TESTS:
        t_()
        print("PASS", t_.__name__)
