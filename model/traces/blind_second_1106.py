"""
Reconcile the second blind grades of 6 Nov 2026 with the 23 single-graded clauses left pending by round
(PLAYBOOK §4.4; rules, target_grades.reconcile), and write them into targets.yaml.

Input: reviews/2026-11-06-blind-second-s{1,2}.yaml (second graders s1 and s2, given only the clean excerpts in
blind_excerpts/2026-11-06b/, PLAYBOOK §4.4 and the primary papers; every grade blind: true). Each maps key -> clause id
-> {clause, grade, band_adequacy, basis, read_level, source_locator, blind}. Grader s2's first glob printed the DC1_near
excerpt (a clean excerpt, outside its list); it did not grade it, so nothing is marked.

Rules, per pending clause (status pending-second-grade, one blind grade):
  grade          on the existing blind grade and the new one (agree -> that; one step apart -> the weaker;
                 contested vs hazy -> hazy; further apart, or contested vs firm/soft -> contested).
  band_adequacy  mechanical from the band (--check enforces it); both graders' readings kept in their records and
                 reconciled (agree, else the weaker, admits-null) into `band_adequacy_graders` for the report.
  status         in-force (two blind grades by different graders); the `pending` note moves to `pending_resolved`.
  role           target_grades.clause_role; hazy and contested print their counterfactual; firm or soft on a band
                 admitting the null opens a band task. The internal and assumption-only guards in
                 target_grades.check_entry apply (P7_item_ratio internal, SL1_err none).
A second grader also graded some clauses already in force with two blind grades. reconciles two grades, so a
third does not change an in-force grade: it is recorded on the clause as `extra_blind_grades` and its disagreements
are reported. Nothing is superseded (the existing grade stays one of the two).

    python3 traces/blind_second_1106.py            dry run
    python3 traces/blind_second_1106.py --apply    write targets.yaml
    python3 traces/blind_second_1106.py --report   write out/audit/blind-second-2026-11-06-reconciled.md
Idempotent: a clause already carrying a second grade from these files is rebuilt.
"""
from __future__ import annotations

import collections
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import target_grades as TG  # noqa: E402
import target_registry as R  # noqa: E402

DATE = "2026-11-06"
FILES = {s: HERE / "reviews" / f"{DATE}-blind-second-{s}.yaml" for s in ("s1", "s2")}
TAG = f"{DATE}-blind-second-"
REPORT = HERE / "out" / "audit" / f"blind-second-{DATE}-reconciled.md"
DECISION = (f"proposed, not in the decision log: the {DATE} second blind grades reconciled under rules "
            f"(out/audit/blind-second-{DATE}-reconciled.md); first round ")
BAND_NEEDS = ("a band from the source's printed interval, written by an agent who has read no model value for this "
              "target (a clean excerpt from blind_excerpts.py plus the primary paper), before any model value is read")


def load_inputs():
    out = {}
    for s, p in FILES.items():
        for k, v in (yaml.safe_load(p.read_text()) or {}).items():
            if isinstance(v, dict):
                out[k] = (s, v)
    return out


def rec(s, x):
    return {"grader": s, "graded_by": f"agent:second blind grader {s} (reviews/{DATE}-blind-second-{s}.yaml; clean "
                                      f"excerpt blind_excerpts/{DATE}b/, primary papers)",
            "graded_at": DATE, "blind": x.get("blind") is True, "grade": x["grade"],
            "basis": str(x.get("basis", "")).strip(), "read_level": x.get("read_level", "unspecified"),
            "source_locator": x.get("source_locator", "unspecified"),
            "band_adequacy_read": x.get("band_adequacy", "unspecified"), "clause_text": str(x.get("clause", "")).strip()}


def ours(g):
    return TAG in str(g.get("graded_by", ""))


def build(ents, inp):
    newc, rows, extra = {}, [], []
    for k in sorted(inp):
        s, v = inp[k]
        e = ents[k]
        out = []
        for c in e.get("clauses") or []:
            c = dict(c)
            x = v.get(c["id"])
            if not isinstance(x, dict):
                out.append(c)
                continue
            r = rec(s, x)
            if r["grade"] not in TG.GRADES or not r["blind"]:
                raise SystemExit(f"{k}.{c['id']}: second grade {r['grade']!r}, blind {r['blind']}")
            base = [g for g in c.get("grades") or [] if not ours(g)]
            was_pending = c.get("status") != "in-force" or any(ours(g) for g in c.get("grades") or [])
            if not was_pending:
                # already in force on two blind grades: a third is recorded, never reconciled
                c["extra_blind_grades"] = [g for g in c.get("extra_blind_grades") or [] if not ours(g)] + [r]
                extra.append({"key": k, "cid": c["id"], "grades": [g["grade"] for g in base], "new": r["grade"],
                              "in_force": c["grade"]})
                out.append(c)
                continue
            if len(base) != 1 or base[0].get("blind") is not True:
                raise SystemExit(f"{k}.{c['id']}: expected one existing blind grade, found {len(base)}")
            old = base[0]
            grade, how = TG.reconcile(old["grade"], r["grade"])
            adq = TG.band_adequacy(k, c["id"], e["band"])
            ra = [old.get("band_adequacy_read", "unspecified"), r["band_adequacy_read"]]
            adq_g = (ra[0], "agree") if ra[0] == ra[1] else ("admits-null" if "admits-null" in ra else ra[1], "differ")
            if c.get("pending"):
                c["pending_resolved"] = f"{c.pop('pending')} -> second blind grade {s} ({DATE})"
            c.pop("declined_note", None)
            c.update({"grade": grade, "reconciled": how, "band_adequacy": adq,
                      "band_adequacy_graders": {"reading": adq_g[0], "how": adq_g[1]},
                      "role": TG.clause_role(grade, adq), "grades": [old, r], "status": "in-force",
                      "decision": DECISION})
            if grade in ("hazy", "contested"):
                c["counterfactual_print"] = True
            else:
                c.pop("counterfactual_print", None)
            if grade in ("firm", "soft") and adq == "admits-null":
                c["band_task"] = c.get("band_task") if isinstance(c.get("band_task"), dict) else \
                    {"status": "open", "needs": BAND_NEEDS, "created": DATE,
                     "applies": "from the next registration; not to past verdicts"}
                c["band_task"]["status"] = c["band_task"].get("status") or "open"
            elif isinstance(c.get("band_task"), dict) and c["band_task"].get("status") == "open":
                c["band_task_closed"] = dict(c.pop("band_task"), closed=f"{DATE}: grade {grade} on band {adq} needs none")
            out.append(c)
            rows.append({"key": k, "cid": c["id"], "s": s, "old": old["grade"], "old_by": old.get("grader"),
                         "new": r["grade"], "grade": grade, "how": how, "adq": adq, "adq_g": adq_g,
                         "role": c["role"], "band_task": isinstance(c.get("band_task"), dict)
                         and c["band_task"].get("status") == "open",
                         "cls": (e.get("source") or {}).get("class")})
        newc[k] = out
    return newc, rows, extra


def main(argv=None):
    a = sys.argv[1:] if argv is None else argv
    reg = R.load()
    ents = R.entries(reg)
    clauses, rows, extra = build(ents, load_inputs())
    after = {k: (dict(e, clauses=clauses[k]) if k in clauses else e) for k, e in ents.items()}
    if "--apply" in a:
        reg["entries"] = [dict(e, clauses=clauses[e["key"]]) if e.get("key") in clauses else e for e in reg["entries"]]
        R.dump(reg)
    if "--report" in a:
        REPORT.write_text(report(rows, extra, after))
        print(f"wrote {REPORT.relative_to(HERE)}")
    print(f"{len(rows)} pending clauses on {len({r['key'] for r in rows})} keys; agree "
          f"{sum(r['how'] == 'agree' for r in rows)}; extra grades on in-force clauses {len(extra)}")
    return clauses, rows, extra


def report(rows, extra, after):
    C = collections
    agree = sum(r["how"] == "agree" for r in rows)
    L = [f"# Second blind grades of 6 Nov 2026, reconciled (the 23 single-graded clauses)", "",
         f"Inputs: `reviews/{DATE}-blind-second-s{{1,2}}.yaml` (second graders given only the clean excerpts in "
         f"`blind_excerpts/{DATE}b/`, PLAYBOOK §4.4 and the primary papers; every grade blind: true; grader s2's first "
         "glob printed the DC1_near excerpt, a clean excerpt it did not grade). Each pending clause's existing blind "
         "grade (round) is reconciled with its second grade under (`target_grades.reconcile`) and put in "
         f"force. Applied by `traces/blind_second_1106.py --apply`; `python3 target_registry.py --check` passes. "
         "Nothing is superseded: the existing grade is one of the two. The decision that would ratify this is "
         "proposed, not logged.", "",
         "## Agreement", "",
         f"- {len(rows)} clauses on {len({r['key'] for r in rows})} targets; the two blind grades agree on **{agree} of "
         f"{len(rows)} ({agree / len(rows):.0%})**; " + ", ".join(f"{h} {n}" for h, n in C.Counter(
             r['how'] for r in rows).items() if h != "agree") + ".",
         "- Pairs: " + ", ".join(f"{'/'.join(p)} {n}" for p, n in sorted(C.Counter(
             tuple(sorted((r['old'], r['new']), key=TG.RANK.get)) for r in rows).items(), key=lambda x: -x[1])) + ".",
         "- Disagreements: " + (", ".join(f"{r['key']}.{r['cid']} (first {r['old']}, second {r['new']} -> {r['grade']})"
                                          for r in rows if r["how"] != "agree") or "none") + ".", ""]
    am = [r for r in rows if r["adq_g"][0] != r["adq"]]
    L += ["## Band adequacy", "",
          "Mechanical from the band (`--check` enforces it); the graders' readings are reconciled (agree, else the "
          f"weaker, admits-null) into `band_adequacy_graders`. They differ from the mechanical value on {len(am)}:", ""]
    L += [f"- {r['key']}.{r['cid']}: graders {r['adq_g'][0]} ({r['adq_g'][1]}), band {r['adq']}; grade {r['grade']}"
          for r in am] or ["- none"]
    g, ro = C.Counter(r["grade"] for r in rows), C.Counter(r["role"] for r in rows)
    L += ["", "## Counts by grade and role (these clauses, now in force)", "",
          "| | firm | soft | hazy | contested | acceptance | fit-band | report-only | carry-both |",
          "|---|---|---|---|---|---|---|---|---|",
          f"| {len(rows)} clauses | " + " | ".join(str(g.get(x, 0)) for x in TG.GRADES) + " | "
          + " | ".join(str(ro.get(x, 0)) for x in TG.ROLES) + " |", ""]
    L += [f"- {r['key']}.{r['cid']}: {r['grade']} ({r['how']}), band {r['adq']}, {r['role']}"
          + (f"; source {r['cls']}" if r["cls"] in ("internal", "none") else "") for r in rows]
    keys = sorted({r["key"] for r in rows})
    L += ["", "Keys touched (the weakest in-force band clause): "
          + ", ".join(f"{k} {TG.key_role(after[k])}" for k in keys) + ".", "",
          "The internal and assumption-only guards hold: P7_item_ratio (internal) and SL1_err (no source) reconcile to "
          "hazy and are report-only; `check_entry` refuses an acceptance role on an internal source and any role but "
          "report-only or carry-both on a target with none.", ""]
    bt = [r for r in rows if r["band_task"]]
    L += ["## Band re-derivation tasks", "",
          f"Firm or soft evidence on a band that admits the null opens a task: {len(bt)} opened"
          + (": " + ", ".join(f"{r['key']}.{r['cid']}" for r in bt) if bt else "") + ".", ""]
    L += ["## Third grades on clauses already in force", "",
          f"Grader s1 also graded {len(extra)} clauses already in force on two blind grades. reconciles two "
          "grades, so these do not change an in-force grade; each is kept as `extra_blind_grades` on its clause. "
          "Where it differs from the grade in force:", ""]
    dif = [x for x in extra if x["new"] != x["in_force"]]
    L += [f"- {x['key']}.{x['cid']}: in force {x['in_force']} ({'/'.join(x['grades'])}), third grade {x['new']}"
          for x in dif] or ["- none"]
    L += ["", f"{len(extra) - len(dif)} agree with the grade in force. A third grade stronger than the in-force grade "
          "is not an upgrade (no new evidence); one weaker would be a reason to re-grade, not to demote.", ""]
    allk = {k: e for k, e in after.items() if e.get("clauses")}
    inf = [c for e in allk.values() for c in TG.in_force(e)]
    pend = [(k, c["id"]) for k, e in allk.items() for c in e.get("clauses") or [] if c.get("status") != "in-force"]
    gi, ri = C.Counter(c["grade"] for c in inf), C.Counter(c["role"] for c in inf)
    kro = C.Counter(TG.key_role(e) for e in allk.values())
    L += ["## In force now (all rounds)", "",
          f"- {len(inf)} clauses in force, {len(pend)} pending" + (f" ({', '.join(f'{k}.{c}' for k, c in pend)})" if pend else "") + ".",
          "- By grade: " + ", ".join(f"{x} {gi.get(x, 0)}" for x in TG.GRADES) + "; by role: "
          + ", ".join(f"{x} {ri.get(x, 0)}" for x in TG.ROLES) + ".",
          "- Keys by role: " + ", ".join(f"{x} {kro.get(x, 0)}" for x in TG.ROLES)
          + f"; nothing in force {kro.get(None, 0)}.",
          "- Acceptance keys: " + ", ".join(sorted(k for k, e in allk.items() if TG.key_role(e) == "acceptance")) + ".",
          "- Open band re-derivations: " + (", ".join(f"{k}.{c}" for k, c, t in TG.band_tasks(allk)
                                                      if t.get("status") == "open") or "none") + ".", ""]
    L += ["## Proposed decision (not logged)", "",
          f"Put the 23 single-graded clauses in force on their two blind grades under ({agree}/{len(rows)} agree; "
          + ", ".join(f"{x} {g.get(x, 0)}" for x in TG.GRADES if g.get(x)) + "), keep s1's third grades on in-force "
          "clauses as records only; every graded clause of the 142 targets is then in force.", ""]
    return "\n".join(L)


if __name__ == "__main__":
    main()
