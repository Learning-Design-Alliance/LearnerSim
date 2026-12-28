"""The evaluator's report runs LearnerSim's older rule for forgetting as one more version (`older_memory` in model/evaluator/levers.yaml), and says so in plain words.

  O1 the version is the older rule and nothing else: G9 at 0, every other memory switch off, and the simulator's own default isn't moved
  O2 it runs for every design that teaches, practises or rereads skills, one-day courses included. Not for word lists, which have their own rule
  O3 an answer that turns under it, or that it leaves open, reads "unsure" and the report names it in words
  O4 an answer that holds under it stays as it was: the same direction, size and mark as without the version
  O5 it can only take a clear answer away: on 20 sets of made-up results, nothing is clear with it that wasn't clear without it
  O6 for the whole class only: a run of it stores no thirds of the class, a stored result has none of it in the table by thirds, and the report says so under that table
  O7 a design about part of a class doesn't run it, and its report says that its answers were tried under one rule for forgetting only
  O8 the report says that how learners forget isn't settled, and no long dash
  PLANTED FAULTS the version shown and not counted: O3 catches it. The version read by thirds: O6 catches it, in a run and in a stored result

The results in O3 to O8 are made up. One small class is simulated for O6, on a spent seed; only which groups it stores is looked at.
    python3 checks/test_older_memory.py          # about a minute; exit 1 if any check fails
"""
import copy
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import test_unsure as T  # noqa: E402  (its made-up results, and the paths to the evaluator)

C, E, R, LEVERS, EV = T.C, T.E, T.R, T.LEVERS, T.EV
V, FAILED = "older_memory", []


def check(name, ok):
    print(f"{'passed' if ok else 'FAILED'}  {name}", flush=True)
    if not ok:
        FAILED.append(name)


def design(name, change=None):
    s = copy.deepcopy(C.load_spec(EV / "designs" / f"{name}.yaml"))
    if change:
        change(s)
    return s


def groups_stored(whole_class):
    """The groups that a small run of the version stores, simulated in its own process. No score is printed."""
    code = f"""
import sys; sys.path[:0] = [{str(EV)!r}, {str(EV.parent)!r}]
import compile as C, evaluate as E
lv = C.load_levers()
lv["worlds"][{V!r}]["whole_class"] = {whole_class}
s = C.load_spec({str(EV / 'designs' / 'e-single-pack-retrieval.yaml')!r})
s["run"] = {{"n_learners": 30, "seeds": [0]}}
r = E.run_component(C.compile_design(s, lv), {V!r}, 0, lv)
W = sys.modules["world"]
print(sorted(r["masks"]), W.G9, [n for n in ("MEM_FLOOR", "MEM_SAV", "MEM_INTF", "TWO_STORE", "G9_TT", "G9_DL", "G9_CONS", "R30_LAB_DAYS") if getattr(W, n)])
"""
    p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env={k: v for k, v in os.environ.items() if k != "EVALUATOR_WORLDS"})
    if p.returncode:
        raise SystemExit(p.stderr[-1500:])
    return p.stdout.splitlines()[-1]


def thirds(agg):
    return [x for row in agg["outputs"].values() for by in row["by_prior_tercile"].values() for g in by.values() for x in g["range"]]


def comparisons(agg):
    return {(o, a): c for o, row in agg["outputs"].items() for a, c in row["comparisons"].items()}


def main():
    import world
    ws = LEVERS["worlds"][V]
    ran = groups_stored(True)
    check("O1 G9 at 0 and nothing else", ws["set"] == {"G9": 0} and not {"switch", "coupling_switch", "population"} & set(ws) and ran.endswith(" 0 []"))
    check("O1 the default rule is still today's", bool(world.G9))
    check("O2 counted, like the other versions", not ws.get("exclude_from_range") and not ws.get("asked_for"))

    def one(activity):
        def change(s):
            s["packs"]["practice-pack"]["phases"] = [{"name": "Only this", "activity": activity, "sessions": [0], **({} if activity == "lesson" else {"attempts_per_skill": 4})}]
        return change
    runs = {n: V in C.compile_design(design(n), LEVERS)["worlds"] for n in (p.stem for p in (EV / "designs").glob("*.yaml"))}
    check("O2 every example on skills runs it, the word list doesn't", runs == {n: not n.startswith("d-") for n in runs} and len(runs) == 5)
    check("O2 a one-day course of one activity runs it", all(V in C.compile_design(design("e-single-pack-retrieval", one(a)), LEVERS)["worlds"] for a in ("lesson", "retrieval", "restudy")))

    base = {("base", o): (.02, .001) for o in T.OUTS}
    turned = T.aggregate(base | {(V, o): (-.03, .001) for o in T.OUTS}, np.random.default_rng(1))
    level = T.aggregate(base | {(V, o): (-.0004, .001) for o in T.OUTS}, np.random.default_rng(1))
    holds = T.aggregate(base, np.random.default_rng(1))
    text = {k: R.render_design(a) for k, a in (("turned", turned), ("level", level), ("holds", holds))}
    unsure = lambda a, says: all([d["world"] for d in c["unsure"]["depends_on"]] == [V] and c["unsure"]["says"] == says for c in comparisons(a).values() if c.get("unsure")) and all(c.get("unsure") for c in comparisons(a).values())  # noqa: E731
    check("O3 a winner that turns reads unsure, and the older rule is named", unsure(turned, "The other design comes out ahead if learners forget by the older rule.") and "The other design comes out ahead if learners forget by the older rule." in text["turned"])
    check("O3 a winner that it leaves open reads unsure, and the older rule is named", unsure(level, "Neither is shown to be ahead if learners forget by the older rule.") and "Neither is shown to be ahead if learners forget by the older rule." in text["level"])

    keep = ws["whole_class"]
    LEVERS["worlds"][V] = {**ws, "exclude_from_range": True}
    hidden = T.aggregate(base | {(V, o): (-.03, .001) for o in T.OUTS}, np.random.default_rng(1))
    check("PLANTED FAULT a version shown and not counted is caught by O3", not any(c.get("unsure") for c in comparisons(hidden).values()))
    LEVERS["worlds"][V] = {**ws, "for": []}
    without = T.aggregate(base, np.random.default_rng(1))
    LEVERS["worlds"][V] = ws
    same = ("vs", "base_diff", "base_diff_seed_se", "direction", "share_worlds_agreeing")
    check("O4 an answer that holds is as it was", V in holds["worlds"] and V not in without["worlds"] and all(not c.get("unsure") and [c[k] for k in same] == [comparisons(without)[k2][k] for k in same] for k2, c in comparisons(holds).items()) and ", unsure" not in text["holds"])

    rng, clear = np.random.default_rng(7), [0, 0]
    ok, worlds = True, holds["worlds"]
    named = lambda c: c["direction"] in ("higher", "lower")  # noqa: E731
    for _ in range(20):
        eff = {(w, o): (float(rng.normal(.02, .012)), .001) for w in worlds for o in T.OUTS if w == "base" or rng.random() < .1 or w == V}
        state = rng.bit_generator.state
        with_it = T.aggregate(eff, rng)
        again = np.random.default_rng()
        again.bit_generator.state = state
        LEVERS["worlds"][V] = {**ws, "exclude_from_range": True}
        out = T.aggregate(eff, again)
        LEVERS["worlds"][V] = ws
        for k, c in comparisons(with_it).items():
            a, b = named(c) and not c.get("unsure"), named(comparisons(out)[k]) and not comparisons(out)[k].get("unsure")
            ok &= not (a and not b) and c["direction"] == comparisons(out)[k]["direction"]
            clear = [clear[0] + a, clear[1] + b]
    check(f"O5 nothing becomes clear with it ({clear[1]} clear without it, {clear[0]} with it)", ok and 0 < clear[0] < clear[1])

    check("O6 a run of it stores the whole class and no thirds", ran.startswith("['subset'] "))
    check("PLANTED FAULT a run that stores thirds is caught by O6", keep is True and groups_stored(False).startswith("['subset', 't1'"))
    whole = lambda a: min(c["range"][0] for c in comparisons(a).values())  # noqa: E731
    check("O6 a stored result has it in the range for the whole class and not by thirds", whole(turned) < -.02 and min(thirds(turned)) > 0 and thirds(turned) == thirds(holds))
    LEVERS["worlds"][V] = {**ws, "whole_class": False}
    leaky = T.aggregate(base | {(V, o): (-.03, .001) for o in T.OUTS}, np.random.default_rng(1))
    LEVERS["worlds"][V] = ws
    check("PLANTED FAULT a stored result by thirds is caught by O6", min(thirds(leaky)) < 0)
    after = text["holds"].split("### By prior attainment third")[1].split("## Worlds")[0]
    check("O6 the report says so under the table by thirds", R.THIRDS in after)

    part = C.compile_design(design("a-spaced-retrieval", lambda s: s["population"].update(prior_attainment="novice")), LEVERS)
    check("O7 a design about part of a class doesn't run it", V not in part["worlds"] and part["not_for_part_of_class"] == [V] and part["population_settings"]["subset"] == "bottom_third")
    part_agg = copy.deepcopy(without) | {"not_for_part_of_class": [V]}
    words = R.render_design(part_agg)
    check("O7 its report says that one rule only was tried", R.FORGETTING_PART in words and R.FORGETTING not in words and R.THIRDS not in words)
    check("O8 how learners forget isn't settled, in words", all(x.count(R.FORGETTING) == 1 and R.FORGETTING_PART not in x for x in text.values()) and "isn't settled" in R.FORGETTING and not any(d in t for t in (R.FORGETTING, R.FORGETTING_PART, R.THIRDS, ws["plain"], ws["note"]) for d in "\u2013\u2014"))
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
