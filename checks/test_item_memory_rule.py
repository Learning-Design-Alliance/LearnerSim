"""Memory for one skill question, worked by hand: how it fades, what a review does to it, and what it adds to an answer.

world.retrievability, world.update_stability and the line of world.attempt that adds item memory to the answer's logit. A learner
holds, for each question, a stability S in days and two stamps: when they last saw it and when they last reviewed it.

What is claimed is the skill-question path: attempt and restudy. Facts follow other rules as shipped (FACT_FIX, FACT_FIX_GROWTH and
FACT_FIX_SHOWN are 1: fact_update_stability and fact_recall_p). They share only recall and the same-day rules with this path, and have
their own hand cases in checks/test_fact_memory_rule.py.

THE RULE  recall      R = (1 + F t / S)^-C, t the days since the last review; 0 with no stability
          success     S -> S g,  g = 1 + G S^-E (e^(H (1 - p)) - 1), p the chance of a right answer;  S0 on a question with no stability
          failure     S -> S / 2 (FAIL_FRAC)
          study       S -> S (1 + STUDY_FRAC (g - 1));  STUDY_FRAC S0 on a question with no stability
          failure, answer shown      the failure's S, but at least FB_S S0
          same day    a second graded review on one day takes FSRS-6's same-day rule instead (R401_SD 3, R401_SDF 3)
          answer      logit + MEM_FAST e^(-lag / MEM_FAST_DAYS) + MEM_DUR R, lag the days since the question was last seen

RECALL    quarter, third and half recall at lags where 1 + F t / S is a square; .9 at t = S; 1 at t 0 or before; 0 at S 0.
REVIEW    each rule at the settings written out here, and at a second set where every answer is a whole number.
SAMEDAY   the same-day rule for a success and a failure, and that a study neither takes it nor starts it.
ANSWER    in attempt, the logit less the logit of the same draw with no item memory, at planted lags, for a skill question and a composite.
          Other learners' and other questions' memories are planted differently, so reading the wrong one shows.
WEEKEND   a question answered on Friday noon and met on Monday noon has a lag of three days, not one.
WRITES    what attempt writes, with who games the question, who is handed the answer and the chance p = .7 all planted: an answer
          tried for is a review at that p; a gamed or copied one, right or wrong, only a sighting. A failure halves S though the answer
          is shown (R18_FB off, the default); with R18_FB on it leaves at least FB_S S0. restudy(item_memory=True) is a study at p 0.
UNREAD    a test (test_score) and a probe (answer_short, answer_kind) read no item memory: planting it moves no logit at all.
OFF       MEM_FAST 0 and MEM_DUR 0 (clean_switches no_item_memory): no answer in attempt reads the memory, at any lag, though S is
          still kept. A run of school days then equals, byte for byte, one of the code with the memory line taken out.
FAULTS    each fault planted in a copy of world.py is caught by the check named beside it; a copy with none passes them all.

Not covered here: the fact engine's own rules (above), the clock's
sleep forms, the mnemonic and short traces (off), and which day an answer reads after a jump made by decay_to: no case here jumps, and
the calendar day is always school day w.day's. Whether the same-day failure rule should also keep the FB_S S0 floor is open and no case
tests it. The rules are checked as code; that people's memory follows them is not.

    python3 checks/test_item_memory_rule.py
"""
import copy
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ["OVERRIDE"] = ""
sys.path.insert(0, str(MODEL))
os.chdir(MODEL)
import numpy as np  # noqa: E402
import world as W  # noqa: E402
from checks import source_variant  # noqa: E402  (model/checks.py)

SETTINGS = dict(FSRS_C=.5, FSRS_F=19 / 81, S0=1.0, G_STAB=9.0, S_EXP=.17, R_EFF=.8, FAIL_FRAC=.5, STUDY_FRAC=.2, FB_S=1.0,
                R18_FB=False, R401_SD=3, R401_SDF=3, R401_SDF_SMIN=.001, R401_SD_W17=.5425, R401_SD_W18=.0912, R401_SD_W19=.0658,
                MEM_FAST=1.2, MEM_FAST_DAYS=1.2, MEM_DUR=.3, WD_CLOCK=1)
SECOND = dict(G_STAB=4.0, S_EXP=.5, R_EFF=np.log(2), FAIL_FRAC=.25, STUDY_FRAC=.5, S0=2.0, FB_S=1.5)
N, NOON = 60, 43200.0
P2 = .13356602430006837  # 1 - ln 2 / .8: the chance at which e^(.8 (1 - p)) is 2
S_HALF = 58.988137020215386  # 2^(1 / .17): the stability at which S^-.17 is 1/2


def put(M, **const):
    for k, v in (SETTINGS | const).items():
        assert hasattr(M, k), k
        setattr(M, k, v)


def near(got, want, tol=1e-12):
    np.testing.assert_allclose(got, want, rtol=tol, atol=tol)


# --------------------------------------------------------------------------------------------------------- the two functions
def recall(M):
    put(M)
    #    S      t      R           F t / S = 19 t / (81 S)
    for S, t, R in [(19., 243., 1 / 2),     # 3, so 4^-.5
                    (19., 648., 1 / 3),     # 8, so 9^-.5
                    (1.9, 121.5, 1 / 4),    # 15, so 16^-.5
                    (19., 19., .9), (.5, .5, .9),  # 19/81, so (100/81)^-.5
                    (19., 0., 1.), (19., -5., 1.), (0., 3., 0.), (0., 0., 0.)]:
        near(M.retrievability(np.array([S]), np.array([t])), [R])
    put(M, FSRS_C=2.0, FSRS_F=.5)
    near(M.retrievability(np.array([2., 12.]), np.array([12., 2.])), [1 / 16, 144 / 169])  # 4^-2 and (13/12)^-2


def review(M, S, success, p=0.0, graded=-99, cal=30, rule="update_stability", **kw):
    """update_stability (or the fact engine's rule) on the second of two questions of the first of two learners;
    the new S. graded: the day of its last grade. The other cells say the opposite (today, if this one was not graded today), so that a
    grade read from another cell shows."""
    w = M.World.__new__(M.World)
    w.stab = np.array([[77., S], [77., 77.]])
    w.rev_day, w.wd_rev = np.full((2, 2), 3), np.full((2, 2), 3.)
    w.wd_t, w.r401_grev = np.array([NOON, 0.]), np.full((2, 2), -99 if graded == cal else cal)
    w.r401_grev[0, 1], other = graded, w.r401_grev[1, 0]
    one = np.array([0]), np.array([1])
    getattr(M, rule)(w, *one, None if success is None else np.array([success]), np.array([p]), cal, study=success is None, **kw)
    rest = np.array([[True, False], [True, True]])
    assert (w.stab[rest] == 77).all() and (w.wd_rev[rest] == 3).all() and (w.rev_day[rest] == 3).all() and (w.r401_grev[rest] == other).all(), "another memory moved"
    assert w.rev_day[0, 1] == cal and w.wd_rev[0, 1] == cal + .5, "the review's stamp"
    assert w.r401_grev[0, 1] == (graded if success is None else cal), "the graded review's stamp"
    return w.stab[0, 1]


STUDY, SHOWN = None, dict(feedback=True)


def rules(M):
    put(M)
    for S, success, p, kw, want in [
            (1., True, P2, {}, 10.),                             # 1 + 9 x 1 x (2 - 1)
            (S_HALF, True, P2, {}, S_HALF * 5.5),                # 1 + 9 x 1/2 x (2 - 1)
            (1 / S_HALF, True, P2, {}, 19 / S_HALF),             # under a day S^-.17 is over 1, here 2: 1 + 9 x 2 x (2 - 1)
            (1., True, .5, {}, 5.426422278771433),               # 1 + 9 (e^.4 - 1), e^.4 = 1.4918246976412703
            (S_HALF, True, .5, {}, 189.54133896496704),          # S (1 + 4.5 (e^.4 - 1))
            (1., True, 1., {}, 1.), (40., True, 1., {}, 40.),    # a certain answer teaches nothing
            (0., True, .5, {}, 1.), (0., True, 0., {}, 1.),      # a first success: S0, whatever p
            (8., False, .5, {}, 4.), (8., False, .9, {}, 4.), (0., False, .5, {}, 0.),
            (1., STUDY, P2, {}, 2.8),                            # 1 + .2 x 9
            (1., STUDY, 0., {}, 3.205973671286442),              # 1 + 1.8 (e^.8 - 1), e^.8 = 2.225540928492468: p 0, as restudy passes
            (S_HALF, STUDY, 0., {}, 124.05127561263148),         # S (1 + .9 (e^.8 - 1))
            (0., STUDY, 0., {}, .2),
            (8., False, .5, SHOWN, 4.), (1.5, False, .5, SHOWN, 1.), (0., False, .5, SHOWN, 1.),  # at least 1
            (1., True, P2, SHOWN, 10.), (.1, True, 1., SHOWN, .1)]:  # a success is not lifted to the floor
        near(review(M, S, success, p, **kw), want)
    put(M, **SECOND)  # g = 1 + 4 S^-1/2 (2^(1 - p) - 1)
    for S, success, p, kw, want in [
            (4., True, 0., {}, 12.), (16., True, 0., {}, 32.), (4., True, 1., {}, 4.), (0., True, 0., {}, 2.),
            (4., False, 0., {}, 1.), (4., STUDY, 0., {}, 8.), (0., STUDY, 0., {}, 1.),
            (4., False, 0., SHOWN, 3.), (16., False, 0., SHOWN, 4.), (0., False, 0., SHOWN, 3.)]:  # at least 1.5 x 2
        near(review(M, S, success, p, **kw), want)


def sameday(M):
    put(M)
    for S, success, kw, want in [
            (1., True, {}, 1.0507203746232235),      # e^(.5425 x .0912)
            (.1, True, {}, .12226077763800025),      # .1 x 1.05072 x 10^.0658
            (10., True, {}, 10.),                    # 1.05072 x 10^-.0658 = .903: a success never shrinks S
            (0., True, {}, 1.),                      # no stability yet: S0
            (8., False, {}, 4.), (.005, False, {}, .0025),  # the answer not shown: the ordinary failure
            (8., False, SHOWN, 4.),                  # FSRS-6's .355 x 8^.9342 = 2.48 is under half
            (.005, False, SHOWN, .0025156801268233),  # .35504 x .005^.9342, just over half
            (.001, False, SHOWN, .001),              # both under the least stability
            (1., STUDY, {}, 3.205973671286442)]:
        near(review(M, S, success, 0., graded=30, **kw), want)
        if S != 0 and success:
            assert review(M, S, success, 0., graded=29) > 2 * S, "graded the day before: the ordinary rule"


# ------------------------------------------------------------------------------------------------------- the answer in attempt
IDX = np.arange(N)
# lag, S, age (days since the review) and the hand value of 1.2 e^(-lag / 1.2) + .3 R
E1 = .4414553294057308  # 1.2 / e
HALF = .8317766166719343  # 1.2 ln 2: the lag that halves the fast trace
NEVER = 1007.5  # the stamp -1000
CASES = [(0., 0., 0., 1.2), (0., 19., 0., 1.5), (1.2, 0., 5., E1), (HALF, 0., 5., .6), (2 * HALF, 0., 5., .3), (3 * HALF, 0., 5., .15),
         (HALF, 19., 243., .75), (HALF, 19., 19., .87), (2 * HALF, 1.9, 121.5, .375), (1.2, 19., 648., E1 + .1),
         (NEVER, 19., 243., .15), (NEVER, 0., 0., 0.)]
LAG, STAB, AGE, MEM = (np.array(x)[np.arange(N) % len(CASES)] for x in zip(*CASES))


def world(M, day=5):
    """A world at noon on school day `day`; day 5 is the second Monday, calendar day 7. Nothing jumps."""
    M.N_LEARNERS = N
    w = M.build(0)
    w.day = day
    w.wd_t[:] = NOON
    return w


def asked(M, kind):
    k = M.comp(M.MATHS, 0)
    return (np.full(N, k), np.full(N, -1)) if kind == "skill" else (np.full(N, -1), np.zeros(N, int))


def read(M, w, call):
    """Every logit handed to logistic_resp in call(a copy of w), and the questions attempt drew."""
    logits, items, w = [], [], copy.deepcopy(w)
    keep = {f: getattr(M, f) for f in ("logistic_resp", "short_item", "composite_item")}

    def drew(f):
        def g(*a):
            items.append(f(*a))
            return items[-1]
        return g
    M.logistic_resp = lambda eta: logits.append(np.array(eta)) or keep["logistic_resp"](eta)
    M.short_item, M.composite_item = drew(keep["short_item"]), drew(keep["composite_item"])
    try:
        call(w)
    finally:
        for f, v in keep.items():
            setattr(M, f, v)
    assert logits, "no logit was read"
    return np.array(logits), items


def ask(M, w, kind):
    ks, e = asked(M, kind)
    return read(M, w, lambda x: M.attempt(x, IDX, M.MATHS, ks, e, learn=False, log=False, help_ok=False))


def forget(w):
    w.stab[:], w.last_seen[:], w.wd_seen[:], w.rev_day[:], w.wd_rev[:] = 0, -999, -999., 0, 0.


def plant(w, item, lag, stab, age, now=7.5):
    """These memories on each learner's own question; on all others a fresh sighting and a strong, fresh memory."""
    w.wd_seen[:], w.wd_rev[:], w.stab[:] = now, now, 500.
    w.last_seen[:], w.rev_day[:] = -1, -1  # the whole-day stamps, which the clock's reading must not use
    w.stab = w.stab.astype(float)  # the world's are single precision; double here so that the hand values hold to 1e-12
    w.wd_seen[IDX, item], w.wd_rev[IDX, item], w.stab[IDX, item] = now - lag, now - age, stab


def answer(M, const=None, want=MEM):
    put(M, **(const or {}))
    w = world(M)
    for kind in ("skill", "composite"):
        forget(w)
        none, items = ask(M, w, kind)
        plant(w, items[0 if kind == "skill" else 1], LAG, STAB, AGE)
        for got, was in zip(ask(M, w, kind)[0], none, strict=True):
            near(got - was, want, 1e-11)


def answer_second(M):
    """MEM_FAST 2, e-folding 3 days, MEM_DUR .5: at a lag of 3 days and half recall, 2 / e + .25."""
    put(M, MEM_FAST=2.0, MEM_FAST_DAYS=3.0, MEM_DUR=.5)
    w = world(M)
    forget(w)
    none, items = ask(M, w, "skill")
    plant(w, items[0], 3.0, 19., 243.)
    near(ask(M, w, "skill")[0][0] - none[0], .9857588823428847, 1e-11)


def fixed(M, item):
    """attempt meets this question whatever is drawn (the draw is still made). Returns the function replaced."""
    real = M.short_item
    M.short_item = lambda *a, **k: real(*a, **k) * 0 + item
    return real


GAMED, COPIED = IDX % 3 == 0, IDX % 6 == 1  # planted: effort far below the guessing line; the answer handed over


def practise(M, w, item, **kw):
    """One attempt by everyone at this multiple-choice question; who was right. A third game it (effort -5; they are right one time in
    four), a sixth are given the answer, the rest try. The logit's chance is planted at .6, with the question noticed, no known state
    and no familiarity, so that a learner who tries is right with chance .25 + .75 x .6 = .7."""
    ks, e = asked(M, "skill")
    w.span[:], w.fam[:] = 100., 0.
    old = {k: getattr(M, k) for k in ("USE_KNOWN", "logistic_resp", "short_item")}
    M.USE_KNOWN, M.logistic_resp = 0, lambda eta: np.full(np.shape(eta), .6)
    fixed(M, item)
    try:
        y = M.attempt(w, IDX, M.MATHS, ks, e, log=False, help_ok=False, fmt="mc", cued=np.ones(N, bool), tau=np.where(GAMED, -5., 0.),
                      support=np.where(COPIED, M.ANSWER_AI, M.NONE), **kw)
    finally:
        for k, v in old.items():
            setattr(M, k, v)
    y = np.asarray(y, bool)
    for who in (GAMED, ~GAMED & ~COPIED):
        assert (who & y).sum() > 1 and (who & ~y).sum() > 1, "the case needs right and wrong answers, gamed and not"
    assert (COPIED & y).any()
    return y


def weekend(M):
    put(M)
    w = world(M, day=4)
    item = int(w.practice_items[M.comp(M.MATHS, 0), 0])
    real = M.short_item
    right = practise(M, w, item) & ~GAMED & ~COPIED
    try:
        fixed(M, item)
        w.day, w.wd_t[:] = 5, NOON
        got = ask(M, w, "skill")[0][0]
        forget(w)
        # 1.2 e^(-3 / 1.2), and for a first success (S 1) .3 (1 + 57 / 81)^-.5 = .3 x .766131 more
        near(got - ask(M, w, "skill")[0][0], np.where(right, .32834126165354067, .09850199834867855), 1e-7)  # S is single precision
    finally:
        M.short_item = real


def writes(M):
    put(M)
    base = world(M)
    items = base.practice_items[M.comp(M.MATHS, 0)]
    item = int(items[~base.item_trap[items]][0])
    shown = dict(R18_FB=True)
    # p .7, so g = 1 + 9 S^-.17 (e^.24 - 1), e^.24 = 1.2712491503214047
    for const, kw, S, won, failed in [({}, {}, 1., 3.4412423528926423, .5), ({}, {}, 8., 21.714361251818571, 4.),
                                      ({}, {}, .5, 1.8732702111517699, .25), (shown, {}, 8., 21.714361251818571, 4.),
                                      (shown, {}, .5, 1.8732702111517699, 1.), (shown, dict(feedback="none"), .5, 1.8732702111517699, .25)]:
        put(M, **const)
        w = copy.deepcopy(base)
        w.stab[:, item], w.wd_rev[:, item], w.wd_seen[:, item] = S, 2., 2.
        y, reviewed = practise(M, w, item, **kw), ~GAMED & ~COPIED
        near(w.stab[:, item], np.where(reviewed, np.where(y, won, failed), S), 1e-6)  # S is single precision
        assert (w.wd_rev[:, item] == np.where(reviewed, 7.5, 2.)).all() and (w.wd_seen[:, item] == 7.5).all()
        assert not np.delete(w.stab, item, 1).any(), "another question's memory was written"
    put(M)
    for S, want in [(0., .2), (1., 3.205973671286442)]:  # a study at p 0: .2 S0, and 1 + 1.8 (e^.8 - 1)
        w = copy.deepcopy(base)
        w.stab[:] = S
        got = M.restudy(w, IDX, M.comp(M.MATHS, 0), item_memory=True)
        near(w.stab[IDX, got], want, 1e-6)
        assert (w.wd_seen[IDX, got] == 7.5).all() and (w.wd_rev[IDX, got] == 7.5).all()
        assert (w.stab != np.float32(S)).sum() == N


def unread(M):
    put(M)
    w = world(M)
    item = int(w.practice_items[M.comp(M.MATHS, 0), 0])
    calls = {"test_score": lambda x: M.test_score(x, M.MATHS, form=3), "own items": lambda x: M.test_score(x, M.MATHS, item_table=True),
             "answer_short": lambda x: M.answer_short(x, IDX, M.MATHS, item), "answer_kind": lambda x: M.answer_kind(x, IDX, M.MATHS, item)}
    for name, call in calls.items():
        forget(w)
        none = read(M, w, call)[0]
        plant(w, item, 0., 19., 0.)
        assert read(M, w, call)[0].tobytes() == none.tobytes(), f"{name} reads item memory"


def whole_days(M):
    """With the clock off, lag and age are whole calendar days between stamps."""
    put(M, WD_CLOCK=0)
    w = M.World.__new__(M.World)
    w.last_seen, w.rev_day = np.array([[1, 5], [9, 2]]), np.array([[4, 3], [9, 8]])
    one = np.array([0, 1]), np.array([1, 0])
    assert M.item_lag(w, *one, 12).tolist() == [7, 3] and M.item_age(w, *one, 12).tolist() == [9, 3]


# ------------------------------------------------------------------------------------------------------------- faults and off
GROW = "    grow = 1 + G_STAB * np.maximum(S, 1e-6) ** -S_EXP * (np.exp(R_EFF * (1 - p)) - 1)\n    if study:\n        new = np.where(S > 0, S * (1 + STUDY_FRAC * (grow - 1)), STUDY_FRAC * S0)\n"
LINE = "    mem = MEM_FAST * np.exp(-lag / MEM_FAST_DAYS) + MEM_DUR * R\n"
RET = "    return np.where(S > 0, (1 + FSRS_F * np.maximum(t, 0) / np.maximum(S, 1e-6)) ** -FSRS_C, 0.0)\n"
READ_R = "    R = retrievability(w.stab[idx, item], item_age(w, idx, item, cal))  # off, cal - w.rev_day[idx, item]\n"
READ_LAG = "    lag = item_lag(w, idx, item, cal)  # row 401: off, cal - w.last_seen[idx, item]\n"
DAY = "    cal = today(w)\n" if hasattr(W, "today") else "    cal = calendar(w.day)\n"  # attempt's calendar day, under either name
END = "    update_stability(w, idx[keep], item[keep], y[keep], p[keep], cal, feedback=bool(R18_FB) and shown)\n"
KEEP = "        keep = ~guess & retr\n"
FAILED = "        new = np.where(success, np.where(S > 0, S * grow, S0), S * FAIL_FRAC)\n"
FLOOR = "            new = np.where(success, new, np.maximum(new, FB_S * S0))\n"


def swap(text, old, new):
    assert text.count(old) == 1, old
    return text, text.replace(old, new)


FAULTS = {
    "recall rises with the lag": (recall, swap(RET, "** -FSRS_C", "** FSRS_C")),
    "recall: S and t change places": (recall, swap(RET, "np.maximum(t, 0) / np.maximum(S, 1e-6)", "np.maximum(S, 0) / np.maximum(t, 1e-6)")),
    "recall without the factor F": (recall, swap(RET, "FSRS_F * ", "")),
    "recall without the exponent C": (recall, swap(RET, "** -FSRS_C", "** -1")),
    "recall over 1 before the review": (recall, swap(RET, "np.maximum(t, 0)", "t")),
    "recall with no stability": (recall, swap(RET, "S > 0", "S >= 0")),
    "growth reads p, not 1 - p": (rules, swap(GROW, "(1 - p)", "p")),
    "growth without H": (rules, swap(GROW, "R_EFF * ", "")),
    "growth without G": (rules, swap(GROW, "G_STAB * ", "")),
    "growth rises with S": (rules, swap(GROW, "-S_EXP", "S_EXP")),
    "growth without the - 1": (rules, swap(GROW, "(1 - p)) - 1)", "(1 - p)))")),
    "a study counts in full": (rules, swap(GROW, "STUDY_FRAC * (grow - 1)", "(grow - 1)")),
    "a study takes a share of g": (rules, swap(GROW, "(grow - 1)", "grow")),
    "a first study gives S0": (rules, swap(GROW, "STUDY_FRAC * S0", "S0")),
    "success and failure change places": (rules, swap(FAILED, "np.where(success,", "np.where(~success,")),
    "a failure keeps S": (rules, swap(FAILED, "S * FAIL_FRAC", "S")),
    "a first success gives nothing": (rules, swap(FAILED, "np.where(S > 0, S * grow, S0)", "S * grow")),
    "the shown answer is a cap": (rules, swap(FLOOR, "np.maximum(", "np.minimum(")),
    "the shown answer without S0": (rules, swap(FLOOR, "FB_S * S0", "FB_S")),
    "the shown answer without FB_S": (rules, swap(FLOOR, "FB_S * S0", "S0")),
    "the shown answer lifts a success": (rules, swap(FLOOR, "np.where(success, new, np.maximum(new, FB_S * S0))", "np.maximum(new, FB_S * S0)")),
    "a same-day success may shrink S": (sameday, ("    fac = np.maximum(1.0, np.exp(R401_SD_W17 * R401_SD_W18)", "    fac = np.maximum(0.0, np.exp(R401_SD_W17 * R401_SD_W18)")),
    "the same-day success rule every day": (sameday, ("sd = np.asarray(success, bool) & (S > 0) & _r401_same_day(w, idx, item, cal)", "sd = np.asarray(success, bool) & (S > 0)")),
    "the same day read from the question before": (sameday, ("        return w.r401_grev[idx, item] == cal\n", "        return w.r401_grev[idx, item - 1] == cal\n")),
    "a same-day failure under half": (sameday, ("S * FAIL_FRAC if R401_SDF == 3 else 0.0", "0.0")),
    "answer: no fast trace": (answer, swap(LINE, "MEM_FAST * np.exp(-lag / MEM_FAST_DAYS) + ", "")),
    "answer: the fast trace grows": (answer, swap(LINE, "-lag", "lag / 1e3")),
    "answer: the lag times the days": (answer_second, swap(LINE, "lag / MEM_FAST_DAYS", "lag * MEM_FAST_DAYS")),
    "answer: no durable part": (answer, swap(LINE, " + MEM_DUR * R", "")),
    "answer: the durable part lowers it": (answer, swap(LINE, "+ MEM_DUR", "- MEM_DUR")),
    "answer: the durable part without its weight": (answer, swap(LINE, "MEM_DUR * R", "R")),
    "answer: recall reads the last sighting": (answer, swap(READ_R, "item_age(w, idx, item, cal))  #", "item_lag(w, idx, item, cal))  #")),
    "answer: the fast trace reads the last review": (answer, swap(READ_LAG, "item_lag(w", "item_age(w")),
    "answer: the next question's stability": (answer, swap(READ_R, "w.stab[idx, item]", "w.stab[idx, item - 1]")),
    "answer: the next learner's stability": (answer, swap(READ_R, "w.stab[idx, item]", "w.stab[idx - 1, item]")),
    "answer: memory left out of the logit": (answer, ("- drop + mem + w.idio[idx, item]", "- drop + w.idio[idx, item]")),
    "answer: memory taken off": (answer, ("- drop + mem + w.idio[idx, item]", "- drop - mem + w.idio[idx, item]")),
    "school days for calendar days": (weekend, swap(DAY + READ_LAG, DAY, "    cal = w.day\n")),
    "a gamed answer is a review": (writes, (KEEP, "        keep = np.ones(n, bool)\n")),
    "R18_FB is not read": (writes, swap(END, "bool(R18_FB) and shown", "False")),
    "the answer always counts as shown": (writes, swap(END, "bool(R18_FB) and shown", "shown")),
    "R18_FB ignores the feedback type": (writes, swap(END, " and shown", "")),
    "attempt passes p 0": (writes, swap(END, "p[keep]", "0 * p[keep]")),
    "attempt passes 1 - p": (writes, swap(END, "p[keep]", "1 - p[keep]")),
    "a copied answer is a review": (writes, (KEEP, "        keep = ~guess\n")),
    "a gamed right answer is a review": (writes, (KEEP, "        keep = ~guess & retr | guess & y\n")),
    "a gamed wrong answer halves S": (writes, (KEEP, "        keep = ~guess & retr | guess & ~y\n")),
    "restudy passes p 1": (writes, ("None, np.zeros(len(idx)), cal, study=True)", "None, np.ones(len(idx)), cal, study=True)")),
    "growth reads S under a day as a day": (rules, swap(GROW, "np.maximum(S, 1e-6)", "np.maximum(S, 1.0)")),
    "right and wrong change places": (writes, swap(END, "y[keep]", "~y[keep]")),
    "a test reads item memory": (unread, ("    eta = core + ZETA * tau + noise\n", "    eta = core + ZETA * tau + noise + MEM_DUR * w.stab.max(1)[:, None]\n")),
    "whole-day age reads the last sighting": (whole_days, ("        return cal - w.rev_day[idx, item]\n", "        return cal - w.last_seen[idx, item]\n")),
}
CHECKS = (recall, rules, sameday, answer, answer_second, weekend, writes, unread, whole_days)


def state(w):
    out = {}
    for k, v in vars(w).items():
        if isinstance(v, np.random.Generator):
            out[k] = repr(v.bit_generator.state)
        elif isinstance(v, np.ndarray):
            out[k] = v.tobytes() if v.dtype != object else repr(v)
    return out, {k: np.concatenate([np.ravel(x) for x in v]).tobytes() for k, v in w.log.items() if len(v)}


def days(M, n=8):
    M.N_LEARNERS = N
    w = M.build(0)
    for _ in range(n):
        M.school_day(w)
    return state(w), w


def test_settings():
    for k, v in SETTINGS.items():
        assert getattr(W, k) == v, f"{k} is now {getattr(W, k)}: the hand cases still hold, but the docstring's defaults do not"


def test_rule():
    old = {k: getattr(W, k) for k in [*SETTINGS, "N_LEARNERS"]}
    try:
        for c in CHECKS:
            c(W)
    finally:
        for k, v in old.items():
            setattr(W, k, v)


def test_off():
    off = dict(MEM_FAST=0.0, MEM_DUR=0.0)
    import clean_switches as CS
    assert CS.SWITCHES["no_item_memory"]["set"] == off
    M = source_variant("world", (), "off")
    answer(M, off, np.zeros(N))
    put(M, **off)
    got, w = days(M)
    bare = source_variant("world", ((LINE, "    mem = 0.0\n"),), "bare")
    put(bare)
    assert got == days(bare)[0], "the off state is not the code without the memory line"
    assert (w.stab > 0).any(), "stability is still kept"
    on = source_variant("world", (), "on")
    put(on)
    assert got != days(on)[0], "item memory changed nothing: the comparison is empty"


def test_faults():
    clean = source_variant("world", (), "clean")
    for c in CHECKS:
        c(clean)
    for name, (check, edit) in FAULTS.items():
        assert edit[0] != edit[1], name
        M = source_variant("world", (edit,), "fault")
        try:
            check(M)
        except AssertionError:
            print(f"  {name}: {check.__name__.upper()}")
        else:
            raise AssertionError(f"nothing catches: {name}")


if __name__ == "__main__":
    test_settings()
    test_rule()
    test_off()
    test_faults()
    print("ITEM MEMORY RULE: PASS (recall, review, same-day, the answer's logit, weekend lag, writes, tests read none, off state; every "
          "fault caught)")
