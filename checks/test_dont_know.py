"""Which kind of "don't know" it is, when two designs differ in something the simulator has no rule for (model/evaluator/dont_know.py; levers.yaml, `research`).

  R1 every entry passes the loader, and planted faults are refused: a wide interval called a difference, an interval off zero called none shown, no papers, too few experiments or groups, many experiments
     called too few, a size where there are too few, words such as "equally well", a long dash
  R2 one rule for when a published review may lead, and how firmly: the points, the kinds and the advice they allow, and planted faults
  K1 each kind once, from two designs that differ in one thing, with the sentence it needs. A narrow and a wide range get different sentences, at .20 on either side
  K2 two at once; mixed with a difference the simulator can feel, which is then named as all the simulated difference covers
  K3 learners the research isn't about; pupils and adults get different kinds for an explained answer
  K8 two outcomes: side by side, each with its own advice, and first that it depends; a review that doesn't say what rests on one paper, or which learners, never gets the firm advice, nor counts as covering
     the design's learners; results are never called experiments. A shown difference within .20 is called small. Told right or wrong: never called no feedback, and what LearnerSim lacks for it is said beside every pair
  K9 corrective, epistemic and feed-forward feedback: on every such side the report says that there is no rule and what runs in its place, and each is logged as a hole. The learners of a design that names one end exactly
     where those of its stand-in do, skills and word lists. An entry for a search that found nothing says so, and carries no counts, learners or sizes
  K4 no entry, an unknown field, a pair nobody compared, a word list where the entries are on skills: not looked up. Take every entry away and nothing else is ever said
  K5 names, titles and other free text change nothing
  K6 what the simulated difference is said to cover is empty exactly when the simulator gives every learner the same result; the sentence for a tie stands beside it, and points to it
  K7 the option that counts an explanation as study: named for ages 8 to 11 in school maths, marked as an assumption when on
  W1 no report says that two designs work equally well, but for "That doesn't mean"; no long dash
  K10 the entries on working together, pictures, layout and waiting until ready say what their numbers bear out, for pupils and for adults
  K11 the same for concrete first, goals, points, time limits, a growth-mindset message and when feedback comes: pupils and adults apart
  K12 the same for practice that counts toward the grade, a leaderboard, a belonging message and learners choosing. A design that names a feature is compared with one that doesn't, and a leaderboard has an entry
     in word lists only, because the engine for skills has a rule for it
  K13 the same for an AI helper that gives answers or only prompts, hints in word lists, spoken or printed words, print that repeats the voice, and asking why. Spoken or printed depends on who sets the pace, and
     the report says so. The rule against repeating the voice says the same as printing the words, read from the other side
  K16 the same for quizzes, how often to give them, tests that go back, a second try and lessons at home: pupils and college students apart, and at most a lean. A review that says all its learners were of one kind
     (all_learners) is about those, and on others for everybody else
  K17 activities or a lecture: a lean for college students, with the doubt about open books in its range, and on others for pupils. One line on open books stands under the figures exactly when an entry with a size leaves that open
  P1 the plan and the records of a run are the same with the entries as with every entry taken out, for the example designs and this file's, word lists too
  P2 the committed example reports hold this module's part as it is worked out today, and render from their own numbers
  N1 the three new fields change nothing in a plan but where they are listed (holes, mapping, levers), and nothing in the records, word lists too; a wrong value is refused

Simulated learners on a spent seed only; results are compared, never printed.
    python3 checks/test_dont_know.py          # about a minute; exit 1 if any check fails
"""
import copy
import json
import re
import subprocess
import sys
import tempfile
import types
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "model" / "evaluator"
sys.path[:0] = [str(EV), str(ROOT / "model")]
FAILED = []
POP = {"age_years": [8, 9], "subject": "mathematics", "setting": "class_led", "language_of_instruction": "English", "prior_attainment": "mixed", "content_vs_grade": "at", "delayed_checks_planned": "yes",
       "sequencing_control": "system", "feedback_available": "immediate", "stakes": "low", "goal_horizon": "weeks"}
ADULT, WORDS = {"age_years": [20, 25]}, {"subject": "second-language vocabulary"}


def check(name, ok):
    print(f"{'passed' if ok else 'FAILED'}  {name}", flush=True)
    if not ok:
        FAILED.append(name)


def spec(one, two, pop=None, words=False, name="t-dont-know"):
    """Two arms, one and two: what each says about its practice. The first is the reference."""
    arms = [{"name": a, "phases": [{"name": "Teach", "activity": "lesson", "sessions": [0]}, {"name": "Practice", "activity": "retrieval", "sessions": [0], "attempts_per_skill": 3, **more}]} for a, more in (("one", one), ("two", two))]
    return {"name": name, "title": name, "population": {**POP, **(pop or {})}, "arms": arms, "checks": {"end_day": 0, "delayed_days": [7]}, "outputs": ["immediate", "delayed_7", "practice_accuracy"],
            "content": {"skills": 1 if words else 2, "items_per_skill": 20, "content_type": "word_lists" if words else "procedures", "content_confusable": "no", "format": "cr"}, "run": {"n_learners": 50, "seeds": [0]}}


def fb(kind="immediate_correct", timing="immediate"):
    return {"feedback": {"type": kind, "timing": timing}}


NEW = {"difficulty_order": "easy_first", "gap_minutes": 10, "sequencing_control": "learner"}
LISTED = {"holes", "mapping", "levers_used", "levers_differing", "levers_active"}          # where a plan lists what a design says and the simulator can't do
EXPLAIN = {"self_explanation": True}
RUNS = {"explain": spec({}, EXPLAIN, name="t-dk-explain"), "explain, and more practice": spec({}, {**EXPLAIN, "attempts_per_skill": 5}, name="t-dk-mixed"), "hints": spec({}, {"hints": "off"}, name="t-dk-hints"),
        "words, later": spec(fb(), fb(timing="delayed"), WORDS, True, "t-dk-words"), "words, no answer": spec(fb(), fb("none"), WORDS, True, "t-dk-words-none")}
STANDS_IN = {"corrective": "immediate_correct", "epistemic": "kr", "feed_forward": "kr"}          # what each runs as
UNRULED = {f"{'words' if words else 'skills'}, {kind}": spec(fb(stand_in), fb(kind), WORDS if words else None, words, f"t-dk-{kind.replace('_', '-')}{'-words' if words else ''}") for kind, stand_in in STANDS_IN.items() for words in (False, True)}


def child(what, how):
    """One design in the base world. how: "all", with the entries; "emptied", without them; "said", with the three new fields in the second arm."""
    import compile as C
    import evaluate as E
    levers = C.load_levers()
    sp = copy.deepcopy({**RUNS, **UNRULED}[what]) if what in RUNS or what in UNRULED else C.load_spec(EV / "designs" / f"{what}.yaml")
    sp["run"] = {"n_learners": 50, "seeds": [0]}
    if how == "emptied":
        levers["research"] = {}
    if how == "said":
        sp["arms"][1]["phases"][1].update(NEW)
    plan = C.compile_design(sp, levers)
    r = (E.run_facts if plan["engine"] == "facts" else E.run_component)(plan, "base", 0, levers)
    print(json.dumps({"plan": plan, "run": r}, default=str))


def main():
    import compile as C
    import dont_know as DK
    import evaluate as E
    import report as R
    levers = C.load_levers()
    research = levers["research"]

    def blocks(sp, research=research, on=False):
        lv = {**levers, "research": research}
        plan = C.compile_design(copy.deepcopy(sp), lv)
        E.EXPLAINED_AS_STUDY = on
        try:
            return E.not_simulated(sp, E.with_options(plan), lv)
        finally:
            E.EXPLAINED_AS_STUDY = False

    def items(sp, **k):
        return {i["choice"]: i for b in blocks(sp, **k) for i in b["not_simulated"]}

    # ---- R1
    good = research["self_explanation"][0]

    def refused(**change):
        e = {k: v for k, v in {**copy.deepcopy(good), **change}.items() if v is not None}
        try:
            DK.check({"self_explanation": [e]})
        except DK.Refused:
            return True
        return False
    shown = dict(kind="difference_shown", interval=[.1, .5], without_one_paper=[.05, .6], rests_on_one_paper=False)
    few = dict(kind="too_little_research", size=None, interval=None, spread=None, left_open=None)
    few_, two = few, dict(papers=2, experiments=2, groups=2, sources=good["sources"][:2], learners={"adults": 2})
    check("R1 every entry passes, and so do the three made-up entries the faults start from", DK.check(research) == research and not refused() and not refused(**shown)
          and not refused(**few, **two))
    for name, change in {"a wide interval called a difference": dict(kind="difference_shown"), "an interval off zero called none shown": dict(interval=[.01, .5]), "no papers": dict(papers=None),
                         "a difference that rests on one paper and doesn't say so": {**shown, "without_one_paper": [-.1, .6]}, "one that says so and doesn't": {**shown, "rests_on_one_paper": True},
                         "a difference without the range that leaves one paper out": {**shown, "without_one_paper": None}, "the same without saying whether": {**shown, "rests_on_one_paper": None},
                         "no papers, counted as 0": dict(papers=0), "no sources": dict(sources=None), "fewer sources than papers": dict(sources=good["sources"][:9]), "no size": dict(size=None), "a size outside its interval": dict(size=.9),
                         "a size that is no number": dict(size=float("nan")), "two experiments": two, "two research groups": dict(groups=2), "nothing left open": dict(left_open=None), "fourteen experiments called too few": few,
                         "a size where there are too few": {**few, **two, "size": .2}, "a spread where there are too few": {**few, **two, "spread": .2}, "so_far beside a size": dict(so_far="One found a gain."),
                         "numbers on something not looked up": dict(kind="not_looked_up"), "an unknown kind": dict(kind="tie"), "an unknown field": dict(verdict="same"), "a value the choice doesn't have": dict(values=["yes", "maybe"]),
                         "learners who don't add up": dict(learners={"adults": 3}), "no year": dict(searched=None), "'equally well'": dict(left_open="They work equally well."), "'no difference'": dict(note="There is no difference."),
                         "'just as good'": dict(note="One is just as good."), "a long dash": dict(note="More time \u2014 more gain.")}.items():
        check(f"R1 refused: {name}", refused(**change))
    big = {**shown, "sources": None, "review": good["sources"][0], "papers": 20, "experiments": 20, "learners": {"adults": 20}, "trust": {"assigned": "all"}}
    counted = {**big, "results": 50, "learners": {"adults": 50}}
    blind = {**big, "without_one_paper": "not_given", "rests_on_one_paper": None}
    check("R1 the made-up reviews the next faults start from pass", not refused(**big) and not refused(**counted) and not refused(**blind) and not refused(**{**counted, "learners": "not_given"}) and not refused(finding="x" * DK.LONGEST))
    for name, change in {"a review of 19 papers that doesn't say what rests on one": {**blind, "papers": 19, "learners": {"adults": 19}}, "papers pooled here that don't say it": {**shown, "without_one_paper": "not_given", "rests_on_one_paper": None},
                         "one that doesn't say it, and says whether": {**blind, "rests_on_one_paper": False}, "one that doesn't say it, and nothing left open": {**blind, "left_open": None}, "results without a review": dict(results=50, learners={"adults": 50}),
                         "fewer results than papers": {**counted, "results": 19, "learners": {"adults": 19}}, "learners who add up to more than the results": {**counted, "learners": {"adults": 30, "school_pupils": 30}},
                         "learners not given, without results": {**big, "learners": "not_given"}, "learners not given, without a review": dict(learners="not_given"), "a finding longer than two sentences": dict(finding="x" * (DK.LONGEST + 1)),
                         "'equally well' in the finding": dict(finding="They work equally well."), "an empty outcome": dict(outcome=" ")}.items():
        check(f"R1 refused: {name}", refused(**change))

    nothing = dict(kind="too_little_research", papers=0, experiments=0, groups=0, learners=None, sources=None, same_time=None, measured=None, size=None, interval=None, spread=None, left_open=None, note=None, so_far="Two studies of motivation.")
    unprinted = {**blind, "papers": "not_given", "groups": "not_given", "learners": "not_given", "experiments": 25}
    check("R1 a review of 25 experiments that doesn't print its papers, groups or learners passes, and the report says so", not refused(**unprinted)
          and "doesn't say how many papers" in DK._found({**good, **unprinted}, "self_explanation", ["school_pupils"])["for_whom"] and "not given" in DK.figures({**good, **unprinted}, "self_explanation"))
    for name, change in {"no count of papers, and not said": {"papers": None}, "no count of groups, and not said": {"groups": None}, "no learners, and not said": {"learners": None}, "a guess in words": {"papers": "about 20"}, "a review of 19 experiments": {"experiments": 19},
                         "no count of experiments": {"experiments": "not_given"}, "papers put together here": {"review": None, "sources": good["sources"]}, "learners counted all the same": {"learners": {"adults": 25}}, "only results, and fewer than 20": {"experiments": "not_given", "results": 19}, "too few to say": {"kind": "too_little_research"}}.items():
        check(f"R1 refused: a count not printed, with {name}", refused(**{**unprinted, **change}))
    # one rule for when a review may lead: the points follow from what it says, and they limit the kind and the advice
    trust = lambda how, *minus: {**big, "trust": {"assigned": how, "minus": list(minus)}}
    alone = lambda e: {k: v for k, v in e.items() if v is not None}
    check("R2 points: 4 for chance, 3 for mostly, 2 for a mixture, none or not said, 1 without a comparison group; one off for each doubt", {x: DK.points(trust(x)) for x in DK.START} == {"all": 4, "chance_part": 4, "mostly": 3, "few": 2, "mixed": 2, "none": 2, "not_said": 2, "before_after": 1} and DK.heading(None) == "Not looked up" and DK.points(trust("all", *DK.MINUS)) == 0
          and DK.points(trust("all", "missing_matters")) == 3)
    for name, change in {"no word on assignment": {**big, "trust": None}, "an unknown word": {**big, "trust": {"assigned": "probably"}}, "an unknown doubt": trust("all", "old"), "the same doubt twice": trust("all", "help_at_hand", "help_at_hand"),
                         "trust without a review": dict(trust={"assigned": "all"}), "a difference on 1 point": trust("mixed", "learners_not_said"), "a difference without a comparison group": trust("before_after"),
                         "missing studies held against no difference shown": {**trust("all", "missing_matters"), "kind": "no_difference_shown", "interval": [-.1, .5], "without_one_paper": None, "rests_on_one_paper": None},
                         "no difference shown on 1 point": {**trust("not_said", "learners_not_said"), "kind": "no_difference_shown", "interval": [-.1, .5], "without_one_paper": None, "rests_on_one_paper": None}}.items():
        check(f"R2 refused: a review with {name}", refused(**change))
    check("R2 firm advice from 3 points, a lean at 2", [DK.advice(alone({**good, **trust(*x)}), "self_explanation")[:5] for x in (("all",), ("mostly",), ("all", "help_at_hand"), ("mixed",), ("not_said",), ("mostly", "help_at_hand"))] == ["Go by"] * 3 + ["Lean "] * 3)
    open_ = {**few, "sources": None, "review": good["sources"][0], "papers": 20, "experiments": 20, "learners": {"adults": 20}, "without_one_paper": None, "rests_on_one_paper": None, "so_far": "Made up.", "left_open": None}
    weak = {**open_, "trust": {"assigned": "not_said", "minus": ["learners_not_said"]}}
    check("R2 a review with too few points is open however large it is, says why and prints no size; one with enough points isn't called too little", not refused(**weak) and refused(**{**open_, "trust": {"assigned": "all"}}) and refused(**{**weak, "size": .3})
          and all(x in DK.says(alone({**good, **weak}), "self_explanation") for x in ("doesn't settle which is better", "doesn't say whether learners were assigned by chance", "doesn't say who the learners were")) and DK.advice(alone({**good, **weak}), "self_explanation").startswith("Treat it as open"))
    check("R2 every entry says how its learners were assigned where a review leads it and that wasn't all by chance", all(all(s in DK.says(e, c) for s in DK.why(e)) and (e["trust"]["assigned"] in ("all", "chance_part") or "chance" in DK.says(e, c))
          for c, es in research.items() for e in es if e.get("review")))
    lesson = {"principle:dual-coding", "presentation", "principle:split-attention", "feature:narration", "feature:narration_with_full_text", "principle:redundancy", "points"}
    check("R2 help at hand is held against every choice about how a lesson looks or sounds, not against some", all("help_at_hand" in e["trust"].get("minus", []) for c in lesson for e in research[c] if e.get("review")))
    check("R1 refused: papers counted and groups not_given", refused(**{**big, "groups": "not_given"}))
    check("R1 a search that found no experiment passes, with what came nearest", not refused(**nothing) and not refused(**{**nothing, "also": good["sources"][:2]}))
    for name, change in {"counts": dict(experiments=1), "learners": dict(learners={"adults": 1}), "sources": dict(sources=good["sources"][:1]), "a size": dict(size=.2), "nothing that came nearest": dict(so_far=None), "no year": dict(searched=None),
                         "nobody who looked": dict(pooled_by=None), "'equally well'": dict(so_far="They work equally well."), "a paper that isn't a source": dict(also=["a book"]), "another kind": dict(kind="no_difference_shown")}.items():
        check(f"R1 refused: a search that found nothing, with {name}", refused(**{**nothing, **change}))

    def refused_all(*entries):
        try:
            DK.check({"self_explanation": list(entries)})
        except DK.Refused:
            return True
        return False
    named = {**good, "outcome": "understanding"}
    check("R1 two outcomes for one pair pass; the same outcome twice, or one that names none beside one that does, is refused", not refused_all(named, {**good, "outcome": "procedures"}) and refused_all(named, dict(named)) and refused_all(named, good)
          and refused_all({**named, "learners": {"adults": 10}}, {**good, **counted, "learners": "not_given"}))
    twice = [good, copy.deepcopy(good)]
    try:
        DK.check({"self_explanation": twice})
        check("R1 refused: two entries for the same pair and learners", False)
    except DK.Refused:
        check("R1 refused: two entries for the same pair and learners", True)

    # ---- K1
    a = items(spec({}, EXPLAIN))
    check("K1 the research can't tell them apart: the only item, with the count and the caution first", list(a) == ["self_explanation"] and a["self_explanation"]["kind"] == "no_difference_shown"
          and a["self_explanation"]["says"].startswith("14 experiments, no difference shown. That doesn't mean they work equally well."))
    b = items(spec(fb("none"), fb("kr"), ADULT))["feedback_type"]
    check("K1 too little research: says how few, and prints no size", b["kind"] == "too_little_research" and "only 3 experiments, by 2 research groups" in b["says"] and " SD, likely" not in b["figures"])
    g = items(spec({}, {"gap_minutes": 45}))["gap_minutes"]
    check("K1 no experiment that counts: says so, and what came nearest", g["kind"] == "too_little_research" and g["says"].startswith("We looked and found no experiment on these two") and "weren't assigned by chance" in g["says"] and " SD, likely" not in g["figures"])
    c = items(spec(fb(), fb("explanation"), ADULT))["feedback_type"]
    check("K1 a difference without a rule: which side, how large, and in none of the numbers", c["kind"] == "difference_shown" and "an explained answer did better than the bare answer" in c["says"] and "none of the numbers" in c["says"])
    d = items(spec({}, {"principles": ["generation"]}))["principle:generation"]
    check("K1 not looked up: no figures, no research", d["kind"] == "not_looked_up" and d["figures"] is None and d["research"] is None)

    def sentence(lo, hi):
        return DK.says({**good, "size": (lo + hi) / 2, "interval": [lo, hi]}, "self_explanation")
    check("K1 a range within .20 on both sides: small. Past it: may matter, and unlikely on a side only where that end is within .10", "it is small" in sentence(-.2, .2) and "is unlikely to hurt" in sentence(-.1, .21) and "is unlikely to help" in sentence(-.21, .1)
          and all("either way" in sentence(*x) for x in ((-.21, .21), (-.11, .21), (-.21, .11))) and all("doesn't mean they work equally well" in sentence(*x) for x in ((-.01, .01), (-.2, .2), (-.9, .9))))
    t, tp = (items(spec(fb(), fb(timing="delayed"), who))["feedback_timing"] for who in (ADULT, None))
    check("K1 feedback at once or later: a narrow range for adults; for pupils a wide one, and studies that differ a lot", "it is small" in t["says"] and "either way" in tp["says"] and "Studies differ a lot" in tp["says"])
    up, down = (DK.says({**good, **shown, "size": s, "interval": iv}, "self_explanation") for s, iv in ((.3, [.1, .5]), (-.3, [-.5, -.1])))
    check("K1 the direction follows the sign", "asking learners to explain did better than not asking" in up and "not asking did better than asking learners to explain" in down)
    firm = {**good, **shown}
    check("K1 a difference that rests on one paper says so in the finding, and the advice only leans", "Most of this comes from one paper" in c["says"] and c["what_you_can_do"] == "Lean towards an explained answer, for learners like those studied."
          and "one paper" not in DK.says(firm, "self_explanation") and DK.advice(firm, "self_explanation").startswith("Go by the research")
          and "Lean towards not asking" in DK.advice({**firm, "size": -.3, "rests_on_one_paper": True}, "self_explanation"))
    check("K1 can't tell them apart: a wide range advises to try both, a narrow one doesn't", "try both" in a["self_explanation"]["what_you_can_do"] and "try both" not in t["what_you_can_do"])
    check("K1 places in a line of 100", [DK.places(x) for x in (0, .2, -.2, .5, 1)] == [0, 8, 8, 19, 34])

    # ---- K2
    m = items(spec({}, {**EXPLAIN, "sequencing_control": "learner"}))
    check("K2 two at once: one item for each", set(m) == {"self_explanation", "learner_choice"})
    m = blocks(RUNS["explain, and more practice"])[0]
    check("K2 mixed with more practice: the simulated difference covers the practice only", m["simulated_difference_covers"] == ["how much they practise in a session"] and [i["choice"] for i in m["not_simulated"]] == ["self_explanation"])
    check("K2 only in something the simulator can feel: nothing to say", blocks(spec({}, {"attempts_per_skill": 5})) == [] and DK.render([]) == [])

    # ---- K3
    p = items(spec(fb(), fb("explanation")))["feedback_type"]
    check("K3 an explained answer: too little research for pupils, a difference for adults", p["kind"] == "too_little_research" and c["kind"] == "difference_shown" and "So far, and not enough to go by" in p["says"] and "We found only 2 experiments, by 2 research groups" in p["says"])
    kr = items(spec(fb("none"), fb("kr")))["feedback_type"]
    ch = items(spec({}, {"sequencing_control": "learner"}))["learner_choice"]
    check("K3 pupils, and research on adults: says so", kr["about_your_learners"] is False and "on others" in kr["for_whom"] and "school pupils" in kr["for_whom"])
    mixed = {"learner_choice": [{**research["learner_choice"][0], "papers": 6, "experiments": 6, "learners": {"adults": 5, "school_pupils": 1}, "sources": [f"10.1000/made-up-{i}" for i in range(6)]}]}
    few_of_them = items(spec({}, {"sequencing_control": "learner"}), research=mixed)["learner_choice"]
    check("K3 pupils, and one paper of six on them: mostly on others", few_of_them["about_your_learners"] is False and "only 1 of the 6 papers had school pupils" in few_of_them["for_whom"])
    check("K3 learners choosing: pupils and adults each get their own papers", ch["about_your_learners"] is True and ch["research"]["learners"] == {"school_pupils": 8} and items(spec({}, {"sequencing_control": "learner"}, ADULT))["learner_choice"]["research"]["learners"] == {"adults": 5})
    check("K3 adults: about them, and nothing said", all(items(spec(x, y, ADULT))[k]["for_whom"] is None for x, y, k in ((fb("none"), fb("kr"), "feedback_type"), ({}, {"sequencing_control": "learner"}, "learner_choice"))))
    check("K3 children under 6: on others", items(spec({}, EXPLAIN, {"age_years": [4, 5]}))["self_explanation"]["about_your_learners"] is False)

    # ---- K4
    unsaid = {"an unknown field": ({}, {"background_music": True}), "a principle without a rule": ({}, {"principles": ["generation"]}), "a feature without a rule": ({}, {"features": ["streaks"]}),
              "two gaps of minutes, one longer": ({"gap_minutes": 5}, {"gap_minutes": 45}), "a pair nobody compared": (fb("explanation"), fb("kr"))}
    for name, (x, y) in unsaid.items():
        i = items(spec(x, y))
        check(f"K4 not looked up: {name}", len(i) == 1 and {v["kind"] for v in i.values()} == {"not_looked_up"})
    w = items(spec({}, EXPLAIN, WORDS, True))
    check("K4 not looked up: a word list, where the entries are on skills", w["self_explanation"]["kind"] == "not_looked_up")
    every = [spec({}, EXPLAIN), spec(fb(), fb("explanation")), spec(fb(), fb(timing="delayed")), spec({}, {"sequencing_control": "learner"}), spec({}, {"difficulty_order": "easy_first"}), spec({}, {"gap_minutes": 9})]
    check("K4 without entries, everything is not looked up", all(i["kind"] == "not_looked_up" for r in ({}, None) for s in every for i in items(s, research=r).values()) and all(items(s, research={}) for s in every))

    # ---- K8
    first = items(spec({}, {"principles": ["productive-failure"]}))["principle:productive-failure"]
    u, pr = first["by_outcome"]
    check("K8 a problem first: it depends, with understanding and procedures side by side", first["kind"] == "depends" and first["says"].startswith("It depends on what you want learners to be able to do") and first["what_you_can_do"] is None
          and (u["kind"], pr["kind"]) == ("difference_shown", "no_difference_shown"))
    check("K8 not knowing what rests on one paper costs the firm advice, and is said; so is what holds for grades 2 to 5", u["what_you_can_do"].startswith("Lean towards a problem first") and "doesn't say how much rests on any one paper" in u["says"] and "grades 2 to 5" in u["says"])
    check("K8 learners not given: not known, never covered", pr["about_your_learners"] is None and pr["for_whom"] == "The review doesn't say which learners these results are from." and "like those studied" not in pr["what_you_can_do"]
          and DK.advice({**good, **counted, "learners": "not_given"}, "self_explanation") == "Go by the research.")
    check("K8 results are called results, and that one study can have several is said", u["says"].startswith("81 results from the studies in a review that assigned learners by chance") and pr["says"].startswith("51 results") and "experiment" not in u["says"] + pr["says"]
          and "several results can come from the same study" in u["figures"])
    md = "\n".join(DK.render(blocks(spec({}, {"principles": ["productive-failure"]}))))
    check("K8 the report has one heading and both outcomes under it", md.count("trying a problem before being taught.") == 1 and md.index("It depends on what") < md.index("**Understanding the idea") < md.index("**Carrying out procedures") and md.count("*What you can do:*") == 2)
    alike = [{**good, "outcome": "one"}, {**good, "outcome": "other"}]
    same = items(spec({}, EXPLAIN), research={"self_explanation": alike})["self_explanation"]
    check("K8 two outcomes that agree: no \"it depends\"", same["kind"] == "no_difference_shown" and same["says"] is None and len(same["by_outcome"]) == 2)
    opposite = [{**good, **shown, "outcome": "one"}, {**good, **shown, "outcome": "other", "size": -.3, "interval": [-.5, -.1], "without_one_paper": [-.6, -.05]}]
    check("K8 two differences that point different ways: it depends", items(spec({}, EXPLAIN), research={"self_explanation": opposite})["self_explanation"]["kind"] == "depends")
    gm = items(spec({}, {"principles": ["growth-mindset-messaging"]}))["principle:growth-mindset-messaging"]
    check("K8 a growth-mindset message, pupils: open, with the reasons and no size", gm["kind"] == "too_little_research" and gm["what_you_can_do"].startswith("Treat it as open") and "best studies" in gm["says"]
          and "Not all of the review's studies assigned learners by chance" in gm["says"] and "nothing may be left of it" in gm["says"] and " SD" not in gm["says"] + gm["figures"])
    lean = {**good, **shown, "without_one_paper": [.01, .4], "size": .1}
    check("K8 small means the whole likely range within .20, on either side", DK.advice({**lean, "interval": [.05, .2]}, "self_explanation").startswith("The difference is small") and DK.advice({**lean, "interval": [.05, .21]}, "self_explanation").startswith("Go by")
          and DK.advice({**lean, "size": -.1, "interval": [-.2, -.05]}, "self_explanation").startswith("The difference is small"))
    told = {n: items(spec(fb(x), fb("kr"), ADULT))["feedback_type"] for n, x in (("nothing", "none"), ("the answer", "immediate_correct"), ("why", "explanation"))}
    check("K8 told right or wrong: what LearnerSim has no rule for is said against every other kind", all("no rule yet for what learners gain from being told right or wrong" in i["no_rule_for"] for i in told.values()))
    check("K8 and the simulated difference is said to be about something else, but not where there is none", "doesn't show what this feedback does" in told["the answer"]["no_rule_for"] and "doesn't show" in told["why"]["no_rule_for"] and "below" not in told["nothing"]["no_rule_for"])
    wl = items(spec({"order": "blocked"}, {"order": "interleaved"}, {**WORDS, **ADULT}, True))["order"]
    check("K8 a word list, kinds mixed or apart: too little research, by one group", wl["kind"] == "too_little_research" and "by only 1 research group" in wl["says"] and " SD, likely" not in wl["figures"])

    # ---- K9
    says_what = {"corrective": ("what went wrong and how to fix it. It runs that side as the bare answer", None), "epistemic": ("asked for their reasons. It runs that side as", "saying nothing"), "feed_forward": ("told what to do next. It runs that side as", "saying nothing")}
    for kind, (words, stand_in) in says_what.items():
        against = {o: items(spec(fb(o), fb(kind)))["feedback_type"] for o in ("immediate_correct", "kr", "none", "explanation")}
        check(f"K9 {kind}: against every other kind, no rule is said, and what runs in its place", all("LearnerSim has no rule yet for what learners gain from being" in i["no_rule_for"] and "It runs" in i["no_rule_for"] for i in against.values())
              and words in against["immediate_correct"]["no_rule_for"] and (stand_in or "bare answer") in against["immediate_correct"]["no_rule_for"])
        check(f"K9 {kind}: too little research against the right answer and against right or wrong, no size", all(against[o]["kind"] == "too_little_research" and all(" SD" not in f["figures"] for f in against[o].get("by_outcome") or [against[o]]) for o in ("immediate_correct", "kr")))
        check(f"K9 {kind}: against right or wrong, both gaps are said", "nor for" in against["kr"]["no_rule_for"])
        plan = C.compile_design(spec(fb(), fb(kind)), levers)
        check(f"K9 {kind}: logged as a hole, for that arm alone", [h["id"] for h in plan["holes"] if h["id"].endswith("-feedback")] == [f"no-{kind.replace('_', '-')}-feedback"])
    ff = blocks(spec(fb(), fb("feed_forward")))[0]
    check("K9 a number is printed only where the stand-ins differ, and is said not to be about the feedback", ff["simulated_difference_covers"] == ["what learners are told after a try"] and "doesn't show what this feedback does" in ff["not_simulated"][0]["no_rule_for"]
          and all(blocks(s)[0]["simulated_difference_covers"] == [] for s in UNRULED.values()) and blocks(spec(fb("none"), fb("feed_forward"), WORDS, True))[0]["simulated_difference_covers"] == [])
    ep = items(spec(fb(), fb("epistemic")))["feedback_type"]
    check("K9 a search that found nothing is said as that, and never as learners studied", ep["says"].startswith("We looked and found no experiment on these two that we could read and count") and ep["figures"].startswith("none; searched in 2026") and ep["about_your_learners"] is None and ep["for_whom"] is None)
    for other in ("immediate_correct", "kr"):
        both = items(spec(fb(other), fb("corrective")))["feedback_type"]["by_outcome"]
        check(f"K9 corrective against {other}: grammar and other subjects stand apart, each named, and the one on grammar says that it is about nothing else", [f["outcome"] for f in both] == ["subjects other than language", "grammar in a foreign language"]
              and "says nothing yet about other subjects" in both[1]["figures"] and "grammar" not in both[0]["says"])
    try:
        C.compile_design(spec(fb(), fb("feed-forward")), levers)
        check("K9 refused: a kind that doesn't exist", False)
    except ValueError:
        check("K9 refused: a kind that doesn't exist", True)

    # ---- K5
    s1 = spec({}, EXPLAIN)
    s2 = copy.deepcopy(s1)
    s2.update(title="Explained answers, easy first, equally well", name="t-other")
    for x in s2["arms"]:
        x["phases"][1]["name"] = "Learners choose easy tasks first and explain, feedback later"
    s3 = copy.deepcopy(s1)
    s3["arms"][0]["phases"][1]["name"] = "Self-explanation"

    def bare(sp):
        return [(i["choice"], i["kind"], i["values"]) for b in blocks(sp) for i in b["not_simulated"]]
    check("K5 names and titles change nothing", bare(s1) == bare(s2) == bare(s3))

    # ---- K7
    off, on = items(RUNS_EXPLAINED)["feedback_type"], items(RUNS_EXPLAINED, on=True)["feedback_type"]
    check("K7 the option is named where it applies, and only there", "off by default" in off["option"] and not off["simulated_by_assumption"] and c["option"] is None
          and items(spec(fb(), fb("explanation"), {"subject": "science"}))["feedback_type"]["option"] is None and t["option"] is None)
    check("K7 on: the research stays as it is, and the number is an assumption", on["simulated_by_assumption"] and "is on" in on["option"] and on["says"] == off["says"]
          and "by assumption" in " ".join(blocks(RUNS_EXPLAINED, on=True)[0]["simulated_difference_covers"]))

    # ---- W1
    text = "\n".join("\n".join(DK.render(blocks(s))) for s in [*every, *RUNS.values(), spec(fb(), fb("explanation"), ADULT), spec(fb("none"), fb("kr")), spec({"difficulty_order": "hard_first"}, {"difficulty_order": "easy_first"}),
                                                          *(spec(fb(x), fb("kr")) for x in ("immediate_correct", "explanation")), *(spec(fb(x), fb(y)) for y in STANDS_IN for x in ("immediate_correct", "kr", "corrective") if x != y), *UNRULED.values(), *(spec({}, {"principles": [x]}) for x in ("productive-failure", "growth-mindset-messaging")),
                                                          spec({"order": "blocked"}, {"order": "interleaved"}, WORDS, True)])
    left = text.replace("That doesn't mean they work equally well.", "")
    check("W1 nothing is called equal, and no long dash", "work equally well" in text and not re.search(DK.NEVER, left) and not re.search("[\u2013\u2014]", text))

    check("W1 being told right or wrong is never called no feedback", not re.search(r"(?i)no feedback", text))

    # ---- N1
    ids = {"no-difficulty-order", "no-gap-within-day", "learner-sequencing-not-represented"}
    plain, said = (C.compile_design(spec({}, x), levers) for x in ({}, NEW))
    ops = [[x["sessions"] for x in q["arms"]] for q in (plain, said)]
    check("N1 the new fields change no run and are logged as holes", ops[0] == ops[1] and plain["worlds"] == said["worlds"] and ids <= {h["id"] for h in said["holes"]} and not ids & {h["id"] for h in plain["holes"]})
    for k, v in {"difficulty_order": "easiest", "gap_minutes": 1440, "sequencing_control": "parent"}.items():
        try:
            C.compile_design(spec({}, {k: v}), levers)
            check(f"N1 refused: {k} {v}", False)
        except ValueError:
            check(f"N1 refused: {k} {v}", True)

    # ---- P1, K6
    examples = sorted(p.stem for p in (EV / "designs").glob("*.yaml"))
    jobs = [(w, how) for w in [*examples, *RUNS] for how in ("all", "emptied")] + [(w, "said") for w in RUNS] + [(w, "all") for w in UNRULED]

    def launch(job):
        p = subprocess.run([sys.executable, __file__, "--child", *job], capture_output=True, text=True)
        return job, json.loads(p.stdout.splitlines()[-1]) if p.returncode == 0 else p.stderr[-600:]
    with ThreadPoolExecutor(4) as ex:
        got = dict(ex.map(launch, jobs))
    for w in [*examples, *RUNS]:
        x, y = got[w, "all"], got[w, "emptied"]
        if isinstance(x, str) or isinstance(y, str):
            print(x if isinstance(x, str) else y)
        check(f"P1 {w}: the same plan and the same records without the entries", isinstance(x, dict) and x == y)
    for w in RUNS:
        x, y = got[w, "all"], got[w, "said"]
        ok = isinstance(x, dict) and isinstance(y, dict)
        check(f"N1 {w}: the new fields move nothing but where they are listed", ok and x["run"] == y["run"] and x["plan"].keys() == y["plan"].keys() and "holes" in (d := {k for k in x["plan"] if x["plan"][k] != y["plan"][k]}) and d <= LISTED)

    for w in UNRULED:
        arms = got[w, "all"]["run"].get("arms") if isinstance(got[w, "all"], dict) else None
        if not arms:
            print(got[w, "all"] if isinstance(got[w, "all"], str) else sorted(got[w, "all"]["run"]))
        check(f"K9 {w}: every learner ends exactly where the stand-in leaves them", bool(arms) and arms["one"] == arms["two"])

    def aggregate(what):
        with tempfile.TemporaryDirectory() as folder:
            keep, E.RUNS = E.RUNS, Path(folder)
            f = Path(folder) / "spec.yaml"
            f.write_text(json.dumps(RUNS[what]))
            plan = C.compile_design(copy.deepcopy(RUNS[what]), levers)
            (E.RUNS / plan["run_id"]).mkdir()
            for world in plan["worlds"]:          # the base run stands in for every world
                (E.RUNS / plan["run_id"] / f"{world}-seed0.json").write_text(json.dumps({"world": world, "seed": 0, "seconds": 0.0, "harness": E.WA.HARNESS, **got[what, "all"]["run"]}))
            agg = E.aggregate_design(f, levers)
            E.RUNS = keep
        return agg
    for what in RUNS:
        if not isinstance(got[what, "all"], dict):
            check(f"K6 {what}", False)
            continue
        agg = aggregate(what)
        kinds = {(row["comparisons"]["two"].get("tie") or {}).get("kind") for row in agg["outputs"].values()}
        block = agg["not_simulated"]
        same = bool(block) and not block[0]["simulated_difference_covers"]
        md = R.render_design(agg)
        check(f"K6 {what}: called the same run only where every learner ends the same", same == (kinds == {"nothing"}) and ("It runs them as the same design" in md) == same)
        check(f"K6 {what}: the part stands above the numbers, and the sentence for a tie points to it", (DK.TITLE in md) == bool(block) and (not block or md.index(DK.TITLE) < md.index("## Outputs by arm"))
              and ("at the top of this report" in md) == (bool(block) and kinds != {None}))

    # ---- K10: the entries on working together, pictures, layout and waiting until learners are ready
    def one(choice, pair, who):
        return [DK._found(e, choice, [who]) for e in DK.find(research, {"choice": choice, "pair": pair}, "component", [who])]
    yes = ["yes", "no"]
    gate = {w: one("pack_gate", yes, w) for w in ("school_pupils", "adults")}
    check("K10 waiting until ready, pupils: no difference shown on either test, and at most a small one on a standardized one", [f["kind"] for f in gate["school_pupils"]] == ["no_difference_shown"] * 2
          and "it is small" in gate["school_pupils"][1]["says"])
    check("K10 waiting until ready, adults: ahead on both tests, and the second says that not all were assigned by chance", [f["kind"] for f in gate["adults"]] == ["difference_shown"] * 2 and "Not all of the review's studies" in gate["adults"][1]["says"])
    check("K10 waiting until ready: leans at most, for pupils and for adults", not any(f["what_you_can_do"].startswith("Go by") for w in gate for f in gate[w]) and gate["adults"][0]["what_you_can_do"].startswith("Lean"))
    check("K10 waiting until ready: each entry is about one kind of learner, and later college tests stand in the adults' only", all(f["about_your_learners"] for f in gate["school_pupils"]) and all(f["about_your_learners"] for f in gate["adults"])
          and "+0.71" in gate["adults"][0]["figures"] and "+0.71" not in "".join(f["figures"] for f in gate["school_pupils"]))
    waits = C.load_spec(EV / "designs" / "b-worked-examples-fading.yaml")
    for what in ("mastery of pack 1", "the class has finished mixed practice"):
        gates = [u for x in waits["arms"] for u in x.get("pattern") or [] if u.get("advance_when")]
        for u in gates:
            u["advance_when"] = what
        got = items(waits)["pack_gate"]
        check(f"K10 a gate worded '{what}' opens with what the research is about", bool(gates) and got["says"].startswith("This is about waiting until learners reach a set level on a test. If your design waits for something else, it doesn't apply."))
    together = one("peer_discussion", yes, "school_pupils")[0]
    check("K10 working together: the size for learners assigned by chance leads, only leans, and never counts as covering the design's learners", together["research"]["size"] == .27 and together["what_you_can_do"] == "Lean towards talking it over with others." and together["about_your_learners"] is None)
    check("K10 pictures: about understanding a text, named before anything else", one("principle:dual-coding", yes, "adults")[0]["research"]["outcome"] == "understanding a text just read")
    pics = {w: one("principle:dual-coding", yes, w) for w in ("school_pupils", "adults")}
    check("K10 pictures: pupils and adults each get their own papers, both open, without a size", [len(v) for v in pics.values()] == [1, 1] and "grades 1 to 6" in pics["school_pupils"][0]["says"] and "adults" in pics["adults"][0]["says"]
          and all(v[0]["kind"] == "too_little_research" and " SD" not in v[0]["says"] + v[0]["figures"] and "in front of them during the test" in v[0]["says"] for v in pics.values()))
    check("K10 a lead that needs one of many papers isn't said to come mostly from it", "Without one of the papers" in DK.says({**research["feedback_type"][0], "experiments": 40, "papers": 30, "rests_on_one_paper": True}, "feedback_type") and "Most of this comes" in one("feedback_type", ["explanation", "immediate_correct"], "adults")[0]["says"])
    check("K10 layout: only leans, and the principle by name says the same as the field", one("presentation", ["split", "integrated"], "adults")[0]["what_you_can_do"].startswith("Lean towards")
          and one("presentation", ["integrated", "split"], "adults")[0]["says"] == one("principle:split-attention", yes, "adults")[0]["says"])
    check("K10 a layout with only some parts apart has no entry", not one("presentation", ["integrated", "split-1"], "adults"))
    # ---- K11: concrete first, goals, points, a time limit, a growth-mindset message, when feedback comes
    pupils, adults = "school_pupils", "adults"
    two = {c: {w: one(c, pair, w) for w in (pupils, adults)} for c, pair in {"principle:concrete-to-abstract": yes, "principle:goal-setting": yes, "points": yes, "timed": yes, "principle:growth-mindset-messaging": yes, "feedback_timing": ["immediate", "delayed"]}.items()}
    check("K11 one answer for pupils and one for adults", all(len(v) == 1 for c in two.values() for v in c.values()))
    kinds = {c: [v[w][0]["kind"] for w in (pupils, adults)] for c, v in two.items()}
    none, few, ahead = "no_difference_shown", "too_little_research", "difference_shown"
    check("K11 can't tell apart, too little research and a difference shown are kept apart", kinds == {"principle:concrete-to-abstract": [none, few], "principle:goal-setting": [none, none], "points": [few, few], "timed": [few, few],
          "principle:growth-mindset-messaging": [few, none], "feedback_timing": [none, none]})
    check("K11 where there is too little research, no size is given", all(f["research"].get("size") is None for c in two.values() for v in c.values() for f in v if f["kind"] == few))
    check("K11 what the research is about comes first", all(items(spec({}, more, who))[c]["says"].startswith("This is about " + about) for who in (None, ADULT) for c, more, about in [
        ("principle:concrete-to-abstract", {"principles": ["concrete-to-abstract"]}, "meeting an idea first in things"), ("principle:goal-setting", {"principles": ["goal-setting"]}, "a goal for marks or for work"),
        ("points", {"features": ["points_for_completion"]}, "points, badges, ranking lists and other game elements together"), ("timed", {"features": ["timed"]}, "a time limit while practising")]))
    check("K11 none of them says to go by the research", not any(f["what_you_can_do"].startswith("Go by") for c in two.values() for v in c.values() for f in v))
    check("K11 points: open, for pupils and adults, and says what happens to motivation once a reward stops", all(two["points"][w][0]["what_you_can_do"].startswith("Treat it as open") for w in (pupils, adults)) and all("once a reward for finishing was no longer on offer" in two["points"][w][0]["says"] for w in (pupils, adults)))
    check("K11 a goal: at most small for adults, open for pupils", "it is small" in two["principle:goal-setting"][adults][0]["says"] and "either way" in two["principle:goal-setting"][pupils][0]["says"])
    check("K11 a time limit: a pupils' design is told that the one experiment is with adults", two["timed"][pupils][0]["about_your_learners"] is False)
    check("K11 feedback timing, pupils: the finding says that another way of adding up has later feedback ahead", "later feedback is ahead for pupils by 0.22 SD (0.02 to 0.42)" in two["feedback_timing"][pupils][0]["says"])
    # ---- K12: practice that counts, a leaderboard, a belonging message, learners choosing
    four = {c: {w: one(c, yes, w) for w in (pupils, adults)} for c in ("feature:graded", "leaderboard", "principle:belonging", "learner_choice")}
    check("K12 one answer for pupils and one for adults", all(len(v) == 1 for c in four.values() for v in c.values()))
    check("K12 too little research on three of them, for pupils and for adults, and no size given", all(f["kind"] == few and f["research"].get("size") is None for c in ("feature:graded", "leaderboard", "principle:belonging") for v in four[c].values() for f in v))
    check("K12 no experiment that counts: practice that counts, with pupils; a leaderboard, with adults", [four[c][w][0]["research"]["papers"] for c, w in (("feature:graded", pupils), ("feature:graded", adults), ("leaderboard", pupils), ("leaderboard", adults))] == [0, 3, 1, 0])
    check("K12 choosing: can't tell apart, a loss that matters unlikely for pupils, open either way for adults", [four["learner_choice"][w][0]["kind"] for w in (pupils, adults)] == [none, none]
          and "unlikely to hurt" in four["learner_choice"][pupils][0]["says"] and "either way" in four["learner_choice"][adults][0]["says"])
    named = {"feature:graded": ({"features": ["graded"]}, False, "practice that counts for a small part"), "principle:belonging": ({"principles": ["belonging"]}, False, "a short exercise"), "leaderboard": ({"features": ["public_ranking"]}, True, None)}
    for c, (more, words, about) in named.items():
        for who in (None, ADULT):
            got = items(spec({}, more, {**(who or {}), **(WORDS if words else {})}, words))
            check(f"K12 a design that names it gets the entry, against one that doesn't: {c}, {'adults' if who else 'pupils'}", got[c]["kind"] == few and (about is None or got[c]["says"].startswith("This is about " + about)))
    check("K12 a leaderboard in skills practice: LearnerSim has a rule, so it isn't listed", "leaderboard" not in items(spec({"attempts_per_skill": 3}, {"features": ["public_ranking", "graded"]})))
    # ---- K13: help during practice: an AI helper, hints, a voice, asking why
    help_ = {c: {w: one(c, pair, w) for w in (pupils, adults)} for c, pair in {"feature:ai_answers": yes, "feature:ai_prompts": yes, "feature:narration_with_full_text": yes, "principle:redundancy": yes, "principle:elaboration": yes}.items()}
    check("K13 one answer for pupils and one for adults", all(len(v) == 1 for c in help_.values() for v in c.values()))
    check("K13 can't tell apart and too little research are kept apart, and no size where there is too little", {c: [v[w][0]["kind"] for w in (pupils, adults)] for c, v in help_.items()} == {"feature:ai_answers": [few, none], "feature:ai_prompts": [none, few],
          "feature:narration_with_full_text": [few, few], "principle:redundancy": [few, few], "principle:elaboration": [few, few]} and all(f["research"].get("size") is None for c in help_.values() for v in c.values() for f in v if f["kind"] == few))
    check("K13 an AI helper that gives answers: better work with it isn't learning, and it may matter either way", "that isn't learning" in help_["feature:ai_answers"][adults][0]["says"] and "either way" in help_["feature:ai_answers"][adults][0]["says"])
    check("K13 an AI helper that only prompts, pupils: any difference is small, and which grades it was tried in", "it is small" in help_["feature:ai_prompts"][pupils][0]["says"] and "grades 6 to 11" in help_["feature:ai_prompts"][pupils][0]["says"])
    check("K13 leaving out print that repeats the voice is the same finding, from the other side", all(help_["principle:redundancy"][w][0]["says"] == help_["feature:narration_with_full_text"][w][0]["says"] for w in (pupils, adults)))
    voice = items(spec({}, {"features": ["narration"]}))["feature:narration"]
    check("K13 a voice or print: one finding for each pace, both open, under a heading that doesn't blame the amount", voice["kind"] == few and voice["heading"] == DK.UNSOUND
          and [(f["outcome"], f["kind"]) for f in voice["by_outcome"]] == [("where the lesson sets the pace", few), ("where learners set the pace", few)])
    check("K13 a voice: open, for learners the review doesn't name", all(f["what_you_can_do"].startswith("Treat it as open") for f in voice["by_outcome"]) and all(f["about_your_learners"] is None for f in voice["by_outcome"]))
    check("K13 asking why, adults: a review of papers we couldn't open has a lead, and the finding names it", "+0.58 SD" in help_["principle:elaboration"][adults][0]["says"] and "this may well change" in help_["principle:elaboration"][adults][0]["says"])
    check("K13 a voice: no size, the reasons, and what it would read if the material was gone by the test", all(" SD" not in f["says"] + f["figures"] and all(x in f["says"] for x in ("doesn't say whether learners were assigned by chance", "in front of them during the test", "If the voice or print was gone by the test")) for f in voice["by_outcome"]))
    hint = items(spec({}, {"hints": "off"}, WORDS, True))["hints"]
    check("K13 hints in a word list: no experiment on asking for them, and what came nearest; in skills they have a rule", hint["kind"] == few and hint["research"]["papers"] == 0 and "the hint came unasked" in hint["says"] and blocks(RUNS["hints"]) == [])
    for more, c, about in (({"features": ["ai_answers"]}, "feature:ai_answers", "a chatbot or other AI that gives full answers"), ({"features": ["ai_prompts"]}, "feature:ai_prompts", "a chatbot or other AI set up to ask questions"),
                           ({"features": ["narration_with_full_text"]}, "feature:narration_with_full_text", "pictures or animations explained by a voice"), ({"principles": ["elaboration"]}, "principle:elaboration", "asking why a stated fact is so")):
        got = [items(spec({}, more, who))[c] for who in (None, ADULT)]
        check(f"K13 a design that names it gets the entry, and what it is about comes first: {c}", all(g["says"].startswith("This is about " + about) and not g["what_you_can_do"].startswith("Go by") for g in got))
    check("K13 a helper that answers against one that only prompts: each stands against practice without that helper", set(items(spec({"features": ["ai_answers"]}, {"features": ["ai_prompts"]}))) == {"feature:ai_answers", "feature:ai_prompts"})
    # ---- K14: how hard practice is
    easy = {w: one("feature:very_easy_practice", yes, w) for w in (pupils, adults)}
    check("K14 very easy practice: too little research, no experiment counted, no size, for pupils and for adults", all(len(v) == 1 and v[0]["kind"] == few and v[0]["research"]["papers"] == 0 and v[0]["research"].get("size") is None for v in easy.values()))
    check("K14 very easy practice: says that this isn't a full search, that who kept going may explain part, and that maths points both ways", all(x in v[0]["says"] for v in easy.values() for x in ("isn't from a full search", "part of this may come from who kept going", "easier practice went with more practice and more improvement", "gave the slowest learning", "Both are known here by their summaries only","doesn't settle it for maths either way")))
    got = [items(spec({}, {"features": ["very_easy_practice"]}, who))["feature:very_easy_practice"] for who in (None, ADULT)]
    check("K14 a design that names it gets the entry, what it is about comes first, and neither side is advised", all(g["says"].startswith("This is about practice set so that learners get nearly every answer right") and not g["what_you_can_do"].startswith(("Go by", "Lean")) for g in got))
    # ---- K15: help that thins out, the order of difficulty, learners' own examples and questions
    AGAINST = {"feature:fading_prompts": ("against prompts that stay", "against no prompts"), "feature:fading_steps": ("against problems with no steps shown", "against examples that keep every step"),
               "feature:own_examples": ("against examples they are given", "against studying the same again"), "feature:own_questions": ("against reading or studying again", "against questions they are given")}
    kinds = {c: {w: {f["research"]["outcome"]: f["kind"] for f in one(c, yes, w)} for w in (pupils, adults)} for c in AGAINST}
    check("K15 each has an answer for each thing that the others may get", all(set(kinds[c][w]) == set(AGAINST[c]) for c in AGAINST for w in (pupils, adults)))
    check("K15 two that can't be told apart, every other one too little research", {(c, w, o) for c in kinds for w in kinds[c] for o, k in kinds[c][w].items() if k != few} == {("feature:fading_steps", pupils, "against problems with no steps shown"), ("feature:own_questions", adults, "against reading or studying again")}
          and kinds["feature:fading_steps"][pupils]["against problems with no steps shown"] == kinds["feature:own_questions"][adults]["against reading or studying again"] == none)
    steps, asked = (next(f for f in one(c, yes, w) if f["kind"] == none) for c, w in (("feature:fading_steps", pupils), ("feature:own_questions", adults)))
    check("K15 worked steps taken out: each paper's own lead is named, and that a fixed plan wasn't ahead in one", all(x in steps["says"] for x in ("Each paper on its own reports a lead", "a fixed plan was not", "either way")))
    check("K15 own questions: the papers disagree, both sides named, and they differ a lot", all(x in asked["says"] for x in ("The papers clearly disagree", "read again did far better", "clearly ahead a week later", "Studies differ a lot")))
    for f, c, about in (("fading_prompts", "feature:fading_prompts", "written prompts, question frames"), ("fading_steps", "feature:fading_steps", "worked steps taken out one by one"), ("own_examples", "feature:own_examples", "learners who make up examples"), ("own_questions", "feature:own_questions", "learners who write questions")):
        got = [items(spec({}, {"features": [f]}, who))[c] for who in (None, ADULT)]
        check(f"K15 a design that names it gets both, what it is about comes first, and no side is advised: {f}", all(g["says"].startswith("This is about " + about) and len(g["by_outcome"]) == 2 and not any(x["what_you_can_do"].startswith(("Go by", "Lean")) for x in g["by_outcome"]) for g in got))
    cue = items(spec({}, {"features": ["shrinking_cues"]}, WORDS, True))["feature:shrinking_cues"]
    check("K15 word cues that get shorter: one team, adults, the same day; no size; in skills nobody has looked", cue["kind"] == few and "one team, tested the same day" in cue["says"] and cue["research"].get("size") is None and items(spec({}, {"features": ["shrinking_cues"]}))["feature:shrinking_cues"]["kind"] == "not_looked_up")
    order = {o: items(spec({"difficulty_order": o[0]}, {"difficulty_order": o[1]}))["difficulty_order"] for o in (("easy_first", "mixed"), ("easy_first", "hard_first"), ("hard_first", "mixed"))}
    check("K15 the order of difficulty: all three pairs looked up, none settled, and one class against one other class isn't counted", all(v["kind"] == few for v in order.values()) and [v["research"]["papers"] for v in order.values()] == [2, 2, 0] and "can't tell the order from the class" in order[("easy_first", "hard_first")]["says"]
          and "doesn't say whether learners were assigned by chance" in order[("hard_first", "mixed")]["says"])
    check("K15 fewer worked steps from session to session still has a rule, and isn't listed", blocks(spec({"assist_share": 1.0}, {"assist_share": [1.0, 0.5, 0.0]})) == [])
    # ---- K16: quizzes, how often, tests that go back, a second try, lessons at home
    NAMES = {"quizzes": "quizzes as a part of the course", "more_quizzes": "giving quizzes more or less often", "cumulative_tests": "quizzes or tests during a course that also cover", "retakes": "letting learners take a test again",
             "lessons_at_home": "meeting new material at home"}
    tests = {n: {w: one(f"feature:{n}", yes, w) for w in (pupils, adults)} for n in NAMES}
    check("K16 one answer for pupils and one for adults", all(len(v) == 1 for n in tests.values() for v in n.values()))
    check("K16 quizzes, pupils: ahead; lessons at home, pupils: can't tell apart; every other one too little research, and no size", {(n, w): v[0]["kind"] for n, x in tests.items() for w, v in x.items() if v[0]["kind"] != few} == {("quizzes", pupils): ahead, ("lessons_at_home", pupils): none}
          and all(v[0]["research"].get("size") is None for x in tests.values() for v in x.values() if v[0]["kind"] == few))
    quiz, home = tests["quizzes"][pupils][0], tests["lessons_at_home"][pupils][0]
    check("K16 quizzes, pupils: leans and no more, by chance, for school pupils, and says what missing studies may do to it", quiz["what_you_can_do"] == "Lean towards having quizzes, for learners like those studied." and quiz["about_your_learners"] is True
          and all(x in quiz["says"] for x in ("36 studies that assigned learners by chance", "nothing may be left of it", "in none of the numbers below")) and "all with school pupils" in quiz["figures"])
    check("K16 lessons at home, pupils: it may matter either way, and more than the place differed", "either way" in home["says"] and "more than the place differed" in home["says"])
    check("K16 how often: no experiment counted for pupils, three for adults", [tests["more_quizzes"][w][0]["research"]["papers"] for w in (pupils, adults)] == [0, 3])
    for n, about in NAMES.items():
        got = [items(spec({}, {"features": [n]}, who))[f"feature:{n}"] for who in (None, ADULT)]
        check(f"K16 a design that names it gets the entry, what it is about comes first, and nobody is told to go by it: {n}", all(g["says"].startswith("This is about " + about) and not g["what_you_can_do"].startswith("Go by") for g in got))
    whole = {**unprinted, "all_learners": pupils}
    taken = {k: v for k, v in {**good, **whole}.items() if v is not None}
    check("K16 all_learners: passes for a review that doesn't print its papers; it is about those learners, and on others for everybody else", not refused(**whole) and DK._whom(taken, [pupils]) == (True, None)
          and all(DK._whom(taken, w)[0] is False and "**This research is on others:** school pupils. Yours include adults" in DK._whom(taken, w)[1] for w in ([adults], [pupils, adults])))
    check("K16 refused: all_learners with a kind nobody knows, where the papers are counted, or with learners counted as well", refused(**{**whole, "all_learners": "everyone"}) and refused(all_learners=adults) and refused(**{**whole, "learners": {pupils: 25}}))

    def beside(second):
        try:
            DK.check({"self_explanation": [taken, {**taken, **second}]})
        except DK.Refused:
            return False
        return True
    check("K16 all_learners: an entry on other learners may stand beside it, one on the same may not", beside({"all_learners": adults}) and not beside({}))
    # ---- K17: activities or a lecture; whether books were open in the tests
    act = {w: one("feature:class_activities", yes, w) for w in (pupils, adults)}
    check("K17 activities, college: leans and no more, 15 by chance, the range widened by judgement, and never that the review doesn't say how many", len(act[adults]) == 1 and act[adults][0]["what_you_can_do"] == "Lean towards activities in class, for learners like those studied."
          and all(x in act[adults][0]["says"] for x in ("Fewer than half", "15 of these studies", "by our own judgement")) and "doesn't say how many" not in act[adults][0]["says"] and "+0.52 SD (+0.42 to +0.62)" in act[adults][0]["figures"])
    check("K17 activities, pupils: the research is on others", act[pupils][0]["about_your_learners"] is False and "**This research is on others:** adults" in act[pupils][0]["for_whom"])
    check("K17 two leads that open books could account for say so", all("a little over a third of the tests being open could account for this lead" in f["figures"] for f in (tests["quizzes"][pupils][0], one("principle:productive-failure", yes, pupils)[0])))
    check("K17 refused: open_books with another word, or on an entry with no size", refused(open_books="yes") and refused(**few_, **two, open_books="closed") and not refused(open_books="closed"))

    def line(more, who=None, first=None):
        return DK.OPEN_BOOKS in DK.render(blocks(spec(first or {}, more, who)))
    check("K17 the line on open books: under a size that leaves it open, for a review and for papers put together here", line({"features": ["quizzes"]}) and line({"features": ["lessons_at_home"]}) and line({"principles": ["goal-setting"]}, ADULT))
    check("K17 not under a finding with no size, nor one that has counted it already", not line({"features": ["retakes"]}) and not line({"features": ["class_activities"]}, ADULT) and not line({"presentation": "integrated"}, ADULT, {"presentation": "split"}))
    # ---- P2
    for name in examples:
        agg = json.loads((EV / "out" / f"{name}.json").read_text())
        sp = C.load_spec(EV / "designs" / f"{name}.yaml")
        check(f"P2 {name}: the committed report holds today's part", agg.get("not_simulated") == json.loads(json.dumps(blocks(sp))) and R.render_design(agg) == (EV / "out" / f"{name}.md").read_text())
    return 1 if FAILED else 0


RUNS_EXPLAINED = spec(fb(), fb("explanation"))
if __name__ == "__main__":
    if "--child" in sys.argv:
        child(*sys.argv[-2:])
    else:
        sys.exit(main())
