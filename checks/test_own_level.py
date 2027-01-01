"""What always holds when a learner's skills are set further apart or closer together (contributing/parts/own_level_on_each_skill.py).

OFF       at .32, the simulator's own size, every record is the same to the last digit, after days, a wait and a test.
MEAN      at any size, and for ANY part in this place, a learner's mean over the skills of a subject stays what it was on the first day.
SIZE      the size is the spread of a learner's skills on the first day, in log-odds, and .32 is what the simulator has by itself.
TOGETHER  every record that holds a new learner's levels moves along, and what they can reach by themselves by the same share.
ELSE      nothing else changes: classes, friends, questions, the random numbers still to come. The same seed gives the same learners.
TWINS     each of these is broken on purpose, and has to be caught.
ROW       the tool's row on how far a learner's skills lie apart reads the size back, and is blind to what holds for everybody.
RIGHT     the share of right answers is NOT kept: on the first day it is higher at 1.4, and lower on a much easier test. The part's page has
          to say so.
DOUBT     what the part's file says of its limits is printed by the tool.

    python3 checks/test_own_level.py
"""
import inspect
import sys
from dataclasses import replace
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import numpy as np  # noqa: E402
import part_plugs as P  # noqa: E402
import try_part as T  # noqa: E402
from hypothesis import HealthCheck, Phase, given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

PART = ROOT / "contributing/parts/own_level_on_each_skill.py"
W = T.simulator()
W.N_LEARNERS = 50
QUIET = settings(max_examples=15, deadline=None, derandomize=True, database=None, report_multiple_bugs=False,
                 suppress_health_check=list(HealthCheck), phases=(Phase.explicit, Phase.generate))  # a seed is not made simpler by being smaller, so no search for the simplest case
SEEDS, SIZES = st.integers(0, 10_000), st.floats(0, 1.4).filter(lambda size: abs(size - .32) > .01)
MAY_CHANGE = {*P.LEVELS, "k_tilde", "fam", "fam_peak"}


def ours(size):
    m, s = T.load(PART)
    return T.asker(m, s, size)


def school(seed, ask=None):
    with P.plugged_in(W, {"own-level": ask} if ask else {}):
        return W.build(seed)


def levels(w):
    return W.ability(w.theta).reshape(W.N_LEARNERS, -1, W.PER_DOMAIN)


def off_changes_nothing():
    before = T.LEARNERS, T.OFF_DAYS
    T.LEARNERS, T.OFF_DAYS = 50, 6
    try:
        alone, _, _, e1 = T.off_world(None)
        with_it, _, asked, e2 = T.off_world(str(PART))
    finally:
        T.LEARNERS, T.OFF_DAYS = before
    assert e1 is None and e2 is None and asked == 1, (e1, e2, asked)
    assert alone == with_it, "a record differs at OFF"


@QUIET
@given(SEEDS, SIZES, st.integers(0, 2**32 - 1))
def mean_stays(seed, size, other):
    was = levels(school(seed)).mean(2)
    anything = np.random.default_rng(other)  # somebody else's part, that would lift every level if it could
    for ask in (ours(size), lambda present, **x: present + size * (1 + anything.standard_normal(present.shape))):
        now = levels(school(seed, ask))
        assert np.allclose(now.mean(2), was, rtol=0, atol=1e-9), "a learner's mean over a subject moved"


@QUIET
@given(SEEDS, SIZES)
def size_is_the_spread(seed, size):
    for ask, meant in ((None, .32), (ours(size), size)):
        x = levels(school(seed, ask))
        own = x - x.mean(2, keepdims=True)
        spread = np.sqrt((own ** 2).mean() * W.PER_DOMAIN / (W.PER_DOMAIN - 1))  # one of the eight is not free, since they come to 0
        assert abs(spread - meant) <= .08 * meant + 1e-9, (meant, spread)


@QUIET
@given(SEEDS, SIZES)
def all_levels_move_together(seed, size):
    a, b = school(seed), school(seed, ours(size))
    held = [k for k, v in vars(a).items() if isinstance(v, np.ndarray) and v.shape == a.theta.shape and v.tobytes() == a.theta.tobytes()]
    assert "theta" in held and len(held) >= 3
    for k in held:
        assert vars(b)[k].tobytes() == b.theta.tobytes(), f"{k} was left behind"
        assert k == "theta" or vars(b)[k] is not b.theta, f"{k} is the same record as the level, so writing one would write the other"
    assert np.allclose(b.k_tilde / a.k_tilde, b.theta / a.theta, rtol=1e-9), "what they can reach did not move by the same share"
    assert np.array_equal(b.fam, np.clip(b.theta / b.limit(), 0, 1)) and np.array_equal(b.fam, b.fam_peak), "familiarity was left behind"


@QUIET
@given(SEEDS, SIZES)
def nothing_else_changes(seed, size):
    a, b, again = T.records(school(seed)), T.records(school(seed, ours(size))), T.records(school(seed, ours(size)))
    differ = {k for k in a if a[k] != b[k]}
    assert differ and differ <= MAY_CHANGE, differ - MAY_CHANGE
    assert b == again, "the same seed gave other learners"


STATEMENTS = (off_changes_nothing, mean_stays, size_is_the_spread, all_levels_move_together, nothing_else_changes)


def with_a_line_changed(find, put):
    """The plug with one line of its source changed."""
    src = inspect.getsource(P._own_level)
    assert src.count(find) == 1, find
    names = dict(vars(P))
    exec(compile(src.replace(find, put), "a broken twin", "exec"), names)  # noqa: S102  our own source, one line changed
    return names["_own_level"]


TWINS = {  # name: (the statement that has to notice, the piece of the plug, what stands there instead)
    "the mean is not taken back": (mean_stays, "change = change - change.mean(2, keepdims=True)", "pass"),
    "the mean over all learners is taken off, not each learner's own": (mean_stays, "change - change.mean(2, keepdims=True)", "change - change.mean()"),
    "the mean of the levels stays, not of the log-odds": (
        mean_stays, "w.theta *= times", "w.theta *= times * (w.theta.mean(1) / (w.theta * times).mean(1))[:, None]"),
    "a hair is added at the simulator's own size": (off_changes_nothing, "by_subject)) - own", "by_subject)) - own + 1e-12 * own"),
    "at the simulator's own size the levels are worked out again": (
        off_changes_nothing, "        if not change.any():\n            return w\n", "        w.theta = 0.6 * np.exp(W.ability(w.theta) / 1.6)\n"),
    "the size is twice the spread": (size_is_the_spread, "change / (W.ability", "2 * change / (W.ability"),
    "the part is handed half of the own level": (size_is_the_spread, "own = level - usual", "own = (level - usual) / 2"),
    "a second level is put beside the first": (
        size_is_the_spread, "        change = change - change.mean(2, keepdims=True)\n",
        "        change = change + .32 * np.random.default_rng(seed).standard_normal(by_subject)\n        change = change - change.mean(2, keepdims=True)\n"),
    "the best level so far is left behind": (all_levels_move_together, "for k in LEVELS[1:]", "for k in LEVELS[1:2] + LEVELS[3:]"),
    "what they can reach stays": (all_levels_move_together, "w.k_tilde *= times", "pass"),
    "familiarity is left behind": (all_levels_move_together, "w.fam = np.clip(w.theta / w.limit(), 0, 1)", "pass"),
    "one record is used for all": (all_levels_move_together, "setattr(w, k, w.theta.copy())", "setattr(w, k, w.theta)"),
    "it draws from the simulator's own numbers": (nothing_else_changes, "w.theta *= times", "w.theta *= times; w.rng.random()"),
    "other learners each time": (
        nothing_else_changes, "w.theta *= times", "w.theta *= times * np.random.default_rng().uniform(.9, 1.1, times.shape)"),
    "interest moves too": (nothing_else_changes, "w.theta *= times", "w.theta *= times; w.value = w.value * times[:, ::W.PER_DOMAIN]"),
}


def test_statements():
    for s in STATEMENTS:
        s()


def test_broken_twins():
    real = P.PLUGS["own-level"]
    for name, (statement, find, put) in TWINS.items():
        P.PLUGS["own-level"] = replace(real, replacement=with_a_line_changed(find, put))
        try:
            statement()
        except AssertionError:
            continue
        finally:
            P.PLUGS["own-level"] = real
        raise AssertionError(f"went unseen: {name}")


def test_the_row_reads_the_size_back():
    for size in (.1, .32, .6, 1.4):
        w = school(4, ours(size))
        got = T.apart(W, w)
        assert abs(got - size) <= .1 * size, (size, got)
        w.theta = w.theta * np.linspace(1, 3, w.theta.shape[1])  # some skills further along for everybody: the same share is the same step in log-odds
        assert abs(T.apart(W, w) - got) <= 1e-9, "a step that everybody took was counted as a learner's own"


def test_right_answers_are_not_kept():
    def right(seed, ask=None, **how):
        w = school(seed, ask)
        w.rng = np.random.default_rng([seed, 1])
        return 100 * W.test_score(w, W.MATHS, form=70_000 + seed, **how).mean()
    for sign, how in ((1, {}), (-1, {"offset": -4.0})):  # the test as it is, and a much easier one
        gain = sign * np.array([right(seed, ours(1.4), **how) - right(seed, **how) for seed in range(30)])
        assert gain.mean() > 5 * gain.std(ddof=1) / np.sqrt(len(gain)), (how, sign * gain.mean())
    page = PART.read_text(encoding="utf-8")
    assert "The average test result moves all the same, up or down. Don't read that as learning." in page


def test_the_doubt_is_printed():
    m, s = T.load(PART)
    out = T.limits(m, s)
    for k in ("holds_for", "never_checked", "doubt"):
        assert m.ABOUT[k] in out, k
    m.ABOUT = {k: v for k, v in m.ABOUT.items() if k not in ("holds_for", "never_checked", "doubt")}
    assert T.limits(m, {}) == "", "a file that says nothing of its limits has words put into its mouth"


def test_years_before_the_start_are_refused():
    was, old = W.AGE_CYCLES, W.age_precycles
    W.AGE_CYCLES, W.age_precycles = 1, lambda w, seed: None
    try:
        school(1, ours(.5))
    except ValueError as e:
        assert "AGE_CYCLES" in str(e), e
    else:
        raise AssertionError("a start was changed under learners with years behind them")
    finally:
        W.AGE_CYCLES, W.age_precycles = was, old


if __name__ == "__main__":
    for name, f in list(globals().items()):
        if name.startswith("test_"):
            f()
            print("PASS", name)
