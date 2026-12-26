"""Two designs with the same result for every learner get a sentence and no number (model/evaluator/ties.py).

  T1 being told only right or wrong, against nothing, on a skill: the evaluator says that nothing responds. The report prints no size, no winner and no +0.000 for that pair, and does print them for a pair
     that differs in the same report
  T2 the same pair on a word list, where a source supports the tie: the same sentence, and it is true there too
  T3 a hair: one learner's knowledge moved by a billionth before one arm. Every check comes out the same for everyone, and the pair does NOT get the sentence of T1
  T4 a check on which everybody scores 0, or everybody 1 (made-up records): the sentence is about the check. A check made far too hard in the simulator: some learners guess right, so the two sides differ
     by luck and it is not a tie. Two designs that taught differently are never told that nothing responds
  T5 a list recalled once or four times, checked at once: the same on that check only, and a size on the later one
  T6 one learner different in one world and seed, or an output nobody has: no tie. A record from before the fingerprint: never "nothing responds"
  T7 reading the fingerprint changes nothing and draws nothing; it moves when any array moves
  T8 the committed example reports, which hold no tie, render as before to the last character
  PLANTED FAULT a finder that looks at the scores alone gives the hair of T3 the sentence of T1, so T3 would catch it

Simulated learners on a spent seed only; results are compared, never printed.
    python3 checks/test_ties.py          # under a minute; exit 1 if any check fails
"""
import copy
import json
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "model" / "evaluator"
sys.path[:0] = [str(EV), str(ROOT / "model")]
import ties as TI  # noqa: E402

FAILED = []
POP = {"age_years": [8, 9], "subject": "mathematics", "setting": "class_led", "language_of_instruction": "English", "prior_attainment": "mixed", "content_vs_grade": "at", "prior_spread": "unknown",
       "cohort_size": "large", "ell_share": "unknown", "delayed_checks_planned": "yes", "sequencing_control": "system", "feedback_available": "immediate", "motivation_orientation": "unknown",
       "stakes": "low", "goal_horizon": "weeks", "anxiety": "unknown", "self_efficacy": "unknown", "reading_level": "unknown"}


def arm(name, n, feedback, ref=False):
    fb = {"type": feedback, "timing": "immediate"}
    return {"name": name, **({"reference": True} if ref else {}), "phases": [{"name": "Teach", "activity": "lesson", "sessions": [0]},
            {"name": "Practice", "activity": "retrieval", "sessions": [0], "attempts_per_skill": n, "feedback": fb}]}


def spec(name, arms, words=False):
    return {"name": name, "title": name, "population": {**POP, **({"subject": "second-language vocabulary"} if words else {})},
            "content": {"skills": 1 if words else 2, "items_per_skill": 20, "content_type": "word_lists" if words else "procedures", "content_confusable": "no", "format": "cr"},
            "arms": arms, "checks": {"end_day": 0, "delayed_days": [7]}, "outputs": ["immediate", "delayed_7", "practice_accuracy"], "run": {"n_learners": 50, "seeds": [0]}}


FEEDBACK = [arm("nothing", 6, "none", True), arm("right-or-wrong", 6, "kr"), arm("answer", 6, "immediate_correct")]
SPECS = {"skill": spec("t-ties-skill", FEEDBACK), "list": spec("t-ties-list", FEEDBACK, True), "hair": spec("t-ties-hair", FEEDBACK[:2]),
         "too hard": spec("t-ties-hard", [arm("two", 2, "none", True), arm("six", 6, "none")]),
         "once": spec("t-ties-once", [arm("once", 1, "immediate_correct", True), arm("four", 4, "immediate_correct")], True)}


def check(name, ok):
    print(f"{'passed' if ok else 'FAILED'}  {name}", flush=True)
    if not ok:
        FAILED.append(name)


def child(what):
    """One run in the base world, in this process (the world module is set up before it is first imported)."""
    import compile as C
    import evaluate as E
    levers = C.load_levers()
    plan = C.compile_design(copy.deepcopy(SPECS[what]), levers)
    if what == "hair":
        real = E.run_arm

        def moved(W, b, a, plan, targets, seed):
            if a["name"] == "right-or-wrong":
                b.theta[0, targets[0]] += 1e-9
            return real(W, b, a, plan, targets, seed)
        E.run_arm = moved
    if what == "too hard":
        score = E.WA.test_score_items
        E.WA.test_score_items = lambda *a, **k: score(*a, **{**k, "offset": 60.0})
    r = (E.run_facts if plan["engine"] == "facts" else E.run_component)(plan, "base", 0, levers)
    if what == "skill":      # T7, on the classroom of this process
        W = sys.modules["world"]
        w = W.build(0)
        rng, one = json.dumps(w.rng.bit_generator.state, default=str), TI.end_state(w)
        same = TI.end_state(w) == one and json.dumps(w.rng.bit_generator.state, default=str) == rng and TI.end_state(W.build(0)) == one
        moves = True
        for k in ("theta", "stab", "last_seen", "beta"):
            x = getattr(w, k)
            old = x.flat[0]
            x.flat[0] = np.nextafter(old, np.inf) if x.dtype.kind == "f" else old + 1
            moves &= TI.end_state(w) != one
            x.flat[0] = old
        r["t7"] = [same, bool(moves)]
    print(json.dumps(r))


def report(what, run):
    """The aggregate and the report of one design, the base run standing in for every world it names."""
    import compile as C
    import evaluate as E
    import report as R
    levers = C.load_levers()
    plan = C.compile_design(copy.deepcopy(SPECS[what]), levers)
    with tempfile.TemporaryDirectory() as d:
        E.RUNS = Path(d)
        f = Path(d) / "spec.yaml"
        f.write_text(json.dumps(SPECS[what]))
        (Path(d) / plan["run_id"]).mkdir()
        for w in plan["worlds"]:
            rec = {"world": w, "seed": 0, "seconds": 0.0, "harness": E.WA.HARNESS, **run}
            (Path(d) / plan["run_id"] / f"{w}-seed0.json").write_text(json.dumps(rec))
        agg = E.aggregate_design(f, levers)
    return agg, R.render_design(agg)


def kinds(agg, a):
    return {o: (row["comparisons"][a].get("tie") or {}).get("kind") for o, row in agg["outputs"].items()}


def main():
    def launch(what):
        p = subprocess.run([sys.executable, __file__, "--child", what], capture_output=True, text=True)
        if p.returncode:
            raise SystemExit(f"{what}: {p.stderr[-1500:]}")
        return what, json.loads(p.stdout.splitlines()[-1])
    with ThreadPoolExecutor(3) as ex:
        runs = dict(ex.map(launch, SPECS))
    out = {k: report(k, r) for k, r in runs.items()}

    for name, k in (("T1 skill", "skill"), ("T2 word list", "list")):
        agg, text = out[k]
        check(f"{name}: right-or-wrong against nothing: nothing responds, on every output", set(kinds(agg, "right-or-wrong").values()) == {"nothing"})
        table = [x for x in text.splitlines() if x.startswith("| ") and "right-or-wrong vs nothing" in x]
        rest = [x for x in text.splitlines() if x.startswith("| ") and "answer vs nothing" in x]
        check(f"{name}: no size and no winner for that pair", len(table) == 3 and all("can't tell" in x and "0.0" not in x and "higher" not in x and "lower" not in x for x in table))
        check(f"{name}: no +0.000 for it anywhere in the report", "right-or-wrong: +0.000" not in text and f"right-or-wrong: {'same for every learner'}" in text)
        check(f"{name}: the sentence stands once", text.count(TI.SAYS["nothing"]) == 1)
        check(f"{name}: a pair that differs keeps its size", set(kinds(agg, "answer").values()) - {None, "output"} == set() and kinds(agg, "answer")["delayed_7"] is None and any("%" in x for x in rest))

    agg, text = out["hair"]
    hair = kinds(agg, "right-or-wrong")
    check("T3 a hair: the checks are the same for everyone, and nobody is told that nothing responds", hair["immediate"] == "output" and "nothing" not in hair.values() and TI.SAYS["nothing"] not in text)
    blind = copy.deepcopy(runs["hair"])
    blind["state"] = dict.fromkeys(blind["state"], "x")
    for a in blind["arms"].values():      # a finder that looks at the checks' scores alone
        for o in [o for o in a if o not in TI.CHECKS]:
            del a[o]
    check("PLANTED FAULT: by scores alone the hair would get that sentence", TI.find([blind], "right-or-wrong", "nothing", "immediate") == "nothing")

    agg, text = out["too hard"]
    scores = np.array(runs["too hard"]["arms"]["six"]["immediate"])
    check("T4 a check far too hard: a few guesses are right, and it is no tie", 0 < scores.mean() < .15 and kinds(agg, "six")["immediate"] is None and TI.SAYS["nothing"] not in text)
    for end, kind in ((1.0, "top"), (0.0, "bottom")):
        r = {"arms": {"a": {"immediate": [end] * 5}, "b": {"immediate": [end] * 5}}, "state": {"a": "1", "b": "2"}}
        check(f"T4 a check on which everybody scores {end:.0f}: about the check", TI.find([r], "a", "b", "immediate") == kind)
    r = {"arms": {"a": {"immediate": [1.0, .5]}, "b": {"immediate": [1.0, .5]}}, "state": {"a": "1", "b": "2"}}
    check("T4 one learner short of the top: not about the check", TI.find([r], "a", "b", "immediate") == "output")

    once = kinds(out["once"][0], "four")
    check("T5 a list checked at once: the same on that check, a size a week later", once["immediate"] == "output" and once["delayed_7"] is None)

    r = runs["skill"]
    other = copy.deepcopy(r)
    other["arms"]["right-or-wrong"]["immediate"][7] += 1 / 40
    check("T6 one learner in one of three runs: no tie", TI.find([r, other, r], "right-or-wrong", "nothing", "immediate") is None)
    check("T6 the other outputs of those runs: a tie, but not that nothing responds", TI.find([r, other, r], "right-or-wrong", "nothing", "delayed_7") == "output")
    old = {k: v for k, v in r.items() if k != "state"}
    check("T6 a record from before the fingerprint: never that nothing responds", TI.find([old], "right-or-wrong", "nothing", "immediate") == "output")
    nobody = {"arms": {"a": {"practice_accuracy": [float("nan")] * 5}, "b": {"practice_accuracy": [float("nan")] * 5}}, "state": {"a": "1", "b": "1"}}
    check("T6 an output nobody has: no tie", TI.find([nobody], "a", "b", "practice_accuracy") is None and TI.find([], "a", "b", "immediate") is None)
    check("T7 the fingerprint draws nothing and repeats", r["t7"][0])
    check("T7 it moves when one number in an array moves", r["t7"][1])

    import report as R
    done = sorted((EV / "out").glob("[a-z]-*.json"))
    check("T8 the committed example reports render as before", len(done) == 5 and all(R.render_design(json.loads(f.read_text())) == f.with_suffix(".md").read_text() for f in done))
    return 1 if FAILED else 0


if __name__ == "__main__":
    if "--child" in sys.argv:
        child(sys.argv[-1])
    else:
        sys.exit(main())
