"""
The registered analysis for v8f, redraft r3 on the current base (reviews/2026-11-02-v8f-r3-registration.md, after the
re-review reviews/2026-11-02-v8f-rereview.md; first registration reviews/2026-11-01-v8f-registration.md), written
before any seed 32-36 run, as a spec for the standing scorer. t = 0: the verdict is calibration replication pooled over
32-36 and no-harm (section10), with
  - the near-null zero arm bv0 compared on verdict AND pooled patterns calibration rows (re-review B2);
  - the H 30 / 78 arms matched on the no-harm outcome (deciding); their calibration flips named in the label (B3);
  - the counterfactual verdict under the rules before the 2026-11-02 corrections printed beside it (B1, M2);
  - the veto set and NW-h rule pinned (M1): the scorer stops if either differs from the registration's.
The v8e5 configuration is the attribution null (harm table reported, m4). Bands live in targets.py (V8F_*).
Writes out/v8f-RESULT.md (and .json).

    python3 score_v8f.py
"""
from __future__ import annotations

import numpy as np

import consolidate as C
import score as SC
import targets as T
from score import CalibRow

SEEDS = [32, 33, 34, 35, 36]  # fixed (re-review m7: no environment override)
CALIB, SC_ROWS, RE_ROWS = T.V8F_CALIB, T.V8F_SC_ROWS, T.V8F_RE_ROWS

# Pinned by the r3 registration (re-review M1): the veto set and the NW-h rule at registration.
PINNED_NOT_CREDITED = {"C4", "KP-b", "EE1", "EE3", "S1"}
_NWH_CASES = [({"NWh_wicked_early": .01, "NWh_wicked_late": -.010, "NWh_flat_late": -.004}, True),
              ({"NWh_wicked_early": .01, "NWh_wicked_late": -.010, "NWh_flat_late": -.006}, False),
              ({"NWh_wicked_early": -.01, "NWh_wicked_late": -.010, "NWh_flat_late": .001}, False)]


def check_pins():
    assert set(SC.NOT_CREDITED) == PINNED_NOT_CREDITED, f"veto set changed since registration: {sorted(SC.NOT_CREDITED)}"
    assert all(C.nwh_check(st) == v for st, v in _NWH_CASES), "NW-h rule changed since registration"
    assert not C.nwh_check_old(_NWH_CASES[0][0]), "old NW-h rule changed"


SPEC = SC.Spec(
    version="v8f", seeds=SEEDS, candidate="v8f", base="base", null="v8e5-null", null_label="v8e5 configuration",
    extra_nulls={"base": "base"}, zero_arms={"bv0": "v8f-bv0"}, other_arms={"v8e5 null": "v8e5-null"},
    match_arms={"h30": "v8f-h30", "h78": "v8f-h78"}, counted={}, harm_mode="section10",
    calibration=([CalibRow(k, b, "patterns", k) for k, b in CALIB.items()]
                 + [CalibRow(k, b, "selfconcept", f"year1.observed.{k}", "{:+.3f}") for k, b in SC_ROWS.items()]
                 + [CalibRow(k, b, "selfconcept", f"reciprocal_latent.{k}") for k, b in RE_ROWS.items()]
                 + [CalibRow("RE2", T.V8F_RE2, "selfconcept", "RE2_observed")]
                 + [CalibRow("P2-SC", T.V8F_P2_SC, "selfconcept", "year2.latent.DV1_r_maths_verbal", "{:+.3f}")]),
    calibration_held=True,
    sc_tag="v8f", pre_review=[],
    report_keys=["V8E2_r_sc_pre_within", "V8E5_EV1_sc_value_r", "V8E_ach_to_value_ab", "V8E5_HT1_volume_post_r",
                 "V8E5_r_volume_pi", "AT4_r", "G2_partial", "G3_value", "C4S_bottom", "C4S_gap", "P8_pre_gain",
                 "P13_summer_loss", "P1_gain_1101b", "KPbT_weak_n", "KPbT_strong", "KPc_l1", "KPc_ratio",
                 "NWh_wicked_early", "NWh_wicked_late", "NWh_flat_late", "N2_bottom"],
    near_null_compare="verdict+calibration", counterfactual_rules=True,
    label_adopted=("ADOPTED (calibration and no-harm only; adopts the V8E2+V8E4+VALUE_UNITS+V8E5 stack with V8F; two "
                   "mechanism amendments after HM misses; adoptable only under three post-exploration corrections, "
                   "C4/KP-b not credited and NW-h corrected; counterfactual under the registered rules: NOT ADOPTED)"),
    label_not_adopted="NOT ADOPTED")


def main(standard=True):
    check_pins()
    lines, _ = SC.run(SPEC, standard=standard)
    print("\n".join(lines))


if __name__ == "__main__":
    import sys
    main(standard="--registered-only" not in sys.argv)
