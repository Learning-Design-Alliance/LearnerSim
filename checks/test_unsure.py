"""A named direction that some plausible version doesn't share is called unsure, and the report says what it depends on (model/evaluator/unsure.py).

  U1 the rule on made-up differences: every version agrees, nobody is named, another version names the other side, another names none, a difference of exactly 0, the same sign but small, not a number; and with a least size, just under it, on it, and the default itself under it
  U2 through the evaluator's own aggregate, on 20 sets of made-up results: a comparison is unsure exactly when a direction is named and some counted world doesn't share it, worked out here from the worlds' differences: on a test score a world must be at least half a point ahead,
     on another output (completion) only on the same side. The share of worlds agreeing says the same
  U3 the report marks the direction and says, once and in plain words, what it depends on. A sure answer and an unnamed one get no such line
  U4 a version that is shown and never counted can't make an answer unsure
  U5 every version has a plain name, with no long dash; no two versions share one
  U6 nothing else moves: without the marks, the aggregate and the report are the same to the last character
  U7 the committed example reports are marked where their own numbers say so, and nowhere else
  U8 the report gives the least size in words where a test score is compared
  PLANTED FAULTS a finder that only sees the other side being named passes over the answers that no version reverses and some leave open; one without the least size passes over the ones that are only just ahead. U2 catches both

No simulated learner is run.
    python3 checks/test_unsure.py          # half a minute; exit 1 if any check fails
"""
import copy
import json
import sys
import tempfile
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "model" / "evaluator"
sys.path[:0] = [str(EV), str(ROOT / "model")]
import compile as C  # noqa: E402
import evaluate as E  # noqa: E402
import report as R  # noqa: E402
import unsure as US  # noqa: E402

FAILED, LEVERS = [], C.load_levers()
OUTS = ["immediate", "delayed_7", "delayed_30"]
ALL = [*OUTS, "completion"]


def check(name, ok):
    print(f"{'passed' if ok else 'FAILED'}  {name}", flush=True)
    if not ok:
        FAILED.append(name)


def spec(outs=OUTS):
    s = copy.deepcopy(C.load_spec(EV / "designs" / "b-worked-examples-fading.yaml"))
    s["outputs"] = outs
    s["run"] = {"n_learners": 40, "seeds": [0, 1, 2]}
    return s


def aggregate(effect, rng, outs=OUTS):
    """The aggregate of made-up results. effect: {(world, output): (mean difference, spread over seeds)}; a world not named has the default's effect."""
    s = spec(outs)
    plan = C.compile_design(copy.deepcopy(s), LEVERS)
    arms, ref = [a["name"] for a in plan["arms"]], plan["reference"]
    n = plan["run"]["n_learners"]
    with tempfile.TemporaryDirectory() as d:
        runs, E.RUNS = E.RUNS, Path(d)
        try:
            f = Path(d) / "spec.yaml"
            f.write_text(json.dumps(s))
            (Path(d) / plan["run_id"]).mkdir()
            for w in plan["worlds"]:
                for seed in plan["run"]["seeds"]:
                    base = {o: rng.uniform(.3, .6, n) for o in outs}
                    res = {}
                    for a in arms:
                        res[a] = {}
                        for o in outs:
                            m, sd = effect.get((w, o)) or effect["base", o]
                            res[a][o] = [float(x) for x in base[o] + (0 if a == ref else m + sd * (seed - 1))]
                    third = [[i * 3 // n == t for i in range(n)] for t in range(3)]
                    rec = {"world": w, "seed": seed, "seconds": 0.0, "harness": E.WA.HARNESS, "arms": res, "masks": {"subset": [True] * n, **dict(zip(("t1", "t2", "t3"), third))}}
                    (Path(d) / plan["run_id"] / f"{w}-seed{seed}.json").write_text(json.dumps(rec))
            return E.aggregate_design(f, LEVERS)
        finally:
            E.RUNS = runs


def marked_as_it_should_be(agg):
    for o, row in agg["outputs"].items():
        for c in row["comparisons"].values():
            way = {"higher": 1, "lower": -1}.get(c["direction"].split(" (")[0], 0)
            ahead = [way * v for w, v in c["per_world"].items() if agg["worlds"][w]["counted"]]
            should = bool(way) and not c.get("tie") and not all(x > 0 and (o not in OUTS or x >= .005 - 1e-12) for x in ahead)
            if bool(c.get("unsure")) != should or way and not c.get("tie") and (c["share_worlds_agreeing"] < 1) != should:
                return False
    return True


def bare(agg):
    agg = copy.deepcopy(agg)
    for row in agg["outputs"].values():
        for c in row["comparisons"].values():
            c.pop("unsure", None)
    return agg


def main():
    up, up2, down, flat, zero, small = [.02, .021, .019], [.05, .06, .04], [-.02, -.021, -.019], [-.001, .02, -.022], [0., 0., 0.], [.0001, .02, -.018]
    f = US.depends_on
    check("U1 every version agrees", f({"base": up, "a": up2, "b": small}) == [])
    check("U1 nobody is named by default", f({"base": flat, "a": up, "b": down}) == [])
    check("U1 the other side, none, and exactly 0", f({"base": up, "a": down, "b": flat, "c": zero}) == [{"world": "a", "says": "other way"}, {"world": "b", "says": "no answer"}, {"world": "c", "says": "no answer"}])
    check("U1 the same the other way up", f({"base": down, "a": up, "b": down}) == [{"world": "a", "says": "other way"}])
    check("U1 not a number is not a disagreement", f({"base": up, "a": [float("nan")] * 3}) == [])

    under, on = [.004, .005, .0059], [.004, .005, .006]
    check("U1 a least size: just under it doesn't agree, on it does", f({"base": up, "a": under, "b": on, "c": down}, .005) == [{"world": "a", "says": "too small"}, {"world": "c", "says": "other way"}] and f({"base": up, "a": under}) == [])
    check("U1 a least size: the default under it", f({"base": under, "a": up}, .005) == [{"world": "base", "says": "too small"}] and "Even by default" in US.sentence([{"world": "base", "says": "too small"}, {"world": "a", "says": "no answer"}], {"a": "x"}))
    check("U1 the least size is for the test scores", [US.least(o) for o in ALL] == [.005, .005, .005, 0])

    say = US.sentence([{"world": w, "says": "no answer"} for w in "abcde"], dict.fromkeys("abcdefg", "x"))
    check("U1 many versions against it are counted, not listed", say == "5 of the 7 other versions don't share it, so don't rely on it.")

    rng = np.random.default_rng(5)
    worlds = C.compile_design(spec(), LEVERS)["worlds"]
    ok, seen = True, 0
    real, blind_ok, any_ok = US.depends_on, True, True
    for _ in range(20):
        eff = {(w, o): (float(rng.normal(.01, .012)), float(rng.choice([.001, .01]))) for w in worlds for o in ALL if w == "base" or rng.random() < .3}
        state = rng.bit_generator.state
        agg = aggregate(eff, rng, ALL)
        ok &= marked_as_it_should_be(agg)
        seen += sum(bool(c.get("unsure")) for row in agg["outputs"].values() for c in row["comparisons"].values())
        for blind in (True, False):
            if blind_ok if blind else any_ok:
                US.depends_on = (lambda x, size: [d for d in real(x, size) if d["says"] == "other way"]) if blind else (lambda x, size: real(x))
                rng2 = np.random.default_rng()
                rng2.bit_generator.state = state
                good = marked_as_it_should_be(aggregate(eff, rng2, ALL))
                blind_ok, any_ok = (good, any_ok) if blind else (blind_ok, good)
                US.depends_on = real
    check(f"U2 unsure exactly when a direction is named and not every world shares it ({seen} unsure)", ok and seen > 15)
    check("PLANTED FAULT a finder that sees only reversals is caught by U2", not blind_ok)
    check("PLANTED FAULT a finder without the least size is caught by U2", not any_ok)

    eff = {("base", o): (.02, .001) for o in OUTS} | {("no_load", "delayed_7"): (0., .001), ("no_known", "delayed_7"): (-.02, .001), ("base", "delayed_30"): (.001, .02), ("no_load", "delayed_30"): (-.02, .001)}
    agg = aggregate(eff, np.random.default_rng(1))
    text = R.render_design(agg)
    arms = list(agg["outputs"]["delayed_7"]["comparisons"])
    rows = [x for x in text.splitlines() if x.startswith("| ") and f" vs {agg['reference']} |" in x]
    check("U3 the unsure rows are marked, the sure and the unnamed aren't", all(("unsure" in x) == x.startswith("| delayed_7 ") for x in rows) and len(rows) == 3 * len(arms))
    line = "higher by default. The other design comes out ahead if knowing a skill well doesn't make its answers more reliable. Neither is shown to be ahead if mental load plays no part."
    check("U3 what it depends on, once for each comparison", text.count(line) == len(arms) and text.count("What the unsure answers depend on") == 1)
    sure = R.render_design(aggregate({("base", o): (.02, .001) for o in OUTS}, np.random.default_rng(1)))
    check("U3 a report with sure answers says nothing of it", ", unsure" not in sure and "unsure answers depend on" not in sure)
    check("U8 the least size in words", all(x.count("at least half a percentage point. That is a fifth of one question") == 1 for x in (sure, text)) and "half a percentage point" not in R.LEAST.replace("at least half a percentage point", "") and US.LEAST == .005)
    near = R.render_design(aggregate({("base", o): (.02, .0001) for o in OUTS} | {("no_load", o): (.003, .0001) for o in OUTS}, np.random.default_rng(1)))
    check("U8 a version that is only just ahead is named as such", near.count("The difference is under half a percentage point if mental load plays no part.") == len(arms))
    shown = [w for w in worlds if LEVERS["worlds"][w].get("exclude_from_range")]
    agg = aggregate({("base", o): (.02, .001) for o in OUTS} | {(w, o): (-.05, .001) for w in shown for o in OUTS}, np.random.default_rng(1))
    check("U4 versions that are never counted leave it sure", len(shown) >= 1 and not any(c.get("unsure") for row in agg["outputs"].values() for c in row["comparisons"].values()))

    plain = {w: ws.get("plain") for w, ws in LEVERS["worlds"].items() if w != "base"}
    check("U5 a plain name for every version", all(isinstance(x, str) and x and "\u2014" not in x and "\u2013" not in x and not x.endswith(".") for x in plain.values()) and len(set(plain.values())) == len(plain))

    a1 = aggregate(eff, np.random.default_rng(1))
    US.depends_on = lambda x, size: []
    a0 = aggregate(eff, np.random.default_rng(1))
    US.depends_on = real
    check("U6 the aggregate is the same without the marks", json.dumps(bare(a1), default=float) == json.dumps(a0, default=float) != json.dumps(a1, default=float))
    keep = [x.replace(", unsure (see below)", "") for x in R.render_design(a1).splitlines() if "by default. " not in x and "What the unsure answers" not in x and x]
    check("U6 the report is the same without the marks", keep == [x for x in R.render_design(a0).splitlines() if x])

    done = [json.loads(p.read_text()) for p in sorted((EV / "out").glob("*.json")) if p.name != "holes.json"]
    check("U7 the committed examples are marked where their numbers say so", len(done) == 5 and all(marked_as_it_should_be(a) for a in done))
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
