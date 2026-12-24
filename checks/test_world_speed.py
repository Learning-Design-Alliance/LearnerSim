#!/usr/bin/env python3
"""Three functions of the pattern run that do less work give what their plain definitions give, to the last bit.

    python3 checks/test_world_speed.py            # under a minute; exit 1 if any check fails
    python3 checks/test_world_speed.py --bench    # seconds: a school day, a copy of the classroom, an open-task search

  BRANCH    world.branch copies each list of logged answers in one step. It holds what a copy made array by array holds,
            shares the logged arrays and nothing else, and the two classrooms then go their own ways
  PRIOR_Z   a learner's standing takes numpy's mean and standard deviation from one pass over the deviations
  SEARCH    open_tasks.search reads a solution's value from the table of all of them, and flips every learner's bits at
            once: the same solutions, values and counts, and the random stream left at the same place
  CAN FAIL  a copy that shares one array with its original, and a search that makes one draw more, are each caught

The plain definitions are written out here. The answer's logit and the index grids, which world.py now forms once, are
held by the fast tier's IDENTITY check (checks/fast_tier.py). Simulated learners only.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import os
import pickle
import sys
import time
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import open_tasks as O  # noqa: E402
import world as W  # noqa: E402

FAILED = []


def check(name, ok, note=""):
    print(f"{'passed' if ok else 'FAILED'}  {name}{': ' + note if note else ''}", flush=True)
    if not ok:
        FAILED.append(name)


def content(w):
    """A hash of everything a classroom holds, the random streams included."""
    h = hashlib.sha256()
    for k, v in vars(w).items():
        h.update(k.encode())
        h.update(pickle.dumps(v.bit_generator.state if isinstance(v, np.random.Generator) else v))
    return h.hexdigest()


def plain_branch(w):
    memo = {id(a): a for v in w.log.values() for a in v}
    memo.update({id(a): a for a in w.help_edges})
    return copy.deepcopy(w, memo)


def shared(a, b):
    """The names of the arrays and lists that two classrooms share, the logged arrays aside."""
    return [k for k, v in vars(a).items() if isinstance(v, (np.ndarray, list, dict)) and v is vars(b).get(k)] + [
        f"log {k}" for k in a.log if a.log[k] is b.log[k]]


def branches(w):
    a, b, was = W.branch(w), plain_branch(w), content(w)
    n = sum(map(len, w.log.values()))
    check("a branch holds what a plain copy holds", content(a) == content(b) == was, f"{n} logged arrays")
    check("it shares the logged arrays and nothing else", not shared(w, a) and
          all(x is y for k in w.log for x, y in zip(w.log[k], a.log[k])) and
          all(x is y for x, y in zip(w.help_edges, a.help_edges)) and len(w.help_edges) > 0)
    a.theta = w.theta
    check("a copy that shares an array is caught", shared(w, a) == ["theta"])
    a = W.branch(w)
    for x in (a, b):
        for _ in range(3):
            W.school_day(x)
    check("both go on alike, and the original stays as it was", content(a) == content(b) != was and content(w) == was)


def plain_prior_z(w, idx, d):
    lvl = w.theta[:, W.comp(d, 0):W.comp(d, 0) + W.PER_DOMAIN].mean(1)
    return ((lvl - lvl.mean()) / lvl.std())[idx]


def standings(w):
    r, bad, n = np.random.default_rng(1), 0, 0
    for s in range(300):
        c = copy.copy(w)
        c.theta = np.exp(r.normal(0, r.choice([1e-6, .3, 3]), (int(r.integers(2, 700)), W.K)))
        idx = r.integers(0, len(c.theta), int(r.integers(1, 900)))
        for d in range(W.N_DOMAINS):
            n += 1
            bad += W.prior_z(c, idx, d).tobytes() != plain_prior_z(c, idx, d).tobytes()
    check("a learner's standing", bad == 0, f"{n} draws, {bad} differ")


def plain_search(st, land, rng, steps=40, start=None, entrench=False, idx=None):
    """open_tasks.search as it was: one learner's bits at a time, every value worked out from the landscape."""
    N = O.N_CHOICE
    idx = np.arange(len(st["z"])) if idx is None else idx
    n = len(idx)
    know = rng.random((n, N)) < st["frac"][idx]
    noise = O.NOISE0 * np.exp(-O.NOISE_B * st["b"][idx])
    z = st["z"][idx]
    ent = O.ENT / (1 + np.exp(-2 * z)) * (1 - 1 / (1 + np.exp(-6 * (z - 1.3)))) if entrench else 0.0
    temp = 1 / (1 + np.exp(-(O.EXP0 + st["trait"][idx] + W.GOAL_SCALE * (O.EXP_MAP * st["g"][idx, W.MAP]
                                                                         - O.EXP_PAV * st["g"][idx, W.PAV]) - ent)))
    X = rng.integers(0, 2, size=(n, N)) if start is None else np.tile(start, (n, 1))
    v = O.values(land, X).mean(1)
    best = v.copy()
    accept = np.quantile(O.all_values(land)[1], O.ACCEPT_Q)
    seen = [set() for _ in range(n)]
    for j in np.flatnonzero(v >= accept):
        seen[j].add(X[j].tobytes())
    my_steps = np.round(steps * np.exp(O.GEN_B * st["b"][idx])).astype(int)
    for t_ in range(int(my_steps.max())):
        live = t_ < my_steps
        jump = rng.random(n) < temp
        Y = X.copy()
        unknown = np.zeros(n)
        for j in range(n):
            bits = rng.choice(N, O.JUMP if jump[j] else 1, replace=False)
            Y[j, bits] ^= 1
            unknown[j] = (~know[j, bits]).sum()
        vy = O.values(land, Y).mean(1)
        better = live & (vy - v + noise * np.sqrt(unknown) * rng.normal(size=n) > 0)
        X = np.where(better[:, None], Y, X)
        v = np.where(better, vy, v)
        best = np.maximum(best, v)
        for j in np.flatnonzero(better & (v >= accept)):
            seen[j].add(X[j].tobytes())
    return X, best, np.array([len(s) for s in seen]), v


def searches():
    def both(s, f=O.search):
        r = np.random.default_rng([2, s])
        n = int(r.integers(5, 60))
        st = {"frac": r.random((n, O.N_CHOICE)), "z": r.normal(size=n), "b": r.normal(size=n),
              "g": r.normal(size=(n, max(W.MAP, W.PAV) + 1)), "trait": r.normal(size=n)}
        land = O.landscape(r, *[(1, 0), (1, 3), (3, 3)][s % 3])
        kw = dict(steps=int(r.integers(5, 40)), entrench=bool(s % 2), start=O.routine(land, r) if s % 4 == 1 else None,
                  idx=np.flatnonzero(r.random(n) < .6) if s % 5 == 2 else None)
        a, b = np.random.default_rng(s), np.random.default_rng(s)
        x, y = f(st, land, a, **kw), plain_search(st, land, b, **kw)
        return all(p.dtype == q.dtype and p.tobytes() == q.tobytes() for p, q in zip(x, y)) and (
            a.bit_generator.state == b.bit_generator.state)
    ok = [both(s) for s in range(60)]
    check("the open-task search, with its stream", all(ok), f"{sum(ok)} of 60 made-up classes")

    def one_more(st, land, rng, **kw):
        out = O.search(st, land, rng, **kw)
        rng.random()
        return out
    check("a search that makes one draw more is caught", not both(0, one_more))


def bench():
    W.N_LEARNERS = 500
    w = W.build(0)
    t = time.perf_counter()
    for _ in range(60):
        W.school_day(w)
    print(f"a school day, 500 learners: {(time.perf_counter() - t) / 60:.3f} s")
    for name, f in (("branch", W.branch), ("plain copy", plain_branch)):
        t = time.perf_counter()
        for _ in range(10):
            f(w)
        print(f"{name}: {(time.perf_counter() - t) / 10:.4f} s, {sum(map(len, w.log.values()))} logged arrays")
    st = O.learner_state(w, 0)
    land = O.landscape(np.random.default_rng(0), 3, 3)
    for name, f in (("search", O.search), ("plain search", plain_search)):
        t = time.perf_counter()
        f(st, land, np.random.default_rng(0))
        print(f"{name}: {time.perf_counter() - t:.2f} s")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--bench", action="store_true")
    if ap.parse_args().bench:
        return bench()
    W.N_LEARNERS = 80
    w = W.build(0)
    while w.day < W.SUMMER_AT + 5:  # past the summer, so that the help between friends is logged too
        W.school_day(w)
    branches(w)
    standings(w)
    searches()
    print("FAILED: " + ", ".join(FAILED) if FAILED else "every check passed")
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
