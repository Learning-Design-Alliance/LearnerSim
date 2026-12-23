"""A prerequisite order for the lesson's encoding gate (PREREQ_GATE: P1r, P2, P1 against the release P0): off
byte-identical, the graph is unread while off, and each closed-form update keeps its stated invariants.

    python3 checks/test_prereq_gate.py

Needs hypothesis (checks/requirements-spec.txt). Builds worlds of N 200 from seed 0 and runs them 60 school days (a few
minutes in all). Prints pass or fail per test and counts only. The invariants, each a test below:

  I1  off (PREREQ_GATE 0, the default) the graph is never read: a world with a graph set runs byte-identical to one
      without; the fast tier's IDENTITY holds the off run to the release reference.
  I2  a component with no direct prerequisite (an empty row) keeps the release anchor, in every form; with no edges at
      all P1r, P2 and P1 are the release anchor exactly.
  I3  P1r with each row of W equal to the row of M is the release anchor exactly (the release is P1r over every coupled
      component); P1 is P1r with recency replaced by taught or not.
  I4  monotone: under P1r and P2 the anchor never falls when a prerequisite's knowledge or recency rises.
  I5  P2 lies between the smallest prerequisite share and the weighted mean share, and tends to the smallest as
      PREREQ_SOFTMIN_K grows (the conjunctive gate).
  I6  reversing the order changes the anchor only through the directed terms: a component whose row of W is the same in
      W and its transpose keeps its anchor; a symmetric graph and its reversal give byte-identical worlds; a directed
      chain and its reversal do not.
  I7  the schema map: "a>b" on (a, b) equals "b>a" on (b, a); reversing every link transposes W; "exists" (co-variation
      only) is symmetric; "either" and "unknown" add nothing; a link outside the schema is refused.
  I8  the gate takes (the planted values are read): every prerequisite fully held and just practised gives an encoding
      chance above .80 under P1r and P2; one prerequisite at zero gives P2 a chance below .40.
"""
import copy
import os
import sys
from pathlib import Path

import numpy as np
from hypothesis import given, settings, strategies as st

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W  # noqa: E402

RESULTS = []
DAYS = 60


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


class gate:
    """Set PREREQ_GATE (and optionally PREREQ_SOFTMIN_K) for a block, restoring the defaults after."""

    def __init__(self, form, k=None):
        self.form, self.k = form, k

    def __enter__(self):
        self.old = W.PREREQ_GATE, W.PREREQ_SOFTMIN_K
        W.PREREQ_GATE = self.form
        if self.k is not None:
            W.PREREQ_SOFTMIN_K = self.k

    def __exit__(self, *a):
        W.PREREQ_GATE, W.PREREQ_SOFTMIN_K = self.old


def run(w, days=DAYS):
    for _ in range(days):
        W.school_day(w)
    return w


def same(a, b):
    return all(np.array_equal(getattr(a, f), getattr(b, f)) for f in ("theta", "half", "last_prac", "fam"))


def maths_links(n, directed=True, reverse=False):
    """A chain over maths positions 0..n-1: position j before j+1 (reversed: after), or co-variation only."""
    out = []
    for j in range(n - 1):
        a, b = f"m{j}", f"m{j + 1}"
        if not directed:
            out.append({"pair": [a, b], "status": "co-variation only", "state": "exists"})
        else:
            out.append({"pair": [a, b], "status": "hard", "state": "b>a" if reverse else "a>b"})
    return out


COMPS = {f"m{j}": W.comp(W.MATHS, j) for j in range(W.PER_DOMAIN)}

# ---- the pure function (prereq_anchor) under random states and graphs ----
N_L, K_S = 6, 5
fl = st.floats(0.0, 1.0, allow_nan=False, width=64)
pos = st.floats(0.05, 2.0, allow_nan=False, width=64)
arr = lambda shape, el: st.lists(el, min_size=int(np.prod(shape)), max_size=int(np.prod(shape))).map(
    lambda v: np.array(v).reshape(shape))
graph = arr((K_S, K_S), st.sampled_from([0.0, 0.0, 0.5, 1.0])).map(lambda g: g * (1 - np.eye(K_S)))


def anchor(form, Wm, theta, act, L, A0, k=None):
    with gate(form, k):
        return W.prereq_anchor(Wm, theta, act, L, A0)


@settings(max_examples=200, deadline=None)
@given(arr((N_L, K_S), pos), arr((N_L, K_S), fl), arr((N_L, K_S), pos), arr((N_L, K_S), fl))
def i2_empty_graph(theta, act, L, A0):
    Z = np.zeros((K_S, K_S))
    for f in (1, 2, 3):
        assert np.array_equal(anchor(f, Z, theta, act, L, A0), A0)


@settings(max_examples=200, deadline=None)
@given(graph, arr((N_L, K_S), pos), arr((N_L, K_S), fl), arr((N_L, K_S), pos), arr((N_L, K_S), fl))
def i2_empty_rows(Wm, theta, act, L, A0):
    empty = Wm.max(1) == 0
    for f in (1, 2, 3):
        A = anchor(f, Wm, theta, act, L, A0)
        assert np.array_equal(A[:, empty], A0[:, empty])


@settings(max_examples=200, deadline=None)
@given(graph, arr((N_L, K_S), pos), arr((N_L, K_S), fl), arr((N_L, K_S), pos), st.integers(0, K_S - 1),
       st.integers(0, N_L - 1), st.floats(0.0, 0.5), st.booleans())
def i4_monotone(Wm, theta, act, L, j, i, bump, on_act):
    A0 = np.zeros((N_L, K_S))
    th2, act2 = theta.copy(), act.copy()
    if on_act:
        act2[i, j] = min(1.0, act2[i, j] + bump)
    else:
        th2[i, j] = th2[i, j] + bump
    for f in (1, 2):
        lo, hi = anchor(f, Wm, theta, act, L, A0), anchor(f, Wm, th2, act2, L, A0)
        assert (hi >= lo - 1e-12).all()


@settings(max_examples=200, deadline=None)
@given(graph, arr((N_L, K_S), pos), arr((N_L, K_S), fl), arr((N_L, K_S), pos))
def i5_soft_minimum(Wm, theta, act, L):
    A0 = np.zeros((N_L, K_S))
    s = theta * act / L
    A, sharp = anchor(2, Wm, theta, act, L, A0), anchor(2, Wm, theta, act, L, A0, k=1e4)
    for c in np.flatnonzero(Wm.max(1) > 0):
        j = np.flatnonzero(Wm[c] >= W.PREREQ_P2_MIN * Wm[c].max())
        pi = Wm[c, j] / Wm[c, j].sum()
        mn, mean = s[:, j].min(1), s[:, j] @ pi
        assert (A[:, c] >= mn - 1e-9).all() and (A[:, c] <= mean + 1e-9).all()
        assert np.allclose(sharp[:, c], mn, atol=2e-3)


@settings(max_examples=200, deadline=None)
@given(graph, arr((N_L, K_S), pos), arr((N_L, K_S), fl), arr((N_L, K_S), pos), arr((N_L, K_S), fl))
def i6_reversal_rows(Wm, theta, act, L, A0):
    kept = (Wm == Wm.T).all(1)
    sym = np.maximum(Wm, Wm.T)
    for f in (1, 2, 3):
        a, b = anchor(f, Wm, theta, act, L, A0), anchor(f, Wm.T, theta, act, L, A0)
        assert np.array_equal(a[:, kept], b[:, kept])
        assert np.array_equal(anchor(f, sym, theta, act, L, A0), anchor(f, sym.T, theta, act, L, A0))


@settings(max_examples=100, deadline=None)
@given(st.lists(st.tuples(st.integers(0, 7), st.integers(0, 7), st.sampled_from(
    [("hard", "a>b"), ("proposed direction", "b>a"), ("tested", "a>b"), ("co-variation only", "exists"),
     ("proposed direction", "either"), ("unknown", "a>b")]), st.sampled_from([0.5, 1.0])), max_size=12))
def i7_schema(rows):
    holder = type("H", (), {})()
    links = [{"pair": [f"m{a}", f"m{b}"], "status": s, "state": t, "weight": wt}
             for a, b, (s, t), wt in rows if a != b]
    flip = {"a>b": "b>a", "b>a": "a>b", "either": "either", "exists": "exists"}
    # later links overwrite earlier ones on the same ordered cell, so compare one link per unordered pair
    seen, uniq = set(), []
    for ln in links:
        key = frozenset(ln["pair"])
        if key not in seen:
            seen.add(key)
            uniq.append(ln)
    uniq_m = [{**ln, "pair": ln["pair"][::-1], "state": flip[ln["state"]]} for ln in uniq]
    uniq_r = [{**ln, "state": flip[ln["state"]]} for ln in uniq]
    A = W.set_prereq_graph(holder, uniq, COMPS)
    assert np.array_equal(A, W.set_prereq_graph(holder, uniq_m, COMPS))
    assert np.array_equal(A.T, W.set_prereq_graph(holder, uniq_r, COMPS))
    for ln in uniq:
        ka, kb = COMPS[ln["pair"][0]], COMPS[ln["pair"][1]]
        if ln["status"] == "unknown" or ln["state"] == "either":
            assert A[ka, kb] == 0 and A[kb, ka] == 0
        if ln["state"] == "exists":
            assert A[ka, kb] == A[kb, ka] > 0


def prop(name, fn):
    try:
        fn()
        check(name, True)
    except Exception as e:  # noqa: BLE001
        check(name, False, f"{type(e).__name__}: {str(e)[:300]}")


def main():
    check("the release default is off", W.PREREQ_GATE == 0 and W.PREREQ_GRAPH == "")
    prop("I2 no edges: P1r, P2 and P1 are the release anchor exactly", i2_empty_graph)
    prop("I2 a component with no prerequisite keeps the release anchor", i2_empty_rows)
    prop("I4 P1r and P2 never fall when a prerequisite's knowledge or recency rises", i4_monotone)
    prop("I5 P2 lies between the smallest share and the weighted mean, and tends to the smallest", i5_soft_minimum)
    prop("I6 reversal moves only components whose row changes; a symmetric graph is reversal-invariant", i6_reversal_rows)
    prop("I7 the schema map (mirror, reverse = transpose, exists symmetric, either/unknown nothing)", i7_schema)
    holder = type("H", (), {})()
    for bad in ({"pair": ["m0", "m1"], "status": "maybe", "state": "a>b"},
                {"pair": ["m0", "m1"], "status": "co-variation only", "state": "a>b"},
                {"pair": ["m0", "m1"], "status": "hard", "state": "exists"},
                {"pair": ["m0", "m1"], "status": "hard", "state": "a>b", "weight": 0}):
        try:
            W.set_prereq_graph(holder, [bad], COMPS)
            check(f"I7 refuses {bad}", False)
        except ValueError:
            check(f"I7 refuses {bad['status']}/{bad['state']}/w{bad.get('weight', 1)}", True)

    # I3 and I8 on a built world's own states
    w0 = run(W.build(0), 50)
    ks = [W.comp(d, w0.day // W.DAYS_PER_COMP) for d in W.TAUGHT]
    L = w0.limit()
    base = W.anchor_strength(w0, ks, L)
    w1 = copy.deepcopy(w0)
    w1.prereq_W = w1.M.copy()
    with gate(1):
        a1 = W.anchor_strength(w1, ks, L)
    check("I3 P1r with W = M is the release anchor exactly", np.array_equal(a1, base),
          f"max diff {np.abs(a1 - base).max():.3g}")
    cal = W.calendar(w0.day)
    act = np.where(w0.last_prac >= 0, np.exp(-(cal - w0.last_prac) / W.ACT_DAYS), 0.0)
    taught = (w0.last_prac >= 0) * 1.0
    with gate(3):
        p1 = W.anchor_strength(w1, ks, L)
    with gate(1):
        p1r_taught = W.prereq_anchor(w1.M[ks], w0.theta, taught, L, base)
    check("I3 P1 is P1r with recency replaced by taught or not", np.array_equal(p1, p1r_taught))
    del act

    enc = lambda A: W.ENC_FLOOR + (1 - W.ENC_FLOOR) / (1 + np.exp(-W.ENC_K * (A - W.ENC_MID)))
    n = 4
    Wm = np.zeros((1, n))
    Wm[0, :3] = 1.0
    Lp = np.ones((1, n))
    full = np.array([[1.0, 1.0, 1.0, 0.0]])
    one0 = np.array([[1.0, 0.0, 1.0, 0.0]])
    act1 = np.ones((1, n))
    A0 = np.zeros((1, 1))
    for f, nm in ((1, "P1r"), (2, "P2")):
        c = enc(anchor(f, Wm, full, act1, Lp, A0))[0, 0]
        check(f"I8 {nm}: every prerequisite held and just practised, encoding chance > .80", c > 0.80, f"{c:.3f}")
    c = enc(anchor(2, Wm, one0, act1, Lp, A0))[0, 0]
    check("I8 P2: one prerequisite at zero, encoding chance < .40", c < 0.40, f"{c:.3f}")
    c1 = enc(anchor(1, Wm, one0, act1, Lp, A0))[0, 0]
    check("I8 P1r is not conjunctive: one prerequisite at zero leaves it above P2", c1 > c, f"{c1:.3f} > {c:.3f}")

    # I1 and I6 on whole worlds
    wa = run(W.build(0))
    wb = W.build(0)
    W.set_prereq_graph(wb, maths_links(W.PER_DOMAIN), COMPS)
    run(wb)
    check("I1 off, a world with a graph set runs byte-identical to one without", same(wa, wb))
    with gate(2):
        # positions 0-1 linked both ways (symmetric), 3..7 a directed chain whose lessons fall after day 60: reversing
        # the chain reverses only directed terms no lesson in these 60 days reads
        sym01 = maths_links(2, directed=False)
        tail = [{"pair": [f"m{j}", f"m{j + 1}"], "status": "hard", "state": "a>b"} for j in range(3, W.PER_DOMAIN - 1)]
        tail_r = [{**ln, "state": "b>a"} for ln in tail]
        ws, wr = W.build(0), W.build(0)
        W.set_prereq_graph(ws, sym01 + tail, COMPS)
        W.set_prereq_graph(wr, sym01 + tail_r, COMPS)
        run(ws), run(wr)
        check("I6 on (P2), reversing directed links no lesson reads leaves the world byte-identical", same(ws, wr))
        wf, wv = W.build(0), W.build(0)
        W.set_prereq_graph(wf, maths_links(W.PER_DOMAIN), COMPS)
        W.set_prereq_graph(wv, maths_links(W.PER_DOMAIN, reverse=True), COMPS)
        run(wf), run(wv)
        mc = [W.comp(W.MATHS, j) for j in range(W.PER_DOMAIN)]
        check("I6 on (P2), a directed chain and its reversal differ (the switch acts)", not same(wf, wv),
              f"maths theta mean {wf.theta[:, mc].mean():.4f} vs {wv.theta[:, mc].mean():.4f}")
        check("I6 the forward chain differs from the release only through the gate (it acts at all)", not same(wf, wa))

    bad = [n for n, ok in RESULTS if not ok]
    print(f"\n{len(RESULTS) - len(bad)} of {len(RESULTS)} pass")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
