"""model/claim_layer.py: planted chances come back, bad input is refused, and LearnerSim runs without it.

    python3 checks/test_claim_layer.py
"""
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import claim_layer as C  # noqa: E402

RESULTS = []


def check(name, ok):
    RESULTS.append(bool(ok))
    print(f"{'PASS' if ok else 'FAIL'}  {name}")


def reads(n, seed):
    r = np.random.default_rng(seed)
    a = r.integers(1, 20, n)
    m = a + r.integers(0, 200, n)
    e3 = r.uniform(.3, .97, n)
    return {"e3": e3, "claimed": e3 > .85, "n": a, "right": r.binomial(a, e3), "last3": r.binomial(np.minimum(a, 3), e3), "helped": r.binomial(a, .1),
            "gap": r.exponential(10, n) + .5, "skill": r.uniform(.3, .95, n), "all_n": m, "all_right": r.binomial(m, .7)}


def planted(d, by_skill=.8):
    return C._expit(-.6 + .7 * C._logit(d["e3"]) + by_skill * (C._logit(d["skill"]) - .6) - .3 * (np.log1p(d["gap"]) - 2))


def raises(kind, f):
    try:
        f()
    except kind:
        return True
    return False


def test_recovery():
    r = np.random.default_rng(1)
    a, b = reads(40000, 2), reads(20000, 3)
    f = C.ClaimLayer(a, r.random(40000) < planted(a))
    miss = lambda p, d: np.abs(p - planted(d)).mean()  # noqa: E731
    check("new reads get their planted chance, within .01 on average", miss(f(b), b) < .01)
    check("E3's own print misses it by more than .10", miss(b["e3"], b) > .10)
    g = C.ClaimLayer(a, r.random(40000) < planted(a, 0))
    check("a skill rate that does not matter gets no weight, and one that does gets some", abs(g.b[7]) < .05 < .3 < f.b[7])
    later = f({**b, "gap": b["gap"] + 30})
    check("a longer break lowers the chance on every read when it was planted to", (later < f(b)).all())


def test_order_and_repeat():
    a = reads(3000, 4)
    y = (np.random.default_rng(5).random(3000) < planted(a)).astype(int)
    f, i = C.ClaimLayer(a, y), np.random.default_rng(6).permutation(3000)
    g = C.ClaimLayer({k: v[i] for k, v in a.items()}, y[i])
    check("the order of the reads does not matter", np.allclose(f.b, g.b, atol=1e-9))
    b = {k: v[:7] for k, v in a.items()}
    check("a read's chance does not depend on the others printed with it", np.array_equal(f(a)[:7], f(b)))


def test_refusals():
    a = reads(200, 7)
    y = np.arange(200) % 2
    few = {k: v[:99] for k, v in a.items()}
    check("99 later answers are too few", raises(ValueError, lambda: C.ClaimLayer(few, y[:99])))
    check("outcomes all alike are refused", raises(ValueError, lambda: C.ClaimLayer(a, np.ones(200))))
    for k, v in (("n", 0), ("gap", -1.), ("right", 99), ("e3", np.nan), ("last3", 4)):
        check(f"{k} = {v} is refused", raises(ValueError, lambda: C.ClaimLayer({**a, k: np.full(200, v)}, y)))
    check("a fit that has not settled raises", raises(RuntimeError, lambda: C.ClaimLayer(a, y, steps=1)))


def test_skill_rate():
    p = C.skill_rate([0, 0, 0, 1], [1, 1, 0, 0], 3)
    check("a skill's rate is drawn toward the overall share, which an unseen skill gets", np.allclose(p, [4.5 / 8, 2.5 / 6, .5]))


def test_off():
    users = [p.name for p in (ROOT / "model").rglob("*.py") if p.name != "claim_layer.py" and "claim_layer" in p.read_text()]
    check("no model code uses the layer", users == [])


if __name__ == "__main__":
    test_recovery(), test_order_and_repeat(), test_refusals(), test_skill_rate(), test_off()
    print(f"{sum(RESULTS)} of {len(RESULTS)} pass")
    sys.exit(not all(RESULTS))
