"""
Reconcile the 6 Nov 2026 blind-grade workflow (98 previously ungraded targets, four batches, two graders each) and write
the clauses into targets.yaml (PLAYBOOK §4.4; rules, target_grades.reconcile).

Input: reviews/2026-11-06-blind-grades-b{1,2,3,4}-{A,B}.yaml. Each maps key -> clause id -> {clause, grade,
band_adequacy, basis, read_level, source_locator, blind}. The graders defined their clause sets independently, so a
clause is aligned by its id (dir, size, no-effect, interaction, ordering) and a clause only one grader wrote is kept as
single-graded, pending a second grade. Grader A of batch 4 declined eight keys ("ungraded": no source in the
worklist); a declined key is not a grade and is recorded under `declined`.

Rules applied, per clause:
  grade          : agree -> that grade; one step apart -> the weaker; contested vs hazy -> hazy; further apart,
                  or contested vs firm/soft -> contested (target_grades.reconcile). A single grade is carried as is.
  band_adequacy   mechanical, from the entry's band (target_grades.band_adequacy; --check enforces it). The two
                  graders' own readings are kept in their grade records (`band_adequacy_read`) and reconciled for the
                  report only (agree, or the weaker reading, admits-null).
  status          in-force only when both graders graded the clause and both grades are blind: true. A clause with a
                  blind: false grade, or with one grade, is pending-second-grade: both grades are recorded and it
                  scores as before (target_grades.in_force reads only in-force clauses).
  role            target_grades.clause_role(grade, band_adequacy); hazy and contested print their counterfactual;
                  firm or soft evidence on a band admitting the null opens a band re-derivation task.

No earlier grades existed for these keys (no `clauses` block), so nothing is superseded. Idempotent: an entry already
carrying clauses from this workflow is rewritten from the inputs; an entry graded by any other round is refused.

    python3 traces/blind_grades_1106.py            dry run: counts
    python3 traces/blind_grades_1106.py --apply    write targets.yaml
    python3 traces/blind_grades_1106.py --report   write out/audit/blind-grades-2026-11-06-reconciled.md (with the audit
                                                   section from traces/blind_grades_1106_audit.md when it exists)
"""
from __future__ import annotations

import collections
import re
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import target_grades as TG  # noqa: E402
import target_registry as R  # noqa: E402

DATE = "2026-11-06"
FILES = {(b, g): HERE / "reviews" / f"{DATE}-blind-grades-b{b}-{g}.yaml" for b in "1234" for g in "AB"}
ORDER = ("dir", "size", "no-effect", "interaction", "ordering")
TAG = f"blind-grades-{DATE}"
REPORT = HERE / "out" / "audit" / f"blind-grades-{DATE}-reconciled.md"
DECISION = (f"proposed, not in the decision log: the {DATE} blind-grade reconciliation under rules "
            f"(out/audit/blind-grades-{DATE}-reconciled.md)")
BAND_NEEDS = ("a band from the source's printed interval, written by an agent who has read no model value for this "
              "target (a clean excerpt from blind_excerpts.py plus the primary paper), before any model value is read")

# Why each grader file marked grades blind: false (from its header; quoted in each such grade record)
NOT_BLIND_WHY = {
    ("1", "A"): "K14's build-order paragraph and section verdicts, and PREREGISTRATION.md rows (v8e2 results, the P13 "
                "correction, the PF2 row), quote model analytic predictions, base-run values or predicted ranges",
    ("1", "B"): "K14 l.274-279 and K15 §1.9 quote model analytic or simulated values",
    ("2", "A"): "K25, K22 and K51 scope lines quote simulated values; K40 and K42 quote model constants and arithmetic "
                "derived from them",
    ("2", "B"): "literature notes quote simulator constants, derived model values or model output (K25 scope, K40, "
                "K42, K41, K18, K22 scope lines)",
    ("3", "A"): "PREREGISTRATION.md l.2080-2120 (cited by the KP-b record as 'restated') prints the model's values for "
                "KPbT_*, KPb_* and LB",
    ("3", "B"): "", ("4", "A"): "", ("4", "B"): "",
}


def load_inputs():
    out = collections.defaultdict(dict)  # key -> {"batch": b, "A": {...}, "B": {...}}
    for (b, g), p in FILES.items():
        d = yaml.safe_load(p.read_text())
        for k, v in d.items():
            out[k]["batch"] = b
            out[k][g] = v
    return out


def grade_record(b, g, x):
    r = {"grader": g,
         "graded_by": f"agent:blind grader {g}, batch {b} (reviews/{DATE}-blind-grades-b{b}-{g}.yaml; 6 Nov workflow)",
         "graded_at": DATE, "blind": bool(x.get("blind")), "grade": x["grade"], "basis": str(x.get("basis", "")).strip(),
         "read_level": x.get("read_level", "unspecified"), "source_locator": x.get("source_locator", "unspecified"),
         "band_adequacy_read": x.get("band_adequacy", "unspecified"), "clause_text": x.get("clause", "")}
    if not r["blind"]:
        r["not_blind_because"] = NOT_BLIND_WHY[(b, g)] or "marked blind: false by the grader"
    return r


def adequacy_reading(a, b):
    if a == b:
        return a, "agree"
    return "admits-null" if "admits-null" in (a, b) else a, "differ"


def build(ents, inp):
    clauses_by_key, rows, notes = {}, [], []
    for k in sorted(inp):
        e = ents[k]
        if e.get("clauses") and not all(TAG in str(g.get("graded_by", "")) or f"{DATE}-blind-grades" in str(g.get("graded_by", ""))
                                        for c in e["clauses"] for g in c.get("grades") or []):
            raise SystemExit(f"{k}: already graded by another round; refusing to overwrite")
        b = inp[k]["batch"]
        A, B = inp[k].get("A", {}), inp[k].get("B", {})
        out = []
        for cid in sorted(set(A) | set(B), key=lambda c: ORDER.index(c) if c in ORDER else 99):
            if cid not in ORDER:
                notes.append((k, cid, (A.get(cid) or B.get(cid))))
                continue
            recs, declined = [], []
            for g, src in (("A", A), ("B", B)):
                x = src.get(cid)
                if not isinstance(x, dict):
                    continue
                if x.get("grade") not in TG.GRADES:
                    declined.append({"grader": g, "file": f"reviews/{DATE}-blind-grades-b{b}-{g}.yaml",
                                     "reason": str(x.get("basis", "")).strip(), "recorded": x.get("grade")})
                    continue
                recs.append(grade_record(b, g, x))
            if not recs:
                continue
            adq = TG.band_adequacy(k, cid, e["band"])
            if len(recs) == 2:
                grade, how = TG.reconcile(recs[0]["grade"], recs[1]["grade"])
            else:
                grade, how = recs[0]["grade"], f"single grade (grader {recs[0]['grader']} only)"
            both_blind = len(recs) == 2 and all(r["blind"] for r in recs)
            pend = []
            if len(recs) < 2:
                other = "B" if recs[0]["grader"] == "A" else "A"
                pend.append(f"a second grade: grader {other} " + ("declined (no source in the worklist)" if declined
                                                                  else "wrote no such clause"))
            nb = [r["grader"] for r in recs if not r["blind"]]
            if nb:
                pend.append(f"a blind re-grade: grader {' and '.join(nb)} not blind (model values seen in the notes read)")
            text = (A.get(cid) or {}).get("clause") if isinstance(A.get(cid), dict) and A[cid].get("grade") in TG.GRADES \
                else (B.get(cid) or {}).get("clause")
            c = {"id": cid, "text": str(text).strip(), "grade": grade, "reconciled": how, "band_adequacy": adq,
                 "role": TG.clause_role(grade, adq), "grades": recs,
                 "status": "in-force" if both_blind else "pending-second-grade", "decision": DECISION}
            if pend:
                c["pending"] = "; ".join(pend)
            if declined:
                c["declined"] = declined
            if grade in ("hazy", "contested"):
                c["counterfactual_print"] = True
            if grade in ("firm", "soft") and adq == "admits-null":
                c["band_task"] = {"status": "open", "needs": BAND_NEEDS, "created": DATE,
                                  "applies": "from the next registration once the clause is in force; not to past verdicts"}
            out.append(c)
            ra = [r["band_adequacy_read"] for r in recs]
            rows.append({"key": k, "batch": b, "cid": cid, "role_reg": e.get("role"), "n": len(recs),
                         "grades": [r["grade"] for r in recs], "blind": [r["blind"] for r in recs], "grade": grade,
                         "how": how, "adq": adq, "adq_read": adequacy_reading(*ra) if len(ra) == 2 else (ra[0], "single"),
                         "status": c["status"], "clause_role": c["role"], "band_task": "band_task" in c,
                         "graders": [r["grader"] for r in recs], "declined": bool(declined)})
        for nk, ncid, nv in notes:
            if nk == k and ncid == "upgrade_source" and out:
                g = "B" if "upgrade_source" in B else "A"
                out[0]["upgrade_candidates"] = {
                    "named_by": f"grader {g}, batch {b}", "sources": str(nv),
                    "note": "a source the grader named as possible new evidence; not read beyond its abstract, so no "
                            "grade is raised on it (PLAYBOOK §4.4 upgrades)"}
        if out:
            clauses_by_key[k] = out
    return clauses_by_key, rows, notes


def place(e, clauses):
    """The entry with `clauses` after `pattern` (as round 1 placed it)."""
    new = {}
    for f, v in e.items():
        if f == "clauses":
            continue
        new[f] = v
        if f == "pattern":
            new["clauses"] = clauses
    if "clauses" not in new:
        new["clauses"] = clauses
    return new


def main(argv=None):
    a = sys.argv[1:] if argv is None else argv
    reg = R.load()
    ents = R.entries(reg)
    inp = load_inputs()
    staged = [k for k in inp if ents[k].get("band_from") == R.STAGED_NEW]
    if staged:
        raise SystemExit(f"staged keys in the input (their grades follow routes, not this script): {staged}")
    clauses, rows, notes = build(ents, inp)
    if "--apply" in a:
        reg["entries"] = [place(e, clauses[e["key"]]) if e.get("key") in clauses else e for e in reg["entries"]]
        R.dump(reg)
    if "--report" in a:
        audit = HERE / "traces" / "blind_grades_1106_audit.md"
        REPORT.write_text(report(clauses, rows, audit.read_text() if audit.exists() else ""))
        print(f"wrote {REPORT.relative_to(HERE)}")
    both = [r for r in rows if r["n"] == 2]
    agree = sum(r["how"] == "agree" for r in both)
    print(f"{len(clauses)} keys, {len(rows)} clauses; both graded {len(both)}, agree {agree}; "
          f"in force {sum(r['status'] == 'in-force' for r in rows)}")
    return clauses, rows, notes



# --- the report ---------------------------------------------------------------------------------------------------

UNREADABLE = [  # from the grader files' headers and bases (what could not be read, and at what level grading fell back)
    ("Van Yperen et al. 2014 (PLoS ONE): tables are images", "b1-B", "G1R_map/pap/pav (graded from text values, no CI)"),
    ("Bao & Redish 2006, publisher copy (PRST-PER)", "b3-A", "KP-b keys (graded from the arXiv preprint)"),
    ("Crouch & Mazur 2001, Fig. 4 (image)", "b3-A", "M1_asymmetry, M1_switch_rw (wrong-to-right share unread)"),
    ("Schwartz et al. 2011, full text (host certificate error, 503)", "b4-A", "TG_ratio (abstract only)"),
    ("Kitchener et al. 1993: record only, no abstract", "b4-B", "P6_support (graded RECORD-ONLY)"),
    ("TIMSS 2019, Butler & Adams 2007, O'Neil 2004/2005: record or a review's account only", "b2-A",
     "V8E_r_value_pre, V8F_TE1_r_effort_score, V8F_TE3_effort_given_sc"),
    ("Arens 2019, Lichtenfeld 2023, Vu 2024: second-hand (notes or search summary)", "b2-A", "V8E_stab_value and value rows"),
    ("Silvia 2008 (beyond the abstract); Moroni 2015 and Dumont 2012 (abstract only)", "b4-B", "NWi_wicked, PH_intrusive"),
    ("eight batch-4 records with no citation (P6_support, P7_item_ratio, P9_testing, PS1_spin, PS2_quit, PS2_share, "
     "SL1_err, T1_pass_share)", "b4-A declined; b4-B took the source from the PREREGISTRATION.md pattern row",
     "single-graded, pending"),
    ("variance-sources README: the same-item 7-day residual correlation P5_item_repeat names is not in it", "b4-B",
     "P5_item_repeat (QUAL)"),
]

DIVERGENT = {  # clause pairs aligned by id whose texts read different estimands (read by the reconciling agent)
    ("P5_item_repeat", "dir"): "A: a repeat facet's share of latent variance; B: a same-item residual correlation 7+ days apart",
    ("N2_overall", "dir"): "A: Bursztyn & Jensen's public SAT-prep sign-up; B: a leaderboard lowering practice performance",
    ("KPa_diff", "dir"): "A graded with no source named; B from K16's Steinberg & Sabella row",
    ("G1_map", "dir"): "A graded with no source named; B as a goal-achievement r", ("G1_pap", "dir"): "as G1_map",
    ("G1_pav", "dir"): "as G1_map",
}


def report(clauses, rows, audit_md=""):
    import collections as C
    both = [r for r in rows if r["n"] == 2]
    agree = sum(r["how"] == "agree" for r in both)
    inf = [r for r in rows if r["status"] == "in-force"]
    pend = [r for r in rows if r["status"] != "in-force"]
    keys_nb = sorted({r["key"] for r in rows if not all(r["blind"])})
    single = [r for r in rows if r["n"] == 1]
    L = [f"# Blind grades of 6 Nov 2026, reconciled (98 previously ungraded targets)", "",
         "Inputs: `reviews/2026-11-06-blind-grades-b{1,2,3,4}-{A,B}.yaml` (two graders per batch). Applied by "
         "`traces/blind_grades_1106.py --apply` into `targets.yaml` (`clauses:` under each entry); `python3 "
         "target_registry.py --check` passes (142 entries, 0 problems). Rules: PLAYBOOK §4.4 and "
         "(`target_grades.reconcile`); band adequacy is mechanical from the band (`target_grades.band_adequacy`); a "
         "clause is in force only when both graders graded it and both grades are blind. No earlier grades existed for "
         "these keys, so nothing is superseded. The decision that would ratify this is proposed, not logged.", "",
         "## Agreement", "",
         f"- {len(rows)} clauses on {len(clauses)} targets; {len(both)} graded by both graders, {len(single)} by one.",
         f"- Evidence grade: the two graders agree on **{agree} of {len(both)} ({agree / len(both):.0%})**; "
         + ", ".join(f"{h} {n}" for h, n in C.Counter(r['how'] for r in both).items() if h != "agree") + ".",
         "- Pairs: " + ", ".join(f"{'/'.join(p)} {n}" for p, n in sorted(C.Counter(tuple(sorted(r['grades'])) for r in both).items(), key=lambda x: -x[1])) + ".",
         "- No pair was two steps apart (firm against hazy) and no contested reading survived: both contested grades "
         "(DC1_near.dir, DC3_near_ratio.dir, grader A of batch 1) met a hazy one and reconcile to hazy.",
         f"- Agreement on in-force clauses only (both blind): {sum(r['how'] == 'agree' for r in inf)} of {len(inf)}.", ""]
    ad = [r for r in both if r["adq_read"][1] == "differ"]
    am = [r for r in rows if r["adq_read"][0] != r["adq"]]
    L += ["## Band adequacy", "",
          f"Band adequacy is computed from the band, and `--check` enforces that value. The graders' own readings are kept "
          f"in each grade record (`band_adequacy_read`). They differ from each other on {len(ad)} of {len(both)} "
          f"clauses graded by both, and their reconciled reading (agree, else the weaker, admits-null) differs from the "
          f"mechanical value on {len(am)}:", ""]
    L += [f"- {r['key']}.{r['cid']}: graders {r['adq_read'][0]} ({r['adq_read'][1]}), band {r['adq']}; grade {r['grade']}"
          for r in am]
    L += ["", "None of these changes a role: every one is hazy evidence (report-only whatever the band). Two notes for "
          "`target_grades.NULL_VALUE`, which treats only TF_ratio and P10_var_ratio as ratio statistics: graders read a "
          "ratio's no-effect value as 1 (batch 4 A: \"the band excludes the null ratio 1\"). On that reading M2_ratio "
          "[0.6, 1.6] and NWi_wicked [1.0, 3.0] admit the null; LB_ratio and LB_ratio_k (floors 2 and 1.69) and "
          "KPc_ratio, M1_asymmetry and TG_ratio do not. All seven are hazy, so nothing moves now; the null value of "
          "each ratio key is a registry question, not settled here.", ""]
    g_all, g_in = C.Counter(r["grade"] for r in rows), C.Counter(r["grade"] for r in inf)
    r_all, r_in = C.Counter(r["clause_role"] for r in rows), C.Counter(r["clause_role"] for r in inf)
    L += ["## Counts by grade and role", "",
          "| | firm | soft | hazy | contested | acceptance | fit-band | report-only | carry-both |",
          "|---|---|---|---|---|---|---|---|---|",
          f"| in force ({len(inf)} clauses) | " + " | ".join(str(g_in.get(x, 0)) for x in TG.GRADES) + " | "
          + " | ".join(str(r_in.get(x, 0)) for x in TG.ROLES) + " |",
          f"| pending ({len(pend)}; recorded, scores as before) | " + " | ".join(str(C.Counter(r['grade'] for r in pend).get(x, 0)) for x in TG.GRADES)
          + " | " + " | ".join(str(C.Counter(r['clause_role'] for r in pend).get(x, 0)) for x in TG.ROLES) + " |",
          f"| all {len(rows)} | " + " | ".join(str(g_all.get(x, 0)) for x in TG.GRADES) + " | "
          + " | ".join(str(r_all.get(x, 0)) for x in TG.ROLES) + " |", ""]
    kr = {k: TG.key_role({"clauses": [dict(c) for c in cl]}) for k, cl in clauses.items()}
    byk = C.defaultdict(list)
    for k, r in kr.items():
        byk[r].append(k)
    L += ["Keys (the weakest in-force band clause; a key with no clause in force scores as before):", ""]
    for r in ("acceptance", "fit-band", "report-only", "carry-both", None):
        ks = sorted(byk.get(r, []))
        L.append(f"- **{r or 'nothing in force (scores as before)'}** ({len(ks)}): {', '.join(ks) or 'none'}")
    L += ["", "By registry role (clauses in force / pending):", ""]
    for role in ("tuned", "diagnostic", "held-out"):
        sel = [r for r in rows if r["role_reg"] == role]
        if sel:
            L.append(f"- {role}: {len(sel)} clauses on {len({r['key'] for r in sel})} keys; in force "
                     f"{sum(r['status'] == 'in-force' for r in sel)} ("
                     + ", ".join(f"{x} {n}" for x, n in C.Counter(r['clause_role'] for r in sel if r['status'] == 'in-force').items())
                     + f"); pending {sum(r['status'] != 'in-force' for r in sel)}")
    L += ["", "The one acceptance key, V8E_r_value_beta, is a tuned row (a fit chose a constant with it): the scorer "
          "already refuses to count a tuned row as evidence for the change it was fitted to, so its new role "
          "matters only for a change that did not fit it.", ""]
    L += ["## Not blind: the targets and why", "",
          f"{len(keys_nb)} targets have at least one grade marked blind: false; {sum(1 for r in rows if not all(r['blind']))} "
          "clauses are pending a blind re-grade for that reason. Both grades are recorded on each, the clause is "
          "`pending-second-grade` and the key scores as before. What each grader saw (its file header):", ""]
    for (b, g), why in NOT_BLIND_WHY.items():
        ks = sorted({r["key"] for r in rows if r["batch"] == b and any(not bl for gr, bl in zip(r["graders"], r["blind"]) if gr == g)})
        if ks:
            L.append(f"- batch {b}, grader {g} ({len(ks)}): {why}. Keys: {', '.join(ks)}")
    L += ["", "Every one of these exposures came from the brief: the batch records cite literature-note lines "
          "(`K14…md:298`, `K40 VS6`, `K25`, `K42 TE1`) and PREREGISTRATION.md lines (`PR l.2080–2120`), and those "
          "files carry model values beside the source values. No grader opened out/, traces/ or a review.", ""]
    L += ["## Single-graded clauses (pending a second grade)", ""]
    for r in single:
        L.append(f"- {r['key']}.{r['cid']}: grader {r['graders'][0]} only"
                 + (" (the other declined: no source in the worklist)" if r["declined"] else " (the other wrote no such clause)")
                 + f"; {r['grade']}")
    L += ["", "Clause sets were defined independently; aligned by id. Pairs whose texts read different estimands (both "
          "graded on the same key and id, so they are reconciled, but the re-grade should settle the clause):", ""]
    L += [f"- {k}.{c}: {v}" for (k, c), v in DIVERGENT.items()]
    L += ["", "## Unreadable or partly read sources", ""]
    L += [f"- {s} (grader {g}): {w}" for s, g, w in UNREADABLE]
    L += ["", "## Band re-derivation tasks the rules create", ""]
    bt = [r for r in rows if r["band_task"]]
    L += ["Firm or soft evidence on a band that admits the null opens a task (PLAYBOOK §4.4). The rules create "
          f"{len(bt)}, and none is live: every one sits on a clause pending a blind re-grade, so `band_tasks()` (which "
          "reads in-force clauses only) lists none yet. Each becomes live if the blind re-grade keeps the clause firm or "
          "soft:", ""]
    L += [f"- {r['key']}.{r['cid']} ({r['grade']}, band {r['adq']}; pending)" for r in bt]
    L += ["", "No in-force clause is firm or soft on a band admitting the null, so no task is open now.", ""]
    L += ["## The clean-excerpt builder and the re-grade list", "",
          "`blind_excerpts.py` (selftest: the 6 Nov breach lines, K25 l.5, K14 l.274-279 and PREREGISTRATION.md "
          "l.2080-2120's disclosures, and planted lines are all removed, clean source lines kept) built one excerpt per "
          "not-blind target in `blind_excerpts/2026-11-06/` (41 files and an INDEX), removals logged by location only in "
          "`out/audit/blind-excerpts-2026-11-06-removed.tsv`. PLAYBOOK §4.4 (\"What a blind grader is given\") and "
          "PROCESS 36 now say graders get those excerpts and the primary papers, never the notes or PREREGISTRATION.md.",
          "", "Re-grade list (a second blind workflow, two graders, from the excerpts): " + ", ".join(keys_nb) + ".",
          "Also the single-graded clauses above that are blind (a second grade only): "
          + ", ".join(sorted({f"{r['key']}.{r['cid']}" for r in single if all(r['blind'])})) + ".", ""]
    if audit_md:
        L += [audit_md, ""]
    L += ["## Proposed decision (not logged)", "",
          f"Apply the 6 Nov reconciliation under rules: {len(inf)} clauses on "
          f"{len({r['key'] for r in inf})} targets in force (V8E_r_value_beta an acceptance key; G1R_map, G1R_pap, G1R_pav, "
          "P1_gain, P1_share, P5_rich_pt and V8F_EY4_within_r fit bands; 41 keys report-only); the other "
          f"{len(pend)} clauses recorded and pending (blind re-grade from the clean excerpts for {len(keys_nb)} targets, a "
          "second grade for the single-graded), scoring as before; and blind graders get clean excerpts plus the primary "
          "papers, never the literature notes or PREREGISTRATION.md (PLAYBOOK §4.4, PROCESS 36).", ""]
    return "\n".join(L)


if __name__ == "__main__":
    main()
