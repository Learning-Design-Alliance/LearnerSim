"""
What would add certainty to each target (David, 10 Nov 2026: "register somewhere what would add certainty to each target
so we can add that to a list of research next steps"). Generated from targets.yaml, so it stays current: every run
re-reads the registry's mapping gaps, age status and staged age matches, reconciled grades and their haze codes,
declared uncertainties, construct flags and decision records.

Each next step is filed under who can supply it:
  PUBLISHED    a study the field has to supply or we have to find (a replication, an on-age study, a printed interval)
  OUR-ANALYSIS work this programme can do on data or texts it has (a split-half, a recompute, a full read)
  MODEL        work on the simulator (run at the source's age, an ablation that makes the key discriminating)
  DECISION     a registration or a decision by David (adopting staged evidence, a flagged choice)
  PERSON       a human reference coder or a document only a person can obtain

    python3 target_next_steps.py              -> out/audit/target-next-steps.md (all targets; held-out first)
    python3 target_next_steps.py --summary    counts by kind of step
"""
from __future__ import annotations

import collections
import sys
from pathlib import Path

import target_registry as R
import target_grades as TG

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "audit" / "target-next-steps.md"
CODE_STEP = {
    "N": ("PUBLISHED", "an independent replication with a printed interval (on-age preferred)"),
    "CI0": ("PUBLISHED", "a study whose printed interval excludes the null"),
    "ID": ("PUBLISHED", "a study that measures the same construct with the same instrument class"),
    "AGE": ("PUBLISHED", "an on-age (8-11) estimate, or MODEL: run the simulator at the source's age"),
    "FORK": ("PUBLISHED", "a pre-registered or complete-outcome report of the same effect"),
    "QUAL": ("PUBLISHED", "a source that prints a quantity"),
    "NOINT": ("PUBLISHED", "a source that prints an interval"),
}


def codes_of(e: dict) -> set:
    """Haze codes on the target's evidence: from staged reconciled grades' records where present, else the in-force
    clauses' blind grades (named in their basis)."""
    out = set()
    for c in e.get("clauses") or []:
        if c.get("status") != "in-force" or c.get("grade") not in ("hazy", "contested"):
            continue
        for g in c.get("grades") or []:
            if isinstance(g, dict) and g.get("blind") is True:
                out |= set(g.get("codes") or []) & set(CODE_STEP) | TG.named_codes(g.get("basis"))
    return out


def steps_for(k: str, e: dict) -> list:
    S = []
    miss = R.missing(e)
    if miss:
        rl = str((e.get("source") or {}).get("read_level"))
        kind = "OUR-ANALYSIS" if rl.upper().startswith("FULL") else "PERSON"
        S.append((kind, f"mapping: fill {', '.join(miss)} (source read {rl}; a full read, or the PDF)"))
    for u in e.get("unreported") or []:
        w = u.get("widening") or {}
        if u.get("field") == "estimand.reliability" and "owed" in w:
            S.append(("PUBLISHED", f"reliability: {str(w['owed']).split(' | ')[0]}"))
    staged = e.get("age_match_staged")
    if e.get("role") == "held-out" and e.get("age_status") != "ON" and not staged:
        chk = e.get("age_match_checked") or e.get("ladder_search_checked") or {}
        v = chk.get("verdict", "not searched")
        S.append(("PUBLISHED", f"age: an on-age (8-11) estimate of the same estimand (search verdict: {v})"))
        S.append(("MODEL", "age: run the simulator at the source's age (step 2), keeping the pooled evidence"))
    if staged:
        S.append(("DECISION", "adopt the staged evidence in the next registration (main session)"))
        for g in staged.get("grades_reconciled") or []:
            if g.get("reconciled") in ("hazy", "contested") and g["clause"] in ("dir", "size", "no-effect"):
                S.append(("PUBLISHED", f"{g['clause']}: reconciled {g['reconciled']} on the on-age evidence; "
                                       f"an independent on-age replication with an interval"))
        for f in ("decision_flag", "band_width_flag"):
            if staged.get(f):
                S.append(("DECISION", f"{f.replace('_', ' ')}: {str(staged[f])[:160]}"))
        if staged.get("bands_pending"):
            S.append(("OUR-ANALYSIS", "band pending: " + str((staged.get("within_learner_attempt") or {}).get("next", ""))[:200]))
    for c in sorted(codes_of(e)):
        kind, what = CODE_STEP[c]
        S.append((kind, f"{c}: {what}"))
    if e.get("construct_uncertainty"):
        S.append(("PERSON", "construct: a human reference coding of the model-coded feature "
                            f"({str(e['construct_uncertainty'].get('why_no_reference', ''))[:120]})"))
    disc = (e.get("discriminating") or {}).get("value")
    if e.get("role") == "held-out" and disc != "yes":
        S.append(("MODEL", "discrimination: an ablation or rival that this statistic separates (it moves under none, "
                           "or all, today)"))
    seen, out = set(), []
    for s in S:
        if s not in seen:
            seen.add(s)
            out.append(s)
    return out


def main(argv=None) -> int:
    a = argv if argv is not None else sys.argv[1:]
    ents = R.entries(R.load())
    order = {"held-out": 0, "tuned": 1, "diagnostic": 2}
    rows, kinds = [], collections.Counter()
    for k in sorted(ents, key=lambda k: (order.get(ents[k].get("role"), 3), k)):
        st = steps_for(k, ents[k])
        rows.append((k, ents[k].get("role"), st))
        kinds.update({s[0] for s in st})
    if "--summary" in a:
        print(f"{len(rows)} targets; targets needing at least one step of each kind: "
              + ", ".join(f"{k} {v}" for k, v in kinds.most_common()))
        return 0
    md = ["# What would add certainty to each target (generated by target_next_steps.py; do not edit)", "",
          "Kinds: PUBLISHED (the field must supply it, or we must find it), OUR-ANALYSIS (we can do it), MODEL "
          "(simulator work), DECISION (a registration or David), PERSON (a human coder or a document only a person "
          "can obtain).", "",
          "Targets needing at least one step of each kind: " + ", ".join(f"{k} {v}" for k, v in kinds.most_common()), ""]
    for role in ("held-out", "tuned", "diagnostic"):
        md += [f"## {role}", "", "| target | kind | next step |", "|---|---|---|"]
        for k, r, st in rows:
            if r != role:
                continue
            if not st:
                md.append(f"| {k} | - | nothing outstanding the registry can see |")
            for i, (kind, what) in enumerate(st):
                md.append(f"| {k if i == 0 else ''} | {kind} | {what.replace('|', '/')} |")
        md.append("")
    OUT.write_text("\n".join(md) + "\n")
    print(f"wrote {OUT.relative_to(HERE)}: {len(rows)} targets")
    return 0


if __name__ == "__main__":
    sys.exit(main())
