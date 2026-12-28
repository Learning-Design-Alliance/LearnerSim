"""A design can give a worked example a time of its own (run.example_time; model/evaluator/compile.py, model/evaluator/evaluate.py). Off by default.

  T1 without the field no plan holds a trace of it; at a time of 1 the scores are those without it, to the last digit
  T2 a session keeps its time: whole items plus the share of learners who do one more, each at its own time, add up to the tries asked for (any number of tries, any share worked, any time)
  T3 run on made-up learners: more examples are done at three quarters and more again at a half, and each is charged its own time; problems, rereading and practice until mastered score as before
  T4 word lists ignore the field, and the report says so. A time that isn't a share from 0.05 to 20 is refused
  T5 the report says what the design set, that it is an assumption and that the sides still aren't at equal time, only where there are examples; runs at another time have another name
  PLANTED FAULTS a session that isn't filled up, and one that drops the part left over: T2 sees both

    python3 checks/test_example_time.py          # seconds; exit 1 if any check fails
"""
import copy
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "model" / "evaluator"
sys.path[:0] = [str(EV), str(ROOT / "model")]
import compile as C  # noqa: E402
import evaluate as E  # noqa: E402
import report as R  # noqa: E402

LEVERS, N = C.load_levers(), 60
FAILED = []


def check(name, ok, more=""):
    print(f"{'passed' if ok else 'FAILED'}  {name}{'' if ok else '  ' + str(more)}", flush=True)
    if not ok:
        FAILED.append(name)


def spec(time=None, words=False):
    phase = lambda act, **k: [{"name": "Teach", "activity": "lesson", "sessions": [0]}, {"name": "Do", "activity": act, "sessions": [0, 1], "attempts_per_skill": 3, **k}]  # noqa: E731
    arms = {"problems": phase("problem_solving"), "examples": phase("worked_example"), "mixed": phase("worked_example", assist_share=.5, order="interleaved"), "reread": phase("restudy"),
            "mastered": phase("worked_example", mastery={"criterion": .8, "window": 3, "max_attempts": 5})}
    s = {"name": "t-item-time", "title": "t", "arms": [{"name": n, "reference": n == "problems", "phases": p} for n, p in arms.items()], "checks": {"end_day": 1, "delayed_days": [7]}, "outputs": ["immediate", "delayed_7", "time_on_task_min"],
         "population": {"age_years": [8, 9], "subject": "mathematics", "setting": "class_led", "language_of_instruction": "English", "prior_attainment": "mixed", "content_vs_grade": "at", "delayed_checks_planned": "yes", "goal_horizon": "weeks"},
         "content": {"skills": 2, "items_per_skill": 20, "content_type": "word_lists" if words else "procedures", "content_confusable": "yes", "format": "cr"}, "run": {"n_learners": N, "seeds": [0]}}
    if time is not None:
        s["run"]["example_time"] = time
    return s


def plan(*a, **k):
    return C.compile_design(copy.deepcopy(spec(*a, **k)), LEVERS)


def fills(rule):
    rng = np.random.default_rng(0)
    for _ in range(3000):
        n, a, t = int(rng.integers(1, 25)), float(rng.choice([0., .33, .5, 1., rng.random()])), float(np.exp(rng.uniform(np.log(.05), np.log(20))))
        whole, more = rule({"activity": "worked_example", "assist": a, "attempts_per_skill": n, "example_time": t})
        if not (0 <= more < 1 and abs((whole + more) * (1 - a + a * t) - n) <= 1e-6 * n):
            return False
    return True


def run(p, W, world):
    """{arm: (its scores, examples a learner, the learner's minutes)}"""
    out = {}
    for arm in p["arms"]:
        b = W.branch(world)
        log0 = len(b.log["assist"])
        r = E.run_arm(W, b, arm, p, [W.comp(W.MATHS, q) for q in p["start"]["targets"]], 0)
        out[arm["name"]] = (r, sum(int(x.sum()) for x in b.log["assist"][log0:]) / N, float(np.mean(r["time_on_task_min"])))
    return out


def main():
    plain, one, half, more = plan(), plan(1), plan(.5), plan(.75)
    check("T1 without the field no plan holds a trace of it", "example_time" not in json.dumps(plain, default=str))
    check("T2 a session keeps its time", fills(E.n_items))
    for name, bad in (("a session that isn't filled up", lambda op: (op["attempts_per_skill"], 0.)), ("the part left over dropped", lambda op: (E.n_items(op)[0], 0.))):
        check(f"PLANTED FAULT caught: {name}", not fills(bad))

    W = E.install("base", N, LEVERS, False, 0) if "world" not in sys.modules else sys.modules["world"]
    world = W.build(0)
    for _ in range(3):
        W.school_day(world)
    got = {n: run(p, W, world) for n, p in (("plain", plain), ("one", one), ("half", half), ("more", more))}
    scores = lambda n, a: json.dumps(got[n][a][0], sort_keys=True)  # noqa: E731
    check("T1 at a time of 1 every score is the same, to the last digit", all(scores("one", a) == scores("plain", a) for a in got["plain"]))
    for a in ("problems", "reread", "mastered"):
        check(f"T3 left alone: {a}", scores("half", a) == scores("plain", a))
    ex = [got[n]["examples"][1] for n in ("plain", "more", "half")]          # fewer than asked for: some learners stop after a wrong answer
    check("T3 examples: more at three quarters, and more again at a half", ex[0] * 1.15 < ex[1] < ex[2] / 1.15 and ex[2] > 1.6 * ex[0], ex)
    each = [got[n]["examples"][2] / got[n]["examples"][1] for n in ("plain", "half")]
    check("T3 an example is charged its own time", .4 < each[1] / each[0] < .6, each)

    words = plan(.5, words=True)
    check("T4 word lists ignore it, and the report says so", "example_time" not in words["run"] and [i["kind"] for i in words["ignored"]] == ["example_time"])
    refused = 0
    for bad in (0, -1, 21, True, "half", float("nan")):
        try:
            plan(bad)
        except ValueError:
            refused += 1
    check("T4 a time that isn't a share is refused", refused == 6, refused)

    said = {d: R.render_design(dict(json.loads((EV / "out" / f"{d}.json").read_text()), example_time=.5)) for d in ("b-worked-examples-fading", "e-single-pack-retrieval")}
    line = "a worked example takes: 0.5 times as long as the problem"
    check("T5 the report says what was set, where there are examples", line in said["b-worked-examples-fading"] and all(x in said["b-worked-examples-fading"] for x in ("an assumption, not a finding", "still aren't compared at equal time", "If one teaches less", "only if each one teaches more than its share", "but not what an example teaches")) and line not in said["e-single-pack-retrieval"])
    check("T5 runs at another time have another name", len({p["run_id"] for p in (plain, half, more)}) == 3)
    if FAILED:
        raise SystemExit(f"{len(FAILED)} failed")


if __name__ == "__main__":
    main()
