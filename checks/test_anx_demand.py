"""The anxiety x item-demand switch (ANX_DEMAND): its invariants as property tests on the simulator's own code.

    python3 checks/test_anx_demand.py

Needs hypothesis (checks/requirements-spec.txt). Builds worlds of N 200 from seed 0 or 1 (under a minute in all).
Off-identity is checks/test_anx_demand_identity.py; the fast tier's IDENTITY holds the off run to the release reference.
The invariants, each a test below:

  I1  zero strength, no effect: with ANX_DC and ANX_DC2 at 0 the answer term is exactly 0 for every anxiety and demand;
      with ANX_OMIT_P 0 the omission chance is exactly 0; with ANX_O and ANX_DO at 0 it is ANX_OMIT_P for everyone.
  I2  centred: the answer term's mean over anxiety ~ N(0, 1) is 0 at every demand (Gauss-Hermite, exact for the
      quadratic), and on a fixed form each learner's sum of the term over the sitting's items is 0 (the sitting's mean
      logit is unchanged); demand_z has mean 0 and SD 1 for any non-constant set of difficulties.
  I3  monotone: with ANX_DC2 0 and ANX_DC < 0, on a harder-than-average item (dz > 0) the term falls as anxiety rises,
      on an easier one it rises, and its size grows with |dz|; with ANX_DC2 the term's anxiety slope is
      (ANX_DC + 2 ANX_DC2 a) dz (finite differences), so it is monotone in anxiety wherever that has one sign.
  I4  probabilities: across strengths and omission rates, every omission chance lies in [0, 1], every sitting's score
      in [0, 1], and no omitted response is scored correct (correct, wrong and omitted partition the responses).
  I5  omission monotone: with ANX_O > 0 the omission chance rises with anxiety at average demand; with ANX_DO > 0 it
      rises with demand for an anxious learner (a > 0) and falls for a calm one (a < 0).
  I6  the realised omission rate on a sitting matches the mean of anx_omit_p (binomial, 4 SE).
  I7  the main stream and every world array are as off after sittings on (the switch draws only from its own stream).
  I8  demand is difficulty less the cohort's mean ability on the item's component (item_cohort_ability), then
      standardised: what a test's observed item difficulty measures.
"""
import os
import sys
from pathlib import Path

import numpy as np
from hypothesis import given, settings, strategies as st, HealthCheck

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ.setdefault("OVERRIDE", "N_LEARNERS=200")
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import world as W  # noqa: E402

RESULTS = []
SET = dict(max_examples=25, deadline=None, suppress_health_check=list(HealthCheck))
FL = dict(allow_nan=False, allow_infinity=False)


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


class on:
    def __init__(self, **kw):
        self.kw = {"ANX_DEMAND": 1, **kw}

    def __enter__(self):
        self.old = {k: getattr(W, k) for k in self.kw}
        for k, v in self.kw.items():
            setattr(W, k, v)

    def __exit__(self, *a):
        for k, v in self.old.items():
            setattr(W, k, v)


@settings(**SET)
@given(st.floats(-4, 4, **FL), st.floats(-4, 4, **FL), st.floats(0.001, 0.5, **FL), st.floats(-1, 1, **FL))
def t_zero(a, dz, p, x):
    with on(ANX_DC=0.0, ANX_DC2=0.0, ANX_OMIT_P=0.0, ANX_O=x, ANX_DO=x):
        assert W.anx_answer_term(np.array(a), np.array(dz)) == 0.0, "I1: answer term not 0 at zero strength"
        assert W.anx_omit_p(np.array(a), np.array(dz)) == 0.0, "I1: omission chance not 0 with ANX_OMIT_P 0"
    with on(ANX_OMIT_P=p, ANX_O=0.0, ANX_DO=0.0):
        assert abs(W.anx_omit_p(np.array(a), np.array(dz)) - p) < 1e-12, "I1: omission depends on anxiety at 0 strength"


@settings(**SET)
@given(st.floats(-0.5, 0.5, **FL), st.floats(-0.5, 0.5, **FL), st.floats(-4, 4, **FL),
       st.lists(st.floats(-3, 3, **FL), min_size=3, max_size=30))
def t_centred(dc, dc2, dz, deltas):
    x, wq = np.polynomial.hermite_e.hermegauss(8)
    with on(ANX_DC=dc, ANX_DC2=dc2):
        m = (W.anx_answer_term(x, dz) * wq).sum() / wq.sum() if (dc or dc2) else 0.0
        assert abs(m) < 1e-10, f"I2: mean over anxiety {m}"
        d = np.array(deltas)
        if d.std() > 1e-6:
            z = W.demand_z(d)
            assert abs(z.mean()) < 1e-9 and abs(z.std() - 1) < 1e-9, "I2: demand_z not standardised"
            a = np.random.default_rng(0).standard_normal(7)[:, None]
            rows = np.asarray(W.anx_answer_term(a, z[None, :])) * np.ones((7, len(d)))
            assert np.abs(rows.sum(1)).max() < 1e-9, "I2: a learner's term does not sum to 0 over a form"


@settings(**SET)
@given(st.floats(-0.5, -1e-4, **FL), st.floats(0.05, 4, **FL), st.floats(-3, 3, **FL), st.floats(0.01, 2, **FL),
       st.floats(-0.3, 0.3, **FL))
def t_monotone(dc, dz, a, step, dc2):
    with on(ANX_DC=dc, ANX_DC2=0.0):
        f = W.anx_answer_term
        assert f(np.array(a + step), np.array(dz)) < f(np.array(a), np.array(dz)), "I3: harder item, more anxiety, not lower"
        assert f(np.array(a + step), np.array(-dz)) > f(np.array(a), np.array(-dz)), "I3: easier item, more anxiety, not higher"
        if abs(a) > 1e-6:
            assert abs(f(np.array(a), np.array(dz + step))) > abs(f(np.array(a), np.array(dz))), "I3: size not rising with |dz|"
    with on(ANX_DC=dc, ANX_DC2=dc2):
        h = 1e-5
        fd = (W.anx_answer_term(np.array(a + h), np.array(dz)) - W.anx_answer_term(np.array(a - h), np.array(dz))) / (2 * h)
        assert abs(fd - (dc + 2 * dc2 * a) * dz) < 1e-6, "I3: anxiety slope is not (ANX_DC + 2 ANX_DC2 a) dz"


WORLDS = {}


def world(seed):
    if seed not in WORLDS:
        w = W.build(seed)
        for _ in range(8):
            W.school_day(w)
        WORLDS[seed] = w
    return W.branch(WORLDS[seed])


@settings(max_examples=10, deadline=None, suppress_health_check=list(HealthCheck))
@given(st.integers(0, 1), st.floats(-0.5, 0.5, **FL), st.floats(-0.3, 0.3, **FL), st.floats(-1, 1, **FL),
       st.floats(-1, 1, **FL), st.floats(0.0, 0.6, **FL), st.sampled_from([None, 3]), st.sampled_from(["cr", "mc"]))
def t_probs(seed, dc, dc2, do, o, p, form, fmt):
    w = world(seed)
    with on(ANX_DC=dc, ANX_DC2=dc2, ANX_DO=do, ANX_O=o, ANX_OMIT_P=p):
        y, k = W.test_score(w, W.MATHS, form=form, fmt=fmt, raw=True)
        s = y.mean(1)
        assert ((s >= 0) & (s <= 1)).all(), "I4: a sitting's score outside [0, 1]"
        a = W.anx_trait(w)[:, None]
        po = W.anx_omit_p(a, np.random.default_rng(1).standard_normal((1, 40)) * 3)
        assert ((po >= 0) & (po <= 1)).all(), "I4: omission chance outside [0, 1]"
        if p > 0:
            assert not (y & w.anx_omit).any(), "I4: an omitted response scored correct"


@settings(**SET)
@given(st.floats(0.01, 1, **FL), st.floats(0.01, 1, **FL), st.floats(0.01, 0.5, **FL), st.floats(-3, 3, **FL),
       st.floats(0.05, 2, **FL), st.floats(0.05, 3, **FL))
def t_omit_monotone(o, do, p, a, step, dz):
    with on(ANX_O=o, ANX_DO=0.0, ANX_OMIT_P=p):
        assert W.anx_omit_p(np.array(a + step), np.array(0.0)) > W.anx_omit_p(np.array(a), np.array(0.0)), "I5: anxiety"
    with on(ANX_O=0.0, ANX_DO=do, ANX_OMIT_P=p):
        aa = abs(a) + 0.05
        assert W.anx_omit_p(np.array(aa), np.array(dz + step)) > W.anx_omit_p(np.array(aa), np.array(dz)), "I5: demand, a>0"
        assert W.anx_omit_p(np.array(-aa), np.array(dz + step)) < W.anx_omit_p(np.array(-aa), np.array(dz)), "I5: demand, a<0"


def t_rate():
    w = world(0)
    seen, orig = [], W.demand_z
    W.demand_z = lambda x: seen.append(orig(x)) or seen[-1]  # the sitting's demand, as test_score computes it
    try:
        with on(ANX_O=0.8, ANX_DO=0.5, ANX_OMIT_P=0.08):
            W.test_score(w, W.MATHS, n_items=400, form=11, raw=True)
            want = W.anx_omit_p(W.anx_trait(w)[:, None], seen[-1])
    finally:
        W.demand_z = orig
    omit, n = w.anx_omit, want.size
    got, exp = omit.mean(), want.mean()
    se = np.sqrt(np.sum(want * (1 - want))) / n
    return abs(got - exp) < 4 * se, f"omitted {got:.4f} against {exp:.4f} (SE {se:.4f})"


def t_demand():
    """Demand is difficulty less the cohort's mean ability on the item's component: an item on a component the cohort
    knows better reads easier at the same difficulty."""
    th = np.array([[0.1, 0.9], [0.3, 0.7]])
    k = np.array([[0, 1], [0, 1]])
    m, a = W.item_cohort_ability(th, k), W.ability(th)
    ok = np.allclose(m[:, 0], a[:, 0].mean()) and np.allclose(m[:, 1], a[:, 1].mean())
    return ok, "cohort mean ability per component"


def t_stream():
    a, b = world(1), world(1)
    W.test_score(a, W.MATHS, raw=True)
    with on(ANX_DC=-0.3, ANX_DC2=0.1, ANX_OMIT_P=0.1, ANX_O=0.5, ANX_DO=0.5):
        W.test_score(b, W.MATHS, raw=True)
    same = repr(a.rng.bit_generator.state) == repr(b.rng.bit_generator.state)
    arr = all(np.array_equal(v, getattr(b, k)) for k, v in vars(a).items()
              if isinstance(v, np.ndarray) and not k.startswith("anx"))
    return same and arr, "main stream and world arrays as off"


def main():
    for name, fn in (("I1 zero strength, no effect", t_zero), ("I2 centred", t_centred), ("I3 monotone", t_monotone),
                     ("I4 probabilities and the omitted partition", t_probs), ("I5 omission monotone", t_omit_monotone)):
        try:
            fn()
            check(name, True)
        except AssertionError as e:
            check(name, False, str(e))
    ok, note = t_rate()
    check("I6 realised omission rate", ok, note)
    ok, note = t_demand()
    check("I8 demand relative to the cohort", ok, note)
    ok, note = t_stream()
    check("I7 own stream only", ok, note)
    check("off is the default", W.ANX_DEMAND == 0 and W.ANX_OMIT_P == 0)
    bad = [n for n, ok in RESULTS if not ok]
    print(f"ANX_DEMAND INVARIANTS: {'PASS' if not bad else 'FAIL'} ({len(RESULTS) - len(bad)} of {len(RESULTS)})")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
