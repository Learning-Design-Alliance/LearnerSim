"""
Two registry fixes of 6 Nov 2026 (claude/unspecified), found by the full-text pass (out/audit/fulltext-2026-11-06/
APPLIED.md "Registry flaw").

1. Spelling of `unspecified`. target_registry._unset() read a value as unspecified only when it was the bare word or
   began `unspecified:`, so "unspecified (reason)", "unspecified; ..." and "unspecified in what was read" counted as
   established and incomplete targets read as complete. The parser now reads any value beginning with the word as
   unspecified, and --check refuses every spelling but `unspecified` and `unspecified: <reason>` (history records under
   `superseded` and `replaced` are not checked and not rewritten). This script respells the current values the check
   found to `unspecified: <reason>`, keeping the reason's words, and records each old spelling in `mapping_locators`
   (mode respelled). Two are on the HARNESS side of a mismatch row, where the parser change would make the row
   structurally invalid ("needs field and harness"); the harness's own reliability is not computed there, which is a
   fact about the harness, so they are reworded "not computed ..." with the old text kept as `replaced`. `provisional`
   is set true on every entry missing() now finds incomplete (recomputed, never cleared here).

[sealed] SL1_err's source. Its class was `none` (a modelling assumption) while Corbett & Anderson 1995 has now been read in
   full in its technical-report version (CMU-CS-95-129). The source becomes that citation, class external-judgement
   (the registry's vocabulary for an external source that sets the direction while the band is chosen: the report
   prints no slip value), internal false; the old citation, locator and class are kept in `mapping_locators` as
   `replaced`. The held full-text grade pair on SL1_err.dir (`pending_fulltext`) is then applied as
   traces/fulltext_apply_1106.py applies an unheld pair: (target_grades.reconcile), the grades in force moved
   under `superseded` with the prior state, upgraded_from / upgrade_source on a stronger grade.

    python3 traces/registry_fix_1106b.py            dry run
    python3 traces/registry_fix_1106b.py --apply    write targets.yaml
Idempotent.
"""
from __future__ import annotations

import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import target_grades as TG  # noqa: E402
import target_registry as R  # noqa: E402

DATE = "2026-11-06"
PASS = "respelling of unspecified values, 6 Nov (traces/registry_fix_1106b.py)"
REL = f"out/audit/fulltext-{DATE}"

# key -> field path -> new value (the old value is read from the file and must start with "unspecified")
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
RESPELL = _SB.restore("model/traces/registry_fix_1106b.py:RESPELL", {
    "AT1_d": {"harness.mismatches[2].source": "unspecified: within- or between-subject d not stated (abstract)"},
    "IL1_d1": {"harness.mismatches[2].source": "unspecified: not stated in what was read"},
    "LA_diff": {"uncertainty.source_se": "unspecified: not given for the stem-equivalent subset; Table 3 gives k, d and "
                                         "the moderator p only; overall d_av CI [N, N] (Table 2)"},
    "M4_density": {"uncertainty.source_se": "unspecified: not given as an SE; the 2018 paper gives SD N of classroom "
                                            "densities over 54 classrooms (SE of the mean about N, derived)"},
    "P4_expert": {"estimand.controls": "unspecified: moderators only (type of prior knowledge assessment, educational "
                                       "status, domain)"},
    "P4_novice": {"estimand.controls": "unspecified: moderators only, as P4_expert"},
    "P7_level_ratio": {"estimand.reliability": None, "uncertainty.source_se": None,
                       "uncertainty.reference_reliability": None},
    "P8_pre_gain": {"estimand.timing_lag": None,
                    "harness.mismatches[3].source": "unspecified: mostly short learning phases (K21 N)",
                    "uncertainty.reference_reliability": None,
                    "harness.mismatches[2].harness": "not computed; uncorrected"},
    "P8_pre_post": {"uncertainty.source_se": None, "harness.mismatches[1].harness": "not computed (40 random items)"},
    "RF1_d": {"estimand.reliability": None},
    "TF_ratio": {"uncertainty.source_se": None},
    "TK_trap": {"uncertainty.source_se": None},
    "Z3_increase": {"estimand.reliability": None, "uncertainty.source_se": None},
})

SL1_SOURCE = {
    "citation": "Corbett, A. T., & Anderson, J. R. (1995). Knowledge tracing: Modeling the acquisition of procedural "
                "knowledge (Technical Report CMU-CS-95-129). School of Computer Science, Carnegie Mellon University. "
                "The technical-report version of User Modeling and User-Adapted Interaction, 4(4), 253-278.",
    "locator": "CMU-CS-95-129: p(S) defined p. 6 (Fig. 4) and p. 7 (Eq. 2); per-student slip weights p. 12 (Eq. 4); "
               "test accuracy at the mastery criterion below 1 (Table I tests 1-2 .89; Exp. 4 .88/.81), pp. 9-15 "
               "(Tables I-IV); s5 Future Directions on the slip parameter (ln slip vs test accuracy r = -.72). No slip "
               "value is printed: the direction (slip > 0 in the learned state) is the source's; the band .03-.12 is "
               "chosen by judgement around the convention",
    "read_level": "FULL",
    "class": "external-judgement",
    "internal": False,
    "derivation": "Direction from the source (students in the learned state still err; slip is a nonzero model "
                  "parameter); no slip value or bound printed in the version read, so the band .03-.12 is a judgement "
                  "width, not computed from the source.",
    "test_status": "external-judgement (PLAYBOOK §4.4): the source sets the direction only; the size clause is hazy, so "
                   "the key's band stays report-only (target_grades.key_role): printed, never counted",
}
SL1_HOLD_WHY = "source.class is none"
SL1_REASON = "full-text pass 6 Nov"
SL1_DECISION = (f"proposed, not in the decision log: the {DATE} full-text blind grades reconciled under rules "
                f"({REL}/APPLIED.md), applied once SL1_err's source class became external-judgement "
                f"(traces/registry_fix_1106b.py); supersedes the grades in force")


def _get(d, path):
    import re
    parts = re.findall(r"[^.\[\]]+|\[\d+\]", path)
    for p in parts[:-1]:
        d = d[int(p[1:-1])] if p.startswith("[") else d[p]
    last = parts[-1]
    return d, (int(last[1:-1]) if last.startswith("[") else last)


def respell(ents, log):
    for k, fields in RESPELL.items():
        e = ents[k]
        for path, new in fields.items():
            d, f = _get(e, path)
            old = d[f]
            done = any(isinstance(m, dict) and m.get("field") == path and m.get("pass") == PASS
                       for m in e.get("mapping_locators") or [])
            if done:
                continue
            if not (isinstance(old, str) and old.strip().lower().startswith(R.U)):
                raise SystemExit(f"{k}.{path}: expected an unspecified value, found {old!r}")
            if new is None:  # "unspecified (reason)" -> "unspecified: reason"
                t = old.strip()[len(R.U):].strip()
                if not (t.startswith("(") and t.endswith(")")):
                    raise SystemExit(f"{k}.{path}: not a parenthesised reason: {old!r}")
                new = f"{R.U}: {t[1:-1].strip()}"
            d[f] = new
            e.setdefault("mapping_locators", []).append(
                {"field": path, "mode": "respelled", "replaced": old, "pass": PASS,
                 "note": "same reason, canonical spelling" if new.startswith(R.U + ":")
                 else "harness side: the harness's own reliability is not computed (a harness fact, not a silence)"})
            log.append(f"{k}.{path}: {old!r} -> {new!r}")


def sl1(ents, log):
    e = ents["SL1_err"]
    s = e["source"]
    if s.get("class") != SL1_SOURCE["class"]:
        for f in ("citation", "locator", "class", "internal", "derivation", "test_status"):
            e.setdefault("mapping_locators", []).append(
                {"field": f"source.{f}", "locator": SL1_SOURCE["locator"] if f == "locator" else "CMU-CS-95-129 pp. 1-19",
                 "read_level": "FULL", "verified": "confirmed",
                 "record": f"{REL}/map-b4-verified.yaml; {REL}/grades-b4-{{A,B}}.yaml", "mode": "set",
                 "replaced": s.get(f), "pass": "SL1_err source 6 Nov (traces/registry_fix_1106b.py)"})
        s.update(SL1_SOURCE)
        log.append("SL1_err: source -> Corbett & Anderson 1995 CMU-CS-95-129, class none -> external-judgement")
    out = []
    for c in e["clauses"]:
        pf = c.get("pending_fulltext")
        if c["id"] != "dir" or not pf:
            out.append(c)
            continue
        if SL1_HOLD_WHY not in pf.get("held_because", ""):
            raise SystemExit(f"SL1_err.dir: held for another reason: {pf.get('held_because')}")
        ga, gb = pf["grades"]
        grade, how = TG.reconcile(ga["grade"], gb["grade"])
        adq = TG.band_adequacy("SL1_err", "dir", e["band"])
        sup = []
        for g in c.get("grades") or []:
            x = dict(g)
            x["superseded_by"] = f"full-text blind grades {DATE} ({pf['from']})"
            x["superseded_because"] = SL1_REASON
            sup.append(x)
        if sup:
            sup[0]["prior_state"] = {f: copy.deepcopy(c[f]) for f in
                                     ("grade", "reconciled", "status", "role", "band_adequacy", "band_adequacy_graders",
                                      "decision", "counterfactual_print") if f in c}
        rd = {ga.get("band_adequacy_read"), gb.get("band_adequacy_read")}
        n = {"id": "dir", "text": c["text"], "grade": grade, "reconciled": how, "band_adequacy": adq,
             "band_adequacy_graders": {"reading": ga["band_adequacy_read"] if len(rd) == 1 else
                                       ("admits-null" if "admits-null" in rd else ga["band_adequacy_read"]),
                                       "how": "agree" if len(rd) == 1 else "differ: the weaker"},
             "role": TG.clause_role(grade, adq), "grades": [ga, gb], "status": "in-force", "decision": SL1_DECISION}
        if grade in ("hazy", "contested"):
            n["counterfactual_print"] = True
        if grade in ("firm", "soft") and adq == "admits-null":
            raise SystemExit("SL1_err.dir: band admits the null; a band task would be needed (not expected)")
        old = c.get("grade")
        if old in TG.RANK and TG.RANK[grade] < TG.RANK[old]:
            n["upgraded_from"] = old
            n["upgrade_source"] = (f"{SL1_REASON}: the full text of the cited source, read by both blind graders "
                                   f"(A: {ga['source_locator']}; B: {gb['source_locator']}); the grade in force rested "
                                   "on the record alone (the source was not retrieved). Not a model pass. Whether a full "
                                   "reading of the same source is new evidence under PLAYBOOK §4.4 'Upgrades' is put to "
                                   "David")
        for f in ("extra_blind_grades", "pending_resolved", "declined", "upgrade_candidates"):
            if f in c:
                n[f] = c[f]
        n["superseded"] = list(c.get("superseded") or []) + sup
        n["pending_fulltext_applied"] = {"at": DATE, "held_because": pf["held_because"],
                                         "released_by": "source class none -> external-judgement "
                                                        "(traces/registry_fix_1106b.py)", "from": pf["from"]}
        out.append(n)
        log.append(f"SL1_err.dir: {old} -> {grade} ({how}), role {c.get('role')} -> {n['role']}")
    e["clauses"] = out


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    reg = R.load()
    ents = R.entries(reg)
    before = R.provisional_keys(reg)
    log = []
    respell(ents, log)
    sl1(ents, log)
    for k, e in ents.items():
        if R.missing(e) and not e.get("provisional"):
            e["provisional"] = True
            log.append(f"{k}: provisional false -> true (missing {', '.join(R.missing(e))}; role {e.get('role')})")
    after = R.provisional_keys(reg)
    print("\n".join(log))
    print(f"provisional {len(before)} -> {len(after)}")
    if "--apply" in argv:
        R.dump(reg)
        print("targets.yaml written")


if __name__ == "__main__":
    main()
