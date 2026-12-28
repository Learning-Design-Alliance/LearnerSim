"""The report says first whose results these are when a design asks for something LearnerSim doesn't have (model/evaluator/ran_instead.py).

An age of 35 gives exactly the numbers of 10, so a child's results could be taken for an adult's.

  R1 the sentence on age stands where no simulated learner has the mean age asked for, and nowhere else; for word lists, which always run on the first year, too
  R2 the sentence on the subject stands for one that is neither maths nor a word list; the sentence on a self-paced course for that one only
  R3 it is the first thing in the report and stands over every table of numbers, the output holds it first of all, and compile.py prints it first
  R4 it moves nothing: the plan is the same but for the words, 35 runs what 10 runs, and the committed examples hold what the code says now
  R5 the ages come from the code: with a start for adults added the sentence goes away for them, and stays for others; the ages are world.py's own
  PLANTED FAULTS with each of the three sentences taken out, or taken off the top of the report or off a table, R1, R2 or R3 sees it

No simulated learner is run.
    python3 checks/test_ran_instead.py          # seconds; exit 1 if any check fails
"""
import copy
import json
import re
import sys
from pathlib import Path
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "model" / "evaluator"
sys.path[:0] = [str(EV), str(ROOT / "model"), str(ROOT / "checks")]
import compile as C  # noqa: E402
import ran_instead as RI  # noqa: E402
import report as R  # noqa: E402
from test_ignored_fields import aggregate  # noqa: E402  (the evaluator's own output from made-up scores)

LEVERS, LEVELS = C.load_levers(), C.load_levels()
SPECS = {p.stem: C.load_spec(p) for p in sorted((EV / "designs").glob("*.yaml"))}
CHILD = "These are the learners of a {}-year-old's school year. LearnerSim has no learners aged {}."
FAILED = []


def check(name, ok, more=""):
    print(f"{'passed' if ok else 'FAILED'}  {name}{'' if ok else '  ' + str(more)[:600]}", flush=True)
    if not ok:
        FAILED.append(name)


def design(ages=(9, 10), subject="mathematics", setting="class_led", words=False):
    spec = copy.deepcopy(SPECS["a-spaced-retrieval"])
    spec["population"].update(age_years=list(ages) if isinstance(ages, tuple) else ages, subject=subject, setting=setting)
    if words:
        spec["content"]["content_type"] = "word_lists"
    return spec


def plan(**kw):
    return C.compile_design(design(**kw), LEVERS, LEVELS)


def says(**kw):
    return {i["kind"]: i["says"] for i in plan(**kw).get("ran_instead") or []}


def ages_right():
    want = {35: CHILD.format(10, 35), (25, 55): CHILD.format(10, "25 to 55"), 11: CHILD.format(10, 11), 14: CHILD.format(10, 14), 7: CHILD.format(9, 7), (5, 6): CHILD.format(9, "5 to 6"),
            8: None, (8, 9): None, 9: None, (8, 11): None, (9, 10): None, 10: None, 10.4: None}
    bad = [(a, says(ages=a)) for a, w in want.items() if says(ages=a) != ({"age": w} if w else {})]
    words = {35: CHILD.format(9, 35)[:-1] + " for word lists.", 10: CHILD.format(9, 10)[:-1] + " for word lists.", 8: None, 9: None}
    return bad + [(a, "words", says(ages=a, words=True)) for a, w in words.items() if says(ages=a, words=True) != ({"age": w} if w else {})]


def others_right():
    bad = [s for s in ("Mathematics", "fractions", "algebra") if says(subject=s)]
    bad += [s for s in ("history", "nursing", "Italian") if says(subject=s) != {"subject": f"The subject asked for is {s}, but this ran on LearnerSim's maths skills."}]
    bad += ["words"] if says(subject="Italian", words=True) else []
    own = {w: says(setting="self_paced", words=w) for w in (False, True)}
    bad += [own] if own[False] != {"setting": "The course asked for is self-paced, but this ran as a class with a teacher, on days fixed beforehand."} else []
    bad += [own] if own[True] != {"setting": "The course asked for is self-paced, but this ran on days fixed beforehand, the same for every learner."} else []
    return bad + [s for s in ("class_led", "mixed") if says(setting=s)]


def tables(report):
    """The headings under which the report prints numbers: a table whose rows have a decimal number in them."""
    out = {}
    for part in re.split(r"\n(?=##+ )", report)[1:]:
        head, _, body = part.partition("\n")
        if head != "## Mapping (spec field -> simulator)" and re.search(r"^\|.*\d\.\d", body, re.M):
            out[head] = body
    return out


def stands(agg):
    """Where the words are missing from the report of agg: its first sentence, or over a table of numbers."""
    words, rep = f"**{RI.text(agg['ran_instead'])}**", R.render_design(agg)
    first = rep.split("\n\n")[1]
    got = tables(rep)
    assert len(got) == 4, list(got)
    return ([] if first == words else ["first"]) + [h for h, body in got.items() if not body.lstrip().startswith(words)]


def without(kind):
    real = RI.find
    RI.find = lambda *a, **k: [i for i in real(*a, **k) if i["kind"] != kind]
    try:
        return bool(ages_right()), bool(others_right())
    finally:
        RI.find = real


def blind(change):
    """What `stands` says when render_design prints the words at some of the places only."""
    real = RI.render
    RI.render = change
    try:
        return stands(AGG)
    finally:
        RI.render = real


AGG = aggregate(design(ages=35, subject="nursing", setting="self_paced"))


def main():
    bad = ages_right()
    check("R1 the sentence on age stands where it should, and nowhere else", not bad, bad)
    bad = others_right()
    check("R2 the sentences on the subject and on a self-paced course stand where they should, and nowhere else", not bad, bad)

    asked, plain = plan(ages=35, subject="nursing", setting="self_paced"), plan()
    check("R3 first in the report and over every table of numbers", stands(AGG) == [], stands(AGG))
    check("R3 first in the output, in the same words", next(iter(AGG)) == "ran_instead" and AGG["ran_instead"] == asked["ran_instead"] and len(AGG["ran_instead"]) == 3)
    check("R3 compile.py prints it first", C.as_text(asked).startswith(RI.text(asked["ran_instead"])) and C.as_text(plain).startswith("Design: "))
    none = aggregate(design())
    check("R3 a design that gets what it asks for has none of it", "ran_instead" not in none and "ran_instead" not in plain and "LearnerSim has no learners" not in R.render_design(none))

    run = ("engine", "start", "population_settings", "arms", "checks", "worlds", "run", "outputs")
    old, ten = plan(ages=35), plan(ages=10)
    check("R4 35 runs what 10 runs", all(old[k] == ten[k] for k in run if k != "outputs") and list(old["outputs"]) == list(ten["outputs"]))
    silent, real = None, RI.find
    RI.find = lambda *a, **k: []
    try:
        silent = plan(ages=35)
    finally:
        RI.find = real
    check("R4 the plan is the same but for the words", {k: v for k, v in old.items() if k != "ran_instead"} == silent)
    for name, spec in SPECS.items():
        kept, now = json.loads((EV / "out" / f"{name}.json").read_text()), C.compile_design(copy.deepcopy(spec), LEVERS, LEVELS)
        check(f"R4 {name}: the committed report says what the code says", kept.get("ran_instead") == now.get("ran_instead") and R.render_design(kept) == (EV / "out" / f"{name}.md").read_text())

    starts, C.STARTS = C.STARTS, (*C.STARTS, (18, {"year": 1, "day": 46, "targets_from": 2, "cycle": 13}))  # 34.5 to 35.5
    try:
        there = says(ages=35), says(ages=50)
    finally:
        C.STARTS = starts
    check("R5 with adults added the sentence goes away for them and stays for others", there == ({}, {"age": CHILD.format(35, 50)}), there)
    read = [RI.year_ages(s) for _, s in C.STARTS]
    import world as W
    own = [tuple(float(W.age(SimpleNamespace(cycle=0, day=d))) for d in (a, a + W.SCHOOL_DAYS // 2)) for a in (0, W.SCHOOL_DAYS // 2)]
    check("R5 the ages are world.py's own", read == own, (read, own))

    check("PLANTED FAULT no sentence on age is seen", without("age") == (True, False), without("age"))
    check("PLANTED FAULT no sentence on the subject is seen", without("subject") == (False, True), without("subject"))
    check("PLANTED FAULT no sentence on a self-paced course is seen", without("setting") == (False, True), without("setting"))
    check("PLANTED FAULT words that the report doesn't print are seen", len(blind(lambda items: [])) == 5)
    src = (EV / "report.py").read_text()
    spots = [m.start() for m in re.finditer(r"\*whose, ?", src)]
    seen = []
    for at in spots:  # the report with the words taken off one place at a time
        ns = {"__name__": "report_cut", "__file__": str(EV / "report.py")}
        exec(compile(src[:at] + re.sub(r"^\*whose, ?", "", src[at:], count=1), "report_cut", "exec"), ns)  # noqa: S102
        real, R.render_design = R.render_design, ns["render_design"]
        try:
            seen.append(len(stands(AGG)))
        finally:
            R.render_design = real
    check("PLANTED FAULT the words taken off any one place are seen", seen == [1] * 5, seen)
    if FAILED:
        raise SystemExit(f"{len(FAILED)} failed")


if __name__ == "__main__":
    main()
