"""GOAL_SHOCK, a random weekly change in goals: 0 (the default) is byte-identical to the code before the switch, and its
invariants hold as property tests (Hypothesis).

OFF     a world of 300 learners after twelve school days equals the pre-switch world.py's (git show of the parent of the
        commit that added the switch; HEAD until it is first committed), every array, the log and the main stream's
        state byte for byte, at either end of GOAL_SHOCK_SHARE, and no stream of its own is made. On, it differs (the
        comparison can fail).
DRAW    goal_shock is its definition bit for bit: GOAL_SHOCK x (sqrt(share) x a draw common to the subjects, with
        GOAL_CORR, + sqrt(1 - share) x a draw of each subject's own), from the stream [seed, 7754].
SCALE   the draws do not depend on the size: twice the size gives exactly twice the change.
SPREAD  the SD is GOAL_SHOCK, the correlation of two subjects GOAL_SHOCK_SHARE, and of two goals share x GOAL_CORR,
        within 5 standard errors (a sampled check, weaker than DRAW's exact one).
WEEKLY  weekly_beliefs adds exactly one shock to the goal states it would have left.
STREAM  goal_shock draws nothing from the world's main stream and writes no world array.
    python3 checks/test_goal_shock.py
"""
import copy
import importlib.util
import os
import subprocess
import sys
from pathlib import Path
from types import SimpleNamespace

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

LINE = "GOAL_SHOCK, GOAL_SHOCK_SHARE = 0.0, 0.8"
Q = settings(max_examples=200, derandomize=True, database=None, deadline=None, suppress_health_check=list(HealthCheck))
SIZE, SHARE, SEED = st.floats(1e-6, 2), st.floats(0, 1), st.integers(0, 10 ** 6)


def put(size=0.0, share=0.8):
    W.GOAL_SHOCK, W.GOAL_SHOCK_SHARE = size, share


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", LINE, "--format=%H", "--", "model/world.py"], cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    assert "GOAL_SHOCK" not in src
    tmp = MODEL / "_world_pre_goal_shock_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_goal_shock", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_goal_shock"] = m
        spec.loader.exec_module(m)
        take_d0087(m, W)  # D0087: the earlier code has FAM_HALF_X 3
    finally:
        tmp.unlink()
    take_d0085(m, W)  # D0085: that code has the six base values before their move
    return m


def state(w):
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    out |= {f"log {k}": np.concatenate(v).tobytes() if v else b"" for k, v in w.log.items()}
    out["edges"] = b"".join(np.asarray(e).tobytes() for e in w.help_edges)
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def run(M, n=300, days=12):
    M.N_LEARNERS = n
    w = M.build(0)
    for _ in range(days):
        M.school_day(w)
    return w


def test_off():
    ref = state(run(load_pre()))
    assert (W.GOAL_SHOCK, W.GOAL_SHOCK_SHARE) == (0.0, 0.8)
    for share in (.8, 0.0):
        put(0.0, share)
        w = run(W)
        assert state(w) == ref and not hasattr(w, "goal_rng"), f"GOAL_SHOCK 0 (share {share}) differs from the pre-switch code"
        put(.3, share)
        assert state(run(W)) != ref, "GOAL_SHOCK .3 changed nothing: the comparison cannot fail"
    put()


def shocks(seed, size, share, shape=(20, 3, 4), weeks=2):
    w = SimpleNamespace(seed=seed, goal_state=np.zeros(shape))
    put(size, share)
    try:
        return [W.goal_shock(w) for _ in range(weeks)]
    finally:
        put()


@Q
@given(SEED, SIZE, SHARE, st.integers(1, 30), st.integers(1, 5))
def test_draw(seed, size, share, n, d):
    r = np.random.default_rng([seed, 7754])
    for got in shocks(seed, size, share, (n, d, 4)):
        common = r.normal(size=(n, 4)) @ np.linalg.cholesky(W.GOAL_CORR).T
        want = size * (np.sqrt(share) * common[:, None, :] + np.sqrt(1 - share) * r.normal(size=(n, d, 4)))
        assert np.array_equal(got, want) and got.shape == (n, d, 4)


@Q
@given(SEED, SIZE, SHARE)
def test_scale(seed, size, share):
    for one, two in zip(shocks(seed, size, share), shocks(seed, 2 * size, share)):
        assert np.array_equal(2 * one, two)


def test_spread():
    n = 40000
    for share in (0.0, .5, .8, 1.0):
        x = shocks(5, .3, share, (n, 2, 4), 1)[0]
        assert abs(x.std() / .3 - 1) < 5 / n ** .5, share
        for g in range(4):
            assert abs(np.corrcoef(x[:, 0, g], x[:, 1, g])[0, 1] - share) < 5 / n ** .5, (share, g)
            for h in range(g):
                assert abs(np.corrcoef(x[:, 0, g], x[:, 0, h])[0, 1] - share * W.GOAL_CORR[g, h]) < 5 / n ** .5, (share, g, h)


def test_weekly():
    """The shock is added once and last, so a world with it on ends the call at the off world's goals plus one draw."""
    base = run(W, 150, 4)
    main = state(base)
    put(.3)
    d = W.goal_shock(base)
    assert state(base) == main                                             # STREAM
    del base.goal_rng
    real, calls = W.goal_shock, []
    W.goal_shock = lambda w: calls.append(w.goal_state.copy()) or real(w)
    try:
        on = copy.deepcopy(base)
        W.weekly_beliefs(on)
        put()
        off = copy.deepcopy(base)
        W.weekly_beliefs(off)
    finally:
        W.goal_shock = real
        put()
    assert len(calls) == 1 and np.array_equal(calls[0], off.goal_state)
    assert np.array_equal(on.goal_state, off.goal_state + d) and not np.array_equal(on.goal_state, off.goal_state)


if __name__ == "__main__":
    test_off()
    test_draw()
    test_scale()
    test_spread()
    test_weekly()
    print("GOAL_SHOCK: PASS (OFF byte-identical to the code before the switch; DRAW, SCALE, SPREAD, WEEKLY, STREAM)")
