"""tools/try_part.py accepts what is right, refuses what is not, and says so in words that hold none of the simulator's code.

EXAMPLES  the example's promises hold; the one that is wrong on purpose breaks its first promise, and the repair its own text gives holds.
PROMISES  every kind of promise can fail: a part made to break it is refused, by that promise.
FILE      a file that does not fit its sheet, or changes what it is handed, or stops with an error, is refused with what to write instead.
OFF       a part that is not quite the model's own at OFF is refused; put into the simulator, it changes the records.
SHEETS    each planted disagreement between a sheet and the code is named.
TABLE     the word for a difference on made-up numbers: moves, too small to matter, no clear change, in both directions.
ERRORS    an error inside the simulator is reported by its kind, with no line and no path of the simulator.

    python3 checks/test_parts.py
"""
import os
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import numpy as np  # noqa: E402
import part_plugs as P  # noqa: E402
import try_part as T  # noqa: E402

GOOD = ROOT / "contributing/parts/example_lasting_share.py"
WRONG = ROOT / "contributing/parts/broken/steeper_giving_up.py"
W = T.simulator()
HERE = tempfile.TemporaryDirectory()


def made(part, rule, src=None, name="made.py"):
    """A file like the example for the given part, with the given line as its rule."""
    p = Path(HERE.name) / name
    if src is None:
        takes = ", ".join([*T.sheet_of(part)["takes"], "size"])
        src = GOOD.read_text().split("def part(")[0].replace('"question-memory"', f'"{part}"') + f"def part({takes}):\n    {rule}\n"
        src = src.replace("ABOUT = {", "import numpy as np\n\nABOUT = {", 1)
    p.write_text(src)
    return p


def said(path, examples=60):
    """What the tool says about a file: the refusal, or the broken promises as 'promise: why'."""
    try:
        m, s = T.load(path)
        return " | ".join(f"{says}: {why}" for says, why in T.promises(m, s, W, examples) if why)
    except T.Broken as e:
        return str(e)


def test_examples():
    assert said(GOOD, 200) == ""
    out = said(WRONG)
    assert "It always gives the chance of stopping now" in out and "wrong_in_a_row = " in out, out
    line = next(x.strip() for x in WRONG.read_text().splitlines() if x.startswith("    return present + (1 - present)"))
    fixed = WRONG.read_text().replace("    return present + size * wrong_in_a_row", f"    {line}")
    assert fixed != WRONG.read_text() and said(made(None, None, fixed, "fixed.py"), 200) == ""


def test_every_promise_can_fail():
    for part, rule, says in (
            ("question-memory", "return present + size * 2", "It always gives the share of the memory"),
            ("question-memory", "return np.where(size > 0, np.nan, present)", "It always gives the share of the memory"),
            ("question-memory", "return (1 - size) * present + size * np.random.random(present.shape)", "The same case gives the same answer"),
            ("question-memory", "return (1 - size) * present + size * present.mean()", "does not depend on who else is asked about"),
            ("question-memory", "return .999 * present", "at OFF it is the model's own part"),
            ("question-memory", "return (1 - size) * present + size * np.minimum(days / 100, 1)", "Waiting longer never helps"),
            ("question-memory", "return (1 - size) * present + size / (1 + strength / 100 + days)", "A stronger memory is never the more faded one"),
            ("question-memory", "return (1 - size) * present", "Straight after seeing a question, nothing is lost"),
            ("slow-forgetting", "return (1 - size) * present", "When no time passes, nothing is lost"),
            ("slow-forgetting", "return present * np.where(days_now - days_before > 5, 1 - size / 2, 1)", "One long wait costs the same as two short ones"),
            ("learning-pace", "return (1 - size) * present + size * 30 / (1 + present)", "is not made the slower one"),
            ("answering", "return (1 - size) * present + size * (1 - present)", "never lowers the chance"),
            ("room-in-mind", "return present * (1 - 1.2 * size)", "is not given less"),
            ("effort-today", "return present * (1 - 2 * size)", "is not made to try less"),
            ("carried-discouragement", "return present - size * from_elsewhere - size", "effort is the model's own"),
            ("carried-discouragement", "return present * (1 - 2 * size)", "is not made to try less"),
            ("giving-up", "return present + size * (1 - 2 * present)", "is not made the likelier one to go on")):
        out = said(made(part, rule))
        assert says in out, (part, rule, out)
    out = said(made("slow-forgetting", "return (1 - size) * present + size * .5 ** ((days_now - days_before) / half_life)"))
    assert "multiply here instead of adding" in out, out
    kinds = {r["rule"] for name in P.PLUGS for r in T.sheet_of(name)["promises"]}
    assert kinds == set(T.RULES), "a kind of promise that no sheet uses is not tested here"


def test_good_parts_of_every_kind_pass():
    for part, rule in (("slow-forgetting", "return present ** (1 - size)"),
                       ("slow-forgetting", "return present ** (1 - size) * (.5 ** ((days_now - days_before) / half_life)) ** size"), ("learning-pace", "return present ** (1 - size)"),
                       ("answering", "return (1 - size / 10) * present"), ("room-in-mind", "return present + size * np.minimum(day / 5000, 0)"),
                       ("effort-today", "return present * (1 - size / 2)"),
                       ("carried-discouragement", "return present - size * (from_elsewhere - extra_effort_elsewhere)"), ("giving-up", "return present * (1 - size)")):
        out = said(made(part, rule))
        assert out == "", (part, rule, out)


def test_a_file_that_does_not_fit():
    good = GOOD.read_text()
    for change, says in (
            (lambda s: s.replace('"question-memory",  ', '"question-memry",  '), "did you mean 'question-memory'"),
            (lambda s: s.replace("def part(present, strength, days, size)", "def part(present, days, strength, size)"), "should start:  def part(present, strength, days, size)"),
            (lambda s: s.replace("OFF = 0.0", "OF = 0.0"), "'OFF' is missing"),
            (lambda s: s.replace("ON = 0.3", "ON = 0.0"), "OFF not equal to ON"),
            (lambda s: s.replace('["10.1037/0096-3445.113.1.1"]', '["Bahrick 1984"]'), "a list of DOIs"),
            (lambda s: s.replace('"added_by": "maintainers"', '"added_by": ""'), "'added_by' is empty"),
            (lambda s: s.replace("ABOUT = {", "import world\nABOUT = {", 1), "may import numpy, scipy and math only"),
            (lambda s: s.replace("ABOUT = {", "import os.path\nABOUT = {", 1), "may import numpy, scipy and math only"),
            (lambda s: s.replace("size + (1 - size) * present", "size + (1 - size * present"), "Python cannot read this line"),
            (lambda s: s.replace("return size + (1 - size) * present", "return present if days > 5 else present"), "np.where"),
            (lambda s: s.replace("return size", "days[0] = 1\n    return size"), "may not change what it is handed"),
            (lambda s: s.replace("return size + (1 - size) * present", "return np_is_not_here"), "NameError"),
            (lambda s: s.replace("return size + (1 - size) * present", "return [1.0, 1.0, 1.0, 1.0, 1.0]"), "one value for each question"),
            (lambda s: s.split('"""', 2)[2], "does not start with a description")):
        src = change(good)
        assert src != good, says
        out = said(made(None, None, src))
        assert says in out, (says, out)


def test_off_in_the_simulator():
    T.LEARNERS, T.OFF_DAYS, W.N_LEARNERS = 60, 6, 60
    plain, _, _, err = T.off_world(None)
    same, seen, asked, err2 = T.off_world(str(GOOD))
    assert err is None and err2 is None and asked > 0 and plain == same, "at OFF the example changes the model"
    assert set(seen) == {"present", "strength", "days"}
    near = made("question-memory", "return present * (1 - 1e-6 * (days > 0))")  # a part that a rougher comparison would let through
    other, _, _, err3 = T.off_world(str(near))
    assert err3 is None and plain != other, "a part that is not the model's own at OFF went unseen"
    assert W.DUR_FORM == 0 and W.retrievability.__name__ == "retrievability", "a plug was left in"


def test_sheets():
    for name in P.PLUGS:
        assert T.sheet_problems(name, W) == [], (name, T.sheet_problems(name, W))
    real, name = T.sheet_of, "question-memory"

    def planted(change):
        def sheet_of(n):
            s = real(n)
            change(s)
            return s
        T.sheet_of = sheet_of
        try:
            return " | ".join(T.sheet_problems(name, W, {"days": (0.0, 60.0)}))
        finally:
            T.sheet_of = real
    assert planted(lambda s: None) == ""
    for change, says in ((lambda s: s["code"].update(arguments=["S", "days"]), "takes (S, t) in the code"),
                         (lambda s: s["code"].update(function="forget"), "no longer in model/world.py"),
                         (lambda s: s["takes"].pop("strength"), "the plug hands on present, strength, days"),
                         (lambda s: s["takes"]["days"].update(to=30), "from 0 to 60; the sheet says 0 to 30"),
                         (lambda s: s.update(mechanism="memory"), "no mechanism is called 'memory'"),
                         (lambda s: s["promises"].append({"rule": "is_nice", "says": "It is nice."}), "not one of the kinds"),
                         (lambda s: s.update(rests_on=[{"doi": "Smith 2001", "says": "x"}]), "needs a 'doi'"),
                         (lambda s: s.pop("tell_apart"), "'tell_apart' is missing")):
        assert says in planted(change), (says, planted(change))


def test_table_words():
    rng = np.random.default_rng(1)
    noise = rng.normal(size=8)
    noise -= noise.mean()
    for d, word in ((1 + .1 * noise, "moves"), (-1 + .1 * noise, "moves"), (.01 + .001 * noise, "too small to matter"),
                    (.5 + noise, "no clear change"), (np.zeros(8), "no clear change"), (np.full(8, .5), "moves")):
        mean, low, high, w = T.verdict(d, .1)
        assert w == word and low <= mean <= high and np.sign(mean) == np.sign(np.mean(d)), (d, w)


def test_errors_hold_no_code():
    """A plug that hands the simulator something it cannot use: the error comes from inside the simulator."""
    with P.plugged_in(W, {"effort-today": lambda present, **x: present[:3]}):
        w = W.build(0)
        try:
            for _ in range(3):
                W.school_day(w)
        except Exception as e:  # noqa: BLE001
            out = T.where(e, str(GOOD))
        else:
            raise AssertionError("the simulator did not stop")
    assert out.startswith("the simulator stopped with your part in it (") and "world.py" not in out and "line" not in out, out


if __name__ == "__main__":
    os.chdir(ROOT)
    for t in (test_examples, test_every_promise_can_fail, test_good_parts_of_every_kind_pass, test_a_file_that_does_not_fit,
              test_off_in_the_simulator, test_sheets, test_table_words, test_errors_hold_no_code):
        t()
        print("PASS", t.__name__, flush=True)
