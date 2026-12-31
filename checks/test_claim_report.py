"""tools/claim_report.py says what the looks support, for the whole group, and touches no run.

ENDS      "at least" and "at most" are the smallest and largest number who meet every look over ALL ways in which those not looked at could
          have done. Worked out by trying every way.
ANSWER    HOLDS if every way is over the bar, DOESN'T HOLD if none is, HOLD BACK otherwise. A class's no ends it; "nobody asked" is no yes.
ONE MORE  a look is said to be able to settle it exactly if some way of filling in that look alone does.
KEEPS     looking at more learners never moves an end outwards and never turns a settled answer round.
WORDS     the report says whom it is about, both ends, that the simulator can't fill in the class's side, and that its learners are made up.
BARS      nothing about a bar has a default.
RUN       a school that is reported on halfway is the same afterwards, in every record and every random number, as one that never was.

Broken twins: each is a mistake somebody could make in this tool, and the statements have to catch it.

    python3 checks/test_claim_report.py
"""
import contextlib
import io
import itertools
import os
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import claim_report as C  # noqa: E402
import try_part as T  # noqa: E402
from hypothesis import HealthCheck, given, settings  # noqa: E402
from hypothesis import strategies as st  # noqa: E402

QUIET = settings(max_examples=250, deadline=None, derandomize=True, database=None, suppress_health_check=list(HealthCheck))
A, B = "next-day", "elsewhere"
M, X, U = C.MET, C.MISSED, C.NOT_LOOKED


@st.composite
def groups(draw):
    n = draw(st.integers(1, 4))
    one = st.lists(st.sampled_from([M, X, U]), min_size=n, max_size=n)
    seen = {A: draw(one)}
    if draw(st.booleans()):
        seen[B] = draw(one)           # else that look was never taken
    share = Fraction(draw(st.sampled_from([1, 25, 33, 50, 60, 75, 100])))
    return seen, C.Ask("move on", (A, B), share, draw(st.booleans()))


def ways(seen, only=None):
    """Every way in which those not looked at (on the look `only`, or on any) could have done."""
    n = len(seen[A])
    full = {k: seen.get(k, [U] * n) for k in (A, B)}
    gaps = [(k, i) for k in full for i in range(n) if full[k][i] is U and only in (None, k)]
    for fill in itertools.product((M, X), repeat=len(gaps)):
        out = {k: list(v) for k, v in full.items()}
        for (k, i), v in zip(gaps, fill):
            out[k][i] = v
        yield out


def all_met(full):
    return sum(a == b == M for a, b in zip(full[A], full[B]))


def ends_are_right():
    @QUIET
    @given(groups())
    def t(g):
        counts = [all_met(f) for f in ways(g[0])]
        assert C.ends(g[0], (A, B)) == (min(counts), max(counts))
    t()


def answer_is_right():
    @QUIET
    @given(groups())
    def t(g):
        seen, ask = g
        over = {all_met(f) * 100 >= ask.share * len(seen[A]) for f in ways(seen)}
        numbers = C.HOLDS if over == {True} else C.FAILS if over == {False} else C.WAIT
        assert C.answer(seen, ask, C.NO) == C.FAILS, "the class said no"
        assert C.answer(seen, ask, C.YES) == numbers
        assert C.answer(seen, ask) == (C.WAIT if numbers == C.HOLDS and ask.ask_class else numbers), "nobody asked"
    t()


def one_more_is_right():
    @QUIET
    @given(groups(), st.sampled_from([A, B]))
    def t(g, look):
        seen, ask = g
        n = len(seen[A])
        found = {C.numbers_say(*C.ends(f, (A, B)), n, ask.share) for f in ways(seen, look)}
        said = C.one_more(seen, ask, look)
        assert said <= found and {C.HOLDS, C.FAILS} & found == {C.HOLDS, C.FAILS} & said
    t()


def looking_keeps():
    @QUIET
    @given(groups(), st.randoms(use_true_random=False))
    def t(g, rnd):
        seen, ask = g
        low, high = C.ends(seen, (A, B))
        for f in ways(seen):
            part = {k: [v if s is U and rnd.random() < .5 else s for v, s in zip(f[k], seen.get(k, [U] * len(f[k])))] for k in f}
            lo, hi = C.ends(part, (A, B))
            assert low <= lo <= hi <= high
            before = C.answer(seen, ask, C.YES)
            assert before == C.WAIT or C.answer(part, ask, C.YES) == before
    t()


def words_are_there():
    ask = C.Ask("move on", (A, B), Fraction(50), True)
    seen = {A: [M, M, X, U, U], B: [M, U, M, M, X]}
    text = "\n".join(C.report(seen, ask, "a made-up class"))
    for w in ("HOLD BACK", "a made-up class, all 5 of them", "at least 1 of 5 (20 in 100), at most 3 of 5 (60 in 100)", "nobody asked", "cannot fill this in",
              "made up", "next-day, for the 2 not looked at: it could settle the numbers under your bar", "elsewhere, for the 1 not looked at: it could settle the numbers under your bar"):
        assert w in text, w
    far = "\n".join(C.report(seen, C.Ask("move on", (A, B), Fraction(90), True), "a made-up class"))
    assert "DOESN'T HOLD" in far and far.count("nothing. Whatever they do") == 2 and "asking the class: not this answer" in far
    no = "\n".join(C.report({A: [M] * 5, B: [M] * 5}, ask, "a made-up class", C.NO, "three pupils"))
    assert "DOESN'T HOLD" in no and "said no" in no and "by three pupils" in no
    waits = "\n".join(C.report({A: [M] * 5, B: [M] * 5}, ask, "a made-up class"))
    assert "HOLD BACK" in waits and "is all that is missing" in waits


STATEMENTS = (ends_are_right, answer_is_right, one_more_is_right, looking_keeps, words_are_there)
REAL = {k: getattr(C, k) for k in ("ends", "answer", "report")}


def rows(seen, looks):
    n = len(next(iter(seen.values())))
    return [[seen[k][i] if k in seen else U for k in looks] for i in range(n)]


def looked_passes_for_all(seen, looks):
    r = [x for x in rows(seen, looks) if U not in x]
    met, n = sum(all(v == M for v in x) for x in r), len(rows(seen, looks))
    return (round(met * n / len(r)),) * 2 if r else (0, n)


def missing_is_nought(seen, looks):
    return (sum(all(v == M for v in x) for x in rows(seen, looks)),) * 2


def missing_is_met(seen, looks):
    return (sum(X not in x for x in rows(seen, looks)),) * 2


def shares_multiplied(seen, looks):
    r = rows(seen, looks)
    low = high = Fraction(len(r))
    for column in zip(*r):
        low, high = low * column.count(M) / len(r), high * (len(r) - column.count(X)) / len(r)
    return int(low), int(high)


TWINS = {  # name: (what is broken, the broken form)
    "those looked at pass for all": ("ends", looked_passes_for_all),
    "a look that is missing counts as missed": ("ends", missing_is_nought),
    "a look that is missing counts as met": ("ends", missing_is_met),
    "shares multiplied, as if misses had nothing to do with each other": ("ends", shares_multiplied),
    "the class's no counts as a yes": ("answer", lambda s, a, c=C.NOBODY: REAL["answer"](s, a, C.YES if c == C.NO else c)),
    "the class's no counts only if a yes was asked for": ("answer", lambda s, a, c=C.NOBODY: REAL["answer"](s, a, c if a.ask_class or c != C.NO else C.NOBODY)),
    "nobody asked counts as a yes": ("answer", lambda s, a, c=C.NOBODY: REAL["answer"](s, a, C.YES if c == C.NOBODY else c)),
    "nobody asked counts as a no": ("answer", lambda s, a, c=C.NOBODY: REAL["answer"](s, a, C.NO if c == C.NOBODY else c)),
    "the report leaves out who was not looked at": ("report", lambda *a, **k: [x for x in REAL["report"](*a, **k) if "all 5 of them" not in x]),
}


def test_statements():
    for s in STATEMENTS:
        s()


def test_broken_twins():
    for name, (what, broken) in TWINS.items():
        setattr(C, what, broken)
        try:
            caught = []
            for s in STATEMENTS:
                try:
                    s()
                except AssertionError:
                    caught.append(s.__name__)
        finally:
            setattr(C, what, REAL[what])
        assert caught, f"not caught: {name}"


def test_no_bar_of_ours():
    full = ["--decision", "move on", "--looks", A, "--share", "60", "--right", "4", "--ask-class"]

    def refused(argv):
        with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
            try:
                return C.main(argv) != 0
            except SystemExit as e:
                return e.code != 0
    for i, size in ((0, 2), (2, 2), (4, 2), (6, 2), (8, 1)):
        assert refused(full[:i] + full[i + size:]), f"went on without {full[i]}"
    assert refused(full + ["--class-says", "yes"]), "a yes from nobody"
    for bad in (("", (A,), 50), ("x", (), 50), ("x", (A, A), 50), ("x", (A,), 0), ("x", (A,), 101)):
        try:
            C.Ask(bad[0], bad[1], Fraction(bad[2]), True)
        except ValueError:
            continue
        raise AssertionError(bad)
    for seen in ({A: [M, M], B: [M]}, {A: []}, {}, {A: [.5]}):
        try:
            C.size_of(seen)
        except ValueError:
            continue
        raise AssertionError(seen)


def test_the_run_is_untouched():
    W = T.simulator()
    W.N_LEARNERS = 60

    def school(report):
        w = W.build(7)
        for day in range(12):
            W.school_day(w)
            if report and day in (4, 11):
                seen = C.looks_at(W, w, 0, C.LOOKS, 3, looked=70)
                assert all(len(v) == 60 and v.count(U) == 18 for v in seen.values())
                assert seen == C.looks_at(W, w, 0, C.LOOKS, 3, looked=70), "asked twice, it says two things"
                C.report(seen, C.Ask("certify", C.LOOKS, Fraction(60), True), "a made-up school")
        return T.records(w)
    plain, reported = school(False), school(True)
    assert plain == reported, [k for k in plain if plain[k] != reported.get(k)][:5]
    w = W.build(7)
    before = T.records(w)
    W.test_score(w, 0, 5, comps=[0])          # the same look taken on the run itself: the comparison can see that
    assert T.records(w) != before


if __name__ == "__main__":
    os.chdir(ROOT)
    for t in (test_statements, test_broken_twins, test_no_bar_of_ours, test_the_run_is_untouched):
        t()
        print("PASS", t.__name__, flush=True)
