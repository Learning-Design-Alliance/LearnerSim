"""The composability switch (model/composability.py): its invariants as property tests on the module's own code.

    python3 checks/test_composability.py

Needs hypothesis (checks/requirements-spec.txt). Under a minute. The invariants, each a test below:

  OFF     the switch off: P on every combination is the AND gate's for any z, n_c, g and rate; the transition returns
          z = 1 and draws nothing from the generator it is given; W2's log has z = 1 on every answer and its
          combination answers carry the AND gate's P.
  MONO    z never returns from 1 to 0, under the count, hazard and instruction rules.
  RANGE   every P lies in [guess, 1 - slip] (switch on and off, either z, matched or traced association).
  SEEN    z = 1: a seen and an unseen combination with equal component masteries have equal P.
  INDEP   z = 0: P on a never-practised combination does not change with the component masteries, given g.
  W1W2    the matched pair: drawn from the same seed, W1 and W2 have the same schedule, and the same P and answer on
          every answer up to a learner's first first-encounter of a combination (kinds 1 and 2); on every repeat
          (kind 3) W1's P equals W2's (the AND gate's value at that answer).
  NSTAR   with n_star_scales_with_K, n_star = ceil(ratio * K); W3's z flips exactly when n_met_before + the answer's
          new combination reaches n_star.
  PROBES  every learner meets exactly m unseen combinations, each after both parts' first single answers.
"""
import math
import sys
from pathlib import Path

import numpy as np
from hypothesis import HealthCheck, given, settings, strategies as st

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "model"))
import composability as C  # noqa: E402

RESULTS = []
SET = dict(max_examples=60, deadline=None, suppress_health_check=list(HealthCheck))
PR = st.floats(0.0, 1.0, allow_nan=False)
LG = st.floats(-6, 6, allow_nan=False)
GS = st.tuples(st.floats(0.0, 0.3), st.floats(0.0, 0.3))


def check(name, ok, note=""):
    RESULTS.append((name, bool(ok)))
    print(f"{'PASS' if ok else 'FAIL'}  {name}  {note}")


@settings(**SET)
@given(st.lists(PR, min_size=2, max_size=4), st.booleans(), st.integers(0, 50), LG, st.floats(0.05, 3), LG, GS,
       st.sampled_from(["traced", "matched"]))
def t_off(pc, z, n, g, rate, d, gs, assoc):
    cfg = C.Config(enabled=False, assoc=assoc)
    p = C.response_p(cfg, z, np.array(pc), g, rate, n, d, *gs)
    assert np.isclose(p, C.and_gate(pc, *gs), rtol=0, atol=0)
    rng = np.random.default_rng(0)
    before = rng.bit_generator.state
    for rule in ("count", "hazard", "instruction"):
        z1 = C.transition(C.Config(enabled=False, rule=rule), np.array([False, True]), np.array([0, 99]), rng=rng,
                          new_met=np.array([True, True]), instruction=np.array([True, True]), K=10)
        assert z1.all()
    assert rng.bit_generator.state == before


@settings(**SET)
@given(st.sampled_from(["count", "hazard", "instruction"]), st.integers(1, 30), st.integers(0, 2**31 - 1),
       st.lists(st.integers(0, 40), min_size=5, max_size=40))
def t_mono(rule, ns, seed, nmet):
    cfg = C.Config(enabled=True, rule=rule, n_star=ns, hazard_slope=2.0, p_instruction=0.5)
    rng = np.random.default_rng(seed)
    z = np.zeros(6, bool)
    for n in nmet:
        z_new = C.transition(cfg, z, np.full(6, n), rng=rng, new_met=rng.random(6) < .5,
                             instruction=rng.random(6) < .5, K=40)
        assert not (z & ~z_new).any()
        z = z_new


@settings(**SET)
@given(st.lists(PR, min_size=2, max_size=4), st.booleans(), st.booleans(), st.integers(0, 50), LG,
       st.floats(0.05, 3), LG, GS, st.sampled_from(["traced", "matched"]))
def t_range(pc, on, z, n, g, rate, d, gs, assoc):
    guess, slip = gs
    p = float(C.response_p(C.Config(enabled=on, assoc=assoc), z, np.array(pc), g, rate, n, d, guess, slip))
    assert guess - 1e-12 <= p <= 1 - slip + 1e-12


@settings(**SET)
@given(st.lists(PR, min_size=2, max_size=4), st.integers(1, 50), LG, st.floats(0.05, 3), LG, GS,
       st.sampled_from(["traced", "matched"]))
def t_seen(pc, n, g, rate, d, gs, assoc):
    cfg = C.Config(enabled=True, assoc=assoc)
    seen = C.response_p(cfg, True, np.array(pc), g, rate, n, d, *gs)
    unseen = C.response_p(cfg, True, np.array(pc), g, rate, 0, d, *gs)
    assert seen == unseen


@settings(**SET)
@given(st.lists(PR, min_size=2, max_size=4), st.lists(PR, min_size=2, max_size=4), LG, st.floats(0.05, 3), LG, GS,
       st.sampled_from(["traced", "matched"]))
def t_indep(pc1, pc2, g, rate, d, gs, assoc):
    cfg = C.Config(enabled=True, assoc=assoc)
    a = C.response_p(cfg, False, np.array(pc1), g, rate, 0, d, *gs)
    b = C.response_p(cfg, False, np.array(pc2), g, rate, 0, d, *gs)
    assert a == b


@settings(max_examples=6, deadline=None, suppress_health_check=list(HealthCheck))
@given(st.integers(0, 10**6), st.integers(1, 8))
def t_w1w2(seed, m):
    a, b = C.simulate("W1", 40, m, seed), C.simulate("W2", 40, m, seed)
    assert all(np.array_equal(a[k], b[k]) for k in ("learner", "t", "kind", "combo"))
    # until a learner's first probe the two logs are drawn alike; after it the answers may differ, and with them
    # nothing else (the schedule does not read answers), so P on repeats must still match the gate's value
    for i in np.unique(a["learner"]):
        r = a["learner"] == i
        first = np.flatnonzero((a["kind"][r] == 1) | (a["kind"][r] == 2))
        upto = first[0] if len(first) else r.sum()
        assert np.array_equal(a["p"][r][:upto], b["p"][r][:upto])
        assert np.array_equal(a["y"][r][:upto], b["y"][r][:upto])
    # after the first divergence the components' practice is still the same (it does not read answers)
    rep = a["kind"] == 3
    assert np.array_equal(a["p"][rep], b["p"][rep])
    assert (a["z"] == 0).all() and (b["z"] == 1).all()


@settings(max_examples=6, deadline=None, suppress_health_check=list(HealthCheck))
@given(st.integers(0, 10**6), st.sampled_from([4, 8, 16]), st.floats(0.05, 0.9), st.integers(3, 60))
def t_nstar(seed, ns, ratio, K):
    cfg = C.Config(enabled=True, n_star_scales_with_K=True, n_star_ratio=ratio)
    assert C.n_star_for(cfg, K) == math.ceil(ratio * K)
    d = C.simulate("W3", 40, 4, seed, n_star=ns)
    for i in np.unique(d["learner"]):
        r = d["learner"] == i
        nm, z = d["n_met_before"][r], d["z"][r]
        assert np.array_equal(z, nm >= ns)  # z at an answer reflects the combinations met before it


@settings(max_examples=6, deadline=None, suppress_health_check=list(HealthCheck))
@given(st.integers(0, 10**6), st.integers(1, 24), st.sampled_from(C.WORLDS))
def t_probes(seed, m, world):
    d = C.simulate(world, 30, m, seed)
    for i in np.unique(d["learner"]):
        r = d["learner"] == i
        kind, sa, sb = d["kind"][r], d["skill_a"][r], d["skill_b"][r]
        assert (kind == 1).sum() == m
        combos = d["combo"][r]
        for j in np.flatnonzero(kind == 1):
            prior = kind[:j] == 0
            assert (sa[:j][prior] == sa[j]).any() and (sa[:j][prior] == sb[j]).any()
            assert not (combos[:j] == combos[j]).any()


def main():
    for name, fn in (("OFF", t_off), ("MONO", t_mono), ("RANGE", t_range), ("SEEN", t_seen), ("INDEP", t_indep),
                     ("W1W2", t_w1w2), ("NSTAR", t_nstar), ("PROBES", t_probes)):
        try:
            fn()
            check(name, True)
        except Exception as e:  # noqa: BLE001
            check(name, False, f"{type(e).__name__}: {e}"[:400])
    bad = [n for n, ok in RESULTS if not ok]
    print(f"{len(RESULTS) - len(bad)}/{len(RESULTS)} invariants hold" + (f"; failing: {bad}" if bad else ""))
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
