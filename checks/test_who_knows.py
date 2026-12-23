"""WHO_KNOWS, peer help from outside the friend list: 0 (the default) is byte-identical to the code before the switch, and
its invariants hold as property tests (Hypothesis).

OFF     a world of 300 learners after twelve school days equals the pre-switch world.py's (git show of the parent of the
        commit that added the switch; HEAD until it is first committed), every array, the log and the main stream's
        state byte for byte, in both forms. On, it differs (the comparison can fail).
OUTSIDE every helper who_knows returns is a classmate, not the asker, and not on the asker's friend list; -1 is
        returned only where no request went to a peer, or the switch did not pick it, or no such classmate exists.
SHARE   at share 1 every peer request is picked; under "tie" the learners picked at a lower share stay picked at a
        higher one, and their share matches WHO_KNOWS within 4 binomial standard errors.
KEPT    under "tie" a learner's classmate stays the same from one request to the next, and is replaced once they are a
        friend.
STREAM  who_knows draws nothing from the world's main stream and writes no world array but its own.
FORM    an unknown WHO_FORM is refused.
    python3 checks/test_who_knows.py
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

LINE = 'WHO_KNOWS, WHO_FORM, WHO_REP = 0.0, "tie", 1.07'
Q = settings(max_examples=60, derandomize=True, database=None, deadline=None, suppress_health_check=list(HealthCheck))
FORMS = st.sampled_from(["tie", "ask"])


def load_pre():
    add = subprocess.check_output(["git", "log", "-S", LINE, "--format=%H", "--", "model/world.py"], cwd=ROOT, text=True).split()
    ref = f"{add[-1]}~1" if add else "HEAD"
    src = subprocess.check_output(["git", "show", f"{ref}:model/world.py"], cwd=ROOT, text=True)
    assert "WHO_KNOWS" not in src
    tmp = MODEL / "_world_pre_who_tmp.py"
    tmp.write_text(src)
    try:
        spec = importlib.util.spec_from_file_location("world_pre_who", tmp)
        m = importlib.util.module_from_spec(spec)
        sys.modules["world_pre_who"] = m
        spec.loader.exec_module(m)
        take_d0087(m, W)  # D0087: the earlier code has FAM_HALF_X 3
    finally:
        tmp.unlink()
    take_d0085(m, W)  # D0085: that code has the six base values before their move
    return m


def state(w):
    out = {k: v.tobytes() for k, v in vars(w).items() if isinstance(v, np.ndarray) and not k.startswith("_who")}
    out |= {f"log {k}": np.concatenate(v).tobytes() if v else b"" for k, v in w.log.items()}
    out["edges"] = b"".join(np.asarray(e).tobytes() for e in w.help_edges)
    out["rng"] = repr(w.rng.bit_generator.state)
    return out


def run(M, n=300, days=12):
    M.N_LEARNERS = n
    w = M.build(0)
    for _ in range(days):
        M.school_day(w)
    return state(w)


def test_off():
    ref = run(load_pre())
    assert (W.WHO_KNOWS, W.WHO_FORM, W.WHO_REP) == (0.0, "tie", 1.07)
    for form in ("tie", "ask"):
        W.WHO_KNOWS, W.WHO_FORM = 0.0, form
        assert run(W) == ref, f"WHO_KNOWS 0 ({form}) differs from the pre-switch code"
        W.WHO_KNOWS = 1.0
        assert run(W) != ref, f"WHO_KNOWS 1 ({form}) changed nothing: the comparison cannot fail"
    W.WHO_KNOWS, W.WHO_FORM = 0.0, "tie"


def call(w, form, share, r, everyone=False):
    """One attempt's peer requests through who_knows: (askers, who asked a peer, helpers)."""
    n = len(w.cls)
    idx = r.permutation(n)[: n if everyone else int(r.integers(1, n + 1))]
    to_peer = np.ones(len(idx), bool) if everyone else r.random(len(idx)) < .6
    k = r.integers(0, w.theta.shape[1], len(idx))
    W.WHO_KNOWS, W.WHO_FORM = share, form
    try:
        return idx, to_peer, W.who_knows(w, idx, k, to_peer, w.limit())
    finally:
        W.WHO_KNOWS, W.WHO_FORM = 0.0, "tie"


def fresh(w):
    for k in ("_who_rng", "_who_u", "_who_tie"):
        w.__dict__.pop(k, None)
    return w


def candidates(w, a):
    return [j for j in range(len(w.cls)) if j != a and w.cls[j] == w.cls[a] and j not in w.friends[a]]


def test_invariants():
    W.N_LEARNERS = 150
    w = W.build(1)
    before = state(w)
    seen = {"helped": 0, "friendless": 0, "replaced": 0}

    @Q
    @given(FORMS, st.floats(0.01, 1), st.integers(0, 10 ** 6))
    def outside(form, share, s):
        fresh(w)
        idx, to_peer, h = call(w, form, share, np.random.default_rng(s))
        assert (h[~to_peer] == -1).all()
        for a, b in zip(idx[h >= 0], h[h >= 0]):
            assert b in candidates(w, a)
        seen["helped"] += int((h >= 0).sum())
        seen["friendless"] += int((w.friends[idx[h >= 0], 0] < 0).sum())
        assert state(w) == before                                          # STREAM
    outside()

    @Q
    @given(FORMS, st.integers(0, 10 ** 6))
    def all_picked(form, s):
        fresh(w)
        idx, to_peer, h = call(w, form, 1.0, np.random.default_rng(s))
        for a, b in zip(idx[to_peer], h[to_peer]):
            assert b >= 0 or not candidates(w, a)
    all_picked()

    @Q
    @given(st.floats(0.05, .9), st.integers(0, 10 ** 6))
    def kept(share, s):
        r = np.random.default_rng(s)
        fresh(w)
        i1, _, h1 = call(w, "tie", share, r, everyone=True)
        i2, _, h2 = call(w, "tie", share, r, everyone=True)
        i3, _, h3 = call(w, "tie", min(1.0, share + .1), r, everyone=True)
        one, two, more = (dict(zip(i.tolist(), h.tolist())) for i, h in ((i1, h1), (i2, h2), (i3, h3)))
        assert one == two and all(more[a] == b for a, b in one.items() if b >= 0)
        picked = [a for a, b in one.items() if b >= 0]
        for a in picked[:1]:                                               # the classmate becomes a friend: another is found
            old = w.friends.copy()
            try:
                w.friends[a, min(int((w.friends[a] >= 0).sum()), W.F_MAX - 1)] = one[a]   # a full list drops its last
                i4, _, h4 = call(w, "tie", share, r, everyone=True)
                b = dict(zip(i4.tolist(), h4.tolist()))[a]
                assert b != one[a] and (b in candidates(w, a) or not candidates(w, a))
                seen["replaced"] += b >= 0
            finally:
                w.friends[:] = old
    kept()
    assert min(seen.values()) > 0, seen                                    # each case was reached

    fresh(w)
    try:
        call(w, "friend", .5, np.random.default_rng(0))
    except ValueError:
        pass
    else:
        raise AssertionError("an unknown WHO_FORM was accepted")


def test_share():
    W.N_LEARNERS = 1500
    w = W.build(2)
    r = np.random.default_rng(3)
    for form in ("tie", "ask"):
        for share in (.05, .2, .5):
            fresh(w)
            _, _, h = call(w, form, share, r, everyone=True)
            got = float((h >= 0).mean())
            assert abs(got - share) <= 4 * (share * (1 - share) / len(h)) ** .5, (form, share, got)


if __name__ == "__main__":
    test_off()
    test_invariants()
    test_share()
    print("WHO_KNOWS: PASS (OFF byte-identical to the code before the switch; OUTSIDE, SHARE, KEPT, STREAM, FORM)")
