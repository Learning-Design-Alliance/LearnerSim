"""
Render the evaluator's aggregates: out/<design>.json and out/<design>.md per design, the merged hole log
(out/holes.json, machine-readable) and its ranked rendering HOLES.md. Called by `evaluate.py aggregate`.

Ranking. Holes with the same id are one gap; its `designs` lists every design that hit it. Score = number of designs
affected x decision importance (1 minor, 2 changes a number a designer would read, 3 changes which design a designer
would choose or makes an asked-for answer impossible). Ties: the type order of compile.HOLE_TYPES, then id. Printed
numbers are rounded once, from the unrounded aggregate.
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import compile as C
import dont_know as DK
import ignored as IG
import ran_instead as RI  # noqa: E402
import unsure as US

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
BANNER = ("**Descriptive simulation on spent development seeds, not a validated prediction.** Mechanisms were tuned "
          "largely to the literature the principles come from, so agreement with a principle is not independent "
          "evidence (roadmap section 9, circularity warning). Ranges are across plausible worlds (base, relevant "
          "ablations, parameter settings), not confidence intervals.")
RANGE = ("**How to read a range.** We ran the comparison in several versions of the simulator, because nobody knows every setting for sure. The range runs from the smallest difference to the largest that any of them gave. It is "
         "not a confidence interval, and it is **likely to be too narrow**: there are few versions, chosen by hand, and settings we didn't try could give a smaller or a larger difference.")
RANGE_SKILLS = (" For example, we don't try mental load at half or at twice its usual weight, skills that are less alike, or rereading that teaches more. When we did, on many designs like these, most ranges came out wider. "
                "So use a range as a rough guide to how big a difference is, not as its limits.")

LEAST = ("**When a test score isn't marked unsure.** Every version that we ran then puts the same design ahead by at least half a percentage point. That is a fifth of one question on a test of 40; a smaller difference is no reason to "
         "choose a design. The other numbers have no such least size: there every version only has to point the same way.")
AGAIN = (" **Would the same answer come again?** With other random draws, a clear answer came again 96% of the time (95% interval 85% to 98%), and never the other way. On worked examples it was 82% and on hints and feedback 84%, both from few "
         "clear answers. We tried this on 48 pairs of designs in school maths at ages 8 to 11, on the test 30 days later only, never on blocked against mixed practice, and before the version with the older rule for forgetting was added. Only the random draws changed; "
         "other rules in the simulator weren't tried. It tells you how steady the report is, not whether it is right about real learners.")

FORGETTING = ("**How learners forget isn't settled.** So one version uses LearnerSim's older rule for it, which has one kind of forgetting where today's has two. An answer that is clear here holds under both rules. "
              "Running the older rule doesn't mean that we think it is right.")
FORGETTING_PART = ("**How learners forget isn't settled, and these answers were tried under one rule for it only.** This design is about part of a class. The version with LearnerSim's older rule is run for whole classes only.")
THIRDS = "The version with the older rule for forgetting is not in this table: it is run for the whole class only."


def equal_tries(agg) -> list:
    """Two designs are run at the tries they ask for, not at equal time. Said for word lists, where nothing takes time, and for skills where a design has worked examples or rereading."""
    used = {k for arm in agg["levers_used"].values() for k in arm}
    if agg.get("example_time") and "activity.worked_example" in used:
        reread = " Rereading takes no time in this report." if "activity.restudy" in used else ""
        return ["", f"**This design sets how long a worked example takes: {agg['example_time']:g} times as long as the problem.** A session keeps the time of the tries it asks for, and holds as many examples as fit.{reread} **The designs still aren't compared at equal time:** "
                "learners who stop early leave time unused, and more of them stop where there are more items. Each example is taken to teach as much as a problem with help, however many there are. That is an assumption, not a finding. If one teaches less, "
                "a lead from fitting in more examples shrinks or goes. So read the two together. A shorter time always lets more examples fit. It puts examples further ahead than a report without this setting only if each one teaches more than its share of a problem's time. If it teaches just its share, the designs come out about as they do without the setting. A design can set the time, but not what an example teaches."]
    if agg["engine"] == "facts":
        why = "in word lists nothing takes time, neither recall nor rereading"
    else:
        why = ", and ".join(t for k, t in (("activity.worked_example", "a worked example takes as long as solving the same problem"), ("activity.restudy", "rereading takes no time")) if k in used)
    if not why:
        return []
    return ["", f"**These designs aren't compared at equal time.** Each side does the tries it asks for. In this report {why}. Real learners may need more time for one than for the other, so don't read a lead here as a lead for the same minutes of study."]


TIED = "same for every learner"


def f(x, nd=3):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "n/a"
    return f"{x:+.{nd}f}" if nd < 0 else f"{x:.{nd}f}"


def sf(x, nd=3):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "n/a"
    return f"{x:+.{nd}f}"


def nd_for(o):
    return 1 if o in ("time_on_task_min", "curriculum_attempts") else 3


def render_design(agg: dict) -> str:
    whose = RI.render(agg.get("ran_instead"))  # the first sentence, and again over every table of numbers
    L = [f"# {agg['title']}", "", *whose, BANNER, "", *IG.render(agg.get("ignored") or []), *DK.render(agg.get("not_simulated") or [])]
    r = agg["run"]
    L.append(f"Design `{agg['design']}`; engine {agg['engine']}; reference arm `{agg['reference']}`. "
             f"Run: N {r['n_learners']} learners, spent seeds {r['seeds']}, {len(agg['worlds'])} worlds, {r['jobs']} jobs, "
             f"{r['cpu_seconds']:.0f} CPU seconds.")
    if agg["engine"] == "component":
        s = agg["start"]
        L.append(f"Simulated start: year {s['year']}, school day {s['day']}; target maths components {s['targets']}.")
    hz = agg.get("harness") or {}
    if hz:
        L.append(f"Harness {hz['version']}: lesson path {hz['lesson_path']}; checks {hz['check']}; restudy {hz['restudy']}; "
                 f"hints off {hz['hints_off']}. Each works around a world.py defect (hole log: worked around in evaluator, "
                 "fix belongs in world.py).")
    if agg.get("product_safe"):
        L += ["", f"**{agg['label'].split('; ', 1)[1]}**"]
    if agg.get("assumption"):  # evaluate.EXPLAINED_AS_STUDY
        L += ["", f"**{agg['assumption']}**"]
    if agg["out_of_range"]:
        L += ["", f"**OUT OF RANGE ({', '.join(agg['out_of_range'])}): every output below is an extrapolation at level 0. "
              "It shows what the machinery does, not what these learners would do.**"]
        ru = agg.get("range_uncertainty")
        if ru:  # fix-queue row 107: how far outside, per axis
            L += ["", f"Distance from the calibrated range (an uncertainty, not an interval): age, {ru['age']['text']}; "
                  f"{ru['domain']['text']}. {ru['rule'][0].upper()}{ru['rule'][1:]}."]
    if agg["assumed"]:
        L += ["", "Assumed (defaults, each in the hole log):"]
        L += [f"- {a['field']} = {a['value']} ({a['source']})" for a in agg["assumed"]]
    L += ["", f"Decision check (from the goal horizon): **{agg['decision_check']}**.", "", "## Outputs by arm",
          "", *whose, "Base world mean (seed SD) and range across counted worlds. Level: evidence level of the rows the absolute "
          "value rests on (evaluator/levels.yaml).", "",
          "| output | arm | base | seed SD | range | level |", "|---|---|---:|---:|---|:-:|"]
    for o, row in agg["outputs"].items():
        nd = nd_for(o)
        for a, v in row["arms"].items():
            L.append(f"| {o} | {a} | {f(v['base'], nd)} | {f(v['base_seed_sd'], nd)} | {f(v['range'][0], nd)} to "
                     f"{f(v['range'][1], nd)} | {v['level']} |")
    L += ["", "## Comparisons with the reference arm", "", *whose,
          "Difference arm minus reference (paired, same learners). Direction is called only when the base difference "
          "exceeds two seed standard errors. Agreement: share of counted worlds whose difference has the base's sign and, on the three test scores, is at least half a percentage point (0.005). "
          "\"Unsure\" beside a direction: the base world names it, and at least one counted world doesn't share it by that rule. "
          "Level: rows the difference rests on (the levers that differ, plus the output's own rows).", "",
          "| output | arm vs ref | base diff | direction | range | worlds agreeing | level |", "|---|---|---:|---|---|---:|:-:|"]
    for o, row in agg["outputs"].items():
        nd = nd_for(o)
        for a, c in row["comparisons"].items():
            if c.get("tie"):  # the same for every learner: no size, no winner (ties.py)
                L.append(f"| {o} | {a} vs {c['vs']} | | {c['direction']} (note below) | | | {c['level']} |")
                continue
            ag = "n/a" if isinstance(c["share_worlds_agreeing"], float) and math.isnan(c["share_worlds_agreeing"]) \
                else f"{c['share_worlds_agreeing']:.0%}"
            L.append(f"| {o} | {a} vs {c['vs']} | {sf(c['base_diff'], nd)} | {c['direction']}{', unsure (see below)' if c.get('unsure') else ''} | {sf(c['range'][0], nd)} to "
                     f"{sf(c['range'][1], nd)} | {ag} | {c['level']} |")
    unsure = {}
    for o, row in agg["outputs"].items():
        for a, c in row["comparisons"].items():
            if c.get("unsure"):
                unsure.setdefault((a, c["vs"], c["direction"], c["unsure"]["says"]), []).append(o)
    if unsure:
        L += ["", "**What the unsure answers depend on.** The simulator's default version names each direction, and not every version that we ran bears it out:", ""]
        L += [f"- {a} vs {ref} ({', '.join(os_)}): {way} by default. {says}" for (a, ref, way, says), os_ in unsure.items()]
    if any(row["comparisons"] for row in agg["outputs"].values()):
        L += ["", RANGE + (RANGE_SKILLS if agg["engine"] != "facts" else "")]
        if "older_memory" in agg["worlds"]:
            L += ["", FORGETTING]
        elif "older_memory" in (agg.get("not_for_part_of_class") or []):
            L += ["", FORGETTING_PART]
        L += equal_tries(agg)
        if any(o in US.TESTS and row["comparisons"] for o, row in agg["outputs"].items()):
            L += ["", LEAST + (AGAIN if agg["engine"] != "facts" else "")]
    notes = {}
    for o, row in agg["outputs"].items():
        for a, c in row["comparisons"].items():
            if c.get("tie"):
                notes.setdefault((a, c["vs"], c["tie"]["says"]), []).append(o)
    if notes:
        L += [""] + [f"**{a} vs {ref}** ({', '.join(os_)}): {says}" for (a, ref, says), os_ in notes.items()]
        if agg.get("not_simulated"):
            L += ["", "What research says about these designs is at the top of this report."]
    tied = {(o, a) for o, row in agg["outputs"].items() for a, c in row["comparisons"].items() if c.get("tie")}
    terc = {o: row["by_prior_tercile"] for o, row in agg["outputs"].items() if row.get("by_prior_tercile")}
    if terc:
        L += ["", "### By prior attainment third (general maths level at the start)", "", *whose,
              "Base difference arm minus reference, and range across counted worlds. Shown for every design so the answer's "
              "dependence on prior attainment is visible (roadmap section 3, rule 2).", "",
              "| output | arm | bottom third | middle third | top third |", "|---|---|---|---|---|"]
        for o, by in terc.items():
            for a, g in by.items():
                cells = [TIED] * 3 if (o, a) in tied else [f"{sf(g[t]['base_diff'])} ({sf(g[t]['range'][0])} to {sf(g[t]['range'][1])})" for t in ("t1", "t2", "t3")]
                L.append(f"| {o} | {a} | " + " | ".join(cells) + " |")
        if "older_memory" in agg["worlds"]:
            L += ["", THIRDS]
    L += ["", "## Worlds", "", *whose, "| world | status | counted | per-world difference on the decision check | note |", "|---|---|:-:|---|---|"]
    dc = agg["decision_check"] if agg["decision_check"] in agg["outputs"] else next(iter(agg["outputs"]))
    for w, ws in agg["worlds"].items():
        diffs = "; ".join(f"{a}: {TIED if (dc, a) in tied else sf(c['per_world'][w])}" for a, c in agg["outputs"][dc]["comparisons"].items())
        L.append(f"| {w} | {ws['status']} | {'yes' if ws['counted'] else 'NO'} | {diffs} | {ws['note']} |")
    L += ["", "## Alignment checker (principles/check_alignment.py), per arm", "",
          "One AI coder, no second coder: flags are prompts for a designer, not predictions. The checker's per-principle "
          "model-check states are not shown (this evaluator reads no pass/miss record).", ""]
    for a, r_ in agg["alignment"].items():
        L.append(f"**{a}** ({r_['pattern']}): {len(r_['flags'])} flags; not represented: "
                 f"{', '.join(r_['model']['not_represented']) or 'none'}; asks about: "
                 f"{', '.join(x['field'] for x in r_['ask_only_what_matters']) or 'nothing'}")
        for w in r_["intake_warnings"]:
            L.append(f"- intake warning (level {w['evidence_level']}): {w['message']}")
        for fl in r_["flags"]:
            L.append(f"- [{fl['severity']}] {fl['principle']} / {fl['condition']} (level {fl['evidence_level']}): {fl['effect']}")
        for t in r_["tensions"]:
            L.append(f"- tension {t['a']} vs {t['b']} (level {t['evidence_level']}): {t['reason']}")
        L.append("")
    L += ["## Mapping (spec field -> simulator)", "", "| field | value | status | how | approximation |", "|---|---|---|---|---|"]
    seen = set()
    for m in agg["mapping"]:
        key = (m["field"], str(m["value"]))
        if key in seen:
            continue
        seen.add(key)
        L.append(f"| {m['field']} | {m['value']}{' (assumed)' if m.get('assumed') else ''} | {m['status']} | "
                 f"{m.get('how', '')} | {m.get('approximation', '')} |")
    L += ["", f"## Holes for this design ({len(agg['holes'])}), by scope", ""]
    for sc in ("pack", "pattern", "population", "output", "world", "code"):
        hs = [h for h in agg["holes"] if h.get("scope") == sc]
        if not hs:
            continue
        L += [f"### {sc} ({len(hs)})", ""]
        for h in sorted(hs, key=lambda h: (C.HOLE_TYPES.index(h["type"]), -h["importance"], h["id"])):
            L.append(f"- **[{h['type']}] {h['id']}** (importance {h['importance']}; {h['remedy_class']}): {h['what']} "
                     f"Where: {h['where']}. Remedy: {h['remedy']}")
        L.append("")
    return "\n".join(L) + "\n"


def merge_holes(per_design: list) -> list:
    merged = {}
    for holes in per_design:
        for h in holes:
            m = merged.get(h["id"])
            if m is None:
                merged[h["id"]] = dict(h, designs=list(h["designs"]), what_by_design={h["designs"][0]: h["what"]})
                continue
            for d in h["designs"]:
                if d not in m["designs"]:
                    m["designs"].append(d)
                m["what_by_design"].setdefault(d, h["what"])
            m["importance"] = max(m["importance"], h["importance"])
    out = list(merged.values())
    for h in out:
        h["score"] = len(h["designs"]) * h["importance"]
    out.sort(key=lambda h: (-h["score"], C.HOLE_TYPES.index(h["type"]), h["id"]))
    for i, h in enumerate(out, 1):
        h["rank"] = i
    return out


def render_holes(holes: list, designs: list) -> str:
    L = ["# Hole log: what the simulator could not represent or had to assume", "",
         "Generated by `evaluate.py aggregate` from out/holes.json (do not edit by hand). The product of the evaluator: "
         "each gap names where it is in the code, which example designs hit it, and the class of remedy (study, external "
         "data, code fix, out of scope). Score = designs affected x decision importance (1-3).", "",
         f"Designs: {', '.join(designs)}.", "", "## Ranked", "",
         "Scope: pack (a lever inside one pack), pattern (order, gaps and progression between packs), population, "
         "output, world (the plausible-world ensemble) or code.", "",
         "| rank | score | scope | type | id | designs | remedy class | remedy |", "|---:|---:|---|---|---|---|---|---|"]
    for h in holes:
        L.append(f"| {h['rank']} | {h['score']} | {h['scope']} | {h['type']} | {h['id']} | {len(h['designs'])} | "
                 f"{h['remedy_class']} | {h['remedy']} |")
    L += ["", "## By scope", ""]
    for sc in ("pack", "pattern", "population", "output", "world", "code"):
        L.append(f"- {sc}: {sum(1 for h in holes if h['scope'] == sc)}")
    L += ["", "## By type", ""]
    for t in C.HOLE_TYPES:
        hs = [h for h in holes if h["type"] == t]
        L.append(f"- {t}: {len(hs)}")
    touched = {h["id"] for h in holes}
    rest = {k: v for k, v in C.load_levers()["code_findings"].items() if k not in touched}
    if rest:
        L += ["", "## Code findings no example design touched (levers.yaml code_findings)", ""]
        for k, v in rest.items():
            L.append(f"- **{k}** ({v['remedy_class']}; touched by lever {', '.join(v['touched_by'])}): {v['what']}. "
                     f"Where: {v['where']}. Remedy: {C.remedy_text(v)}")
    L += ["", "## Top ten in detail (all entries: out/holes.json; per design: out/<design>.md)", ""]
    for h in holes[:10]:
        L.append(f"**{h['rank']}. {h['id']}** [{h['type']}], importance {h['importance']}, designs: {', '.join(h['designs'])}.")
        L.append(f"  What: {next(iter(h['what_by_design'].values()))}")
        L.append(f"  Where: {h['where']}. Field: {h['field']}. Remedy ({h['remedy_class']}): {h['remedy']}")
        L.append("")
    return "\n".join(L)


def write_all(specs):
    import evaluate as E
    OUT.mkdir(exist_ok=True)
    levers = C.load_levers()
    per, names, index = [], [], {}
    for sp in specs:
        agg = E.aggregate_design(sp, levers)
        (OUT / f"{agg['design']}.json").write_text(json.dumps(agg, indent=1, default=float) + "\n")
        (OUT / f"{agg['design']}.md").write_text(render_design(agg))
        per.append(agg["holes"])
        names.append(agg["design"])
        index[agg["design"]] = {"title": agg["title"], "run": agg["run"]}
        print(f"wrote out/{agg['design']}.json and .md ({len(agg['holes'])} holes)")
    if E.EXPLAINED_AS_STUDY:  # the hole log describes the default evaluator
        print("the hole log is left as it was: an assumption is switched on")
        return
    holes = merge_holes(per)
    (OUT / "holes.json").write_text(json.dumps({"label": "hole log v0 (descriptive)", "designs": index, "holes": holes},
                                               indent=1) + "\n")
    (HERE / "HOLES.md").write_text(render_holes(holes, names))
    print(f"wrote out/holes.json and HOLES.md ({len(holes)} distinct holes)")
