"""
The registered analysis for v8e6 (reviews/2026-11-01-v8e6-draft-registration.md; stub + amendment 1),
written before any seed 32-36 run, as a spec for the standing scorer (`score.py`). Reads the runs of a working note not in this repository
and writes out/v8e6-RESULT.md (and .json). Harm by PROCESS §10 as amended (section10); VS6 under the null-first rule
against the v8e5 configuration; calibration replication pooled over 32-36 with the corrected bands (value stability
.43-.80, r(SC, pre) .29-.46, ach -> value with ability controlled) and EY1.

    python3 score_v8e6.py
"""
from __future__ import annotations

import os

import numpy as np

import score as SC
from score import CalibRow, Counted

SEEDS = [int(x) for x in os.environ.get("V8E6_SEEDS", "32 33 34 35 36").split()]
COUNTED = {"VS6": Counted("V8E6_VS6_within_ar", (0.17, 0.76), direction=1)}
CALIB = {
    "V8E_r_value_beta": (.59, .85),  # EY1 (K39), latent r(beta, value) at the start of year 2
    "V8E2_r_sc_pre": (.29, .46), "V8E_ach_to_value_ab": (.09, .14), "V8E_stab_value": (.43, .80),
    "V8E_C2_class_support": (.16, .76), "V8E_r_P_value_within_a70": (.18, .29), "V8E_value_sd": (.50, .70),
    "V8E_r_effort_pre": (.25, .35), "V8E5_effort_on_value_given_sc": (.25, .45)}
SC_ROWS = {"DC1_near": (-.03, .10), "DC2_far": (-.15, -.03), "DC2_gap": (.04, .22), "DC3_near_ratio": (-.05, .15),
           "DC3_far_ratio": (-.25, -.05), "DC4_near_minus_far": (.15, .55), "DV1_r_maths_verbal": (.15, .35),
           "BF1_context": (-.35, -.10), "BF2_ratio": (-.70, -.25)}
RE_ROWS = {"RE1": (.08, .20), "RE4_coef": (.35, .65), "RE4_r": (.55, .80)}

SPEC = SC.Spec(
    version="v8e6", seeds=SEEDS, candidate="v8e6", base="base", null="v8e5-null", null_label="v8e5 configuration",
    extra_nulls={"base": "base"}, zero_arms={}, other_arms={}, counted=COUNTED, harm_mode="section10",
    calibration=([CalibRow(k, b, "patterns", k) for k, b in CALIB.items()]
                 + [CalibRow(k, b, "selfconcept", f"year1.observed.{k}", "{:+.3f}") for k, b in SC_ROWS.items()]
                 + [CalibRow(k, b, "selfconcept", f"reciprocal_latent.{k}") for k, b in RE_ROWS.items()]
                 + [CalibRow("RE2", (.03, .13), "selfconcept", "RE2_observed")]
                 + [CalibRow("P2-SC", (-.05, .25), "selfconcept", "year2.latent.DV1_r_maths_verbal", "{:+.3f}", flag_out=False),
                    CalibRow("DC3 near max", (-np.inf, .150), "selfconcept", "year1.observed.DC3_near_ratio", show=False)]),
    calibration_held=True,  # the pooled calibration record (PREREGISTRATION, v8e6 registration)
    sc_tag="v8e6", pre_review=[],
    report_keys=["V8E_ach_to_value", "V8E2_r_sc_pre_within", "V8E5_EV1_sc_value_r", "V8E5_HT1_volume_post_r",
                 "V8E5_r_volume_pi", "V8E5_VP3_value_volume_b", "AT4_r", "G2_partial", "G3_value", "C4S_bottom", "C4S_gap",
                 "P8_pre_gain"],
    near_null_compare="verdict",
    label_adopted="ADOPTED (calibration, no-harm, VS6; choice channel as v8e4/v8e5, quit weights held from K35)")


def main(standard=True):
    lines, _ = SC.run(SPEC, standard=standard)
    print("\n".join(lines))


if __name__ == "__main__":
    import sys
    main(standard="--registered-only" not in sys.argv)
