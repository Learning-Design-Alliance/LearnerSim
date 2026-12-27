"""An explained answer counted as a short worked example (model/evaluator/evaluate.py, EXPLAINED_AS_STUDY): off by default, an assumption when on.

Stated before the tests:
  O1 off, the plan is the same object and unmarked, nobody studies an explanation, and an explained answer ends in the same state as the bare answer, to the last bit
  O2 on, for an adult design, a design outside school maths and a word list: the plan is still unmarked, and the runs are those of O1, to the last bit
  S1 on, the learners who read it gain exactly .5 x G_PRACTICE x rate x (1 - level/limit) on that skill (times 1 + R56_POT after a failed try the same day, capped at the limit); nothing is drawn. This holds right after a try, when the skill's trace is fresh (g9_ret = 1); a study of a
     faded skill also brings back what had faded, as every study in LearnerSim does. S0 checks in the real runs that the trace is always fresh when an explanation is read
  S2 a rapid guess, a gamed or copied answer and a worked example gain nothing more: their rows of every array stay as they were
  S3 no other skill moves, no question's own memory moves, no level passes its limit, and the gain falls as the level rises, to 0 at the limit
  S4 the time of one study is charged, on the learner's clock and in time on task
  L1 a report made with it on says that it is an assumption, marks every difference so, at evidence level 0; made with it off it holds none of those words. The runs of the two never mix
  PLANTED FAULTS one that lets guessers read, one that counts the study twice, one that moves another skill, one that forgets the time: each is caught

Made-up learners on a spent seed. Results are compared, never printed.
    python3 checks/test_explained_as_study.py          # about a minute; exit 1 if any check fails
"""
import copy
import json
import os
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "model" / "evaluator"
sys.path[:0] = [str(EV), str(ROOT / "model")]
VAR = "EVALUATOR_EXPLAINED_AS_STUDY"
N = 50
POP = {"age_years": [8, 9], "subject": "mathematics", "setting": "class_led", "language_of_instruction": "English", "prior_attainment": "mixed", "content_vs_grade": "at", "delayed_checks_planned": "yes",
       "sequencing_control": "system", "feedback_available": "immediate", "stakes": "low", "goal_horizon": "weeks"}
FAILED = []


def spec(name, words=False, **pop):
    arms = [{"name": a, **({"reference": True} if a == "answer" else {}), "phases": [{"name": "Teach", "activity": "lesson", "sessions": [0]},
             {"name": "Practice", "activity": "retrieval", "sessions": [0], "attempts_per_skill": 4, "feedback": {"type": t, "timing": "immediate"}}]} for a, t in (("answer", "immediate_correct"), ("explained", "explanation"))]
    return {"name": name, "title": name, "population": {**POP, **pop}, "arms": arms, "checks": {"end_day": 0, "delayed_days": [7]}, "outputs": ["immediate", "delayed_7", "time_on_task_min"],
            "content": {"skills": 1 if words else 2, "items_per_skill": 20, "content_type": "word_lists" if words else "procedures", "content_confusable": "no", "format": "cr"}, "run": {"n_learners": N, "seeds": [0]}}


SPECS = {"pupils": spec("t-explained-pupils"), "adults": spec("t-explained-adults", age_years=[20, 25]), "science": spec("t-explained-science", subject="science"),
         "words": spec("t-explained-words", True, subject="second-language vocabulary")}


def check(name, ok):
    print(f"{'passed' if ok else 'FAILED'}  {name}", flush=True)
    if not ok:
        FAILED.append(name)


def child(what):
    """One design in the base world, in this process, with the switch as the environment has it."""
    import compile as C
    import evaluate as E
    levers = C.load_levers()
    raw = C.compile_design(copy.deepcopy(SPECS[what]), levers)
    before = json.dumps(raw, default=str)
    plan = E.with_options(raw)
    same_plan = plan is raw and json.dumps(plan, default=str) == before
    real, calls, fresh = E.read_explanation, [], []

    def seen(W, b, idx, k, guess, assist):
        calls.append(1)
        fresh.append(bool((b.g9_ret[idx[~guess & ~assist], k] == 1).all()))
        return real(W, b, idx, k, guess, assist)
    E.read_explanation = seen
    r = (E.run_facts if plan["engine"] == "facts" else E.run_component)(plan, "base", 0, levers)
    with tempfile.TemporaryDirectory() as d:          # L1: the report, the base run standing in for every world
        E.RUNS = Path(d)
        f = Path(d) / "spec.yaml"
        f.write_text(json.dumps(SPECS[what]))
        (Path(d) / plan["run_id"]).mkdir()
        flag = {"explained_as_study": True} if plan.get("explained_as_study") else {}

        def write(extra):
            for w in plan["worlds"]:
                (Path(d) / plan["run_id"] / f"{w}-seed0.json").write_text(json.dumps({"world": w, "seed": 0, "seconds": 0.0, "harness": E.WA.HARNESS, **extra, **r}))
        write(flag)
        import report as R
        agg = E.aggregate_design(f, levers)
        text = R.render_design(agg)
        write({} if flag else {"explained_as_study": True})
        try:
            E.aggregate_design(f, levers)
            mixed = "accepted"
        except AssertionError:
            mixed = "refused"
    c = {o: row["comparisons"]["explained"] for o, row in agg["outputs"].items()}
    print(json.dumps(dict(run=r, same_plan=same_plan, calls=len(calls), fresh=all(fresh), run_id=plan["run_id"], mixed=mixed, text=text, ties=[bool(x.get("tie")) for x in c.values()],
                          directions=[x["direction"] for x in c.values()], levels=[x["level"] for x in c.values()])))


def launch(job):
    what, on = job
    p = subprocess.run([sys.executable, __file__, "--child", what], capture_output=True, text=True, env={**os.environ, VAR: on})
    if p.returncode:
        raise SystemExit(f"{job}: {p.stderr[-1500:]}")
    return job, json.loads(p.stdout.splitlines()[-1])


def arrays(w):
    return {k: v.copy() for k, v in vars(w).items() if isinstance(v, np.ndarray)}


def state_checks():
    from hypothesis import HealthCheck, given, settings
    from hypothesis import strategies as st
    import evaluate as E
    import world as W
    W.N_LEARNERS = N
    base = W.build(0)
    for _ in range(3):
        W.school_day(base)
    every, m0 = np.arange(N), W.comp(W.MATHS, 0)
    OWN = {"theta", "fam", "fam_peak", "peak", "last_prac", "wd_t", "r56_day"}          # what a study of a skill may move; g9_* is the skill memory

    def holds(read, seed, q, frac, failed, share):
        """S1 to S4 for one drawn case; read is the rule under test."""
        w, g, k = W.branch(base), np.random.default_rng(seed), m0 + q
        L = w.limit()
        w.theta[:, k] = np.clip(g.uniform(0, 2 * frac, N), 0, 1) * L[:, k]
        w.peak = np.maximum(w.peak, w.theta)
        W._g9_init(w)
        w.g9_ret[:, k] = 1.0          # right after a try
        if failed:
            W._r56_mark(w, every, np.full(N, k), W.calendar(w.day))
        idx = np.sort(g.choice(N, max(1, int(share * N)), replace=False))
        guess, assist = g.random(len(idx)) < .3, g.random(len(idx)) < .3
        L, a0, rng0 = w.limit().copy(), arrays(w), json.dumps(w.rng.bit_generator.state, default=str)
        who = read(W, w, idx, k, guess, assist)
        a1, readers = arrays(w), idx[~guess & ~assist]
        if not np.array_equal(who, readers) or json.dumps(w.rng.bit_generator.state, default=str) != rng0:
            return False
        rest = np.setdiff1d(every, readers)
        for name, x in a0.items():
            y = a1[name]
            if x.shape != y.shape:
                return False
            if x.ndim and x.shape[0] == N and not np.array_equal(x[rest], y[rest], equal_nan=True):          # S2
                return False
            if x.shape == a0["theta"].shape and not np.array_equal(np.delete(x, k, 1), np.delete(y, k, 1), equal_nan=True):          # S3: other skills
                return False
            if name not in OWN and not name.startswith("g9_") and not np.array_equal(x, y, equal_nan=True):          # S3: nor anything else, a question's memory included
                return False
        th0, th1, lim = a0["theta"][readers, k], a1["theta"][readers, k], L[readers, k]
        gain = .5 * W.G_PRACTICE * W.rate(w, readers) * np.maximum(0, 1 - th0 / lim)
        once = th0 + gain
        want = np.minimum(once + (W.R56_POT if failed else 0) * (once - th0), np.maximum(lim, once))
        if len(readers) and not (np.abs(th1 - want) <= 8 * np.spacing(np.maximum(want, lim))).all():          # S1, to a few units in the last place: g9 re-adds the gain in another order
            return False
        if (th1 < th0).any() or (th1 > np.maximum(lim, th0) * (1 + 1e-12)).any() or (th1[th0 >= lim] != th0[th0 >= lim]).any():          # S3
            return False
        t = a1["wd_t"][readers] - a0["wd_t"][readers]
        return bool(np.allclose(t, np.minimum(W.WD_RESTUDY_S, W.WD_DAY_MAX - a0["wd_t"][readers]), atol=1e-6))          # S4, the clock

    cases = dict(seed=st.integers(0, 10 ** 6), q=st.integers(0, W.PER_DOMAIN - 1), frac=st.floats(0, 1), failed=st.booleans(), share=st.floats(0, 1))
    grid = [(s, q, fr, fa, 1.0) for s in range(3) for q in (0, 5) for fr in (.1, .5, .9) for fa in (False, True)]

    @settings(max_examples=60, deadline=None, derandomize=True, suppress_health_check=list(HealthCheck))
    @given(**cases)
    def prop(seed, q, frac, failed, share):
        assert holds(E.read_explanation, seed, q, frac, failed, share)
    try:
        prop()
        ok = True
    except AssertionError:
        ok = False
    true_rule = ok and all(holds(E.read_explanation, *c) for c in grid)
    check("S1 to S4: one study, exactly, for the readers only, on that skill only, with its time", true_rule)

    def guessers(W_, b, idx, k, guess, assist):
        W_.restudy(b, idx, k)
        return idx[~guess & ~assist]

    def twice(*a):
        E.read_explanation(*a)
        return E.read_explanation(*a)

    def spill(W_, b, idx, k, guess, assist):
        who = E.read_explanation(W_, b, idx, k, guess, assist)
        b.theta[who, k - 1 if k > m0 else k + 1] += 1e-9
        return who

    def free(W_, b, idx, k, guess, assist):
        t = b.wd_t.copy()
        who = E.read_explanation(W_, b, idx, k, guess, assist)
        b.wd_t[:] = t
        return who
    for name, bad in (("guessers read it too", guessers), ("the study counts twice", twice), ("another skill moves", spill), ("its time is forgotten", free)):
        check(f"PLANTED FAULT caught: {name}", true_rule and not all(holds(bad, *c) for c in grid))
    w = W.branch(base)
    L = w.limit()
    gains = []
    for fr in (.1, .3, .6, .9, 1.0):          # S3: falls as the level rises
        b = W.branch(w)
        b.theta[:, m0] = fr * L[:, m0]
        t0 = b.theta[:, m0].copy()
        E.read_explanation(W, b, every, m0, np.zeros(N, bool), np.zeros(N, bool))
        gains.append(b.theta[:, m0] - t0)
    check("S3 the more a learner knows, the less it adds, and nothing at the limit", all((x > y).all() for x, y in zip(gains, gains[1:])) and (gains[-1] == 0).all())


def main():
    jobs = [(w, on) for w in SPECS for on in ("0", "1")]
    with ThreadPoolExecutor(3) as ex:
        out = dict(ex.map(launch, jobs))
    WORDS = ("ASSUMPTION, NOT A FINDING", "by assumption")
    for w in SPECS:
        x = out[(w, "0")]
        check(f"O1 off, {w}: the plan untouched, nobody studies an explanation, the two answers end the same to the last bit",
              x["same_plan"] and x["calls"] == 0 and x["run"]["arms"]["answer"] == x["run"]["arms"]["explained"] and x["run"]["state"]["answer"] == x["run"]["state"]["explained"] and all(x["ties"]))
        check(f"L1 off, {w}: no word of an assumption, and a run made with it on is refused", not any(t in x["text"] for t in WORDS) and x["mixed"] == "refused")
        if w != "pupils":
            check(f"O2 on, {w}: outside the range the switch does nothing", out[(w, "1")] == x)
    off, on = out[("pupils", "0")], out[("pupils", "1")]
    check("on, pupils: explanations are read and the two answers no longer end the same", on["calls"] > 0 and not on["same_plan"] and on["run"]["state"]["answer"] != on["run"]["state"]["explained"])
    check("S0 on, pupils: every explanation is read right after a try, on a fresh trace", on["fresh"])
    check("on, pupils: the bare answer's arm is the default's, to the last bit", on["run"]["arms"]["answer"] == off["run"]["arms"]["answer"] and on["run"]["state"]["answer"] == off["run"]["state"]["answer"])
    extra = np.array(on["run"]["arms"]["explained"]["time_on_task_min"]) - np.array(on["run"]["arms"]["answer"]["time_on_task_min"])
    check("S4 on, pupils: the explained arm takes longer", float(extra.mean()) > 0)
    check("L1 on, pupils: the report says it is an assumption, marks every difference, at level 0",
          WORDS[0] in on["text"] and all(t or (d.endswith("(by assumption)") and v == 0) for t, d, v in zip(on["ties"], on["directions"], on["levels"])) and not all(on["ties"]))
    check("L1 on, pupils: its runs have a name of their own, and a default run is refused", on["run_id"] == off["run_id"] + "-explained-as-study" and on["mixed"] == "refused")
    state_checks()
    print(f"{len(FAILED)} failed")
    return 1 if FAILED else 0


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[1] == "--child":
        child(sys.argv[2])
    else:
        sys.exit(main())
