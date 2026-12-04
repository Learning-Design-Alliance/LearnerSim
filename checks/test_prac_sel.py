"""Targeted practice items and composite readiness (PRAC_SEL, COMP_READY; D0057): off, the world is byte-identical
to the code before the switches; on, the world's main random stream is drawn exactly as often, a targeted item is a school
item of its component, and a composite is never assigned on the component being taught.

    python3 checks/test_prac_sel.py

Builds worlds of N 200 for 60 school days from seed 0 (about a minute each). Prints pass or fail per test and counts
only: no statistic of a built world is printed.
"""
import os
import sys
from pathlib import Path

import numpy as np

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


def short_item_before(w, k):
    """short_item as it was before the switches (one uniform draw per item)."""
    return w.practice_items[k, (w.rng.random(len(k)) * w.practice_n[k]).astype(int)]


def built(days=DAYS, **kw):
    old = {k: getattr(W, k) for k in kw}
    for k, v in kw.items():
        setattr(W, k, v)
    try:
        w = W.build(0)
        for _ in range(days):
            W.school_day(w)
    finally:
        for k, v in old.items():
            setattr(W, k, v)
    return w


def main():
    off = built()
    keep = W.short_item
    W.short_item = lambda w, k, idx=None: short_item_before(w, k)
    try:
        before = built()
    finally:
        W.short_item = keep
    lo, lb = W.logs(off), W.logs(before)
    check("off: the log equals the code before the switches, column for column",
          set(lo) == set(lb) and all(np.array_equal(lo[k], lb[k]) for k in lo))
    check("off: theta and the random stream equal the code before the switches",
          np.array_equal(off.theta, before.theta) and off.rng.bit_generator.state == before.rng.bit_generator.state)

    w = W.build(0)
    k = np.repeat(np.arange(W.K), 3)
    idx = np.arange(len(k)) % W.N_LEARNERS
    s0 = w.rng.bit_generator.state
    W.PRAC_SEL = 1
    try:
        items = W.short_item(w, k, idx)
        s1 = w.rng.bit_generator.state
        w2 = W.build(0)
        w2.rng.bit_generator.state = s0
        w2.rng.random(len(k))
        same_draws = s1 == w2.rng.bit_generator.state
    finally:
        W.PRAC_SEL = 0
    ok = all(it in w.practice_items[kk, :w.practice_n[kk]] for it, kk in zip(items, k))
    check("on: each targeted item is a school item of its component", ok)
    check("on: the main random stream is drawn exactly as often as off", same_draws)

    W.COMP_READY = 1
    try:
        w = W.build(0)
        w.day = 3 * W.DAYS_PER_COMP + 1
        q_cur = min(W.PER_DOMAIN - 1, w.day // W.DAYS_PER_COMP)
        bad = 0
        for d in range(W.N_DOMAINS):
            _, e = W.choose(w, np.arange(W.N_LEARNERS), d)
            bad += sum(max(w.hyper[x][1]) >= W.comp(d, q_cur) for x in e[e >= 0])
    finally:
        W.COMP_READY = 0
    check("COMP_READY on: no composite uses the component being taught", bad == 0)
    nfail = sum(not ok for _, ok in RESULTS)
    print(f"{len(RESULTS) - nfail} passed, {nfail} failed")
    return 1 if nfail else 0


if __name__ == "__main__":
    sys.exit(main())
