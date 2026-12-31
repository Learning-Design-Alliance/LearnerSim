"""tools/claim_report.py says what the looks support, for the whole group, and touches no run.

ENDS      "at least" and "at most" are the smallest and largest number who meet every look over ALL ways in which those not looked at could
          have done. Worked out by trying every way.
ANSWER    a way passes if EACH look reaches its own bar and all together reach theirs. HOLDS if every way passes, DOESN'T HOLD if none
          does, HOLD BACK otherwise. A class's no ends it; "nobody asked" is no yes.
ONE CLASS an answer covers the class it was asked of. One class of eight says yes: HOLD BACK of the school, and it may be said of that class.
          One of eight says no: DOESN'T HOLD of the school, by name, and it may still be said of another. If nobody knows who is in which
          class, an answer covers nobody.
PLACED    a no that fits no class here, or two, holds the claim back and the nearest name is printed; a yes that fits none counts for nothing.
          A class is known with its school.
NUMBERS   a share under its bar is never printed as if it had reached it; few learners are called few.
ONE MORE  a look is said to be able to settle it exactly if some way of filling in that look alone does.
KEEPS     looking at more learners never moves an end outwards and never turns a settled answer round.
WEAK LOOK 75, 90 and 90 in 100 with bars of 80 each and 51 together: DOESN'T HOLD, and the report names the look.
ONE GROUP a record is tied to its group: a look with fewer entries than the group is refused, and nothing takes loose shares or ends.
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

QUIET = settings(max_examples=250, deadline=None, derandomize=True, database=None, report_multiple_bugs=False, suppress_health_check=list(HealthCheck))
A, B = "next-day", "elsewhere"
M, X, U = C.MET, C.MISSED, C.NOT_LOOKED


@st.composite
def groups(draw):
    n = draw(st.integers(1, 4))
    one = st.lists(st.sampled_from([M, X, U]), min_size=n, max_size=n)
    seen = {A: draw(one)}
    if draw(st.booleans()):
        seen[B] = draw(one)           # else that look was never taken
    bar = st.sampled_from([1, 25, 33, 50, 60, 75, 100]).map(Fraction)
    return seen, C.Ask("move on", ((A, draw(bar)), (B, draw(bar))), draw(bar), draw(st.booleans()))


def rec(seen):
    n = len(next(iter(seen.values())))
    return C.Record("a made-up class", n, tuple(seen.items()), ("a",) * n)


def said(says, of="a", by="three pupils"):
    return (C.Said(of, says, by),)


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


def passes(full, ask):
    n, bars = len(full[A]), dict(ask.bars)
    return all(full[k].count(M) * 100 >= bars[k] * n for k in (A, B)) and all_met(full) * 100 >= ask.together * n


def ends_are_right():
    @QUIET
    @given(groups())
    def t(g):
        counts = [all_met(f) for f in ways(g[0])]
        assert rec(g[0]).ends((A, B)) == (min(counts), max(counts))
    t()


def answer_is_right():
    @QUIET
    @given(groups())
    def t(g):
        seen, ask = g
        over = {passes(f, ask) for f in ways(seen)}
        numbers = C.HOLDS if over == {True} else C.FAILS if over == {False} else C.WAIT
        assert C.answer(rec(seen), ask, said(C.NO)) == C.FAILS, "the class said no"
        assert C.answer(rec(seen), ask, said(C.YES)) == numbers
        assert C.answer(rec(seen), ask) == (C.WAIT if numbers == C.HOLDS and ask.ask_class else numbers), "nobody asked"
    t()


def one_more_is_right():
    @QUIET
    @given(groups(), st.sampled_from([A, B]))
    def t(g, look):
        seen, ask = g
        found = {C.numbers_say(rec(f), ask) for f in ways(seen, look)}
        said = C.one_more(rec(seen), ask, look)
        assert said <= found and {C.HOLDS, C.FAILS} & found == {C.HOLDS, C.FAILS} & said
    t()


def looking_keeps():
    @QUIET
    @given(groups(), st.randoms(use_true_random=False))
    def t(g, rnd):
        seen, ask = g
        low, high = rec(seen).ends((A, B))
        for f in ways(seen):
            part = {k: [v if s is U and rnd.random() < .5 else s for v, s in zip(f[k], seen.get(k, [U] * len(f[k])))] for k in f}
            lo, hi = rec(part).ends((A, B))
            assert low <= lo <= hi <= high
            before = C.answer(rec(seen), ask, said(C.YES))
            assert before == C.WAIT or C.answer(rec(part), ask, said(C.YES)) == before
    t()


def words_are_there():
    ask = C.Ask("move on", ((A, Fraction(50)), (B, Fraction(50))), Fraction(50), True)
    seen = {A: [M, M, X, U, U], B: [M, U, M, M, X]}
    text = "\n".join(C.report(rec(seen), ask))
    for w in ("HOLD BACK", "a made-up class, all 5 of them", "at least 1 of 5 (20 in 100), at most 3 of 5 (60 in 100)", "at most: next-day and all together", "nobody asked", "cannot fill this in",
              "made up", "next-day, for the 2 not looked at: it could settle the numbers under one of your bars", "elsewhere, for the 1 not looked at: it could settle the numbers under one of your bars"):
        assert w in text, w
    far = "\n".join(C.report(rec(seen), C.Ask("move on", ((A, Fraction(50)), (B, Fraction(50))), Fraction(90), True)))
    assert "DOESN'T HOLD" in far and far.count("nothing. Whatever they do") == 2 and "asking the class: not this answer" in far
    no = "\n".join(C.report(rec({A: [M] * 5, B: [M] * 5}), ask, said(C.NO)))
    assert "DOESN'T HOLD" in no and "said no" in no and "by three pupils" in no
    waits = "\n".join(C.report(rec({A: [M] * 5, B: [M] * 5}), ask))
    assert "HOLD BACK" in waits and "is all that is missing" in waits


def one_class_speaks_for_itself():
    eight = tuple("12345678")
    school = C.Record("a made-up school", 80, ((A, (M,) * 80),), sum(((c,) * 10 for c in eight), ()))
    need, dont = (C.Ask("move on", ((A, Fraction(80)),), Fraction(80), x) for x in (True, False))
    for ask in (need, dont):
        # each class says yes, no, both, or wasn't asked: every way for two classes, the other six all alike
        for rest, one, two in itertools.product(((), (C.YES,)), ((), (C.YES,), (C.NO,), (C.YES, C.NO)), ((), (C.YES,), (C.NO,))):
            told = tuple(C.Said(c, x, "pupils") for c, got in zip(eight, (one, two) + (rest,) * 6) for x in got)
            right = C.FAILS if C.NO in one + two else C.HOLDS if not ask.ask_class or (rest and one and two) else C.WAIT
            assert C.answer(school, ask, told) == right, (one, two, rest)
    yes, no = said(C.YES, "3"), said(C.NO, "3")
    text = "\n".join(C.report(school, need, yes))
    assert C.answer(school, need, yes) == C.WAIT and "not every class was asked" in text and "in 7 of 8 classes (1, 2, 4, 5, 6, 7, 8)" in text and "class 3, by three pupils" in text
    assert C.answer(school.only("3"), need, yes) == C.HOLDS and "class 3 only, all 10 of them" in "\n".join(C.report(school.only("3"), need, yes))
    text = "\n".join(C.report(school, need, no))
    assert "said no, in class 3." in text and "Of the other classes it may still be said" in text
    assert C.answer(school.only("4"), dont, no) == C.HOLDS and "Told and not counted: class 3 says no" in "\n".join(C.report(school.only("4"), dont, no))
    unknown = C.Record("a made-up school", 80, school.seen)
    assert C.answer(unknown, need, yes) == C.answer(unknown, dont, no) == C.WAIT and C.answer(unknown, dont, yes) == C.HOLDS, "nobody knows whom that answer covers"
    assert "nobody knows whom an answer would cover" in "\n".join(C.report(unknown, need, yes))
    partly = C.Record("a made-up class", 80, school.seen, ("3",) * 79 + (None,))
    assert C.answer(partly, need, yes) == C.WAIT and "Of 1 learners nobody knows the class" in "\n".join(C.report(partly, need, yes))
    for bad in ((None, C.YES, "x"), ("3", "maybe", "x"), ("3", C.YES, " ")):
        try:
            C.Said(*bad)
        except ValueError:
            continue
        raise AssertionError(bad)


def a_no_is_never_lost():
    need, dont = (C.Ask("move on", ((A, Fraction(80)),), Fraction(80), x) for x in (True, False))

    def group(*classes, met=M, schools=()):
        return C.Record("a made-up group", 10 * len(classes), ((A, (met,) * 10 * len(classes)),), sum(((c,) * 10 for c in classes), ()), sum(((c,) * 10 for c in schools), ()))
    for here, given, near in (("1", "1 ", "'1'"), (3, "3", "3"), ("3", 3, "'3'"), ("Blue", "blue", "'Blue'"), ("7b", "7B", "'7b'"), ("Oak", "Oka", "'Oak'")):
        for ask in (need, dont):
            r, no, yes = group(here), said(C.NO, given), said(C.YES, given)
            text = "\n".join(C.report(r, ask, said(C.YES, here) + no))
            assert C.answer(r, ask, said(C.YES, here) + no) == C.answer(r, ask, no) == C.WAIT, (here, given)
            assert f"NOT PLACED: class {given!r} says no" in text and f"The nearest name here is {near}." in text and "Find out whose it is" in text, text
            assert C.answer(r, ask, yes) == C.answer(r, ask) and "counts for nothing" in "\n".join(C.report(r, ask, yes)), "a yes that fits no class counted"
            assert C.answer(group(here, met=X), ask, no) == C.FAILS, "the numbers alone end it"
    assert "No name here is like it. Here are: 1, 2" in "\n".join(C.report(group("1", "2"), dont, said(C.NO, "Green")))
    # two schools, each with a class 3
    two = group("3", "3", "4", schools=("north", "south", "south"))
    of = lambda says, school, name="3": (C.Said(name, says, "Ann", school),)  # noqa: E731
    everyone = of(C.YES, "north") + of(C.YES, "south") + of(C.YES, "south", "4")
    assert C.answer(two, need, everyone) == C.HOLDS and C.answer(two, need, everyone[:1] + everyone[2:]) == C.WAIT
    assert C.answer(two, need, of(C.YES, None) + everyone[2:]) == C.WAIT, "one yes covered the class 3 of both schools"
    text = "\n".join(C.report(two, dont, of(C.NO, None)))
    assert C.answer(two, dont, of(C.NO, None)) == C.WAIT and "in more than one school: 3 of north, 3 of south" in text, text
    assert C.answer(two, dont, of(C.NO, "north")) == C.FAILS and "in class 3 of north" in "\n".join(C.report(two, dont, of(C.NO, "north")))
    north = two.only("3", "north")
    assert north.size == 10 and C.answer(north, need, of(C.YES, "north") + of(C.NO, "south")) == C.HOLDS and C.answer(north, dont, of(C.NO, None)) == C.WAIT
    assert "names no school" in "\n".join(C.report(group("3"), need, said(C.YES, "3"), False)) and "names no school" not in "\n".join(C.report(two, need, everyone, False))
    for wrong in (lambda: two.only("3"), lambda: two.only("5"), lambda: group("3", "4", schools=("north", None))):
        try:
            wrong()
        except ValueError:
            continue
        raise AssertionError("went on without knowing which school")


def numbers_show_it():
    @QUIET
    @given(st.integers(1, 900), st.integers(0, 900), st.sampled_from(["80", "79.6", "50", "33.4", "100"]).map(Fraction))
    def t(n, k, bar):
        k = min(k, n)
        assert (Fraction(C.share(k, n, bar)) >= bar) == (100 * k >= bar * n) and abs(Fraction(C.share(k, n, bar)) - Fraction(100 * k, n)) <= Fraction(1, 2)
    t()
    ask = C.Ask("move on", ((A, Fraction(80)),), Fraction(80), False)
    text = "\n".join(C.report(rec({A: [M] * 239 + [X] * 61}), ask))
    assert "79.7 to 79.7 in 100" in text and "239 of 300 (79.7 in 100)" in text and "80 to 80" not in text and "few" not in text.split("What this leaves out")[0], text
    assert "They are few: one learner more or less makes 33 in 100" in "\n".join(C.report(rec({A: [M] * 3}), ask))


def a_weak_look_counts():
    three = C.LOOKS
    seen = {k: [M] * m + [X] * (100 - m) for k, m in zip(three, (75, 90, 90))}
    ask = C.Ask("certify", tuple((k, Fraction(80)) for k in three), Fraction("51.2"), False)
    text = "\n".join(C.report(rec(seen), ask))
    assert rec(seen).ends(three) == (75, 75) and C.answer(rec(seen), ask) == C.FAILS and "had met every look: next-day. One is enough" in text
    assert C.answer(rec(seen), C.Ask("certify", tuple((k, Fraction(75)) for k in three), Fraction("51.2"), False)) == C.HOLDS
    # and the other way round: each look reaches its bar, and those who miss are other learners each time
    apart = {A: [X] * 20 + [M] * 80, B: [M] * 80 + [X] * 20}
    assert C.answer(rec(apart), C.Ask("move on", ((A, Fraction(80)), (B, Fraction(80))), Fraction(64), False)) == C.FAILS


def one_group():
    for size, seen in ((5, {A: [M, M, X]}), (3, {A: [M, M, X], B: [M]}), (2, {A: [M, .5]}), (0, {A: []})):
        try:
            C.Record("a made-up class", size, tuple(seen.items()))
        except ValueError:
            continue
        raise AssertionError((size, seen))
    r = rec({A: [M, U, U, U]})
    text = "\n".join(C.report(r, C.Ask("stop", ((A, Fraction(80)),), Fraction(80), False)))
    assert "25 to 100 in 100" in text and "HOLD BACK" in text and "all 4 of them" in text
    try:
        r.size = 1
    except AttributeError:
        return
    raise AssertionError("a record could be told that its group is another")


STATEMENTS = (ends_are_right, answer_is_right, one_more_is_right, looking_keeps, one_class_speaks_for_itself, a_no_is_never_lost, numbers_show_it, a_weak_look_counts, one_group, words_are_there)
REAL = {"ends": C.Record.ends, "answer": C.answer, "report": C.report, "each_bar": C.each_bar, "class_side": C.class_side, "place_of": C.place_of, "nearest": C.nearest, "share": C.share, "check": C.Record.__post_init__}
WHERE = {"ends": (C.Record, "ends"), "check": (C.Record, "__post_init__")}


def rows(record, looks):
    return list(zip(*(record.of(k) for k in looks)))


def any_size(self):
    object.__setattr__(self, "schools", (None,) * len(self.classes))
    object.__setattr__(self, "seen", tuple((k, tuple(v)) for k, v in self.seen))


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


def looks_make_up(record, ask):
    """Only the joint bar is held."""
    return REAL["each_bar"](record, ask)[-1:]


def side(change):
    """The class's side, with what was said changed beforehand. change: (record, told) -> told"""
    return lambda record, told: REAL["class_side"](record, change(record, told))


def everybody(record, told):
    """One answer speaks for all."""
    return tuple(C.Said(c, x.says, x.by) for x in told for c in dict.fromkeys(record.classes) if c is not None)


def most_of_them(record, told):
    """A no is outvoted."""
    out = REAL["class_side"](record, told)
    return (C.HOLDS if len(out[1]) > len(out[2]) + len(out[3]) else C.WAIT if out[0] == C.FAILS and len(out[1]) else out[0], *out[1:])


def unknown_is_covered(record, told):
    out = REAL["class_side"](record, told)
    return (C.HOLDS if out[1] and not out[2] and not out[3] else C.HOLDS if told and not any(out[1:4]) else out[0], *out[1:])


TWINS = {  # name: (what is broken, the broken form)
    "those looked at pass for all": ("ends", looked_passes_for_all),
    "a look that is missing counts as missed": ("ends", missing_is_nought),
    "a look that is missing counts as met": ("ends", missing_is_met),
    "shares multiplied, as if misses had nothing to do with each other": ("ends", shares_multiplied),
    "a strong look makes up for a weak one": ("each_bar", looks_make_up),
    "each look alone, never all together": ("each_bar", lambda r, a: REAL["each_bar"](r, a)[:-1]),
    "ends of those looked at beside the size of all": ("check", any_size),
    "one class of eight speaks for all": ("class_side", side(everybody)),
    "most classes are enough": ("class_side", most_of_them),
    "an answer covers learners whose class nobody knows": ("class_side", unknown_is_covered),
    "a class's no counts as a yes": ("class_side", side(lambda r, told: tuple(C.Said(x.of, C.YES, x.by) for x in told))),
    "a class's no counts only if a yes was asked for": ("answer", lambda r, a, told=(): REAL["answer"](r, a, tuple(x for x in told if a.ask_class or x.says == C.YES))),
    "nobody asked counts as a yes": ("class_side", side(lambda r, told: told + tuple(C.Said(c, C.YES, "nobody") for c in set(r.classes) - {None} - {x.of for x in told}))),
    "nobody asked counts as a no": ("class_side", side(lambda r, told: told + tuple(C.Said(c, C.NO, "nobody") for c in set(r.classes) - {None} - {x.of for x in told}))),
    "a no under another spelling is lost": ("class_side", side(lambda r, told: tuple(x for x in told if C.place_of(r, x) is not None))),
    "a no that can't be placed is lost where no yes was asked for": ("answer", lambda r, a, told=(): REAL["answer"](r, a, tuple(x for x in told if a.ask_class or C.place_of(r, x) is not None))),
    "a yes that can't be placed is taken for the nearest class": ("place_of", lambda r, x: REAL["place_of"](r, x) or (next((k for k in r.places() if k), None) if x.says == C.YES else None)),
    "a class is known without its school": ("place_of", lambda r, x: next((k for k in r.places() if k and k[1] == x.of), None) or REAL["place_of"](r, x)),
    "the nearest name isn't told": ("nearest", lambda r, x: "It fits none"),
    "a share is rounded onto its bar": ("share", lambda k, n, bar: f"{100 * k / n:.0f}"),
    "nobody hears that they are few": ("report", lambda *a, **k: [x for x in REAL["report"](*a, **k) if "They are few" not in x]),
    "the report leaves out who was not looked at": ("report", lambda *a, **k: [x for x in REAL["report"](*a, **k) if "all 5 of them" not in x]),
}


def test_statements():
    for s in STATEMENTS:
        s()


def test_broken_twins():
    for name, (what, broken) in TWINS.items():
        home, attribute = WHERE.get(what, (C, what))
        setattr(home, attribute, broken)
        try:
            caught = []
            for s in STATEMENTS:
                try:
                    s()
                except AssertionError:
                    caught.append(s.__name__)
        finally:
            setattr(home, attribute, REAL[what])
        assert caught, f"not caught: {name}"


def test_no_bar_of_ours():
    full = ["--decision", "move on", "--looks", A + "=60", "--together", "60", "--right", "4", "--ask-class"]

    def refused(argv):
        with contextlib.redirect_stderr(io.StringIO()), contextlib.redirect_stdout(io.StringIO()):
            try:
                return C.main(argv) != 0
            except SystemExit as e:
                return e.code != 0
    for i, size in ((0, 2), (2, 2), (4, 2), (6, 2), (8, 1)):
        assert refused(full[:i] + full[i + size:]), f"went on without {full[i]}"
    for x in ("yes", "1=yes", "1=yes: ", "=yes: pupils", "1=perhaps: pupils"):
        assert refused(full + ["--class-says", x]), "an answer from nobody, or of nobody"
    assert refused([A if x == A + "=60" else x for x in full]), "a look without a bar of its own"
    for decision, bars, together in (("", ((A, 50),), 50), ("x", (), 50), ("x", ((A, 50), (A, 60)), 50), ("x", ((A, 50),), 0), ("x", ((A, 101),), 50)):
        try:
            C.Ask(decision, tuple((k, Fraction(b)) for k, b in bars), Fraction(together), True)
        except ValueError:
            continue
        raise AssertionError((decision, bars, together))


def test_the_run_is_untouched():
    W = T.simulator()
    W.N_LEARNERS = 60

    def school(report):
        w = W.build(7)
        for day in range(12):
            W.school_day(w)
            if report and day in (4, 11):
                seen = C.looks_at(W, w, "a made-up school", 0, C.LOOKS, 3, looked=70)
                assert all(len(v) == 60 and v.count(U) == 18 for _, v in seen.seen)
                assert seen == C.looks_at(W, w, "a made-up school", 0, C.LOOKS, 3, looked=70), "asked twice, it says two things"
                C.report(seen, C.Ask("certify", tuple((k, Fraction(60)) for k in C.LOOKS), Fraction(60), True))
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
