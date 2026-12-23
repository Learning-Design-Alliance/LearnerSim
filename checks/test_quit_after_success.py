"""QUIT_SUCC, stopping a sitting after a correct answer: 0 (the default) is byte-identical to the code before the switch, and its
invariants hold as property tests (Hypothesis).

OFF     a world of 300 learners after twelve school days equals the pre-switch world.py's (git show of the parent of the commit that
        added the switch; HEAD until it is first committed), every array, the log and the main stream's state byte for byte. On, it
        differs (the comparison can fail).
RULE    success_stops takes one uniform per learner in the world, whoever is asked about: the same learner gets the same answer in
        any group and any order. A higher rate stops everyone a lower one does. Rate 1 stops all, rate 0 none. It never touches the
        main stream. Five deliberately broken versions each fail.
RATE    over a run, the share of correct answers with planned slots left that end the sitting is the rate set, within 4.5 standard
        errors, and twice the rate is refused.
LOG     under QUIT_LOG, every marked attempt is its learner's last that day in the domain; both kinds of stop occur; off, no
        correct attempt is marked.

    python3 checks/test_quit_after_success.py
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
from earlier_defaults import take_d0085  # noqa: E402
from hypothesis import HealthCheck, given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

LINE = "QUIT_SUCC = 0.0"
Q = settings(max_examples=300, derandomize=True, database=None, deadline=None, report_multiple_bugs=False,
             suppress_health_check=list(HealthCheck))
SEEN = {"rate 0": 0, "rate 1": 0, "one learner": 0, "most learners": 0}


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", LINE, "--format=%H", "--", "model/world.py"], cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    assert "QUIT_SUCC" not in src
    tmp = MODEL / "_world_pre_succ_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_succ", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_succ"] = m
        spec.loader.exec_module(m)
    finally:
        tmp.unlink()
    take_d0085(m, W)  # D0085: that code has the six base values before their move
    return m


def state(w):
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    out |= {f"log {k}": np.concatenate(v).tobytes() if v else b"" for k, v in w.log.items()}
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def run(M, n=300, days=12, rate=0.0, log=0):
    M.N_LEARNERS = n
    if M is W:
        W.QUIT_SUCC, W.QUIT_LOG = rate, log
    try:
        w = M.build(0)
        for _ in range(days):
            M.school_day(w)
    finally:
        if M is W:
            W.QUIT_SUCC, W.QUIT_LOG = 0.0, 0
    return w


def test_off():
    assert W.QUIT_SUCC == 0.0 and isinstance(W.QUIT_SUCC, float)
    ref = state(run(load_pre()))
    assert state(run(W)) == ref, "QUIT_SUCC 0 differs from the pre-switch code"
    assert state(run(W, rate=.05)) != ref, "QUIT_SUCC .05 changed nothing: the comparison cannot fail"


def check_rule(stops):
    """The RULE properties of a stops(w, idx) function; raises AssertionError where one fails."""
    W.N_LEARNERS = n = 300
    w = W.build(0)

    def ask(seed, idx, rate):
        w.succ_rng = np.random.default_rng(seed)
        W.QUIT_SUCC = rate
        try:
            return np.asarray(stops(w, idx))
        finally:
            W.QUIT_SUCC = 0.0

    @Q
    @given(st.integers(0, 2 ** 32 - 1), st.integers(1, n),
           st.one_of(st.floats(0, 1), st.sampled_from([0.0, .01, .02, .045, 1.0])), st.floats(0, 1))
    def t(seed, size, a, b):
        idx = np.random.default_rng([seed, 1]).permutation(n)[:size]  # a group of any size, in any order
        lo, hi = sorted((a, b))
        main = repr(w.rng.bit_generator.state)
        every = ask(seed, np.arange(n), hi)
        got = ask(seed, idx, hi)
        assert got.shape == idx.shape and got.dtype == np.bool_ and np.array_equal(got, every[idx])
        assert not (ask(seed, idx, lo) & ~got).any()
        assert np.array_equal(every, np.random.default_rng(seed).random(n) < hi)
        assert ask(seed, idx, 1.0).all() and not ask(seed, idx, 0.0).any()
        assert repr(w.rng.bit_generator.state) == main
        SEEN["rate 0"] += lo == 0
        SEEN["rate 1"] += hi == 1
        SEEN["one learner"] += len(idx) == 1
        SEEN["most learners"] += len(idx) > n // 2
    t()


BROKEN = {"sign": lambda w, idx: w.succ_rng.random(W.N_LEARNERS)[idx] >= W.QUIT_SUCC,
          "one draw per learner asked": lambda w, idx: w.succ_rng.random(len(idx)) < W.QUIT_SUCC,
          "half the rate": lambda w, idx: w.succ_rng.random(W.N_LEARNERS)[idx] < W.QUIT_SUCC / 2,
          "the main stream": lambda w, idx: w.rng.random(W.N_LEARNERS)[idx] < W.QUIT_SUCC,
          "a log-odds scale": lambda w, idx: w.succ_rng.random(W.N_LEARNERS)[idx] < 1 / (1 + np.exp(-W.QUIT_SUCC))}


def test_rule():
    check_rule(W.success_stops)
    assert min(SEEN.values()) > 0, SEEN
    for name, f in BROKEN.items():
        try:
            check_rule(f)
        except AssertionError:
            continue
        raise SystemExit(f"RULE accepts a broken rule: {name}")


def rows(w):
    lg = W.logs(w)
    who, day, dom = (lg[k].astype(np.int64) for k in ("learner", "day", "domain"))
    o = np.lexsort((np.arange(len(who)), dom, day, who))
    who, day, dom, y, q = who[o], day[o], dom[o], lg["correct"][o].astype(bool), lg["quit"][o].astype(bool)
    last = np.r_[(who[1:] != who[:-1]) | (day[1:] != day[:-1]) | (dom[1:] != dom[:-1]), True]
    return y, q, last


def rate_ok(y, q, last, rate):
    """Among correct answers that were not the sitting's planned last, the share that ended it is the rate."""
    n, k = int((y & (~last | q)).sum()), int((q & y).sum())
    return n > 1000 and abs(k / n - rate) <= 4.5 * (rate * (1 - rate) / n) ** .5, (n, k)


def test_rate_and_log():
    for rate in (.01, .02, .045, .3):
        y, q, last = rows(run(W, n=600, days=25, rate=rate, log=1))
        ok, seen = rate_ok(y, q, last, rate)
        assert ok, (rate, seen)
        assert not (q & ~last).any() and (q & y).any() and (q & ~y).any()
        assert not rate_ok(y, q, last, rate * 2)[0], "RATE cannot tell the rate from twice it"
    y, q, last = rows(run(W, n=600, days=25, log=1))
    assert not (q & y).any() and (q & ~y).any()


if __name__ == "__main__":
    for f in (test_off, test_rule, test_rate_and_log):
        f()
        print("PASS", f.__name__, flush=True)
    print("reach", SEEN)
