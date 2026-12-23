"""MIS_RISE, a wrong idea that needs some knowledge before it can pull: 0 (the default) is byte-identical to the code before the switch,
and its invariants hold as property tests (Hypothesis).

OFF     a world of 300 learners after twelve school days equals the pre-switch world.py's (git show of the parent of the commit that
        added the switch; HEAD until it is first committed), every array, the log and the main stream's state byte for byte. On, it
        differs (the comparison can fail).
GATE    rise_gate stays in [R0, 1], never falls as the share of limit rises, is R0 at none and below, 1 from AT on (within 1 ulp at AT
        itself, where R0 + (1 - R0) rounds) and halfway at AT / 2 (within 2 ulps).
FEWER   on, a learner answers with the fragment only where they would with the switch off, and from AT on exactly there (0.1% above
        AT, clear of the rounding at AT). fires draws nothing.
SHAPE   the share of learners whose fragment answers rises and then falls with the share of limit when the switch is on, and only
        falls when it is off.

    python3 checks/test_mis_rise.py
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

LINE = "MIS_RISE, MIS_RISE_R0, MIS_RISE_AT = 0, 0.274, 0.3"
Q = settings(max_examples=200, derandomize=True, database=None, deadline=None, suppress_health_check=list(HealthCheck))
U, AT = st.floats(0, 1), st.floats(.05, .99)


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", LINE, "--format=%H", "--", "model/world.py"], cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    assert "MIS_RISE" not in src
    tmp = MODEL / "_world_pre_rise_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_rise", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_rise"] = m
        spec.loader.exec_module(m)
        take_d0087(m, W)  # D0087: the earlier code has FAM_HALF_X 3
    finally:
        tmp.unlink()
    take_d0085(m, W)  # D0085: that code has the six base values before their move
    return m


def state(w):
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    out |= {f"log {k}": np.concatenate(v).tobytes() if v else b"" for k, v in w.log.items()}
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def run(M, n=300, start=45, days=12):
    """From day 45, when the first component with trap items is practised."""
    M.N_LEARNERS = n
    w = M.build(0)
    w.day = start
    for _ in range(days):
        M.school_day(w)
    assert w.item_trap[np.concatenate(w.log["item"]).astype(int)].any(), "no trap item was met: the world tests nothing"
    return state(w)


def on(r0, at):
    W.MIS_RISE, W.MIS_RISE_R0, W.MIS_RISE_AT = 1, r0, at


def off():
    W.MIS_RISE, W.MIS_RISE_R0, W.MIS_RISE_AT = 0, .274, .3


def test_off():
    ref = run(load_pre())
    assert (W.MIS_RISE, W.MIS_RISE_R0, W.MIS_RISE_AT) == (0, .274, .3)
    assert run(W) == ref, "MIS_RISE 0 differs from the pre-switch code"
    on(.274, .3)
    try:
        assert run(W) != ref, "MIS_RISE 1 changed nothing: the comparison cannot fail"
    finally:
        off()


def test_gate():
    @Q
    @given(U, U, U, AT)
    def t(u, v, r0, at):
        lo, hi = sorted((u, v))
        g = [float(W.rise_gate(x, r0, at)) for x in (-1.0, 0.0, lo, hi, 1.5)]
        assert g[0] == g[1] == r0 and r0 <= g[2] <= g[3] <= g[4] <= 1
        assert abs(float(W.rise_gate(at, r0, at)) - 1) <= np.spacing(1.0)
        half = (1 + r0) / 2
        assert abs(float(W.rise_gate(at / 2, r0, at)) - half) <= 2 * np.spacing(half)
    t()


def world():
    W.N_LEARNERS = 1500
    w = W.build(1)
    return w, np.flatnonzero(w.item_trap)


def fired(w, it, f):
    n = W.N_LEARNERS
    return W.fires(w, np.arange(n), np.full(n, it // W.ITEMS_PER_COMP), np.full(n, it), np.full(n, f))


def test_fewer():
    w, traps = world()
    rng = repr(w.rng.bit_generator.state)
    seen = {"fewer": 0, "same": 0}

    @Q
    @given(st.integers(0, len(traps) - 1), U, U, AT)
    def t(j, f, r0, at):
        it = int(traps[j])
        off()
        a = fired(w, it, f)
        high = min(1.0, at * 1.001)
        a_high = fired(w, it, high)
        on(r0, at)
        b, b_high = fired(w, it, f), fired(w, it, high)
        off()
        assert not (b & ~a).any() and np.array_equal(a_high, b_high)
        seen["fewer"] += int(b.sum() < a.sum())
        seen["same"] += int(f >= at)
    t()
    assert min(seen.values()) > 0 and repr(w.rng.bit_generator.state) == rng


def test_shape():
    w, traps = world()
    grid = np.linspace(0, 1, 21)

    def curve():
        return np.array([np.mean([fired(w, int(it), f).mean() for it in traps]) for f in grid])
    off()
    a = curve()
    on(.274, .3)
    b = curve()
    off()
    j = int(b.argmax())
    assert (np.diff(a) <= 0).all() and a[0] > a[-1]
    assert 0 < grid[j] <= .3 + 1e-9 and b[j] > b[0] + .1 and b[j] > b[-1] + .1


if __name__ == "__main__":
    test_off()
    test_gate()
    test_fewer()
    test_shape()
    print("MIS_RISE: PASS (OFF byte-identical to the code before the switch; GATE, FEWER, SHAPE)")
