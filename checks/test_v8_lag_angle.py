"""V8_lag_Q_angle (D0053): V8_lag_Q = r1 / r0 as the angle atan2(r1, r0), with r1 and r0 kept.

    python3 checks/test_v8_lag_angle.py

Closed forms and constructed data: tan of the angle is the ratio on a positive r0; the angle is continuous through
r0 = 0, where the ratio has its pole; a ratio band maps to an angle band; a constructed design with r0 spread around 0
gives the ratio a heavy tail and NaNs, and the angle neither. Then v8_lag_ratios on constructed arrays. No world is
built, so no statistic of a run is printed. That no other key moves is the fast tier's IDENTITY.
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
import patterns as P  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def kurt(x):
    d = np.asarray(x, float) - np.mean(x)
    return float((d ** 4).mean() / (d ** 2).mean() ** 2 - 3)


def ang(r1, r0):
    return P.v8_lag_angle(r1, r0)["V8_lag_Q_angle"]


def test_closed_form():
    for q in (0.5, 0.89, 1.0, 1.05, 2.0, -0.3):
        check(f"tan(angle) = r1 / r0 on r0 > 0 (Q {q})", abs(np.tan(ang(0.4 * q, 0.4)) - q) < 1e-12)
    check("Q = 1 is pi / 4", abs(ang(0.3, 0.3) - np.pi / 4) < 1e-15)
    check("a ratio band (.89, 1.05) on r0 > 0 is (atan .89, atan 1.05)",
          abs(ang(0.89 * 0.2, 0.2) - np.arctan(0.89)) < 1e-12 and abs(ang(1.05 * 0.2, 0.2) - np.arctan(1.05)) < 1e-12)
    a = [ang(0.3, r0) for r0 in (1e-3, 1e-9, 0.0, -1e-9, -1e-3)]
    check("continuous through r0 = 0 (r1 > 0): about pi / 2 on both sides", max(abs(x - np.pi / 2) for x in a) < 0.01,
          " ".join(f"{x:.4f}" for x in a))
    check("the ratio has its pole there: r1 / r0 jumps from about +3e8 to -3e8", 0.3 / 1e-9 > 1e8 and 0.3 / -1e-9 < -1e8)
    lo, hi = P.V8_LAG_CUT, P.V8_LAG_CUT + 2 * np.pi
    pts = np.random.default_rng(1).uniform(-1, 1, (10_000, 2))
    aa = np.array([ang(x, y) for x, y in pts])
    check("the angle lies in [cut, cut + 2 pi)", aa.min() >= lo and aa.max() < hi)
    check("NaN in, NaN angle out (r1, r0 kept)", np.isnan(ang(float("nan"), 0.3)) and P.v8_lag_angle(0.2, float("nan"))["V8_lag_r1"] == 0.2)


def test_tails():
    # a constructed design: r0 spread around 0 (value carrying little or much competence information), r1 near Q r0
    rng = np.random.default_rng(2)
    n = 100_000
    r0 = rng.uniform(-0.05, 0.5, n)
    r1 = 0.9 * r0 + rng.normal(0, 0.03, n)
    q = np.where(np.abs(r0) > 1e-12, r1 / r0, np.nan)
    a = np.array([ang(x, y) for x, y in zip(r1, r0)])
    kq, ka = kurt(q[np.isfinite(q)]), kurt(a)
    check("constructed design: the ratio is heavy-tailed, the angle is not, and neither has NaNs here",
          kq > 100 and abs(ka) < 10 and np.isfinite(a).all(), f"excess kurtosis ratio {kq:.0f}, angle {ka:.2f}")


def test_v8_lag_ratios():
    rng = np.random.default_rng(4)
    n = 2000
    pre = rng.standard_normal(n)
    v8 = {"value_y2": 0.4 * pre + rng.standard_normal(n), "value_end": 0.35 * pre + rng.standard_normal(n)}
    post = pre + rng.standard_normal(n)
    out = P.v8_lag_ratios(v8, pre, post)
    r1, r0 = P.corr(v8["value_end"], pre), P.corr(v8["value_y2"], pre)
    check("v8_lag_ratios keeps V8_lag_Q and V8_lag_Q_end and adds the angle, r1 and r0",
          set(out) == {"V8_lag_Q", "V8_lag_Q_end", "V8_lag_Q_angle", "V8_lag_r1", "V8_lag_r0"})
    check("r1, r0 are the correlations V8_lag_Q divides", out["V8_lag_r1"] == r1 and out["V8_lag_r0"] == r0
          and out["V8_lag_Q"] == r1 / r0)
    check("tan(V8_lag_Q_angle) = V8_lag_Q (r0 > 0 here)", abs(np.tan(out["V8_lag_Q_angle"]) - out["V8_lag_Q"]) < 1e-12)


test_closed_form()
test_tails()
test_v8_lag_ratios()
bad = [n for n, ok in RESULTS if not ok]
print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} pass")
sys.exit(1 if bad else 0)
