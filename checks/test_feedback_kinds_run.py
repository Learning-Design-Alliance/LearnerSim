"""Every kind of feedback a design can name runs to the end, for skills and for word lists.

Until December 2026 a design for skills with feedback `refutation` stopped with an error at the end of its first practice session (evaluate.py read `mis_comps`, a tuple, as an array). No test ran one.

  F1 every kind in evaluate.SPEC_TO_WORLD_FEEDBACK, so a new one is covered without a change here, runs in the base world: skills in both school years, and word lists. Each arm reports every outcome, and a number for the test at the end
  F2 for skills, refutation does something: it doesn't leave every learner where the bare right answer does. In a word list it runs as the right answer, and does

Simulated learners on a spent seed only; results are compared, never printed.
    python3 checks/test_feedback_kinds_run.py          # under a minute; exit 1 if any check fails
"""
import json
import math
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / "model" / "evaluator"), str(ROOT / "model")]
WHERE = {"skills, ages 8 to 9": ([8, 9], "mathematics", False), "skills, ages 10 to 11": ([10, 11], "mathematics", False), "word lists": ([8, 9], "second-language vocabulary", True)}
FAILED = []


def check(name, ok):
    print(f"{'passed' if ok else 'FAILED'}  {name}", flush=True)
    if not ok:
        FAILED.append(name)


def spec(kind, where):
    ages, subject, words = WHERE[where]
    arms = [{"name": a, "phases": [{"name": "Teach", "activity": "lesson", "sessions": [0]}, {"name": "Practice", "activity": "retrieval", "sessions": [0, 2], "attempts_per_skill": 3, "feedback": {"type": k}}]}
            for a, k in (("answer", "immediate_correct"), ("kind", kind))]
    return {"name": "t-feedback-runs", "title": "t", "arms": arms, "checks": {"end_day": 2, "delayed_days": [7]}, "outputs": ["immediate", "delayed_7", "practice_accuracy"], "run": {"n_learners": 50, "seeds": [0]},
            "population": {"age_years": ages, "subject": subject, "setting": "class_led", "language_of_instruction": "English", "prior_attainment": "mixed", "content_vs_grade": "at", "delayed_checks_planned": "yes",
                           "sequencing_control": "system", "feedback_available": "immediate", "stakes": "low", "goal_horizon": "weeks"},
            "content": {"skills": 1 if words else 2, "items_per_skill": 20, "content_type": "word_lists" if words else "procedures", "content_confusable": "no", "format": "cr"}}


def child(kind, where):
    import compile as C
    import evaluate as E
    levers = C.load_levers()
    plan = C.compile_design(spec(kind, where), levers)
    r = (E.run_facts if plan["engine"] == "facts" else E.run_component)(plan, "base", 0, levers)
    print(json.dumps(r["arms"], default=str))


def numbers(x):
    """Every number in an arm's record."""
    if isinstance(x, dict):
        return [n for v in x.values() for n in numbers(v)]
    if isinstance(x, list):
        return [n for v in x for n in numbers(v)]
    return [x] if isinstance(x, (int, float)) and not isinstance(x, bool) else []


def main():
    import evaluate as E
    jobs = [(k, w) for k in E.SPEC_TO_WORLD_FEEDBACK for w in WHERE]

    def launch(job):
        p = subprocess.run([sys.executable, __file__, "--child", *job], capture_output=True, text=True)
        return job, json.loads(p.stdout.splitlines()[-1]) if p.returncode == 0 else p.stderr[-400:]
    with ThreadPoolExecutor(4) as ex:
        got = dict(ex.map(launch, jobs))
    for kind, where in jobs:
        arms = got[kind, where]
        if isinstance(arms, str):
            print(arms)
        ok = isinstance(arms, dict) and set(arms) == {"answer", "kind"} and arms["answer"].keys() == arms["kind"].keys()
        check(f"F1 {where}, {kind}: runs to the end", ok and any(math.isfinite(n) for n in numbers(arms["kind"])))
    for where in WHERE:
        arms = got["refutation", where]
        check(f"F2 {where}: refutation {'runs as the right answer' if where == 'word lists' else 'does something'}", isinstance(arms, dict) and (arms["answer"] == arms["kind"]) == (where == "word lists"))
    return 1 if FAILED else 0


if __name__ == "__main__":
    if "--child" in sys.argv:
        child(*sys.argv[-2:])
    else:
        sys.exit(main())
