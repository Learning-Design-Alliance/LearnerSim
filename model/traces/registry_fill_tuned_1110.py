"""
Apply the 10 Nov 2026 mapping fill for the provisional TUNED targets (reviews/2026-11-10-mapping-fill-tuned.yaml) to
targets.yaml. Source-side fields only: unreported records (with reliability widenings or an owed note), mapping fields
read from the sources, mapping_locators and mapping_record. No band, role, grade or age_status is changed; a numeric
widening applies to scoring only from a registration that adopts it (target_registry.widened_band). The provisional
flag is cleared only where target_registry.missing() is empty afterwards. Written by an agent that read no model value
for these keys. Idempotent: re-running replaces this pass's own records.

    python3 traces/registry_fill_tuned_1110.py
"""
from __future__ import annotations

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HERE))
import target_registry as R  # noqa: E402

REC = "reviews/2026-11-10-mapping-fill-tuned.yaml"
PASS = "tuned-target mapping fill, 10 Nov (traces/registry_fill_tuned_1110.py)"
WHO = "agent:tuned-evidence agent (sub-agent of an earlier session; read no model value for this key)"
WHEN = "2026-11-10T21:31:00Z"
MEASURE_ERR = ("the source estimate is on observed scores of instruments whose reliability it does not report; measurement "
               "error pulls a correlation toward 0 without changing its sign, so the size the band should hold is "
               "uncertain: a harness value read without that error can sit further from 0 than the source's")
CLASS_ACH = ("SaupeEimers2013 pp. 17-19 (one/two-semester GPA .66-.84); MCAS1999 Table 16-1 p. 99 and MCAS2016 Table "
             "3-34 p. 71 (state tests [sealed]-[sealed]) (reviews/2026-11-10-reliability-ranges.yaml, AT5_d)")
SC_CLASS = ("TIMSS 2015 Methods Appendix 15A, Students Confident in Mathematics, grade 4: Cronbach alpha .69-.89 over 53 "
            "country/benchmarking rows (England .87); PIRLS 2016 Methods Appendix 14A, Students Confident in Reading: alpha "
            ".53-.85 over 57 rows (England .82). Range = product of the two sides, .69 x .53 = .366 to .89 x .85 = .757, "
            "rounded outward")


def unrep(field, checked_in, consequence, uncertainty, widening=None):
    u = {"field": field, "checked_in": checked_in, "consequence": consequence, "uncertainty": uncertainty,
         "written_by": WHO, "recorded": WHEN, "blind": True, "pass": PASS}
    if widening is not None:
        u["widening"] = widening
    return u


def loc(field, locator, read_level="FULL", note=None):
    d = {"field": field, "locator": locator, "read_level": read_level, "verified": "confirmed", "record": REC,
         "mode": "set", "pass": PASS}
    if note:
        d["note"] = note
    return d


VY_REL = ("Van Yperen et al. 2014 full text (Europe PMC PMC3974764), body searched for reliab/attenuat/alpha/Cronbach: "
          "only 'alpha = .05' (fail-safe N); no reliability of goal or performance measures reported or corrected "
          "(confirms out/audit/fulltext-2026-11-06/map-b1-verified.yaml)")
VY_LAG = ("Van Yperen et al. 2014 pp. 3-4 (Study Objectives; Moderators), Table 7 p. 12, body searched for "
          "longitudinal/prospective/concurrent/lag/cross-sectional: no hit; coded moderators are domain, AG measure, age, "
          "sex, nationality and publication status")
VY_LAG_CONS = ("the time order and lag between goal report and performance are not coded; concurrent and prospective "
               "correlations are pooled, and a lagged association is usually weaker, so the band may hold a mostly "
               "concurrent r while the harness reads a lag of about 180 school days")


def g1r(alpha, name, lo, hi):
    w = {"kind": "reliability", "range": [lo, hi],
         "range_source": (f"CLASS-DEFAULT-CITED, both sides: goal side PALS manual (Midgley et al. 2000) Personal "
                          f"{name} Goal (Revised) alpha {alpha}; performance side {CLASS_ACH}. Range = {alpha} x [0.66, "
                          f"0.93], rounded outward ({REC})"),
         "note": ("The goal side is one instrument (PALS, also the harness's reliability source) for a source pooling "
                  "AGQ, AGQ-R, PALS, VandeWalle and others; PALS says alphas are lower for younger children, so the low "
                  "end may still overstate reliability at ages 9-10")}
    return [unrep("estimand.reliability", VY_REL, MEASURE_ERR, "medium", w),
            unrep("estimand.timing_lag", VY_LAG, VY_LAG_CONS, "medium")]


def sc_unrep(checked_in, note):
    w = {"kind": "reliability", "range": [0.36, 0.76], "range_source": f"CLASS-DEFAULT-CITED, both sides: {SC_CLASS} ({REC})",
         "note": note}
    return [unrep("estimand.reliability", checked_in, MEASURE_ERR, "medium", w)]


MOLLER_REL = ("Moller et al. 2009 pp. 1137-1141 (inclusion, coding, Meta-Analytic Procedure): no reliability of any "
              "self-concept or achievement measure is coded, reported or used for correction (out/audit/fulltext-2026-11-06/"
              "map-b1-verified.yaml)")


def carry_h1(e, src):
    u = dict(src)
    u.update({"written_by": WHO, "recorded": WHEN, "blind": True, "pass": PASS,
              "carried_from": f"{e['key']}_1101b unreported record (same source, Wood & Wood 1999, same grouping pre-test)"})
    return [u]


def main():
    reg = R.load()
    ents = R.entries(reg)
    for e in ents.values():  # idempotent
        if "unreported" in e:
            e["unreported"] = [u for u in e["unreported"] or [] if u.get("pass") != PASS]
            if not e["unreported"]:
                e.pop("unreported")
        if "mapping_locators" in e:
            e["mapping_locators"] = [m for m in e["mapping_locators"] or [] if m.get("pass") != PASS]

    add = {
        "G1R_map": g1r(".85", "Mastery", 0.56, 0.80),
        "G1R_pap": g1r(".89", "Performance-Approach", 0.58, 0.83),
        "G1R_pav": g1r(".74", "Performance-Avoid", 0.48, 0.69),
        "H1_bottom": carry_h1(ents["H1_bottom"], ents["H1_bottom_1101b"]["unreported"][0]),
        "H1_top": carry_h1(ents["H1_top"], ents["H1_top_1101b"]["unreported"][0]),
        "P2_self_concept": sc_unrep(MOLLER_REL, "Class default (grade-4 national-survey confidence scales), not Moller's "
                                    "instruments (mostly SDQ I/II/III); the low end comes from a few systems (reading: "
                                    "Saudi Arabia .53, Morocco .56, South Africa .58)."),
        "P2-SC": sc_unrep(MOLLER_REL, "As P2_self_concept; the harness reads latent beta, so the band is compared with an "
                          "unattenuated value."),
        "DV1_r_maths_verbal": sc_unrep(
            "Wan et al. 2021 preprint pp. 21-23, 69; Moller 2009 pp. 1137-1140; Moller 2020 pp. 386-389, all searched for "
            "reliab/attenuat: no scale reliability coded or used (out/audit/fulltext-2026-11-06/map-b1-verified.yaml)",
            "Class default for self-concept/confidence scales; Wan's grade bins pool five motivational constructs."),
        "BF2_ratio": [unrep(
            "estimand.reliability",
            "Fang et al. 2018 Method (none coded); Moller et al. 2009 pp. 1137-1141 (none coded or corrected) "
            "(out/audit/fulltext-2026-11-06/map-b1-verified.yaml)",
            "numerator and denominator come from different models and may be attenuated differently, so the ratio's "
            "bias from measurement error has no known sign", "medium",
            {"owed": "a reliability for each coefficient of the ratio; a ratio does not take the 1/sqrt(r) widening, so a "
                     "numeric widening needs the attenuation of both parts propagated"})],
        "S1_harvesters": [unrep(
            "estimand.reliability",
            "Alexandron et al. 2017 Sections 2.2, 3.2, Table 1; Northcutt et al. 2016 'Prevalence of CAMEO', Tables 2-3: "
            "no reliability; Alexandron gives a 90% confidence lower bound of at least 52 of the 65 certified masters on "
            "manual verification; Northcutt calls its thresholds conservative",
            "a log-detected prevalence carries detector misses (the filters are conservative, so a lower bound) and "
            "binomial error, not measurement error of a scale", "high",
            {"owed": "a detection precision and recall for the CAMEO filters against verified cases (the 90% lower bound "
                     "bounds precision only); neither that nor the binomial interval converts to a 1/sqrt(r) widening"})],
        "V8E_r_effort_pre": [
            unrep("estimand.reliability",
                  "Lei et al. 2018 Method and Data Analysis pp. 520-523, searched: no reliability coded and no correction "
                  "for attenuation (out/audit/mapping-2026-11-06/batch8-verified.yaml)", MEASURE_ERR, "medium",
                  {"kind": "reliability", "range": [0.66, 0.93],
                   "range_source": f"CLASS-DEFAULT-CITED, achievement side only: {CLASS_ACH} ({REC})",
                   "note": "The engagement side has no cited range here; the widening understates the attenuation of a "
                           "correlation between two error-laden measures."}),
            unrep("estimand.timing_lag",
                  "Lei et al. 2018 p. 522 (Data Analysis): where a study reported correlations at several time periods, "
                  "one effect size, their average, was kept; no lag coded or moderated",
                  "concurrent and lagged correlations are averaged within and pooled across studies; the band may hold a "
                  "mostly concurrent r while the harness reads a same-day pairing at the start of year 2", "medium")],
    }
    for k, us in add.items():
        e = ents[k]
        e.setdefault("unreported", [])
        e["unreported"] = [u for u in e["unreported"] if u.get("pass") != PASS] + us
        for u in us:
            e.setdefault("mapping_locators", []).append(loc(u["field"], u["checked_in"][:240], note="carried by an unreported record"))

    # V8E2_r_sc_pre: TIMSS component read
    e = ents["V8E2_r_sc_pre"]
    m = e["harness"]["mismatches"][3]
    m["source"] = ("TIMSS component now read: Pearson r of the Students Confident in Mathematics scale with mathematics "
                   "achievement, fourth grade, observed scale scores. TIMSS 2015: international median .41, England .32 "
                   "(Methods Exhibit 15.9); scale alpha .69-.89 across countries, England .87 (Appendix 15A). TIMSS 2011: "
                   "international median .36, England .28 (Exhibit 6); alpha England .83 (Exhibit 5). Same occasion, "
                   "observed; Putwain's r is latent and lagged")
    m["source_locator"] = "TIMSS 2015 Methods Exhibit 15.9 and Appendix 15A; TIMSS 2011 G4 SCM scale document Exhibits 5-6"
    m["handling_note"] = "read 10 Nov: the TIMSS r is observed and same-occasion (no lag), unlike Putwain's latent lagged r"
    e["mapping_locators"].append(loc("harness.mismatches[3].source", m["source_locator"]))

    # V8E_r_effort_pre: mismatch[1] source
    e = ents["V8E_r_effort_pre"]
    e["harness"]["mismatches"][1]["source"] = ("not reported in source: no reliability coded and no correction for "
                                               "attenuation (Lei et al. 2018 Method, searched)")
    e["mapping_locators"].append(loc("harness.mismatches[1].source", "Lei et al. 2018 pp. 520-523; batch8-verified.yaml"))

    # V8E_C2_class_support: Lazarides 2019 read in full
    e = ents["V8E_C2_class_support"]
    s, es, h = e["source"], e["estimand"], e["harness"]
    s["locator"] = ("Lazarides, Gaspard & Dicke (2019) Learning and Instruction 60, 126-137, doi 10.1016/j.learninstruc.2018."
                    "01.012, Table 5 (Model 3, Between): Teacher Support G5 -> Change in Interest beta .46, SE .15, p .01 "
                    "(3.2 text: p = .003); band = .46 +/- 1.96 x .15. Appendix B (Model 3a, plus school type and class "
                    "achievement): Teacher Support G5 .31 (.14), p .03 in the interest block (column not legible in the "
                    "text layer)")
    s["read_level"] = "FULL"
    s["read_level_note"] = ("FULL from the authors' manuscript (uni-potsdam.de, Lazarides__Gaspard_Dicke_2018_Lehrermotivation_"
                            "Dynamics_of_classroom_motivation.pdf), read 10 Nov; supersedes 'closed access, ABSTRACT'")
    es["unit"] = ("standardised coefficient (beta) at the classroom level: class-mean perceived teacher support at the start "
                  "of Grade 5 on the latent change in class-level maths interest from the start of Grade 5 to the start of "
                  "Grade 6; 47 classes, 42 teachers, 1,000 students")
    es["reliability"] = ("interest 3 items, alpha .66 (G5) and .74 (G6); teacher support 7 items, alpha .89 (G5) and .91 "
                         "(G6); class-mean reliability ICC2 interest initial .64, change .71, support initial .85, change "
                         ".78 (2.2.1, 2.2.2, Table 1)")
    es["controls"] = ("Model 3: the change in interest is regressed jointly on class-level interest G5 (-.34, SE .17) and "
                      "teacher-reported enthusiasm G5 (.26, SE .19); the reverse path (interest G5 -> change in support) is "
                      "estimated; student level carries stability paths only. Appendix B adds school type and class-mean "
                      "achievement")
    es["estimator"] = ("two-level latent change model (latent-manifest; class-level indicators are manifest aggregations of "
                       "student items), strong measurement invariance across time and levels, Mplus 7.0, FIML (21-24% "
                       "missing), robust ML (Yuan-Bentler scaled chi-square); Model 3 chi2 764.39, df 414, CFI .94, RMSEA .03")
    es["observed_or_latent"] = ("latent: latent change scores of latent class-level constructs from item indicators; the "
                                "latent-manifest approach does not correct class means for sampling error (2.3)")
    h["mismatches"][3]["source"] = ("now read (Table 5, Model 3): beta .46 (SE .15) for class-mean support G5 on the latent "
                                    "class-level change in interest, controlling class-level interest G5 and teacher "
                                    "enthusiasm, in a two-level latent change model with item indicators (alpha .66-.91; "
                                    "ICC2 .64-.85)")
    h["mismatches"][3]["source_locator"] = "Lazarides 2019 Table 5; 2.2; Table 1"
    h["mismatches"][3]["handling_note"] = "read 10 Nov from the authors' manuscript"
    h["mismatches"] = [x for x in h["mismatches"] if x.get("added_by") != PASS]
    h["mismatches"].append({"added_by": PASS, "field": "controls", "harness": "class-mean day-0 value only (no enthusiasm)",
                            "source": "class-level interest G5 and teacher-reported enthusiasm G5 (Table 5, Model 3)",
                            "handling": "declared", "source_locator": "Table 5", "verified": "confirmed"})
    h["mismatches"].append({"added_by": PASS, "field": "observed_or_latent", "harness": "true latent value, no readout error",
                            "source": "latent change score from item indicators; class means not corrected for sampling error",
                            "handling": "declared", "source_locator": "2.3", "verified": "confirmed"})
    e["uncertainty"]["source_se"] = "beta .46, SE .15 (Table 5); 47 classes"
    for f, l in (("source.locator", "Table 5; 3.2; Appendix B"), ("source.read_level", "authors' manuscript, uni-potsdam.de"),
                 ("estimand.unit", "Table 5 title; 2.1; Table 1"), ("estimand.reliability", "2.2.1, 2.2.2, Table 1"),
                 ("estimand.controls", "Table 5; 2.3; Appendix B"), ("estimand.estimator", "2.3; 3.2; Appendix A"),
                 ("estimand.observed_or_latent", "2.3"), ("harness.mismatches[3].source", "Table 5; 2.2; Table 1")):
        e["mapping_locators"].append(loc(f, f"Lazarides et al. 2019 (authors' manuscript): {l}"))
    e["age_note_flag"] = ("mean age 11.14 (SD .57) at Time 1 (2.1): the sample mean lies above 11, outside the age-match "
                          "rule's ON window (ages 8-11); age_status not changed by this pass")

    for k in ("G1R_map", "G1R_pap", "G1R_pav", "H1_bottom", "H1_top", "P2_self_concept", "P2-SC", "DV1_r_maths_verbal",
              "BF2_ratio", "S1_harvesters", "V8E2_r_sc_pre", "V8E4_PF2_value_direct", "V8E_C2_class_support",
              "V8E_r_effort_pre"):
        e = ents[k]
        prev = e.get("mapping_record")
        tag = f"{REC} ({PASS})"
        if not prev:
            e["mapping_record"] = tag
        elif REC not in str(prev):
            e["mapping_record"] = f"{prev}; {tag}"
        miss = R.missing(e)
        for u in e.get("unreported") or []:
            if u.get("pass") == PASS:
                st = R.unreported_status(e, u)
                assert st == "declared", (k, u["field"], st)
        if not miss:
            e["provisional"] = False
        print(f"{k:24s} missing: {miss or 'none'}  provisional: {e.get('provisional')}")
    R.dump(reg)


if __name__ == "__main__":
    main()
