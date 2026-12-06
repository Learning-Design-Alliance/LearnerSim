"""
The current targets: one source of truth for every tool that scores the model against patterns, the
pattern verdicts in patterns.py included.

`patterns.BANDS` holds the bands as first registered (with P13's correction). Corrections and doubts were
recorded in PREREGISTRATION.md and status.py, while history.py, sensitivity.py and the verdicts read BANDS,
so history matching rounds 1-2 chased C4's retracted statistic and patterns in doubt.
- `current()`: the band for every statistic, corrections applied (verdicts use it, including for patterns
  in doubt, which are reported but not counted).
- `bands()`: live targets only (history matching and sensitivity use it).

A correction is made here, with its disclosure in PREREGISTRATION.md under the correction rule.
"""
from __future__ import annotations

import patterns as P

SETTLED_AS_CALIBRATION = {"P2": "self-concept half is a calibration target (v7t2 review); achievement half fails (.83 vs .55–.80)"}
# M2 is not scored (the blind band review of four targets (reviews/2026-11-25-blind-band-review-four.md), section 4): no source counts answer-level switches in one discussion
# (Tudge 1992's dyad-level ratio 2.3, CI about .5-14); M2_ratio stays a diagnostic. patterns.BANDS keeps its old [0.6, 1.6]
# only as the reference its report prints; it decides nothing.
TARGET_IN_DOUBT = {"M1": "asymmetry band (K6)", "M2": "mis-specified against Tudge (K6)",
                   "EE2": "harness included everyday items", "SP1": "grain mismatch (facts harness instead)",
                   "LD": "grain mismatch", "LE": "grain mismatch", "P6": "plumbing check", "P9": "plumbing check",
                   "M3": "band from adults' numeric networks (Becker 2017); v7x review M2",
                   "C4m": "old statistic; C4 is judged by C4S_* (Eedi's S, LOO thirds, spanned bands): base passes 1/5 on 14-18 (C4 bottom third, C5)"}
P13 = (0.05, 0.35)  # corrected after review K15

# Bands corrected after review (target corrections, 2026-10-31): P8a from MAP Growth 2024-25 Table 7.10 (K16 3).
CORRECTED = {"P8_pre_post": (0.85, 0.89),
             # relative G, Spearman-Brown on Hass, Rivera & Silvia 2018's single-rater reliability (.746 / .601 -> 1.36 / 2.66
             # raters for G .80; K54) and Silvia et al. 2008's "2-3 raters" (blind target review 2026-11-04)
             "NWi_wicked": (1.0, 3.0),
             # Baker et al. 2004's own 95% interval for the partial r (n 70; blind target review 2026-11-04)
             "G2_partial": (-0.55, -0.09),
             # 0.9 x Conway's 1.88: H .71, FA .26 recovered from d' 1.20, (H - FA)/(1 - FA) / recall .323 (LB restatement)
             "LB_ratio_k": (1.69, float("inf")),
             # Breuer 2023 Table 3, stem-equivalent items d_av .52 (blind target review, 2026-11-01)
             "LA_diff": (0.27, 0.77),
             # span the Eedi M4 holdout / in-sample bracket (c4 bands review, 2026-11-01), all ages: bottom (0.15, 0.41), top
             # (0.45, 0.77), gap >= .15.
             # D0044: on-age (ages 8.0-11.99) bands computed by the programme from the Eedi NeurIPS 2020 Education Challenge
             # data (Wang et al., 2020, https://doi.org/10.48550/arXiv.2007.12061; CC BY-NC-ND 4.0, not redistributed: only
             # these aggregates are published, under this repository's CC BY 4.0), bracketing the holdout and in-sample
             # estimators; the gap is now an interval (reviews/2026-12-04-band-review-existing-rows.md)
             "C4S_bottom": (0.23, 0.44), "C4S_top": (0.60, 0.78), "C4S_gap": (0.26, 0.44),
             # sign check only (blind target review 2026-11-03, reviews/2026-11-04-at4-blind-target-review.md): the .05-.20
             # band is unsourced for an independent mindset trait run one year; David (3 Nov, option b) applies it from the
             # next registration only; v8f r5's verdict stands under the band it registered (score_v8f_r5.py pins it)
             "AT4_r": (0.0, float("inf")),
             # (David, 19 Nov 2026; row 230 (b) with (c)): re-sourced to Taylor & Rohrer 2010 (d 1.21, the design the
             # harness runs), 1.21 -+ sqrt(.44404^2 + .25^2 + .23) (SE of d, row 230's widening, Brunmair & Richter's maths
             # tau^2), [0.5102, 1.9098]; was Rohrer et al. 2015's [0.2, 0.7] (diag/_flags.py)
             "IL1_d1": (0.51, 1.91),
             # the blind band review of four targets (reviews/2026-11-25-blind-band-review-four.md), applied before the final calibration: P2_self_concept is the on-age latent maths-German competence r
             # (Lohbeck 2019 .45, Table 2 p. 142; Weidinger et al. 2019 .39-.46, Table 2; Schneider & Sparfeldt 2020 .26,
             # Table 2; random-effects mean .395, 95% prediction interval [.16, .59]), was Moller et al. 2009's pooled .10
             # over all ages (the review, section 1); NWa_r is Kim 2005's elementary mean .086 (Table 8) and Gerwig et al.
             # 2021's age-adjusted .10-.28 (Tables 3-5, section 4.3.11), was an overall-age band (section 3)
             "P2_self_concept": (0.15, 0.60), "P2-SC": (0.15, 0.60), "NWa_r": (0.00, 0.28),
             # D0030 (the maintainer's decision of 25 Nov 2026): MAP Growth 2024-25 fall-spring .85-.89 (Table 7.10) over
             # marginal reliability .95-.98 (Table 7.7), the envelope [.85 / .98, .89 / .95]; the observed-scale band above
             # (P8_pre_post) stays reported beside. A blind re-derivation pairing each grade's r with its own two
             # reliabilities gives [.872, .922] (reviews/2026-11-05-blind-band-P8.yaml), inside this envelope
             "P8_pre_post_dis": (0.85 / 0.98, 0.89 / 0.95),
             # D0044: on-age bands from a band review written from the sources by reviewers who saw no simulated value
             # (reviews/2026-12-04-band-review-existing-rows.md, each row's source and derivation there)
             "AT2_r": (0.30, 0.65),  # Marsh, Cairns, Relich, Barnes & Debus 1984, Table 4 (fifth graders, r .45); was Goetz 2007's ceiling
             "G2_heavy": (0.01, 0.20),  # Baker et al. 2004's learner shares scaled by Ocumpaugh et al. 2013's elementary rate
             # H1 levels: Newman & Schwager 1995 (grade 3) and Wood & Wood 1999 order bottom and top the opposite ways
             "H1_bottom": (0.03, 0.45), "H1_top": (0.03, 0.45),
             # Steinle & Stacey 2003, Fig. 3 (grades 4-6) and Falkner, Levi & Carpenter 1999, Table 1 (grades 3-5)
             "KPb_before": (0.60, 0.95), "KPbT_weak_e": (0.40, 0.70), "KPb_weak_e": (0.40, 0.70), "KPbT_weak_n": (0.30, 0.55),
             "KPc_l1": (0.55, 0.85), "KPc_ratio": (1.3, 5.0),
             # magnitude, not sign: the share of wrong learners who take a right answer offered without reasons, at most the
             # .40-.74 of errors children correct after labelled feedback (Metcalfe & Finn 2012); the sign band could not fail
             "M3_right_hub": (-0.75, -0.05),
             # partial r with prior achievement controlled (Moroni et al. 2015, Tables 1-2, grade 5); were sign bands.
             # D0067 (reviews/2026-12-06-band-review-prediction-intervals.md): centred on the partial r with the reading
             # test (Table 1), the code's outcome, and widened to a prediction interval (Table 2's SE, field tau^2 .01)
             "PH_intrusive": (-0.47, -0.09), "PH_supportive": (0.05, 0.43),
             # D0067: prediction intervals for "a study like these" (Higgins, Thompson & Spiegelhalter 2009), centred on
             # the printed estimate. G1: Van Yperen, Blaga & Postmes 2014, Tables 3-5 education rows, tau^2 by
             # DerSimonian-Laird from Appendix S3's education rows; G1_* share G1R_*'s source and band
             "G1R_map": (-0.06, 0.31), "G1R_pap": (-0.11, 0.30), "G1R_pav": (-0.29, 0.02),
             "G1_pap": (-0.11, 0.30), "G1_pav": (-0.29, 0.02),
             # LD: Smith & Karpicke 2014, Table 10 (SA - MC d); LD_low pools Exps 1-3 (-.10), LD_high is Exp 4 (.40) and
             # report-only below; one paper, so the field tau^2 for d (.04) is added
             "LD_low": (-0.64, 0.44), "LD_high": (-0.21, 1.01),
             # P2: Moller et al. 2009, Table 6 tests row (the code correlates two tests), E .95, PV .02 (the printed
             # between-study variance), k 40 (Table 1); was centred on all measures
             "P2_achievement": (0.58, 0.85),
             # two-sided: Ashman, Kalyuga & Sweller 2020 (Year 5) .70 problem-solving first against instruction first;
             # DeCaro & Rittle-Johnson 2012 (grades 2-4) no difference; was one-sided >= 1.8 (grade 8)
             "TG_ratio": (0.50, 2.60),
             # D0061: the D0044 review's band, held back there (reviews/2026-12-04-band-review-existing-rows.md): Lamborn,
             # Fischer & Pipp 1994, Table 2 and Fig. 1, p. 502, ages 9-12, d_av of the same learners with high against
             # low support; applied with the fast tier on the shipped base (reviews/2026-12-04-band-review-fast-tier-r5-on.md)
             "P6_support": (0.45, 1.50),
             # D0045 (band review reviews/2026-12-04-band-review-further-rows.md): on-context bands for rows in doubt.
             # KPa_diff: mean over the four concepts Steinberg & Sabella 1997 compare item to item (+.09), not the largest pair
             "KPa_diff": (-0.20, 0.34),
             # PS2: aggregates of the ASSISTments 2015 skill-builder data (124,936 student-skill pairs, 19,917 learners;
             # Heffernan & Heffernan 2014), computed by ps_shares.py: the 95% interval and the point / 1.5 to point x 1.5
             "PS2_quit": (0.058, 0.14), "PS2_share": (0.063, 0.15),
             # M1 and M3 on their own context only (Levin & Druyan 1993, Table 4, p. 1580), never a union across contexts
             "M1_switch_rw": (0.05, 0.17), "M3_pairs": (-0.16, 0.17),
             # D0045 new targets. G2_share_time: gaming as a share of time (Ocumpaugh et al. 2013, Table 1; Baker et al. 2004)
             "G2_share_time": (0.002, 0.071),
             # SM_slope: TIMSS 2019 Methods ch. 10, Exhibit 10.7 (p. 10.15) and Appendix 10D, per 10 items of position
             "SM_slope": (-0.025, -0.001),
             # M1_prevail_ratio: mixed pairs settling right over settling wrong, on misconception items (Levin & Druyan 1993, Table 4)
             "M1_prevail_ratio": (0.5, 1.5),
             # D0031: gaming read as Baker et al. 2004 sampled it (8 windows a learner): the Wilson 95% interval on the
             # source's 8 of 70 students gaming more than 10% of the time (p. 387)
             "G2_heavy_ts": (0.059061289466376454, 0.20964221582154374)}
# Single statistics in doubt while the rest of their pattern stands.
STAT_IN_DOUBT = {  # blind target review 2026-11-04 (reviews/2026-11-04-target-review-P7-RG1-G2-AT2.md), prospective:
                 "P7_item_ratio": "one corpus, depends on the reference bin (H1 derives .15-.28), logit-to-accuracy conversion; report-only (blind review 2026-11-04)",
                 "G2_heavy": "about 8 observations a student in the source, so 'over 10%' is one or two sightings; report-only (blind review 2026-11-04)",
                 "T1_pass_share": "built in by response-time constants (target-corrections review); T1 counts its dip",
                 "M4_downhill": "no source reports the share (K16 1)",
                 "SL1_err": "band rests on a BKT parameter bound and the model's own SLIP, no measurement (blind target review, 2026-11-01)",
                 "M4_reciprocity": "counts any help as a tie; the source asked for nominations (M4N_*, count rule), whose reciprocity the candidate set implies (m4 harness review)",
                 # D0045: AT2_r, KPa_diff, PS2_quit and PS2_share left this set with their on-context bands (CORRECTED);
                 # PS2 is read on its own corpus, ASSISTments 2015, by ps_shares.py
                 # D0046 (reviews/2026-12-04-band-review-context-rows.md): TG_ratio keeps D0044's band, reported only
                 # D0067 (reviews/2026-12-06-band-review-prediction-intervals.md)
                 "LD_high": "the sign rests on one experiment (Smith & Karpicke 2014, Exp. 4, d .40 [-.07, .87]) whose interval spans 0; its band is a prediction interval, reported only (D0067)",
                 "TG_ratio": "no on-age source shares the simulator's design (invention or problem-solving first against tell-and-practice, far transfer at ages 8-11): Ashman et al. (Year 5, problem-solving first .70) and DeCaro & Rittle-Johnson (grades 2-4, about 1) disagree and test other orderings; report-only (D0046)",
                 }

# HARNESS_1101B's corrected harnesses (P1 nested full model; H1 help after an engaged error, median split; the blind
# review kept both bands): their keys' bands and pass rules. Registered for v8e4 and later (PREREGISTRATION, "v8e4:
# registration"); with HARNESS_1101B on, these keys decide P1 and H1 and the old ones are reported only.
BANDS_1101B = {"P1_share_1101b": (0.85, 1.05), "P1_gain_1101b": (0.02, 0.10),
               "H1_bottom_1101b": (0.05, 0.20), "H1_top_1101b": (0.18, 0.40)}


def passes_1101b(stats: dict) -> dict:
    """P1 and H1 verdicts on the HARNESS_1101B keys: P1 both statistics in band; H1 both in band and top > bottom."""
    ins = lambda k: BANDS_1101B[k][0] <= stats[k] <= BANDS_1101B[k][1]
    return {"P1": ins("P1_share_1101b") and ins("P1_gain_1101b"),
            "H1": ins("H1_bottom_1101b") and ins("H1_top_1101b") and stats["H1_top_1101b"] > stats["H1_bottom_1101b"]}


# Statistics whose registered computation was replaced: old name -> current name (same band).
RESTATED = {"C4_bottom": "C4S_bottom", "C4_top": "C4S_top", "C4_gap": "C4S_gap",  # Eedi's S (C4 correction, 2026-10-31)
            # self-reported goals early in the year (G1 correction, 2026-10-31)
            "G1_map": "G1R_map", "G1_pap": "G1R_pap", "G1_pav": "G1R_pav",
            # post-test at the end of the teaching term (KP-b correction, 2026-10-31)
            "KPb_strong": "KPbT_strong", "KPb_weak_e": "KPbT_weak_e", "KPb_weak_n": "KPbT_weak_n",
            # recognition as the share known, at the source's test format and intervals (LB restatement, 2026-10-31)
            "LB_ratio": "LB_ratio_k",
            # P8 read on its own instrument's reliability (D0030): MAP's observed .85-.89 is at marginal reliability
            # .95-.98, which the harness's 40-item sitting cannot reach; the latent band is CORRECTED's P8_pre_post_dis
            "P8_pre_post": "P8_pre_post_dis"}


def pattern_id(stat: str) -> str:
    return stat.split("_")[0]


_CURRENT = None


def current() -> dict:
    """Band for every registered statistic with corrections applied; restated statistics under both names."""
    global _CURRENT
    if _CURRENT is None:
        b = dict(P.BANDS)
        b["P13_summer_loss"] = P13
        for old, new in RESTATED.items():
            b[new] = b[old]
        b.update(CORRECTED)  # after restating: a restated statistic may carry a corrected band
        _CURRENT = b
    return _CURRENT


def bands() -> dict:
    """Live targets: corrections applied, restated statistics under their current names only, statistics
    of patterns in doubt and single statistics in doubt left out."""
    return {k: v for k, v in current().items() if k not in RESTATED and k not in STAT_IN_DOUBT
            and pattern_id(k) not in TARGET_IN_DOUBT}


def excluded() -> dict:
    """Registered statistics left out of `bands()`, with the reason."""
    out = {}
    for k in current():
        if k in RESTATED:
            out[k] = f"restated as {RESTATED[k]}"
        elif k in STAT_IN_DOUBT:
            out[k] = STAT_IN_DOUBT[k]
        elif pattern_id(k) in TARGET_IN_DOUBT:
            out[k] = TARGET_IN_DOUBT[pattern_id(k)]
    return out


# v8f calibration rows (registration r3, reviews/2026-11-02-v8f-r3-registration.md; bands as registered 2026-11-01 in
# the r2 stub and amendments 1-2, moved here unchanged per checklist 22). Pooled over the counted seeds.
V8F_CALIB = {
    "V8E_r_value_beta": (.59, .85), "V8E_stab_value": (.43, .80), "V8E_C2_class_support": (.16, .76),
    "V8E_r_P_value_within_a70": (.18, .29), "V8F_EY4_within_r": (.33, .77), "V8E6_VS6_within_ar": (.17, .76),
    "V8E_ach_to_value": (-.01, .15), "V8E2_r_sc_pre": (.27, .44), "V8E_r_value_pre": (.12, .30),  # re-stated 3 Nov 2026 (reviews/2026-11-03-g2-rvaluepre-blind-target-review.md): age 9.5, observed value vs a test; was (.06, .32); prospective, past verdicts stand. Scored on SCORED_ON's _gc4 key at (.168, .271) since 
   
    "V8E5_effort_on_value_given_sc": (.20, .47), "V8E_r_effort_pre": (-.13, .32),
    "V8F_TE1_r_effort_score": (.05, .30), "V8F_TE3_effort_given_sc": (.015, .21), "V8E4_PF2_value_direct": (-.07, .14)}
# D0044 (reviews/2026-12-04-band-review-existing-rows.md): V8E_stab_value, V8E_ach_to_value, V8E5_effort_on_value_given_sc,
# V8E_r_effort_pre and V8E4_PF2_value_direct re-derived on-age (Wigfield et al. 1997; Lichtenfeld et al. 2023;
# Garon-Carrier et al. 2016; Putwain et al. 2019; Furrer & Skinner 2003). Registrations before it scored the bands above
# as they stood then; their verdicts stand.
# D0046 (reviews/2026-12-04-band-review-context-rows.md): three of them restricted to the sources that share the simulator's
# context, the union across contexts refused and named as the rival: V8E_stab_value on the latent on-age estimates
# (Lichtenfeld et al. 2023; Paschke et al. 2025); V8E_ach_to_value on Lichtenfeld et al. 2023's test paths over one year
# (Table S5); V8E_r_effort_pre on Putwain et al. 2019 (achievement measured before engagement).
# D0067 (reviews/2026-12-06-band-review-prediction-intervals.md): V8E_r_effort_pre's T4 interval at its own n (433) with
# the classroom design effect, and the field tau^2 .01 added to both readings (one study in a heterogeneous literature).
# DC1_near and DC4_near_minus_far below are the bands as registered (Marsh et al. 2015, ages 14-15, year1.observed); the
# r3-c3 scorers read them and re-score as registered. Scoring uses SCORED_ON's bands on year1.latent.
# DC2_far is [-.15, +.10], sign contested (the blind band review of four targets (reviews/2026-11-25-blind-band-review-four.md), section 2): on-age far paths disagree in sign
# (Schneider & Sparfeldt 2020 Table 3 mean -.10, Lohbeck 2019 Table 3 mean +.06); was Marsh et al. 2015's [-.15, -.03] at ages 14-15.
V8F_SC_ROWS = {"DC1_near": (-.03, .10), "DC2_far": (-.15, .10), "DC2_gap": (.04, .22), "DC3_near_ratio": (-.05, .15),
               "DC3_far_ratio": (-.25, -.05), "DC4_near_minus_far": (.15, .55), "DV1_r_maths_verbal": (.15, .35),
               "BF1_context": (-.48, .10), "BF2_ratio": (-.90, -.45)}  # BF1: D0067, prediction interval (Fang et al. 2018, primary-school ESs of Table 1, DL tau^2); BF2: D0046 (Guo et al. 2018, grade 4)
V8F_RE_ROWS = {"RE1": (-.06, .40), "RE4_coef": (.35, .65), "RE4_r": (.47, .80)}  # D0044: on-age (Wu et al. 2021 childhood
# stratum; Weidinger, Steinmayr & Spinath 2019; Guay, Marsh & Boivin 2003; Wigfield et al. 1997). D0046: RE1 on Wu et al.
# 2021's childhood stratum alone (a test, as the simulator reads); the teacher-judgement cells are dropped. D0067: RE1 and
# RE2 are prediction intervals about Wu's childhood estimates, tau^2 derived from the printed I^2 (reviews/2026-12-06-band-review-prediction-intervals.md)

# (David, 20 Nov 2026; work queue row 33; reviews/2026-11-20-row33-bands.md): the band AND the readout these tuned
# rows are scored on, superseding their entries in V8F_SC_ROWS (Marsh 2015 adolescent bands, year1.observed) and
# V8F_CALIB ((.12, .30) on the plain key, which no registration scored). Each is the band every registration
# since 3-4 Nov scored (v8h, flight 1: score_v8h.DC_ROWS_RESTATED and its _gc4 row; score_flight1 likewise; checks.py
# holds them equal). targets.yaml's band and harness readout follow this dict (target_registry.banded_keys).
#   source "selfconcept": `readout` is the dotted path in explore-selfconcept-<tag>-seed<n>.json; "patterns": the stats key.
# DC4's second clause ("every near-pair r above every far-pair r") is dropped: age-10 data do not support it (review).
SCORED_ON = {
    # D0044 widened DC1_near and DC4_near_minus_far with Ehm, Lindberg & Hasselhorn 2014 (grade 3); `registered` is the
    # band v8h, flight 1 and the emulator's last registration scored, which their own copies keep
    "DC1_near": {"band": (-.06, .12), "registered": (-.06, .08), "source": "selfconcept", "readout": "year1.latent.DC1_near",
                 "from": "(reviews/2026-12-04-band-review-existing-rows.md; Guo et al. 2018, tests, age 10; Ehm et al. 2014, grade 3)"},
    "DC4_near_minus_far": {"band": (-.05, .30), "registered": (-.05, .15), "source": "selfconcept",
                           "readout": "year1.latent.DC4_near_minus_far",
                           "from": "(reviews/2026-12-04-band-review-existing-rows.md; Guo 2018, Wan/Moller, age 10; Ehm et al. 2014, grade 3)"},
    "V8E_r_value_pre": {"band": (.168, .271), "source": "patterns", "readout": "V8E_r_value_pre_gc4",
                        "from": "(Garon-Carrier 2016 Grade 4 Fisher CI projected to her instruments, STAGED_PATH_1)",
                        "flag": "contested (Garon-Carrier .22 vs TIMSS 2023 Longitudinal .123 [.098, .168] at G4)"},
}
SCORED_FROM = {k: v["band"] for k, v in SCORED_ON.items()}  # key -> band, the view target_registry reads
V8F_RE2 = (-.09, .21)  # D0067: prediction interval about Wu et al. 2021 childhood .06, tau^2 from I^2. D0046: Wu et al. 2021 childhood stratum (tests); D0044's (.03, .20) from teacher judgements scaled to
# tests (Guay 2003, Weidinger 2019) is the rival, refused
# Same estimand as P2_self_concept, so the same band (the blind band review of four targets, section 1).
V8F_P2_SC = (.15, .60)


# Staged for the next registration, NOT applied (4 Nov 2026): off-age blind review batch 1
# (reviews/2026-11-03-off-age-blind-review-batch1.md) weighed against the cross-model adversary
# (reviews/2026-11-04-adversary-off-age-batch1.md). Not merged into current() so re-scoring a past candidate is unchanged;
# the registration that adopts it moves each entry into CORRECTED / STAT_IN_DOUBT and logs the role events.
STAGED_OFF_AGE_1 = {
    "corrected": {
        # sign only: at Grade 4 higher cognitive level is harder (Ilhan et al. 2020, r -.35 with proportion correct,
        # i.e. positive in the harness's difficulty direction; TIMSS 2007 same ordering). The adversary is right that a
        # Fisher interval on a Pearson r with proportion correct is not a band for a midrank Spearman on logit difficulty
        # over two levels, so only the sign transfers (the current null band contradicts both sources).
        "LC_rho": (0.0, float("inf")),
    },
    "sign_only": {
        # H1 (both harnesses): high-prior learners seek help more per error holds at Grade 4 (Puustinen 1998; Marchand &
        # Skinner 2007); the levels come from one log of 42 pupils aged 14-15 and help seeking declines from Grade 3 to 6.
        "H1": "top > bottom; H1_bottom/H1_top (and _1101b) levels report-only",
    },
    "report_only": {
        "N2_overall": "the negative sign rests on peers penalising visible effort (high school); at Grades 4-6 effort is valued by peers",
        "KPb_*, KPbT_*, KPc_*": "no FCI-style model analysis below university; Bao-Redish densities are properties of the item set",
        "V8F_TE3_effort_given_sc": "no source below age 14 (the batch's collinearity argument does not fix the sign; adversary)",
        "RE4_coef": "one derived figure at ages 11-12",
        "M4_isolates": "no age source reports isolates; the harness counts any help event",
        "G3_value": "no gaming study below age 12",
        "Z1_answer_test, Z1_hint_test": "no answer-tool or AI-help trial at ages 8-11",
    },
    "stands": {
        "N2_bottom": ">= -.05 (no loss or a gain) is compatible with the Grade 4 pro-effort norm (adversary; the batch's report-only overruled)",
        "M4_density": "Grades 5-6 densities .06-.07 inside; caveat: nominations vs any help event",
        "RE4_r": "lower half expected (observed one-year stability .38-.51 at Grades 1-3)",
        "V8F_TE1_r_effort_score": "disclosed age transfer; no self-report source below 14",
        "G3_pap": "null band; no age evidence either way",
    },
}


# Staged for the next registration, NOT applied (4 Nov 2026): off-age blind review batch 2
# (reviews/2026-11-04-off-age-blind-review-batch2.md) weighed against the cross-model adversary
# (reviews/2026-11-04-adversary-off-age-batch2.md). The adversary is right that neither age "reversal" is shown (TG and
# T1 rest on abstracts reporting other statistics) and that several STANDS rows are transfers, not validations; the two
# kinds are now kept apart.
STAGED_OFF_AGE_2 = {
    "sign_only": {
        "TF_ratio": "comparison > separate (ratio > 1) holds at Grades 5-6 (Star & Rittle-Johnson 2009, ABS); the level is "
                    "unsized below university and a ratio moves with the denominator's base rate",
    },
    "report_only": {
        "TG_ratio": "no age-8-11 source for the far-transfer ratio; the Grades 2-5 subgroup trend (Sinha & Kapur 2021, ABS) is "
                    "another outcome, so no reversal is claimed",
        "T1_dip_share": "the adult speeded-score band does not transfer; no source measures a five-attempt accuracy dip at 8-12 "
                        "(no reversal claimed); note the harness scores ties as no dip, so a no-change world reads below .5",
        "V8E5_effort_on_value_given_sc": "Grade 9 source only",
        "LB_ratio_k": "no source at ages 8-11", "N1_high": "source states no age", "N1_low": "source states no age",
        "NWc_gap_sd": "source states no age", "NWi_wicked": "source states no age (its 4 Nov review's report-only option)",
        "S1_harvesters": "no source at ages 8-11",
    },
    "stands_validated": {},   # none: no row in batch 2 has an age-matched source for the harness statistic itself
    "stands_disclosed_transfer": {
        "TG_routine": "near-zero routine band; nothing at this age contradicts it",
        "G2_partial": "sign negative at Grades 5-7 (Baker 2024; Richey 2021); a standardised beta is not a partial r, so the "
                      "edges are Baker 2004's own interval, transferred",
        "G2_share": "no observation-based rate below Grade 6",
        "KPa_intuitive": "Years 4-5 student-level misconception shares (~.8) are a different statistic from the harness's "
                         "answer-level conditional share",
        "IL1_d1": "Grade 4 d 1.21 [~.34, 2.08] (Taylor & Rohrer 2010) sits above the .70 edge; one study, wide interval; flagged "
                  "for the source-to-harness mapping",
        "B1_test": "TIMSS Grade 4 is a country-level ordering of school belonging, not an individual r(maths belonging, post)",
        "TK_trap": "source sample's grade unread", "LA_r": "no age moderator reported", "Z3_increase": "no study below Grade 8",
    },
}


# Staged for the next registration, NOT applied (4 Nov 2026): the 22 mapping-fill flags
# (reviews/mapping-fill/FLAGS.yaml), ruled blind (reviews/2026-11-04-mapping-flags-ruling.md) and weighed against the
# cross-model adversary (reviews/2026-11-04-adversary-mapping-flags-ruling.md).
STAGED_MAPPING_1 = {
    # safe now (they only stop counting a confirmed-wrong row, or keep its direction)
    "report_only": {
        "D1_trap": "construct coded by two AI model families with no human reference (CLAUDE.md); reported, labelled model-coded and unvalidated",
        "D1_interactivity": "the same; also the harness's 3 regressors against the source's 17 controls",
        "P7_level_ratio": "band derived from full-state staleness; the harness reads level only; to be computed on XES3G5M/Eedi with the harness's definition",
        "P10_spurt": "no magnitude in the source; any improving learner passes",
        "P10_var_ratio": "no magnitude in the source; thresholds not from the source",
        "N2_bottom": "the source gives a direction only and the harness selects classes the source did not (amends stands)",
        "M4_density": "the band is the source's range across single classes; the harness computes a mean (source mean .12, SD .04) (amends stands)",
    },
    "sign_only": {"IL1_d1": "d > 0", "KPg_gap": "direction only", "LF_rt": "direction only", "G4_wa": "direction only"},
    "harness_approved": {"LC_rho": "HARNESS_1104 = 1 (approved earlier; mixes format with level by default)"},
    # current bands withdrawn to report-only until an estimand-matching audit (side by side: population,
    # intervention, outcome, window, denominator, adjustment, uncertainty) supports a replacement
    "pending_estimand_audit": {
        "Z3_increase": "proposed (0, .07) from Feng's help model, but that model adds hint metrics to IRT proficiency, not raw correctness",
        "G4_map": "proposed (-.16, .12) from Fritz Table 5 primary row (2 effect sizes)",
        "P3_d10": "proposed (-.07, .15); the old band came from music and working-memory figures, not chess",
        "KPa_intuitive": "proposed floor .50 (source range ~[.50, .92])",
        "P8_pre_gain": "harness computes raw gain vs a normalised-gain centre; report both gain correlations, baselines and exclusions before choosing",
        "AT3_quit": "year-2 window and its denominator to be matched to the source",
        "AT5_d": "dose: the source moved mindset 0.33 SD, the harness 1 SD (an input, audited with the rest)",
        "LA_r": "re-state once Rodriguez's full text is read",
    },
}


# Staged for the next registration, NOT applied (4 Nov 2026): the estimand audit, two readers reconciled
# (reviews/2026-11-04-estimand-audit-reconciled.md) and weighed against the cross-model adversary
# (reviews/2026-11-04-adversary-estimand-audit-reconciled.md). Source-description bands (what a source reports;
# usable to fit constants as tuned rows) are kept apart from acceptance tests (count toward a verdict only when the
# interval is printed, the estimand identified, the measurement age-appropriate, and a null world fails the test).
STAGED_ESTIMAND_1 = {
    # Amended 4 Nov 2026 (registration readiness, reviews/2026-11-04-path-items-registration-readiness.md): the
    # two harness changes are NOT built, so at the next registration AT3_quit and AT5_d go report-only unless
    # their harness lands and is screened first; the band below is what they gate on once it does.
    "acceptance_pending_harness_change": {
        "AT3_quit": ((-0.293, -0.182), "printed CI (mean-matching); mindset via readout, year-2 window, drop non-practisers"),
        "AT5_d": ((0.02, 0.14), "Sisk printed CI (mean-matching); dose +0.33 SD observed, converted by reliability; halves reported"),
    },
    # the null check ran (traces/p8_pre_gain_null.md) and the null PASSES: a pre-test-noise-only world reads
    # r(pre, gain) -.269 at the model pre-test's reliability .855 (-.22 to -.32 over .80-.90), inside [-.370, -.149];
    # so P8_pre_gain cannot be an acceptance test and moves to source_description below.
    "acceptance_pending_null_check": {},
    "source_description": {  # tuned use allowed; never an acceptance test until reproduced on data
        "Z3_increase": ((0.013, 0.054), "derived from printed predictive correlations; estimator not identified from them"),
        "V8E_r_value_pre": ((0.168, 0.271), "Garon-Carrier Grade 4, derived Fisher CI; age offset 0.64 y; cohort choice not in the rule"),
        # (supersedes the (0.059, 0.158) staged by): TIMSS 2023 Longitudinal random-effects mean .065
        # [.035, .094] is the fit target; the pre-stated band's one-system PI includes zero, so never an acceptance test
        "V8E_ach_to_value": ((0.035, 0.094), ": TIMSS 2023 Longitudinal controlled cross-lag, random-effects mean CI; fit target only"),
        "P8_pre_gain": ((-0.370, -0.149), "printed raw-gain CI; fails the null check (a noise-only world passes it)"),
    },
    "report_only": {
        "G4_map": "printed PI [-.354, .030] includes zero (a null passes); construct question to David (harvesting vs dishonesty)",
        "P3_d10": "no chess source with an active control and an interval",
        "KPa_intuitive": "no matchable source",
        "LA_r": "abstract prints no number",
    },
}


# Staged for the next registration, NOT applied (4 Nov 2026): the first-flight path items made
# registration-ready (reviews/2026-11-04-path-items-registration-readiness.md; checked on spent seeds by staged_check.py,
# out/staged-check/STAGED-CHECK.md). Nothing here changes current() or bands().
STAGED_PATH_1 = {
    # value-harness: the value readout scored at its expected value and at the band source's
    # instruments; patterns.v8e_stats computes both keys on every run from now on (no draw, other keys unchanged)
    "deciding_key": {"V8E_r_value_pre": "V8E_r_value_pre_gc4"},  # applied by (SCORED_ON), 20 Nov
    # IL1 (target level): the pass rule's "IL1_d30 > IL1_d1" clause goes report-only. Rohrer et al. 2015 (FULL,
    # K49): schedule x delay F(1, 124) = 2.84, p = .09, so the source does not establish growth with delay, and what
    # growth it shows mixes interleaving with spacing (K49 DI6: "the growth with delay is report-only"); the harness's
    # single session has no spacing contrast. IL1 is judged on blocked > interleaved in practice and IL1_d1 (sign only,
    # STAGED_MAPPING_1). Chosen knowing the base fails only that clause (disclosed).
    # Superseded by (David, 4 Nov, immediate): the clause is report-only now, with safeguards built into the
    # scorer (score.IL1_SPENT_SEEDS / il1_rules: credited only on unspent seeds; IL1_d30_minus_d1 printed every run;
    # STATUS.md prints both rules; null check traces/il1_reduced_null.md). Kept here as the record of.
    "pass_rule_report_only": {"IL1": "IL1_d30 > IL1_d1"},
    # LC (harness_approved, unchanged): HARNESS_1104 = 1, LC on LC_rho_cr_mid, with STAGED_OFF_AGE_1's sign band
    "harness_switch": {"patterns.HARNESS_1104": 1},
}


# Staged for the next registration, NOT applied (5 Nov 2026): two firm-target candidates adopted as held-out
# real tests once their harness statistic exists (it does: patterns.iafm_stats behind patterns.HARNESS_IAFM, floor
# out/audit/iafm-floor.json). Koedinger, Carvalho, Liu & McLaughlin 2023 (PNAS, doi:10.1073/pnas.2221311120): the iAFM
# population intercept theta, 27-dataset mean 0.501 log odds, 95% CI [0.285, 0.718] (C1), and learning rate delta per
# opportunity, mean 0.15, 95% CI [0.08, 0.22] (C2). Each clause is its own key, because a key is as firm as its weakest
# band clause (target_grades.key_role): the direction keys (graded firm by both blind graders) are one-sided at the
# printed interval's edge, so a world at the clause's null (mastery, logit .8 = 1.386; no learning, 0) fails them with
# margin; the size keys (graded soft: ages pooled) are the printed intervals. No model value had been read for any of them
# when this was written. The registration that adopts them moves the bands into CORRECTED and turns HARNESS_IAFM on.
# (5 Nov): the direction bands were the size intervals' edges, not direction tests; re-derived from the iAFM
# floor's null worlds (one-sided 99% prediction bound for one run; reviews/2026-11-05-blind-bands-C1C2.yaml, and for C2
# also the blind second derivation reviews/2026-11-05-blind2-iafm.yaml, which agrees). The size bands are fit bands
# (soft), re-derived on SI Table S1's eight upper-elementary (grades 4-6) datasets.
STAGED_HELDOUT_1 = {
    "IAFM_theta_below_mastery": (float("-inf"), 1.109),  # C1 dir: below mastery (null world F5, theta 1.386)
    "IAFM_theta": (0.158, 0.924),                        # C1 size, fit band: grades 4-6 datasets, 95% t interval
    "IAFM_delta_positive": (0.005, float("inf")),        # C2 dir: learning per opportunity > 0 (null world F4)
    "IAFM_delta": (0.033, 0.220),                        # C2 size, fit band: grades 4-6 datasets, 95% t interval
}


# DRAFT target rows, NOT adopted and NOT staged for any registration (6 Nov 2026): coupling's near-transfer
# target K55-a, drafted so that a valid isolation test can exist. Nothing reads this dict but target_registry.py, which
# checks the rows (targets.yaml `effective: draft`); no scorer, harness or flight reads it. A decision moves a row into
# STAGED_HELDOUT_1 or a registration's CORRECTED, after two blind graders have graded it from
# out/audit/k55-blind-inputs-2026-11-06/ and a band re-derivation by an agent who has read no K55 model value.
# Both bands are the source's own numbers, unconverted; the drafter had read K55 model values (targets.yaml records it).
# - K55a_near_d: Fuchs et al. 2009 Table 5, number-combination tutoring vs control on procedural calculation, ES +0.27,
#   printed 95% CI [-0.15, 0.68] (the numerator alone: same 16-week, 48-session dose as the harness's teach-B arm).
# - K55a_near_ratio_dm: Fuchs et al. 2024, transfer-arm g over directly-taught-arm g on the same measure, both arms 45
#   lessons (dose-matched); the range of the four derived ratios .30-.78, no printed interval. Fuchs 2009's .27 / .53
#   is NOT used: its denominator arm had one lesson and about 2 min a session of procedural calculation.
#   Widened to [.25, .78] (6 Nov, traces/k55_grades_apply_1106.py): both blind graders computed the ratios from Table 2's
#   pretest-adjusted mean differences as .71/.67/.25/.64, so the band is the union of the two estimators' ratios (the
#   abstract's g, .30-.78, and Table 2's, .25-.71), both computed by graders blind to model values. Still no interval.
#
# Session-structure rows (10 Nov 2026, item finding-session-structure; F-residual-structure, MoL P1). Each band is the
# printed 95% learner-bootstrap interval in a separate study (XES3G5M only), rounded once
# and outward to 4 dp, unconverted; the drafter had read no model value for any of them (none exists). The study's
# replication corpus, ASSISTments 2012-13, is reserved for flight 3, so nothing here rests on it. Internal source:
# a fit band at most (PLAYBOOK 4.4). Clauses for two blind graders: out/audit/session-structure-blind-inputs-2026-11-10/.
# - SS1_session_carry_r: session-mean residual r between consecutive sessions, +0.0370 [+0.02795, +0.04518]: positive
#   and under the .05 carry threshold ("does not carry" is a threshold verdict; no floor world planted carry-over).
# - SS2_momentary_lag1_r: lag-1 residual r within a session, separately submitted answers, +0.0449 [+0.04030, +0.04878]
#   (batches.py, EXPLORATORY; the pre-registered all-pairs +0.1054 is confounded by XES3G5M's submitted sets).
# - SS3_item_stability_r: same item across sessions, +0.0281 [+0.01040, +0.04493] (the pre-registered contrast, +0.0661,
#   is not the band: most of it is the negative same-skill term).
# - SS5_residual_dll_excess: held-out D_LL minus model worlds, +0.00066 [-0.00197, +0.00312] nats: a no-effect band.
# Not drafted: rushing as a second channel (F-two-channel): its current figures (re-issue, 24 Sep) do not support it.
STAGED_DRAFT_1 = {
    "K55a_near_d": (-0.15, 0.68),
    "K55a_near_ratio_dm": (0.25, 0.78),
    "SS1_session_carry_r": (0.0279, 0.0452),
    "SS2_momentary_lag1_r": (0.0403, 0.0488),
    "SS3_item_stability_r": (0.0104, 0.0450),
    "SS5_residual_dll_excess": (-0.0020, 0.0032),
    # Fix-queue rows 28 and 35 (20 Nov 2026; diag/ROW28-35-TARGETS.md). Drafts, not held-out, internal sources on spent
    # corpora: TREP1/TREP0 EdNet KT1 same-day repeat advantage after a correct / wrong first meeting (diag/row28_data.py,
    # ednet-read.json, 95% learner intervals rounded outward); T2b_item_value_lrr the hull of section 15's two jackknife
    # intervals (unpublished; the harness cuts follow-ups to 65 per item a half).
    "TREP1_same_day_repeat_adv": (0.2323, 0.2448),
    "TREP0_same_day_repeat_adv": (0.3264, 0.3354),
    "T2b_item_value_lrr": (0.087, 0.323),
    # D0045: one-year persistence of a teacher's effect on test scores (Chetty, Friedman & Rockoff 2014b, Appendix Table 10;
    # Jacob, Lefgren & Sims 2008, NBER w14065, Tables 3-4). A draft: the model has no readout for it yet.
    "persistence_1y": (0.20, 0.55),
}


# Staged for the next registration, NOT applied (5 Nov 2026 UTC): the bands re-derived blind from each source's
# printed interval for the clauses whose band admitted the null (targets.yaml `band_task`, status re-derived; IL1_d1 from
# reviews/2026-11-05-blind-bands-IL1-LF.yaml). targets.yaml's band_task entries name this dict; it was referenced there
# but missing from the code until the v8h registration draft (reviews/2026-11-04-v8h-registration.md) added it, copied
# from those entries unchanged. Each band applies from the next registration, never to a past verdict.
# - AT4_r: Sisk et al. 2018 MA1 children r .19, 95% CI [.16, .23], unconverted (disattenuation is a mapping decision).
# - AT5_d: Sisk et al. 2018 MA2 d .08 [.02, .14] (both clauses soft: a fit band). The harness change it gates on
#   (STAGED_ESTIMAND_1 acceptance_pending_harness_change) is not built, so AT5_d stays report-only.
# - IL1_d1: Rohrer, Dedrick & Stershic 2015, 1-day d 0.42, 95% CI [0.07, 0.77], in place of STAGED_MAPPING_1's d > 0.
STAGED_GRADES_1 = {
    "AT4_r": (0.16, 0.23),
    "AT5_d": (0.02, 0.14),
    "IL1_d1": (0.07, 0.77),
}


# Staged, NOT applied (fresh-eyes level 1-4 audit of the v8h stage-A misses, traces/audit_AT4_P8.md, PROCESS 28; for the
# maintainer to decide, roles are not changed here). Nothing reads this dict.
# - AT4_r (level 1, target estimand): STAGED_GRADES_1's [.16, .23] is Sisk's cross-sectional children r, which carries
#   years of accumulation and the reverse path; the harness reads r after 360 school days from a mindset drawn
#   independent of attainment (r ~ 0 at day 0). No source read sizes that estimand (the 4 Nov blind review and the
#   record's own declared_mismatch say so). Proposed: keep AT4_r out of the counted tests on [.16, .23]; carry the sign
#   band as a fit band until a design-matched source (prospective, prior-controlled, children) or a harness that seeds
#   mindset correlated with prior attainment exists.
# - P8_pre_post (level 2, reliability): the band is MAP's observed r at marginal reliability .95-.98; the harness's own
#   instrument reads .83-.92 (parallel forms). Proposed: patterns.HARNESS_P8REL = 1 and P8_pre_post_dis on the source's
#   latent band .85/.98-.89/.95. The converted band is a mapping decision: a blind agent confirms it before it applies.
STAGED_AUDIT_AT4P8 = {
    "AT4_r": {"band": (0.0, float("inf")), "role": "fit-band", "key": "AT4_r"},
    "P8_pre_post": {"band": (0.85 / 0.98, 0.89 / 0.95), "role": "acceptance", "key": "P8_pre_post_dis",
                    "harness_switch": {"patterns.HARNESS_P8REL": 1}},
}


# Staged, NOT applied (fresh-eyes level 1-4 audit of flight 1's stage-A misses, traces/audit_C2_P8.md, PROCESS 28; for
# the maintainer to decide). Nothing reads this dict. C2 fails at level 1: IAFM_delta_positive's band [.08, inf) is
# the soft size clause's pooled-age lower CI edge, not a direction test; both iAFM dir bands (C1 too, for symmetry) go
# to a BLIND re-deriver (the auditor has read model values), edge set from the floor's null worlds. The size clause
# stays a fit band and gets an age task (SI Table S1, upper-elementary datasets). P8_pre_post_dis: levels 1-4 clean.
STAGED_AUDIT_C2P8 = {  # band tasks done: the bands are now in STAGED_HELDOUT_1
    "IAFM_delta_positive": {"band_task": "done: [0.005, inf) from null world F4",
                            "derivations": [{"record": "reviews/2026-11-05-blind-bands-C1C2.yaml", "blind": False,
                                             "why": "read, which quotes C2 model values"},
                                            {"record": "reviews/2026-11-05-blind2-iafm.yaml", "blind": True}],
                            "report_as": "fails a size floor (.08), not 'rate not positive'"},
    "IAFM_theta_below_mastery": {"band_task": "done: (-inf, 1.109] from null world F5 (mastery 1.386)",
                                 "derivations": [{"record": "reviews/2026-11-05-blind-bands-C1C2.yaml", "blind": True}]},
    "IAFM_theta": {"role": "fit-band", "band_task": "done: [0.158, 0.924], SI Table S1 grades 4-6",
                   "regrade": "reviews/2026-11-05-blind2-iafm.yaml (soft, blind)"},
    "IAFM_delta": {"role": "fit-band", "band_task": "done: [0.033, 0.220], SI Table S1 grades 4-6",
                   "regrade": "reviews/2026-11-05-blind2-iafm.yaml (soft, blind)"},
    "P8_pre_post_dis": {"audit": "levels 1-4 clean; form triage authorised"},
}

# Staged, NOT applied (fresh-eyes level 1-4 audit of the value rows the v8h re-fit reads, traces/audit_value_rows.md,
# PROCESS 28; for the maintainer to decide). Nothing reads this dict, and no key named here is built yet.
# - V8E_ach_to_value (level 2): the harness reads an observed pre-test against near-latent PVs (7-9% low). Build
#   V8E_ach_to_value_lat = std coef of level_y2 in value_end ~ value_y2 + level_y2 (no draw); band unchanged. Record
#   (targets.yaml) still describes Garon-Carrier's (.09, .14): re-state it to the TIMSS 2023 Longitudinal estimand.
# - V8E_r_value_pre (level 1): contested at G4 (Garon-Carrier .22 vs TIMSS-L .123 [.098, .168]); stays a fit row, flagged.
# - V8E5_effort_on_value_given_sc (levels 1 and 2): Grade 9 source (needs no code) read on readouts against a
#   latent source; report-only. If re-sourced at age, read on latent value, self-concept and effort.
# - P2-SC (levels 1 and 2): age-pooled band read latent; DV1 (year 1 observed, (.15, .35)) is its age-matched
#   replacement (K14 DV1): drop the row from the calibration set.
STAGED_AUDIT_VALUE = {
    "V8E_ach_to_value": {"band": (0.035, 0.094), "role": "fit", "key": "V8E_ach_to_value_lat"},
    "V8E_r_value_pre": {"band": (0.168, 0.271), "role": "fit", "key": "V8E_r_value_pre_gc4", "flag": "contested"},  # applied by (SCORED_ON)
    "V8E5_effort_on_value_given_sc": {"role": "report-only"},
    "P2-SC": {"role": "dropped", "replaced_by": "DV1_r_maths_verbal"},
}
