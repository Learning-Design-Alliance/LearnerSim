"""M3_qw and its companions (D0050): the matched readout of M3_pairs, read from the pairs' answers with no draw.

    python3 checks/test_m3_qw.py

Constructed answers check each key against its definition; a built world (N 200, 90 school days) checks that the keys
are read from the same discussion M3_pairs reads, through the identity that ties them: the change in wrong answers over
the paired learners is mixed pairs ending wrong, less mixed pairs ending right, less twice the both-wrong pairs reaching
right. Prints pass or fail only: no statistic of a built world is printed. That no other key moves is the fast tier's
IDENTITY (and the pull request's comparison on a second spent seed).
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


def test_constructed():
    T, F = True, False
    #          mixed->wrong  mixed->right  mixed->right  both wrong->right  both wrong stays  both right stays
    ya = np.array([T, F, T, F, F, T])
    yb = np.array([F, T, F, F, F, T])
    na = np.array([F, T, T, T, F, T])
    nb = np.array([F, T, T, T, F, T])
    n = P.m3_pair_counts(ya, yb, na, nb)
    check("counts on constructed pairs", n == {"mixed": 3, "mixed_wrong": 1, "mixed_right": 2, "pairs": 6,
                                                 "both_wrong": 2, "both_wrong_right": 1}, str(n))
    k = P.m3_qw_keys(n)
    check("M3_qw = mixed pairs ending wrong / mixed pairs", k["M3_qw"] == 1 / 3)
    check("M3_qw_settled = wrong / (wrong + right) among mixed pairs", k["M3_qw_settled"] == 1 / 3)
    check("M3_p_mixed = mixed / pairs", k["M3_p_mixed"] == 0.5)
    check("M3_coconstruct = both-wrong pairs ending right / both-wrong pairs", k["M3_coconstruct"] == 0.5)
    check("M3_n_mixed is the count", k["M3_n_mixed"] == 3 and isinstance(k["M3_n_mixed"], int))
    # an unsettled mixed pair (possible in the source, never in world.discuss_pairs) leaves M3_qw_settled apart
    n2 = P.m3_pair_counts(np.array([T, T]), np.array([F, F]), np.array([T, F]), np.array([F, F]))
    k2 = P.m3_qw_keys(n2)
    check("an unsettled mixed pair counts in M3_qw's denominator only", k2["M3_qw"] == 0.5 and k2["M3_qw_settled"] == 1.0)
    k0 = P.m3_qw_keys(P.m3_pair_counts(np.array([T]), np.array([T]), np.array([T]), np.array([T])))
    check("no mixed or both-wrong pair: NaN, not 0", np.isnan(k0["M3_qw"]) and np.isnan(k0["M3_coconstruct"])
          and np.isnan(k0["M3_qw_settled"]) and k0["M3_p_mixed"] == 0.0)
    # the band derivation's identity (settled pairs): change in wrong answers = mixed (2 q_w - 1) - 2 x both-wrong x c
    dw = n["mixed_wrong"] - n["mixed_right"] - 2 * n["both_wrong_right"]
    check("change in wrong answers = mixed (2 q_w - 1) - 2 both_wrong c",
          abs(dw - (3 * (2 * k["M3_qw"] - 1) - 2 * 2 * k["M3_coconstruct"])) < 1e-12, f"dw {dw}")


def test_built_world():
    w = W.build(0)
    for _ in range(90):
        W.school_day(w)
    seen = []
    orig = W.discuss_pairs

    def rec(b, a_, b_, item, y, c):
        na, nb = orig(b, a_, b_, item, y, c)
        seen.append((y[a_].copy(), y[b_].copy(), na.copy(), nb.copy()))
        return na, nb

    W.discuss_pairs = rec
    try:
        out = P.m3_central(w)
    finally:
        W.discuss_pairs = orig
    keys = ("M3_qw", "M3_qw_settled", "M3_p_mixed", "M3_coconstruct", "M3_n_mixed")
    check("m3_central emits the five keys beside M3_pairs", all(k in out for k in keys) and "M3_pairs" in out)
    ya, yb, na, nb = (np.concatenate([s[i] for s in seen]) for i in range(4))
    n = P.m3_pair_counts(ya, yb, na, nb)
    check("the keys are read from the pairs arm's discussions (the only arm that calls discuss_pairs)",
          len(seen) > 0 and P.m3_qw_keys(n) == {k: out[k] for k in keys})
    check("some mixed pairs on trap items", out["M3_n_mixed"] > 0)
    check("mixed pairs always settle in the simulator: M3_qw == M3_qw_settled", out["M3_qw"] == out["M3_qw_settled"])
    check("shares lie in [0, 1]", all(0 <= out[k] <= 1 for k in keys[:4] if not np.isnan(out[k])))
    dw = int((~na & ~nb).sum() * 2 + (na ^ nb).sum()) - int((~ya).sum() + (~yb).sum())
    check("wrong-answer change over pairs = mixed->wrong - mixed->right - 2 x both-wrong->right",
          dw == n["mixed_wrong"] - n["mixed_right"] - 2 * n["both_wrong_right"])


test_constructed()
test_built_world()
bad = [n for n, ok in RESULTS if not ok]
print(f"{len(RESULTS) - len(bad)} of {len(RESULTS)} pass")
sys.exit(1 if bad else 0)
