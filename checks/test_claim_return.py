"""model/claim_return.py: the average is the one asked for, single claims are refused, and LearnerSim runs without it.

    python3 checks/test_claim_return.py
"""
import re
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import claim_reader as CR  # noqa: E402
import claim_return as C  # noqa: E402
import estimator as ES  # noqa: E402

RESULTS = []


def check(name, ok):
    RESULTS.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}")


def raises(f, says=""):
    try:
        f()
    except ValueError as e:
        return says in str(e)
    return False


def rows(n=1200, seed=1):
    r = np.random.default_rng(seed)
    curves = {c: CR.Domain4PL(r.uniform(.6, 2, 6), r.normal(0, 1, 6), r.uniform(0, .25, 6), r.uniform(.85, 1, 6)) for c in range(3)}
    k = r.integers(0, 3, n)
    return curves, {"s": r.normal(2, .8, n), "v": r.uniform(.02, 1.2, n), "k": k, "days": r.choice([1., 7., 28., 90.], n), "claimed": r.random(n) < .7}


GAP = np.r_[.1, np.full(ES.GAP_NP - 1, .05)]                # a step of .1 and a dose that grows with the days away
NONE = np.zeros(ES.GAP_NP)


def by_hand(curves, d, gap):
    """The same average by a fine sum over each claim's Gaussian, row by row."""
    z = np.linspace(-9, 9, 6001)
    w = np.exp(-z * z / 2)
    w /= w.sum()
    return np.mean([(curves[int(c)].score(s - (ES.gap_at(gap, t) if t > 0 else 0.) + np.sqrt(v) * z) * w).sum()
                    for s, v, c, t, on in zip(d["s"], d["v"], d["k"], d["days"], d["claimed"]) if on])


def test_number():
    curves, d = rows()
    a = C.on_return(curves, **d, gap=GAP)
    check("the average equals a fine sum done row by row, to 1e-6", abs(a["expected"] - by_hand(curves, d, GAP)) < 1e-6)
    check("only claims are counted", a["claims"] == int(d["claimed"].sum()))
    moved = {**d, "s": np.where(d["claimed"], d["s"], -5.)}
    check("rows that are not claims do not move it", C.on_return(curves, **moved, gap=GAP) == a)
    r = np.random.default_rng(3).permutation(len(d["s"]))
    check("the order of the rows does not matter", abs(C.on_return(curves, **{x: y[r] for x, y in d.items()}, gap=GAP)["expected"] - a["expected"]) < 1e-12)


def test_time_away():
    curves, d = rows()
    at = [C.on_return(curves, **{**d, "days": np.full(len(d["s"]), t)}, gap=GAP)["expected"] for t in (0., 1., 7., 28., 56., 365.)]
    check("under a term that grows with the days away, it falls with every longer absence", all(x > y for x, y in zip(at, at[1:])))
    bump = np.r_[.3, np.zeros(ES.GAP_NP - 1)]
    bump[4] = -.2                                           # a term that takes .3 off after a day and .1 after a week, as a fit can give
    day, week = (C.on_return(curves, **{**d, "days": np.full(len(d["s"]), t)}, gap=bump)["expected"] for t in (1., 7.))
    check("under a term that shrinks from a day to a week, it is higher after the week: the term is read as fitted", ES.gap_at(bump, 1.) > ES.gap_at(bump, 7.) and week > day)
    still = [C.on_return(curves, **{**d, "days": np.full(len(d["s"]), t)}, gap=NONE)["expected"] for t in (0., 28.)]
    check("with a term of zero, time away changes nothing", still[0] == still[1] == at[0])


def test_refusals():
    curves, d = rows()
    few = {**d, "claimed": np.arange(len(d["s"])) < C.LEAST - 1}
    check("fewer than LEAST claims are refused", raises(lambda: C.on_return(curves, **few, gap=GAP), "not a number for one claim"))
    enough = {**d, "claimed": np.arange(len(d["s"])) < C.LEAST}
    check("LEAST claims are enough", C.on_return(curves, **enough, gap=GAP)["claims"] == C.LEAST)
    check("no fitted term is refused", raises(lambda: C.on_return(curves, **d, gap=None), "your own learners"))
    one = C.on_return(curves, **d, gap=GAP)
    check("nothing it returns has a value a claim", set(one) == {"expected", "claims"} and all(np.ndim(x) == 0 for x in one.values()))
    for x, bad in (("v", -1.), ("days", -1.), ("s", np.nan), ("days", np.inf)):
        y = d[x].copy()
        y[5] = bad
        check(f"a row with {x} = {bad} is refused", raises(lambda y=y, x=x: C.on_return(curves, **{**d, x: y}, gap=GAP), "cannot be read"))
    check("a mass in place of True or False is refused", raises(lambda: C.on_return(curves, **{**d, "claimed": d["s"]}, gap=GAP), "True or False"))
    check("columns of different lengths are refused", raises(lambda: C.on_return(curves, **{**d, "k": d["k"][1:]}, gap=GAP), "one value a row"))


def test_off():
    users = [p.name for p in (ROOT / "model").rglob("*.py") if p.name != "claim_return.py" and re.search(r"^\s*(import|from) claim_return\b", p.read_text(encoding="utf-8"), re.M)]
    check("no model code imports it", users == [])


if __name__ == "__main__":
    test_number()
    test_time_away()
    test_refusals()
    test_off()
    print(f"{sum(RESULTS)} of {len(RESULTS)} pass")
    sys.exit(0 if all(RESULTS) else 1)
