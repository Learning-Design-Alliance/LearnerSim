"""Study days for a self-paced course (model/study_days.py): ten answers known beforehand, on made-up people.

    python3 checks/test_study_days.py            # all, about two minutes
    python3 checks/test_study_days.py 1 9 10     # some, by number (0: the numbers file and the answer)

Rows 2 to 7 follow from the rules by arithmetic. Each check is also run on a part broken on purpose and must then fail.
Shares are counted on enough people that chance moves them by a third of the stated error or less.
"""
import contextlib
import copy
import dataclasses
import hashlib
import os
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
MODEL = ROOT / "model"
os.environ["OVERRIDE"] = "N_LEARNERS=200"
sys.path[:0] = [str(MODEL), str(ROOT / "checks")]
os.chdir(MODEL)
import silent_stopping as SS  # noqa: E402
import study_days as SD  # noqa: E402

NO_FALL = dict(odds_after_1_day=1.0, odds_after_8_to_14_days=1.0, odds_after_15_to_28_days=1.0, odds_after_29_days=1.0)


@contextlib.contextmanager
def broken(where, name, value):
    old = getattr(where, name)
    setattr(where, name, value)
    try:
        yield
    finally:
        setattr(where, name, old)


def must_fail(check, where, name, value):
    with broken(where, name, value):
        try:
            check()
        except AssertionError:
            return
    raise RuntimeError(f"{check.__name__} still passes with {name} broken on purpose")


def near(got, want, error, what):
    assert abs(got - want) <= error, f"{what}: {got:.4f}, must be {want} within {error}"


def on(**k):
    return SD.load(switched_on=1, **k)


def after_silence(study, silent, within):
    """Of the times a person has just been away for exactly `silent` days, the share with a study day in the next `within`."""
    T, hit, all_ = study.shape[1], 0, 0
    c = np.pad(np.cumsum(study, 1), ((0, 0), (1, 0)))
    for t in range(T - silent - within):
        who = study[:, t] & (c[:, t + 1 + silent] == c[:, t + 1])
        all_ += who.sum()
        hit += (who & (c[:, t + 1 + silent + within] > c[:, t + 1 + silent])).sum()
    return hit / all_


def silent_share(study, length):
    """After a study day, the share with no study in the next `length` days."""
    return 1 - after_silence(study, 0, length)


# ---------------------------------------------------------------- 0: the file and the answer

def test_file():
    s = SD.load()
    assert s.switched_on == 0 and SD.three_versions(5, 5, 0) is None and SD.answer(np.mean, 5, 5, 0) is None
    assert {f.name for f in dataclasses.fields(SD.Settings)} == {"switched_on"} | set(SD.numbers())
    assert all(x["basis"] == "guess" or x["basis"].startswith("borrowed from fixed-date courses") for x in SD.numbers().values())
    with tempfile.TemporaryDirectory() as d:  # a value outside its range is refused
        f = Path(d) / "study_days.yaml"
        f.write_text(SD.FILE.read_text().replace("value: 0.46", "value: 0.13"))
        with broken(SD, "FILE", f):
            try:
                SD.load()
            except ValueError:
                pass
            else:
                raise AssertionError("a value outside its range was accepted")
    three = SD.three_versions(300, 100, 1, on())
    assert tuple(three) == SD.VERSIONS and not three["FALLING"].busy.any() and three["BUSY"].busy.any()
    assert (three["FIXED"].study != three["FALLING"].study).any() and (three["FIXED"].study != three["BUSY"].study).any()
    for r in three.values():
        assert r.summary()["people"] == 300 and r.summary()["stopped"] == r.stopped.sum() == (r.stopped_on < 100).sum()
    long = SD.three_versions(300, 160, 1, on())
    assert all((long[v].study[:, :100] == three[v].study).all() for v in SD.VERSIONS), "a longer course begins with other days"
    a = SD.answer(lambda r: r.away(14).mean(), 300, 100, 1, on())
    values = [x[2] for x in a["rows"]]
    assert {x[0] for x in a["rows"]} == set(SD.VERSIONS) and (a["low"], a["high"]) == (min(values), max(values))
    assert a["low"] < a["high"] and a["stopped_low"] < a["stopped_high"]
    # away: one person by hand. Study on days 0 and 4 of 10: gaps of 3 and 5 days
    r = SD.Result("FIXED", np.isin(np.arange(10), (0, 4))[None], np.zeros((1, 10), bool), np.array([10]), np.array([.2]))
    assert r.away(5)[0] and not r.away(6)[0] and list(r.days_of(0)) == [0, 4]


# ---------------------------------------------------------------- 1: off changes nothing

def digest(w):
    h = hashlib.sha256()
    for k in sorted(vars(w)):
        v = getattr(w, k)
        if isinstance(v, np.ndarray) and v.dtype != object:
            h.update(k.encode() + np.ascontiguousarray(v).tobytes())
    h.update(repr(w.rng.bit_generator.state).encode() + repr(np.random.get_state()[1].tobytes()).encode())
    return h.hexdigest()


def run_world(beside):
    import world as W
    np.random.seed(0)
    w = W.build(3)
    for _ in range(12):
        beside(w)
        W.school_day(w)
    return digest(w)


def test_1_off():
    import world  # noqa: F401
    sys.path.insert(0, str(MODEL / "evaluator"))
    source = "import sys; sys.path[:0] = [{!r}, {!r}]; import world, evaluate, compile; sys.exit('study_days' in sys.modules)"
    import subprocess
    got = subprocess.run([sys.executable, "-c", source.format(str(MODEL / "evaluator"), str(MODEL))], cwd=MODEL, capture_output=True, text=True)
    assert got.returncode == 0, "the simulator or its evaluator imports study_days: " + got.stderr[-300:]
    plain = run_world(lambda w: None)

    def check():
        assert SD.three_versions(200, 50, 3) is None
        assert run_world(lambda w: SD.three_versions(200, 50, 3)) == plain
    check()
    assert run_world(lambda w: SD.three_versions(200, 50, 3, on())) == plain, "making days moves the simulator's own random numbers"
    always = on()
    must_fail(check, SD, "load", lambda **k: always)
    must_fail(check, SD, "three_versions", lambda *a, **k: np.random.random() and None)


# ---------------------------------------------------------------- 2 to 7: arithmetic

def test_2_fixed():
    def check():
        x = SD.make("FIXED", 5000, 400, 2, on(stop_share=0), chance=0.2).study
        near(7 * x.mean(), 1.40, 0.01, "study days a week")
        near(silent_share(x, 14), 0.044, 0.003, "no study in the 14 days after a study day")
        near(after_silence(x, 14, 7), 0.790, 0.012, "study within 7 days after 14 without")
    check()
    draw = SD.make
    must_fail(check, SD, "make", lambda *a, chance: draw(*a, chance=chance * 1.05))


def test_3_stopping():
    s = on(stop_share=1 - 0.997 ** 240)
    near(s.stop_chance(), 0.003, 1e-12, "the chance of stopping")
    for share, chance in ((.5, .0029), (.2, .0009), (.7, .0050)):
        near(on(stop_share=share).stop_chance(), chance, 5e-5, "the chance of stopping")

    def check():
        left = []
        for p in (0.2, 0.05, 0.5):
            r = SD.make("FIXED", 20000, 240, 3, s, chance=p)
            left.append(1 - r.stopped.mean())
            near(left[-1], 0.486, 0.011, f"haven't stopped, at a chance of {p}")
            assert not r.study[np.arange(240) >= r.stopped_on[:, None]].any(), "a study day after stopping"
        assert len(set(left)) == 1, "stopping depends on how often somebody studies"
    check()
    draw, stop = SD.make, SD.stop_days
    must_fail(check, SD, "stop_days", lambda n, days, seed, s: stop(n, days, seed, dataclasses.replace(s, stop_share=0.55)))

    def comes_back(*a, chance):
        r = draw(*a, chance=chance)
        r.study[np.flatnonzero(r.stopped)[0], -1] = True
        return r
    must_fail(check, SD, "make", comes_back)
    must_fail(check, SD, "make", lambda v, n, d, seed, s, chance: draw(v, n, d, seed + (chance > .3), s, chance=chance))


def test_4_falling():
    s = on(stop_share=0)
    want = {1: .355, 2: .200, 7: .200, 8: .140, 14: .140, 15: .121, 28: .121, 29: .103, 400: .103}

    def exact():
        for away, p in want.items():
            assert round(float(SD.with_odds(0.2, s.odds()[SD.band(away)])), 3) == p, f"after {away} days"

    def counted():
        x = SD.make("FALLING", 6000, 400, 4, s, chance=0.2).study
        last, hit, all_ = np.full(len(x), -1), np.zeros(5), np.zeros(5)
        for t in range(x.shape[1]):
            i = np.flatnonzero(last >= 0)
            b = np.searchsorted((2, 8, 15, 29), t - last[i], side="right")
            hit += np.bincount(b, x[i, t], 5)
            all_ += np.bincount(b, minlength=5)
            last = np.where(x[:, t], t, last)
        for got, p in zip(hit / all_, (.355, .200, .140, .121, .103)):
            near(got, p, 0.009, "study days by days since the last one")
        near(after_silence(x, 14, 7), 0.594, 0.015, "study within 7 days after 14 without")
    exact(), counted()
    must_fail(exact, SD, "BAND_FROM", (1, 2, 7, 14, 28))
    must_fail(counted, SD, "with_odds", lambda p, odds: np.minimum(p * odds, 1))  # the chance, not the odds, multiplied


def test_5_every_gap_ends():
    def check():
        s = on(stop_share=0)
        assert min(float(SD.with_odds(0.2, s.odds()[SD.band(a)])) for a in (29, 300, 10 ** 6)) > 0.1
        x = SD.make("FALLING", 1000, 4000, 5, s, chance=0.2).study
        assert x[:, -400:].any(1).all(), "somebody stays away for ever"  # by chance: less than once in 10^15
    check()
    must_fail(check, SD.Settings, "odds", lambda self: (2.2, 1.0, .65, .55, 1e-9))
    try:
        on(odds_after_29_days=0.0)
    except ValueError:
        return
    raise AssertionError("odds of 0 were accepted")


def test_6_no_fall_is_fixed():
    def check():
        for chance in (0.2, None):
            a, b = (SD.make(v, 2000, 300, 6, on(**NO_FALL), chance=chance) for v in ("FIXED", "FALLING"))
            assert (a.study == b.study).all() and (a.stopped_on == b.stopped_on).all()
    check()
    draw = SD.make
    must_fail(check, SD, "make", lambda v, n, d, seed, s, chance: draw(v, n, d, seed + (v == "FALLING"), s, chance=chance))


def test_7_busy():
    def check():
        s = on(stop_share=0)
        r = SD.make("BUSY", 6000, 400, 7, s, chance=0.2)
        b = r.busy
        near(b.mean(), 0.222, 0.006, "days in a spell")
        near(b[:, :-1].sum() / (b[:, :-1] & ~b[:, 1:]).sum(), 14.3, 0.35, "days a spell lasts")
        near(7 * r.study.mean(), 1.09, 0.015, "study days a week")
        assert not (r.study & b).any()
        near((~b[:, :-1] & b[:, 1:] & r.study[:, :-1]).sum() / (~b[:, :-1] & r.study[:, :-1]).sum(), 0.02, 0.001, "starts after a study day")
        for p in (0.05, 0.5):
            assert (SD.make("BUSY", 6000, 400, 7, s, chance=p).busy == b).all(), "study changes when a spell starts or ends"
    check()
    draw, spells = SD.make, SD.busy_spells
    must_fail(check, SD, "busy_spells", lambda n, d, seed, s: spells(n, d, seed, dataclasses.replace(s, busy_end=0.08)))

    def after_study(*a, chance):  # a spell also starts whenever somebody studied on a day before a day without study
        r = draw(*a, chance=chance)
        busy = r.busy.copy()
        busy[:, 1:] |= r.study[:, :-1] & ~r.study[:, 1:]
        return dataclasses.replace(r, busy=busy)
    must_fail(check, SD, "make", after_study)


# ---------------------------------------------------------------- 8: read back

def test_8_read_back():
    small = SS.Data(SD.make("FIXED", 200, 240, 5, on(stop_share=1 / 3)).study)
    for silent in (False, True):
        assert SS.slope_error(small, silent, SS.start(small.M, silent, second=True)) < 1e-6
    third = dict(NO_FALL, stop_share=1 / 3)
    # With stopping left out, how far the odds seem to fall depends on how often the made-up people study: .29 to .88 for middle
    # chances of .1 to .3 and spreads of .5 to 1.5. So "near .5" is held loosely (.12), and only shows that a fall appears where
    # there is none. The claim itself, that the fall is gone once stopping is in the model, is held to .1.
    same = SD.make("FIXED", 3000, 240, 11, on(**third), chance=0.2).study      # everybody at .2
    own = SD.make("FIXED", 3000, 240, 11, on(**third)).study                   # a chance of one's own
    fall = SD.make("FALLING", 3000, 240, 11, on(**dict(third, odds_after_15_to_28_days=0.6))).study
    for name, study, silent, want, error in (("everybody at .2, stopping left out", same, False, 0.5, 0.12),
                                             ("own chances, stopping left out", own, False, 0.5, 0.12),
                                             ("everybody at .2", same, True, 1.0, 0.1),
                                             ("own chances", own, True, 1.0, 0.1),
                                             ("own chances, a planted fall to .60", fall, True, 0.6, 0.06)):
        got = SS.fit(study, silent)["odds"]
        print(f"      {name}: {got[3]:.2f} at 15 to 28 days; {np.round(got, 2)}", flush=True)
        near(got[3], want, error, name)


# ---------------------------------------------------------------- 9 and 10: with the simulator's own learning and forgetting

def live(study, form=0, w=None, first=0):
    """The simulator's skills after these days: forgetting every day, one try in one subject on a study day."""
    import world as W
    w = W.build(9) if w is None else copy.deepcopy(w)
    with broken(W, "calendar", lambda day: day), broken(W, "DUR_FORM", form):
        for t in range(study.shape[1]):
            w.day = first + t
            W.decay_to(w, w.day)
            who = np.flatnonzero(study[:, t])
            if len(who):
                W.attempt(w, who, 0, *W.choose(w, who, 0))
            W.end_of_day(w)
    return w


def test_9_same_days_same_knowledge():
    s = on(**NO_FALL, busy_start=0.0)
    three = SD.three_versions(200, 90, 9, s)
    assert len({r.study.tobytes() for r in three.values()}) == 1 and three["FIXED"].stopped.any()
    want = live(three["FIXED"].study)

    def check():
        for r in SD.three_versions(200, 90, 9, s).values():
            assert (live(r.study).theta == want.theta).all(), f"{r.version}: other knowledge from the same days"
    check()
    draw = SD.make

    def one_day_moved(v, *a):
        r = draw(v, *a)
        if v == "BUSY":
            i = int(r.study.sum(1).argmax())
            r.study[i, r.days_of(i)[-1]] = False
        return r
    must_fail(check, SD, "make", one_day_moved)


def test_10_a_gap_of_28_days():
    import world as W
    first = live(np.ones((200, 10), bool))
    gap = np.zeros((200, 28), bool)
    loss_at_195 = {0: 0.13, 1: 0.32}

    def check():
        for form in (0, 1, 2):
            daily = live(gap, form, first, 10)                    # days 10 to 37 without study, day by day
            with broken(W, "DUR_FORM", form):
                jump = copy.deepcopy(first)
                W.end_of_day(jump)
                W.decay_to(jump, 37)                              # today's clock: 28 days after day 9, at once
                share = 1 - W.dur_kept(28, W.KC_HALF)
            assert np.abs(daily.theta - jump.theta).max() < 1e-12, f"form {form}: day by day is not the same as at once"
            assert (daily.theta <= first.theta).all() and (daily.theta < first.theta).any(), "nothing is forgotten"
            if form in loss_at_195:
                near(share, loss_at_195[form], 0.005, f"form {form}: the share lost in 28 days at the usual half-life")
            with broken(W, "_g9_decay", lambda w, cal: None):     # the skill's own fading alone, against its formula
                alone = live(gap, form, first, 10).theta
            used = first.last_prac >= 0
            floor = np.maximum(first.theta0, W.FLOOR_FRAC * first.peak)
            before = np.maximum(0, first.decay_cal - first.last_prac)
            with broken(W, "DUR_FORM", form):
                kept = W.dur_kept(before + 28, first.half) / W.dur_kept(before, first.half)
            want = np.where(used & (first.theta > floor), floor + (first.theta - floor) * kept, first.theta)
            assert np.abs(alone - want).max() < 1e-12, f"form {form}: not the loss its formula gives"
    check()
    forget = W.decay_to

    def loses_a_day(w, cal):  # the clock passes day 20 without any forgetting
        if cal == 20:
            w.decay_cal = cal
        forget(w, cal)
    must_fail(check, W, "decay_to", loses_a_day)


TESTS = {0: test_file, 1: test_1_off, 2: test_2_fixed, 3: test_3_stopping, 4: test_4_falling, 5: test_5_every_gap_ends,
         6: test_6_no_fall_is_fixed, 7: test_7_busy, 8: test_8_read_back, 9: test_9_same_days_same_knowledge, 10: test_10_a_gap_of_28_days}

if __name__ == "__main__":
    for number in [int(a) for a in sys.argv[1:]] or TESTS:
        TESTS[number]()
        print(f"PASS  {number}  {TESTS[number].__name__}", flush=True)
    print("STUDY DAYS PASS")
