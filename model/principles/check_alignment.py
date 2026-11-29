"""
Alignment checker v0: a learning pattern against assumptions about learners, goals and setting
(roadmap 2026-11-11, section 9 use 2, with the intake of section 3).

Asked. Given a pattern (the principles it uses, optionally by phase, with the features each phase has, such as a
timer or a public leaderboard) and an intake (the four kinds of question in roadmap section 3, unknowns allowed),
say which of each principle's boundary conditions the intake violates or puts at risk, with the reason, the
direction of the effect, its evidence level and the intake answer that drove it; which unknown answers would change
a flag (the "ask only what matters" list); which principles in the pattern pull against each other; and which are
not represented in the simulator, or represented at what level.

Inputs. principles.yaml (this folder): the table. ../mechanisms.yaml: mechanism status and rung, read live.
../out/ledger/pattern-status.json: the pattern table, to set each principle's model level (2 if any of its model_check
patterns is carried, else 1; not represented when it lists no mechanism). It is the registry source that replaced
STATUS.md (retired 10 Nov; fix-queue row 199, 20 Nov): the base-s2 table frozen from a working note not in this repository with its
provenance, which mechanisms_registry.py reads too, and which the next registration replaces; the level moves when it
does. Read through it, the 60 patterns STATUS.md's table gave are the same, state and passes, as the retired parse. A
model_check pattern absent from it fails --check rather than reading as failing.

Design choices and their reasons.
- A condition fires when every intake field it names is known and matches, and every feature it requires is present
  in a phase that uses the principle (or at pattern level). Severity is the table's: violated (the effect is
  expected to vanish or reverse for this intake) or at_risk (expected to shrink, or to look worse before it looks
  better, or to cost another outcome).
- Unknowns are not guessed. A condition whose known fields match but which names an unknown field is "open". The
  ask list enumerates every value of each unknown field, re-runs the conditions, and lists the field only if some
  value changes the flags (roadmap section 3, rule 2: ask only what matters for this design). Fields are ranked by
  the worst severity they could switch on, then by evidence level.
- Narrative fields (motivation, stakes, goal horizon, stereotype context) follow the roadmap: when unknown, no
  check is run and the report says so; they still appear in the ask list when they would change a flag.
- One derivation only: content above grade level with prior attainment unanswered is read as novice on this content,
  marked "assumed" (roadmap example: third graders on eighth-grade content -> difficulty mismatch).
- Population defaults by age band (roadmap section 3, rule 1) are NOT applied in v0: a default would turn an open
  flag into a fired one on an assumption the designer never made. v1 should add them with their sources and width.

Limits, stated so the output is read correctly.
- The table and every condition in it were coded by one AI agent session with no second coder (see the header of
  principles.yaml). Output is a prompt for a designer's judgement, not a prediction, and may not gate a study.
- Evidence levels on conditions are mostly 1 (literature) and several are 0 (untested proposals or analogy). Only
  the anxiety and self-efficacy x demand moderators are 3, from one PISA source, and they concern item demand only.
- The model level says whether the simulator could show a principle's effect, not whether the principle works; for
  principles marked circular the model's agreement is not independent evidence.
- No corpus is read. No data enters this folder.

Use.
    python3 check_alignment.py --pattern examples/p1.yaml --intake examples/i1.yaml [--json]
    python3 check_alignment.py --examples      # run the three worked examples, write out/examples.json and out/*.txt
    python3 check_alignment.py --render        # write PRINCIPLES.md from principles.yaml and the live model files
    python3 check_alignment.py --check         # validate the table against its own vocabulary and the model files
"""

from __future__ import annotations

import argparse
import itertools
import json
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent
SEVERITY_RANK = {"violated": 2, "at_risk": 1}
UNKNOWN = (None, "", "unknown", "?")
EXAMPLES = ("third-graders-leaderboard", "adults-timed-retrieval", "mixed-class-worked-examples")


# ------------------------------------------------------------------------------------------------ loading

def load_table(path: Path = HERE / "principles.yaml") -> dict:
    with open(path) as fh:
        table = yaml.safe_load(fh)
    table["by_id"] = {p["id"]: p for p in table["principles"]}
    return table


def load_mechanisms(path: Path = MODEL / "mechanisms.yaml") -> dict:
    with open(path) as fh:
        data = yaml.safe_load(fh)
    out = {}
    for m in data["mechanisms"]:
        cert = m.get("certainty") or {}
        out[m["id"]] = {"status": m.get("status"), "rung": cert.get("rung") or "none"}
    return out


PATTERN_STATUS = MODEL / "out" / "ledger" / "pattern-status.json"


def load_status(path: Path = PATTERN_STATUS) -> dict:
    """Pattern id -> (state, passes): from the pattern-status ledger (default; passes as 'k/n' over its seeds, ids as the
    STATUS.md table's), or from a STATUS.md-style table given by path (a working note not in this repository reads identically)."""
    if path.suffix == ".json":
        d = json.loads(path.read_text())
        n = len(d["seeds"])
        return {k: {"state": v["state"], "passes": f"{v['base_passes']}/{n}"} for k, v in d["patterns"].items()
                if re.fullmatch(r"[A-Z][A-Za-z0-9]*", k)}
    out = {}
    in_table = False
    for line in path.read_text().splitlines():
        if line.startswith("| Pattern | State | Base passes"):
            in_table = True
            continue
        if in_table:
            if not line.startswith("|"):
                if out:
                    break
                continue
            cells = [c.strip() for c in line.strip("|").split("|")]
            if len(cells) >= 3 and re.fullmatch(r"[A-Z][A-Za-z0-9]*", cells[0]):
                out[cells[0]] = {"state": cells[1], "passes": cells[2]}
    return out


def model_level(principle: dict, mechanisms: dict, status: dict) -> dict:
    mechs = principle.get("mechanisms") or []
    if not mechs:
        return {"represented": False, "level": None,
                "note": principle.get("not_represented_note", "no mechanism"), "mechanisms": [], "checks": []}
    checks = [{"pattern": p, **status.get(p, {"state": "absent from the pattern table", "passes": "-"})}
              for p in principle.get("model_check") or []]
    carried = any(c["state"].startswith("carried") for c in checks)
    return {
        "represented": True,
        "level": 2 if carried else 1,
        "partial": principle.get("representation") == "partial",
        "note": principle.get("not_represented_note", ""),
        "mechanisms": [{"id": m["id"], "role": m.get("role", ""),
                        **mechanisms.get(m["id"], {"status": "absent from mechanisms.yaml", "rung": "-"})}
                       for m in mechs],
        "checks": checks,
    }


# ------------------------------------------------------------------------------------------------ inputs

def normalise_intake(raw: dict, table: dict) -> tuple[dict, list]:
    """Return (answers, assumptions). Unknowns map to None. Unknown field names or values raise."""
    fields = table["intake_fields"]
    answers, assumptions = {}, []
    for k, v in (raw or {}).items():
        if k not in fields:
            raise ValueError(f"intake field {k!r} is not in principles.yaml intake_fields")
        if v in UNKNOWN:
            answers[k] = None
            continue
        if isinstance(v, bool):  # YAML 1.1 reads an unquoted yes/no as a boolean
            v = "yes" if v else "no"
        v = str(v)
        allowed = fields[k].get("values")
        if allowed and v not in allowed:
            raise ValueError(f"intake {k}={v!r}; allowed: {allowed} or unknown")
        answers[k] = v
    for k in fields:
        answers.setdefault(k, None)
    if answers["prior_attainment"] is None and answers["content_vs_grade"] == "above":
        answers["prior_attainment"] = "novice"
        assumptions.append("prior_attainment read as novice (assumed): content is above the learners' grade and "
                           "prior attainment on it was not given")
    return answers, assumptions


def resolve_pattern(raw: dict, table: dict) -> dict:
    """A pattern is {name, features?, phases: [{name, principles, features?}]} or {catalogue: <name>}."""
    if "catalogue" in raw:
        name = raw["catalogue"]
        ids = table["catalogue_patterns"].get(name)
        if ids is None:
            raise ValueError(f"catalogue pattern {name!r} is not mapped in principles.yaml catalogue_patterns")
        raw = {"name": name, "features": raw.get("features", []),
               "phases": [{"name": "(catalogue mapping)", "principles": ids, "features": []}]}
    feats = set(raw.get("features") or [])
    phases = []
    for i, ph in enumerate(raw["phases"]):
        for pid in ph["principles"]:
            if pid not in table["by_id"]:
                raise ValueError(f"phase {ph.get('name', i)}: unknown principle {pid!r}")
        bad = set(ph.get("features") or []) | feats
        bad -= set(table["pattern_features"])
        if bad:
            raise ValueError(f"unknown pattern features {sorted(bad)}")
        phases.append({"name": ph.get("name", f"phase {i + 1}"), "principles": list(ph["principles"]),
                       "features": sorted(set(ph.get("features") or []) | feats)})
    return {"name": raw.get("name", "pattern"), "phases": phases}


# ------------------------------------------------------------------------------------------------ evaluation

def _principle_features(pattern: dict) -> dict:
    out: dict = {}
    for ph in pattern["phases"]:
        for pid in ph["principles"]:
            out.setdefault(pid, {"phases": [], "features": set()})
            out[pid]["phases"].append(ph["name"])
            out[pid]["features"] |= set(ph["features"])
    return out


def fire(table: dict, pattern: dict, answers: dict) -> tuple[list, list]:
    """Return (fired, open). open = conditions whose known fields match but which name an unknown field."""
    fired, opened = [], []
    for pid, use in _principle_features(pattern).items():
        p = table["by_id"][pid]
        for c in p.get("boundary_conditions") or []:
            feat = c.get("requires_feature")
            if feat and feat not in use["features"]:
                continue
            when = c.get("when") or {}
            unknown = [f for f in when if answers.get(f) is None]
            if any(answers.get(f) is not None and answers[f] not in vals for f, vals in when.items()):
                continue
            rec = {"principle": pid, "condition": c["id"], "severity": c["severity"],
                   "direction": c["direction"], "effect": c["effect"], "evidence_level": c["evidence_level"],
                   "basis": c["basis"], "phases": use["phases"],
                   "driven_by": {f: answers[f] for f in when if answers.get(f) is not None},
                   "feature": feat}
            if unknown:
                rec["unknown_fields"] = unknown
                opened.append(rec)
            else:
                fired.append(rec)
    key = lambda r: (-SEVERITY_RANK[r["severity"]], -r["evidence_level"], r["principle"], r["condition"])
    return sorted(fired, key=key), sorted(opened, key=key)


def ask_list(table: dict, pattern: dict, answers: dict) -> list:
    """Unknown fields whose answer would change the flags, with what each value would switch on."""
    base, opened = fire(table, pattern, answers)
    base_ids = {r["condition"] for r in base}
    fields = sorted({f for r in opened for f in r["unknown_fields"]})
    out = []
    for f in fields:
        values = table["intake_fields"][f].get("values") or []
        by_value = {}
        for v in values:
            trial = dict(answers, **{f: v})
            got, _ = fire(table, pattern, trial)
            new = [r for r in got if r["condition"] not in base_ids]
            if new:
                by_value[v] = [f"{r['principle']}: {r['condition']} ({r['severity']}, level {r['evidence_level']})"
                               for r in new]
        # A field joint with another unknown can switch nothing alone; it still matters if the joint does.
        if not by_value:
            others = sorted({g for r in opened if f in r["unknown_fields"] for g in r["unknown_fields"]} - {f})
            for combo_vals in itertools.product(*[(table["intake_fields"][g].get("values") or []) for g in [f] + others]):
                trial = dict(answers, **dict(zip([f] + others, combo_vals)))
                got, _ = fire(table, pattern, trial)
                if any(r["condition"] not in base_ids for r in got):
                    by_value["(jointly with " + ", ".join(others) + ")"] = ["switches a flag in combination"]
                    break
        if by_value:
            worst = max((SEVERITY_RANK[r["severity"]], r["evidence_level"]) for r in opened if f in r["unknown_fields"])
            out.append({"field": f, "kind": table["intake_fields"][f]["kind"], "would_switch_on": by_value,
                        "_rank": worst})
    out.sort(key=lambda r: (-r["_rank"][0], -r["_rank"][1], r["field"]))
    for r in out:
        del r["_rank"]
    return out


def tensions(table: dict, pattern: dict) -> list:
    used = {pid for ph in pattern["phases"] for pid in ph["principles"]}
    return [t for t in table["tensions"] if t["a"] in used and t["b"] in used]


def check(pattern_raw: dict, intake_raw: dict, table: dict | None = None,
          mechanisms: dict | None = None, status: dict | None = None) -> dict:
    table = table or load_table()
    mechanisms = mechanisms if mechanisms is not None else load_mechanisms()
    status = status if status is not None else load_status()
    answers, assumptions = normalise_intake(intake_raw, table)
    pattern = resolve_pattern(pattern_raw, table)
    fired, _ = fire(table, pattern, answers)
    warnings = [{"check": c["id"], "message": c["message"], "evidence_level": c["evidence_level"],
                 "basis": c["basis"], "driven_by": {f: answers[f] for f in c["when"]}}
                for c in table.get("intake_checks") or []
                if all(answers.get(f) in vals for f, vals in c["when"].items())]
    used = []
    for ph in pattern["phases"]:
        for pid in ph["principles"]:
            if pid not in used:
                used.append(pid)
    models = {pid: model_level(table["by_id"][pid], mechanisms, status) for pid in used}
    narrative_unknown = [f for f, spec in table["intake_fields"].items()
                         if spec["kind"] == "narrative" and answers[f] is None]
    required_unknown = [f for f, spec in table["intake_fields"].items()
                        if spec["kind"] == "required" and answers[f] is None]
    return {
        "pattern": pattern["name"],
        "principles": used,
        "assumptions": assumptions,
        "required_unknown": required_unknown,
        "narrative_unknown_no_check_run": narrative_unknown,
        "intake_warnings": warnings,
        "flags": fired,
        "ask_only_what_matters": ask_list(table, pattern, answers),
        "tensions": tensions(table, pattern),
        "model": {
            "not_represented": [pid for pid, m in models.items() if not m["represented"]],
            "represented": {pid: {"level": m["level"], "partial": m["partial"],
                                  "mechanisms": [f"{x['id']} ({x['status']}, rung {x['rung']})" for x in m["mechanisms"]],
                                  "checks": [f"{c['pattern']}: {c['state']} {c['passes']}" for c in m["checks"]],
                                  "circularity": table["by_id"][pid]["circularity"]["flag"]}
                            for pid, m in models.items() if m["represented"]},
        },
    }


# ------------------------------------------------------------------------------------------------ output

def as_text(r: dict) -> str:
    L = [f"Pattern: {r['pattern']}", f"Principles: {', '.join(r['principles'])}"]
    for a in r["assumptions"]:
        L.append(f"Assumed: {a}")
    if r["required_unknown"]:
        L.append(f"Required intake fields missing (roadmap: block or ask for a range): {', '.join(r['required_unknown'])}")
    for w in r["intake_warnings"]:
        L.append(f"Intake warning ({w['check']}, level {w['evidence_level']}): {w['message']}")
    L.append("")
    L.append(f"FLAGS ({len(r['flags'])})")
    for f in r["flags"]:
        drv = ", ".join(f"{k}={v}" for k, v in f["driven_by"].items())
        if f["feature"]:
            drv = (drv + ", " if drv else "") + f"feature={f['feature']}"
        L.append(f"- [{f['severity']}] {f['principle']} / {f['condition']}: {f['direction']}; level {f['evidence_level']}; "
                 f"driven by {drv or '(none)'}")
        L.append(f"    {f['effect']}")
        L.append(f"    basis: {f['basis']}")
    L.append("")
    L.append("ASK ONLY WHAT MATTERS (unknown answers that would change a flag)")
    if not r["ask_only_what_matters"]:
        L.append("- none: no unknown answer changes a flag for this pattern")
    for a in r["ask_only_what_matters"]:
        L.append(f"- {a['field']} ({a['kind']})")
        for v, what in a["would_switch_on"].items():
            L.append(f"    if {v}: " + "; ".join(what))
    if r["narrative_unknown_no_check_run"]:
        L.append(f"Narrative fields unknown, no check run on them: {', '.join(r['narrative_unknown_no_check_run'])}")
    L.append("")
    L.append(f"TENSIONS INSIDE THE PATTERN ({len(r['tensions'])})")
    for t in r["tensions"]:
        L.append(f"- {t['a']} vs {t['b']} ({t['kind']}, level {t['evidence_level']}): {t['reason']}")
    L.append("")
    L.append("MODEL")
    L.append(f"- not represented (cannot simulate): {', '.join(r['model']['not_represented']) or 'none'}")
    for pid, m in r["model"]["represented"].items():
        L.append(f"- {pid}: level {m['level']}{' (partial)' if m['partial'] else ''}; circularity {m['circularity']}; "
                 f"{'; '.join(m['mechanisms'])}; checks: {'; '.join(m['checks']) or 'none'}")
    return "\n".join(L) + "\n"


def run_examples() -> dict:
    out = {}
    (HERE / "out").mkdir(exist_ok=True)
    for name in EXAMPLES:
        with open(HERE / "examples" / f"{name}.yaml") as fh:
            ex = yaml.safe_load(fh)
        res = check(ex["pattern"], ex["intake"])
        out[name] = res
        (HERE / "out" / f"{name}.txt").write_text(as_text(res))
    with open(HERE / "out" / "examples.json", "w") as fh:
        json.dump(out, fh, indent=1, ensure_ascii=False)
        fh.write("\n")
    return out


def render(table: dict | None = None) -> str:
    table = table or load_table()
    mechs, status = load_mechanisms(), load_status()
    L = ["# Principles table v0", "",
         "Generated by `check_alignment.py --render` from `principles.yaml`, `../mechanisms.yaml` and `../out/ledger/pattern-status.json`. "
         "Do not edit by hand.", "",
         "**Coder:** one AI agent session (11 Nov 2026), no second coder. This is a descriptive table: it may flag a "
         "design for a person to look at; it may not be used as a predictor, target or gate until a blind second "
         "coder (at least one human) has coded a sample and agreement is reported.", "",
         "Evidence levels (roadmap): 0 conjecture; 1 supported in the literature; 2 fits our tuned targets / spent data; "
         "3 passed a held-out test; 4 a rival was tested and excluded. Wiki markers: + supports, ~ conditional or "
         "mixed, - against; S strong, M moderate, W weak. Wiki evidence counts are the page's own (claims for / mixed / "
         f"against; distinct studies), at the learning-wiki of {table['wiki_commit'][:12]}.", ""]
    models = {p["id"]: model_level(p, mechs, status) for p in table["principles"]}
    n = len(models)
    rep = [k for k, m in models.items() if m["represented"]]
    by_level = {}
    for k in rep:
        by_level.setdefault(models[k]["level"], []).append(k)
    L.append("## Summary")
    L.append("")
    L.append(f"{n} principles. Represented in the simulator: {len(rep)} "
             + "(" + "; ".join(f"level {lv}: {len(v)}" for lv, v in sorted(by_level.items()))
             + f"; of which partial, the design lever absent: {sum(models[k]['partial'] for k in rep)}). "
             + f"Not represented: {n - len(rep)} ({', '.join(k for k in models if not models[k]['represented'])}).")
    L.append("")
    L.append("| Principle | Wiki page (claims for/mixed/against; studies) | Mechanisms (status, rung) | Model level | Model check | Circular | Benefit | Conditions |")
    L.append("|---|---|---|---|---|---|---|---|")
    for p in table["principles"]:
        m = models[p["id"]]
        ev = p["wiki"].get("evidence")
        evs = f"{ev['for']}/{ev['mixed']}/{ev['against']}; {ev['studies']}" if ev else "no page"
        page = p["wiki"]["page"].split(" ")[0] if ev else "none"
        mech = "; ".join(f"{x['id']} ({x['status']}, {x['rung']})" for x in m["mechanisms"]) or "not represented"
        chk = "; ".join(f"{c['pattern']} {c['state']}" for c in m["checks"]) or "-"
        lvl = "-" if m["level"] is None else str(m["level"]) + (" (partial)" if m["partial"] else "")
        L.append(f"| {p['name']} | `{page}` ({evs}) | {mech} | {lvl} | {chk} | {p['circularity']['flag']} | "
                 f"{p['benefit_timing']} | {len(p.get('boundary_conditions') or [])} |")
    L.append("")
    for p in table["principles"]:
        m = models[p["id"]]
        L.append(f"## {p['name']} (`{p['id']}`)")
        L.append("")
        L.append(f"**Claim.** {p['claim']}")
        L.append("")
        ev = p["wiki"].get("evidence")
        if ev:
            L.append(f"**Wiki.** `{p['wiki']['page']}`: {ev['claims']} claims ({ev['for']} for, {ev['mixed']} mixed, "
                     f"{ev['against']} against), {ev['studies']} studies ({ev['causal']} causal, {ev['quant_synthesis']} "
                     f"quantitative syntheses; {ev['with_effect_size']} report an effect size)."
                     + (f" {p['wiki']['note']}" if p['wiki'].get('note') else ""))
        else:
            L.append(f"**Wiki.** {p['wiki']['page']}")
        L.append("")
        L.append("**Key references.** " + "; ".join(f"{r['cite']}, https://doi.org/{r['doi']}" for r in p["key_refs"]))
        L.append("")
        if m["represented"]:
            L.append(f"**Model.** Level {m['level']}{' (partial: the design lever is absent)' if m['partial'] else ''}. " + "; ".join(
                f"`{x['id']}` ({x['status']}, rung {x['rung']}): {x['role']}" for x in m["mechanisms"]) + ". Checks: "
                + ("; ".join(f"{c['pattern']} {c['state']} ({c['passes']})" for c in m["checks"]) or "none") + "."
                + (f" {m['note']}" if m["note"] else ""))
        else:
            L.append(f"**Model.** Not represented: {m['note']}")
        L.append("")
        L.append(f"**Circularity.** {p['circularity']['flag']}: {p['circularity']['reason']}")
        L.append("")
        L.append(f"**Benefit timing.** {p['benefit_timing']}. **Short-term costs.** {p['short_term_costs']}")
        L.append("")
        L.append("| Condition | Intake fields | Feature | Severity | Direction | Level | Effect | Basis |")
        L.append("|---|---|---|---|---|---|---|---|")
        for c in p.get("boundary_conditions") or []:
            when = "; ".join(f"{k} = {'/'.join(v)}" for k, v in (c.get("when") or {}).items()) or "-"
            L.append(f"| `{c['id']}` | {when} | {c.get('requires_feature') or '-'} | {c['severity']} | {c['direction']} | "
                     f"{c['evidence_level']} | {c['effect']} | {c['basis']} |")
        L.append("")
    L.append("## Tensions")
    L.append("")
    L.append("| A | B | Kind | Level | Reason |")
    L.append("|---|---|---|---|---|")
    for t in table["tensions"]:
        L.append(f"| {t['a']} | {t['b']} | {t['kind']} | {t['evidence_level']} | {t['reason']} |")
    L.append("")
    L.append("## Patterns catalogue")
    L.append("")
    pc = table["patterns_catalogue"]
    L.append(f"Found: {pc['found']}. {pc['location']}. {pc['note']}")
    L.append("")
    for name, ids in table["catalogue_patterns"].items():
        L.append(f"- {name}: {', '.join(ids)}")
    L.append("")
    return "\n".join(L)


def validate(table: dict | None = None) -> list:
    """Return a list of problems; empty when the table is consistent with itself and the model files."""
    table = table or load_table()
    mechs, status = load_mechanisms(), load_status()
    fields, feats = table["intake_fields"], set(table["pattern_features"])
    errs, seen = [], set()
    for p in table["principles"]:
        if p["id"] in seen:
            errs.append(f"duplicate principle {p['id']}")
        seen.add(p["id"])
        for k in ("claim", "wiki", "key_refs", "circularity", "benefit_timing", "short_term_costs"):
            if k not in p:
                errs.append(f"{p['id']}: missing {k}")
        if p.get("benefit_timing") not in ("immediate", "delayed", "both"):
            errs.append(f"{p['id']}: benefit_timing {p.get('benefit_timing')!r}")
        for r in p.get("key_refs") or []:
            if not re.fullmatch(r"10\.\d{4,9}/\S+", str(r.get("doi", ""))):
                errs.append(f"{p['id']}: bad DOI {r.get('doi')!r}")
        for m in p.get("mechanisms") or []:
            if m["id"] not in mechs:
                errs.append(f"{p['id']}: mechanism {m['id']} not in mechanisms.yaml")
        if not p.get("mechanisms") and not p.get("not_represented_note"):
            errs.append(f"{p['id']}: unrepresented principle needs not_represented_note")
        for pat in p.get("model_check") or []:
            if pat not in status:
                errs.append(f"{p['id']}: model_check {pat} not in the pattern table (out/ledger/pattern-status.json)")
        ids = set()
        for c in p.get("boundary_conditions") or []:
            if c["id"] in ids:
                errs.append(f"{p['id']}: duplicate condition {c['id']}")
            ids.add(c["id"])
            if c["severity"] not in SEVERITY_RANK:
                errs.append(f"{c['id']}: severity {c['severity']!r}")
            if c["direction"] not in ("reverses", "null", "shrinks", "harms_other_outcome", "looks_worse_short_term"):
                errs.append(f"{c['id']}: direction {c['direction']!r}")
            if c["evidence_level"] not in (0, 1, 2, 3, 4):
                errs.append(f"{c['id']}: evidence_level {c['evidence_level']!r}")
            if not (c.get("when") or c.get("requires_feature")):
                errs.append(f"{c['id']}: neither intake field nor feature: it would fire on every intake")
            if c.get("requires_feature") and c["requires_feature"] not in feats:
                errs.append(f"{c['id']}: feature {c['requires_feature']} not in pattern_features")
            for f, vals in (c.get("when") or {}).items():
                if f not in fields:
                    errs.append(f"{c['id']}: field {f} not in intake_fields")
                    continue
                bad = set(vals) - set(fields[f].get("values") or [])
                if bad:
                    errs.append(f"{c['id']}: {f} values {sorted(bad)} not allowed")
    for c in table.get("intake_checks") or []:
        for f, vals in c["when"].items():
            if f not in fields or set(vals) - set(fields[f].get("values") or []):
                errs.append(f"intake check {c['id']}: bad field or value {f}={vals}")
    for t in table["tensions"]:
        for k in ("a", "b"):
            if t[k] not in seen:
                errs.append(f"tension: unknown principle {t[k]}")
    for name, ids in table["catalogue_patterns"].items():
        for pid in ids:
            if pid not in seen:
                errs.append(f"catalogue {name}: unknown principle {pid}")
    return errs


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--pattern")
    ap.add_argument("--intake")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--examples", action="store_true")
    ap.add_argument("--render", action="store_true")
    ap.add_argument("--check", action="store_true")
    a = ap.parse_args(argv)
    if a.check:
        errs = validate()
        for e in errs:
            print("ERROR", e)
        md = render()
        current = (HERE / "PRINCIPLES.md").read_text() if (HERE / "PRINCIPLES.md").exists() else ""
        if md != current:
            print("ERROR PRINCIPLES.md is stale: run --render")
            errs.append("stale")
        print("check:", "FAIL" if errs else "ok")
        return 1 if errs else 0
    if a.render:
        (HERE / "PRINCIPLES.md").write_text(render())
        print("wrote PRINCIPLES.md")
        return 0
    if a.examples:
        out = run_examples()
        for k, r in out.items():
            print(f"{k}: {len(r['flags'])} flags, {len(r['ask_only_what_matters'])} questions, "
                  f"{len(r['tensions'])} tensions, not represented: {r['model']['not_represented']}")
        return 0
    if not (a.pattern and a.intake):
        ap.error("give --pattern and --intake, or --examples / --render / --check")
    with open(a.pattern) as fh:
        pat = yaml.safe_load(fh)
    with open(a.intake) as fh:
        intake = yaml.safe_load(fh)
    res = check(pat.get("pattern", pat), intake.get("intake", intake))
    print(json.dumps(res, indent=1, ensure_ascii=False) if a.json else as_text(res))
    return 0


if __name__ == "__main__":
    sys.exit(main())
