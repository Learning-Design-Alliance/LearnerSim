"""The #422 diagnostics (D0065): belonging year to year and effort within a sitting, each against constructed data.

    python3 checks/test_r422_diagnostics.py

No world is built: the fast tier checks the other half, that no existing statistic moved (IDENTITY) and the reference
gains only these keys. Prints pass or fail per test and the constructed data's quantities only.
"""
import os
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import patterns as P  # noqa: E402
import world as W  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def _ortho(n, k, seed):
    """k centred, orthonormal columns of length n: correlations built from them are exact."""
    x = np.random.default_rng(seed).standard_normal((n, k))
    q, _ = np.linalg.qr(x - x.mean(0))
    return q.T


def _weeks(s1, s2, junk):
    """Weekly records whose second-half means are s1 (year 1) and s2 (year 2); first halves hold junk."""
    out = []
    for d in range(0, W.SCHOOL_DAYS, 5):
        y2 = d >= W.SUMMER_AT
        late = d >= (W.SUMMER_AT + (W.SCHOOL_DAYS - W.SUMMER_AT) // 2 if y2 else W.SUMMER_AT // 2)
        out.append((d, (s2 if y2 else s1) if late else junk))
    return out


def test_beta_partial():
    """Within-class z-scores pooled: the coefficient equals the closed-form partial from the pooled within-class
    correlations, is unchanged by class offsets and class-specific positive scales, and keeps the planted sign."""
    rng = np.random.default_rng(1)
    n, k = 600, 20
    cls = np.repeat(np.arange(k), n // k)
    a = rng.standard_normal(n)
    b = 0.5 * a + rng.standard_normal(n)
    for sign in (1, -1):
        y = sign * 0.3 * b + 0.6 * a + rng.standard_normal(n)
        z = [P._zc(v, cls) for v in (y, b, a)]
        r = np.corrcoef(z)
        want = (r[0, 1] - r[0, 2] * r[1, 2]) / (1 - r[1, 2] ** 2)
        got = P.r422_belonging(cls, _weeks(a, a, a), b, b, a, y)["bel_next_ach_beta"]
        off, sc = rng.normal(0, 5, k)[cls], rng.uniform(0.5, 3, k)[cls]
        got2 = P.r422_belonging(cls, _weeks(a, a, a), b * sc + off, b, a * sc - off, y * sc + 2 * off)[
            "bel_next_ach_beta"]
        check(f"bel_next_ach_beta: closed-form partial, sign {sign:+d}", abs(got - want) < 1e-10 and np.sign(got) == sign,
              f"want {want:+.6f} got {got:+.6f}")
        check(f"bel_next_ach_beta: invariant to class offsets and scales, sign {sign:+d}", abs(got2 - got) < 1e-10)


def test_resid_stability():
    """Orthonormal parts: bel1 = 2 s1 + u, bel2 = 3 s2 + .6 u + .8 v, plus class offsets. After class-demeaning and
    residualising on each year's standing the r is .6 exactly; raw r is the closed form; first-half weeks are ignored."""
    n, k = 400, 16
    cls = np.repeat(np.arange(k), n // k)
    # orthonormal vectors orthogonal to every class indicator: the class demeaning leaves them unchanged
    x = np.random.default_rng(2).standard_normal((n, 4))
    x -= (np.add.reduceat(x, np.arange(0, n, n // k)) / (n // k))[cls]
    q, _ = np.linalg.qr(x)
    s1, s2, u, v = q.T
    off = np.random.default_rng(3).normal(0, 4, k)[cls]
    b1, b2 = 2 * s1 + u + off, 3 * s2 + 0.6 * u + 0.8 * v - off
    junk = np.random.default_rng(4).standard_normal(n) * 10
    res = P.r422_belonging(cls, _weeks(s1, s2, junk), b1, b2, s1, s2)
    check("bel_resid_stability_1y: .6 from orthonormal parts", abs(res["bel_resid_stability_1y"] - 0.6) < 1e-10,
          f"got {res['bel_resid_stability_1y']:.12f}")
    raw = 0.6 / np.sqrt(5 * 10)  # cov(2 s1 + u, 3 s2 + .6 u + .8 v) = .6; variances 5 and 10
    check("bel_raw_stability_1y: closed form .6 / sqrt(50)", abs(res["bel_raw_stability_1y"] - raw) < 1e-10)
    res2 = P.r422_belonging(cls, _weeks(s2, s1, junk), b1, b2, s1, s2)
    check("standing: each year's own second half is used (swapping the years changes the reading)",
          abs(res2["bel_resid_stability_1y"] - 0.6) > 0.05)


def _log(rows):
    keys = ("learner", "day", "domain", "item", "rt", "correct")
    return {k: np.array([r[i] for r in rows]) for i, k in enumerate(keys)}


def _hand(lg, frac, cap=10.0, min_n=5):
    """An independent loop over dicts: thresholds, sittings, eligibility, centring and the pooled r."""
    m = lg["domain"] == W.MATHS
    tot, cnt = defaultdict(float), defaultdict(int)
    for it, rt in zip(lg["item"][m], lg["rt"][m]):
        tot[it] += rt
        cnt[it] += 1
    sits = defaultdict(list)
    for l, d, it, rt, c in zip(lg["learner"][m], lg["day"][m], lg["item"][m], lg["rt"][m], lg["correct"][m]):
        sits[(l, d)].append((rt < min(frac * tot[it] / cnt[it], cap), c))
    per = defaultdict(list)
    for (l, d), xs in sits.items():
        un = [c for r, c in xs if not r]
        if len(xs) >= min_n and un:
            per[l].append((sum(r for r, _ in xs) / len(xs), sum(un) / len(un)))
    cs, ca = [], []
    for l, xs in per.items():
        if len(xs) >= 2:
            ms, ma = np.mean([s for s, _ in xs]), np.mean([a for _, a in xs])
            cs += [s - ms for s, _ in xs]
            ca += [a - ma for _, a in xs]
    return np.corrcoef(cs, ca)[0, 1], len(cs)


def test_rapid():
    """A constructed log: 40 learners, 6 days, items with mean response times 20 s (NT10 threshold 2 s) and 300 s
    (capped at 10 s); verbal rows, a 4-attempt sitting and one-sitting learners are excluded. The coupling equals an
    independent hand count, the planted negative sign holds, and with no rapid attempt the key is NaN with 0 varying."""
    rng = np.random.default_rng(5)
    rows = []
    for l in range(40):
        for d in range(6 if l < 36 else 1):
            p_rapid = rng.uniform(0, 0.6)
            for j in range(8 if not (l == 0 and d == 0) else 4):
                it = j % 2
                rapid = rng.random() < p_rapid
                mean_rt = 20.0 if it == 0 else 300.0
                rt = rng.uniform(0.2, 1.5) if rapid else rng.uniform(15, 25) * mean_rt / 20
                c = float(rng.random() < (0.1 if rapid else 0.9 - 0.8 * p_rapid))
                rows.append((l, d, W.MATHS, it, rt, c))
            rows.append((l, d, W.VERBAL, 0, 0.1, 0.0))  # verbal: ignored
    lg = _log(rows)
    out = P.r422_rapid(lg)
    want, n_el = _hand(lg, 0.10)
    check("sitting_rapid_acc_coupling: equals the hand count", abs(out["sitting_rapid_acc_coupling"] - want) < 1e-10,
          f"want {want:+.6f} got {out['sitting_rapid_acc_coupling']:+.6f}")
    check("sitting_rapid_acc_coupling: planted negative", out["sitting_rapid_acc_coupling"] < -0.3)
    check("sitting_rapid_n_eligible: equals the hand count", out["sitting_rapid_n_eligible"] == n_el, f"{n_el}")
    m = lg["domain"] == W.MATHS
    check("sitting_rapid_share: maths rows only", abs(out["sitting_rapid_share"] - (lg["rt"][m] < 1.6).mean()) < 0.02)
    want30, _ = _hand(lg, 0.30)
    check("NT30 variant: equals the hand count", abs(out["sitting_rapid_acc_coupling_nt30"] - want30) < 1e-10)
    lg2 = dict(lg)
    lg2["rt"] = np.where(lg["domain"] == W.MATHS, 50.0 + lg["item"], lg["rt"])
    out2 = P.r422_rapid(lg2)
    check("no rapid attempt: NaN, 0 varying, share 0", np.isnan(out2["sitting_rapid_acc_coupling"])
          and out2["sitting_rapid_n_varying"] == 0 and out2["sitting_rapid_share"] == 0)
    check("cap: an item with mean 300 s has a 10 s threshold, not 30 s",
          abs(P.r422_rapid(lg)["sitting_rapid_share_nt30"] - _share(lg, 0.30)) < 1e-12)


def _share(lg, frac, cap=10.0):
    m = lg["domain"] == W.MATHS
    it, rt = lg["item"][m], lg["rt"][m]
    mean = {i: rt[it == i].mean() for i in np.unique(it)}
    return float(np.mean([r < min(frac * mean[i], cap) for i, r in zip(it, rt)]))


for t in (test_beta_partial, test_resid_stability, test_rapid):
    t()
n_ok = sum(ok for _, ok in RESULTS)
print(f"{n_ok} of {len(RESULTS)} pass")
sys.exit(0 if n_ok == len(RESULTS) else 1)
