"""Age, capacity and adolescence, worked by hand: how old a learner is, how much they can hold in mind, puberty and what it does.

world.age, World.capacity, world.puberty, world.peer_weight, world.weekly_adolescence, the optimism line of world.weekly_beliefs,
world.start_adolescence, world.new_cycle and world.to_middle_school.

THE RULE  age = 8.5 + 2 x cycle + day / 180 (a cycle is two grades of 180 school days each).
          capacity = 3 + .8 b + .25 x (age - 8.5), b the learner's general ability.
          The rest acts only once adolescence is started (w.adol; no release run starts it):
              puberty P    = sigmoid((age - the learner's onset) / P_WIDTH)
              peer weight  = (1 + P) x max(0, 1 - RESIST_SLOPE x max(0, age - 14))
              each week, in the taught subjects:
                  gap    = max(0, AUT_NEED0 + AUT_P x P - the autonomy the learner's class offers)
                  value  falls by FIT_V x gap, the mastery goal by FIT_G x gap
                  value  rises by TV_W x teacher support x (1 + LOW_W x how far below the class mean, in SDs)
              then, in every subject, value moves FRIEND_V x peer weight of the way to the friends' mean value
              own standing, as self-concept reads it, is raised by OPT0 - OPT_SLOPE x (age - 8.5)
          A new cycle starts every component at its level when adolescence started x exp(CARRY x z), z the learner's attainment
          (mean share of the limit over the taught components) in SDs of the cohort. A middle school sorts learners into classes
          by level plus noise, and draws colder teachers, less autonomy and a more competitive climate.

AGE       day 90 is 9.0; day 270 of cycle 2 is 14.0. NO_AGE_INPUT 1 drops the cycle. The end of a cycle and the start of the next
          are the same age and the same capacity.
CAPACITY  three learners on two days and in two cycles; NO_AGE_INPUT leaves it alone. The growth is CAP_GROWTH a school year of
          180 days: at 0 capacity is 3 + .8 b at every age, at .5 it grows twice as fast; the same under the learning-conditions
          branch (CARRY_KAPPA), which adds .8 x the conditions level.
RICH      the rich task, the other reader of capacity, scores the same with growth as with ability raised to give the same capacity.
PUBERTY   at 12: onsets 12, 12 -/+ .5 ln 3 and 13 give .5, .75, .25 and sigmoid(-2). Peer weight 1.5, 1.75, 1.25; at 15 it is
          x .85, at 22 it is 0. Before adolescence starts: 0 and 1.
WEEK      four learners in two classes with friends, every number worked out beside it; a learner without friends; the untaught
          subjects, which only the friends' pull moves. With the value stack (V8_ADOL 1) support is the cohort's mean.
          FIT_V .004 a week at a gap of 1 is .144 over the 36 weeks of a school year.
OPTIMISM  one week of self-concept with and without adolescence: at 12 the gap in the taught subjects is .0047880, at 16 it is
          -.0079800; a learner with a subject unpractised is not moved.
START     onsets from the stream seed + 7101 around 12 with SD 1; every class offers AUT_ELEM; the starting levels are kept.
CYCLE     attainment .1, .3, .5, .7 by quarters of the cohort: z -/+ 3 / sqrt 5 and -/+ 1 / sqrt 5. Only taught components count.
          Practice history is cleared; ability, value, self-concept and friends carry.
SCHOOL    eight learners, classes of three: one learner's noise lifts them a class. Warmth, autonomy and climate by hand.
CARRIED   sequential attention across a new cycle. A learner with commonality .4 and discrimination .7 on a component: after the
          cycle discrimination is 0 and commonality still .4 (and so again after a second), worth D2_B x .4 x 1 = .2 logits on that component's place in the
          new curriculum (no neighbour similar). With D2_CYCLE_RESET 1 commonality is 0 for everyone and the term is 0. In
          the off run: D2_CYCLE_RESET 0 equals the code before the switch, 1 the code that always clears it.
CALLED    the weekly rule runs once in a week's update, after value's and before belonging's, on class standing (0 where a subject was
          not practised), and only once adolescence is started. The optimism also enters the copy of self-concept kept for value.
OFF RUN   (40 learners; 6 school days, a new cycle, 6 more; V8_ADOL 1 where adolescence is started.) NO_AGE_INPUT 1 equals, byte
          for byte, the code with the cycle cut out of age(); capacity still grows across cycles. A run that never starts
          adolescence equals the code with every adolescence line cut. At the release settings a run that starts adolescence
          stops at the first weekly update (the value stack refuses it unless V8_ADOL is 1).
          CAP_GROWTH 0 (clean_switches no_capacity_growth) equals the code with the growth term cut from World.capacity; at .25
          the run is that of the code with the literal .25, as it was before the constant. In a run of one cycle, which every
          release run is, CAP_GROWTH 0 without adolescence equals the code with the growth term and every adolescence line cut
          and age() returning 8.5 always: the registry's null (no age dependence). The one age such a run reads is the year's
          starting age, 8.5 for everyone, for the bedtime table. Across cycles it needs NO_AGE_INPUT 1 as well (the bedtime
          table reads the new year's age), and even then a new cycle starts each learner by last cycle's attainment (CARRY) on
          the next curriculum: nothing switches that off.
SCRIPT    adolescence.py starts its cohort with V8_ADOL 1, so its first weekly update runs at the release settings; the same
          cohort with V8_ADOL 0 is still refused. The whole command on cycles of 12 days: it passes the move to middle school and
          prints its verdict, on the seed it is given; value is the stack's value plus the adolescence offset at every update.
FAULTS    each fault planted in world.py's source fails at least one of the above; an unchanged copy passes them all.

Not covered: the size of any constant (all 19 are judgement); adolescence.py on its full
cycles of 360 days, and whether its five checks hold; a run of one cycle read through the harness; other seeds and cohort sizes; age_precycles and the AGE_CYCLES path of build; the sleep table and
the V8F_AF age terms that also read age(); COND_LEVEL; make_friends (test_peer_help_rule.py); whether learners develop this way.

    python3 checks/test_age_rule.py
"""
import contextlib
import io
import json
import os
import sys
import tempfile
import warnings
from pathlib import Path
from types import SimpleNamespace

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ["OVERRIDE"] = ""
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
from checks import source_variant  # noqa: E402  (model/checks.py)

SRC = (MODEL / "world.py").read_text()
N, HALF_LN3 = 32, .54930614433
SETTINGS = dict(N_LEARNERS=N, NO_AGE_INPUT=0, CAP_GROWTH=.25, ONSET_MEAN=12.0, ONSET_SD=1.0, P_WIDTH=.5, RESIST_SLOPE=.15, AUT_NEED0=0.0, AUT_P=1.0,
                AUT_ELEM=.5, AUT_MS=-.5, FIT_V=.004, FIT_G=.01, TV_W=.004, LOW_W=1.0, FRIEND_V=.02, OPT0=.2, OPT_SLOPE=.04, WARM_DROP=.6,
                CLIM_SHIFT=.5, CARRY=.4, V8_ADOL=0, V8E=0, V8E2=1, V8F=1, V8F_AF=0, COND_LEVEL=0.0, CARRY_KAPPA=0.0, KNOWN_REF=0,
                RHO_SELF=.10, V8E2_S=.57, V8E2_A=.4, V8E2_C=0.0, V8E2_LAM=.5, CLASS_SIZE=25, TEACHER_KNOWS=None, ABL_GROWTH_COUP=0, D2_CYCLE_RESET=0,
                IL_D2=1, D2_B=.5)
KEEP = {}


def near(got, want, tol=1e-9):
    return np.shape(got) == np.shape(want) and bool(np.all(np.abs(np.asarray(got, float) - np.asarray(want, float)) <= tol))


def at(cycle, day, onset=(), adol=True):
    return SimpleNamespace(cycle=cycle, day=day, adol=adol, onset=np.array(onset, float))


def age(M):
    assert near(M.age(at(0, 90)), 9.0) and near(M.age(at(2, 270)), 14.0) and near(M.age(at(1, 0)), 10.5)
    assert near(M.age(at(0, 360)), M.age(at(1, 0)))
    M.NO_AGE_INPUT = 1
    assert near(M.age(at(2, 270)), 10.0) and near(M.age(at(0, 90)), 9.0)


def real(M):
    if id(M) not in KEEP:
        KEEP[id(M)] = (M, M.build(0))  # M is kept so that its id stays its own
    return M.branch(KEEP[id(M)][1])


def capacity(M):
    w = real(M)
    w.b[:] = 9.0
    w.b[[7, 2, 30]] = .5, -1.25, 0.0
    for cycle, day, want in ((0, 36, [3.45, 2.05, 3.05]), (0, 180, [3.65, 2.25, 3.25]), (1, 36, [3.95, 2.55, 3.55]), (3, 0, [4.9, 3.5, 4.5])):
        w.cycle, w.day = cycle, day
        assert near(w.capacity()[[7, 2, 30]], want) and w.capacity().shape == (N,)
        M.NO_AGE_INPUT = 1
        assert near(w.capacity()[[7, 2, 30]], want)  # capacity keeps its own clock
        M.NO_AGE_INPUT = 0
    w.cycle, w.day = 0, 360
    end = w.capacity()
    w.cycle, w.day = 1, 0
    assert near(end, w.capacity())
    for cycle, day in ((0, 36), (1, 36), (3, 0)):
        w.cycle, w.day = cycle, day
        M.CAP_GROWTH = 0.0
        assert (w.capacity() == 3.0 + 0.8 * w.b).all() and near(w.capacity()[[7, 2, 30]], [3.4, 2.0, 3.0])
        M.CARRY_KAPPA, w.cond, w.cond_hist = .5, 1.0, 0.0  # the conditions level in effect is .5: + .8 x .5
        assert near(w.capacity()[[7, 2, 30]], [3.8, 2.4, 3.4])
        M.CAP_GROWTH = .5
        grown = .5 * (day + 360 * cycle) / 180
        assert near(w.capacity()[[7, 2, 30]], np.array([3.8, 2.4, 3.4]) + grown)
        M.CARRY_KAPPA, w.cond = 0.0, 0.0
        assert near(w.capacity()[[7, 2, 30]], np.array([3.4, 2.0, 3.0]) + grown)
        M.CAP_GROWTH = .25


def puberty(M):
    M.N_LEARNERS = 4
    onset = [12, 12 - HALF_LN3, 12 + HALF_LN3, 13]
    w = at(1, 270, onset)  # 8.5 + 2 + 1.5 = 12
    assert near(M.puberty(w), [.5, .75, .25, .1192029220]) and near(M.peer_weight(w), [1.5, 1.75, 1.25, 1.1192029220])
    w = at(3, 90, [15, 15 - HALF_LN3, 15 + HALF_LN3, 14])  # 15: one year past 14
    assert near(M.puberty(w), [.5, .75, .25, .8807970780]) and near(M.peer_weight(w), [1.275, 1.4875, 1.0625, 1.5986775163])
    w = at(2, 270, onset)  # 14: nobody resists yet
    assert near(M.peer_weight(w), 1 + M.puberty(w)) and (M.puberty(w) > .88).all()
    assert near(M.peer_weight(at(6, 270, onset)), [0, 0, 0, 0])  # 22: 1 - .15 x 8 is below 0
    for w in (at(1, 270, onset, adol=False), at(1, 270, None, adol=False), at(3, 90, None, adol=False)):  # at 12, and at 15
        assert near(M.puberty(w), [0, 0, 0, 0]) and near(M.peer_weight(w), [1, 1, 1, 1])
    M.NO_AGE_INPUT = 1
    assert near(M.puberty(at(1, 270, [10, 10 - HALF_LN3, 10 + HALF_LN3, 11])), [.5, .75, .25, .1192029220])  # read as 10.0


def four(M, friends=True):
    """Four learners aged 12; classes 0 (offering .6) and 1 (offering -.5). P is .5, .75, .25 and .9: gaps 0 (not -.1), .15, .75 and 1.4."""
    M.N_LEARNERS = 4
    w = at(1, 270, [12, 12 - HALF_LN3, 12 + HALF_LN3, 12 - 2 * HALF_LN3])
    w.cls, w.aut_offer, w.tsup = np.array([0, 0, 1, 1]), np.array([.6, -.5]), np.array([.5, -1.0, 2.0, .25])
    w.value = np.array([[0, .1, .2, .3, .4, .5], [1, 1, 1, 1, 1, 1], [-1, -.5, 0, .5, 1, 1.5], [2, 2, 2, 2, -2, -2]], float)
    w.goal_state = np.zeros((4, 6, 4))
    w.goal_state[:] = np.arange(4) + 10 * np.arange(6)[:, None]
    w.friends = np.array([[1, 2], [0, -1], [3, -1], [-1, -1]]) if friends else np.full((4, 2), -1)
    z = np.array([[0, -1, 0, 0, -3, -3], [2, 2, 2, 2, 2, 2], [-.5, 0, 0, -2, 0, 0], [-1, -1, -1, -1, -1, -1]], float)
    return w, z


def week(M):
    w, z = four(M)
    goal = w.goal_state.copy()
    M.weekly_adolescence(w, z)
    # fit takes .004 x gap off: 0, .0006, .003, .0056. The teacher adds .004 x support x (1 + low): .002 (.004 where low is 1),
    # -.004, .008 (.012 at low .5, .024 at low 2), .001 x 2. Before friends:
    #   0: .002, .104, .202, .302, .4, .5     1: .9954 x 4, 1, 1     2: -.991, -.495, .005, .521, 1, 1.5     3: 1.9964 x 4, -2, -2
    # friends: 0 moves .02 x 1.5 of the way to the mean of 1 and 2, 1 moves .02 x 1.75 to 0, 2 moves .02 x 1.25 to 3, 3 has none
    assert near(w.value, [[.002006, .108386, .210946, .315686, .418, .5225],
                          [.960631, .964201, .967631, .971131, .979, .9825],
                          [-.916315, -.432715, .054785, .557885, .925, 1.4125],
                          [1.9964, 1.9964, 1.9964, 1.9964, -2, -2]])
    want = goal.copy()
    want[:, :4, M.MAP] -= np.array([0, .0015, .0075, .014])[:, None]  # .01 x gap, the mastery goal of the taught subjects alone
    assert near(w.goal_state, want) and M.MAP == 0 and M.TAUGHT == (0, 1, 2, 3)
    assert not hasattr(w, "f_adol")
    w, z = four(M)
    w.friends = np.array([[-1, -1], [-1, 0], [-1, -1], [-1, -1]])  # learner 1 alone has a friend, in the second place
    M.weekly_adolescence(w, z)
    assert near(w.value[[0, 1]], [[.002, .104, .202, .302, .4, .5], [.960631, .964201, .967631, .971131, .979, .9825]])
    M.V8_ADOL = 1  # the value stack: support is the cohort's mean, .4375, for everyone: .00175 x (1 + low)
    w, z = four(M, friends=False)
    w.f_vbase = np.full((4, 6), .1) * np.arange(1, 7)
    M.weekly_adolescence(w, z)
    assert near(w.value, [[.00175, .1035, .20175, .30175, .4, .5], [1.00115, 1.00115, 1.00115, 1.00115, 1, 1],
                          [-1.000375, -.50125, -.00125, .50225, 1, 1.5], [1.9979, 1.9979, 1.9979, 1.9979, -2, -2]])
    assert near(w.f_adol, w.value - np.array([.1, .2, .3, .4, .5, .6]))  # what adolescence has added to V8F's value
    M.V8F = 0
    w, z = four(M, friends=False)
    w.f_vbase = np.zeros((4, 6))
    M.weekly_adolescence(w, z)
    assert not hasattr(w, "f_adol")


def stacked(M):
    M.V8_ADOL = 1
    w, z = four(M)  # with friends: the offset holds the friends' pull too, so it is taken last
    w.f_vbase = np.full((4, 6), .1) * np.arange(1, 7)
    M.weekly_adolescence(w, z)
    # before friends, subject 5: .5, 1, 1.5, -2; learner 0 moves .03 of the way to 1.25, 1 .035 to .5, 2 .025 to -2
    assert near(w.value[:, 5], [.5225, .9825, 1.4125, -2]) and near(w.f_adol[:, 5], [-.0775, .3825, .8125, -2.6])
    M.V8E = M.V8E2 = 0  # V8_ADOL without the value stack: each learner's own support, as at V8_ADOL 0
    w, z = four(M, friends=False)
    w.f_vbase = np.zeros((4, 6))
    M.weekly_adolescence(w, z)
    assert near(w.value[:, 0], [.002, .9954, -.991, 1.9964]) and not hasattr(w, "f_adol")


def called(M):
    M.V8_ADOL = 1
    calls = []
    M.value_update = lambda w: calls.append("value")
    M.weekly_adolescence = lambda w, z: calls.append(z.copy())
    M.weekly_belonging = lambda w, z: calls.append("belonging")
    for adol in (True, False):
        w = real(M)
        if adol:
            M.start_adolescence(w, 0)
        w.cls = np.repeat([0, 1], N // 2)
        w.week_n[:] = 10
        w.week_correct[:] = (np.tile([3, 7], N // 2) + 2 * w.cls)[:, None]  # class 0 at .3 and .7, class 1 at .5 and .9
        w.week_n[5, 2] = 0
        del calls[:]
        M.weekly_beliefs(w)
        if not adol:
            assert len(calls) == 2 and calls == ["value", "belonging"]
            continue
        assert [c if isinstance(c, str) else "adolescence" for c in calls] == ["value", "adolescence", "belonging"]
        want = np.tile([-1.0, 1.0], N // 2)[:, None] * np.ones(M.N_DOMAINS)  # one SD from the class mean, not from the cohort's
        rest = [d for d in range(M.N_DOMAINS) if d != 2]
        assert near(calls[1][:, rest], want[:, rest], 1e-4) and calls[1][5, 2] == 0 and not np.isnan(calls[1]).any()


def optimism(M):
    M.V8_ADOL = 1  # without it the value stack refuses to run with adolescence
    # .57 x (.10 + .4 x .10) x (.2 - .04 x 3.5), x (.2 - .04 x 7.5), and at 11.5 x (.2 - .04 x 3)
    for cycle, day, gap in ((1, 270, .0047880), (3, 270, -.0079800), (1, 180, .0063840)):
        beta, copy = {}, {}
        for adol in (False, True):
            w = real(M)
            if adol:
                M.start_adolescence(w, 0)
            w.cycle, w.day = cycle, day
            w.week_n[:] = 10
            w.week_correct[:] = (np.arange(N)[:, None] * 3 + np.arange(M.N_DOMAINS) * 5) % 11
            w.week_n[5, 2] = 0  # learner 5 did not practise subject 2 this week
            beta[adol], copy[adol] = w.beta.copy(), w.f_bach.copy()
            M.weekly_beliefs(w)
            beta[adol], copy[adol] = w.beta - beta[adol], w.f_bach - copy[adol]
        want = np.zeros((N, M.N_DOMAINS))
        want[:, :4] = gap
        want[5] = 0
        assert near(copy[True] - copy[False], want)  # the copy kept for value
        assert near(beta[True] - beta[False], want) and np.abs(np.delete(beta[False], 5, 0)[:, :4]).min() > 0 and not beta[True][5].any()


def start(M):
    w = real(M)
    assert not w.adol and w.onset is None and w.aut_offer is None
    w.theta[:] = np.arange(N)[:, None] + np.arange(M.K) / 100
    M.start_adolescence(w, 5)
    assert w.adol and near(w.onset, np.random.default_rng(7106).normal(12.0, 1.0, size=N), 0)
    assert near(w.aut_offer, [.5] * (w.cls.max() + 1)) and w.cls.max() == 1
    assert near(w.theta_start, w.theta, 0) and w.theta_start is not w.theta
    M.V8_ADOL = 1
    w = real(M)
    M.start_adolescence(w, 5)
    assert near(w.f_adol, np.zeros((N, M.N_DOMAINS)), 0)  # adolescence has added nothing to value yet


def cycle(M):
    w = real(M)
    M.start_adolescence(w, 0)
    w.M[:], w.k_tilde[:] = 0, 2.0
    w.k_tilde[::4], w.k_tilde[:, 3] = 8.0, 4.0  # limits of their own: attainment is a share of the limit, not an amount
    start = w.theta_start = 1 + np.arange(N)[:, None] / 10 + np.arange(M.K) / 100
    share = np.tile([.1, .3, .5, .7], N // 4)  # learners 0, 4, 8, ... at .1 of every taught limit, and so on
    w.theta[:, :32] = share[:, None] * w.k_tilde[:, :32]
    w.theta[:, 32:] = np.arange(N)[::-1, None]  # the untaught components, which must not count
    carried = {k: getattr(w, k).copy() for k in ("b", "value", "beta", "friends", "psi", "onset", "k_tilde")}
    w.day, w.cycle = 360, 1
    w.prac_n[:], w.discrim[:], w.chunked[:], w.half[:], w.last_prac[:] = 3, 1.5, True, 20.0, 7
    w.log["day"].append(np.arange(3))
    M.new_cycle(w)
    # mean .4, SD sqrt .05: z = -3 / sqrt 5, -1 / sqrt 5, 1 / sqrt 5, 3 / sqrt 5; exp(.4 z):
    factor = np.tile([.5847000405, .8362016907, 1.1958837337, 1.7102786571], N // 4)
    assert near(w.theta, start * factor[:, None]) and near(w.theta0, w.theta, 0) and near(w.peak, w.theta, 0)
    assert (w.day, w.cycle) == (0, 2) and near(M.age(w), 12.5)
    assert not w.prac_n.any() and not w.discrim.any() and not w.chunked.any() and (w.half == 195.0).all() and (w.last_prac == -1).all()
    assert near(w.fam, np.clip(start * factor[:, None] / w.limit(), 0, 1)) and near(w.fam_peak, w.fam, 0) and (w.span == .3).all()
    assert all(len(v) == 0 for v in w.log.values())
    for k, v in carried.items():
        assert near(getattr(w, k), v, 0), f"{k} did not carry"


def cleared(M):
    """What else a new cycle starts again, each set to something else first."""
    M.V8_ADOL = 1
    w = real(M)
    M.start_adolescence(w, 0)
    w.theta *= np.linspace(1, 2, N)[:, None]
    zero = ("stab", "rev_day", "disc", "last_fail", "together", "pK", "prof", "lab", "lab_t", "day_tried", "day_succ")
    for k in (*zero, "chunk_day", "disc_n", "last_seen"):
        getattr(w, k)[:] = 1
    w.span[:] = .8
    w.day, w.decay_cal, w.f_summer, w.help_edges, w.weekly_ae = 360, 500, True, [1], [1]
    M.new_cycle(w)
    assert not any(getattr(w, k).any() for k in zero) and (w.span == .3).all()
    assert (w.chunk_day == -1).all() and (w.disc_n == -1).all() and (w.last_seen == -999).all()
    assert w.decay_cal == 0 and w.f_summer is False and w.help_edges == [] and w.weekly_ae == []
    assert near(w.dur, w.theta, 0) and near(w.theta_last, w.theta, 0)
    held = [w.theta, w.theta0, w.peak, w.dur, w.theta_last]  # copies: later learning must not move the starting level or the peak
    assert not any(np.shares_memory(a, b) for i, a in enumerate(held) for b in held[:i])
    assert w.M.any() and near(w.fam, np.clip(w.theta / (w.k_tilde + w.theta @ w.M.T), 0, 1), 1e-6)  # the limit at the new levels


def carried(M):
    for reset, left in ((0, .4), (1, 0.0)):
        M.D2_CYCLE_RESET = reset
        w = real(M)
        M.start_adolescence(w, 0)
        w.sim[:] = 0  # no neighbour is similar: the dissimilarity is 1
        w.d2_r[:], w.discrim[:] = .1, .2
        w.d2_r[3, 5], w.discrim[3, 5] = .4, .7
        M.new_cycle(w)
        assert not w.discrim.any()
        assert near(w.d2_r[3, 5], left) and near(w.d2_r[[0, 9], [1, 7]], [.1 * (1 - reset)] * 2) and w.d2_r.any() == (not reset)
        assert near(M.d2_eta(w, np.array([3, 0]), np.array([5, 1])), [.5 * left, .05 * (1 - reset)])
        w.d2_r[3, 5] = .6
        M.new_cycle(w)  # a second new cycle does the same
        assert w.cycle == 2 and near(w.d2_r[3, 5], .6 * (1 - reset))


def rich(M):
    """The rich task reads the same capacity: growth of .5 for half a cycle (+ .5) equals no growth with b higher by .5 / .8."""
    w = real(M)
    w.day, w.theta = 180, .1 * w.limit()  # little is automatic: six components are more than anyone can hold
    comps, start = [M.comp(d, q) for d in M.TAUGHT[:2] for q in range(3)], w.rng.bit_generator.state
    out = []
    for grow, more in ((.5, 0), (0, .5 / .8), (0, 0)):
        M.CAP_GROWTH, w.b = grow, w.b + more
        w.rng.bit_generator.state = start
        out.append(np.array(M.rich_score(w, np.arange(N), comps, 0)))
        w.b = w.b - more
    assert near(out[0], out[1], 1e-9) and (out[0] > out[2]).all()


class Stream:
    """The middle school's stream: what it is asked for, and planted answers."""

    def __init__(self):
        self.asked = []

    def normal(self, loc=0.0, scale=1.0, size=None):
        self.asked.append(("normal", loc, scale, size))
        return {8: np.array([0, 0, 0, .45, 0, 0, 0, 0]), 3: np.array([-.6, -1.1, -.1]),
                (3, 2): np.array([[.1, .2], [0, 0], [-.3, .4]])}[size]

    def random(self, size=None):
        self.asked.append(("random", size))
        return np.tile([.1, .5, .9], (size[1], 1)).T  # class 0 draws .1 on every component, class 1 .5, class 2 .9


def school(M):
    M.N_LEARNERS, M.CLASS_SIZE, M.TEACHER_KNOWS = 8, 3, .6
    level = np.array([.5, .1, .9, .3, .7, .2, .8, .4])
    L = np.column_stack([np.full(8, 2.0), np.arange(1.0, 9.0)])  # limits differ, so a level is a share and not an amount
    w = SimpleNamespace(theta=level[:, None] * L, limit=lambda: L, cls=np.zeros(8, int))
    stream, plain, seen, grouped = Stream(), np.random.default_rng, [], []
    np.random.default_rng = lambda seed=None: seen.append(seed) or stream
    M.make_friends = lambda w_, r: seen.append(r) or grouped.append(w_.cls.tolist())
    try:
        M.to_middle_school(w, 11)
    finally:
        np.random.default_rng = plain
    assert seen == [7113, stream]  # the stream seed + 7102; friends are made anew from the same stream
    assert stream.asked[0][:2] == ("normal", 0.0) and near(stream.asked[0][2], .2712816802) and stream.asked[0][3] == 8  # the levels' SD
    # in order of level + noise: 1 (.1), 5 (.2), 7 (.4) | 0 (.5), 4 (.7), 3 (.3 + .45) | 6 (.8), 2 (.9)
    assert w.cls.tolist() == [1, 0, 2, 1, 1, 0, 2, 0]
    assert stream.asked[1] == ("normal", -.6, .5, 3) and near(w.warmth, [-.6, -1.1, -.1])
    assert near(w.tsup, [-1.1, -.6, -.1, -1.1, -1.1, -.6, -.1, -.6]) and w.tsup is not w.warmth
    assert near(w.aut_offer, [-.5, -.5, -.5])
    assert stream.asked[2] == ("normal", 0.0, .5, (3, 2)) and near(w.climate, [[-.4, .7], [-.5, .5], [-.8, .9]])  # mastery down, performance up
    assert stream.asked[3] == ("random", (3, M.K)) and w.teacher_knows.tolist() == [[True] * M.K, [True] * M.K, [False] * M.K]
    assert len(stream.asked) == 4 and grouped == [w.cls.tolist()]  # friends are made in the new classes
    # level on one untaught component of 40 alone: it counts, for a fortieth. The noise puts learner 3 last.
    L = np.ones((8, 40))
    w = SimpleNamespace(theta=np.zeros((8, 40)), limit=lambda: L, cls=np.zeros(8, int))
    w.theta[:, 35] = level
    stream = Stream()
    np.random.default_rng = lambda seed=None: stream
    try:
        M.to_middle_school(w, 11)
    finally:
        np.random.default_rng = plain
    assert near(stream.asked[0][2], .0067820420) and w.cls.tolist() == [1, 0, 2, 2, 1, 0, 1, 0]


CHECKS = (age, capacity, rich, puberty, week, stacked, called, optimism, start, cycle, cleared, carried, school)
STUBBED = ("make_friends", "value_update", "weekly_adolescence", "weekly_belonging")


# ------------------------------------------------------------------------------------------------------------- faults
def planted(fn, *edits):
    """world.py with these edits, each made once inside function fn (or, for capacity, inside the World class)."""
    a = SRC.index(f"\ndef {fn}(") if fn != "capacity" else SRC.index("\n    def capacity(self):")
    b = SRC.index("\ndef ", a + 1)
    body = SRC[a:b]
    for old, new in edits:
        if body.count(old) != 1:
            raise ValueError(f"{fn}: the edit matches {body.count(old)} times: {old!r}")
        body = body.replace(old, new)
    return source_variant("world", ((SRC[a:b], body),), "age")


CAP = "        return 3.0 + 0.8 * self.b + CAP_GROWTH * (self.day + 360 * self.cycle) / 180\n"
D2_RESET = "    if D2_CYCLE_RESET:  # sequential attention's commonality starts again with the new curriculum\n        w.d2_r[:] = 0\n"
CAP_COND = "            return 0.8 * _cond_eff(self) + (3.0 + 0.8 * self.b + CAP_GROWTH * (self.day + 360 * self.cycle) / 180)\n"
PUB = "1 / (1 + np.exp(-(age(w) - w.onset) / P_WIDTH))"
PW = "(1 + puberty(w)) * max(0.0, 1 - RESIST_SLOPE * max(0.0, age(w) - 14))"
FR = "    w.value[some] += FRIEND_V * peer_weight(w)[some, None] * (fv[some] - w.value[some])\n"
TV = "    w.value[:, T] += TV_W * sup[:, None] * (1 + LOW_W * low)\n"
FV = "    fv = np.where(has[:, :, None], w.value[np.maximum(fr, 0)], 0.0).sum(1) / np.maximum(has.sum(1), 1)[:, None]\n"
OPT = "            own = own + OPT0 - OPT_SLOPE * (age(w) - 8.5)\n"
CALL = "    if w.adol:\n        weekly_adolescence(w, np.nan_to_num(z))\n"
BEL = "    weekly_belonging(w, np.nan_to_num(z))\n"
OFFSET = "    if stack and V8F:  # (b): this week's increments join the offset\n        w.f_adol = w.value - w.f_vbase\n"
ORDER = "    order = np.argsort(noise if os.environ.get(\"MS_CLASSES\") == \"random\" else lvl + noise)\n"
FAULTS = {
    "age, a cycle is one year": ("age", [("2 * w.cycle", "w.cycle")]),
    "age, a year is 360 school days": ("age", [("w.day / 180", "w.day / 360")]),
    "age, the cohort starts at 8": ("age", [("return 8.5 +", "return 8.0 +")]),
    "age, NO_AGE_INPUT not read": ("age", [("(0 if NO_AGE_INPUT else 2 * w.cycle)", "2 * w.cycle")]),
    "capacity, the cycle not counted": ("capacity", [(CAP, CAP.replace(" + 360 * self.cycle", ""))]),
    "capacity, a cycle is one year": ("capacity", [(CAP, CAP.replace("360 * self.cycle", "180 * self.cycle"))]),
    "capacity, falls with age": ("capacity", [(CAP, CAP.replace("+ CAP_GROWTH *", "- CAP_GROWTH *"))]),
    "capacity, grows .25 a school year of 360 days": ("capacity", [(CAP, CAP.replace(") / 180", ") / 360"))]),
    "capacity, ability not read": ("capacity", [(CAP, CAP.replace("0.8 * self.b", "0.0 * self.b"))]),
    "capacity, the able hold less": ("capacity", [(CAP, CAP.replace("+ 0.8 * self.b", "- 0.8 * self.b"))]),
    "cycle, D2_CYCLE_RESET not read": ("new_cycle", [(D2_RESET, D2_RESET.replace("if D2_CYCLE_RESET:", "if False:"))]),
    "cycle, commonality cleared whatever the switch": ("new_cycle", [(D2_RESET, D2_RESET.replace("if D2_CYCLE_RESET:", "if True:"))]),
    "cycle, the switch clears one learner's commonality": ("new_cycle", [(D2_RESET, D2_RESET.replace("w.d2_r[:] = 0", "w.d2_r[3] = 0"))]),
    "cycle, the switch clears discrimination again, not commonality": ("new_cycle", [(D2_RESET, D2_RESET.replace("w.d2_r[:] = 0", "w.discrim[:] = 0"))]),
    "capacity, CAP_GROWTH not read": ("capacity", [(CAP, CAP.replace("CAP_GROWTH", "0.25"))]),
    "capacity, CAP_GROWTH not read under the conditions branch": ("capacity", [(CAP_COND, CAP_COND.replace("CAP_GROWTH", "0.25"))]),
    "capacity, CAP_GROWTH added, not a rate": ("capacity", [(CAP, CAP.replace("CAP_GROWTH * (self.day", "CAP_GROWTH + 0.25 * (self.day"))]),
    "capacity, the rich task keeps its own .25": ("rich_score", [("w.capacity()[idx]", "(3.0 + 0.8 * w.b + 0.25 * (w.day + 360 * w.cycle) / 180)[idx]")]),
    "capacity, reads NO_AGE_INPUT": ("capacity", [(CAP, CAP.replace("360 * self.cycle", "(0 if NO_AGE_INPUT else 360 * self.cycle)"))]),
    "puberty, late onset is early": ("puberty", [(PUB, "1 / (1 + np.exp((age(w) - w.onset) / P_WIDTH))")]),
    "puberty, the width multiplies": ("puberty", [(PUB, "1 / (1 + np.exp(-(age(w) - w.onset) * P_WIDTH))")]),
    "puberty, one onset for all": ("puberty", [(PUB, "1 / (1 + np.exp(-(age(w) - ONSET_MEAN + 0 * w.onset) / P_WIDTH))")]),
    "puberty, before adolescence starts": ("puberty", [(" if w.adol else np.zeros(N_LEARNERS)", "")]),
    "peer weight, puberty not read": ("peer_weight", [(PW, PW.replace("(1 + puberty(w))", "np.ones(N_LEARNERS)"))]),
    "peer weight, puberty lowers it": ("peer_weight", [(PW, PW.replace("(1 + puberty(w))", "(1 - puberty(w))"))]),
    "peer weight, resistance from 12": ("peer_weight", [(PW, PW.replace("age(w) - 14", "age(w) - 12"))]),
    "peer weight, resistance raises it": ("peer_weight", [(PW, PW.replace("1 - RESIST_SLOPE", "1 + RESIST_SLOPE"))]),
    "peer weight, can go below 0": ("peer_weight", [(PW, PW.replace("* max(0.0, 1 - RESIST_SLOPE * max(0.0, age(w) - 14))", "* (1 - RESIST_SLOPE * max(0.0, age(w) - 14))"))]),
    "peer weight, falls before 14 too": ("peer_weight", [(PW, PW.replace("RESIST_SLOPE * max(0.0, age(w) - 14)", "RESIST_SLOPE * (age(w) - 14)"))]),
    "peer weight, before adolescence starts": ("peer_weight", [("    if not w.adol:\n        return np.ones(N_LEARNERS)\n", "")]),
    "week, autonomy offered beyond need helps": ("weekly_adolescence", [("gap = np.maximum(0, AUT_NEED0", "gap = (AUT_NEED0")]),
    "week, another class's autonomy": ("weekly_adolescence", [("- w.aut_offer[w.cls])", "- w.aut_offer[w.cls[::-1]])")]),
    "week, the offer added": ("weekly_adolescence", [("- w.aut_offer[w.cls])", "+ w.aut_offer[w.cls])")]),
    "week, puberty not in the need": ("weekly_adolescence", [("AUT_P * puberty(w)", "AUT_P")]),
    "week, a gap raises value": ("weekly_adolescence", [("w.value[:, T] -= FIT_V", "w.value[:, T] += FIT_V")]),
    "week, the gap in every subject": ("weekly_adolescence", [("w.value[:, T] -= FIT_V * gap[:, None]", "w.value -= FIT_V * gap[:, None]")]),
    "week, FIT_V and FIT_G swapped": ("weekly_adolescence", [("-= FIT_V * gap", "-= FIT_G * gap"), ("MAP] -= FIT_G * gap", "MAP] -= FIT_V * gap")]),
    "week, another goal": ("weekly_adolescence", [("w.goal_state[:, T, MAP]", "w.goal_state[:, T, PAP]")]),
    "week, every goal": ("weekly_adolescence", [("    w.goal_state[:, T, MAP] -= FIT_G * gap[:, None]\n", "    w.goal_state[:, T] -= FIT_G * gap[:, None, None]\n")]),
    "week, high standing counts as low": ("weekly_adolescence", [("low = np.maximum(0, -z[:, T])", "low = np.maximum(0, z[:, T])")]),
    "week, standing above the mean counts": ("weekly_adolescence", [("low = np.maximum(0, -z[:, T])", "low = -z[:, T]")]),
    "week, low standing not read": ("weekly_adolescence", [(TV, TV.replace("(1 + LOW_W * low)", "(1 + 0 * low)"))]),
    "week, support lowers value": ("weekly_adolescence", [(TV, TV.replace("+=", "-="))]),
    "week, support only for the low": ("weekly_adolescence", [(TV, TV.replace("(1 + LOW_W * low)", "(LOW_W * low)"))]),
    "week, the cohort's support without the stack": ("weekly_adolescence", [("if stack else w.tsup", "if True else w.tsup")]),
    "week, own support with the stack": ("weekly_adolescence", [("if stack else w.tsup", "if False else w.tsup")]),
    "week, friends before the teacher": ("weekly_adolescence", [(TV, ""), (FR, FR + TV)]),
    "week, away from friends": ("weekly_adolescence", [(FR, FR.replace("(fv[some] - w.value[some])", "(w.value[some] - fv[some])"))]),
    "week, friends at full weight": ("weekly_adolescence", [(FR, FR.replace(" * peer_weight(w)[some, None]", ""))]),
    "week, the first learners' peer weight": ("weekly_adolescence", [(FR, FR.replace("peer_weight(w)[some, None]", "peer_weight(w)[:some.sum(), None]"))]),
    "week, friends' sum, not mean": ("weekly_adolescence", [(FV, FV.replace(" / np.maximum(has.sum(1), 1)[:, None]", ""))]),
    "week, empty places count as learner 0": ("weekly_adolescence", [(FV, FV.replace("np.where(has[:, :, None], w.value[np.maximum(fr, 0)], 0.0)", "w.value[np.maximum(fr, 0)]"))]),
    "week, empty places in the mean": ("weekly_adolescence", [(FV, FV.replace("np.maximum(has.sum(1), 1)", "np.full(len(has), has.shape[1])"))]),
    "week, the friendless pulled to 0": ("weekly_adolescence", [(FR, FR.replace("[some]", "[:]").replace("[some, None]", "[:, None]"))]),
    "week, friends in the taught subjects only": ("weekly_adolescence", [(FR, FR.replace("w.value[some] +=", "w.value[some, :4] +=").replace("(fv[some] - w.value[some])", "(fv[some] - w.value[some])[:, :4]"))]),
    "week, the offset kept without V8F": ("weekly_adolescence", [("    if stack and V8F:", "    if stack:")]),
    "week, the offset taken before friends": ("weekly_adolescence", [(OFFSET, ""), ("    fr = w.friends\n", OFFSET + "    fr = w.friends\n")]),
    "week, the cohort's support by V8_ADOL alone": ("weekly_adolescence", [("stack = V8_ADOL and (V8E or V8E2)", "stack = V8_ADOL")]),
    "called, never": ("weekly_beliefs", [(CALL, "")]),
    "called, twice": ("weekly_beliefs", [(CALL, CALL + CALL)]),
    "called, after belonging": ("weekly_beliefs", [(CALL, ""), (BEL, BEL + CALL)]),
    "called, on self-concept's standing": ("weekly_beliefs", [(CALL, CALL.replace("(z)", "(zs)"))]),
    "called, missing standings passed on": ("weekly_beliefs", [(CALL, CALL.replace("np.nan_to_num(z)", "z"))]),
    "optimism, not in the copy kept for value": ("weekly_beliefs", [("scale * own - w.f_bach[ok, d]", "scale * zs[ok, d] - w.f_bach[ok, d]")]),
    "optimism, age in whole years": ("weekly_beliefs", [(OPT, OPT.replace("age(w)", "np.floor(age(w))"))]),
    "start, the offset not at 0": ("start_adolescence", [("np.zeros_like(w.value)", "w.value.copy()")]),
    "cycle, the summer step not started again": ("new_cycle", [("        w.f_summer = False", "        pass")]),
    "cycle, starting level and peak move with the level": ("new_cycle", [("w.peak, w.theta0 = w.theta.copy(), w.theta.copy()", "w.peak, w.theta0 = w.theta, w.theta")]),
    "cycle, last seen kept": ("new_cycle", [("    w.last_seen[:] = -999\n", "")]),
    "cycle, transfer span kept": ("new_cycle", [("    w.span[:] = SPAN0\n", "")]),
    "cycle, item stability kept": ("new_cycle", [("    w.stab[:] = 0\n", "")]),
    "cycle, review days kept": ("new_cycle", [("    w.rev_day[:] = 0\n", "")]),
    "cycle, discovery kept": ("new_cycle", [("(w.chunked, w.disc, w.last_fail)", "(w.chunked, w.last_fail)")]),
    "cycle, last failure kept": ("new_cycle", [("(w.chunked, w.disc, w.last_fail)", "(w.chunked, w.disc)")]),
    "cycle, joint practice kept": ("new_cycle", [("(w.together, w.pK, w.prof)", "(w.pK, w.prof)")]),
    "cycle, takeover kept": ("new_cycle", [("(w.together, w.pK, w.prof)", "(w.together, w.prof)")]),
    "cycle, proficiency kept": ("new_cycle", [("(w.together, w.pK, w.prof)", "(w.together, w.pK)")]),
    "cycle, chunk days kept": ("new_cycle", [("    w.chunk_day[:] = -1\n    w.disc_n[:] = -1\n", "")]),
    "cycle, the decay clock runs on": ("new_cycle", [("w.day, w.decay_cal = 0, 0", "w.day = 0")]),
    "cycle, the memory stores kept": ("new_cycle", [("    init_stores(w)\n", "")]),
    "cycle, help and engagement lists kept": ("new_cycle", [("    w.help_edges = []\n    w.weekly_ae = []\n", "")]),
    "cycle, familiarity on the old limit": ("new_cycle", [("    w.fam = np.clip(w.theta / w.limit(), 0, 1)\n", "    w.fam = np.clip(w.theta / L, 0, 1)\n")]),
    "school, friends made before the classes": ("to_middle_school", [("    make_friends(w, r)\n", ""), ("    noise = r.normal", "    make_friends(w, r)\n    noise = r.normal")]),
    "school, the taught components only": ("to_middle_school", [("lvl = (w.theta / L).mean(1)", "lvl = (w.theta / L)[:, :32].mean(1)")]),
    "optimism, grows with age": ("weekly_beliefs", [(OPT, OPT.replace("- OPT_SLOPE", "+ OPT_SLOPE"))]),
    "optimism, no age in it": ("weekly_beliefs", [(OPT, "            own = own + OPT0\n")]),
    "optimism, from age 0": ("weekly_beliefs", [(OPT, OPT.replace("(age(w) - 8.5)", "age(w)"))]),
    "optimism, before adolescence starts": ("weekly_beliefs", [("        if w.adol:\n" + OPT, "        if True:\n" + OPT)]),
    "optimism, in the other subjects' standing too": ("weekly_beliefs", [(OPT, OPT + "            other, nb = other + OPT0 - OPT_SLOPE * (age(w) - 8.5), nb + OPT0 - OPT_SLOPE * (age(w) - 8.5)\n")]),
    "start, onsets from the main stream's seed": ("start_adolescence", [("np.random.default_rng(seed + 7101)", "np.random.default_rng(seed)")]),
    "start, mean and SD swapped": ("start_adolescence", [("r.normal(ONSET_MEAN, ONSET_SD,", "r.normal(ONSET_SD, ONSET_MEAN,")]),
    "start, the middle school's autonomy": ("start_adolescence", [("np.full(w.cls.max() + 1, AUT_ELEM)", "np.full(w.cls.max() + 1, AUT_MS)")]),
    "start, the starting levels not copied": ("start_adolescence", [("w.theta_start = w.theta.copy()", "w.theta_start = w.theta")]),
    "start, adolescence not switched on": ("start_adolescence", [("    w.adol = True\n", "")]),
    "cycle, high attainers start lower": ("new_cycle", [("np.exp(CARRY * zt)", "np.exp(-CARRY * zt)")]),
    "cycle, attainment not in SDs": ("new_cycle", [("zt = (att - att.mean()) / att.std()", "zt = att - att.mean()")]),
    "cycle, attainment not centred": ("new_cycle", [("zt = (att - att.mean()) / att.std()", "zt = att / att.std()")]),
    "cycle, every component counts": ("new_cycle", [("att = (w.theta[:, :PER_DOMAIN * len(TAUGHT)] / L[:, :PER_DOMAIN * len(TAUGHT)]).mean(1)", "att = (w.theta / L).mean(1)")]),
    "cycle, amount known, not share": ("new_cycle", [("att = (w.theta[:, :PER_DOMAIN * len(TAUGHT)] / L[:, :PER_DOMAIN * len(TAUGHT)]).mean(1)", "att = w.theta[:, :PER_DOMAIN * len(TAUGHT)].mean(1)")]),
    "cycle, starts from where the last ended": ("new_cycle", [("w.theta = w.theta_start * np.exp", "w.theta = w.theta * np.exp")]),
    "cycle, everyone starts alike": ("new_cycle", [("w.theta = w.theta_start * np.exp(CARRY * zt)[:, None]", "w.theta = w.theta_start * np.exp(CARRY * zt).mean()")]),
    "cycle, the day runs on": ("new_cycle", [("    w.day, w.decay_cal = 0, 0\n", "    w.decay_cal = 0\n")]),
    "cycle, the cycle not counted": ("new_cycle", [("    w.cycle += 1\n", "")]),
    "cycle, practice counts kept": ("new_cycle", [("    w.prac_n[:] = 0\n", "")]),
    "cycle, familiarity kept": ("new_cycle", [("    w.fam = np.clip(w.theta / w.limit(), 0, 1)\n", "")]),
    "cycle, the log kept": ("new_cycle", [("    w.log = {k: [] for k in w.log}\n", "")]),
    "school, the able in the first class": ("to_middle_school", [(ORDER, ORDER.replace("lvl + noise)", "-(lvl + noise))"))]),
    "school, classes by level alone": ("to_middle_school", [(ORDER, ORDER.replace("lvl + noise)", "lvl)"))]),
    "school, classes at random": ("to_middle_school", [(ORDER, ORDER.replace("lvl + noise)", "noise)"))]),
    "school, classes in order of learner number": ("to_middle_school", [("    w.cls[order] = np.arange(n) // CLASS_SIZE\n", "    w.cls[:] = np.arange(n) // CLASS_SIZE\n")]),
    "school, the rank read as the learner": ("to_middle_school", [("    w.cls[order] = np.arange(n) // CLASS_SIZE\n", "    w.cls[:] = order // CLASS_SIZE\n")]),
    "school, amount known, not share": ("to_middle_school", [("lvl = (w.theta / L).mean(1)", "lvl = w.theta.mean(1)")]),
    "school, noise of SD 1": ("to_middle_school", [("r.normal(scale=lvl.std(), size=n)", "r.normal(scale=1.0, size=n)")]),
    "school, warmer teachers": ("to_middle_school", [("r.normal(-WARM_DROP, 0.5, size=n_cls)", "r.normal(WARM_DROP, 0.5, size=n_cls)")]),
    "school, support by learner number": ("to_middle_school", [("w.tsup = w.warmth[w.cls].copy()", "w.tsup = w.warmth[np.arange(n) // CLASS_SIZE].copy()")]),
    "school, the elementary school's autonomy": ("to_middle_school", [("np.full(n_cls, AUT_MS)", "np.full(n_cls, AUT_ELEM)")]),
    "school, the climate turns to mastery": ("to_middle_school", [("np.array([-CLIM_SHIFT, CLIM_SHIFT])", "np.array([CLIM_SHIFT, -CLIM_SHIFT])")]),
    "school, the climate not shifted": ("to_middle_school", [(" + np.array([-CLIM_SHIFT, CLIM_SHIFT])", "")]),
    "school, teachers know what they should not": ("to_middle_school", [("r.random((n_cls, K)) < TEACHER_KNOWS", "r.random((n_cls, K)) > TEACHER_KNOWS")]),
    "school, the old friends kept": ("to_middle_school", [("    make_friends(w, r)\n", "")]),
    "school, its own stream not used": ("to_middle_school", [("np.random.default_rng(seed + 7102)", "np.random.default_rng(seed + 7101)")]),
}


def holds(check, M):
    saved = {k: getattr(M, k) for k in (*SETTINGS, *STUBBED)}
    try:
        for k, v in SETTINGS.items():
            if v is not None:
                setattr(M, k, v)
        check(M)
    except AssertionError:
        return False
    finally:
        for k, v in saved.items():
            setattr(M, k, v)
    return True


def test_rules():
    for k, v in SETTINGS.items():
        if k != "N_LEARNERS" and v is not None:
            assert getattr(W, k) == v, f"{k} is now {getattr(W, k)}: the numbers above were worked out at {v}"
    for c in CHECKS:
        assert holds(c, W), f"{c.__name__.upper()} fails"


def test_faults():
    for name, (fn, edits) in FAULTS.items():
        M = planted(fn, *edits)
        by = [c.__name__.upper() for c in CHECKS if not holds(c, M)]
        KEEP.clear()
        assert by, f"nothing catches: {name}"
        print(f"  {name}: {', '.join(by)}")
    M = planted("age")
    assert all(holds(c, M) for c in CHECKS), "an unchanged copy of world.py fails"


# ------------------------------------------------------------------------------------------------ the off states, a run
AGE = ("    return 8.5 + (0 if NO_AGE_INPUT else 2 * w.cycle) + w.day / 180\n", "    return 8.5 + w.day / 180\n")
ADOL = (("    return 1 / (1 + np.exp(-(age(w) - w.onset) / P_WIDTH)) if w.adol else np.zeros(N_LEARNERS)\n", "    return np.zeros(N_LEARNERS)\n"),
        ("    if not w.adol:\n        return np.ones(N_LEARNERS)\n    return " + PW + "\n", "    return np.ones(N_LEARNERS)\n"),
        ("        if w.adol:\n" + OPT, ""),
        ("    if w.adol:\n        weekly_adolescence(w, np.nan_to_num(z))\n", ""),
        ("    if V8_ADOL and w.adol:  # (b): the adolescence offset decays as under relaxation; weekly_adolescence adds the week's\n"
         "        w.f_vbase = v8f_value(w)\n        w.value = w.f_vbase + (1 - RHO_VALUE) * w.f_adol\n        return\n", ""),
        ("    if w.adol and not V8_ADOL:\n        raise ValueError(\"V8E with adolescence counts support twice (TV_W): out of scope\")\n", ""))


NO_GROWTH = ((CAP, "        return 3.0 + 0.8 * self.b\n"), (CAP_COND, "            return 0.8 * _cond_eff(self) + (3.0 + 0.8 * self.b)\n"))
LITERAL = ((CAP, CAP.replace("CAP_GROWTH", "0.25")), (CAP_COND, CAP_COND.replace("CAP_GROWTH", "0.25")))  # the code before the constant
NO_AGE = ((AGE[0], "    return 8.5\n"),)  # everyone is 8.5 on every day of every cycle


def state(w):
    out = {}
    for k, v in vars(w).items():
        if isinstance(v, np.random.Generator):
            out[k] = repr(v.bit_generator.state)
        elif isinstance(v, np.ndarray):
            out[k] = v.tobytes() if v.dtype != object else repr(v)
        elif isinstance(v, (bool, int, float)) or v is None:
            out[k] = repr(v)
    out.update({"log " + k: np.concatenate([np.ravel(x) for x in v]).tobytes() for k, v in w.log.items() if len(v)})
    return out


def run(edits=(), adol=True, one=False, **const):
    """40 learners; adolescence started (or not); 6 school days, a new cycle, 6 more (a weekly update in each). one: the 12 days
    in one cycle, as in a release run."""
    M = source_variant("world", tuple(edits), "agerun")
    for k, v in const.items():
        assert hasattr(M, k), k
        setattr(M, k, v)
    M.N_LEARNERS = 40
    w = M.build(0)
    if adol:
        M.start_adolescence(w, 0)
    else:
        w.theta_start = w.theta.copy()  # what a new cycle starts from
    for _ in range(6):
        M.school_day(w)
    if not one:
        M.new_cycle(w)
    for _ in range(6):
        M.school_day(w)
    return state(w) | {"capacity": w.capacity().tobytes()}


def differ(a, b):
    return sorted(k for k in a.keys() | b.keys() if a.get(k) != b.get(k))


def test_off_run():
    on = run(V8_ADOL=1)
    off = run(V8_ADOL=1, NO_AGE_INPUT=1)
    assert not differ(off, run((AGE,), V8_ADOL=1)), "NO_AGE_INPUT 1 is not the code without the cycle in age()"
    gap = differ(off, on)
    assert gap and "capacity" not in gap
    print(f"  NO_AGE_INPUT 1: equal to the code with the cycle cut out of age(); against the switch off {len(gap)} of {len(on)} entries differ")
    never = run(adol=False)
    assert not differ(never, run(ADOL, adol=False)), "a run that never starts adolescence is not the code without it"
    gap = differ(never, run(V8_ADOL=1, adol=False))
    assert not gap, f"V8_ADOL does something before adolescence starts: {gap}"
    gap = differ(never, on)
    assert len(gap) > 5 and "capacity" not in gap
    print(f"  adolescence never started: equal to the code with its lines cut; against a run that starts it {len(gap)} of {len(on)} entries differ")
    try:
        run()
    except ValueError as e:
        print(f"  at the release settings a run that starts adolescence stops: {e}")
    else:
        raise AssertionError("the value stack ran with adolescence and V8_ADOL 0")
    gap = differ(off, run((AGE, (CAP, CAP.replace("360 * self.cycle", "0"))), V8_ADOL=1))
    assert "capacity" in gap and "theta" in gap
    print(f"  NO_AGE_INPUT keeps capacity's growth across cycles: with the cycle cut out of capacity too, {len(gap)} entries differ")
    import clean_switches as CS
    assert CS.SWITCHES["no_capacity_growth"] == CS.SWITCHES["no_capacity_growth"] | {"mechanism": "age-development", "set": {"CAP_GROWTH": 0.0}}
    assert not differ(on, run(LITERAL, V8_ADOL=1)) and not differ(never, run(LITERAL, adol=False)), "CAP_GROWTH .25 is not the code with the literal"
    flat = run(V8_ADOL=1, CAP_GROWTH=0.0)
    gap = differ(flat, run(NO_GROWTH, V8_ADOL=1))
    assert not gap, f"CAP_GROWTH 0 is not the code without the growth term; they differ in {gap}"
    gap = differ(flat, on)
    assert "capacity" in gap and "theta" in gap, "capacity's growth changed no level in this run: the comparison is empty"
    print(f"  CAP_GROWTH 0: equal to the code with the growth term cut; against .25 {len(gap)} of {len(on)} entries differ. At .25: equal to the code with the literal")
    bare = ADOL + NO_GROWTH + NO_AGE
    null = run(adol=False, one=True, CAP_GROWTH=0.0)
    gap = differ(null, run(bare, adol=False, one=True))
    assert not gap, f"one cycle: CAP_GROWTH 0 without adolescence is not the code without growth, adolescence and age; they differ in {gap}"
    gap = differ(null, run(adol=False, one=True))
    assert "capacity" in gap and "theta" in gap
    print(f"  one cycle, CAP_GROWTH 0, adolescence never started: equal to the code with the growth term and the adolescence lines cut "
          f"and everyone 8.5 years old throughout (the registry's null); against .25 {len(gap)} entries differ")
    two = run(adol=False, CAP_GROWTH=0.0, NO_AGE_INPUT=1)
    assert not differ(two, run(bare, adol=False)), "two cycles: with NO_AGE_INPUT 1 as well it is not that code"
    gap = differ(run(adol=False, CAP_GROWTH=0.0), two)
    assert gap, "across cycles NO_AGE_INPUT changed nothing: the comparison is empty"
    print(f"  two cycles: the same only with NO_AGE_INPUT 1 as well; without it {len(gap)} entries differ ({', '.join(gap[:4])}). "
          f"The new cycle itself (CARRY, the next curriculum) has no off state")
    assert differ(run(((CAP, CAP.replace("CAP_GROWTH", "0.25")),), V8_ADOL=1, CAP_GROWTH=0.0), flat), "a place round CAP_GROWTH is not caught"
    assert differ(run(adol=False, one=True, CAP_GROWTH=0.0, FIT_V=.0041), null) == [], "an adolescence constant acts before adolescence starts"
    assert differ(run(NO_AGE, V8_ADOL=1, CAP_GROWTH=0.0), flat), "a run that starts adolescence is the same with everyone 8.5: the cut of age() shows nothing"


def test_carried_run():
    """D2_CYCLE_RESET in the two-cycle run: off, the code before the switch; on, the code that always clears commonality."""
    base, reset = run(adol=False), run(adol=False, D2_CYCLE_RESET=1)
    assert not differ(base, run(((D2_RESET, ""),), adol=False)), "D2_CYCLE_RESET 0 is not the code before the switch"
    assert not differ(reset, run(((D2_RESET, "    w.d2_r[:] = 0\n"),), adol=False)), "D2_CYCLE_RESET 1 is not the code that always clears it"
    gap = differ(reset, base)
    assert "d2_r" in gap, "nothing was gained from same-kind runs before the new cycle: the comparison is empty"
    assert differ(run(adol=False, one=True, D2_CYCLE_RESET=1), run(adol=False, one=True)) == [], "the switch acts within one cycle"
    print(f"  D2_CYCLE_RESET 0: equal to the code before the switch; 1: equal to the code that always clears commonality, "
          f"{len(gap)} of {len(base)} entries differ ({', '.join(gap[:6])}); within one cycle nothing differs")


def whole_script(A):
    """The documented command on short cycles (12 days, summer at 6; 50 learners): it runs to its verdict through the move to
    middle school at the start of the third cycle, on the seed it is given; at every weekly update value is the stack's value
    plus the adolescence offset."""
    names = ("N_LEARNERS", "V8_ADOL", "SCHOOL_DAYS", "SUMMER_AT", "build", "start_adolescence", "to_middle_school", "weekly_adolescence")
    saved, seen = {k: getattr(W, k) for k in names}, []

    def spy(name):
        def call(w, *a):
            r = saved[name](w, *a)
            seen.append((name, a[0] if name in ("start_adolescence", "to_middle_school") else None, w.cycle, w.day, id(w)))
            if name == "weekly_adolescence":
                assert near(w.value, w.f_vbase + w.f_adol, 1e-9)
            return r
        return call

    argv, file = sys.argv, A.__file__
    try:
        W.N_LEARNERS, W.SCHOOL_DAYS, W.SUMMER_AT = 50, 12, 6
        for name in ("start_adolescence", "to_middle_school", "weekly_adolescence"):
            setattr(W, name, spy(name))
        W.build = lambda seed: (seen.append(("build", seed)), saved["build"](seed))[1]
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "out").mkdir()
            A.__file__, sys.argv = str(Path(tmp) / "adolescence.py"), ["adolescence.py", "--seed", "3"]
            with contextlib.redirect_stdout(io.StringIO()) as said, np.errstate(all="ignore"), warnings.catch_warnings():
                warnings.simplefilter("ignore")
                A.main()
            out = json.loads((Path(tmp) / "out" / f"adolescence-{A.VERSION}-seed3.json").read_text())
    finally:
        sys.argv, A.__file__ = argv, file
        for k, v in saved.items():
            setattr(W, k, v)
    assert said.getvalue().startswith("V7B: ") and out["V8_ADOL"] == 1 and out["seed"] == 3
    assert seen[0] == ("build", 3) and seen[1][:4] == ("start_adolescence", 3, 0, 0)
    move = [s for s in seen if s[0] == "to_middle_school"]
    assert len(move) == 1 and move[0][1:4] == (3, 2, 0)
    weeks = [s for s in seen if s[0] == "weekly_adolescence"]
    third = {s[4] for s in weeks if s[2] == 2}
    assert {s[2] for s in weeks} == {0, 1, 2} and len(third) == 2 and move[0][4] in third  # both tracks run on
    assert out["stats"]["tsup_g8_k8_ms"][1] < out["stats"]["tsup_g8_k8_ms"][0]  # the new teachers are less warm


def test_script():
    """adolescence.py's cohort runs its first weekly update at the release settings; the same cohort with V8_ADOL 0 is refused."""
    import adolescence as A
    assert A.W is W and "w = start(args.seed)" in (MODEL / "adolescence.py").read_text() and (W.V8E2 or W.V8E) and W.V8_ADOL == 0
    saved = W.N_LEARNERS, W.V8_ADOL
    try:
        W.N_LEARNERS = 40
        w = A.start(0)
        assert W.V8_ADOL == 1 and w.adol and w.f_adol.shape == w.value.shape
        for _ in range(6):
            W.school_day(w)
        assert np.isfinite(w.value).all() and w.f_adol.any()
        W.V8_ADOL = 0
        w = W.build(0)
        W.start_adolescence(w, 0)
        try:
            for _ in range(6):
                W.school_day(w)
        except ValueError as e:
            assert "counts support twice" in str(e)
        else:
            raise AssertionError("the refusal is gone")
    finally:
        W.N_LEARNERS, W.V8_ADOL = saved
    whole_script(A)
    print("  adolescence.py: its cohort passes the first weekly update with V8_ADOL 1; with 0 the same cohort is refused; on cycles of 12 days the whole command runs, through the move to middle school")


if __name__ == "__main__":
    test_rules()
    test_faults()
    test_off_run()
    test_carried_run()
    test_script()
    print(f"AGE RULE: PASS ({', '.join(c.__name__.upper() for c in CHECKS)}; {len(FAULTS)} faults, each caught; the off state runs)")
