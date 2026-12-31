"""tools/wire_check.py tells apart what must be handed on from one day to the next, in made-up worlds whose answer is known.

WORLDS   SCORE    nothing is behind a visit but how the last one went: every wire joins.
         GENERAL  a level that is the learner's own and the same on every skill: the day's score is too thin, the blind level joins.
         SKILL    a level of its own on every skill: only the level that knows earlier visits joins.
         BOTH     half of the one and half of the other: again only the level that knows earlier visits joins.
SHAPES   the same worlds with fewer learners, with nearly everything right, and with visits spread unevenly over learners and days.
         The answers follow from how a world is made and were written down before any of these was run. Rule: in the usual shape every word is
         right; in the others no word is ever the opposite of the right one, and two of three draws are right throughout.
FEW      too few learners, too few classes, nobody who came back twice, or nothing but right answers: nothing is told, and no word is given.
TWINS    each is a mistake that somebody could make in the tool; the world named beside it has to come out wrong.
PEEK     answers that were not known yet, and answers of the learners held against the maps, move no map and no forecast.
WORDS    the rule for the three words on made-up ranges. Where both JOINS and DOESN'T JOIN fit, JOINS wins and the report says why.
WHOM     the report says how many of the log's learners it is about; rows without a name are refused, since they are not one learner.
LOGS     a CSV file gives what the columns give; what doesn't fit is refused; a finished run is read as it is and not changed.

The tool was tried out on draws 0 to 5 of the first three worlds in the usual shape. No draw and no other shape here was used for that.

    python3 checks/test_wire_check.py
"""
import contextlib
import io
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import numpy as np  # noqa: E402
import wire_check as C  # noqa: E402

J, N = C.JOINS, C.NOT
ANSWERS = {"score": (J, J, J), "general": (N, J, J), "skill": (N, N, J), "both": (N, N, J)}
SHAPES = {"fewer learners": {"learners": 350}, "nearly all right": {"middle": 1.7}, "uneven visits": {"uneven": True, "learners": 900}}


def world(kind, draw, learners=700, skills=12, visits=5, middle=.6, uneven=False):
    """learner, skill, day, right. Each visit has 2 to 6 answers and waits run from 2 to 35 days. Uneven: 1 to 9 visits and 1 to 8 answers,
    many for some learners and few for others."""
    r = np.random.default_rng([draw, 7])
    shape, ease = (learners, skills), r.normal(middle, .5, skills)
    general, own, state = np.repeat(r.normal(0, 1.1, (learners, 1)), skills, 1), r.normal(0, 1.1, shape), r.normal(0, 1, shape)
    level = {"general": general, "skill": own, "both": (general + own) / 2 ** .5}.get(kind)
    day, rows = r.integers(0, 4, shape), []
    busy = r.random((learners, 1))
    last = (1 + 9 * busy * r.random(shape)).astype(int) if uneven else np.full(shape, visits)
    for v in range(last.max()):
        n = np.where(v < last, 1 + r.binomial(7, .1 + .7 * busy, shape) if uneven else r.integers(2, 7, shape), 0)
        right, usual = np.zeros(shape), np.zeros(shape)
        p, plain = C_sig(ease + (state if level is None else level)), C_sig(ease)
        for q in range(n.max()):
            y, on = r.random(shape) < p, q < n
            u, s = np.nonzero(on)
            rows.append(np.c_[u, s, day[u, s], y[u, s], np.full(len(u), q)])
            right, usual = right + y * on, usual + plain * on
        state = 5 * (right - usual) / (n + 4)
        day = day + r.choice([2, 5, 9, 14, 25, 35], p=[.25, .25, .15, .1, .15, .1], size=shape)
    rows = np.concatenate(rows)
    return rows[np.lexsort((rows[:, 4], rows[:, 2]))][:, :4].T


def C_sig(x):
    return 1 / (1 + np.exp(-x))


def words(kind, draw, **shape):
    got = C.check(C.visits(*world(kind, draw, **shape)))
    return tuple(got[w]["word"] if w in got else C.OPEN for w in C.WIRES), got


def test_worlds():
    for kind, answer in ANSWERS.items():
        for draw in (11, 12, 13):
            said, got = words(kind, draw)
            assert said == answer, (kind, draw, said, {w: got[w]["distance"] for w in C.WIRES})


def test_other_shapes():
    opposite = {J: N, N: J}
    for name, shape in SHAPES.items():
        for kind, answer in ANSWERS.items():
            right = 0
            for draw in (21, 22, 23):
                said, got = words(kind, draw, **shape)
                assert all(a != opposite[b] for a, b in zip(said, answer)), (name, kind, draw, said, {w: got.get(w) for w in C.WIRES})
                right += said == answer
            assert right >= 2, (name, kind, right)


def test_few_classes_are_enough():
    """From 20 classes on, every group that is left out in turn is there, so the ranges are finite."""
    u, s, d, y = world("skill", 17)
    for classes in (20, 27, 39, 40):
        got = C.check(C.visits(u, s, d, y, u % classes))
        assert all(np.isfinite(got[w]["distance"]).all() for w in C.WIRES), classes
        assert got["day's score"]["word"] == N, classes


def test_nothing_can_be_told():
    u, s, d, y = world("skill", 14)
    few, twice = u < 40, np.zeros(len(u), bool)
    seen = {}
    for i, key in enumerate(zip(u, s, d)):
        days = seen.setdefault(key[:2], [])
        if key[2] not in days:
            days.append(key[2])
        twice[i] = len(days) <= 2
    for name, log in {"few learners": (u[few], s[few], d[few], y[few]), "all right": (u, s, d, y * 0 + 1), "ten classes": (u, s, d, y, u // 70),
                      "nobody came back twice": (u[twice], s[twice], d[twice], y[twice])}.items():
        got = C.check(C.visits(*log))
        text = "\n".join(C.lines(got, name, False))
        assert C.WIRES[0] not in got and "NOTHING CAN BE TOLD" in text and not any(x in text for x in (J, N)), name
    assert got["wholes"] == 0


REAL = {k: getattr(C, k) for k in ("wires", "earlier", "foretell")}


def swapped(**change):
    """The wires, some of them holding what another one carries."""
    def wires(V, learn):
        cells, q = REAL["wires"](V, learn)
        return {w: cells[change.get(w.split()[0], w)] for w in cells}, q
    return wires


def forgets(V, x):
    here, others = REAL["earlier"](V, x)
    return 0 * here, others


def whole_histories(V, cell, learn, short_first, short_then):
    """From A to C learned from whole histories: nothing has to get across day B."""
    a = np.flatnonzero(learn & np.r_[V["again"][1:], False] & np.r_[V["again"][2:], False, False])
    return C.mean_by(cell[a], V["first"][a + 2])


def one_map(V, cell, learn, short_first, short_then):
    """The third day foretold as if it were the second."""
    a = np.flatnonzero(learn[:-1] & V["again"][1:])
    return C.mean_by(cell[a], V["first"][a + 1])


TWINS = {  # name: (what is broken, the broken form, the world that has to catch it)
    "the blind level knows earlier visits": ("wires", swapped(blind="whole level"), "skill"),
    "the day's score carries other skills": ("wires", swapped(**{"day's": "blind level"}), "general"),
    "the whole level forgets earlier visits": ("earlier", forgets, "skill"),
    "the maps are learned from whole histories": ("foretell", whole_histories, "skill"),
    "day B is left out": ("foretell", one_map, "score"),
}


def test_broken_twins():
    for name, (what, broken, kind) in TWINS.items():
        setattr(C, what, broken)
        try:
            said, _ = words(kind, 11)
        finally:
            setattr(C, what, REAL[what])
        assert said != ANSWERS[kind], f"not caught: {name}"


def test_no_peeking():
    V = C.visits(*world("skill", 15))
    learn = V["u"] % 2 == 0
    whole = np.r_[V["again"][1:], False] & np.r_[V["again"][2:], False, False]
    start = np.array([V["day"][V["u"] == u].min() for u in range(V["u"].max() + 1)])[V["u"]]
    a = np.flatnonzero(whole & ~learn & ~V["again"] & (V["day"] == start))     # a learner's very first day: nothing before it to know
    assert len(a) > 50
    other = {k: v.copy() for k, v in V.items()}
    later = ~learn & (V["day"] > start)                                        # everything that these learners do afterwards, turned round
    other["first"][later], other["right"][later] = 1 - V["first"][later], V["n"][later] - V["right"][later]
    (c0, q0), (c1, q1) = C.wires(V, learn), C.wires(other, learn)
    assert np.array_equal(q0[a], q1[a])
    for w in C.WIRES:
        assert np.array_equal(c0[w][a], c1[w][a]), "an answer that was not known yet moved what is handed on"
        for waits in ((True, True), (True, False), (False, True), (False, False)):
            assert np.array_equal(C.foretell(V, c0[w], learn, *waits), C.foretell(other, c1[w], learn, *waits)), "the other half moved a map"


def test_words():
    for (distance, overall), answer in {((-3, 4), (-1, 1)): J, ((-5, 5), (-5, 5)): J, ((2, 4), (-1, 1)): J, ((2, 6), (-1, 1)): N, ((-9, -2), (-1, 1)): N,
                                        ((1, 6), (-1, 1)): C.OPEN, ((-6, 6), (0, 0)): C.OPEN, ((-1, 1), (3, 7)): N, ((np.nan, np.nan), (0, 0)): C.OPEN,
                                        ((-np.inf, np.inf), (0, 0)): C.OPEN}.items():
        got = C.word(np.array([(0, *distance), (0, *overall)], float), 5.0)
        assert got == answer, (distance, overall, got)


def whom_it_is_about():
    u, s, d, y = world("general", 18, learners=200)
    once = np.arange(1000)
    got = C.check(C.visits(np.r_[u, 5000 + once], np.r_[s, 0 * once], np.r_[d, 0 * once], np.r_[y, 0 * once]))
    text = "\n".join(C.lines(got, "a log", False))
    assert "200 of 1200 learners came back twice" in text and "nothing about the other 1000 learners" in text and "everybody" not in text, text
    assert "nothing about" not in "\n".join(C.lines(C.check(C.visits(u, s, d, y)), "a log", False))


def nameless_are_refused():
    u, s, d, y = world("general", 18, learners=200)
    names, steps = u.astype(int).astype(str).astype(object), s.astype(int).astype(str).astype(object)
    for nothing in ("", "  ", None, float("nan")):
        for what in ("learner", "step", "class"):
            x = {"learner": names.copy(), "step": steps.copy(), "class": names.copy()}
            x[what][u < 60] = nothing
            try:
                C.visits(x["learner"], x["step"], d, y, x["class"])
            except ValueError as e:
                assert f"{int((u < 60).sum())} rows have no {what}" in str(e), e
            else:
                raise AssertionError(f"rows without a {what} went through")


def both_words_fit():
    for (distance, overall), says in {((2, 4), (-1, 1)): True, ((-1, 1), (-4, -2)): True, ((1, 4), (-1, 1)): False, ((-1, 1), (-1, 1)): False}.items():
        ranges = {"distance": (0, *distance), "overall": (0, *overall)}
        got = {w: {**ranges, "word": C.word(np.array(list(ranges.values()), float), 5.0)} for w in C.WIRES} | {
            "learners": 1, "in the log": 1, "wholes": 1, "within": 5.0, "apart": 1.0}
        text = "\n".join(C.lines(got, "a log", False))
        assert text.count(J) == 3 and ("less than the 5 points you let pass" in text) == says, text


OF_WORDS = {"word": C.word, "nameless": C.nameless, "lines": C.lines}
SMALL_TWINS = {  # name: (what is broken, the broken form, the statement that has to catch it)
    "DOESN'T JOIN is asked first": ("word", lambda r, within: N if any(a > within / 3 or b < -within / 3 for _, a, b in r) else OF_WORDS["word"](r, within), both_words_fit),
    "learners without a name are one": ("nameless", lambda x: 0, nameless_are_refused),
    "a blank is a name": ("nameless", lambda x: sum(v == "" for v in np.asarray(x).tolist()), nameless_are_refused),
    "nobody hears whom it is about": ("lines", lambda *a: [x for x in OF_WORDS["lines"](*a) if "came back twice" not in x], whom_it_is_about),
    "a small miss is passed over": ("lines", lambda *a: [x for x in OF_WORDS["lines"](*a) if "you let pass" not in x], both_words_fit),
}


def test_whom_and_why():
    for statement in (whom_it_is_about, nameless_are_refused, both_words_fit):
        statement()
    for name, (what, broken, statement) in SMALL_TWINS.items():
        setattr(C, what, broken)
        try:
            statement()
        except AssertionError:
            continue
        finally:
            setattr(C, what, OF_WORDS[what])
        raise AssertionError(f"not caught: {name}")


def test_logs():
    u, s, d, y = (x[:6000] for x in world("general", 16))
    with tempfile.TemporaryDirectory() as folder:
        def file(text):
            p = Path(folder) / "log.csv"
            p.write_text(text)
            return str(p)
        head = "learner,step,day,right\n"
        good = head + "".join(f"L{a:.0f},s{b:.0f},{c:.0f},{e:.0f}\n" for a, b, c, e in zip(u, s, d, y))
        V, W = C.read_csv(file(good)), C.visits([f"L{a:.0f}" for a in u], [f"s{b:.0f}" for b in s], d, y)
        assert all(np.array_equal(V[k], W[k]) for k in V)
        for bad, says in ((good.replace("right", "score", 1), "needs the columns"), (head + "A,x,1,2\n", "1 or 0"), (head + "A,x,1.5,1\n", "whole number"), (head, "empty"),
                          ("learner,step,day,right,class\nA,x,1,1,p\nA,x,2,1,q\n", "more than one class")):
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = C.main([file(bad)])
            assert code == 2 and says in out.getvalue(), (says, out.getvalue())


def test_a_finished_run():
    import try_part as T
    W = T.simulator()
    W.N_LEARNERS = 60
    w = W.build(3)
    for _ in range(8):
        W.school_day(w)
    before = T.records(w)
    who, step, day, right, cls = C.log_of(W, w)
    assert T.records(w) == before
    log = W.logs(w)
    one = log["comp"] >= 0
    helped = log["help"][one] > 0
    assert len(who) == len(cls) == one.sum() and set(day) <= {W.calendar(d) for d in range(8)} and max(day) == W.calendar(7)
    assert helped.any() and not right[helped].any() and right.sum() == (log["correct"][one] & ~helped).sum()


if __name__ == "__main__":
    os.chdir(ROOT)
    for t in (test_worlds, test_other_shapes, test_few_classes_are_enough, test_nothing_can_be_told, test_broken_twins, test_no_peeking, test_words, test_whom_and_why, test_logs, test_a_finished_run):
        t()
        print("PASS", t.__name__, flush=True)
