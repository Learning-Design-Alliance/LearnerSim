"""Box and band arithmetic for OpenProofsRanges.lean, with Z3 (the formal screen's tool for it).

Constants stay symbolic; each region below is the set of constant values on which a proved condition holds, intersected
with the judgement box constants.yaml records (`range`). Inputs measured from the code are passed in as intervals; no
target value or sealed band is read. Prints the regions; `--check` asserts them (run by test_open_proofs_signs.py).

    python3 formal/supports/tests/z3_constant_ranges.py [--check]
"""
from __future__ import annotations

import sys
from fractions import Fraction as F

import z3

# constants.yaml judgement boxes (range low, high)
HT_BOX, ET_BOX = (F(15, 100), F(60, 100)), (F(75, 1000), F(30, 100))
KS_BOX = (F(75, 1000), F(30, 100))                      # KAPPA_SELF
NEED0_BOX, P_BOX, ELEM_BOX, MS_BOX = (F(-1, 2), F(1, 2)), (F(1, 2), F(2)), (F(1, 4), F(1)), (F(-1), F(0))
RHO_SELF = F(1, 10)
# measured from the code (test_failure_attribution_shares; two seeds): p_a / p_e for a failure
R_ATTR = (F(57, 100), F(65, 100))
# DV1_r_maths_verbal's band, read at run time from model/target-ages.json (an unsealed entry), and an error ratio up to
# 1 (reliability 1/2)
SM_MAX = F(1)


def _dv1_band():
    import json
    import re
    from pathlib import Path
    e = json.loads((Path(__file__).resolve().parents[3] / "model" / "target-ages.json").read_text())["DV1_r_maths_verbal"]
    assert "band" in e and "band" not in e.get("sealed_fields", [])
    lo, hi = re.findall(r"\.\d+", e["band"])[:2]
    return F(lo), F(hi)


RHO_BAND = _dv1_band()


def q(x):
    return z3.RealVal(str(x.numerator)) / z3.RealVal(str(x.denominator))


def opt(goal, maximize, cons):
    o = z3.Optimize()
    o.add(*cons)
    h = o.maximize(goal) if maximize else o.minimize(goal)
    assert o.check() == z3.sat
    v = o.upper(h) if maximize else o.lower(h)
    return F(str(v.as_fraction())) if z3.is_rational_value(v) else v


def help_eff():
    """postError_nonneg_needs: a non-negative cross-day post-error change needs p_e EFF_TAU >= p_a HELP_TAU."""
    HT, ET, r = z3.Reals("HT ET r")
    box = [HT >= q(HT_BOX[0]), HT <= q(HT_BOX[1]), ET >= q(ET_BOX[0]), ET <= q(ET_BOX[1])]
    out = {}
    for name, rr in (("for every measured ratio", R_ATTR[1]), ("for some measured ratio", R_ATTR[0])):
        cons = box + [ET >= q(rr) * HT]
        out[name] = dict(HT_max=opt(HT, True, cons), ET_min=opt(ET, False, cons))
    s = z3.Solver()
    s.add(HT == q(F(3, 10)), ET == q(F(15, 100)), r >= q(R_ATTR[0]), r <= q(R_ATTR[1]), ET >= r * HT)
    out["defaults admissible for a non-negative change"] = s.check() == z3.sat
    return out


def contrast():
    """contrast_crossPath_neg_iff with no general factor: a negative far path needs A / a > rho sm / (1 + sm - rho^2).
    V8E2 form: A / a = V8E2_A / (1 + V8E2_A - V8E2_C); base form (V8E2 0): A / a = KAPPA_SELF / (RHO_SELF + KAPPA_SELF)."""
    rho, sm, t = z3.Reals("rho sm t")
    cons = [rho >= q(RHO_BAND[0]), rho <= q(RHO_BAND[1]), sm >= 0, sm <= q(SM_MAX), t * (1 + sm - rho * rho) == rho * sm]
    tmax = opt(t, True, cons)
    tmax_f = F(tmax) if isinstance(tmax, F) else None
    A = z3.Real("A")
    s = z3.Solver()                     # V8E2_A at or below tmax / (1 - tmax) fails somewhere in the box (V8E2_C 0)
    s.add(A > 0, A / (1 + A) <= q(tmax_f))
    k = z3.Real("k")
    s2 = z3.Solver()                    # is any KAPPA_SELF in its box below the threshold anywhere in the band box?
    s2.add(k >= q(KS_BOX[0]), k <= q(KS_BOX[1]), *cons, k / (q(RHO_SELF) + k) <= t)
    return dict(threshold_max=tmax_f, V8E2_A_min=tmax_f / (1 - tmax_f), KAPPA_SELF_min=RHO_SELF * tmax_f / (1 - tmax_f),
                KAPPA_SELF_box_all_admissible=(s2.check() == z3.unsat))


def autonomy():
    """autGap_pos_iff: in an elementary class (offer AUT_ELEM) a gap opens at puberty p iff AUT_NEED0 + AUT_P p >
    AUT_ELEM. The form's claim 'none before onset (p <= 1/2), some at full puberty (p -> 1)' and a worse fit after the
    move (AUT_MS < AUT_ELEM) give a region."""
    n0, P, E, M = z3.Reals("n0 P E M")
    box = [n0 >= q(NEED0_BOX[0]), n0 <= q(NEED0_BOX[1]), P >= q(P_BOX[0]), P <= q(P_BOX[1]),
           E >= q(ELEM_BOX[0]), E <= q(ELEM_BOX[1]), M >= q(MS_BOX[0]), M <= q(MS_BOX[1])]
    claim = [n0 + P / 2 <= E, n0 + P > E, M < E]
    cons = box + claim
    out = {}
    for name, var in (("AUT_NEED0", n0), ("AUT_P", P), ("AUT_ELEM", E), ("AUT_MS", M)):
        out[name] = (opt(var, False, cons), opt(var, True, cons))
    s = z3.Solver()
    s.add(n0 == 0, P == 1, E == q(F(1, 2)), M == q(F(-1, 2)), *claim)
    out["defaults in region"] = s.check() == z3.sat
    s = z3.Solver()
    s.add(*box, M >= E)
    out["AUT_MS < AUT_ELEM binds in the box"] = s.check() == z3.sat
    return out


def fmt(x):
    return f"{float(x):.4g}" if isinstance(x, F) else str(x)


def main(check=False):
    he, co, au = help_eff(), contrast(), autonomy()
    print("HELP_TAU, EFF_TAU (non-negative cross-day post-error change):")
    for k, v in he.items():
        print(" ", k, {kk: fmt(vv) for kk, vv in v.items()} if isinstance(v, dict) else v)
    print("contrast loading (negative far path):", {k: fmt(v) for k, v in co.items()})
    print("autonomy constants:", {k: (tuple(fmt(x) for x in v) if isinstance(v, tuple) else v) for k, v in au.items()})
    if check:
        assert he["for every measured ratio"]["HT_max"] == F(30, 100) / R_ATTR[1]
        assert he["defaults admissible for a non-negative change"] is False
        assert co["KAPPA_SELF_box_all_admissible"] and co["V8E2_A_min"] < F(4, 10)
        assert co["threshold_max"] == RHO_BAND[1] * SM_MAX / (1 + SM_MAX - RHO_BAND[1] ** 2)
        assert au["defaults in region"] and not au["AUT_MS < AUT_ELEM binds in the box"]
    return he, co, au


if __name__ == "__main__":
    main("--check" in sys.argv)
