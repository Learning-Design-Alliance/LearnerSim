"""A design that asks for something LearnerSim doesn't know is told so, and still runs (model/evaluator/ignored.py).

  G1 a second try, under each of the names in SECOND_TRY, on a phase, inside its feedback or as a feature, is reported as a second try, `try_again: true` and `retries: 1` among them; `tries: 1`, `retries: 0` or `false` is not
  G2 a field nobody knows is reported wherever it stands: the design, population, content, checks, run, a pack, an arm, a pattern, a phase, feedback, mastery, social. A near miss names the field that may have been meant
  G3 it is no error and moves nothing: the plan is the same as without the field, but for `ignored`
  G4 the report opens with it, the output holds it, and the text of compile.py says it; a design with nothing ignored has none of the three
  G5 no example design trips it, and every field that SPEC.md's own example uses is known
  G6 every field compile.py and dont_know.py read from a phase is known, so that no field in use is called ignored
  G7 a time limit is reported where nothing keeps it: any practice with word lists, rereading, a lesson. On tries at skills, which it does stop, it isn't. The plan is otherwise the same
  G8 the report says that designs aren't compared at equal time, for word lists, worked examples and rereading, and only there
  PLANTED FAULT with the rule for word lists taken out, G7 sees it
  PLANTED FAULT with `order` taken off the list of known fields, G5 and G6 both see it

No simulated learner is run.
    python3 checks/test_ignored_fields.py          # seconds; exit 1 if any check fails
"""
import copy
import json
import re
import sys
import tempfile
from pathlib import Path

import numpy as np
import yaml

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "model" / "evaluator"
sys.path[:0] = [str(EV), str(ROOT / "model")]
import compile as C  # noqa: E402
import evaluate as E  # noqa: E402
import ignored as I  # noqa: E402
import report as R  # noqa: E402

LEVERS, LEVELS = C.load_levers(), C.load_levels()
SPECS = {p.stem: C.load_spec(p) for p in sorted((EV / "designs").glob("*.yaml"))}
FAILED = []


def check(name, ok, more=""):
    print(f"{'passed' if ok else 'FAILED'}  {name}{'' if ok else '  ' + str(more)}", flush=True)
    if not ok:
        FAILED.append(name)


def plan(spec):
    return C.compile_design(copy.deepcopy(spec), LEVERS, LEVELS)


def with_field(path, key, value, base="a-spaced-retrieval"):
    """The base design with key: value added to the part that path leads to."""
    spec = copy.deepcopy(SPECS[base])
    d = spec
    for step in path:
        d = d.setdefault(step, {}) if isinstance(step, str) else d[step]
    d[key] = value
    return spec


PHASE = ("arms", 1, "phases", 1)


def tries():
    bad = []
    for name in I.SECOND_TRY:
        for path in (PHASE, (*PHASE, "feedback")):
            got = plan(with_field(path, name, 2)).get("ignored") or []
            if [i["kind"] for i in got] != ["second_try"] or name not in got[0]["field"] or "second try" not in got[0]["says"]:
                bad.append((name, path, got))
        asks, doesnt = ((True, 3, "until correct"), (1, "1", False, None)) if name in I.ALL_TRIES else ((True, 1, "yes"), (0, "no", False, None))
        for more in asks:  # `try_again: true` and `retries: 1` ask for a second try, though Python counts True as 1
            if [i["kind"] for i in plan(with_field(PHASE, name, more)).get("ignored") or []] != ["second_try"]:
                bad.append((name, more))
        for one in doesnt:
            if plan(with_field(PHASE, name, one)).get("ignored"):
                bad.append((name, one))
    got = plan(with_field(PHASE, "features", ["try_again"])).get("ignored") or []
    return bad + ([] if [i["kind"] for i in got] == ["second_try"] else [("feature", got)])


def anywhere():
    places = {"the design": (), "population": ("population",), "content": ("content",), "checks": ("checks",), "run": ("run",), "arm": ("arms", 0), "phase": PHASE,
              "feedback": (*PHASE, "feedback"), "social": (*PHASE, "social")}
    specs = {k: with_field(p, "bananas", 7) for k, p in places.items()}
    m = with_field(PHASE, "mastery", {"criterion": .8, "window": 4, "max_attempts": 10, "bananas": 7})
    b = copy.deepcopy(SPECS["b-worked-examples-fading"])
    pack = next(iter(b["packs"]))
    b["packs"][pack]["bananas"] = 7
    u = copy.deepcopy(SPECS["b-worked-examples-fading"])
    next(a for a in u["arms"] if a.get("pattern"))["pattern"][0]["bananas"] = 7
    specs.update(mastery=m, pack=b, pattern=u)
    return [k for k, s in specs.items() if [(i["kind"], i["value"]) for i in plan(s).get("ignored") or []] != [("unknown_field", 7)]]


def aggregate(spec, n=12):
    """The evaluator's own output for the design, from made-up scores (the same for the same design): no simulated learner."""
    p, rng, third = plan(spec), np.random.default_rng(3), [[i * 3 // n == t for i in range(n)] for t in range(3)]
    masks = {"subset": [True] * n, **dict(zip(("t1", "t2", "t3"), third))}
    with tempfile.TemporaryDirectory() as d:
        runs, E.RUNS = E.RUNS, Path(d)
        try:
            (Path(d) / "spec.yaml").write_text(json.dumps(spec))
            (Path(d) / p["run_id"]).mkdir()
            for w in p["worlds"]:
                for s in p["run"]["seeds"]:
                    arms = {a["name"]: {o: rng.uniform(.3, .6, n).tolist() for o in p["outputs"]} for a in p["arms"]}
                    (Path(d) / p["run_id"] / f"{w}-seed{s}.json").write_text(json.dumps({"world": w, "seed": s, "seconds": 0.0, "harness": E.WA.HARNESS, "arms": arms, "masks": masks}))
            return E.aggregate_design(Path(d) / "spec.yaml", LEVERS)
        finally:
            E.RUNS = runs


def phase_fields_read():
    """The fields of a phase that the code reads, by its own text."""
    text = (EV / "compile.py").read_text() + (EV / "dont_know.py").read_text()
    return set(re.findall(r'\bph(?:\.get\(|\[)"([a-z_]+)"', text)) - {"pack"}  # `pack` is written by adapt(), not by a design


def spec_example():
    block = re.search(r"```yaml\narms:\n.*?```", (EV / "SPEC.md").read_text(), re.S).group(0).strip("`").removeprefix("yaml\n")
    return yaml.safe_load(block)


def limits():
    """What the plan says about a 5-minute limit on one phase: {(engine, activity): kinds}."""
    out = {}
    for base in ("a-spaced-retrieval", "d-catalogue-adult-italian"):
        for act in ("retrieval", "restudy", "worked_example", "lesson"):
            spec = copy.deepcopy(SPECS["a-spaced-retrieval"])
            if base[0] == "d":
                spec["content"]["content_type"] = "word_lists"
            spec["arms"][1]["phases"] = [{"name": "Do", "activity": act, "sessions": [0], "attempts_per_skill": 3}]
            without = plan(spec)
            spec["arms"][1]["phases"][0]["time_budget_min"] = 5
            p = plan(spec)
            got = p.get("ignored") or []
            ops = lambda q: [{k: v for k, v in o.items() if k != "budget_s"} for a in q["arms"] for s in a["sessions"] for o in s["ops"]]  # noqa: E731
            assert ops(p) == ops(without) and p["worlds"] == without["worlds"]
            assert all(i["field"].endswith("Do.time_budget_min") and i["value"] == 5 for i in got)
            out[p["engine"], act] = [i["kind"] for i in got]
    return out


KEPT = {("component", "retrieval"), ("component", "worked_example")}      # evaluate._practice_body stops these at the limit


def limits_right():
    got = limits()
    return len(got) == 8 and all(v == ([] if k in KEPT else ["time_limit"]) for k, v in got.items())


def unknown_in_use():
    pop = LEVERS["population"]
    return [i["field"] for s in [*SPECS.values(), spec_example()] for i in I.find(s, pop)], sorted(phase_fields_read() - set(I.KNOWN["phase"]))


def main():
    bad = tries()
    check("G1 a second try is named as one, under every name; a single try isn't", not bad, bad[:3])
    bad = anywhere()
    check("G2 an unknown field is reported wherever it stands", not bad, bad)
    near = plan(with_field(PHASE, "attempt_per_skill", 9))["ignored"][0]["says"]
    check("G2 a near miss names the field that may have been meant", "`attempts_per_skill`" in near, near)
    check("G2 words for people are left alone", not plan(with_field(PHASE, "notes", "for Tuesday")).get("ignored"))

    plain, asked = plan(SPECS["a-spaced-retrieval"]), plan(with_field(PHASE, "tries", 2))
    check("G3 the plan is the same but for `ignored`", {k: v for k, v in asked.items() if k != "ignored"} == plain and "ignored" not in plain)

    head = "\n".join(I.render(asked["ignored"]))
    check("G4 the text of compile.py says it", I.TITLE.upper() in C.as_text(asked) and "second try" in C.as_text(asked) and I.TITLE.upper() not in C.as_text(plain))
    agg = json.loads((EV / "out" / "a-spaced-retrieval.json").read_text())
    said, silent = R.render_design(dict(agg, ignored=asked["ignored"])), R.render_design(agg)
    check("G4 the report opens with it, and is otherwise the same", head in said and said.index(I.TITLE) < said.index("Design `a-spaced") and said.replace(head + "\n", "") == silent and I.TITLE not in silent)
    out, none = aggregate(with_field(PHASE, "tries", 2)), aggregate(SPECS["a-spaced-retrieval"])
    check("G4 the output holds it, and only where there is something to say", out.get("ignored") == asked["ignored"] and "ignored" not in none and json.dumps({k: v for k, v in out.items() if k not in ("ignored", "not_simulated")}, default=float)
          == json.dumps({k: v for k, v in none.items() if k != "not_simulated"}, default=float))
    # `not_simulated` is left out of that comparison: dont_know.py lists a field in which two arms differ, and did so before. With the field on both arms it says nothing, and `ignored` is the only change
    both = copy.deepcopy(SPECS["a-spaced-retrieval"])
    for arm in both["arms"]:
        arm["phases"][1]["tries"] = 2
    out2 = aggregate(both)
    check("G4 with a second try in every arm, `ignored` is all that is new", len(out2["ignored"]) == 3 and json.dumps({k: v for k, v in out2.items() if k != "ignored"}, default=float) == json.dumps(none, default=float))
    check("G4 the report of that output opens with it", head in R.render_design(out) and I.TITLE not in R.render_design(none))

    check("G7 a time limit is reported where nothing keeps it, and nowhere else", limits_right(), limits())
    words, I.LIMIT_WORDS = I.LIMIT_WORDS, None
    blind = limits_right()
    I.LIMIT_WORDS = words
    check("PLANTED FAULT word lists left out of the rule is seen", not blind)
    says = {p.stem: "aren't compared at equal time" in R.render_design(json.loads(p.read_text())) for p in sorted((EV / "out").glob("*-*.json"))}
    check("G8 the report says that time isn't equal: word lists, examples, rereading, and only there", says == {n: n[0] in "abd" for n in SPECS}, says)
    check("G5 and G6 no field in use is called ignored", unknown_in_use() == ([], []), unknown_in_use())
    kept = I.KNOWN["phase"]
    I.KNOWN["phase"] = tuple(f for f in kept if f != "order")
    used, read = unknown_in_use()
    I.KNOWN["phase"] = kept
    check("PLANTED FAULT a field missing from the list is seen by both", any(f.endswith(".order") for f in used) and read == ["order"], (used, read))
    if FAILED:
        raise SystemExit(f"{len(FAILED)} failed")


if __name__ == "__main__":
    main()
