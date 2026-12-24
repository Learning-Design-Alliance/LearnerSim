#!/usr/bin/env python3
"""A rise reads the whole growth limit only where the limit could stop it, and the result is the same to the last bit.

_g9_set_ret raises theta by d and stops it at limit(), a product over every learner and component. World.below_limit asks,
from the rising cells alone, whether every rise ends certainly at or below its limit; if so the cap changes nothing and the
limit is not built. What must hold, at zero tolerance (Hypothesis draws the worlds):

  CERTAIN    where below_limit says yes, x is at or below limit() as limit() rounds it; with clear room it says yes.
  SAME       _g9_set_ret leaves theta and ret byte-identical to the rule written with the limit always read.
  REACH      the draws hold both answers, rises that end exactly on the limit, one float either side of it, and falls.
  USED       in a stepped release world most rises are settled without the limit (else the check saves nothing).

    python3 checks/test_limit_read.py
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.environ["OVERRIDE"] = "N_LEARNERS=60"
os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, str(ROOT / "model"))
os.chdir(ROOT / "model")

import numpy as np  # noqa: E402
from hypothesis import given, settings, strategies as st  # noqa: E402

import world as W  # noqa: E402

SEEN = dict(yes=0, no=0, on=0, above=0, below=0, falls=0)


class Cells:
    """The fields the update reads, with World's own limit and below_limit."""
    limit, below_limit = W.World.limit, W.World.below_limit

    def __init__(self, seed, coupling, room):
        r = np.random.default_rng(seed)
        n = int(r.integers(1, 40))
        self.k_tilde = np.exp(r.normal(0, 0.7, (n, W.K)))
        raw = r.random((W.K, W.K)) * (r.random((W.K, W.K)) < 0.5)
        np.fill_diagonal(raw, 0.0)
        self.M = raw * coupling / max(abs(np.linalg.eigvals(raw)))
        self.theta = self.k_tilde * r.uniform(0.01, 1.2, (n, W.K))
        self.theta0 = self.theta * r.uniform(0, 1.1, (n, W.K))  # a few above theta, which a fall must not raise
        self.g9_ret = r.uniform(0, 1, (n, W.K))
        cells = r.permutation(n * W.K)[:int(r.integers(1, n * W.K + 1))]
        self.i, self.k = np.unravel_index(cells, (n, W.K))
        i, k = self.i, self.k
        self.new = np.where(r.random(len(i)) < 0.8, 1.0, r.uniform(0, 1, len(i)))
        # latent strength that puts each rise at a drawn share of the room under the limit: well under, at it, or past it
        gap = np.maximum(self.limit()[i, k] - self.theta[i, k], 0.0)
        self.g9_G = np.zeros((n, W.K))
        share = r.uniform(0, 1, len(i)) if room == "under" else r.uniform(0.9, 1.1, len(i)) if room == "near" else 1.0
        self.g9_G[i, k] = share * gap / np.maximum(1.0 - self.g9_ret[i, k], 1e-3)


def always_read(w, i, k, new):
    """_g9_set_ret's rule with the limit read for every call."""
    d = w.g9_G[i, k] * (new - w.g9_ret[i, k])
    th, lo = w.theta[i, k], w.theta0[i, k]
    theta, ret = w.theta.copy(), w.g9_ret.copy()
    theta[i, k] = np.where(d >= 0, np.minimum(th + d, np.maximum(w.limit()[i, k], th)),
                           np.maximum(th + d, np.minimum(th, lo)))
    ret[i, k] = new
    return theta, ret


DRAW = dict(seed=st.integers(0, 10**6), coupling=st.sampled_from([0.8, 0.8, 0.3, 0.0, -0.3]),
            room=st.sampled_from(["under", "near", "at"]))


@settings(max_examples=400, deadline=None)
@given(ablated=st.booleans(), **DRAW)
def test_same_bytes(seed, coupling, room, ablated):
    keep = W.ABL_GROWTH_COUP
    try:
        W.ABL_GROWTH_COUP = int(ablated)
        w = Cells(seed, coupling, room)
        theta, ret = always_read(w, w.i, w.k, w.new)
        SEEN["falls"] += int((w.new < w.g9_ret[w.i, w.k]).any())
        W._g9_set_ret(w, w.i, w.k, w.new)
        assert w.theta.tobytes() == theta.tobytes() and w.g9_ret.tobytes() == ret.tobytes()
    finally:
        W.ABL_GROWTH_COUP = keep


@settings(max_examples=400, deadline=None)
@given(step=st.sampled_from([-10**9, -10**6, -1, 0, 1]), **DRAW)
def test_yes_is_certain(seed, coupling, room, step):
    """x is put on the limit, or a number of floats either side of it, and asked cell by cell (asked together, one unsure
    cell would hide a wrong yes on another). With clear room under the limit the answer is yes, for all cells at once."""
    w = Cells(seed, coupling, room)
    i, k = w.i[:40], w.k[:40]
    L = w.limit()[i, k]
    x = L + step * np.spacing(np.abs(L))
    yes = np.array([w.below_limit(i[[j]], k[[j]], x[[j]]) for j in range(len(i))])
    assert (x <= L)[yes].all()
    assert coupling < 0 or w.below_limit(i, k, L * (1 - 1e-8))
    SEEN["yes"] += int(yes.sum())
    SEEN["no"] += int((~yes).sum())
    SEEN["on" if step == 0 else "above" if step > 0 else "below"] += 1


def main():
    test_same_bytes()
    print("PASS  SAME: theta and ret byte-identical to the rule that always reads the limit")
    test_yes_is_certain()
    print("PASS  CERTAIN: below_limit never says yes to a value above limit()")
    assert all(SEEN.values()), SEEN
    print(f"PASS  REACH: {SEEN}")
    calls, read, depth = [0], [0], [0]
    limit, set_ret = W.World.limit, W._g9_set_ret

    def counted_limit(self):
        read[0] += depth[0]
        return limit(self)

    def counted_set(w, i, k, new):
        calls[0] += bool((w.g9_G[i, k] * (new - w.g9_ret[i, k]) > 0).any())
        depth[0] = 1
        set_ret(w, i, k, new)
        depth[0] = 0
    W.World.limit, W._g9_set_ret = counted_limit, counted_set
    w = W.build(0)
    for _ in range(20):
        W.school_day(w)
    assert calls[0] > 100 and read[0] < 0.1 * calls[0], (calls, read)
    print("PASS  USED: a stepped world settles over 90% of its rises without the limit")


if __name__ == "__main__":
    main()
