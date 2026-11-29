"""
The registered analysis for v8e5 (reviews/2026-11-01-v8e5-draft-registration.md; stub + amendment 1),
written before any seed 23-31 run, as a spec for the standing scorer (`score.py`). Reads the runs of a working note not in this repository
and writes out/v8e5-RESULT.md (and .json). Harm by PROCESS §10's wording (harm_mode "section10"); the counted test EV1
under the null-first rule against the v8e4 null; calibration replication pooled over 23-27 (v8e4's rows plus VP3 and
VP3b); near-null zero arms compared by verdict.

    python3 score_v8e5.py
"""
from __future__ import annotations

import numpy as np

import score as SC
from score import CalibRow, Counted

import os

SEEDS = [int(x) for x in os.environ.get("V8E5_SEEDS", "23 24 25 26 27").split()]  # re-test: "23 ... 31" pooled
OTHER_ARMS = {"q0": "v8e5-q0"}  # q_V = q_S = 0: reported, never decides (q is held, not fitted near 0; review A3)
COUNTED: dict = {}  # stub amendment 4: t = 0 (EV1 report-only, prediction recorded); calibration and no-harm only
PRE_REVIEW: list = []  # no harness changed since v8e4's base
CALIB = {
    "V8E2_r_sc_pre": (.35, .45), "V8E2_r_sc_pre_within": (.35, .45), "V8E_ach_to_value": (.09, .14),
    "V8E_stab_value": (.31, .42), "V8E_C2_class_support": (.16, .76), "V8E_r_P_value_within_a70": (.18, .29),
    "V8E_value_sd": (.50, .70),
    "V8E_r_effort_pre": (.25, .35), "V8E5_effort_on_value_given_sc": (.25, .45)}  # review B2: conditions replicate too
SC_ROWS = {"DC1_near": (-.03, .10), "DC2_far": (-.15, -.03), "DC2_gap": (.04, .22), "DC3_near_ratio": (-.05, .15),
           "DC3_far_ratio": (-.25, -.05), "DC4_near_minus_far": (.15, .55), "DV1_r_maths_verbal": (.15, .35),
           "BF1_context": (-.35, -.10), "BF2_ratio": (-.70, -.25)}
RE_ROWS = {"RE1": (.08, .20), "RE4_coef": (.35, .65), "RE4_r": (.55, .80)}
DC3_NEAR_MAX = 0.150

SPEC = SC.Spec(
    version="v8e5", seeds=SEEDS, candidate="v8e5", base="base", null="v8e4-null", null_label="v8e4 null",
    extra_nulls={"base": "base"}, zero_arms={}, other_arms=OTHER_ARMS, counted=COUNTED, harm_mode="section10",
    calibration=([CalibRow(k, b, "patterns", k) for k, b in CALIB.items()]
                 + [CalibRow(k, b, "selfconcept", f"year1.observed.{k}", "{:+.3f}") for k, b in SC_ROWS.items()]
                 + [CalibRow(k, b, "selfconcept", f"reciprocal_latent.{k}") for k, b in RE_ROWS.items()]
                 + [CalibRow("RE2", (.03, .13), "selfconcept", "RE2_observed")]
                 + [CalibRow("P2-SC", (-.05, .25), "selfconcept", "year2.latent.DV1_r_maths_verbal", "{:+.3f}", flag_out=False),
                    CalibRow("DC3 near max", (-np.inf, DC3_NEAR_MAX), "selfconcept", "year1.observed.DC3_near_ratio", show=False)]),
    calibration_held=True,  # set from the pooled calibration record before any test-seed run (PREREGISTRATION)
    sc_tag="v8e5", pre_review=PRE_REVIEW,
    report_keys=["V8E5_EV1_sc_value_r", "V8E5_HT1_volume_post_r", "V8E5_VP3_value_volume_b", "V8E5_VP3b_sc_volume_b", "V8E5_r_volume_pi",
                 "V8E5_CC2_value_choice_sign", "V8E5_CC3_sc_choice_sign", "V8E5_CC2_value_or_single",
                 "V8E5_CC3_sc_or_single", "V8E5_opt_in_share", "V8E4_PE1_value_quit_or", "V8E4_PE2_sc_quit_or",
                 "V8E4_PF2_value_direct", "V8E_r_value_beta", "G2_share", "G3_value", "P8_pre_gain"],
    near_null_compare="verdict",
    label_adopted="ADOPTED (calibration and no-harm only; EV1 report-only; choice channel as v8e4, quit weights held from K35)")


def main(standard=True):
    lines, _ = SC.run(SPEC, standard=standard)
    print("\n".join(lines))


if __name__ == "__main__":
    import sys
    main(standard="--registered-only" not in sys.argv)
