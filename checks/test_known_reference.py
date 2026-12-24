"""KNOWN_REF, what a level of knowing is read against (world.known_ref): 0 (the default) is byte-identical to the code before the
switch, and with 1 or 2 the values are worked by hand.

THE RULE  The release reads how well a skill is known as theta / L, L = k_tilde + M theta. L moves with the learner's other skills.
          1 reads theta / k_tilde. 2 reads theta / (k_tilde x S), S the other learners' summed L over their summed k_tilde for that
          skill. A gain's room to grow, 1 - theta / L, keeps L under every value.

off        worlds of 120 learners, ten school days from day 0 and ten from day 45 (the first trap questions), then a test, both probes
           and a new cycle with new classes, equal the earlier world.py's (read from git): every array, the log, the random streams.
           With 1 and with 2 they differ, so the comparison can fail.
neutral    without growth coupling (ABL_GROWTH_COUP 1) L is k_tilde, and 1 and 2 change nothing, byte for byte. So on, every
           line that follows the reference computes what its release line computes, with another divisor.
reference  three learners and two skills by hand, a different value for each; the errors for an unknown value and for one learner.
sites      forty learners of four kinds (own limit, level, limit) on a maths and a science skill, a planted chance q = .6 from the
           logit: the chance of producing the answer is .6 + .35 kappa, kappa = 1 / (1 + e^(-12 (share - .75))), in attempt,
           test_score, answer_short and answer_kind, with the share by hand under 0, 1 and 2; .6 on a composite question. Also
           the elements a skill poses, the reason a learner can give, and the share the trap readout is handed.
neighbour  one learner's other skills are raised by 40%, nothing else. On, that learner's chance at the four sites, elements and
           reason do not move at all (compared exactly). Off they move by the hand value, so the invariant fails with the
           switch off. Under 2 the other learners' chances do move, by the hand value: it reads the cohort.
real       the same on an unplanted world after 46 school days, with its own logits: that learner's chances, answers, answer
           kinds, elements and effort shift are equal with and without the raise, on the same draws. Off they are not. The
           learner's own judged chance of success is left out: it reads the level in the whole subject (judged, prior_z).
gains      a learner at the own limit but below L still gains from practice and from the day's growth under 1 (the room to
           grow keeps L), and a learner at L gains nothing under any value.
faults     each planted fault fails at least one of these, and an unchanged copy passes them all.

Not covered by a hand value: careless slips, who is asked and who explains, a teacher's refutation, discussion, friends, classes and
the next cycle's start, rich tasks, and the rivals that are off by default (R188, R55_WE, FRAG, MISVAR); `neutral` and `off` cover
their lines, not their sizes. What the switch does to any target or to the membership contrast is not read here
(experiments/known-reference/preregistration.md). Whether learners know skills this way is not tested here.

    python3 checks/test_known_reference.py
"""
import copy
import os
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.environ["OVERRIDE"] = ""
for p in (ROOT / "checks", ROOT / "model"):
    sys.path.insert(0, str(p))
os.chdir(ROOT / "model")
import numpy as np  # noqa: E402
import switch_tools as T  # noqa: E402
import world as W  # noqa: E402

SETTINGS = dict(USE_KNOWN=1, SLIP=.05, KN_K=12.0, AUTOMATED=.75, ROLE_AUTO_KNOW=1.0, ROLE_AUTO_LOAD=1.0, E_INNER=3.0, FRAG=0, R231=0,
                ABL_GROWTH_COUP=0, KNOWN_REF=0)
N = 40
IDX = np.arange(N)
# Four kinds of learner on one skill. own: k_tilde; level: theta; limit: L, set through the learner's other skills.
#                 own  level  limit
KINDS = {"A": (1., .75, 1.25),
         "B": (2., 2.0, 2.5),
         "C": (1., .65, 1.3),
         "D": (4., 2.0, 8.0)}
# The chance of producing the answer, .6 + .35 / (1 + e^(-12 (share - .75))), at each kind's share.
# 0: share = level / limit                    A .75 / 1.25 = .6      B 2 / 2.5 = .8       C .65 / 1.3 = .5      D 2 / 8 = .25
#    kappa                                    1 / (1 + e^1.8)        1 / (1 + e^-.6)      1 / (1 + e^3)         1 / (1 + e^6)
# 1: share = level / own                      A .75                  B 1                  C .65                 D .5
#    kappa                                    1/2                    1 / (1 + e^-3)       1 / (1 + e^1.2)       1 / (1 + e^3)
# 2: ten learners of each kind: own sums to 10 (1 + 2 + 1 + 4) = 80, limit to 10 (1.25 + 2.5 + 1.3 + 8) = 130.5.
#    S = (130.5 - limit) / (80 - own)         A 129.25 / 79          B 128 / 78           C 129.2 / 79          D 122.5 / 76
#    share = level / (own x S)                A .4584139264990328    B .609375            C .3974458204334366   D .3102040816326531
WANT = {0: dict(A=.6496478727151707, B=.8259797071790285, C=.6165990556121483, D=.6008654181048222),
        1: dict(A=.775, B=.9334009443878517, C=.6810163257753438, D=.6165990556121483),
        2: dict(A=.6102689162493257, B=.6546367141059101, C=.6050170634960479, D=.6017776463297507)}
# One learner's other skills raised by 40%: that learner's limit goes from own + (limit - own) to own + 1.4 (limit - own).
#    0: share = level / the new limit         A .75 / 1.35           B 2 / 2.7            C .65 / 1.42          D 2 / 9.6
RAISED_0 = dict(A=.6309398870224704, B=.7652877677309203, C=.610189382052626, D=.6005254137898579)
# 2: another learner of kind A, when one A's limit went from 1.25 to 1.35: S = (130.6 - 1.25) / 79, share .75 / S = .4580595284112873
OTHER_A_2 = .6102266108894246


def put(M, **const):
    for k, v in (SETTINGS | dict(N_LEARNERS=N) | const).items():
        assert hasattr(M, k), k
        setattr(M, k, v)


def kinds(order):
    return [order[i % 4] for i in range(N)]


def plant(M, k, order):
    """A world whose learners are of the four kinds on skill k: k_tilde and theta planted, and every other skill of a learner at the
    one level that puts the learner's limit for k where the kind says (L_k = k_tilde_k + level x the sum of M's row k)."""
    w = M.build(0)
    w.day = 5
    own, level, limit = (np.array([KINDS[c][j] for c in kinds(order)]) for j in range(3))
    assert w.M[k, k] == 0
    w.k_tilde[:, k] = own
    w.theta[:] = ((limit - own) / w.M[k].sum())[:, None]
    w.theta[:, k] = level
    np.testing.assert_allclose(w.limit()[:, k], limit, rtol=0, atol=1e-13)
    w.span[:] = 100.0  # noticed for certain
    w.item_dist[:] = .25
    return w


def raised(w, i, k, by=1.4):
    """A copy of w in which learner i's other skills are by times higher; nothing else is touched."""
    x = copy.deepcopy(w)
    other = np.arange(x.theta.shape[1]) != k
    x.theta[i, other] *= by
    return x


def chances(M, w, d, k):
    """The chance of producing the answer at each site (one row a learner), with q = .6 planted for the logit's answer."""
    item = int(w.practice_items[k, 0])
    skill, none = np.full(N, k), np.full(N, -1)
    edge = next(e for e, (dom, _) in enumerate(w.hyper) if dom == d)  # a composite question of the subject
    calls = {"attempt": lambda x: M.attempt(x, IDX, d, skill, none, learn=False, log=False, help_ok=False),
             "composite": lambda x: M.attempt(x, IDX, d, none, np.full(N, edge), learn=False, log=False, help_ok=False),
             "test_score": lambda x: M.test_score(x, d, n_items=3, comps=[k], form=3, dist=.25),
             "answer_short": lambda x: M.answer_short(x, IDX, d, item),
             "answer_kind": lambda x: M.answer_kind(x, IDX, d, item)}
    real, logit, out = M.RSP, M.logistic_resp, {}
    M.logistic_resp = lambda eta: np.full(np.shape(eta), .6)
    try:
        for name, call in calls.items():
            seen = []
            shim = types.SimpleNamespace(**vars(real))
            shim.observed = lambda q, *a, seen=seen, **kw: seen.append(np.array(q)) or real.observed(q, *a, **kw)
            M.RSP = shim
            call(copy.deepcopy(w))
            assert seen, f"{name}: no chance was read"
            out[name] = np.column_stack(seen)
    finally:
        M.RSP, M.logistic_resp = real, logit
    return out


PLACES = (("MATHS", 0, "ABCD"), ("SCIENCE", 1, "DCBA"))  # subject, position in it, the kinds in learner order


def place(M, name, q):
    d = getattr(M, name)
    return d, M.comp(d, q)


def same(got, want, name, tol=1e-13):
    np.testing.assert_allclose(got, np.broadcast_to(np.asarray(want)[:, None], got.shape), rtol=0, atol=tol, err_msg=name)


def reference(M):
    """known_ref on three learners and two skills.  k_tilde 1 2 / 2 2 / 3 4,  L 2 3 / 3 5 / 5 6."""
    w = types.SimpleNamespace(k_tilde=np.array([[1., 2.], [2., 2.], [3., 4.]]))
    L = np.array([[2., 3.], [3., 5.], [5., 6.]])
    put(M)
    assert M.known_ref(w, L) is L, "off, the reference is not limit() itself"
    put(M, KNOWN_REF=1)
    assert M.known_ref(w, L) is w.k_tilde
    put(M, KNOWN_REF=2)
    # skill 0: 1 x (3 + 5) / (2 + 3),  2 x (2 + 5) / (1 + 3),  3 x (2 + 3) / (1 + 2)
    # skill 1: 2 x (5 + 6) / (2 + 4),  2 x (3 + 6) / (2 + 4),  4 x (3 + 5) / (2 + 2)
    np.testing.assert_allclose(M.known_ref(w, L), [[1.6, 11 / 3], [3.5, 3.], [5., 8.]], rtol=0, atol=1e-14)
    for bad, v, arg in ((ValueError, 2, L[:1]), (ValueError, 3, L), (ValueError, -1, L)):
        put(M, KNOWN_REF=v)
        try:
            M.known_ref(w, arg)
        except bad:
            continue
        raise AssertionError(f"KNOWN_REF {v} on {len(arg)} learner(s) is not refused")
    put(M)


def sites(M):
    for name, q, order in PLACES:
        for v in (0, 1, 2):
            put(M, KNOWN_REF=v)
            d, k = place(M, name, q)
            w = plant(M, k, order)
            want = [WANT[v][c] for c in kinds(order)]
            for site, got in chances(M, w, d, k).items():  # a composite question has no known state
                same(got, np.full(N, .6) if site == "composite" else want, f"{name} KNOWN_REF {v} {site}")
            # the elements the skill poses: none once the share is past .75 (kind B under 1: share 1), else 1 + 3 (1 - share)
            share = {0: dict(A=.6, B=.8, C=.5, D=.25), 1: dict(A=.75, B=1., C=.65, D=.5),
                     2: dict(A=.4584139264990328, B=.609375, C=.3974458204334366, D=.3102040816326531)}[v]
            un = np.array([0. if share[c] > .75 else 1 + 3 * (1 - share[c]) for c in kinds(order)])
            _, n_un, n_auto, _ = M.elements(w, IDX, np.full(N, k), np.full(N, -1), w.limit())
            np.testing.assert_allclose(n_un, un, rtol=0, atol=1e-13, err_msg=f"{name} KNOWN_REF {v} elements")
            assert (n_auto == (un == 0)).all()
            # the reason a learner can give for a right answer is the share itself
            item = int(w.practice_items[k, 0])
            np.testing.assert_allclose(M.reason(w, IDX, item, np.ones(N, bool)), [share[c] for c in kinds(order)], rtol=0, atol=1e-13)
            # the share the trap readout is handed, in practice and in a probe
            seen, real = [], M.readout
            w.item_trap[item] = True
            M.readout = lambda w_, i, k_, it, frac, u=None: seen.append(np.array(frac)) or real(w_, i, k_, it, frac, u)
            pick = M.short_item
            M.short_item = lambda w_, ks, idx=None: np.full(len(ks), item)
            try:
                M.attempt(copy.deepcopy(w), IDX, d, np.full(N, k), np.full(N, -1), learn=False, log=False, help_ok=False,
                          tau=np.full(N, 3.))
                M.answer_short(copy.deepcopy(w), IDX, d, item)
            finally:
                M.readout, M.short_item = real, pick
            assert len(seen) == 2 and len(seen[0]) == N, "the trap readout was not reached by every learner"
            for got in seen:
                np.testing.assert_allclose(got, [share[c] for c in kinds(order)], rtol=0, atol=1e-13, err_msg=f"{name} {v} trap")
    put(M)


def neighbour(M, values=(1, 2)):
    """One learner's other skills raised: on, nothing about this skill moves for that learner."""
    for name, q, order in PLACES:
        d, k = place(M, name, q)
        for v in values:
            put(M, KNOWN_REF=v)
            w = plant(M, k, order)
            base = chances(M, w, d, k)
            el = M.elements(w, IDX, np.full(N, k), np.full(N, -1), w.limit())
            item = int(w.practice_items[k, 0])
            rs = M.reason(w, IDX, item, np.ones(N, bool))
            for i in range(4):  # one learner of each kind
                x = raised(w, i, k)
                assert x.limit()[i, k] > w.limit()[i, k] * 1.03, "the limit did not move: the comparison is empty"
                for site, got in chances(M, x, d, k).items():
                    assert np.array_equal(got[i], base[site][i]), f"{name} KNOWN_REF {v} {site}: a neighbour moved learner {i}'s chance"
                el2 = M.elements(x, IDX, np.full(N, k), np.full(N, -1), x.limit())
                assert all(np.array_equal(a[i], b[i]) for a, b in zip(el[:3], el2[:3])), f"{name} {v} elements, learner {i}"
                assert M.reason(x, IDX, item, np.ones(N, bool))[i] == rs[i], f"{name} {v} reason, learner {i}"
    put(M)


def neighbour_off(M):
    """Off, the raise lowers that learner's chance to the hand value; under 2 it moves the others' a little, by the hand value."""
    name, q, order = PLACES[0]
    d, k = place(M, name, q)
    put(M)
    w = plant(M, k, order)
    for i, c in enumerate(order):
        for site, got in chances(M, raised(w, i, k), d, k).items():
            if site == "composite":
                continue
            np.testing.assert_allclose(got[i], RAISED_0[c], rtol=0, atol=1e-13, err_msg=f"off, {site}, kind {c}")
            assert (WANT[0][c] - got[i] > 3e-4).all(), "off, the neighbour did not lower the chance"
    try:
        neighbour(M, values=(0,))
    except AssertionError:
        pass
    else:
        raise AssertionError("the invariant holds with the switch off: it tests nothing")
    put(M, KNOWN_REF=2)
    got = chances(M, raised(w, 0, k), d, k)  # learner 0 is of kind A; learner 4 is another A
    for site in set(got) - {"composite"}:
        np.testing.assert_allclose(got[site][4], OTHER_A_2, rtol=0, atol=1e-13, err_msg=f"2, another learner, {site}")
        np.testing.assert_allclose(got[site][0], WANT[2]["A"], rtol=0, atol=1e-13)
    put(M)


def grown(M, days=46):
    w = M.build(0)
    for _ in range(days):
        M.school_day(w)
    return w


def reads(M, w, d, k, item):
    """What an unplanted world answers on skill k: every chance handed to and returned by response.observed, the answers, the
    elements and the effort shift, one row a learner. Each call starts from a copy of w, so the draws are the same."""
    out, real = {}, M.RSP
    skill, none = np.full(N, k), np.full(N, -1)
    calls = {"attempt cr": lambda x: M.attempt(x, IDX, d, skill, none, learn=False, log=False, help_ok=False, fmt="cr"),
             "attempt mc": lambda x: M.attempt(x, IDX, d, skill, none, learn=False, log=False, help_ok=False, fmt="mc"),
             "attempt helped": lambda x: M.attempt(x, IDX, d, skill, none, assist=np.ones(N, bool), learn=False, log=False, help_ok=False),
             "test_score": lambda x: M.test_score(x, d, n_items=6, comps=[k], form=3, raw=True)[0],
             "answer_short": lambda x: M.answer_short(x, IDX, d, item)[0],  # not the judged chance: see the top
             "answer_kind": lambda x: np.column_stack(M.answer_kind(x, IDX, d, item))}
    try:
        for name, call in calls.items():
            seen = []
            shim = types.SimpleNamespace(**vars(real))

            def observed(q, *a, seen=seen, **kw):
                p = real.observed(q, *a, **kw)
                seen.extend([np.array(q, float), np.array(p, float)])
                return p
            shim.observed = observed
            M.RSP = shim
            out[name] = np.asarray(call(copy.deepcopy(w)), float).reshape(N, -1)
            out[name + ", chances"] = np.column_stack([s.reshape(N, -1) for s in seen])
    finally:
        M.RSP = real
    out["elements"] = np.column_stack(M.elements(copy.deepcopy(w), IDX, skill, none, w.limit())[:3])
    out["effort shift"] = M._r188_kbar(w, IDX, skill, none, np.ones(N, bool), w.limit())[:, None]
    return out


def real_world(M, values=(1, 2), w=None):
    """An unplanted world: with one learner's other skills raised, that learner's reads on this skill are the same."""
    put(M)
    w = grown(M) if w is None else w
    d, k, item = next((d, M.comp(d, q), int(it)) for d in M.TAUGHT for q in (0, 1) for it in w.practice_items[M.comp(d, q)]
                      if w.item_trap[it])  # the first taught skill with a trap question, and that question
    assert item // M.ITEMS_PER_COMP == k
    for v in values:
        put(M, KNOWN_REF=v)
        base = reads(M, w, d, k, item)
        for i in (0, 7, 19, 33):
            x = raised(w, i, k)
            assert x.limit()[i, k] > w.limit()[i, k] * 1.03
            for name, got in reads(M, x, d, k, item).items():
                assert np.array_equal(got[i], base[name][i]), f"KNOWN_REF {v}, {name}: a neighbour moved learner {i}'s row"
    put(M)
    return w


def real_world_off(M):
    w = real_world(M)
    try:
        real_world(M, values=(0,), w=w)
    except AssertionError as e:
        assert "a neighbour moved" in str(e), e
    else:
        raise AssertionError("the invariant holds on an unplanted world with the switch off: it tests nothing")


def gains(M):
    """The room to grow keeps L. Kind B is at its own limit (share 1 under 1) and at .8 of L: practice and the day's growth still
    raise it. A learner put at L gains nothing, on or off."""
    d, k = place(M, "MATHS", 0)
    for v in (0, 1, 2):
        put(M, KNOWN_REF=v)
        w = plant(M, k, "ABCD")
        b = IDX[1::4]
        assert (w.theta[b, k] == w.k_tilde[b, k]).all() and (w.theta[b, k] < w.limit()[b, k]).all()
        x = copy.deepcopy(w)
        M.attempt(x, IDX, d, np.full(N, k), np.full(N, -1), log=False, help_ok=False)
        assert (x.theta[b, k] > w.theta[b, k]).all(), f"KNOWN_REF {v}: practice below L taught nothing"
        x = copy.deepcopy(w)
        L = x.limit()
        x.theta += M.R_INTRINSIC * x.theta * np.maximum(0, 1 - x.theta / L)  # school_day's own line, as it stands there
        assert (x.theta[b, k] > w.theta[b, k]).all()
        x = copy.deepcopy(w)
        x.theta[:, k] = x.limit()[:, k]
        at = x.theta[:, k].copy()
        M.attempt(x, IDX, d, np.full(N, k), np.full(N, -1), log=False, help_ok=False)
        assert (x.theta[:, k] == at).all(), f"KNOWN_REF {v}: a learner at L gained from practice"
    put(M)


def run(M, start, **settings):
    """Ten school days from day start, a test, both probes, then a new cycle and new classes: every array, the log, the streams."""
    keep = {a: getattr(M, a) for a in settings} | {"N_LEARNERS": M.N_LEARNERS}
    vars(M).update(settings, N_LEARNERS=120)
    try:
        w = M.build(0)
        w.day = start
        for _ in range(10):
            M.school_day(w)
        item = int(w.practice_items[M.comp(M.MATHS, 0), 0])
        every = np.arange(120)
        got = [M.test_score(w, M.MATHS), *M.answer_short(w, every, M.MATHS, item), *M.answer_kind(w, every, M.MATHS, item)]
        M.start_adolescence(w, 0)
        log = {a: np.concatenate([np.ravel(b) for b in v]).tobytes() if len(v) else b"" for a, v in w.log.items()}
        M.new_cycle(w)
        M.to_middle_school(w, 0)
    finally:
        vars(M).update(keep)
    out = {a: v.tobytes() for a, v in vars(w).items() if isinstance(v, np.ndarray)}
    out |= {a: repr(v.bit_generator.state) for a, v in vars(w).items() if isinstance(v, np.random.Generator)}
    return out | {f"log {a}": v for a, v in log.items()} | {f"read {j}": np.asarray(g).tobytes() for j, g in enumerate(got)}


BEFORE = {}


def before(start):
    if start not in BEFORE:
        BEFORE[start] = run(T.before("KNOWN_REF"), start)
    return BEFORE[start]


def off(M):
    put(M)
    for start in (0, 45):
        was, now = before(start), run(M, start)
        assert was.keys() == now.keys()
        diff = [a for a in was if was[a] != now[a]]
        assert not diff, f"off, from day {start}, differs from the code before the switch in: {diff[:8]}"
    for v in (1, 2):
        assert run(M, 45, KNOWN_REF=v) != before(45), f"KNOWN_REF {v} changed nothing: the comparison is empty"


def neutral(M):
    put(M)
    for start in (0, 45):
        base = run(M, start, ABL_GROWTH_COUP=1)
        for v in (1, 2):
            now = run(M, start, ABL_GROWTH_COUP=1, KNOWN_REF=v)
            diff = [a for a in base if base[a] != now[a]]
            assert not diff, f"without growth coupling KNOWN_REF {v} changes: {diff[:8]}"


TESTS = [reference, sites, neighbour, neighbour_off, gains, real_world_off, off, neutral]
KN = "    if KNOWN_REF:\n        kn = known(kn_at(idx, k_c)) * is_short\n"
SCORE = "    if KNOWN_REF:\n        Lk = np.take_along_axis(known_ref(w, w.limit()), k, 1)\n"
PROBE = "    L = known_ref(w, L)  # KNOWN_REF: a probe reads L as a level of knowing only\n"
READ = "    L = known_ref(w, L)  # KNOWN_REF: read here as a level of knowing only\n"
OTHERS = "(_others_sum(L) / _others_sum(w.k_tilde))"
FAULTS = {
    "1 reads the limit": [("    if KNOWN_REF == 1:\n        return w.k_tilde\n", "    if KNOWN_REF == 1:\n        return L\n", 1)],
    "1 reads the own limit of the skill before": [("        return w.k_tilde\n", "        return np.roll(w.k_tilde, 1, 1)\n", 1)],
    "2 counts the learner in the cohort": [(OTHERS, "(L.sum(0) / w.k_tilde.sum(0))", 1)],
    "2 takes the learner's own limit off the cohort's sum": [(OTHERS, "((L.sum(0) - L) / (w.k_tilde.sum(0) - w.k_tilde))", 1)],
    "2 adds the learner's own limit": [(OTHERS, "((L.sum(0) + L) / (w.k_tilde.sum(0) - w.k_tilde))", 1)],
    "2 scales the limit, not the own limit": [("        return w.k_tilde * " + OTHERS, "        return L * " + OTHERS, 1)],
    "2 swaps the two sums": [(OTHERS, "(_others_sum(w.k_tilde) / _others_sum(L))", 1)],
    "the default is not the limit": [("    if not KNOWN_REF:\n        return L\n", "    if not KNOWN_REF:\n        return L * 1.0000001\n", 1)],
    "any value but 2 reads the own limit": [("    if KNOWN_REF == 1:\n        return w.k_tilde\n", "    if KNOWN_REF != 2:\n        return w.k_tilde\n", 1)],
    "attempt's known state keeps the limit": [(KN, "", 1)],
    "attempt's level of knowing is upside down": [("        return w.theta[a, b] / Lkn[a, b]\n", "        return Lkn[a, b] / w.theta[a, b]\n", 1)],
    "attempt: a composite question has a known state": [(KN, KN.replace(" * is_short", ""), 1)],
    "test_score keeps the limit": [(SCORE, "", 1)],
    "test_score's reference is half as large again": [(SCORE, SCORE.replace("known_ref(w, w.limit())", "1.5 * known_ref(w, w.limit())"), 1)],
    "the probes keep the limit": [(PROBE, "", 2)],
    "the elements keep the limit": [("        alt.update(un=np.zeros(n), auto=np.zeros(n), prof=np.ones(n))\n" + READ,
                                     "        alt.update(un=np.zeros(n), auto=np.zeros(n), prof=np.ones(n))\n", 1)],
    "the trap readout in practice keeps the limit": [("        if KNOWN_REF:\n            frac = kn_at(i, k)\n", "", 1)],
    "the reason keeps the limit": [("    if KNOWN_REF:\n        frac = w.theta[idx, k] / known_ref(w, w.limit())[idx, k]\n", "", 1)],
    "the effort shift keeps the limit": [('components."""\n' + READ, 'components."""\n', 1)],
    "practice grows toward the reference": [("            g9_dg = g * np.maximum(0, 1 - w.theta[i, k] / L[i, k])\n",
                                             "            g9_dg = g * np.maximum(0, 1 - kn_at(i, k))\n", 1)],
    "careless slips go to those who do not know the skill": [
        ("            automated = is_short & (kn_at(idx, k_c) > auto_at(ROLE_AUTO_BEHAV))\n",
         "            automated = is_short & (kn_at(idx, k_c) < auto_at(ROLE_AUTO_BEHAV))\n", 1)],
}


def test_settings():
    for k, v in SETTINGS.items():
        assert getattr(W, k) == v, f"{k} is now {getattr(W, k)}"
    assert (W.C_COUPLING, W.M0) == (0.80, 0.08)


def test_all():
    for t in TESTS:
        t(W)
        print(f"  {t.__name__}: ok")


def test_faults():
    """Each fault fails a test (the first that does is named; the quick ones are tried first), and an unchanged copy fails none."""
    assert not T.catches(TESTS, T.planted("unchanged")), "the unchanged copy fails"
    quick = [t for t in TESTS if t not in (real_world_off, off, neutral)]
    for name, swaps in FAULTS.items():
        M = T.planted(name, *swaps)
        by = next((t.__name__ for t in quick + [real_world_off, off, neutral] if T.catches([t], M)), None)
        assert by, f"no test catches: {name}"
        print(f"  {name}: {by}")


if __name__ == "__main__":
    test_settings()
    test_all()
    test_faults()
    print(f"KNOWN REFERENCE: PASS (off = the code before; no change without growth coupling; hand values at the sites; "
          f"a neighbour moves nothing with it on and does with it off; gains keep the limit; {len(FAULTS)} faults, each caught)")
