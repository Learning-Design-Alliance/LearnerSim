"""LESSON_KEEPS_HALF, a lesson on a skill already taught: 0 (the default) is byte-identical to the code before the switch,
and with 1 the half-life after the lesson is worked by hand.

THE RULE  A lesson gives a skill the half-life KC_HALF e^(BETA_LAMBDA (A - ENC_MID)), A how well it is anchored. Taught again, the skill
          keeps the half-life it had if that is longer. A first lesson gives its own value, whatever stood there before and whether
          or not the learner had practised.

off       worlds of 300 learners, twelve school days from day 0 and fifteen from day 40 (a lesson falls on day 45), equal the earlier
          world.py's (read from git): every array, the log and the main random stream; so do lessons given again to half of the learners.
          With 1 the lessons given again differ, so the comparison can fail. The ordinary school year teaches each skill once, before
          any practice of it, so there on and off are the same: the switch acts where a design or an evaluator teaches again.
again     four learners by four subjects, each with an earlier half-life, a history and an anchor of their own, on the four paths a
          lesson takes: the scheduled one, that of the learners present, the targeted one, and the evaluator's copy.
only      nothing but the half-lives of the skills taught differs between on and off, and the random numbers used are the same.
first     three days of practice or a restudy before the first lesson change nothing: it gives 144.46 days on and off, on every path.
record    the lessons given are recorded on every path, in a branch, and in an arm that turned the switch off; a new curriculum starts
          an empty record; the makeup lesson of an absent learner is their first. A world built with the switch off keeps none, and
          turning it on there after practice is refused.
twice     a strong lesson, then a weak one: 238.17 days stay 238.17; off, they fall to 144.46.
faults    each planted fault, in world.py and in the evaluator's copy, fails at least one of these, and an unchanged copy passes.

Not covered: whether reteaching leaves a learner's forgetting alone, which is a claim about learners.

    python3 checks/test_lesson_keeps_half.py
"""
import copy
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.environ.setdefault("OVERRIDE", "")
for p in (ROOT / "checks", ROOT / "model"):
    sys.path.insert(0, str(p))
os.chdir(ROOT / "model")
import numpy as np  # noqa: E402
import switch_tools as T  # noqa: E402
import world as W  # noqa: E402
from evaluator import workarounds  # noqa: E402

N, DAY = 4, 90  # day 90: the third lesson of the year
# Rows are learners, columns subjects. The lesson's own half-lives are 195 e^(A - .3): 144.4596 at A 0, 159.6525 at .1, 195 at .3,
# 238.1735 at .5, 392.6818 at 1.
ANCHOR = np.array([[0, .1, .3, .5], [1, 0, .5, .1], [.3, .5, 0, 1], [.1, .3, 1, 0]])
OWN = np.array([[144.459553, 159.652497, 195, 238.173538], [392.681778, 144.459553, 238.173538, 159.652497],
                [195, 238.173538, 144.459553, 392.681778], [159.652497, 195, 392.681778, 144.459553]])
HAD = np.array([[1500., 100., 700., 195.], [300., 195., 238., 2000.], [900., 239., 195., 195.], [195., 20., 393., 600.]])
KNOWN = np.array([[1, 1, 0, 1], [1, 0, 1, 1], [1, 1, 1, 0], [0, 1, 1, 0]], bool)  # taught before; all were practised
WANT = np.array([[1500., 159.652497, 195., 238.173538], [392.681778, 144.459553, 238.173538, 2000.],
                 [900., 239., 195., 392.681778], [159.652497, 195., 393., 144.459553]])
PATHS = ("scheduled", "present", "targeted", "evaluator")
COPY = {"_": workarounds}  # the evaluator's copy under test


def ks_of(M, q=2):
    return [M.comp(d, q) for d in M.TAUGHT]


def give(M, how, on, who=None, had=HAD, known=KNOWN, anchor=ANCHOR, day=DAY, start=None):
    """The world after a lesson on one skill in each subject, given to the learners who."""
    who = np.arange(N) if who is None else np.asarray(who)
    ks = ks_of(M)
    put = dict(N_LEARNERS=N, LESSON_KEEPS_HALF=on, KC_HALF=195.0, BETA_LAMBDA=1.0, ENC_MID=.3, ABSENT_DAYS=int(how == "present"),
               anchor_strength=lambda w, k, L, organiser=False: np.array(anchor, float))
    keep = {k: getattr(M, k) for k in put}
    try:
        vars(M).update(put)
        w = M.build(0) if start is None else copy.deepcopy(start)
        w.day = day
        if start is None:
            w.half[:], w.last_prac[:] = 777., 0
            w.half[:, ks] = had
            if on:
                w.taught[:] = True
                w.taught[:, ks] = known
        if how == "scheduled":
            M.lessons(w)
        elif how == "present":
            w.absent, w.makeup = np.ones((N, day + 1), bool), [[] for _ in range(N)]
            w.absent[who, day] = False
            M.lessons(w)
        elif how == "targeted":
            M.lessons(w, who, ks)
        else:
            COPY["_"]._lesson_direct(M, w, who, ks)
    finally:
        vars(M).update(keep)
    return w


def close(got, want, what):
    assert np.allclose(got, want, rtol=1e-8), f"{what}: {got}, by hand {want}"


def again(M):
    ks = ks_of(M)
    rest = np.setdiff1d(np.arange(M.K), ks)
    for how in PATHS:
        for who in ([0, 1, 2, 3],) if how == "scheduled" else ([0, 1, 2, 3], [1, 3], [2]):
            for on, want in ((0, OWN), (1, WANT)):
                w = give(M, how, on, who)
                away = np.setdiff1d(np.arange(N), who)
                close(w.half[np.ix_(who, ks)], want[who], f"{how}, switch {on}")
                close(w.half[np.ix_(away, ks)], HAD[away], f"{how}: learners not taught")
                assert (w.half[:, rest] == 777).all(), f"{how}: a skill not taught moved"


def only(M):
    ks = ks_of(M)
    for how in PATHS:
        a, b = (give(M, how, on) for on in (0, 1))
        assert not np.array_equal(a.half, b.half)
        assert b.taught[:, ks].all()
        a.half, a.taught = b.half, b.taught
        x, y = T.state(a), T.state(b)
        assert x == y, f"{how}: also differs in {[k for k in x if x[k] != y[k]]}"
        assert (b.last_prac[:, ks] == M.calendar(DAY)).all()


def first(M):
    k = ks_of(M)
    for how in PATHS:
        for before in ("restudy", "practice"):
            for on in (0, 1):
                keep = M.N_LEARNERS, M.LESSON_KEEPS_HALF
                M.N_LEARNERS, M.LESSON_KEEPS_HALF = N, on
                try:
                    w = M.build(0)
                    for w.day in (80, 81, 82):
                        for d, c in zip(M.TAUGHT, k):
                            if before == "restudy":
                                M.restudy(w, np.arange(N), c)
                            else:
                                M.attempt(w, np.arange(N), d, np.full(N, c), np.full(N, -1), help_ok=False, tau=np.full(N, 3.))
                finally:
                    M.N_LEARNERS, M.LESSON_KEEPS_HALF = keep
                assert (w.last_prac[:, k] >= 0).all() and (before == "restudy" or (w.half[:, k] > 195).any()), before
                got = give(M, how, on, anchor=np.zeros((N, 4)), start=w).half[:, k]
                close(got, 144.459553, f"{how}: the first lesson after {before}, switch {on}")


def record(M):
    ks = ks_of(M)
    strong, weak, new = np.full((N, 4), .5), np.zeros((N, 4)), np.zeros((N, 4), bool)
    for how in PATHS:
        for later in PATHS:
            one = give(M, how, 1, known=new, anchor=strong)
            arm = M.branch(one)
            assert arm.taught is not one.taught
            off_arm = give(M, how, 0, anchor=weak, start=arm)  # 144.46: the arm without the switch
            close(off_arm.half[:, ks], 144.459553, "the arm that turned the switch off")
            close(give(M, later, 1, anchor=weak, start=arm).half[:, ks], 238.173538, f"{how}, a branch, then {later}")
        # a skill first taught in the arm without the switch is taught when the switch is back
        w = give(M, how, 0, anchor=strong, start=give(M, "targeted", 1, who=[0], known=new))
        assert w.taught[:, ks].all(), f"{how}: a lesson with the switch off went unrecorded"
    keep, M.N_LEARNERS = M.N_LEARNERS, N
    try:
        one.theta_start = one.theta.copy()
        M.new_cycle(one)
        assert not one.taught.any(), "a new curriculum starts with skills taught"
        close(give(M, "targeted", 1, anchor=weak, start=one).half[:, ks], 144.459553, "the new curriculum's first lesson")
        plain = M.build(0)  # the switch is off
        assert not hasattr(plain, "taught")
        close(give(M, "targeted", 1, anchor=weak, start=plain).half[:, ks], 144.459553, "turned on before anything was practised")
        M.lessons(plain, np.arange(N), ks)
        assert not hasattr(plain, "taught"), "off, a record is kept"
    finally:
        M.N_LEARNERS = keep
    for how in PATHS:
        try:
            give(M, how, 1, start=plain)
        except ValueError as e:
            assert "before build" in str(e)
        else:
            raise AssertionError(f"{how}: turned on after lessons that were not recorded, and not refused")
    # absent for the scheduled lesson: the others are taught, and the makeup lesson is a first one
    w = give(M, "present", 1, who=[0, 2], known=new, had=np.full((N, 4), 900.), anchor=weak)
    assert np.array_equal(w.taught[:, ks].all(1), [True, False, True, False]) and w.makeup[1] == [tuple(ks)]
    close(give(M, "targeted", 1, who=[1, 3], anchor=weak, start=w).half[:, ks], 144.459553, "the makeup lesson")


def twice(M):
    for how in PATHS:
        for on, want in ((0, 144.459553), (1, 238.173538)):
            first = give(M, how, on, known=np.zeros((N, 4), bool), anchor=np.full((N, 4), .5))
            close(first.half[:, ks_of(M)], 238.173538, f"{how}: the first lesson")
            close(give(M, how, on, anchor=np.zeros((N, 4)), start=first).half[:, ks_of(M)], want, f"{how}: the second, switch {on}")


TESTS = [again, only, first, record, twice]
EARNED = "np.where(w.taught[at], w.half[at], 0.0)"
MARK = "    w.taught[at] = True\n"
CALL = "    had = earned_half(w, ix)\n"
FAULTS = {
    "the first lesson too": [(EARNED, "w.half[at]", 1)],
    "a skill practised and never taught too": [(EARNED, "np.where(w.last_prac[at] >= 0, w.half[at], 0.0)", 1)],
    "only the skills never taught": [(EARNED, "np.where(w.taught[at], 0.0, w.half[at])", 1)],
    "lessons not recorded": [(MARK, "", 1)],
    "recorded before it is read": [("    had = np.where(w.taught[at]", MARK + "    had = np.where(w.taught[at]", 1)],
    "every learner recorded": [(MARK, "    w.taught[:, np.ravel(at[1])] = True\n", 1)],
    "not recorded with the switch off": [(MARK, "    w.taught[at] |= bool(LESSON_KEEPS_HALF)\n", 1)],
    "the record kept into a new curriculum": [("        w.taught[:] = False\n", "        pass\n", 1)],
    "a late start not refused": [("        if (w.last_prac >= 0).any():\n            raise", "        if False:\n            raise", 1)],
    "a record made with the switch off": [("    if LESSON_KEEPS_HALF:\n        w.taught", "    if True:\n        w.taught", 1)],
    "the present and targeted lessons skip the record": [(CALL, "    had = None\n", 2)],
    "the smaller of the two": [("np.maximum(w.half[ix], had)", "np.minimum(w.half[ix], had)", 2)],
    "the scheduled lesson forgotten": [("    if had is not None:\n        w.half[:, ks]", "    if False:\n        w.half[:, ks]", 1)],
    "the other two forgotten": [("    if had is not None:\n        w.half[ix]", "    if False:\n        w.half[ix]", 2)],
    "the earned value always": [("np.maximum(w.half[:, ks], had)", "np.where(had > 0, had, w.half[:, ks])", 1)],
    "the sum": [("np.maximum(w.half[ix], had)", "w.half[ix] + had", 2)],
}
COPY_FAULTS = {"the switch ignored": ('hasattr(W, "earned_half")', "False"),
               "the smaller of the two": ("np.maximum(w.half[ix], had)", "np.minimum(w.half[ix], had)"),
               "practised counts as taught": ('W.earned_half(w, ix) if hasattr(W, "earned_half") else None',
                                              "np.where(w.last_prac[ix] >= 0, w.half[ix], 0.0) if W.LESSON_KEEPS_HALF else None")}


def copy_faults():
    src = Path(workarounds.__file__).read_text()
    for name, (old, new) in COPY_FAULTS.items():
        assert src.count(old) == 1, old
        ns = {"__name__": "evaluator.workarounds", "__file__": workarounds.__file__, "__package__": "evaluator"}
        exec(compile(src.replace(old, new), "<copy>", "exec"), ns)
        COPY["_"] = type("Copy", (), {"_lesson_direct": staticmethod(ns["_lesson_direct"])})
        try:
            by = T.catches(TESTS, W)
        finally:
            COPY["_"] = workarounds
        assert by, f"no test catches, in the evaluator's copy: {name}"
        print(f"  the evaluator's copy, {name}: caught by {', '.join(by)}")


def reteach(M, on=None):
    """300 learners, eight school days, half of them taught the first skills again, four more days."""
    keep = M.N_LEARNERS, getattr(M, "LESSON_KEEPS_HALF", None)
    M.N_LEARNERS = 300
    if on is not None:
        M.LESSON_KEEPS_HALF = on
    try:
        w = M.build(0)
        for day in range(12):
            if day == 8:
                M.lessons(w, np.arange(0, 300, 2), ks_of(M, 0))
            M.school_day(w)
    finally:
        M.N_LEARNERS = keep[0]
        if on is not None:
            M.LESSON_KEEPS_HALF = keep[1]
    return T.state(w)


def off():
    old = T.before("LESSON_KEEPS_HALF")
    for start, count in ((0, 12), (40, 15)):
        a = T.days(W, start=start, count=count)
        assert a == T.days(old, start=start, count=count), f"from day {start}: off differs from the code before the switch"
        b = T.days(W, start=start, count=count, LESSON_KEEPS_HALF=1)
        assert b.pop("taught") and a == b, "an ordinary school day taught a known skill again"
    assert reteach(W) == reteach(old), "off, a skill taught again differs from the code before the switch"
    assert reteach(W, 1) != reteach(old), "on changed nothing: the comparison cannot fail"


if __name__ == "__main__":
    assert W.LESSON_KEEPS_HALF == 0, "LESSON_KEEPS_HALF is not off by default"
    off()
    print("  off: byte-identical")
    for t in TESTS:
        t(W)
        print(f"  {t.__name__}: pass")
    T.faults_caught(TESTS, FAULTS)
    copy_faults()
    print(f"LESSON KEEPS HALF: PASS (off byte-identical; {', '.join(t.__name__ for t in TESTS)}; "
          f"{len(FAULTS) + len(COPY_FAULTS)} faults caught)")
