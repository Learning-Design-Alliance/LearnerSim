"""KNOWN_REF, what a level of knowing is read against (world.known_ref): 0 (the default) is byte-identical to the code before the
switch, with 1, 2 or 3 the values are worked by hand, and 1 and 2 are byte-identical to the code before 3 was added.

THE RULE  The release reads how well a skill is known as theta / L, L = k_tilde + M theta. L moves with the learner's other skills.
          1 reads theta / k_tilde. 2 reads theta / (k_tilde x S), S the other learners' summed L over their summed k_tilde for that
          skill. 3 reads theta / (k_tilde x c), c a stored norm for the skill: NORM_START + NORM_RISE x school day - NORM_SUMMER
          once the world's state has been through the summer. A gain's room to grow, 1 - theta / L, keeps L under every value.

off        worlds of 120 learners, ten school days from day 0 and ten from day 45 (the first trap questions), then a test, both probes
           and a new cycle with new classes, equal the earlier world.py's (read from git): every array, the log, the random streams.
           With 1 and with 2 they differ, so the comparison can fail.
neutral    without growth coupling (ABL_GROWTH_COUP 1) L is k_tilde, and 1 and 2 change nothing, byte for byte. This shows
           only that the lines added for the switch compute what the release's lines compute when the two divisors are equal.
           It cannot see which divisor a line uses, so no planted fault is counted as caught by it.
divisors   which divisor each line uses, on a world where L is not k_tilde. The release without growth coupling divides by
           k_tilde everywhere, so under 1 a call that only reads a level of knowing must leave behind exactly what that run
           leaves, and not what the release leaves: correct_error, who_knows, readiness, rich_contract, rich_score,
           weekly_teaching, make_friends, new_cycle (the start and the familiarity), to_middle_school, build's familiarity, and
           attempts that teach nothing (which friend is asked, the helper's level, elimination, careless slips, the load of
           known steps). A gain keeps L: lessons equal the release; a discussion gain and the day's growth (through
           school_day) are worked by hand; a practice or composite gain is the uncoupled run's with L in the room to grow,
           also under R188_NOHALF 0, R55_WE and R188_GAIN.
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
gains      a learner at the own limit but below L still gains from practice under 1 (the room to grow keeps L), and a learner
           at L gains nothing under any value.
copies     the evaluator's copy of the scoring and its terciles by level follow the same reference (model/evaluator).
norm       (3) the norm by hand on planted constants: before and after the summer, at day 180 on either side of the break, after a
           new cycle; on a real world the school day that applies the break flips the step and the day before does not; the
           stored vectors are those of the registered fit (experiments/fixed-reference/out/norm-fit.json); 3 is refused
           without growth coupling. Nobody's skills move anybody's reference: every other learner's other skills raised by
           40% leaves every chance under 3 exactly where it was, and under 2 moves them (others).
before 3   with 1 and with 2 the worlds of `off` equal the worlds of the code before 3 was added (read from git), byte for byte;
           with 3 they differ from 0, 1 and 2.
faults     each planted fault fails at least one of these, and an unchanged copy passes them all.

Not covered: the option a wrong idea lands on under MISVAR, and FRAG (both off by default): no fault planted there is caught.
`divisors` checks the readers' divisor under 1, and under 3 with a norm of 1, which must be the same; practice and composite
questions under 1 only. 2 goes through the same lines, and its values are checked by hand in reference and sites. Lessons and
the day's growth are checked under 3 as well. Under 3: no world is grown through a summer or a second cycle with it on here (the step and the restart are checked on
the clock, one school day and one new_cycle), and how well the stored norm follows a cohort is not a test (fit_norm.py gap). What the switch does to any target or to the membership contrast is not read here
(experiments/known-reference/preregistration.md). Whether learners know skills this way is not tested here.

    python3 checks/test_known_reference.py
"""
import copy
import json
import math
import os
import subprocess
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
# 3: the norm planted at NORM_START 1.25, NORM_RISE .01, NORM_SUMMER .5 for every skill; plant() is at school day 5, before
#    the summer: c = 1.25 + .01 x 5 = 1.3.
#    share = level / (own x 1.3)              A .75 / 1.3            B 2 / 2.6            C .65 / 1.3 = .5      D 2 / 5.2
SHARE_3 = dict(A=.75 / 1.3, B=2 / 2.6, C=.5, D=2 / 5.2)
WANT[3] = {c: .6 + .35 / (1 + math.exp(-12 * (v - .75))) for c, v in SHARE_3.items()}  # A .6389.., B .8442.., C .6165.., D .6043..
NORM_1 = dict(NORM_START=(1.,) * 48, NORM_RISE=(0.,) * 48, NORM_SUMMER=(0.,) * 48)  # a norm of 1: 3 must then be 1, byte for byte
NORM3 = dict(NORM_START=(1.25,) * 48, NORM_RISE=(.01,) * 48, NORM_SUMMER=(.5,) * 48)
# One learner's other skills raised by 40%: that learner's limit goes from own + (limit - own) to own + 1.4 (limit - own).
#    0: share = level / the new limit         A .75 / 1.35           B 2 / 2.7            C .65 / 1.42          D 2 / 9.6
RAISED_0 = dict(A=.6309398870224704, B=.7652877677309203, C=.610189382052626, D=.6005254137898579)
# 2: another learner of kind A, when one A's limit went from 1.25 to 1.35: S = (130.6 - 1.25) / 79, share .75 / S = .4580595284112873
OTHER_A_2 = .6102266108894246


def put(M, **const):
    """The settings, and the module's own norm vectors unless a call plants others (NORM3)."""
    real = M.__dict__.setdefault("_norm_as_stored", {k: getattr(M, k) for k in NORM3 if hasattr(M, k)})
    for k, v in (SETTINGS | dict(N_LEARNERS=N) | real | const).items():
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
    for bad, v, arg in ((ValueError, 2, L[:1]), (ValueError, 4, L), (ValueError, -1, L)):
        put(M, KNOWN_REF=v)
        try:
            M.known_ref(w, arg)
        except bad:
            continue
        raise AssertionError(f"KNOWN_REF {v} on {len(arg)} learner(s) is not refused")
    put(M)


def sites(M):
    for name, q, order in PLACES:
        for v in (0, 1, 2, 3):
            put(M, KNOWN_REF=v, **(NORM3 if v == 3 else {}))
            d, k = place(M, name, q)
            w = plant(M, k, order)
            want = [WANT[v][c] for c in kinds(order)]
            for site, got in chances(M, w, d, k).items():  # a composite question has no known state
                same(got, np.full(N, .6) if site == "composite" else want, f"{name} KNOWN_REF {v} {site}")
            # the elements the skill poses: none once the share is past .75 (kind B under 1: share 1), else 1 + 3 (1 - share)
            share = {0: dict(A=.6, B=.8, C=.5, D=.25), 1: dict(A=.75, B=1., C=.65, D=.5),
                     2: dict(A=.4584139264990328, B=.609375, C=.3974458204334366, D=.3102040816326531), 3: SHARE_3}[v]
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


def neighbour(M, values=(1, 2, 3)):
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


def real_world(M, values=(1, 2, 3), w=None):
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
    """The room to grow keeps L. Kind B is at its own limit (share 1 under 1) and at .8 of L: practice still raises it. A learner
    put at L gains nothing, on or off. (The day's growth, lessons, discussion and composite questions: `divisors`.)"""
    d, k = place(M, "MATHS", 0)
    for v in (0, 1, 2, 3):
        put(M, KNOWN_REF=v)
        w = plant(M, k, "ABCD")
        b = IDX[1::4]
        assert (w.theta[b, k] == w.k_tilde[b, k]).all() and (w.theta[b, k] < w.limit()[b, k]).all()
        x = copy.deepcopy(w)
        M.attempt(x, IDX, d, np.full(N, k), np.full(N, -1), log=False, help_ok=False)
        assert (x.theta[b, k] > w.theta[b, k]).all(), f"KNOWN_REF {v}: practice below L taught nothing"
        x = copy.deepcopy(w)
        x.theta[:, k] = x.limit()[:, k]
        at = x.theta[:, k].copy()
        M.attempt(x, IDX, d, np.full(N, k), np.full(N, -1), log=False, help_ok=False)
        assert (x.theta[:, k] == at).all(), f"KNOWN_REF {v}: a learner at L gained from practice"
    put(M)


def refused(call, what):
    try:
        call()
    except ValueError:
        return
    raise AssertionError(f"{what} is not refused")


def norm(M):
    """KNOWN_REF 3's norm on planted constants, two skills a hand can follow (the other 46 are 1):
         skill 0: start 1.1, rise .001 a day, summer .05      skill 1: start 1.2, rise .002, summer .1
       day 100, before the summer (the clock at calendar day 137):   1.1 + .1 = 1.2            1.2 + .2 = 1.4
       day 180, the clock at 249 (a sitting before the break):       1.1 + .18 = 1.28          1.2 + .36 = 1.56
       day 180, the clock at 336 (the break applied):                1.28 - .05 = 1.23         1.56 - .1 = 1.46
       day 200, the clock at 364:                                    1.1 + .2 - .05 = 1.25     1.2 + .4 - .1 = 1.5
       day 300, the clock at 504, also in a second cycle:            1.1 + .3 - .05 = 1.35     1.2 + .6 - .1 = 1.7
     reference = own limit x norm: own 2 and 3 at day 200 give 2.5 and 4.5."""
    planted = dict(NORM_START=(1.1, 1.2) + (1.,) * 46, NORM_RISE=(.001, .002) + (0.,) * 46, NORM_SUMMER=(.05, .1) + (0.,) * 46)
    put(M, KNOWN_REF=3, **planted)
    assert M.calendar(M.SUMMER_AT) == 336 and M.calendar(179) == 249 and M.calendar(99) == 137 and M.calendar(200) == 364
    own = np.ones((3, 48))
    own[:, 0], own[:, 1] = 2., 3.
    for day, clock, want in ((0, 0, (1.1, 1.2)), (100, 137, (1.2, 1.4)), (180, 249, (1.28, 1.56)), (180, 335, (1.28, 1.56)),
                             (180, 336, (1.23, 1.46)), (200, 364, (1.25, 1.5)), (300, 504, (1.35, 1.7))):
        w = types.SimpleNamespace(k_tilde=own, day=day, decay_cal=clock, cycle=int(day == 300))
        c = M.known_norm(w)
        np.testing.assert_allclose(c[:2], want, rtol=0, atol=1e-14, err_msg=f"the norm at day {day}, clock {clock}")
        assert (c[2:] == 1).all()
        L = own * 7.  # the limit is not read
        got = M.known_ref(w, L)
        np.testing.assert_allclose(got[:, :2], np.outer(np.ones(3), (2 * want[0], 3 * want[1])), rtol=0, atol=1e-14)
        assert np.array_equal(got, M.known_ref(w, L * 3)), "3 reads the limit it is handed"
    np.testing.assert_allclose(M.known_ref(types.SimpleNamespace(k_tilde=own, day=200, decay_cal=364), own)[0, :2], (2.5, 4.5), rtol=0, atol=1e-14)
    M.ABL_GROWTH_COUP = 1
    try:
        refused(lambda: M.known_ref(w, L), "KNOWN_REF 3 without growth coupling")
    finally:
        M.ABL_GROWTH_COUP = 0
    # a real world, the stored vectors: the day that applies the break flips the step, the day before it does not; a new cycle restarts
    put(M, KNOWN_REF=3)
    fit = json.loads((ROOT / "experiments" / "fixed-reference" / "out" / "norm-fit.json").read_text())
    for name in NORM3:
        assert isinstance(getattr(M, name), tuple) and list(getattr(M, name)) == fit[name] and len(fit[name]) == 48, f"{name} is not the registered fit's"
    a, r, u = (np.array(getattr(M, name)) for name in NORM3)
    assert (a > 1).all() and (r > 0).all() and (u > 0).all()
    w = M.build(0)
    assert np.array_equal(M.known_norm(w), a) and np.array_equal(M.known_ref(w, w.limit()), w.k_tilde * a)
    w.day, w.decay_cal = 179, M.calendar(178)
    M.school_day(w)
    assert w.day == 180 and np.array_equal(M.known_norm(w), a + r * 180), "the step is taken before the break"
    M.school_day(w)
    assert w.day == 181 and np.array_equal(M.known_norm(w), a + r * 181 - u), "the day that applies the break does not take the step"
    M.start_adolescence(w, 0)
    M.new_cycle(w)
    assert w.day == 0 and np.array_equal(M.known_norm(w), a), "a new cycle does not restart the norm"
    fresh = np.clip(w.theta / (w.k_tilde * a), 0, 1)
    assert np.allclose(w.fam, fresh, rtol=1e-12, atol=0), "a new cycle's familiarity does not read the first day's norm"
    put(M)


def others(M):
    """Nobody else's skills move a learner's reference under 3; under 2 they do. Every learner but the first four has the other
    skills raised by 40% (their limits rise): under 3 no chance of anyone on this skill moves, exactly; the raised learners' own
    chances do not move either (neighbour). Under 2 the first four learners' chances fall, and off they do not move."""
    name, q, order = PLACES[0]
    d, k = place(M, name, q)
    moved = {}
    for v in (0, 2, 3):
        put(M, KNOWN_REF=v)
        w = plant(M, k, order)
        x = copy.deepcopy(w)
        other = np.arange(x.theta.shape[1]) != k
        x.theta[np.ix_(np.arange(4, N), other)] *= 1.4
        assert (x.limit()[4:, k] > w.limit()[4:, k] * 1.03).all() and np.array_equal(x.limit()[:4], w.limit()[:4])
        base, got = chances(M, w, d, k), chances(M, x, d, k)
        moved[v] = {site: got[site] - base[site] for site in base if site != "composite"}
        if v == 3:
            assert np.array_equal(M.known_ref(x, x.limit()), M.known_ref(w, w.limit())), "3: the reference moved with the limits"
            for site in base:
                assert np.array_equal(got[site], base[site]), f"KNOWN_REF 3, {site}: the others' skills moved a chance"
    for site in moved[2]:
        assert (moved[2][site][:4] < -1e-4).all(), f"2, {site}: the cohort's limits did not lower the untouched learners' chances"
        assert (moved[0][site][:4] == 0).all(), f"off, {site}: an untouched learner's chance moved"
        assert (moved[0][site][4:] < 0).any(), "off, the raise moved nobody: the comparison is empty"
    put(M)


def before_3(M):
    """1 and 2 are the code before 3 was added, byte for byte, on the worlds of `off`; 3 is none of 0, 1 and 2."""
    old = BEFORE.get("3") or BEFORE.setdefault("3", {(v, start): run(before3(), start, KNOWN_REF=v) for v in (1, 2) for start in (0, 45)})
    put(M)
    for (v, start), was in old.items():
        now = run(M, start, KNOWN_REF=v)
        diff = [a for a in was if was[a] != now[a]]
        assert was.keys() == now.keys() and not diff, f"KNOWN_REF {v}, from day {start}, differs from the code before 3 in: {diff[:8]}"
    three = run(M, 45, KNOWN_REF=3)
    assert three != before(45) and all(three != old[v, 45] for v in (1, 2)), "KNOWN_REF 3 is one of the other values: the comparison is empty"


def before3():
    """world.py as it was before the commit that added KNOWN_REF 3's norm (HEAD while that is not committed)."""
    def git(*a):
        return subprocess.check_output(["git", *a], cwd=ROOT, text=True)
    add = git("log", "-S", "\nNORM_START = (", "--format=%H", "--", "model/world.py").split()
    src = git("show", f"{add[-1] + '~1' if add else 'HEAD'}:model/world.py")
    assert "NORM_START" not in src and "KNOWN_REF == 2" in src, "the code compared with is not the code just before 3"
    return T.module("world_before_known_ref_3", src)


def snap(w, ret=None):
    """Everything a call leaves behind: each array of the world, its random streams, its log, and what the call returned."""
    out = {a: v.copy() for a, v in vars(w).items() if isinstance(v, np.ndarray)}
    out |= {a: repr(v.bit_generator.state) for a, v in vars(w).items() if isinstance(v, np.random.Generator)}
    out |= {f"log {a}": np.concatenate([np.ravel(b) for b in v]) if len(v) else np.zeros(0) for a, v in w.log.items()}
    if ret is not None:
        out["returned"] = np.concatenate([np.ravel(np.asarray(r, float)) for r in (ret if isinstance(ret, tuple) else (ret,))])
    return out


def unlike(a, b):
    """The entries in which two snapshots differ."""
    assert a.keys() == b.keys(), sorted(set(a) ^ set(b))
    return [n for n in a if (a[n] != b[n] if isinstance(a[n], str) else not np.array_equal(a[n], b[n], equal_nan=True))]


MAY_KEEP_L = ("theta", "peak", "prim", "prim_peak", "sc")  # and the memory arrays (g9_...): see divisors


def divisors(M):
    """The divisor at every line that reads theta / L, on a world where L is not k_tilde. Without growth coupling
    (ABL_GROWTH_COUP 1) the release divides by k_tilde everywhere, so that run is the hand value for a line that follows the
    reference, and the release with coupling is the hand value for a line that keeps L.

    readers   calls that only read a level of knowing: under 1 everything they leave behind equals the release's without
              coupling, and differs from the release's with it (so the line was reached and L mattered there).
    lessons   read the limit only: under 1 they equal the release with coupling, and differ from it without; under 3 they
              equal the release with coupling too.
    talk      revise and discuss_pairs: who changes an answer and how far the fragment weakens follow k_tilde; the gain of a
              learner who took the right answer is G_PRACTICE x ROLE_GAIN_SOCIAL x (1 - theta / L), by hand.
    practice  attempts that teach: under 1, a skill's gain times (1 - theta / k_tilde) is the gain without coupling times
              (1 - theta / L): the same event, the same size, with L in the room to grow. What is written after a gain
              (the fragment, the cue, the memory trace) reads the new level and may differ; nothing else does.
    composite the same for assisted composite questions, also with the halving of an assisted gain on a skill past .75
              switched on (R188_NOHALF 0; the release has it off), and for practice under R55_WE and R188_GAIN: some
              learners are past .75 of k_tilde and under .75 of L, and their gain is cut as without coupling.
    the day   school_day itself, run with R_INTRINSIC as it is and at 0 from the same state: the difference is
              R_INTRINSIC x theta x (1 - theta / L) on the level the day left, also where theta is past k_tilde."""
    put(M)
    w = grown(M)
    M.start_adolescence(w, 0)
    w.log = {a: [] for a in w.log}  # what the 46 days logged is not compared, and copying it is most of the time
    d, k, item = next((d, M.comp(d, q), int(it)) for d in M.TAUGHT for q in (0, 1) for it in w.practice_items[M.comp(d, q)]
                      if w.item_trap[it])
    km = next(c for c in w.mis_comps if c // M.PER_DOMAIN == d)  # a skill of the subject that carries a wrong idea
    item_m = next(int(it) for it in w.practice_items[km] if w.item_trap[it])
    for c in (k, km):  # levels from half of k_tilde to past it, under L
        w.theta[:, c] = w.k_tilde[:, c] * np.linspace(.5, 1.08, N)
    L0 = w.limit()
    assert (w.theta < L0)[:, [k, km]].all() and (L0 / w.k_tilde).min() > 1.01
    assert ((w.theta / w.k_tilde > .75) & (w.theta / L0 < .75))[:, [k, km]].sum(0).min() >= 4, "no learner between the two marks"
    edge = next(e for e, (dom, comps) in enumerate(w.hyper) if k in comps)
    task = [M.comp(M.MATHS, 0), M.comp(M.MATHS, 1), M.comp(M.SCIENCE, 0)]
    skill, skill_m, none, all_ = np.full(N, k), np.full(N, km), np.full(N, -1), np.ones(N, bool)
    r = np.random.default_rng(3)
    y, c, oc = r.random(N) < .5, r.random(N), r.random(N)
    T20 = lambda a: np.tile(a, 20)  # noqa: E731

    def go(call, v, coupled, reps=1, **more):
        """The call on reps copies of the world (each with its own stream), under KNOWN_REF v, with or without coupling."""
        keep = {a: getattr(M, a) for a in more}
        put(M, KNOWN_REF=v, ABL_GROWTH_COUP=0 if coupled else 1, **more)
        real = M.short_item
        try:
            out = []
            for j in range(reps):
                x = copy.deepcopy(w)
                if reps > 1:
                    x.rng = np.random.default_rng([j, 77])
                out.append(snap(x, call(x, x.limit())))
            return out
        finally:
            M.short_item = real
            put(M, **keep)

    def trap(x, ks, idx=None):
        return np.full(len(ks), item)

    def practise(x, fmt, **kw):
        M.short_item = trap
        return M.attempt(x, IDX, d, skill, none, fmt=fmt, **kw)

    def all_unlike(a, b):
        return sorted({n for p, q in zip(a, b) for n in unlike(p, q)})

    readers = {
        "correct_error": (lambda x, L: M.correct_error(x, IDX, skill_m, np.full(N, item_m), c, L), {}),
        "who_knows": (lambda x, L: M.who_knows(x, IDX, skill, all_, L), dict(WHO_KNOWS=1., WHO_FORM="ask")),
        "readiness": (lambda x, L: M.readiness(x, IDX, edge, L), {}),
        "rich_contract": (lambda x, L: M.rich_contract(x, IDX, task, x.theta[np.ix_(IDX, task)], L), {}),
        "rich_score": (lambda x, L: M.rich_score(x, IDX, task, 0), {}),
        "weekly_teaching": (lambda x, L: M.weekly_teaching(x, L), {}),
        "make_friends": (lambda x, L: M.make_friends(x, np.random.default_rng(5)), {}),
        "new_cycle": (lambda x, L: M.new_cycle(x), {}),
        "to_middle_school": (lambda x, L: M.to_middle_school(x, 0), {}),
        "attempt, with help": (lambda x, L: practise(x, "cr", learn=False, log=False), dict(reps=30)),
        "attempt, options": (lambda x, L: practise(x, "mc", learn=False, log=False, help_ok=False), dict(reps=30)),
        "build": (lambda x, L: vars(x).update(vars(M.build(0))), {}),
    }
    for name, (call, more) in readers.items():
        on, bare, rel = go(call, 1, True, **more), go(call, 0, False, **more), go(call, 0, True, **more)
        assert not all_unlike(on, bare), f"{name}: under 1 it is not the release without coupling in {all_unlike(on, bare)[:6]}"
        assert all_unlike(on, rel), f"{name}: under 1 it is the release: the line was not reached, or L is k_tilde there"
        assert not all_unlike(go(call, 3, True, **more, **NORM_1), on), f"{name}: under 3 with a norm of 1 it is not 1"

    for name, call in (("the day's lesson", lambda x, L: (setattr(x, "day", M.DAYS_PER_COMP), M.lessons(x))[1]),
                       ("a lesson on two skills", lambda x, L: M.lessons(x, IDX, [k, km]))):
        on, bare, rel = go(call, 1, True), go(call, 0, False), go(call, 0, True)
        assert not all_unlike(on, rel), f"{name}: under 1 it is not the release in {all_unlike(on, rel)[:6]}"
        assert "theta" in all_unlike(on, bare), f"{name}: the limit did not matter: the comparison is empty"
        assert not all_unlike(go(call, 3, True), rel), f"{name}: under 3 it is not the release"

    gain = M.G_PRACTICE * M.ROLE_GAIN_SOCIAL * np.maximum(0, 1 - w.theta[:, km] / L0[:, km])
    for name, call in (("revise", lambda x, L: M.revise(x, T20(IDX), item_m, T20(y), T20(c), T20(~y), T20(oc))),
                       ("discuss_pairs", lambda x, L: M.discuss_pairs(x, T20(IDX[:20]), T20(IDX[20:]), item_m, y, c))):
        (on,), (bare,), (rel,) = go(call, 1, True), go(call, 0, False), go(call, 0, True)
        assert unlike(on, bare) == ["theta"], f"{name}: under 1, {unlike(on, bare)} are not the release's without coupling"
        assert unlike(on, rel), f"{name}: under 1 it is the release"
        assert not unlike(go(call, 3, True, **NORM_1)[0], on), f"{name}: under 3 with a norm of 1 it is not 1"
        up = on["theta"][:, km] != w.theta[:, km]
        assert up.sum() >= 3 and (on["theta"][:, np.arange(w.theta.shape[1]) != km] == w.theta[:, np.arange(w.theta.shape[1]) != km]).all()
        np.testing.assert_allclose(on["theta"][up, km], (w.theta[:, km] + gain)[up], rtol=0, atol=1e-15, err_msg=name)

    room_k, room_L = np.maximum(0, 1 - w.theta / w.k_tilde), np.maximum(0, 1 - w.theta / L0)
    for name, call in (("practice", lambda x, L: practise(x, "cr")), ("practice, options", lambda x, L: practise(x, "mc")),
                       ("practice, assisted", lambda x, L: practise(x, None, assist=all_))):
        on, bare, rel = (go(call, *a, reps=10) for a in ((1, True), (0, False), (0, True)))
        odd = [n for n in all_unlike(on, bare) if n not in MAY_KEEP_L and not n.startswith("g9_")]
        assert not odd, f"{name}: under 1, {odd[:6]} are not the release's without coupling"
        assert all_unlike(on, rel), f"{name}: under 1 it is the release"
        some = 0
        for p, q in zip(on, bare):
            a, b = (p["theta"] - w.theta) * room_k, (q["theta"] - w.theta) * room_L
            once = (p["help_given"] == w.help_given).all(1)  # a learner who also explained gained twice, the second time from
            np.testing.assert_allclose(a[once], b[once], rtol=1e-9, atol=1e-13,  # the new level: close, not equal
                                       err_msg=f"{name}: the gain's room to grow is not 1 - theta / L")
            np.testing.assert_allclose(a[~once], b[~once], rtol=.01, atol=1e-13, err_msg=f"{name}: a helper's gain")
            some += int(((a > 0) & (room_L - room_k > .01)).sum())
            past = (room_k == 0) & (q["theta"] != w.theta)
            assert not past.any(), "without coupling a learner past k_tilde gained"
        assert some >= 10, f"{name}: too few gains to compare"

    # composite questions, assisted. The memory rule is switched off for this call (G9 0): it gives back part of a forgotten
    # gain at a retrieval, with L, after the gain read here. With R188_NOHALF 0 an assisted gain is halved on a skill past .75.
    comp_call = lambda x, L: M.attempt(x, IDX, d, none, np.full(N, edge), assist=all_, log=False, help_ok=False)  # noqa: E731
    for name, call, more in (("composite", comp_call, dict(G9=0)), ("composite, halved", comp_call, dict(G9=0, R188_NOHALF=0)),
                             ("practice, R55_WE 1", lambda x, L: practise(x, None, assist=all_), dict(R55_WE=1, R188_NOHALF=0)),
                             ("practice, R188_GAIN", lambda x, L: practise(x, None, assist=all_), dict(R188_GAIN=1, R188_RHO=.5)),
                             ("composite, R188_GAIN", comp_call, dict(G9=0, R188_GAIN=1, R188_RHO=.5))):
        on, bare, rel = (go(call, *a, reps=10, **more) for a in ((1, True), (0, False), (0, True)))
        odd = [n for n in all_unlike(on, bare) if n not in MAY_KEEP_L and not n.startswith("g9_")]
        assert not odd, f"{name}: under 1, {odd[:6]} are not the release's without coupling"
        assert all_unlike(on, rel), f"{name}: under 1 it is the release"
        some = 0
        for p, q in zip(on, bare):
            a, b = (p["theta"] - w.theta) * room_k, (q["theta"] - w.theta) * room_L
            np.testing.assert_allclose(a, b, rtol=1e-9, atol=1e-13, err_msg=f"{name}: the gain is not the release's without coupling, with L's room")
            some += int(((a > 0) & (room_L - room_k > .01)).sum())
        assert some >= 10, f"{name}: too few gains to compare"

    # the day's growth, through school_day
    for v in (1, 2, 3):
        put(M, KNOWN_REF=v)
        x, x0 = copy.deepcopy(w), copy.deepcopy(w)
        r_int = M.R_INTRINSIC
        try:
            M.school_day(x)
            M.R_INTRINSIC = 0.0
            M.school_day(x0)
        finally:
            M.R_INTRINSIC = r_int
        assert r_int > 0 and x0.day % 5 != 0, "a week's end: more than the day's growth follows"
        Lx = x0.limit()
        want = x0.theta + r_int * x0.theta * np.maximum(0, 1 - x0.theta / Lx)
        np.testing.assert_allclose(x.theta, want, rtol=0, atol=1e-15, err_msg=f"KNOWN_REF {v}: the day's growth is not toward L")
        past = (x0.theta >= known_ref_of(M, x0)) & (x0.theta < Lx)
        assert past.sum() >= (20, 1, 1)[v - 1] and (x.theta[past] > x0.theta[past]).all(), f"KNOWN_REF {v}: no learner past the reference grew ({past.sum()})"
    put(M)


def known_ref_of(M, w):
    return np.array(M.known_ref(w, w.limit()))


def copies(M):
    """The evaluator's own copies read the same reference: its scoring (workarounds._score) gives test_score's answers under
    0, 1 and 2 and they differ between the values; its terciles (evaluate.group_masks) are cut on the level over the reference."""
    from evaluator import evaluate, workarounds
    put(M)
    w = grown(M, days=12)
    ks = [int(M.comp(M.MATHS, q)) for q in range(2)]
    seen = []
    for v in (0, 1, 2, 3):
        put(M, KNOWN_REF=v)
        a = M.test_score(copy.deepcopy(w), M.MATHS, n_items=40, form=9101, comps=ks)
        b = workarounds.test_score_form_reference(M, copy.deepcopy(w), M.MATHS, ks)
        assert np.array_equal(a, b), f"KNOWN_REF {v}: the evaluator's scoring is not test_score's"
        seen.append(a)
        m0 = M.comp(M.MATHS, 0)
        lvl = (w.theta / M.known_ref(w, w.limit()))[:, m0:m0 + M.PER_DOMAIN].mean(1)
        got = evaluate.group_masks(M, w, "all")
        assert np.array_equal(got["t1"], lvl <= np.quantile(lvl, 1 / 3)) and np.array_equal(got["t3"], lvl > np.quantile(lvl, 2 / 3))
    assert not any(np.array_equal(seen[0], seen[v]) for v in (1, 2, 3)), "the reference did not matter"
    x = copy.deepcopy(w)  # thirteen learners' other subjects tripled: their maths limits rise, their maths levels do not
    x.theta[:13, m0 + M.PER_DOMAIN:] *= 3
    put(M)
    was, now = evaluate.group_masks(M, w, "all")["t1"], evaluate.group_masks(M, x, "all")["t1"]
    assert not np.array_equal(was, now), "off, the terciles did not move with the limits: the comparison is empty"
    put(M, KNOWN_REF=1)
    assert np.array_equal(evaluate.group_masks(M, w, "all")["t1"], evaluate.group_masks(M, x, "all")["t1"]), "under 1 the terciles read the limit"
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


def after(anchor, line):
    """The swap that drops the first `line` after `anchor` in world.py (the lines are the same in many functions)."""
    src = T.WORLD.read_text()
    i = src.index(anchor)
    j = src.index(line, i) + len(line)
    assert src.count(src[i:j]) == 1
    return [(src[i:j], src[i:j - len(line)], 1)]


TESTS = [reference, norm, sites, neighbour, neighbour_off, others, gains, divisors, copies, real_world_off, off, before_3, neutral]
KN = "    if KNOWN_REF:\n        kn = known(kn_at(idx, k_c)) * is_short\n"
SCORE = "    if KNOWN_REF:\n        Lk = np.take_along_axis(known_ref(w, w.limit()), k, 1)\n"
PROBE = "    L = known_ref(w, L)  # KNOWN_REF: a probe reads L as a level of knowing only\n"
READ = "    L = known_ref(w, L)  # KNOWN_REF: read here as a level of knowing only\n"
ATTAIN = "    L = known_ref(w, L)  # KNOWN_REF: attainment is a level of knowing\n"
OTHERS = "(_others_sum(L) / _others_sum(w.k_tilde))"
FAULTS = {
    "1 reads the limit": [("    if KNOWN_REF == 1:\n        return w.k_tilde\n", "    if KNOWN_REF == 1:\n        return L\n", 1)],
    "1 reads the own limit of the skill before": [("        return w.k_tilde\n", "        return np.roll(w.k_tilde, 1, 1)\n", 1)],
    "2 counts the learner in the cohort": [(OTHERS, "(L.sum(0) / w.k_tilde.sum(0))", 1)],
    "2 takes the learner's own limit off the cohort's sum": [(OTHERS, "((L.sum(0) - L) / (w.k_tilde.sum(0) - w.k_tilde))", 1)],
    "2 adds the learner's own limit": [(OTHERS, "((L.sum(0) + L) / (w.k_tilde.sum(0) - w.k_tilde))", 1)],
    "2 scales the limit, not the own limit": [("        return w.k_tilde * " + OTHERS, "        return L * " + OTHERS, 1)],
    "2 swaps the two sums": [(OTHERS, "(_others_sum(w.k_tilde) / _others_sum(L))", 1)],
    # 3
    "3 scales the limit, not the own limit": [("        return w.k_tilde * known_norm(w)\n", "        return L * known_norm(w)\n", 1)],
    "3 divides the own limit by the norm": [("        return w.k_tilde * known_norm(w)\n", "        return w.k_tilde / known_norm(w)\n", 1)],
    "3 reads the live cohort": [("        return w.k_tilde * known_norm(w)\n", "        return w.k_tilde * (L.sum(0) / w.k_tilde.sum(0))\n", 1)],
    "3 reads the other learners, as 2": [("        return w.k_tilde * known_norm(w)\n", "        return w.k_tilde * " + OTHERS + "\n", 1)],
    "3 is the own limit, as 1": [("        return w.k_tilde * known_norm(w)\n", "        return w.k_tilde\n", 1)],
    "3's norm does not rise with the day": [("np.array(NORM_RISE) * w.day", "np.array(NORM_RISE) * 0", 1)],
    "3's norm rises with the calendar day": [("np.array(NORM_RISE) * w.day", "np.array(NORM_RISE) * calendar(w.day)", 1)],
    "3's summer step is added": [("- np.array(NORM_SUMMER) * after", "+ np.array(NORM_SUMMER) * after", 1)],
    "3's summer step reads the day, not the clock": [("    after = w.decay_cal >= calendar(SUMMER_AT)\n", "    after = w.day >= SUMMER_AT\n", 1)],
    "3's summer step waits a day": [("    after = w.decay_cal >= calendar(SUMMER_AT)\n", "    after = w.decay_cal > calendar(SUMMER_AT)\n", 1)],
    "3's summer step is never taken": [("    after = w.decay_cal >= calendar(SUMMER_AT)\n", "    after = False\n", 1)],
    "3 runs without growth coupling": [("        if ABL_GROWTH_COUP:\n            raise ValueError(\"KNOWN_REF 3", "        if False:\n            raise ValueError(\"KNOWN_REF 3", 1)],
    "a norm constant is not the fitted one": [("NORM_START = (1.09556,", "NORM_START = (1.09557,", 1)],
    "a summer constant is not the fitted one": [("NORM_SUMMER = (0.0414584,", "NORM_SUMMER = (0.0414585,", 1)],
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
    "2 leaves out the next learner, not this one": [
        (OTHERS, "(np.roll(_others_sum(L), 1, 0) / np.roll(_others_sum(w.k_tilde), 1, 0))", 1)],
    # a line that should follow the reference keeps the limit
    "correct_error keeps the limit": after("def correct_error(", READ),
    "weekly_teaching keeps the limit": after("def weekly_teaching(", READ),
    "who_knows keeps the limit": after("def who_knows(", READ),
    "readiness keeps the limit": after("def readiness(", READ),
    "rich_contract keeps the limit": after("def rich_contract(", READ),
    "rich_score keeps the limit": after("def rich_score(", "        if KNOWN_REF:\n            frac = th / known_ref(w, L)[np.ix_(idx, task_comps)]\n"),
    "revise keeps the limit": after("def revise(", "    if KNOWN_REF:\n        own = w.theta[idx, k] / known_ref(w, w.limit())[idx, k]\n"),
    "discussion: building the answer together keeps the limit": after(
        "def discuss_pairs(", "        share = 0.5 * (w.theta[a, k] / Lkn[a, k] + w.theta[b, k] / Lkn[b, k])\n"),
    "discussion: how far the fragment weakens keeps the limit": after(
        "def _discussion_learning(", "    if KNOWN_REF:  # the gain above kept L; how far the fragment weakens reads the level of knowing\n        frac = known_frac\n"),
    "make_friends keeps the limit": after("def make_friends(", ATTAIN),
    "the next cycle's start keeps the limit": after("def new_cycle(", ATTAIN),
    "the next cycle's familiarity reads the last day's norm": [
        ("    w.day, w.decay_cal = 0, 0  # before the familiarity: KNOWN_REF 3 reads the norm of the new cycle's first day\n", "", 1),
        ("    w.cycle += 1\n", "    w.day, w.decay_cal = 0, 0\n    w.cycle += 1\n", 1)],
    "the next cycle's familiarity keeps the limit": after(
        "def new_cycle(", "    if KNOWN_REF:\n        w.fam = np.clip(w.theta / known_ref(w, w.limit()), 0, 1)\n"),
    "middle-school classes keep the limit": after("def to_middle_school(", ATTAIN),
    "starting familiarity keeps the limit": after("def build(", "    if KNOWN_REF:\n        w.fam = np.clip(theta / known_ref(w, w.limit()), 0, 1)\n"),
    "which friend is asked keeps the limit": after("def attempt(", "            if KNOWN_REF:\n                wgt = has * np.exp(HELP_SEL * kn_at(fr0, ak[:, None]))\n"),
    "the helper's level keeps the limit": after("def attempt(", "            if KNOWN_REF:\n                frac_h = kn_at(best, ak)\n"),
    "elimination keeps the limit": after("def attempt(", "        if KNOWN_REF:\n            fr = np.clip(kn_at(idx[pick], k_c[pick]), 0, 1)\n"),
    "careless slips keep the limit": after(
        "def attempt(", "        if KNOWN_REF:\n            automated = is_short & (kn_at(idx, k_c) > auto_at(ROLE_AUTO_BEHAV))\n"),
    "the halving on a composite question keeps the limit": after(
        "def attempt(", "            if KNOWN_REF:\n                automated = kn_at(*np.ix_(i, comps)) > auto_at(ROLE_AUTO_LOAD)\n"),
    "R55_WE's halving keeps the limit": after("def attempt(", "                if KNOWN_REF:\n                    g = gain[is_short] * np.where(assist[is_short], R55_GAIN, 1.0) * np.where(\n                        assist[is_short] & (kn_at(i, k) > auto_at(ROLE_AUTO_LOAD)), 0.5, 1.0)\n"),
    "the load of known steps keeps the limit (short)": after(
        "def attempt(", "            if KNOWN_REF:\n                kstep[is_short] = _r188_known(kn_at(idx[is_short], ks))\n"),
    "the load of known steps keeps the limit (composite)": after(
        "def attempt(", "            if KNOWN_REF:\n                k8 = _r188_known(kn_at(*np.ix_(idx[m8], c8)))\n"),
    "R188_GAIN's cost keeps the limit (short)": [("                if R188_GAIN and KNOWN_REF:\n                    g = gain", "                if R188_GAIN and not KNOWN_REF:\n                    g = gain", 1)],
    "R188_GAIN's cost keeps the limit (composite)": [("            if R188_GAIN and KNOWN_REF:\n                mult = mult0", "            if R188_GAIN and not KNOWN_REF:\n                mult = mult0", 1)],
    # a gain's room to grow moves to the reference
    "a lesson grows toward the reference": [
        ("        gain = G_LESSON * rate(w)[:, None] * prep * np.maximum(0, 1 - w.theta[:, ks] / L[:, ks])\n",
         "        gain = G_LESSON * rate(w)[:, None] * prep * np.maximum(0, 1 - w.theta[:, ks] / known_ref(w, L)[:, ks])\n", 1)],
    "a lesson on named skills grows toward the reference": [
        ("prep * np.maximum(0, 1 - th / Li)\n", "prep * np.maximum(0, 1 - th / known_ref(w, L)[np.ix_(idx, ks)])\n", 1)],
    "3's step is taken in the first cycle only": [("    after = w.decay_cal >= calendar(SUMMER_AT)\n",
                                                    "    after = w.decay_cal >= calendar(SUMMER_AT) and w.cycle == 0\n", 1)],
    "3's norm stops rising at day 270": [("np.array(NORM_RISE) * w.day", "np.array(NORM_RISE) * min(w.day, 270)", 1)],
    "starting familiarity keeps the limit, under 3 only": [
        ("    if KNOWN_REF:\n        w.fam = np.clip(theta / known_ref", "    if KNOWN_REF in (1, 2):\n        w.fam = np.clip(theta / known_ref", 1)],
    "revise keeps the limit, under 3 only": [
        ("    if KNOWN_REF:\n        own = ", "    if KNOWN_REF in (1, 2):\n        own = ", 1)],
    "a lesson grows toward the reference, under 3 only": [
        ("        gain = G_LESSON * rate(w)[:, None] * prep * np.maximum(0, 1 - w.theta[:, ks] / L[:, ks])\n",
         "        gain = G_LESSON * rate(w)[:, None] * prep * np.maximum(0, 1 - w.theta[:, ks] / (known_ref(w, L) if KNOWN_REF == 3 else L)[:, ks])\n", 1)],
    "the day's growth is toward the reference, under 3 only": [
        ("    w.theta += R_INTRINSIC * w.theta * np.maximum(0, 1 - w.theta / L)\n",
         "    w.theta += R_INTRINSIC * w.theta * np.maximum(0, 1 - w.theta / (known_ref(w, L) if KNOWN_REF == 3 else L))\n", 1)],
    "the day's growth is toward the reference": [
        ("    w.theta += R_INTRINSIC * w.theta * np.maximum(0, 1 - w.theta / L)\n",
         "    w.theta += R_INTRINSIC * w.theta * np.maximum(0, 1 - w.theta / known_ref(w, L))\n", 1)],
    "a composite question grows toward the reference": [
        ("mult * np.maximum(0, 1 - th / Lm)\n", "mult * np.maximum(0, 1 - th / Lkn[np.ix_(i, comps)])\n", 1)],
    "discussion grows toward the reference": [
        ("    w.theta[up, k] += G_PRACTICE * ROLE_GAIN_SOCIAL * np.maximum(0, 1 - frac)\n",
         "    w.theta[up, k] += G_PRACTICE * ROLE_GAIN_SOCIAL * np.maximum(0, 1 - known_frac)\n", 1)],
    "explaining to a friend grows toward the reference": [
        ("ROLE_GAIN_SOCIAL * np.maximum(0, 1 - w.theta[eb, ek] / L[eb, ek])\n",
         "ROLE_GAIN_SOCIAL * np.maximum(0, 1 - kn_at(eb, ek))\n", 1)],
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
    quick = [t for t in TESTS if t not in (real_world_off, off, before_3, neutral)]
    for name, swaps in FAULTS.items():
        M = T.planted(name, *swaps)
        by = next((t.__name__ for t in quick + [real_world_off, off, before_3] if T.catches([t], M)), None)  # not neutral: see the top
        assert by, f"no test catches: {name}"
        print(f"  {name}: {by}")


if __name__ == "__main__":
    test_settings()
    test_all()
    test_faults()
    print(f"KNOWN REFERENCE: PASS (off = the code before; 1 and 2 = the code before 3; the norm by hand; nobody else moves a reference under 3; no change without growth coupling; hand values at the sites; the divisor at every line; "
          f"a neighbour moves nothing with it on and does with it off; gains keep the limit; {len(FAULTS)} faults, each caught)")
