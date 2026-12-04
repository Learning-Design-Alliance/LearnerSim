"""M1_prevail_share and M1_prevail_logratio (D0052): M1_prevail_ratio's comparison without its pole.

    python3 checks/test_m1_prevail_bounded.py

Closed forms and constructed counts check each key; constructed seeds (binomial counts at small expected numbers)
show the tail the ratio has and the two forms do not; a built world (N 200, 90 days) checks the keys against the run's
own M1_prevail_right and M1_prevail_wrong. Prints pass or fail and constructed quantities only: no statistic of a built
world is printed. That no other key moves is the fast tier's IDENTITY.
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
import world as W  # noqa: E402

RESULTS = []


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


def kurt(x):
    x = np.asarray(x, float)
    d = x - x.mean()
    return float((d ** 4).mean() / (d ** 2).mean() ** 2 - 3)


def test_closed_form():
    k = P.m1_prevail_bounded(6, 2)
    check("share = 6 / 8", k["M1_prevail_share"] == 0.75)
    check("logratio = log(6.5 / 2.5)", abs(k["M1_prevail_logratio"] - np.log(6.5 / 2.5)) < 1e-15)
    check("ratio = share / (1 - share) wherever wrong > 0",
          all(abs(r / w - P.m1_prevail_bounded(r, w)["M1_prevail_share"] / (1 - P.m1_prevail_bounded(r, w)["M1_prevail_share"])) < 1e-12
              for r in range(0, 9) for w in range(1, 9)))
    k0 = P.m1_prevail_bounded(0, 0)
    check("no settled mixed pair: share NaN, logratio 0", np.isnan(k0["M1_prevail_share"]) and k0["M1_prevail_logratio"] == 0.0)
    check("wrong 0: share 1, logratio finite", P.m1_prevail_bounded(5, 0)["M1_prevail_share"] == 1.0
          and np.isfinite(P.m1_prevail_bounded(5, 0)["M1_prevail_logratio"]))
    check("logratio is antisymmetric: swapping right and wrong flips its sign",
          all(abs(P.m1_prevail_bounded(r, w)["M1_prevail_logratio"] + P.m1_prevail_bounded(w, r)["M1_prevail_logratio"]) < 1e-12
              for r in range(6) for w in range(6)))


def test_tails():
    # a constructed design: each run's expected counts drawn over a range, as the search's design varies the constants;
    # where few mixed pairs settle wrong, the ratio jumps by whole units (its pole); the share is bounded
    rng = np.random.default_rng(3)
    n = 200_000
    lam_r, lam_w = np.exp(rng.uniform(np.log(2), np.log(40), n)), np.exp(rng.uniform(np.log(0.2), np.log(20), n))
    r, w = rng.poisson(lam_r), rng.poisson(lam_w)
    ratio = r / np.maximum(w, 1)
    ok = r + w > 0
    share = r[ok] / (r[ok] + w[ok])
    lr = np.log((r + 0.5) / (w + 0.5))
    kr, ks, kl = kurt(ratio), kurt(share), kurt(lr)
    iqr = lambda x: np.subtract(*np.percentile(x, [75, 25]))
    tail = lambda x: float(np.mean(np.abs(x - np.median(x)) > 4 * iqr(x)))
    check("constructed design: the ratio is heavy-tailed, the share and the log ratio are not",
          kr > 2 and abs(ks) < 1 and abs(kl) < 1 and tail(share) < tail(ratio) and tail(lr) < tail(ratio),
          f"excess kurtosis ratio {kr:.1f}, share {ks:.2f}, logratio {kl:.2f}; beyond 4 IQR: ratio {tail(ratio):.4f}, "
          f"share {tail(share):.4f}, logratio {tail(lr):.4f}")
    check("the share stays in [0, 1]", share.min() >= 0 and share.max() <= 1)


def test_built_world():
    w = W.build(0)
    for _ in range(90):
        W.school_day(w)
    out = P.m1_m2_discussion(w)
    r, wr = out["M1_prevail_right"], out["M1_prevail_wrong"]
    check("the keys sit beside M1_prevail_ratio", all(k in out for k in ("M1_prevail_share", "M1_prevail_logratio", "M1_prevail_ratio")))
    check("M1_prevail_share is the run's right / (right + wrong)",
          (out["M1_prevail_share"] == r / (r + wr)) if r + wr else np.isnan(out["M1_prevail_share"]))
    check("M1_prevail_logratio is the run's log((right + .5) / (wrong + .5))",
          out["M1_prevail_logratio"] == float(np.log((r + 0.5) / (wr + 0.5))))


test_closed_form()
test_tails()
test_built_world()
bad = [n for n, ok in RESULTS if not ok]
print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} pass")
sys.exit(1 if bad else 0)
