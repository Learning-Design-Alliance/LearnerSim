"""The cap on the right idea's cue (SC_MAX) acts only on the learners being corrected (world.correct_error, world.cue_after).

Until this fix one learner's corrected error cut every learner's cue to SC_MAX. At the defaults no cue is above SC_MAX (they start at 1
and CUE_EVERY .7, SC_MAX is 1.6), so nothing changes there; with CUE_EVERY above SC_MAX one correction moved everyone.

THE RULE  a corrected cue rises toward SC_MAX and stops there; a cue already at or above SC_MAX stays where it is.

TWO       two learners, one corrected, both starting above the cap: the other's cues do not move (the fault, reproduced).
LOCAL     only the corrected learners' two cues on the corrected component change; every other cue keeps its bytes.
RISE      a correction never lowers a cue, never takes one above max(SC_MAX, where it was), and leaves one at or above SC_MAX alone.
AGREE     where every cue starts at or below SC_MAX the result is the earlier code's, bit for bit; the fragment's own change (w.prim,
          w.prim_peak) is the earlier code's wherever the cues start.
ALONE     correcting several learners in one call or one at a time gives the same cues.
BASE      a world of 300 learners after twelve school days, at the defaults, equals the earlier world.py's (read from git): every array,
          the log and the main random stream, byte for byte. With CUE_EVERY 1.9 it differs, so the comparison can fail.
FAULTS    each planted fault in FAULTS fails at least one of TWO to ALONE.

Exact comparisons throughout, no tolerance. Cues are drawn finite in [0, 4], the edge SC_MAX itself included, SC_MAX in [.8, 3.2] and a
learner appears once in a call, as in attempt().

    python3 checks/test_cue_cap.py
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

Q = settings(max_examples=200, derandomize=True, database=None, deadline=None, suppress_health_check=list(HealthCheck))
SC_MAX0, N = W.SC_MAX, 6


def earlier(w, i, k, item, conf, L):
    """correct_error before the fix, copied: the last line caps the whole array."""
    c = w.item_ctx[item]
    hyper = 0.5 + conf
    frac = w.theta[i, k] / L[i, k]
    pk = w.prim_peak[i, np.maximum(w.prim_of[k], 0), c]
    W.mis_set(w, i, k, c, np.maximum(W.MIS_FLOOR * pk, W.mis_get(w, i, k, c) * (1 - np.minimum(1, W.MIS_CORRECT * frac * hyper))))
    gain = W.SC_ERR * hyper * (W.SC_MAX - w.sc[i, k, c])
    np.add.at(w.sc, (i, k, c), gain)
    np.add.at(w.sc, (i, k, 1 - c), W.SPILL * gain)
    np.minimum(w.sc, W.SC_MAX, out=w.sc)


def variant(cap=True, down=False, spill=None, swap=False, others=None):
    """correct_error with one fault planted in its cue lines."""
    def f(w, i, k, item, conf, L):
        sc = w.sc.copy()
        earlier(w, i, k, item, conf, L)  # the fragment's change
        w.sc = sc
        c = w.item_ctx[item]
        gain = W.SC_ERR * (0.5 + conf) * (W.SC_MAX - w.sc[i, k, c])
        for g, step in ((1 - c if swap else c, gain), (c if swap else 1 - c, (W.SPILL if spill is None else spill) * gain)):
            old = w.sc[i, k, g]
            new = np.minimum(W.SC_MAX, old + step) if cap else old + step
            w.sc[i, k, g] = new if down else np.maximum(old, new)
        if others == "component":
            w.sc[i] = np.minimum(w.sc[i], W.SC_MAX)
        if others == "class":
            w.sc[:, k] = np.minimum(w.sc[:, k], W.SC_MAX)
    return f


FAULTS = {"the earlier code": earlier, "corrected cues cut to the cap": variant(down=True), "no cap": variant(cap=False),
          "no spill": variant(spill=0.0), "framings swapped": variant(swap=True),
          "the learner's other components capped": variant(others="component"),
          "every learner's cue on the component capped": variant(others="class")}


def small():
    W.N_LEARNERS = N
    w = W.build(0)
    return w, w.limit(), np.flatnonzero(w.item_trap)


WORLD, LIM, TRAPS = small()
KEEP = {a: getattr(WORLD, a).copy() for a in ("sc", "prim", "prim_peak")}


def correct(f, sc, who, item, conf):
    """The cues, fragment priorities and peaks after f corrects learners who on one item, from cues sc."""
    for a, v in KEEP.items():
        setattr(WORLD, a, v.copy())
    WORLD.sc = sc.copy()
    who = np.asarray(who)
    f(WORLD, who, np.full(len(who), item // W.ITEMS_PER_COMP), np.full(len(who), item), np.asarray(conf), LIM)
    return WORLD.sc, WORLD.prim, WORLD.prim_peak


def same(a, b):
    return a.tobytes() == b.tobytes()


@st.composite
def cases(draw):
    cap = draw(st.floats(.8, 3.2))
    item = int(TRAPS[draw(st.integers(0, len(TRAPS) - 1))])
    cue = st.one_of(st.floats(0, 4), st.floats(cap * .97, cap), st.just(cap), st.floats(cap, cap * 1.03))
    k = item // W.ITEMS_PER_COMP
    sc = np.full(KEEP["sc"].shape, 1.0)
    sc[:, k] = np.array(draw(st.lists(cue, min_size=2 * N, max_size=2 * N))).reshape(N, 2)
    sc[:, k - 1] = draw(cue)
    who = draw(st.lists(st.integers(0, N - 1), min_size=1, max_size=N - 1, unique=True))
    conf = draw(st.lists(st.floats(0, 1), min_size=len(who), max_size=len(who)))
    return cap, item, k, sc, who, conf


def two(f):
    W.SC_MAX = 1.6
    item = int(TRAPS[0])
    sc = KEEP["sc"].copy()
    sc[:, :, 1] = 1.9
    after = correct(f, sc, [0], item, [.5])[0]
    assert same(after[1], sc[1]), "learner 0 was corrected and learner 1's cue moved"


def local(f):
    @Q
    @given(cases())
    def t(case):
        W.SC_MAX, item, k, sc, who, conf = case
        after = correct(f, sc, who, item, conf)[0].copy()
        after[who, k] = sc[who, k]
        assert same(after, sc)
    t()


def rise(f):
    seen = {"rose": 0, "above": 0, "stopped": 0}

    @Q
    @given(cases())
    def t(case):
        W.SC_MAX, item, k, sc, who, conf = case
        a, b = sc[who, k], correct(f, sc, who, item, conf)[0][who, k]
        assert (b >= a).all() and (b <= np.maximum(a, W.SC_MAX)).all() and same(b[a >= W.SC_MAX], a[a >= W.SC_MAX])
        seen["rose"] += int((b > a).any())
        seen["above"] += int((a > W.SC_MAX).any())
        seen["stopped"] += int(((a < W.SC_MAX) & (b == W.SC_MAX)).any())
    t()
    return seen


def agree(f):
    @Q
    @given(cases())
    def t(case):
        W.SC_MAX, item, k, sc, who, conf = case
        x, y = (tuple(v.copy() for v in correct(g, sc, who, item, conf)) for g in (f, earlier))
        assert same(x[1], y[1]) and same(x[2], y[2])
        low = np.minimum(sc, W.SC_MAX)
        x, y = (correct(g, low, who, item, conf)[0].copy() for g in (f, earlier))
        assert same(x, y)
    t()


def alone(f):
    @Q
    @given(cases())
    def t(case):
        W.SC_MAX, item, k, sc, who, conf = case
        together = correct(f, sc, who, item, conf)[0].copy()
        one = sc
        for i, p in zip(who, conf):
            one = correct(f, one, [i], item, [p])[0].copy()
        assert same(together, one)
    t()


PROPERTIES = (two, local, rise, agree, alone)


def holds(p, f):
    try:
        p(f)
    except AssertionError:
        return False
    finally:
        W.SC_MAX = SC_MAX0
    return True


def test_properties():
    for p in PROPERTIES:
        assert holds(p, W.correct_error), f"{p.__name__.upper()} fails"
    seen = rise(W.correct_error)
    W.SC_MAX = SC_MAX0
    assert min(seen.values()) >= 10, f"a region was hardly reached: {seen}"


def test_faults():
    for name, f in FAULTS.items():
        by = [p.__name__.upper() for p in PROPERTIES if not holds(p, f)]
        assert by, f"no property catches: {name}"
        print(f"  {name}: {', '.join(by)}")
    assert all(holds(p, variant()) for p in PROPERTIES), "the faults' template fails with no fault planted"


def load_earlier():
    add = subprocess.check_output(["git", "log", "-S", "def cue_after(", "--format=%H", "--", "model/world.py"], cwd=ROOT, text=True).split()
    src = subprocess.check_output(["git", "show", f"{add[-1] + '~1' if add else 'HEAD'}:model/world.py"], cwd=ROOT, text=True)
    assert "np.minimum(w.sc, SC_MAX, out=w.sc)" in src and "cue_after" not in src
    tmp = MODEL / "_world_earlier_cap_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_earlier_cap", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_earlier_cap"] = m
        spec.loader.exec_module(m)
        take_d0087(m, W)  # D0087: the earlier code has FAM_HALF_X 3
    finally:
        tmp.unlink()
    take_d0085(m, W)  # D0085: that code has the six base values before their move
    return m


def run(M, cue=None, n=300, start=45, days=12):
    """From day 45, when the first component with trap items is practised. The state's bytes, and how many corrections were made."""
    keep, f, calls = M.CUE_EVERY, M.correct_error, []
    M.N_LEARNERS, M.CUE_EVERY = n, keep if cue is None else cue

    def counted(w, i, *a):
        assert len(np.unique(i)) == len(i), "a learner twice in one call"
        calls.append(len(i))
        return f(w, i, *a)
    M.correct_error = counted
    try:
        w = M.build(0)
        w.day = start
        for _ in range(days):
            M.school_day(w)
    finally:
        M.CUE_EVERY, M.correct_error = keep, f
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray)}
    out |= {f"log {k}": np.concatenate(v).tobytes() if v else b"" for k, v in w.log.items()}
    return out | {"rng": repr(w.rng.bit_generator.state)}, sum(calls)


def test_base():
    old = load_earlier()
    (a, n), (b, m) = run(W), run(old)
    assert n == m and n >= 100, f"only {n} corrections: the world tests nothing"
    assert a == b, "the defaults differ from the code before the fix"
    assert run(W, 1.9)[0] != run(old, 1.9)[0], "CUE_EVERY 1.9 changed nothing: the comparison cannot fail"


if __name__ == "__main__":
    test_properties()
    test_faults()
    test_base()
    print("CUE CAP: PASS (TWO, LOCAL, RISE, AGREE, ALONE; every fault caught; the defaults byte-identical to the code before the fix)")
