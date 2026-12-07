"""The long-gap and day-carry rows (D0072): `model/gap_carry.py` against constructed logs.

    python3 checks/test_gap_carry.py

No world is built: the fast tier checks the other half, that no existing statistic moved (IDENTITY) and that the
reference gains only these keys. Prints pass or fail per test and the constructed data's quantities only.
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
import gap_carry as GC  # noqa: E402
import world as W  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def test_calendar():
    d = np.arange(W.SCHOOL_DAYS + 5)
    got = GC.calendar_days(d, W.SUMMER_AT, W.SUMMER_DAYS)
    check("calendar_days equals world.calendar on every school day", all(int(g) == W.calendar(int(x)) for g, x in zip(got, d)))


def test_mf_hand_count():
    """Two learners, two components, rows deliberately out of (learner, component) order. Gaps (calendar days) and
    the changes in y are set by hand: long gaps (>= 60) and short gaps (1-6) counted and averaged independently."""
    # (who, comp, cal, y) in log order; per (who, comp) the order of appearance is the time order
    rows = [(0, 0, 0, 1), (1, 0, 0, 0), (0, 1, 2, 1), (0, 0, 3, 0), (1, 0, 70, 1), (0, 1, 62, 0),
            (0, 0, 63, 1), (1, 0, 75, 1), (0, 1, 62, 1), (0, 0, 200, 0)]
    who, comp, cal, y = (np.array(c) for c in zip(*rows))
    got = GC.mf_gap_stats(who, comp, cal, y)
    # (0,0): cal 0,3,63,200 y 1,0,1,0 -> gaps 3 (dy -1), 60 (+1), 137 (-1)
    # (0,1): cal 2,62,62 y 1,0,1 -> gaps 60 (-1), 0 (+1: same day, neither bin)
    # (1,0): cal 0,70,75 y 0,1,1 -> gaps 70 (+1), 5 (0)
    long_d, short_d = [+1, -1, -1, +1], [-1, 0]
    want = np.mean(long_d) - np.mean(short_d)
    check("MF: long-gap events counted by hand", got["MF_n_long"] == 4 and got["MF_n_short"] == 2,
          f"long {got['MF_n_long']} short {got['MF_n_short']}")
    check("MF: drop and long-minus-short equal the hand means",
          abs(got["MF_longgap_drop"] - np.mean(long_d)) < 1e-12 and abs(got["MF_longgap_vs_short"] - want) < 1e-12,
          f"drop {got['MF_longgap_drop']:+.4f} vs_short {got['MF_longgap_vs_short']:+.4f}")
    y2 = y.copy()
    y2[[4, 6]] = 0                        # two post-gap attempts fail: the long-gap mean falls (0 -> -0.25)
    g2 = GC.mf_gap_stats(who, comp, cal, y2)
    check("MF: failing two post-gap attempts lowers the drop to the hand value", abs(g2["MF_longgap_drop"] + 0.25) < 1e-12,
          f"{g2['MF_longgap_drop']:+.4f}")


def _world(rng, n=400, days=120, per_day=8, n_items=60, state_sd=0.0, rho=0.5):
    """A constructed log: logit = learner + item effects (+ an AR(1) day state over calendar days when state_sd > 0)."""
    who, day, item = [], [], []
    for u in range(n):
        for d in range(days):
            if rng.random() < 0.6:
                k = per_day if rng.random() < 0.8 else 3     # some days under the 5-attempt minimum
                who += [u] * k
                day += [d] * k
                item += list(rng.integers(0, n_items, k))
    who, day, item = np.array(who), np.array(day), np.array(item)
    cal = GC.calendar_days(day, W.SUMMER_AT, W.SUMMER_DAYS)
    eta = rng.normal(0, 1, n)[who] + rng.normal(0, 1, n_items)[item]
    if state_sd:
        nc = int(cal.max()) + 1
        z = np.zeros((n, nc))
        z[:, 0] = rng.normal(0, state_sd, n)
        for t in range(1, nc):
            z[:, t] = rho * z[:, t - 1] + np.sqrt(1 - rho ** 2) * state_sd * rng.normal(0, 1, n)
        eta = eta + z[who, cal]
    y = (rng.random(len(eta)) < 1 / (1 + np.exp(-eta))).astype(float)
    return who, day, cal, item, item // 10, y


def test_es_hand_and_floors():
    rng = np.random.default_rng(11)
    who, day, cal, item, comp, y = _world(rng)
    got = GC.es_day_carry(who, day, cal, item, comp, y)
    # independent recomputation of the observed r (a slow loop over learners and days)
    h = GC.halves(int(who.max()) + 1)
    other = {}
    for key in (item, comp):
        for k in np.unique(key):
            for side in (0, 1):
                sel = (key == k) & (h[who] == side)
                other.setdefault(id(key), {})[(k, side)] = y[sel].mean() if sel.any() else np.nan
    c = np.array([y[i] - (other[id(item)][(item[i], 1 - h[who[i]])] if not np.isnan(other[id(item)][(item[i], 1 - h[who[i]])])
                          else other[id(comp)][(comp[i], 1 - h[who[i]])]) for i in range(len(y))])
    A, B = [], []
    for u in np.unique(who):
        ds = [d for d in np.unique(day[who == u]) if ((who == u) & (day == d)).sum() >= GC.DAY_MIN_ROWS]
        if not ds:
            continue
        m = np.array([c[(who == u) & (day == d)].mean() for d in ds])
        m = m - m.mean()
        cd = [int(cal[(who == u) & (day == d)][0]) for d in ds]
        for j in range(len(ds) - 1):
            if cd[j + 1] - cd[j] <= GC.ES_MAX_GAP:
                A.append(m[j]); B.append(m[j + 1])
    A, B = np.array(A), np.array(B)
    want = float((A * B).sum() / np.sqrt((A * A).sum() * (B * B).sum()))
    check("ES: observed r equals an independent hand recomputation", abs(got["ES_observed_r"] - want) < 1e-10
          and got["ES_n_pairs"] == len(A), f"r {got['ES_observed_r']:+.4f} pairs {got['ES_n_pairs']}")
    check("ES: the permutation baseline is negative (the centring's bias) with no day state",
          got["ES_perm_baseline"] < 0, f"baseline {got['ES_perm_baseline']:+.4f}")
    check("ES: a null world reads near 0", abs(got["ES_day_carry_r"]) < 0.03, f"{got['ES_day_carry_r']:+.4f}")
    p = GC.es_day_carry(*_world(np.random.default_rng(12), state_sd=0.6))
    check("ES: a planted AR(1) day state reads positive", p["ES_day_carry_r"] > 0.08, f"{p['ES_day_carry_r']:+.4f}")
    rep = GC.es_day_carry(who, day, cal, item, comp, y)
    check("ES: deterministic (a fixed stream, no global draw)", rep == got)
    st = np.random.get_state()[1].copy()
    GC.es_day_carry(who, day, cal, item, comp, y)
    check("ES: numpy's global stream untouched", np.array_equal(st, np.random.get_state()[1]))


if __name__ == "__main__":
    test_calendar()
    test_mf_hand_count()
    test_es_hand_and_floors()
    bad = [n for n, ok in RESULTS if not ok]
    print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} pass")
    sys.exit(1 if bad else 0)
