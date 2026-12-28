"""Does "higher means ..." in model/plain_names.yaml agree with the code?

    python3 checks/test_plain_name_directions.py            run every direction (about a minute on four processes)
    python3 checks/test_plain_name_directions.py ID ...     run some, with the two readings
    python3 checks/test_plain_name_directions.py --seeds 4 5 6   on other simulated worlds
    python3 checks/test_plain_name_directions.py --conditions    a setting that does nothing by default says when it counts

A wrong sign misleads a reader more than no definition, so each direction stated for a constant is run: the constant is
set low, then high, on the same small simulated world (125 learners, one seed, the same random draws), and one reading is
compared. The reading is the thing the entry's sentence talks about, taken from world.py's own functions. A row here is
(sign, reading, other settings the sentence says must be on, low, high).

What it cannot do: judge the wording. A row's reading was chosen by the model that wrote the entry, so a sentence that
names the wrong thing can still pass. Entries whose text states a direction and that have no row are listed in NOT_RUN with
the reason, and the test fails on one that is in neither place, so an unchecked direction is never silent.
"""
from __future__ import annotations

import argparse
import contextlib
import copy
import multiprocessing as mp
import os
import re
import sys
from pathlib import Path

os.environ.setdefault("OMP_NUM_THREADS", "1")
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "model"))
import numpy as np  # noqa: E402

import plain_names as P  # noqa: E402
import world as W  # noqa: E402

W.N_LEARNERS = 125
N = W.N_LEARNERS
ALL = np.arange(N)
SEED = 3
ROWS: dict = {}
_WORLDS: dict = {}
_NOW: dict = {}       # the row being run: id, default, on


def D(ids, sign, fn, on=None, lo=None, hi=None):
    for i in ids.split():
        assert i not in ROWS, i
        ROWS[i] = (sign, fn, on or {}, lo, hi)


@contextlib.contextmanager
def setting(**kv):
    old = {k: getattr(W, k) for k in kv}
    try:
        for k, v in kv.items():
            setattr(W, k, v)
        yield
    finally:
        for k, v in old.items():
            setattr(W, k, v)


def fresh():
    """A world built with the constant at the value under test."""
    return W.build(SEED)


def world(days=0):
    """A copy of a world built (and run some days) with the constant at its default and the row's other settings on."""
    key = (SEED, days, tuple(sorted((k, str(v)) for k, v in _NOW["on"].items())))
    if key not in _WORLDS:
        with setting(**{_NOW["id"]: _NOW["default"]}):
            w = W.build(SEED)
            for _ in range(days):
                W.school_day(w)
            _WORLDS[key] = w
    return copy.deepcopy(_WORLDS[key])


def slope(x, y):
    x, y = np.ravel(x).astype(float), np.ravel(y).astype(float)
    return float(np.polyfit(x, y, 1)[0])


def corr(x, y):
    return float(np.corrcoef(np.ravel(x), np.ravel(y))[0, 1])


def full(v):
    return np.full(N, v)


# ------------------------------------------------------------------------------------------------ attempts

def tries(w=None, k=0, n=8, **kw):
    """n rounds of one attempt each on component k; returns (world, share right, level gained). The state of the random
    stream is put back before each run by using a copy, so two settings see the same draws."""
    w = world() if w is None else w
    th0 = w.theta.copy()
    ys = [W.attempt(w, ALL, k // 8, full(k), full(-1), cued=np.ones(N, bool), **kw) for _ in range(n)]
    return w, np.array(ys), w.theta - th0


def right(w=None, **kw):
    return float(tries(w, **{"learn": False, "help_ok": False, **kw})[1].mean())


def gained(w=None, **kw):
    return float(tries(w, **{"n": 1, "help_ok": False, **kw})[2].sum())


def level(w, share, k=slice(None)):
    """Set every learner's level to a share of their limit (twice: the limit moves with the level)."""
    for _ in range(40):
        w.theta[:, k] = share * w.limit()[:, k]
    w.peak = np.maximum(w.peak, w.theta)
    return w


def mid():
    return level(world(), .5)


def able():
    return level(world(), .97)


def hard(w=None, by=6.0):
    w = mid() if w is None else w
    w.delta_item = w.delta_item + by
    return w


def gain_failed():
    w = hard()
    w0, y, g = tries(w, n=1, help_ok=False)
    return float(g[~y[0], 0].sum())


def gain_recognised():
    w = mid()
    w.fam[:] = 1.0
    w.lure[:] = 0.0
    return float(tries(hard(w), n=1, help_ok=False, fmt="mc")[2].sum())


def hard_bonus():
    """Among right answers, gain on hard items over gain on easy ones."""
    w = mid()
    w.delta_item = np.where(np.arange(len(w.delta_item)) % 2 == 0, 2.0, -4.0)
    w.idio[:] = 0
    w0, y, g = tries(w, n=1, help_ok=False, fmt="cr")
    it = w0.log["item"][-1]
    ok, h = y[0], w0.delta_item[it] > 0
    return float(g[ok & h, 0].mean() / g[ok & ~h, 0].mean())


def behaviour(code, w=None, by=None, n=12, days=0):
    """Share of ordinary attempts showing a behaviour; by = a learner score: the top half's share less the bottom half's."""
    w = world(days) if w is None else w
    for _ in range(n):
        W.attempt(w, ALL, 0, full(0), full(-1), cued=np.ones(N, bool))
    b = np.stack(w.log["behav"][-n:]) == code
    if by is None:
        return float(b.mean())
    top = by >= np.median(by)
    return float(b[:, top].mean() - b[:, ~top].mean())


def goal(w, g, spread=2.0):
    """Give learners one goal, high for half and low for the rest; returns the score."""
    s = np.where(ALL % 2 == 0, spread, -spread)
    w.goal_trait[:] = 0
    w.goal_state[:] = 0
    w.goal_trait[:, :, g] = s[:, None]
    return s


def goal_behaviour(code, g, w=None):
    w = world() if w is None else w
    s = goal(w, g)
    return behaviour(code, w, by=s)


def asks(w=None, code=None, by=None, n=10, d=0):
    w = hard(mid(), 1.5) if w is None else w
    for _ in range(n):
        W.attempt(w, ALL, d, full(8 * d), full(-1), cued=np.ones(N, bool))
    a = np.stack(w.log["ask"][-n:])
    a = (a > 0) if code is None else (a == code)
    if by is None:
        return float(a.mean())
    top = by >= np.median(by)
    return float(a[:, top].mean() - a[:, ~top].mean())


def ask_goal(g):
    w = hard(mid(), 1.5)
    s = goal(w, g)
    return asks(w, by=s)


def seconds(w=None, **kw):
    w = world() if w is None else w
    tries(w, n=6, help_ok=False, **kw)
    return np.stack(w.log["rt"][-6:])


def composite(share=.97, together=40, found=True, n=6, pk=None, prof=None, stuck=False):
    """Rounds of a composite task whose shortcut is, or is not yet, found."""
    w = level(world(), share)
    w.together[:] = together
    if found:
        w.disc[:] = True
        w.pK[:] = W.PK0 if pk is None else pk
        w.prof[:] = W.PROF0 if prof is None else prof
    for _ in range(n):
        w.last_fail[:] = stuck
        W.attempt(w, ALL, 0, full(-1), full(0), help_ok=False)
    return w


def test_mean(w=None, d=0, **kw):
    w = level(world(), .6) if w is None else w
    return float(W.test_score(w, d, **{"upto": 7, "form": 11, **kw}).mean())


def test_gap(score, w=None, **kw):
    """Test score of the learners high on `score` less that of the rest."""
    w = level(world(), .6) if w is None else w
    s = score(w)
    t = W.test_score(w, 0, upto=7, form=11, **kw)
    top = s >= np.median(s)
    return float(t[top].mean() - t[~top].mean())


# ------------------------------------------------------------------------------------------------ growth and lessons

def lesson(spread=None, known=.3):
    w = level(world(), known)
    w.last_prac[:] = 0
    w.day = 45
    th0 = w.theta.copy()
    W.lessons(w)
    g = (w.theta - th0)[:, 1]
    return w, g


def lesson_lasts():
    """How much longer a lesson lasts for learners who know more of the related skills."""
    w = level(world(), .4)
    s = np.random.default_rng(4).uniform(.2, 1.5, N)
    w.theta *= s[:, None]
    w.last_prac[:] = 0
    w.day = 45
    W.lessons(w)
    return slope(s, w.half[:, 1])


def lesson_gain(known=.3):
    return float(lesson(known=known)[1].mean())


D("G_LESSON", +1, lesson_gain)
D("G_PRACTICE", +1, lambda: gained(mid()))
D("ENC_FLOOR", +1, lambda: lesson_gain(.02))
D("ENC_MID", -1, lesson_gain)
D("G_UNANCHORED", +1, lambda: lesson_gain(.02))
D("ENC_K", +1, lambda: float(W.mn_share(np.array(.0))), on={"MN_A": .6})
D("LESSON_PREP", +1, lambda: slope(world().limit()[:, 1], lesson()[1]), lo=0.0, hi=1.0)
D("ACT_DAYS", +1, lambda: float(W.anchor_strength(world(30), [1], world(30).limit()).mean()))
D("BETA_LAMBDA", +1, lambda: lesson_lasts())
D("C_COUPLING", +1, lambda: float(fresh().limit().mean()), lo=.4, hi=.9)
D("M0", +1, lambda: float(fresh().M[0, 32]))
D("OMEGA_SCI_MATHS", +1, lambda: float(fresh().M[8, 0]))
D("OMEGA_HIST_VERB", +1, lambda: float(fresh().M[24, 16]))
D("OMEGA_SCI_HIST", +1, lambda: float(fresh().M[14, 24]))
D("OMEGA_HIST_SCI", +1, lambda: float(fresh().M[30, 8]))


def by_trait(trait, f):
    w = fresh()
    return slope(getattr(w, trait), f(w))


D("CEIL_B", +1, lambda: by_trait("b", lambda w: np.log(w.k_tilde).mean(1)))
D("CEIL_H", +1, lambda: by_trait("h", lambda w: np.log(w.k_tilde).mean(1)))
D("START_H", +1, lambda: by_trait("h", lambda w: np.log(w.theta / w.k_tilde).mean(1)))
D("START_SCALE", +1, lambda: float(fresh().theta.mean()))
D("START_RHO", +1, lambda: (lambda w: corr(np.log(w.theta), np.log(w.k_tilde)))(fresh()), lo=.2, hi=.9)
D("APT_S", -1, lambda: (lambda w: corr(np.log(w.k_tilde[:, :8]).mean(1), np.log(w.k_tilde[:, 16:24]).mean(1)))(fresh()),
  lo=.1, hi=.8)


def days(n=3, w=None):
    w = world() if w is None else w
    for _ in range(n):
        W.school_day(w)
    return w


D("R_INTRINSIC", +1, lambda: float(days(5).theta[:, 40:].mean()))   # typing: never practised
OLD_VALUE = {"V8E2": 0, "V8E4": 0, "V8E5": 0, "V8F": 0}
D("RATE_B", +1, lambda: (lambda w: slope(w.b, np.log(W.rate(w))))(world()))
D("RATE_V", +1, lambda: (lambda w: slope(w.value[:, :4].mean(1), np.log(W.rate(w))))(world()), on=OLD_VALUE)
D("ATL_G", +1, lambda: (lambda w: slope(w.pi, np.log(W.rate(w))))(world()), on={"ATL_GROWTH": 1})
D("SLOPE_SD_C", +1, lambda: float(np.log(fresh().slope_mult).mean(0).std()), on={"SLOPE_HET": 1})
D("SLOPE_SD_LC", +1, lambda: float(np.log(fresh().slope_mult).std(0).mean()), on={"SLOPE_HET": 1})
D("RE_C", +1, hard_bonus)
D("FAIL_LEARN", +1, gain_failed)
D("KT_FAIL_CREDIT", +1, gain_failed, lo=.2, hi=.8)
D("REC_LEARN", +1, gain_recognised, lo=.2, hi=.8)


def reread(**kw):
    w = mid()
    th0 = w.theta.copy()
    W.restudy(w, ALL, 0, **kw)
    return w, float((w.theta - th0)[:, 0].mean())


D("RESTUDY_LEARN", +1, lambda: reread()[1], lo=.2, hi=.8)
D("ROLE_GAIN_FAIL", +1, lambda: reread()[1])


def potentiated():
    w = mid()
    W._r56_mark(w, ALL, full(0), W.calendar(w.day))
    th0 = w.theta.copy()
    W.restudy(w, ALL, 0)
    return float((w.theta - th0)[:, 0].mean())


D("R56_POT", +1, potentiated)


def explained():
    w = hard(level(world(), .8), 0)
    w.goal_trait[:] = 1.0
    w.goal_trait[:, :, W.PAV] = 0
    idx = ALL[ALL % 2 == 0]
    rest = ALL[ALL % 2 == 1]
    th0 = w.theta.copy()
    w.delta_item += 4
    for _ in range(6):
        W.attempt(w, idx, 0, np.zeros(len(idx), int), np.full(len(idx), -1), cued=np.ones(len(idx), bool))
    return float((w.theta - th0)[rest, 0].sum())


D("EXPLAIN_GAIN", +1, explained, on={"HELP_PROP": 5.0, "PEER_SHARE": 1.0})


def agreed_right():
    w = mid()
    th0 = w.theta.copy()
    W._discussion_learning(w, ALL, 0, 0, np.zeros(N, bool), np.ones(N, bool))
    return float((w.theta - th0)[:, 0].sum())


D("ROLE_GAIN_SOCIAL", +1, agreed_right)


def passed_on():
    w = mid()
    th0 = w.theta.copy()
    W.attempt(w, ALL, 0, full(0), full(-1), help_ok=False)
    return float((w.theta - th0)[:, 1:3].sum())


D("XFER_TAU", +1, passed_on, on={"XFER": 1})


def drift(scale=False):
    w = world()
    if scale:
        return float(fresh().drift.std())
    d0 = w.drift.copy()
    return corr(d0, days(4, w).drift)


D("DRIFT_SD", +1, lambda: drift(True), on={"RIVAL": "C"})
D("DRIFT_HALF", +1, drift, on={"RIVAL": "C"}, lo=2, hi=120)
D("MN_A", +1, lambda: float(W.mn_share(np.array(.1))), lo=.2, hi=.6)


def aided(t=0):
    w = world()
    w.mn_given = np.ones(w.theta.shape, bool)
    w.day = 0
    W._mn_rescue(w, ALL, [0], np.zeros((N, 1)), np.zeros((N, 1), bool))
    return float(W.mn_term(w, ALL, full(w.practice_items[0, 0]), W.calendar(0) + t).mean())


D("MN_C", +1, aided, on={"MNEMONIC": 1})
D("MN_HALF", +1, lambda: aided(20), on={"MNEMONIC": 1})
D("PREREQ_RHO", +1, lambda: (lambda g: float(g[3, 0] / g[3, 2]))(W.prereq_graph(world())))


def soft_min(weak=0.0, w_weak=1.0):
    Wk = np.zeros((1, W.K))
    Wk[0, 0], Wk[0, 1] = w_weak, 1.0
    th = np.full((1, W.K), .8)
    th[0, 0] = weak
    return float(W.prereq_anchor(Wk, th, np.ones((1, W.K)), np.ones((1, W.K)), np.zeros((1, 1)))[0, 0])


D("PREREQ_SOFTMIN_K", -1, soft_min, on={"PREREQ_GATE": 2})
D("PREREQ_P2_MIN", +1, lambda: soft_min(w_weak=.5), on={"PREREQ_GATE": 2}, lo=.3, hi=.7)

# ------------------------------------------------------------------------------------------------ forgetting

ONE_STORE = {"G9": 0}


def faded(days_away=30, what="theta", w=None, **tweak):
    """Mean of what is left of a skill, days after its last practice."""
    w = level(world(), .3) if w is None else w
    w.theta0 = w.theta.copy() * .2
    w.last_prac[:] = 0
    w.decay_cal = 0
    w.fam[:] = .9
    w.fam_peak = w.fam.copy()
    W.decay_to(w, days_away)
    return float(getattr(w, what).mean())


D("KC_HALF", +1, lambda: (lambda w: faded(w=w))(fresh()), on=ONE_STORE)
D("FLOOR_FRAC", +1, lambda: faded(3000), on=ONE_STORE)
D("FAM_HALF_X", +1, lambda: faded(what="fam"))
D("ROLE_FLOOR_FAM", +1, lambda: faded(9000, "fam"), lo=.5, hi=1.5)
D("DUR_PW_C", +1, lambda: float(W.dur_kept(30, 195.0)), on={"DUR_FORM": 1})
D("DUR_PW_A", -1, lambda: float(W.dur_kept(30, 195.0)), on={"DUR_FORM": 1})
D("DUR_TR_PHI", -1, lambda: float(W.dur_kept(30, 195.0)), on={"DUR_FORM": 2})
D("DUR_TR_TAU", +1, lambda: float(W.dur_kept(30, 195.0)), on={"DUR_FORM": 2})
D("DUR_TR_HX", +1, lambda: float(W.dur_kept(30, 195.0)), on={"DUR_FORM": 2})
D("MEM_C", -1, lambda: faded(60), on={"G9": 0, "MEM_FLOOR": 2})


def spaced(ok=True, gap=20, half=None, gain=None):
    w = world()
    w.last_prac[:] = 0
    if half:
        w.half[:] = half
    W.space(w, ALL, full(0), gap, full(ok).astype(bool), None if gain is None else full(gain))
    return float(w.half[:, 0].mean())


D("SP_G2", +1, spaced)
D("SP_FAIL", +1, lambda: spaced(False), lo=.5, hi=.95)
D("HALF_MAX", +1, lambda: spaced(half=5000.0))
D("SP_G", +1, spaced, on={"SPACE_RULE": "v7f"})
D("SP_T", -1, spaced, on={"SPACE_RULE": "v7f"})
D("EPS_F", +1, lambda: spaced(False, gain=1.0), on={"M1F": 1})
D("MS_S", -1, lambda: spaced(half=800.0), on={"M1S": 1})


def any_recall():
    w = mid()
    h0 = w.half.copy()
    tries(w, n=4, help_ok=False, fmt="cr")
    return float((w.half - h0)[:, 0].mean())


D("R30_RET_HALF", +1, any_recall, lo=.1, hi=.4)


def reread_left(t=5):
    w, _ = reread()
    w.decay_cal = 0
    W.decay_to(w, t)
    return float(w.theta[:, 0].mean())


D("R30_LAB_DAYS", +1, reread_left, on=ONE_STORE, lo=2.0, hi=10.0)
D("R30_KAPPA", +1, reread_left, on={"G9": 0, "R30_LAB_DAYS": 2.0}, lo=.2, hi=.8)


def relearned():
    w = level(world(), .3)
    w.peak = w.theta * 1.5
    th0, pk0 = w.theta.copy(), w.peak.copy()
    w.mem_S = np.full_like(w.theta, .5)
    w.theta = w.theta + .02
    W._mem_gain(w, th0, pk0)
    return float((w.theta - th0).mean())


D("SAV_K", +1, relearned, on={"G9": 0, "MEM_SAV": 1})


def busy_clock():
    w = world()
    W._ic_extend(w, 0)
    g = np.zeros(N)
    g[0] = 1.0
    w.ic_gain[0] = g
    W._ic_extend(w, 3)
    return float(w.ic_clk[0, 3] - w.ic_clk[1, 3])


D("INTF_WG", +1, busy_clock, on={"G9": 0, "MEM_INTF": 1})
TWO = {"G9": 0, "TWO_STORE": True}


def two_store(ok=None, t=5):
    w = fresh()
    w.lab[:] = .2
    w.lab_t[:] = 0
    w.theta = w.dur + W.lab_retained(w, t)
    w.theta_last = w.theta.copy()
    if ok is None:
        return float(W.lab_retained(w, t).mean())
    w.day_tried[:] = True
    w.day_succ[:] = ok
    d0 = w.dur.copy()
    W.day_end(w, t)
    return float(w.lab_S.mean()), float((w.dur - d0).mean())


D("LAB_S0", +1, two_store, on=TWO)
D("CONS", +1, lambda: two_store(True)[1], on=TWO)
D("LAB_G", +1, lambda: two_store(True)[0], on=TWO)
D("LAB_FAIL", +1, lambda: two_store(False)[0], on=TWO, lo=.5, hi=.95)


def labile(events, at=60, read="ret", gain=.2):
    """The fresh-learning memory after a list of (day, kind) events; kind 1 recalled, 0 failed then told, 2 a lesson."""
    w = world()
    w.theta0 = w.theta * .5
    for day, kind in events:
        if day:
            W._g9_decay(w, day)
        W._g9_event(w, ALL, full(0), full(kind), full(.6), day)
        w.theta[:, 0] += gain
        W._g9_add(w, ALL, full(0), full(gain))
    if read == "ret":
        return float(W._G9_FORMS[W.G9]["ret"](w, ALL, full(0), at).mean())
    W._g9_decay(w, at)
    return float(w.theta[:, 0].mean())


F1 = {"G9": 1}
D("G9_T1", +1, lambda: labile([(0, 2)], 5))
D("G9_R102_AS", +1, lambda: labile([(0, 2), (3, 2)], 6))
D("G9_M1_S1", +1, lambda: labile([(0, 1)]))
D("G9_M1_M", +1, lambda: labile([(0, 1), (25, 1)]))
D("G9_M1_FB", +1, lambda: labile([(0, 1), (25, 0)]), lo=2.0, hi=5.0)
D("G9_R102_AR", +1, lambda: labile([(0, 1), (3, 1)], 400), on=F1)
D("G9_AR", +1, lambda: labile([(0, 1), (3, 1)], 60), on={"G9": 1, "G9_R102": 0})
D("G9_AS", +1, lambda: labile([(0, 2), (3, 2)], 10), on={"G9": 1, "G9_R102": 0})
D("G9_F1_RBAR", -1, lambda: labile([(0, 1), (1, 1)], 400), on=F1, lo=.3, hi=.9)
D("G9_F1_SESS", +1, lambda: labile([(0, 1)] * 6, 400), on=F1, lo=1, hi=5)
D("G9_F1_BLOCK", -1, lambda: labile([(0, 1)], 400), on=F1, lo=1, hi=5)
D("G9_TT_MU", +1, lambda: labile([(0, 1)], read="theta"), on={"G9_TT": 1}, lo=.002, hi=.01)
D("G9_TT_RHO", +1, lambda: labile([(0, 1)], read="theta"), on={"G9_TT": 2}, lo=.1, hi=.6)


def after_answering(shown):
    """The level of a skill 60 days after everybody answered one question on it."""
    w = world()
    W.attempt(w, ALL, 0, full(0), full(-1), help_ok=False, fmt="cr", feedback="correct_answer" if shown else "none")
    W.decay_to(w, W.calendar(w.day) + 60)
    return float(w.theta[:, 0].mean())


D("G9_TT_RHO_A", +1, lambda: after_answering(True), on={"G9_TT": 2}, lo=.1, hi=.9)
D("G9_TT_RHO_U", +1, lambda: after_answering(False), on={"G9_TT": 2}, lo=.1, hi=.9)
D("G9_DL_PHI", +1, lambda: labile([(0, 1), (20, 1)], 400, "theta"), on={"G9_DL": 1}, lo=.1, hi=.6)
D("G9_DL_GAP", -1, lambda: labile([(0, 1), (10, 1)], 400, "theta"), on={"G9_DL": 1, "G9_DL_PHI": .5}, lo=5.0, hi=14.0)
D("G9_CONS_K", +1, lambda: labile([(0, 1)], read="theta"), on={"G9_CONS": 4}, lo=.002, hi=.01)


def summer(read):
    w = world()
    w.last_prac[:, :8] = 0
    w.decay_cal = 10
    W.summer_use(w, 10, 94)
    return {"n": float(w.su_n.mean()), "sd": float(np.log1p(w.su_n).std()), "h": corr(w.su_u, w.h), "g": float(w.theta.mean())}[read]


D("US_RATE", +1, lambda: summer("n"))
D("US_SD", +1, lambda: summer("sd"))
D("US_RH", +1, lambda: summer("h"))
D("US_G", +1, lambda: summer("g"))
D("GAP_STEP GAP_DOSE", -1, lambda: return_right(), on={"GAP_DROP": 1}, lo=.2, hi=3.0)
D("GAP_OBS_STEP GAP_OBS_DOSE", -1, lambda: return_right(), on={"GAP_DROP_OBS": 1}, lo=.2, hi=3.0)


def return_right():
    w = mid()
    w.last_prac[:] = 0
    w.day = 5
    return right(w, k=0, n=6)


# ------------------------------------------------------------------------------------------------ questions and facts

def qmem(S=5.0, ok=True, p=.5, study=False, feedback=False, same_day=False, f=None):
    w = world()
    w.stab[:] = S
    if same_day:
        w.r401_grev[:] = 30
    (f or W.update_stability)(w, ALL, full(3), None if study else full(ok).astype(bool), full(p), 30, study=study,
                              feedback=feedback)
    return float(w.stab[:, 3].mean())


D("S0", +1, lambda: qmem(S=0.0))
D("G_STAB", +1, qmem)
D("S_EXP", -1, lambda: qmem(S=20.0))
D("R_EFF", +1, lambda: (qmem(p=.1) - 5) / (qmem(p=.9) - 5))
D("FAIL_FRAC", +1, lambda: qmem(ok=False))
D("STUDY_FRAC", +1, lambda: qmem(study=True, p=0.0))
D("FB_S", +1, lambda: qmem(S=.5, ok=False, feedback=True))
D("FSRS_C FSRS_F", -1, lambda: float(W.retrievability(np.array(5.0), 20)))
D("MEM_FAST", +1, lambda: recall(1), on={"R401_CS": 0})
D("MEM_FAST_DAYS", +1, lambda: recall(2), on={"R401_CS": 0})


def recall(t):
    w = world()
    w.stab[:] = 5.0
    w.rev_day[:], w.last_seen[:], w.wd_seen[:], w.wd_rev[:] = 0, 0, 0.0, 0.0
    return float(W.fact_recall_p(w, ALL, full(3), full(0.0), t).mean())


def seen_long_ago():
    w = mid()
    w.stab[:] = 500.0
    w.wd_rev[:] = 0.0
    return right(w, n=12)


D("MEM_DUR", +1, seen_long_ago, lo=0.0, hi=2.0)
D("FACT_ADD_STUDY", +1, lambda: W.fact_add_step(np.zeros(1), np.ones(1), True, False)[0].mean())
D("FACT_ADD_RATIO", +1, lambda: W.fact_add_step(np.zeros(1), np.full(1, 2.0), True, False)[0].mean())
D("FACT_ADD_GUESS", +1, lambda: W.fact_add_step(np.zeros(1), np.zeros(1), True, True)[0].mean())
D("FACT_S_STUDY", +1, lambda: qmem(S=0.0, study=True, p=0.0, f=W.fact_update_stability),
  on={"FACT_FIX_GROWTH": 0, "FACT_FIX_SHOWN": 0})
D("FACT_G_S_STUDY", +1, lambda: qmem(S=0.0, study=True, p=0.0, f=W.fact_update_stability))
D("FACT_G_STAB", +1, lambda: qmem(f=W.fact_update_stability))
D("FACT_G_STUDY_FRAC", +1, lambda: qmem(study=True, p=0.0, f=W.fact_update_stability), lo=0.0, hi=.3)
D("FACT_SD", +1, lambda: float(W.fact_u(world()).std()))
D("WD_S_AMP", +1, lambda: minutes(), lo=.2, hi=1.0)
D("WD_S_TAU", +1, lambda: minutes(), on={"WD_S_AMP": 1.0})


def minutes():
    w = world()
    w.wd_seen[:] = 9 / 24
    w.wd_t[:] = 9 * 3600 + 300
    return float(W.item_short(w, ALL, full(3), 0).mean())


SLEEP1 = {"R401_CS": 0, "WD_SLEEP": 1}
D("WD_SL_KAPPA", +1, lambda: float(W._wd_sleep_age(world(), ALL, full(.4), full(.6)).mean()), on=SLEEP1)
D("WD_SL_KEEP", +1, lambda: float(W._wd_sleep_age(world(), ALL, full(.35), full(2.4)).mean()), on=SLEEP1, lo=0.0, hi=1.0)


def fact_left(t, un=False):
    w = world()
    w.wd_seen[:] = .4
    if un:
        w.r401_un[:] = True
    w.wd_t[:] = 12 * 3600
    return float(sum(W.r401_parts(w, ALL, full(3), t)).mean())


D("R401_T", +1, lambda: fact_left(0))
D("R401_SIGMA", +1, lambda: fact_left(2), lo=.2, hi=.9)
D("R401_RHO", -1, lambda: fact_left(1), on={"R401_SIGMA": .2}, lo=0.0, hi=1.0)
D("R401_TS", +1, lambda: fact_left(2))
D("R401_IOTA", -1, lambda: fact_left(0), lo=0.0, hi=1.0)
D("R401_U", -1, lambda: fact_left(0), on={"R401_IOTA": 1.0})
D("R401_TAU", -1, lambda: fact_left(1), on={"R401_SIGMA": .2}, lo=5.0, hi=50.0)
BR = {"R401_BRANCH": 1}
D("R401_SIGMA_R", +1, lambda: fact_left(2, True), on=BR, lo=.2, hi=.9)
D("R401_RHO_R", -1, lambda: fact_left(1, True), on={"R401_BRANCH": 1, "R401_SIGMA_R": .2}, lo=0.0, hi=1.0)
D("R401_TS_R", +1, lambda: fact_left(2, True), on=BR)
# a right answer adds more and a wrong one costs more: the ratio of the two, both on the same day
D("R401_SD_W17", +1, lambda: qmem(S=1.0, same_day=True) / qmem(S=1.0, ok=False, feedback=True, same_day=True), on={"R401_SDF": 2})
D("R401_SD_W18", +1, lambda: qmem(S=1.0, same_day=True) + qmem(S=1.0, ok=False, feedback=True, same_day=True), on={"R401_SDF": 2})
D("R401_SD_W19", -1, lambda: qmem(S=1.5, same_day=True), lo=0.0, hi=.1)
D("R401_SDF_SMIN", +1, lambda: qmem(S=.01, ok=False, same_day=True), on={"R401_SDF": 1}, lo=.001, hi=.2)

# ------------------------------------------------------------------------------------------------ load and support

ALLY = np.ones(N, bool)


def loaded(**kw):
    """Share right on a composite task by learners who are overloaded."""
    w = level(world(), .3)
    w.b[:] = -2.0
    return float(np.mean([W.attempt(w, ALL, 0, full(-1), full(1), help_ok=False, learn=False, **kw) for _ in range(20)]))


def loaded_gain(**kw):
    w = level(world(), .3)
    w.b[:] = -2.0
    th0 = w.theta.copy()
    W.attempt(w, ALL, 0, full(-1), full(1), help_ok=False, **kw)
    return float((w.theta - th0).sum())


D("GAMMA_R", -1, loaded)
D("GAMMA_L", -1, loaded_gain)
D("E_INNER", -1, loaded)
D("ASSIST_STEPS", +1, lambda: loaded(assist=ALLY), on={"R188_RED": 0}, lo=0, hi=3)
D("ASSIST_ETA", +1, lambda: loaded(assist=ALLY))


def counts(which, share=.75):
    w = level(world(), share)
    lv = W.elements(w, ALL, full(0), full(-1), w.limit())
    return float(lv[which].sum())


D("AUTOMATED", -1, lambda: counts(2), lo=.5, hi=.9)
D("ROLE_AUTO_LOAD", -1, lambda: counts(2), lo=.8, hi=1.2)
D("ROLE_AUTO_KNOW", -1, lambda: float(W.known(np.array(.75))))
D("ROLE_AUTO_BEHAV", -1, lambda: behaviour(2, level(world(), .75)), on={"CARELESS": .5}, lo=.8, hi=1.2)
KNOWING = {"R188_RED_C": 4.0}


def helped(share=.8, **kw):
    return right(level(world(), share), assist=ALLY, n=12, **kw)


D("R188_RED_C", -1, helped, lo=.5, hi=8.0)
D("R188_TAU", +1, lambda: helped(.6), on={"R188_KNOWN": 1, "R188_RED_C": 4.0}, lo=.1, hi=.5)
D("R188_RHO", -1, lambda: gained(level(world(), .8), assist=ALLY), on={"R188_GAIN": 1, "R188_RED": 0}, lo=.1, hi=.6)
D("R55_GAIN", +1, lambda: gained(level(world(), .5), assist=ALLY), on={"R55_WE": 1, "R188_RED": 0})


def ill_fitting():
    w = level(world(), .5)
    w.b[:] = -4.0
    return float(np.mean([W.attempt(w, ALL, 0, full(-1), full(1), help_ok=False, learn=False, assist=ALLY) for _ in range(20)]))


D("R188_EI_W", +1, ill_fitting, on={"R188_EI": 1, "R188_KNOWN": 0, "R188_RED_C": 3.0}, lo=.5, hi=4.0)
MOT = {"R188_MOT": 1, "R188_RED": 0, "ZETA": 2.0}
D("R188_MOT_C", +1, lambda: helped(.2) - helped(.9), on=MOT, lo=.5, hi=4.0)
D("R188_MOT_M", +1, lambda: helped(.5), on={**MOT, "R188_MOT_C": 4.0}, lo=.1, hi=.9)


def rich(support=False, k=(0, 1, 2, 9, 10), w=None, ctx=0, tc=1, reps=6):
    w = level(world(), .5) if w is None else w
    return np.mean([W.rich_score(w, ALL, list(k), ctx, support=support, task_class=tc) for _ in range(reps)], 0)


D("SUPPORT", +1, lambda: float(rich(True).mean()))
D("CASCADE", -1, lambda: float(rich().mean()))
D("CONTEXT_SD", +1, lambda: slope(world().x[:, 0], rich()))
D("OCC_PT_SD", +1, lambda: float(rich().std()))
D("G_TASK", +1, lambda: (lambda w: (W.weekly_task(w), float(w.psi[:, 0].mean()))[1])(world()), lo=0.0, hi=.2)

# ------------------------------------------------------------------------------------------------ fluency and transfer

D("CHUNK_LEVEL CHUNK_COUNT", -1, lambda: (lambda w: (w.together.__setitem__(slice(None), 10),
                                                    float(W.readiness(w, ALL, 0, w.limit()).mean()))[1])(mid()))


def found_new(stuck=False, share=.97, together=25):
    return float(composite(share, together, found=False, n=8, stuck=stuck).disc[:, 0].mean())


D("DISC_H0", +1, found_new)
D("DISC_K", -1, lambda: found_new(share=.5, together=0), lo=1.0, hi=10.0)
D("IMPASSE", +1, lambda: found_new(True))
D("PK0", +1, lambda: float(np.stack(composite().log["route"][-6:]).mean()), lo=.1, hi=.6)
D("TAKEOVER", +1, lambda: float(composite().pK[:, 0].mean()))
D("PROF_RATE", +1, lambda: float(composite(pk=1.0).prof[:, 0].mean()))
D("PROF0", +1, lambda: float(W.elements(composite(n=0, pk=1.0), ALL, full(-1), full(0), able().limit())[0].mean()), lo=.5, hi=.9)
D("APPLY_SHARE", +1, lambda: float((fresh().item_dist > 0).mean()))
D("SPAN0", +1, lambda: float(fresh().span.mean()))


def widened(kind):
    w = world()
    W.case_lesson(w, ALL, 0, kind)
    return float(w.span[:, 0].mean())


D("SPAN_CASE", +1, lambda: widened("tell"))
D("SPAN_CMP", +1, lambda: widened("compare"))
D("SPAN_INV", +1, lambda: widened("invent"))


def far_success():
    w = able()
    w.item_dist[:] = .4
    w.span[:] = .5
    return float(tries(w, n=5, help_ok=False)[0].span[:, 0].mean())


D("SPAN_G", +1, far_success)
D("NOTICE_K", -1, lambda: test_mean(dist=.6, select=False), lo=4.0, hi=12.0)
D("NOTICE_0", +1, lambda: test_mean(dist=.3, select=False), lo=0.0, hi=3.0)
OLD_MIX = {"IL_D1": 0}


def mixed(read="discrim", switch=True, n=8):
    w = level(world(), .5)
    w.sim[:] = np.where(w.sim > 0, .9, 0)
    for j in range(n):
        W.attempt(w, ALL, 0, full(j % 3 if switch else 1), full(-1), cued=np.zeros(N, bool), help_ok=False, sel_hi=7)
    return float(getattr(w, read)[:, :4].mean())


D("SIM_MAX", -1, lambda: test_mean(level(fresh(), .8)), on=OLD_MIX)
D("DISC_G", +1, mixed, on=OLD_MIX)
D("DISC_ERR", +1, mixed)
def fetched(s=None):
    """Right on a named test after three skills practised in turn, with links that start at 0."""
    w = level(world(), .5)
    for j in range(6):
        W.attempt(w, ALL, 0, full(j % 3), full(-1), cued=np.ones(N, bool), help_ok=False)
    return test_mean(w, select=False)


D("KIND_KNOWN", -1, lambda: test_mean(level(fresh(), .6), select=False), lo=0.0, hi=1.0)
D("KIND_G", +1, fetched, on=dict(KIND_KNOWN=1.0), lo=0.05, hi=0.5)
D("HALF_KNOWN", -1, lambda: test_mean(level(fresh(), .6), select=False), lo=0.0, hi=1.0)
D("D1_G", +1, mixed)
D("D1_C0", -1, lambda: test_mean(able()), lo=-1.0, hi=1.0)
D("D1_SIM_MAX", -1, lambda: test_mean(level(fresh(), .8)))
D("R231_G", +1, lambda: mixed_choice(), on={"R231": 1})
D("R231_C0", -1, lambda: test_mean(able()), on={"R231": 1}, lo=-1.0, hi=1.0)
D("R101_SIM_MAX", -1, lambda: test_mean(level(fresh(), .8)), on={"IL_D1": 0, "R101": 1}, lo=.5, hi=2.0)
D("R101_DISC_G", +1, mixed, on={"IL_D1": 0, "R101": 1})
D("D2_G", +1, lambda: mixed("d2_r", switch=False))


def mixed_choice():
    w = able()
    for j in range(6):
        W.attempt(w, ALL, 0, full(1), full(-1), cued=np.zeros(N, bool), help_ok=False, sel_hi=7)
    return float(w.r231_choice[:, 1].mean())


def shared_seen():
    w = level(world(), .4)
    w.d2_r[:] = .8
    return test_mean(w, select=False)


D("D2_B", +1, shared_seen, lo=0.0, hi=2.0)

# ------------------------------------------------------------------------------------------------ answering

D("IDIO_SD", +1, lambda: float(fresh().idio.std()))
PERSIST = {"RESP_PERSIST": 1}
D("S_RESP", -1, lambda: float(W.logistic_resp(np.array(1.0))), on=PERSIST)
D("RESP_TAU", +1, lambda: (lambda w: (lambda i0: (W.drift_resp(w), corr(i0, w.idio))[1])(w.idio.copy()))(world()), on=PERSIST)
IRT = {"OBS_2PL": 1}


def item_sd(what):
    w = fresh()
    d = w.delta_item[:W.K * W.ITEMS_PER_COMP].reshape(W.K, -1)
    mc = w.item_mc[:d.size]
    a = np.log(w.item_a[:d.size])
    return {"all": float(d.std()), "comp": float(d.mean(1).std()), "mc": float(a[mc].std()), "cr": float(a[~mc].std())}[what]


D("OBS_ABILITY_SD OBS_B_RATIO", +1, lambda: item_sd("all"), on=IRT)
D("OBS_COMP_SD", +1, lambda: item_sd("comp"), on=IRT, lo=.1, hi=.7)
D("OBS_LOGA_SD", +1, lambda: item_sd("mc"), on=IRT)
D("OBS_LOGA_SD_CR", +1, lambda: item_sd("cr"), on=IRT)


def lucky():
    fresh()
    try:
        return float(np.max(W.RSP.observed(np.zeros(1), np.ones(1, bool), np.zeros(1))))
    finally:
        W.RSP.GUESS = {}


D("OBS_C_MC", +1, lucky, on=IRT)
D("MC_SHARE", +1, lambda: float(fresh().item_mc.mean()))
D("KN_K", +1, lambda: float(W.known(np.array(.8)) - W.known(np.array(.7))))
D("SLIP", -1, lambda: float(W.respond(.5, 1.0)))
D("ATT_ETA0", +1, lambda: right(mid()))
D("C4_ETA0", +1, lambda: (lambda w: float(np.mean(w.log["correct_diag"])))(tries(mid(), help_ok=False)[0]))
D("FAM_G", +1, lambda: float(tries(world(), n=2, help_ok=False)[0].fam[:, 0].mean()))
D("FAM_LESSON", +1, lambda: float(lesson()[0].fam[:, 1].mean()))
D("FAM_REC", +1, lambda: test_mean(level(world(), .3), fmt="mc"))
D("OCC_SD", +1, lambda: float((W.test_score(mid(), 0, upto=7, form=5, occ_cal=1) - W.test_score(mid(), 0, upto=7, form=5, occ_cal=2)).std()))
D("ZETA", +1, lambda: right(mid(), tau=full(1.0)) - right(mid(), tau=full(-1.0)))
D("TEST_DIST", -1, lambda: test_mean(), on={"RIVAL": "B"})
D("RT_BASE RT_PER_ELEM RT_SPEED", +1, lambda: (lambda w: (w.prac_n.__setitem__(slice(None), 20), float(seconds(w).mean()))[1])(mid()))
D("RT_SD", +1, lambda: float(np.log(seconds(able())).std()))
D("RT_CHUNK", +1, lambda: float(np.stack(composite(pk=1.0).log["rt"][-6:]).mean()))
D("RT_HINT", +1, lambda: float(seconds(mid(), support=full(W.HINT)).mean()))
D("ANX_DC", +1, lambda: float(W.anx_answer_term(1.0, 1.0)), lo=-.05, hi=-.01)
D("ANX_DC2", +1, lambda: float(W.anx_answer_term(2.0, 1.0)), lo=.01, hi=.05)
D("ANX_O", +1, lambda: float(W.anx_omit_p(np.array(1.0), 0.0)), on={"ANX_OMIT_P": .05})
D("ANX_DO", +1, lambda: float(W.anx_omit_p(np.array(1.0), 1.0)), on={"ANX_OMIT_P": .05})
D("ANX_OMIT_P", +1, lambda: float(W.anx_omit_p(np.array(0.0), 0.0)), lo=.01, hi=.1)
D("SPARSE_GRAD", -1, lambda: (lambda w: slope(w.var_z, w.var_delta))(fresh()), on={"SPARSE_ITEMS": 1, "SPARSE_V": 200})
D("SPARSE_S", +1, lambda: float(fresh().var_cum[9]), on={"SPARSE_ITEMS": 1, "SPARSE_V": 200})
D("SPARSE_V", -1, lambda: float(fresh().var_cum[0]), on={"SPARSE_ITEMS": 1}, lo=100, hi=300)
D("TRAP_SHARE", +1, lambda: float(fresh().item_trap.mean()))

# ------------------------------------------------------------------------------------------------ effort and tiring

D("STATE_SD", +1, lambda: float(fresh().state.std()))
D("ENGAGE_SD", +1, lambda: float(fresh().engage.std()))
D("DAILY_SD", +1, lambda: (lambda w: float((W.effort(w, ALL, 0) - W.effort(w, ALL, 0)).std()))(world()))


def carried(field, n):
    w = world()
    x0 = getattr(w, field).copy()
    return corr(x0, getattr(days(n, w), field))


D("EFF_HALF", +1, lambda: carried("state", 1), lo=.3, hi=5.0)
D("STATE_HL_SHORT", +1, lambda: carried("state", 1), lo=.3, hi=5.0)
D("ENGAGE_HALF_LIFE", +1, lambda: carried("engage", 5), lo=1, hi=12)


def early_late():
    y, _ = W.test_score(level(world(), .4), 0, upto=7, form=5, raw=True)
    return float(y[:, :10].mean() - y[:, -10:].mean())


D("STAMINA", +1, early_late, lo=0.0, hi=3.0)
TIRE = {"FATIGUE": 1}


def tired(what):
    w = world(5)
    s = [W.fatigue_slope(w, d, w.theta[:, d * 8:d * 8 + 8]) for d in (0, 1)]
    a = w.theta[:, :8].mean(1)
    return {"sd": float(np.log(s[0]).std()), "rho": corr(*s), "exp": slope(a, s[0]), "mean": float(s[0].mean())}[what]


D("FAT_SD", +1, lambda: tired("sd"), on=TIRE, lo=.1, hi=.8)
D("FAT_RHO", +1, lambda: tired("rho"), on={"FATIGUE": 1, "FAT_SD": .5}, lo=.1, hi=.9)
D("FAT_EXP", -1, lambda: tired("exp"), on=TIRE, lo=.1, hi=.5)
D("FAT_TRAIN", -1, lambda: tired("mean"), on=TIRE, lo=.1, hi=.5)
D("FAT_RECOVER", -1, lambda: float(W.fatigue_position(20)[10]), on={"FATIGUE": 1, "FAT_BREAK": 10}, lo=.2, hi=.9)
D("POS_DRIFT_SD_BY_SUBJECT", +1, lambda: float(W.pos_drift(world(), 0).std()), on={"POS_DRIFT": 1}, lo=(.1,), hi=(.5,))
D("BLOCK_SLOPE_SD", +1, lambda: float(W.block_slope_eta(world(), 0, 24).std()), on={"BLOCK_SLOPE": 1}, lo=.1, hi=.5)
D("STEM_VAR", +1, lambda: float(np.mean(np.prod(W.stem_eta(world(), 0, [0, 0], 2, 5), axis=1))), on={"STEM_DEP": 1}, lo=.1, hi=2.0)
D("STEM_VAR_BY_SUBJECT", +1, lambda: float(np.mean(np.prod(W.stem_eta(world(), 0, [0, 0], 2, 5), axis=1))), on={"STEM_DEP": 1},
  lo=(.1,), hi=(2.0,))
D("POS_DRIFT_RHO", +1, lambda: corr(*W.pos_drift_u(3).T[:2]), lo=.1, hi=.9)

# ------------------------------------------------------------------------------------------------ self-belief and interest

def beliefs(read, w=None):
    """One weekly update of self-belief after a week in which results in the subjects differ."""
    w = world() if w is None else w
    r = np.random.default_rng(5)
    acc = np.clip(.6 + .15 * r.standard_normal((N, W.N_DOMAINS)) + .1 * r.standard_normal(w.cls.max() + 1)[w.cls][:, None], .05, .95)
    w.week_n[:], w.week_correct = 100.0, 100 * acc
    b0 = w.beta.copy()
    W.weekly_beliefs(w)
    X = np.column_stack([np.ones(N), acc[:, :4], w.sc_resid[:, 0] if hasattr(w, "sc_resid") else np.zeros(N)])
    X = np.column_stack([X, np.bincount(w.cls, acc[:, 0])[w.cls] / np.bincount(w.cls)[w.cls]])
    c = np.linalg.lstsq(X, w.beta[:, 0] - (1 - W.RHO_SELF) * b0[:, 0], rcond=None)[0]
    return {"own": c[1], "near": c[2], "far": c[3] + c[4], "resid": c[5], "class": c[6]}[read]


SC2 = {**OLD_VALUE, "SC_V7W": 1}
D("RHO_SELF", +1, lambda: beliefs("own"))
D("KAPPA_SELF", -1, lambda: beliefs("far"), on=OLD_VALUE)
D("KAPPA_NEAR", +1, lambda: beliefs("near"), on=OLD_VALUE)
D("SC_A", -1, lambda: beliefs("far"), on=SC2)
D("V8E2_A", -1, lambda: beliefs("far"))
D("SC_C", +1, lambda: beliefs("near"), on=SC2)
D("V8E2_C", +1, lambda: beliefs("near"), lo=0.0, hi=.3)
D("SC_LAMBDA", -1, lambda: beliefs("class"), on=SC2, lo=.1, hi=.9)   # the class's own level counts against a learner more
D("V8E2_LAM", -1, lambda: beliefs("class"), lo=.1, hi=.9)
D("SC_SIGMA", +1, lambda: beliefs("resid"), on=SC2)
D("V8E2_SIGMA", +1, lambda: beliefs("resid"))
D("SC_SCALE", +1, lambda: beliefs("own"), on=SC2)
D("V8E2_S", +1, lambda: beliefs("own"))


def resid(read):
    R = np.corrcoef(W.sc_residual(world()).T)
    return {"all": float(R[0, 2]), "near": float(R[0, 1] - R[0, 2])}[read]


D("SC_PHI", +1, lambda: resid("all"), on=SC2)
D("V8E2_PHI", +1, lambda: resid("all"), lo=.1, hi=.6)
D("SC_PSI", +1, lambda: resid("near"), on=SC2, lo=.05, hi=.5)
D("V8E2_PSI", +1, lambda: resid("near"), lo=.05, hi=.7)


def resid_kept():
    w = world()
    r0 = w.sc_resid.copy()
    W.weekly_beliefs(w)
    return corr(r0, w.sc_resid)


D("SC_RESID_TAU", +1, resid_kept, on=SC2, lo=2.0, hi=40.0)
D("V8E2_TAU", +1, resid_kept, lo=2.0, hi=40.0)
D("VALUE_SD_G", +1, lambda: float(fresh().beta.mean(1).std()))
D("VALUE_SD_D", +1, lambda: float(fresh().beta.std(1).mean()))


def value_step(read, field=None, w=None):
    w = world() if w is None else w
    r = np.random.default_rng(6)
    if field == "beta":
        w.beta = r.standard_normal(w.beta.shape)
    if field == "own":
        w.v8_u = w.v8_sdu * r.standard_normal(N)
    v0 = w.value.copy()
    P = w.tsup + (w.v8_u if hasattr(w, "v8_u") else 0)
    cl = np.bincount(w.cls, P)[w.cls] / np.bincount(w.cls)[w.cls]
    b, i0, u0 = w.beta[:, 0].copy(), getattr(w, "v8_I", w.value).copy(), getattr(w, "v8_u", w.pi).copy()
    W.value_update(w)
    dv = (w.value - v0)[:, 0]
    return {"beta": lambda: slope(b, dv), "P": lambda: slope(P, dv), "class": lambda: slope(cl, dv), "own": lambda: slope(P - cl, dv),
            "I": lambda: corr(i0, w.v8_I), "u": lambda: corr(u0, w.v8_u)}[read]()


V2 = {**OLD_VALUE, "V8E": 1}
V3 = {"V8E4": 0, "V8E5": 0, "V8F": 0}
D("RHO_VALUE", +1, lambda: value_step("beta", "beta"), on=OLD_VALUE)
D("V8E_WB", +1, lambda: value_step("beta", "beta"), on=V2)
D("V8E_WP", +1, lambda: value_step("P"), on=V2)
D("V8E_PHI_I", +1, lambda: value_step("I"), on=V2, lo=.3, hi=.95)
D("V8E_PHI_U", +1, lambda: value_step("u"), lo=.3, hi=.98)
D("V8E_ICC", -1, lambda: float(fresh().v8_sdu), lo=.1, hi=.5)
D("V8E2_WB", +1, lambda: value_step("beta", "beta"), on=V3)
D("V8E2_WPC", +1, lambda: value_step("class"), on=V3)
D("V8E2_WPU", +1, lambda: value_step("own", "own"), on=V3)
D("V8E2_PHI_I", +1, lambda: value_step("I"), on=V3, lo=.3, hi=.95)


def blow_left():
    w = world()
    w.ext_out[:] = 1.0
    W.school_day(w)
    return float(w.ext_out[:, 5].mean())


D("EXT_RETAIN", +1, blow_left, on={**OLD_VALUE, "EXT_TRANSIENT": 1})


def interest(part):
    """How far the current rule's value follows one of its parts, each part drawn at random."""
    w = world()
    r = np.random.default_rng(7)
    sv = r.standard_normal(w.beta.shape)
    w.f_bach = r.standard_normal(w.beta.shape)
    w.f_bbar = r.standard_normal(w.beta.shape)
    w.beta = w.f_bach + sv
    w.f_C = r.standard_normal(N)
    w.v8_u = r.standard_normal(N)
    P = w.tsup + w.v8_u
    own = P - np.bincount(w.cls, P)[w.cls] / np.bincount(w.cls)[w.cls]
    x = {"steady": w.f_e[:, 0], "long": w.f_bbar[:, 0], "class": w.f_C, "recent": sv[:, 0], "own": own, "results": w.f_bach[:, 0]}
    v = W.v8f_value(w)[:, 0]
    X = np.column_stack([np.ones(N)] + [(a - a.mean()) / a.std() for a in x.values()])
    return float(np.linalg.lstsq(X, v, rcond=None)[0][1 + list(x).index(part)])


D("V8F_HS", +1, lambda: interest("steady"), lo=.2, hi=.6)
D("V8F_WT", +1, lambda: interest("long"), lo=.2, hi=.9)
D("V8F_WC", +1, lambda: interest("class"), lo=.1, hi=.5)
D("V8F_CS", +1, lambda: interest("recent"), lo=.1, hi=.4)
D("V8F_CP", +1, lambda: interest("own"), lo=.1, hi=.4)
D("V8F_CA", +1, lambda: interest("results"), lo=.1, hi=.4)


def f_step(read):
    w = world()
    S0, b0 = w.f_S.copy(), w.f_bbar.copy()
    w.beta = w.beta + 1.0
    if hasattr(w, "f_slow"):
        s0 = w.f_slow.copy()
        w.f_bach = w.f_bach + 1.0
    W.value_update(w)
    return {"S": lambda: corr(S0, w.f_S), "bbar": lambda: float((w.f_bbar - b0).mean()),
            "slow": lambda: float((w.f_slow - s0).mean())}[read]()


D("V8F_PHI_S", +1, lambda: f_step("S"), lo=.3, hi=.95)
D("V8F_H", -1, lambda: f_step("bbar"))
D("V8F_HA", -1, lambda: f_step("slow"), on={"V8F_AF": 2})


def older():
    w = world()
    w.cycle = 1
    return w


D("V8F_CA95 V8F_CA_K", +1, lambda: W.v8f_ca(older()), on={"V8F_AF": 1, "V8F_CA_MAX": .6, "V8F_HS": .2})
D("V8F_CA_MAX", +1, lambda: W.v8f_ca(older()), on={"V8F_AF": 1, "V8F_CA95": .5}, lo=.1, hi=.3)
D("V8F_SIG_NU", -1, lambda: float(W.v8e2_sigma(older())), on={"V8F_AF": 4})
D("VU_MU", +1, lambda: float(W.value_units(world(), ALL, 0).mean()), lo=-.6, hi=-.2)
D("VU_SD", +1, lambda: float(W.value_units(world(), ALL, 0).std()))


def effort_on(x, on_beta=False):
    w = world()
    s = np.random.default_rng(8).standard_normal(N)
    getattr(w, x)[:, 0] = s
    return slope(s, W.effort(w, ALL, 0))


D("V8F_AV", +1, lambda: effort_on("value"))
D("V8E4_AV", +1, lambda: effort_on("value"), on={"V8E5": 0, "V8F": 0})
D("V8E2_AS", +1, lambda: effort_on("beta"), on=V3)
D("V8E2_AV", +1, lambda: effort_on("value"), on=V3, lo=.1, hi=.6)


def test_on(x, big=4.0):
    def score(w):
        s = np.random.default_rng(9).standard_normal(N)
        if x == "f_m":
            w.f_m = s
        else:
            getattr(w, x)[:, 0] = s
        return s
    return test_gap(score)


D("V8F_BV", +1, lambda: test_on("value"), on={"ZETA": 3.0}, lo=0.0, hi=1.5)
D("V8F_BI", +1, lambda: test_on("f_m"), on={"ZETA": 3.0}, lo=0.0, hi=1.5)
D("V8E2_BV", +1, lambda: test_on("value"), on={**V3, "ZETA": 3.0}, lo=0.0, hi=1.5)
D("V8E4_ES", +1, lambda: test_on("beta"), lo=0.0, hi=1.5)


def confident_judgement():
    w = world()
    s = np.random.default_rng(8).standard_normal(N)
    w.beta[:, 0] = s
    return slope(s, W.v8e2_expectancy(w, ALL, 0, full(.5)))


D("V8E2_KB", +1, confident_judgement, on=V3, lo=0.0, hi=.5)

# ------------------------------------------------------------------------------------------------ goals

D("GOAL_DOMAIN_SD", +1, lambda: float(fresh().goal_trait.std(1).mean()))


def goal_week(read):
    w = world()
    r = np.random.default_rng(10)
    acc = np.clip(.6 + .15 * r.standard_normal((N, W.N_DOMAINS)), .05, .95)
    w.week_n[:], w.week_correct = 100.0, 100 * acc
    w.goal_state = r.standard_normal(w.goal_state.shape) * .5
    if read == "climate":
        w.goal_trait[:] = 0
        w.goal_state[:] = 0
        w.climate[:] = 2.0
    g0 = w.goal_state.copy()
    W.weekly_beliefs(w)
    low = acc[:, 0] < np.quantile(acc[:, 0], .3)
    g = w.goal_state
    if read == "wa":
        wa = (w.goal_trait + g)[:, :, W.WA]
        return float(np.mean([wa[w.cls == c].std(0).mean() for c in np.unique(w.cls)]))
    return {"fail": float((g - g0)[low, 0, W.PAV].mean() - (g - g0)[low, 0, W.MAP].mean()), "decay": float(np.abs(g[:, 4:, W.PAP]).mean()),
            "climate": float(g[:, 0, W.MAP].mean())}[read]


D("GOAL_FAIL", +1, lambda: goal_week("fail"))
D("GOAL_DECAY", -1, lambda: goal_week("decay"), lo=.05, hi=.6)
D("GOAL_CLIMATE", +1, lambda: goal_week("climate"))
D("WA_SPREAD", -1, lambda: goal_week("wa"), lo=.05, hi=.5)
D("GOAL_SHOCK", +1, lambda: float(W.goal_shock(world()).std()), lo=.1, hi=.5)
D("GOAL_SHOCK_SHARE", +1, lambda: (lambda g: corr(g[:, 0, 0], g[:, 1, 0]))(W.goal_shock(world())), on={"GOAL_SHOCK": .3}, lo=.1, hi=.9)


def effort_goal():
    w = world()
    s = goal(w, W.MAP)
    return slope(s, W.effort(w, ALL, 0))


D("GOAL_SCALE GOAL_SCALE_GB", +1, effort_goal)
D("GOAL_SCALE_HSG", +1, lambda: ask_goal(W.MAP), lo=.2, hi=6.0)


def quit_by(field, g=None, col=None, on_run=1.0):
    w = world()
    w.err_run[:] = on_run
    if g is not None:
        s = goal(w, g)
    else:
        s = np.random.default_rng(11).standard_normal(N)
        x = getattr(w, field)
        if x.ndim == 2:
            x[:, 0] = s
        elif field == "errclim":
            w.errclim = np.arange(len(x)) - 2.0
            s = w.errclim[w.cls]
        else:
            setattr(w, field, s)
    return slope(s, W.quit_chance(w, ALL, 0, slot=0))


def quits(slot=0, run=1.0, attr=None):
    w = world()
    w.err_run[:] = run
    if attr is not None:
        w.last_attr[:] = attr
    return float(W.quit_chance(w, ALL, 0, slot=slot).mean())


D("GOAL_SCALE_Q", -1, lambda: quit_by(None, W.MAP))
D("Q_MAP", -1, lambda: quit_by(None, W.MAP))
D("Q0", +1, quits)
D("Q_RUN", +1, quits)
D("Q_AB", +1, lambda: quits(attr=1))
D("Q_PI", -1, lambda: quit_by("pi"))
D("Q_CLIM", -1, lambda: quit_by("errclim"))
D("QC_GAMMA", +1, lambda: quits(slot=30))
D("QC_KSTEP", +1, lambda: quits(run=2.0))
D("QC_T0", -1, lambda: quits(slot=30))
D("V8E5_QV", -1, lambda: quit_by("value"))
D("V8E5_QS", -1, lambda: quit_by("beta"))
D("V8E2_QUIT", -1, lambda: quit_by("value"), on={"V8E5": 0, "V8F": 0})
D("QUIT_SUCC", +1, lambda: float(W.success_stops(world(), ALL).mean()), lo=.05, hi=.4)


def difficult_identity():
    w = world()
    s = np.random.default_rng(12).standard_normal(N)
    w.ident[:, 0] = s
    w.yesterday_acc[:, 0] = np.where(ALL % 2 == 0, .2, .9)
    t = W.effort(w, ALL, 0)
    e = ALL % 2 == 0
    return slope(s[e], t[e]) - slope(s[~e], t[~e])


D("IDC", +1, difficult_identity)

# ------------------------------------------------------------------------------------------------ skipping, gaming, copying

def day(read, g=None, field=None, prep=None):
    """One school day late enough for optional practice to be recorded, repeated on copies of it."""
    w = world()
    w.day = W.SUMMER_AT
    w.decay_cal = W.calendar(w.day)
    s = None
    if g is not None:
        s = goal(w, g)
    if field:
        s = np.where(ALL % 2 == 0, 1.5, -1.5) + .1 * np.random.default_rng(13).standard_normal(N)
        x = getattr(w, field)
        if x.ndim == 2:
            x[:] = s[:, None]
        else:
            setattr(w, field, s)
    if prep:
        prep(w)
    for _ in range(3):
        W.school_day(w)
    x = {"skip": lambda: w.skipped[:, :4].sum(1) / w.assigned[:, :4].sum(1), "extra": lambda: w.opt_n[:, :4].sum(1),
         "wild": lambda: w.rapid_n, "parent": lambda: w.par_sup + w.par_int}[read]()
    if s is None:
        return float(x.mean())
    top = s >= np.median(s)
    return float(x[top].mean() - x[~top].mean())


SKIPPY = {"SKIP_BASE": -2.0, "GOAL_SCALE": 1.0}
D("SKIP_BASE", +1, lambda: day("skip"), lo=-4.0, hi=-1.0)
D("SKIP_WA", +1, lambda: day("skip", W.WA), on=SKIPPY)
D("SKIP_PAV", +1, lambda: day("skip", W.PAV), on=SKIPPY, lo=.1, hi=1.5)
D("SKIP_MAP", -1, lambda: day("skip", W.MAP), on=SKIPPY)
D("SKIP_K", -1, lambda: day("skip", field="pi"), on=SKIPPY)
D("V8E2_SKIP", -1, lambda: day("skip", field="value"), on={"SKIP_BASE": -2.0, "V8F": 0, "SKIP_FORM": 0}, lo=0.0, hi=1.5)
D("BEL_SKIP", -1, lambda: day("skip", field="app_trait"), on={"SKIP_BASE": -1.0, "AFF_MEAN": 4.0, "SKIP_FORM": 0}, lo=0.0, hi=5.0)
OPT = {"V8F": 0}
D("V8E5_OV", +1, lambda: day("extra", field="value"), on=OPT, lo=0.0, hi=1.0)
D("V8E5_OS", +1, lambda: day("extra", field="beta"), on=OPT, lo=0.0, hi=1.0)
D("V8E2_OPT", +1, lambda: day("extra", field="value"), on={"V8E5": 0, "V8F": 0}, lo=0.0, hi=1.0)
D("V8E5_CPI", +1, lambda: day("extra", field="pi"), lo=.1, hi=1.0)
D("V8E5_R0", +1, lambda: day("extra"), on={"V8E5_CPI": .3}, lo=.2, hi=2.0)
D("RG0", +1, lambda: day("wild"))
D("RG_K", +1, lambda: day("wild", prep=lambda w: hard(w)), lo=1.0, hi=8.0)
D("PARENT_HELP", +1, lambda: day("parent"), lo=.2, hi=.9)


def board(read):
    def prep(w):
        w.board = True
        w.hide[:] = 1.0
        if read == "cost":
            w.yesterday_acc = np.where(ALL % 5 == 0, .95, .5)[:, None] * np.ones((1, W.N_DOMAINS))
    if read == "cost":
        return day("extra", prep=prep)
    return day("extra", W.PAP, prep=prep)


D("VIS_COST", -1, lambda: board("cost"), lo=0.0, hi=4.0)
D("VIS_PAP GOAL_SCALE_VIS", +1, lambda: board("pap"), on={"GOAL_SCALE": 2.0}, lo=.2, hi=2.0)
GAMEY = {"GAME_BASE": -2.5, "GOAL_SCALE": 1.0, "GAME_BURST": 1.5}
D("GAME_BASE", +1, lambda: behaviour(1), lo=-5.0, hi=-2.0)
D("GAME_BURST", +1, lambda: (lambda w: (behaviour(1, w, n=1), float(w.gaming[:, 0][w.gaming[:, 0] > 0].sum()))[1])(world()),
  on={"GAME_BASE": -1.0}, lo=2.0, hi=12.0)


def games_by(field):
    w = world()
    s = np.random.default_rng(14).standard_normal(N)
    if field == "level":
        w.theta[:, :8] = w.theta[:, :8].mean() * np.exp(.5 * s)[:, None]
    else:
        getattr(w, field)[:, 0] = s
    return behaviour(1, w, by=s, n=20)


D("GAME_VALUE", -1, lambda: games_by("value"), on=GAMEY)
D("GAME_PRIOR", -1, lambda: games_by("level"), on=GAMEY)


def after_bad_day():
    w = world()
    w.yesterday_acc[:] = .1
    return behaviour(1, w)


D("GAME_FRUST", +1, after_bad_day, on=GAMEY, lo=.5, hi=3.0)
D("GAME_HARD", +1, lambda: behaviour(1, hard()), on=GAMEY, lo=0.0, hi=2.0)
D("GAME_DISP_SD", +1, lambda: float(fresh().game_disp.std()))
D("HARV_DISP_SD", +1, lambda: float(fresh().harv_disp.std()))
D("CARELESS", +1, lambda: behaviour(2, able()), lo=.02, hi=.3)
D("CARELESS_PAP", +1, lambda: goal_behaviour(2, W.PAP, able()), on={"CARELESS": .2, "GOAL_SCALE": 1.0}, lo=0.0, hi=.7)
FISH = {"HARV_BASE": -2.0, "GOAL_SCALE": 1.0}
D("HARV_BASE", +1, lambda: behaviour(3), lo=-5.0, hi=-1.0)
D("HARV_WA", +1, lambda: goal_behaviour(3, W.WA), on=FISH, lo=0.0, hi=1.0)
D("HARV_PAP", +1, lambda: goal_behaviour(3, W.PAP), on=FISH, lo=0.0, hi=1.0)
D("HARV_MAP", -1, lambda: goal_behaviour(3, W.MAP), on=FISH, lo=0.0, hi=1.0)
D("PROT_BASE", +1, lambda: behaviour(4), lo=-6.0, hi=-2.0)
D("PROT_K", -1, lambda: (lambda w: behaviour(4, w, by=W.bel_logit(w)[:, 0], n=20))(world()), on={"PROT_BASE": -2.0}, lo=0.0, hi=1.5)
COPYING = {"COPY": 1}
D("COPY_BASE", +1, lambda: float(W.copy_chance(0.0)))
D("COPY_DISP_SD", +1, lambda: float(W.copy_chance(1.0) - W.copy_chance(-1.0)))
D("COPY_HS", +1, lambda: float(W.copy_chance(0.0)), on={"COPY_SCHOOL": 1})
D("COPY_QUIZ", +1, lambda: float(W.copy_chance(0.0, "quiz")))
D("COPY_EXAM", +1, lambda: float(W.copy_chance(0.0, "exam")))
D("COPY_RIGHT", +1, lambda: float(np.mean(W.copy_draws(world(), ALL, items=8)[1])), on=COPYING, lo=.3, hi=.9)


def copied_gain():
    w = mid()
    th0 = w.theta.copy()
    W.attempt(w, ALL, 0, full(0), full(-1), cued=np.ones(N, bool))
    c = w.log["behav"][-1] == 5
    return float((w.theta - th0)[c, 0].sum())


D("LOW_STOP", +1, lambda: float((W.low_stakes_effort(world()) > 0).mean()), lo=.05, hi=.6)
D("LOW_EASE", +1, lambda: float(W.low_stakes_effort(world()).mean()), on={"LOW_STOP": 0.0}, lo=.1, hi=1.0)
D("COPY_LEARN", +1, copied_gain, on={"COPY": 1, "COPY_BASE": 2.0}, lo=.1, hi=.6)

# ------------------------------------------------------------------------------------------------ explaining results

def causes(cat, y=False, conf=.5, p=.5, by=None):
    w = world()
    w.style[:] = 0
    if by == "mindset":
        w.mindset = np.where(ALL % 2 == 0, 2.0, -2.0)
    if by == "errclim":
        w.errclim = np.where(np.arange(len(w.errclim)) % 2 == 0, 2.0, -2.0)
    c = np.stack([W.attribute(w, ALL, 0, full(y).astype(bool), full(conf), full(p)) for _ in range(40)]) == cat
    if by is None:
        return float(c.mean())
    s = (w.mindset if by == "mindset" else w.errclim[w.cls]) > 0
    return float(c[:, s].mean() - c[:, ~s].mean())


D("AB0", +1, lambda: causes(0))
D("EF0", +1, lambda: causes(1), lo=-.5, hi=1.0)
D("EX0", +1, lambda: causes(2))
D("SSB", +1, lambda: causes(0, True) + causes(2, False))
D("AB_SUCC", +1, lambda: causes(0, True) - causes(0, False))
D("MS_W", +1, lambda: causes(1, by="mindset"))
D("STAB_W", +1, lambda: causes(0, True, conf=.95))
D("TASK_W", +1, lambda: causes(2, p=.05))
D("CLIM_W", +1, lambda: causes(1, by="errclim"))
D("STYLE_GEN", +1, lambda: float(fresh().style.mean(1).std()), lo=.1, hi=1.5)
D("STYLE_DOM", +1, lambda: float(fresh().style.std(1).mean()))


def after_failure(field, col=0, sub=None):
    w = world()
    a0 = getattr(w, field).copy()
    for _ in range(6):
        W.attribute(w, ALL, 0, np.zeros(N, bool), full(.5), full(.5))
    d = getattr(w, field) - a0
    return float((d[:, 0] if sub is None else d[:, 0, sub]).mean())


D("AB_BETA", -1, lambda: after_failure("beta"))
D("AB_PAV", +1, lambda: after_failure("goal_state", sub=W.PAV))
D("EXT_VAL", -1, lambda: after_failure("value"), on=OLD_VALUE)
D("HELP_TAU", +1, lambda: after_failure("helpless"))
D("EFF_TAU", -1, lambda: after_failure("helpless"))
D("HELP_DECAY", +1, lambda: (lambda w: (w.helpless.__setitem__(slice(None), 1.0), W.end_of_day(w), float(w.helpless.mean()))[2])(world()),
  lo=.3, hi=.9)

# ------------------------------------------------------------------------------------------------ help

D("HELP_PROP ASK_DT", +1, asks)
D("HELP_MAP", +1, lambda: ask_goal(W.MAP), on={"GOAL_SCALE": 1.0})
D("HELP_PAV", -1, lambda: ask_goal(W.PAV), on={"GOAL_SCALE": 1.0})
D("HELP_DISP_SD", +1, lambda: float(np.log(W.help_disp(world(), ALL, full(.05))).std()), lo=.3, hi=1.5)
D("PEER_SHARE", +1, lambda: asks(code=2))
HINTED = {"support": full(W.HINT)}
D("HINT_GEN", +1, lambda: gained(mid(), **HINTED), lo=.3, hi=1.0)
D("HINT_BOOST", +1, lambda: right(hard(mid(), 3), **HINTED))
D("HINT_REMOVES", +1, lambda: (lambda w: float(np.mean([W.attempt(w, ALL, 0, full(-1), full(1), help_ok=False, learn=False, **HINTED)
                                                       for _ in range(20)])))(level(world(), .3)), lo=0, hi=4)
GIVEN = {"support": full(W.ANSWER_AI)}
D("ANSWER_AI_P", +1, lambda: right(**GIVEN), lo=.4, hi=.9)
D("ANSWER_P_AI", +1, lambda: right(**GIVEN), lo=.4, hi=.9)


def parents_answer():
    w = world()
    w.ans_parent = np.ones(N, bool)
    return float(W.attempt(w, ALL, 0, full(0), full(-1), help_ok=False, learn=False, **GIVEN).mean())


D("ANSWER_P_PARENT", +1, parents_answer, lo=.2, hi=.9)


def friends_answer():
    w = level(world(), .3)
    w.delta_item += 6
    w.item_trap[:] = False
    ys = []
    for _ in range(8):
        y = W.attempt(w, ALL, 0, full(0), full(-1), cued=np.ones(N, bool), learn=False)
        ys.append(y[(w.log["ask"][-1] == 2) & (w.log["behav"][-1] == 0)])
    return float(np.concatenate(ys).mean())


D("ANSWER_P_FRIEND", +1, friends_answer, on={"HELP_PROP": 5.0, "PEER_SHARE": 1.0}, lo=.2, hi=.9)


def helper_level():
    w = level(world(), .4)
    s = np.random.default_rng(15).random(N)
    w.theta[:, 0] *= .3 + 1.4 * s
    w.delta_item += 6
    for _ in range(6):
        W.attempt(w, ALL, 0, full(0), full(-1), cued=np.ones(N, bool), learn=False)
    return corr(s, w.help_given[:, 0])


D("HELP_SEL", +1, helper_level, on={"HELP_PROP": 5.0, "PEER_SHARE": 1.0}, lo=0.0, hi=8.0)


def outside(read):
    w = world()
    out = W.who_knows(w, ALL, full(0), np.ones(N, bool), w.limit())
    lvl = (w.theta / w.limit()).mean(1)
    m = np.bincount(w.cls, lvl)[w.cls] / np.bincount(w.cls)[w.cls]
    return float((out >= 0).mean()) if read == "n" else float((lvl - m)[out[out >= 0]].mean())


D("WHO_KNOWS", +1, lambda: outside("n"), lo=.1, hi=.6)
D("WHO_REP", +1, lambda: outside("z"), on={"WHO_KNOWS": 1.0}, lo=0.0, hi=3.0)


def explainers(by=None):
    w = world()
    s = goal(w, W.MAP if by is None else by)
    e = np.mean([W._explain_draw(w, ALL, 0, np.ones(N, bool), W.goals(w, ALL, 0), W.EXPLAIN_GOAL_SCALE) for _ in range(30)], 0)
    return e, s


D("EXPLAIN_RATE", +1, lambda: float(explainers()[0].mean()), on={"EXPLAIN_PROB": 1}, lo=.2, hi=.8)
D("EXPLAIN_PAP_W", -1, lambda: slope(*explainers(W.PAP)[::-1]), on={"EXPLAIN_PROB": 1})
D("EXPLAIN_GOAL_SCALE", +1, lambda: slope(*explainers()[::-1]), lo=.2, hi=.9)

# ------------------------------------------------------------------------------------------------ classmates, belonging

D("N_FRIENDS", +1, lambda: float((fresh().friends >= 0).sum(1).mean()))
D("SOC_SD", +1, lambda: float((fresh().friends >= 0).sum(1).std()), lo=0.0, hi=1.0)
D("TEACHER_KNOWS", +1, lambda: float(fresh().teacher_knows.mean()))
D("APP_MEAN AFF_MEAN", +1, lambda: float(W.belonging(fresh()).mean()))
D("APP_SD", +1, lambda: float(fresh().app_trait.std()))
D("AFF_SD", +1, lambda: float(fresh().afford.std()), lo=.3, hi=2.0)


def revised(c, own, y, reasons=False):
    w = level(world(), own)
    it = 0
    out = W.revise(w, ALL, it, full(y).astype(bool), full(.5), full(not y).astype(bool), full(c))
    return float((out != y).mean())


D("SWITCH_K", +1, lambda: revised(.95, .2, False) - revised(.05, .2, False))
D("ARG", -1, lambda: revised(.9, .8, True))
D("MIS_ARG", +1, lambda: (lambda w: float(W.reason(w, ALL, int(np.flatnonzero(w.item_trap)[0]), np.zeros(N, bool)).mean()))(world()))


def both_wrong():
    w = level(world(), .6)
    a, b = ALL[::2][:62], ALL[1::2][:62]
    na, _ = W.discuss_pairs(w, a, b, 0, np.zeros(N, bool), full(.5))
    return float(na.mean())


D("CO_CONSTRUCT", +1, both_wrong, lo=.1, hi=.9)


def trap(w):
    return int(np.flatnonzero(w.item_trap)[0])


def gave_in():
    w = world()
    it = trap(w)
    k = it // W.ITEMS_PER_COMP
    p0 = w.prim.copy()
    W._discussion_learning(w, ALL, k, it, np.ones(N, bool), np.zeros(N, bool))
    return float((w.prim - p0).sum())


D("MIS_PASS", +1, gave_in)
D("MIS_PASS_DISC", +1, gave_in, lo=.05, hi=.4)


def belong(read):
    w = world()
    r = np.random.default_rng(16)
    z = r.standard_normal((N, W.N_DOMAINS))
    w.tsup = r.standard_normal(N)
    w.ae = r.standard_normal(N)
    w.app_state[:] = 0
    w.stereo[:, 0] = ALL % 2 == 0
    ts, i0, t0, ae0 = w.tsup.copy(), w.ident.copy(), w.tsup.copy(), w.ae.copy()
    nf = (w.friends >= 0).sum(1)
    W.weekly_belonging(w, z)
    a = w.app_state[:, 0]
    X = np.column_stack([np.ones(N), ts, nf, z[:, 0], w.stereo[:, 0] * np.maximum(0, -z[:, 0])])
    c = np.linalg.lstsq(X, a, rcond=None)[0]
    return {"teach": c[1], "peer": c[2], "rec": c[3], "stereo": c[4], "move": float(np.abs(a).mean()),
            "ident": float(np.abs(w.ident - i0).mean()), "idrec": slope(z[:, 0], (w.ident - i0)[:, 0]),
            "ts": float(np.abs(w.tsup - t0).mean()), "tsae": slope(ae0, w.tsup)}[read]


D("RHO_APP", +1, lambda: belong("move"))
D("BS_TEACH", +1, lambda: belong("teach"))
D("BS_PEER", +1, lambda: belong("peer"))
D("BS_REC", +1, lambda: belong("rec"))
D("BS_STEREO", -1, lambda: belong("stereo"))
D("RHO_ID", +1, lambda: belong("ident"))
D("ID_REC", +1, lambda: belong("idrec"))
D("RHO_TS", +1, lambda: belong("ts"))
D("TS_AE", +1, lambda: belong("tsae"))


def speaks_up(field, g=None):
    w = world()
    s = np.random.default_rng(17).standard_normal(N)
    if g is not None:
        w.goal_trait[:, :, g] = s[:, None]
        w.goal_state[:] = 0
    elif getattr(w, field).ndim == 2:
        getattr(w, field)[:] = s[:, None]
    else:
        setattr(w, field, s.copy())
    W.weekly_belonging(w, np.zeros((N, W.N_DOMAINS)))
    return slope(s, w.ae)


D("AE_GOAL_SCALE", +1, lambda: speaks_up(None, W.MAP))
D("AE_MAP_W", +1, lambda: speaks_up(None, W.MAP), on={"AE_SRC": 1})
D("AE_PAP_W", +1, lambda: speaks_up(None, W.PAP), on={"AE_PAP": 1})
D("AE_INT_W AE_INT_SCALE", +1, lambda: speaks_up("value"), on={"AE_INT": 1})
D("AE_EFF_W AE_EFF_SCALE AE_SD_REF", +1, lambda: speaks_up("beta"), on={"AE_EFF": 1})
D("AE_AUT_W AE_AUT_SCALE", +1, lambda: speaks_up("tsup"), on={"AE_AUT": 1})

# ------------------------------------------------------------------------------------------------ wrong ideas

D("MIS_PREV", +1, lambda: float((fresh().prim[:, :, 0] > 0).mean()))
D("CUE_EVERY", +1, lambda: float(fresh().sc[:, :, 1].mean()), lo=.4, hi=.9)


def wrong_wins(prim=.8, share=.4):
    w = world()
    w.prim[:] = prim
    it = trap(w)
    k = it // W.ITEMS_PER_COMP
    w.sc[:] = 1.0
    return float(W.fires(w, ALL, full(k), full(it), full(share)).mean())


D("MIS_K", +1, wrong_wins, lo=1.0, hi=8.0)
RISE = {"MIS_RISE": 1}
D("MIS_RISE_R0", +1, lambda: wrong_wins(share=.02), on=RISE, lo=.1, hi=.9)
D("MIS_RISE_AT", -1, lambda: wrong_wins(share=.15), on=RISE, lo=.1, hi=.9)


def feeds():
    w = world()
    w.prim[:] = .5
    w.day = 45
    W.lessons(w)
    return float(w.prim[:, :, 0].mean())


D("MIS_GROW", +1, feeds)


def corrected(read, times=1, share=.5):
    w = level(world(), share)
    w.prim[:] = .6
    w.prim_peak[:] = .8
    it = trap(w)
    k = it // W.ITEMS_PER_COMP
    c = w.item_ctx[it]
    sc0 = w.sc.copy()
    for _ in range(times):
        W.correct_error(w, ALL, full(k), full(it), full(.8), w.limit())
    j = w.prim_of[k]
    return {"wrong": float(w.prim[:, j, c].mean()), "right": float((w.sc - sc0)[:, k, c].mean()),
            "other": float((w.sc - sc0)[:, k, 1 - c].mean())}[read]


D("MIS_CORRECT", -1, lambda: corrected("wrong"))
D("MIS_FLOOR", +1, lambda: corrected("wrong", 80, .95))
D("SC_ERR", +1, lambda: corrected("right"))
D("SC_MAX", +1, lambda: corrected("right", 60))
D("SPILL", +1, lambda: corrected("other"))


def taught(read):
    w = level(world(), .5)
    w.prim[:] = .6
    w.prim_peak[:] = .8
    w.teacher_knows[:] = True
    w.day = 300
    W.weekly_teaching(w, w.limit())
    return float(w.prim.mean()) if read == "wrong" else float(w.sc.mean())


D("REFUTE REFUTE_TEACH", -1, lambda: taught("wrong"))
D("SC_REF", +1, lambda: taught("right"))


def argued():
    w = level(world(), .5)
    w.prim[:] = .6
    it = trap(w)
    W._discussion_learning(w, ALL, it // W.ITEMS_PER_COMP, it, np.zeros(N, bool), np.ones(N, bool))
    return float(w.prim.mean())


D("REFUTE_DISC", -1, argued)


def refuted(read):
    w = world()
    w.prim[:] = .6
    k = w.mis_comps[0]
    W.refutation_lesson(w, ALL, k)
    return float(w.sc[:, k].mean()) if read == "right" else float(w.prim.mean())


D("RF_SC", +1, lambda: refuted("right"))
D("RF_PRIM", -1, lambda: refuted("wrong"))
D("FRAG_H", +1, lambda: float(W.frag_share(np.array(.3))), lo=.1, hi=.6)

# ------------------------------------------------------------------------------------------------ age and past conditions

def cond(read):
    w = world()
    w.cond, w.cond_hist = 1.0, 0.0
    if read == "today":
        return float(W._cond_eff(w))
    W.school_day(w)
    return float(w.cond_hist)


D("CARRY_KAPPA", -1, lambda: cond("today"), lo=.2, hi=.8)
D("CARRY_TAU", -1, lambda: cond("hist"), on={"CARRY_KAPPA": .5})
D("COND_LEVEL", +1, lambda: (lambda w: float(W.rate(w).mean() + w.capacity().mean()))(fresh()), lo=-.5, hi=.5)


def teen(years=0, **kw):
    w = world()
    W.start_adolescence(w, 3)
    w.cycle = years
    return w


def new_stage():
    w = teen()
    w.theta[:, :32] *= np.exp(.5 * np.random.default_rng(18).standard_normal(N))[:, None]
    W.new_cycle(w)
    return float(np.log(w.theta / w.theta_start).std())


D("CARRY", +1, new_stage)
D("ONSET_MEAN", -1, lambda: float(W.puberty(teen(2)).mean()))
D("ONSET_SD", +1, lambda: float(teen().onset.std()))


def puberty_step():
    w = teen(1)
    w.onset[:] = 11.0
    a = W.puberty(w).mean()
    w.day = 180
    return float(W.puberty(w).mean() - a)


D("P_WIDTH", -1, puberty_step)
D("RESIST_SLOPE", -1, lambda: float(W.peer_weight(teen(4)).mean()))
TEEN = {"V8_ADOL": 1}


def teen_week(read, years=2, offer=None, standing=0.0):
    w = teen(years)
    if offer is not None:
        w.aut_offer[:] = offer
    v0, g0 = w.value.copy(), w.goal_state.copy()
    w.f_vbase = w.value.copy()
    r = np.random.default_rng(19)
    if read == "warm":
        w.tsup[:] = 1.0
    if read == "friends":
        return (lambda s0: (W.weekly_adolescence(w, np.zeros((N, 6))), s0 - float(w.value[:, 0].std()))[1])(float(w.value[:, 0].std()))
    W.weekly_adolescence(w, np.full((N, 6), standing))
    return {"value": float((w.value - v0)[:, :4].mean()), "goal": float((w.goal_state - g0)[:, :4, W.MAP].mean()),
            "warm": float((w.value - v0)[:, :4].mean())}[read]


D("AUT_NEED0", -1, lambda: teen_week("value"), on=TEEN, lo=0.0, hi=1.0)
D("AUT_P", -1, lambda: teen_week("value"), on=TEEN)
D("AUT_ELEM", +1, lambda: teen_week("value"), on=TEEN)
D("FIT_V", -1, lambda: teen_week("value", offer=-.5), on=TEEN)
D("FIT_G", -1, lambda: teen_week("goal", offer=-.5), on=TEEN)
D("TV_W", +1, lambda: teen_week("warm"), on=TEEN)
D("LOW_W", +1, lambda: teen_week("warm", standing=-1.0), on=TEEN)
D("FRIEND_V", +1, lambda: teen_week("friends", offer=2.0), on={"V8_ADOL": 1, "TV_W": 0.0})


def self_view(years):
    w = teen(years)
    r = np.random.default_rng(20)
    w.week_n[:], w.week_correct = 100.0, 60 + 10 * r.standard_normal((N, W.N_DOMAINS))
    W.weekly_beliefs(w)
    return float(w.beta[:, 0].mean())


D("OPT0", +1, lambda: self_view(0), on=TEEN)
D("OPT_SLOPE", -1, lambda: self_view(2), on=TEEN)


def middle(read):
    w = teen(2)
    W.to_middle_school(w, 3)
    return {"warm": float(w.tsup.mean()), "say": float(w.aut_offer.mean()), "race": float((w.climate[:, 1] - w.climate[:, 0]).mean())}[read]


D("WARM_DROP", -1, lambda: middle("warm"))
D("AUT_MS", +1, lambda: middle("say"))
D("CLIM_SHIFT", +1, lambda: middle("race"))

# ------------------------------------------------------------------------------------------------ schedule

SESSIONS = {"WD_CLOCK": 0, "R401_CS": 0, "SIT_SCHED": 1}
D("SIT_P_MED", +1, lambda: float(fresh().sit_p.mean()), on=SESSIONS)
D("SIT_P_LSD", +1, lambda: float(fresh().sit_p.std()), on=SESSIONS)
D("SIT_LEN_LSD", +1, lambda: float(np.log(fresh().sit_lam).std()), on=SESSIONS)


def runs():
    w = world()
    r = np.random.default_rng(21)
    a = np.stack([W.sit_mass(w, ALL, np.zeros(N, bool), r.integers(0, 8, N), full(-1))[0] for _ in range(20)])
    return float((a[1:] == a[:-1]).mean())


D("SIT_RUN", +1, runs, on={"SIT_MASS": 1}, lo=1.2, hi=6.0)


def session_times(read):
    w = world()
    n = 600
    lg = {"day": np.repeat(np.arange(6), 100), "learner": np.tile(np.repeat(np.arange(5), 20), 6), "sit": np.tile(np.r_[np.zeros(10), np.ones(10)], 30)}
    s = W.sitting_seconds(w, lg).reshape(-1, 20)
    gap = np.log(np.diff(s[:, :10], axis=1))
    brk = np.log(s[:, 10] - s[:, 9])
    return {"gap": float(gap.std()), "break": float(brk.std())}[read]


D("SIT_GAP_LSD", +1, lambda: session_times("gap"), lo=.3, hi=1.5)
D("SIT_BREAK_LSD", +1, lambda: session_times("break"), lo=.1, hi=.6)


def matched(read):
    w = mid()
    w.delta_item += 3
    it = W.short_item(w, full(0), ALL)
    p = 1 / (1 + np.exp(-(W.ability(w.theta[:, 0]) - w.delta_item[it])))
    return float(p.mean()) if read == "p" else float(np.abs(p - W.PRAC_P).mean())


MATCH = {"PRAC_SEL": 1}
D("PRAC_P", +1, lambda: matched("p"), on=MATCH, lo=.05, hi=.15)
D("PRAC_NOISE", +1, lambda: matched("miss"), on={"PRAC_SEL": 1, "PRAC_P": .05, "PRAC_M": 1}, lo=0.0, hi=3.0)
D("PRAC_M", +1, lambda: matched("miss"), on={"PRAC_SEL": 1, "PRAC_P": .05, "PRAC_NOISE": 0.0}, lo=1, hi=12)
D("CHOOSE_NEWEST", +1, lambda: (lambda w: float((W.choose(w, ALL, 0, composite_share=0.0)[0] == 1).mean()))(world(50)), lo=.3, hi=.9)
D("CHOOSE_COMPOSITE", +1, lambda: (lambda w: (setattr(w, "day", 200), float((W.choose(w, ALL, 0)[1] >= 0).mean()))[1])(world()))
D("SUMMER_DAYS", +1, lambda: W.calendar(W.SUMMER_AT) - W.calendar(W.SUMMER_AT - 1), lo=30, hi=90)
D("WD_SL_BED_SD_S", +1, lambda: float(fresh().wd_bd_off.std()))
D("WD_SL_WAKE_SD_S", +1, lambda: float(fresh().wd_wk.std()))
D("DAYS_PER_COMP", -1, lambda: (lambda w: (setattr(w, "day", 200), float(W.choose(w, ALL, 0, 1.0, 0.0)[0].max()))[1])(world()), lo=30, hi=60)
D("ABSENT_DAYS", +1, lambda: float(fresh().absent.sum()), lo=5, hi=20)

# Directions stated in an entry and not run here, with the reason.
NOT_RUN = {
    "TEST_SD": "a sum of several independent draws; its reading is the draw itself",
    "SIT_LEN_WSD": "drawn inside school_day; its reading is the draw itself",
    "MIS_PASS_HELP": "needs a helper who holds the wrong idea; the shared setting MIS_PASS is run",
    "G9_EV_S": "no reader",
    "AGE_CYCLES": "runs whole school years",
    "N_LEARNERS": "a size, not a direction about learners",
}


# ------------------------------------------------------------------------------------------------ lengths of time

# A definition that gives a length of time says what has happened by then: what is left at that time must agree.
# "most of it has faded" is 1/e left (.37), "half" is .5, "before it starts to slip" is .9.
TIMES = {
    "G9_T1": (.37, lambda t: before_recall(t)),
    "G9_M1_S1": (.37, lambda t: labile([(0, 1)], t)),
    "KC_HALF": (.5, lambda t: float(W.dur_kept(t, t))),
    "FACT_G_S_STUDY": (.9, lambda t: float(W.retrievability(np.array(qmem(S=0.0, study=True, p=0.0, f=W.fact_update_stability)), t))),
    "LAB_S0": (.9, lambda t: float(W.retrievability(np.array(t), t))),
    "MN_HALF": (.5, lambda t: aided(t) / aided(0)),
    "R401_TS": (.37, lambda t: fact_left(3 + t) / fact_left(3)),
}


def before_recall(t):
    """Fresh learning t days after a lesson, at the staying power it has before the lesson adds to it."""
    w = world()
    w.g9_S, w.g9_tev = np.full(w.theta.shape, W.G9_T1), np.zeros(w.theta.shape)
    return float(W._G9_FORMS[W.G9]["ret"](w, ALL, full(0), t).mean())


def times() -> list[str]:
    bad = []
    for i, (want, left) in TIMES.items():
        t = float(getattr(W, i))
        _NOW.update(id=i, default=getattr(W, i), on={"MNEMONIC": 1} if i == "MN_HALF" else {})
        with setting(**_NOW["on"]):
            got = left(t)
        if abs(got - want) > .04:
            bad.append(f"BAD {i}: after {t:.3g} its text says {want} is left; the code leaves {got:.3f}")
    return bad


# ------------------------------------------------------------------------------------------------ conditions

# Settings that change nothing in an ordinary simulated school, for a reason the reader can see in the entry: the thing it
# is about (separate facts, a discussion, a comparison lesson, a combined task not yet reached) is not in this short run.
QUIET = set("""ACT_DAYS R56_POT HALF_MAX STUDY_FRAC FACT_G_S_STUDY FACT_G_STAB FACT_G_STUDY_FRAC FACT_SD R401_T R401_SIGMA R401_RHO
R401_TS R401_IOTA R401_TAU R401_SDF_SMIN R30_LAB_DAYS MEM_C CHUNK_LEVEL CHUNK_COUNT DISC_H0 DISC_K IMPASSE PK0 TAKEOVER PROF_RATE PROF0
RT_CHUNK SPAN_CMP SPAN_INV S_RESP V8F_HA V8F_CA95 GOAL_SCALE_VIS CARELESS_PAP AB_SUCC EXPLAIN_RATE SWITCH_K ARG MIS_ARG CO_CONSTRUCT
MIS_GROW MIS_FLOOR REFUTE_DISC RF_SC RF_PRIM CARRY_KAPPA CARRY_TAU PRAC_P WD_SL_BED_SD_S WD_SL_WAKE_SD_S""".split())
# These four do act in the standard model, seen in a run of 15 school days; this run of 10 is too short to reach them.
QUIET |= {"EXPLAIN_GAIN", "ROLE_GAIN_SOCIAL", "EXPLAIN_GOAL_SCALE", "G_TASK"}
SAYS_WHEN = re.compile(r"counts? only|matters only|works only|[Ii]n (?:an|the) (?:earlier|older|oldest|middle|third|second|stronger)|current rule|"
                       r"earlier version|has its own setting|later refit|do not use it|uses it only|newer form|[Bb]elow zero|[Cc]op(?:y|ies)|"
                       r"that reading only|alternative forgetting|another setting|usual setting")


def school(i):
    """A digest of a short simulated school with the setting low, and with it high; equal means it changed nothing."""
    import hashlib
    _, _, _, lo, hi = ROWS[i]
    v, out = getattr(W, i), []
    if lo is None:
        lo, hi = (.6 * v, 1.5 * v) if v > 0 else (1.5 * v, .6 * v)
    if isinstance(v, int):
        lo, hi = int(lo), int(np.ceil(hi))
    for x in (lo, hi):
        with setting(**{i: x}):
            try:
                w = W.build(3)
            except ValueError:       # a combination the model refuses is not a setting that does nothing
                return i, False
            for _ in range(7):
                W.school_day(w)
            w.day = 182
            for _ in range(3):
                W.school_day(w)
            W.weekly_teaching(w, w.limit())
            seen = [W.test_score(w, 0, fmt="mc", dist=.3), W.test_score(w, 1), W.rich_score(w, ALL, [0, 1, 2, 9], 0, task_class=1),
                    W.rich_score(w, ALL, [0, 1], 1, support=True)]
            W.attempt(w, ALL, 0, full(0), full(-1), assist=ALLY, help_ok=False)
            W.attempt(w, ALL, 0, full(-1), full(1), support=full(W.HINT))
            W.restudy(w, ALL, 0)
            h = hashlib.sha256()
            for a in (w.theta, w.beta, w.value, w.goal_state, w.half, w.stab, w.fam, w.span, w.discrim, w.prim, w.sc, w.ident, w.tsup, w.ae,
                      w.helpless, w.state, w.engage, w.friends, *seen, *(np.concatenate(w.log[k]).astype(float) for k in sorted(w.log))):
                h.update(np.ascontiguousarray(a).tobytes())
            out.append(h.hexdigest())
    return i, out[0] == out[1]


def conditions() -> int:
    text = {e["id"]: e["text"] for e in P.load()["entries"]}
    with mp.Pool(min(4, os.cpu_count() or 1)) as pool:
        idle = [i for i, same in pool.map(school, list(ROWS), chunksize=3) if same]
    bad = [i for i in idle if i not in QUIET and not SAYS_WHEN.search(text[i])]
    for i in bad:
        print(f"BAD {i}: it changes nothing in the standard model, and its text does not say when it counts")
    print(f"plain-name conditions: {len(idle)} of {len(ROWS)} settings change nothing in a short standard run; {len(bad)} do not say when they count")
    return 1 if bad else 0


# ------------------------------------------------------------------------------------------------ running

def pair(i):
    sign, fn, on, lo, hi = ROWS[i]
    v = getattr(W, i)
    if lo is None:
        assert isinstance(v, (int, float)) and v != 0, f"{i}: give a low and a high value"
        lo, hi = (.6 * v, 1.5 * v) if v > 0 else (1.5 * v, .6 * v)
        if isinstance(v, int) and not isinstance(v, bool):
            lo, hi = int(np.floor(lo)), int(np.ceil(hi))
    _NOW.update(id=i, default=v, on=on)
    out = []
    with setting(**on):
        for x in (lo, hi):
            with setting(**{i: x}):
                out.append(float(fn()))
    return lo, hi, out[0], out[1]


def run(job):
    global SEED
    i, SEED = job
    try:
        lo, hi, a, b = pair(i)
    except Exception as e:  # noqa: BLE001  a row that cannot run is a failure, reported with its reason
        return i, False, f"seed {SEED}: {type(e).__name__}: {e}"
    ok = ROWS[i][0] * (b - a) > 1e-9
    return i, ok, f"seed {SEED}: {lo} -> {a:.5g}, {hi} -> {b:.5g}, expected {'up' if ROWS[i][0] > 0 else 'down'}"


STATES = re.compile(r"\bHigher\b|\bhigher means\b|\bFurther below zero\b|\bfurther below zero\b")


def uncovered() -> list[str]:
    e = [x for x in P.load()["entries"] if x["kind"] in ("constant", "switch") and STATES.search(x["text"])]
    return [x["id"] for x in e if x["id"] not in ROWS and x["id"] not in NOT_RUN]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("ids", nargs="*")
    ap.add_argument("--seeds", type=int, nargs="+", default=[3], help="worlds to run every direction on")
    ap.add_argument("--conditions", action="store_true", help="the settings that change nothing must say when they count (four minutes)")
    a = ap.parse_args()
    if a.conditions:
        return conditions()
    ids = a.ids or list(ROWS)
    with mp.Pool(min(4, os.cpu_count() or 1)) as pool:
        res = pool.map(run, [(i, s) for s in a.seeds for i in ids], chunksize=4)
    bad = [r for r in res if not r[1]]
    if a.ids:
        for i, ok, how in res:
            print(f"{'ok ' if ok else 'BAD'} {i}: {how}")
    else:
        for i, _, how in bad:
            print(f"BAD {i}: {how}")
    late = [] if a.ids else times()
    print("\n".join(late), end="\n" if late else "")
    un = [] if a.ids else uncovered()
    for i in un:
        print(f"BAD {i}: its text states a direction, and it is in neither ROWS nor NOT_RUN")
    print(f"plain-name directions: {len(res) - len(bad)} of {len(res)} agree with the code"
          + ("" if a.ids else f"; {len(NOT_RUN)} stated and not run; {len(TIMES) - len(late)} of {len(TIMES)} lengths of time agree"))
    return 1 if bad or un or late else 0


if __name__ == "__main__":
    sys.exit(main())
