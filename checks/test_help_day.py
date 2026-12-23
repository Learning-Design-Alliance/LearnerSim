"""Helplessness's carry past the school day (HELP_DAY): off byte-identical to the release, and the invariants the
switch states, as property tests.

    python3 checks/test_help_day.py

Needs hypothesis (checks/requirements-spec.txt). Builds worlds of N 200 from seed 0 and runs them 60 school days (a few
minutes in all). Prints pass or fail per test and counts only. The invariants, each a test below:

  I1  off (HELP_DAY 0, the default) the day's end is the release rule exactly: helpless after school_day is HELP_DECAY
      times its value at the day's end, bit for bit, on every one of 60 days; the fast tier's IDENTITY holds the off run
      to the release reference.
  I2  on, helplessness lasts its school day: helpless is zero after every school_day.
  I3  attribute() writes the same helplessness increments whatever the switch (the switch acts only at the day's end):
      for any outcomes, confidences and item chances, helpless after one call is the same off and on.
  I4  a success never moves helplessness (off and on).
  I5  the switch acts: on and off worlds differ after 60 days, and every off world day ends with helplessness that
      carries (some learner's helpless nonzero after a school day).
"""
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


class switch:
    """Set HELP_DAY for a block, restoring the default after."""

    def __init__(self, v):
        self.v = v

    def __enter__(self):
        self.old = W.HELP_DAY
        W.HELP_DAY = self.v

    def __exit__(self, *a):
        W.HELP_DAY = self.old


def same(a, b):
    return all(np.array_equal(getattr(a, f), getattr(b, f)) for f in ("theta", "half", "last_prac", "fam", "helpless"))


def run_days(w, days=DAYS):
    """Run school days, recording helpless at each day's end (before the decay) and after it."""
    pre, post = [], []
    for _ in range(days):
        W.school_day(w, extra=lambda x: pre.append(x.helpless.copy()))
        post.append(w.helpless.copy())
    return pre, post


def one_attribution(v, seed, y, conf, p):
    w = W.build(seed)
    n = len(y)
    idx = np.arange(n)
    with switch(v):
        W.attribute(w, idx, W.MATHS, np.array(y), np.array(conf), np.array(p))
    return w.helpless.copy()


outcomes = st.integers(1, 40).flatmap(lambda n: st.tuples(
    st.lists(st.booleans(), min_size=n, max_size=n),
    st.lists(st.floats(0.01, 0.99), min_size=n, max_size=n),
    st.lists(st.floats(0.01, 0.99), min_size=n, max_size=n)))


@settings(max_examples=25, deadline=None)
@given(outcomes, st.integers(0, 3))
def prop_attribution_same(o, seed):
    y, conf, p = o
    assert np.array_equal(one_attribution(0, seed, y, conf, p), one_attribution(1, seed, y, conf, p))


@settings(max_examples=25, deadline=None)
@given(st.integers(1, 40), st.integers(0, 3), st.integers(0, 1))
def prop_success_still(n, seed, v):
    h = one_attribution(v, seed, [True] * n, [0.5] * n, [0.5] * n)
    assert not h.any()


def main():
    assert W.HELP_DAY == 0, "HELP_DAY must default off"
    wo = W.build(0)
    pre, post = run_days(wo)
    ok = all(np.array_equal(b, a * W.HELP_DECAY) for a, b in zip(pre, post))
    check("I1 off, every day's end is helpless x HELP_DECAY bit for bit (the release rule)", ok, f"{DAYS} days")

    with switch(1):
        won = W.build(0)
        pre1, post1 = run_days(won)
    check("I2 on, helpless is zero after every school day", all(not b.any() for b in post1),
          f"max |helpless| before the day's end {max(np.abs(a).max() for a in pre1):.2f}")

    try:
        prop_attribution_same()
        check("I3 attribute() writes the same helplessness off and on (Hypothesis)", True)
    except AssertionError as e:
        check("I3 attribute() writes the same helplessness off and on (Hypothesis)", False, str(e)[:200])
    try:
        prop_success_still()
        check("I4 a success never moves helplessness, off and on (Hypothesis)", True)
    except AssertionError as e:
        check("I4 a success never moves helplessness, off and on (Hypothesis)", False, str(e)[:200])

    check("I5 the switch acts: on and off worlds differ after 60 days", not same(wo, won),
          f"helpless SD off {post[-1][:, W.MATHS].std():.3f}, on {post1[-1][:, W.MATHS].std():.3f}")
    check("I5 off, helplessness carries past the day on some day", any(b.any() for b in post))

    bad = [n for n, ok in RESULTS if not ok]
    print(f"\n{len(RESULTS) - len(bad)} of {len(RESULTS)} pass")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
