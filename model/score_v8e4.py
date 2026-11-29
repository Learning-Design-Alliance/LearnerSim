"""
The registered analysis for v8e4 (PREREGISTRATION, "v8e4: registration (before any seed 14-22 run)"), written before
any seed 14-22 result, as a spec for the standing scorer (`score.py`, which holds every rule). Reads the runs of
`a working note not in this repository` and writes out/v8e4-RESULT.md (and .json):
- the carried list, from the base re-run on 14-18 (both harness switches on; COPY_NO_RETRIEVAL on by default): a pattern
  is carried if base passes it on >= 3 of 5. P1 and H1 are judged by targets.passes_1101b on the HARNESS_1101B keys;
  C4 by C4S_*, LA by LA_diff and LA_r, EE1 by Eedi M2 (the run's ee check); every other pattern by its latest registered
  check; patterns in doubt and excluded ones are left out (SL1 among them);
- harm for v8e4 and each zero arm: <= 2 of 5, or, for an edge-sitting pattern (base mean within one base SD of a band
  edge on a deciding statistic), a paired mean shift toward that edge > 2 base SDs;
- the verdict also under the pre-review list (v8e's list on the old keys: *_h0, P1_share, H1_bottom/top), reported only;
- counted tests PF2 and CH2 (pooled mean in band and in band on >= 4 of 5), the null rule against the base re-run;
- falsifier 1 (ach -> value in the w_B = 0 arm) and falsifier 2 (two-sided specificity, G1R_pav's interval);
- calibration replication pooled over 14-18; the near-null zero arms' verdicts, compared as registered: the same
  harmed set.

    python3 score_v8e4.py                    # the registered sections, then score.py's standard harm table
    python3 score_v8e4.py --registered-only  # the registered sections alone (as first written)
"""
from __future__ import annotations

import numpy as np

import score as SC
from score import CalibRow, Counted, Falsifier, deciding_keys, live, passes  # noqa: F401  (checks.py reads them here)

SEEDS = [14, 15, 16, 17, 18]
ZERO_ARMS = {"es0": "v8e4-es0", "wb0": "v8e4-wb0"}  # near-null arms run on all of 14-18 (job)
COUNTED = {"PF2": Counted("V8E4_PF2_value_direct", (-0.10, 0.06)), "CH2": Counted("V8E4_CH2_choice_contrast", (-0.07, 0.77))}
G1R_PAV_SHIFT = (0.04, 0.12)  # re-stated with COPY_NO_RETRIEVAL on (spent seeds 0-2: +.06 to +.10)
SPECIFICITY = ("G1R_map", "G1R_pap", "G1R_pav", "G4_skip", "B1_test")
PRE_REVIEW = ["AT3", "AT4", "AT5", "B2r", "C4", "EE1", "EE3", "G2", "IL3", "KP-c", "KP-g", "LA", "LF", "N1", "N2", "NW-h",
              "P1", "P3", "P11", "P13", "PS4", "S1", "SL1", "TF", "TG", "TK"]
CALIB = {  # pooled over 14-18: patterns-file keys (V8E*/V8E2_*), then explore_selfconcept rows
    "V8E2_r_sc_pre": (.35, .45), "V8E2_r_sc_pre_within": (.35, .45), "V8E_ach_to_value": (.09, .14),
    "V8E_stab_value": (.31, .42), "V8E_C2_class_support": (.16, .76), "V8E_r_P_value_within_a70": (.18, .29),
    "V8E_value_sd": (.50, .70)}
SC_ROWS = {"DC1_near": (-.03, .10), "DC2_far": (-.15, -.03), "DC2_gap": (.04, .22), "DC3_near_ratio": (-.05, .15),
           "DC3_far_ratio": (-.25, -.05), "DC4_near_minus_far": (.15, .55), "DV1_r_maths_verbal": (.15, .35),
           "BF1_context": (-.35, -.10), "BF2_ratio": (-.70, -.25)}
RE_ROWS = {"RE1": (.08, .20), "RE4_coef": (.35, .65), "RE4_r": (.55, .80)}
DC3_NEAR_MAX = 0.150

SPEC = SC.Spec(
    version="v8e4", seeds=SEEDS, candidate="v8e4", base="base", null="base", null_label="base re-run",
    extra_nulls={"v8e2 null": "v8e2-null"}, zero_arms=ZERO_ARMS, counted=COUNTED, harm_mode="either",
    falsifiers=[
        Falsifier("1", "arm_mean", "Falsifier 1 (w_B = 0 arm, ach → value {value:.3f} > .14): {state}.",
                  arm="v8e4-wb0", key="V8E_ach_to_value", above=.14),
        Falsifier("2", "specificity", f"Falsifier 2 (two-sided; G1R_pav interval {G1R_PAV_SHIFT}): {{state}}: {{notes}}",
                  decides=True, keys=SPECIFICITY, sd=2.0, exempt={"G1R_pav": G1R_PAV_SHIFT})],
    calibration=([CalibRow(k, b, "patterns", k) for k, b in CALIB.items()]
                 + [CalibRow(k, b, "selfconcept", f"year1.observed.{k}", "{:+.3f}") for k, b in SC_ROWS.items()]
                 + [CalibRow(k, b, "selfconcept", f"reciprocal_latent.{k}") for k, b in RE_ROWS.items()]
                 + [CalibRow("P2-SC", (-.05, .25), "selfconcept", "year2.latent.DV1_r_maths_verbal", "{:+.3f}", flag_out=False),
                    CalibRow("DC3 near max", (-np.inf, DC3_NEAR_MAX), "selfconcept", "year1.observed.DC3_near_ratio", show=False)]),
    calibration_held=False,  # the seed-0/pooled calibration record: w_B at its upper bound (PREREGISTRATION)
    sc_tag="v8e4", pre_review=PRE_REVIEW,
    report_keys=["V8E4_PF2_latent_level_control", "V8E4_CH1_value_choice_or", "V8E4_PE1_value_quit_or", "V8E4_PE2_sc_quit_or",
                 "V8E4_PF1_sc_direct", "V8E_r_value_pre", "V8E_r_beta_pre", "V8E_r_effort_pre", "P8_pre_gain"],
    near_null_compare="harmed_set",
    label_adopted="ADOPTED (calibration, no-harm, PF2 and CH2; effort and choice weights unsized)")


def main(standard=True):
    lines, _ = SC.run(SPEC, standard=standard)
    print("\n".join(lines))


if __name__ == "__main__":
    import sys
    main(standard="--registered-only" not in sys.argv)
