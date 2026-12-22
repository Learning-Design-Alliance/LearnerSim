"""The evaluator's fact engine (evaluate.run_facts) executes the levers a design sets: two defects found by a design
search over three worked briefs, and their fixes.

  A1 activity: a restudy op studies every fact (fact_update_stability(study=True) and the seen stamp, as p9_testing's
     restudy arm), with no grade and no draw. Before the fix run_facts ran it as graded retrieval with the answer
     shown, so a restudy arm was the retrieval arm to every digit. Checks: restudy differs from retrieval with the answer
     shown; it records no attempts (practice accuracy NaN); with FACT_ACTIVITY False (the code before) it equals that
     retrieval arm; a mastery rule on a restudy op is refused.
  A2 worlds: every fact-engine world in levers.yaml (`for: [facts]`) changes run_facts' output. Before the fix
     g_stab_low and g_stab_high set G_STAB, which fact_update_stability does not read under FACT_FIX_GROWTH 1 (it reads
     FACT_G_STAB), so both were base to every digit.
  A3 an activity the fact engine does not execute (a worked example) is logged as a hole at compile time.
Each run is a fresh interpreter (evaluate.install must configure world before it is imported). Small N, seed 0.
    python3 checks/test_fact_engine_levers.py
"""
import copy
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "model" / "evaluator"
sys.path.insert(0, str(EV))
import compile as C  # noqa: E402

N = 60

SPEC = {
    "name": "t-fact-levers", "title": "fact-engine lever test",
    "population": {"age_years": [25, 55], "subject": "second-language vocabulary", "setting": "self_paced",
                   "language_of_instruction": "English", "prior_attainment": "mixed", "content_vs_grade": "at",
                   "prior_spread": "unknown", "cohort_size": "large", "ell_share": "unknown",
                   "delayed_checks_planned": "yes", "sequencing_control": "system", "feedback_available": "immediate",
                   "motivation_orientation": "unknown", "stakes": "low", "goal_horizon": "months", "anxiety": "unknown",
                   "self_efficacy": "unknown", "reading_level": "unknown"},
    "content": {"skills": 1, "items_per_skill": 20, "content_type": "word_lists", "content_confusable": "no",
                "format": "cr"},
    "arms": [{"name": f"{s}.{a}", **({"reference": True} if i == 0 else {}),
              "phases": [{"name": "Study", "activity": "lesson", "sessions": [0]},
                         {"name": "Practice", "activity": a, "sessions": d, "attempts_per_skill": k,
                          **({"feedback": {"type": "immediate_correct", "timing": "immediate"}} if a == "retrieval" else {})}]}
             for i, (s, d, k, a) in enumerate([("massed", [0], 6, "retrieval"), ("massed", [0], 6, "restudy"),
                                               ("spaced", [0, 2, 7], 2, "retrieval"), ("spaced", [0, 2, 7], 2, "restudy")])],
    "checks": {"end_day": 14, "delayed_days": [30]}, "outputs": ["immediate", "delayed_30", "practice_accuracy"],
    "run": {"n_learners": N, "seeds": [0]},
}

RUNNER = r"""
import json, sys
sys.path.insert(0, ".")
import compile as C
import evaluate as E
spec, world, flag = json.loads(sys.argv[1]), sys.argv[2], sys.argv[3]
E.FACT_ACTIVITY = flag == "1"
levers = C.load_levers()
plan = C.compile_design(spec, levers)
print(json.dumps(E.run_facts(plan, world, 0, levers)["arms"]))
"""


def run(world="base", spec=SPEC, fact_activity=True):
    out = subprocess.run([sys.executable, "-c", RUNNER, json.dumps(spec), world, "1" if fact_activity else "0"],
                         cwd=EV, capture_output=True, text=True)
    if out.returncode:
        raise RuntimeError(out.stderr[-2000:])
    return json.loads(out.stdout)


def test_a1_restudy_is_executed():
    r = run()
    for s in ("massed", "spaced"):
        rs, rt = r[f"{s}.restudy"], r[f"{s}.retrieval"]
        assert rs["delayed_30"] != rt["delayed_30"], f"{s}: restudy is the retrieval arm"
        assert all(x != x for x in rs["practice_accuracy"]), f"{s}: a restudy op records no attempts"
        assert all(x == x for x in rt["practice_accuracy"])


def test_a1_flag_off_is_the_code_before():
    r = run(fact_activity=False)
    for s in ("massed", "spaced"):
        assert r[f"{s}.restudy"] == r[f"{s}.retrieval"], s


def test_a1_mastery_on_restudy_refused():
    spec = copy.deepcopy(SPEC)
    spec["arms"][1]["phases"][1]["mastery"] = {"criterion": 0.8, "window": 4, "max_attempts": 10}
    try:
        run(spec=spec)
    except RuntimeError as e:
        assert "mastery rule needs graded attempts" in str(e)
        return
    raise AssertionError("mastery on a restudy op ran")


def test_a2_every_fact_world_moves_the_output():
    levers = C.load_levers()
    worlds = [w for w, ws in levers["worlds"].items() if "facts" in ws.get("for", [])]
    assert {"g_stab_low", "g_stab_high"} <= set(worlds)
    base = run()
    for w in worlds:
        assert run(w) != base, f"world {w} is base to every digit: its settings are not read by the fact engine"


def test_a2_g_stab_order():
    """FACT_G_STAB is the success growth scale: more growth, more 30-day recall after spaced retrieval."""
    m = {w: sum(run(w)["spaced.retrieval"]["delayed_30"]) for w in ("g_stab_low", "base", "g_stab_high")}
    assert m["g_stab_low"] < m["base"] < m["g_stab_high"], m


def test_a3_unexecuted_activity_is_a_hole():
    spec = copy.deepcopy(SPEC)
    spec["arms"][1]["phases"][1]["activity"] = "worked_example"
    plan = C.compile_design(spec, C.load_levers())
    assert "activity-not-read-by-fact-engine" in {h["id"] for h in plan["holes"]}
    plan = C.compile_design(copy.deepcopy(SPEC), C.load_levers())
    assert "activity-not-read-by-fact-engine" not in {h["id"] for h in plan["holes"]}


if __name__ == "__main__":
    for name, fn in list(globals().items()):
        if name.startswith("test_"):
            fn()
            print("PASS", name)
