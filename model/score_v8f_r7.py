"""
The registered analysis for v8f r7 (r6 redrafted: the shift-gated H match, David 3 Nov; AT4 a sign check) (reviews/2026-11-03-v8f-r7-registration.md), written before any seed 42-46 run, as a
spec for the standing scorer. Differences from score_v8f.py (r3): b_V 0 and b_I .25 in the candidate; no zero arm
(b_V is at its natural zero); the six dimensional-comparison self-concept rows report-only (David, 4 Nov, option 1),
printed against their old bands; HARNESS_1104 on; veto set {C4, KP-b, EE1, EE3, S1, P5, PH}. Writes out/v8f-r7-RESULT.md.

    python3 score_v8f_r7.py
"""
from __future__ import annotations

import json

import numpy as np

import consolidate as C
import score as SC
import targets as T
from score import CalibRow
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)

SEEDS = [42, 43, 44, 45, 46]
DC_ROWS = ("DC1_near", "DC2_far", "DC2_gap", "DC3_near_ratio", "DC3_far_ratio", "DC4_near_minus_far")
SC_KEPT = {k: b for k, b in T.V8F_SC_ROWS.items() if k not in DC_ROWS}
PINNED_NOT_CREDITED = {"C4", "KP-b", "EE1", "EE3", "S1", "P5", "PH"}
_NWH_CASES = [({"NWh_wicked_early": .01, "NWh_wicked_late": -.010, "NWh_flat_late": -.004}, True),
              ({"NWh_wicked_early": .01, "NWh_wicked_late": -.010, "NWh_flat_late": -.006}, False),
              ({"NWh_wicked_early": -.01, "NWh_wicked_late": -.010, "NWh_flat_late": .001}, False)]


def check_pins():
    assert set(SC.NOT_CREDITED) == PINNED_NOT_CREDITED, f"veto set changed since registration: {sorted(SC.NOT_CREDITED)}"
    assert all(C.nwh_check(st) == v for st, v in _NWH_CASES), "NW-h rule changed since registration"
    assert not C.nwh_check_old(_NWH_CASES[0][0]), "old NW-h rule changed"  # the counterfactual still uses it
    assert T.current()["AT4_r"] == (_SB.lit("model/score_v8f_r7.py@34-1"), float("inf")), "AT4 must be the sign check r7 registers"
    assert SPEC.match_rule == "shift-gated" and SPEC.match_k == 2.0, "r7 registers the shift-gated H match at 2 SDs"
    assert set(SC_KEPT) == {"DV1_r_maths_verbal", "BF1_context", "BF2_ratio"}, f"self-concept rows changed: {sorted(SC_KEPT)}"


SPEC = SC.Spec(
    version="v8f-r7", seeds=SEEDS, candidate="v8f-r7", base="base-r7h", null="v8e5-null-r7h",
    null_label="v8e5 configuration", extra_nulls={"base": "base-r7h"}, zero_arms={},
    other_arms={"v8e5 null": "v8e5-null-r7h", "mindset off": "v8f-r7-msoff"}, match_arms={"h30": "v8f-r7-h30", "h78": "v8f-r7-h78"}, counted={},
    harm_mode="section10", match_rule="shift-gated", match_k=2.0,
    calibration=([CalibRow(k, b, "patterns", k) for k, b in T.V8F_CALIB.items()]
                 + [CalibRow(k, b, "selfconcept", f"year1.observed.{k}", "{:+.3f}") for k, b in SC_KEPT.items()]
                 + [CalibRow(k, b, "selfconcept", f"reciprocal_latent.{k}") for k, b in T.V8F_RE_ROWS.items()]
                 + [CalibRow("RE2", T.V8F_RE2, "selfconcept", "RE2_observed")]
                 + [CalibRow("P2-SC", T.V8F_P2_SC, "selfconcept", "year2.latent.DV1_r_maths_verbal", "{:+.3f}")]),
    calibration_held=True, sc_tag="v8f-r7", pre_review=[],
    report_keys=["V8E2_r_sc_pre_within", "V8E5_EV1_sc_value_r", "AT3_beta", "AT4_r", "G2_partial", "G3_value", "C4S_bottom",
                 "C4S_gap", "P8_pre_gain", "P13_summer_loss", "P13r_loss_over_gain", "P1_gain_1101b", "N2_bottom",
                 "NWh_wicked_early", "NWh_wicked_late", "NWh_flat_late", "PH_style_intrusive_r", "LC_rho_cr_mid"],
    near_null_compare="verdict", counterfactual_rules=True,
    label_adopted=("PROVISIONAL ADOPTION under a rubric revised in response to this candidate (DC rows, AT4, H match; reviews/2026-11-03-v8f-correction-sequence-review.md): ADOPTED (calibration and no-harm only; adopts the V8E2+V8E4+VALUE_UNITS+V8E5 stack with V8F at b_V 0, "
                   "b_I .25; makes no claim about dimensional comparison: the DC rows are report-only by David's decision, "
                   "corrections prompted by r5 serving its redraft (DC rows, AT4 sign check; PROCESS section 10 departures decided by the project lead); "
                   "adoptable only under post-exploration corrections; counterfactual expected NOT ADOPTED: C4 harm on the "
                   "screen, DC3 near over its old band); AT4 judged by a sign check (David 3 Nov); H arms judged by the shift-gated match (David 3 Nov)"),
    label_not_adopted="NOT ADOPTED")


RESTATED = {"DC1_near": (-.06, .08), "DC4_near_minus_far": (-.05, .15)}  # blind review, 4 Nov (DC4 latent; observed ~ .85x)


def dc_report(counterfactual_text):
    """The six DC rows, report-only (David, 3 Nov, option 1): pooled over the counted seeds against their old bands and, where the
    blind review re-stated one, against that too. Review B1: the counterfactual is re-stated with the DC rows at
    their old bands, since the standing scorer's counterfactual reads only the kept calibration rows."""
    lines = ["", "## Self-concept DC rows (report-only; David 4 Nov, option 1)", "",
             "| Row | pooled | per seed | old band | in old band | re-stated band (blind review) | in re-stated |",
             "|---|---|---|---|---|---|---|"]
    sc = [json.loads((SC.OUT / f"explore-selfconcept-v8f-r7-seed{s}.json").read_text()) for s in SEEDS]
    old_ok = True
    for k in DC_ROWS:
        v = [d["year1"]["observed"][k] for d in sc]
        lo, hi = T.V8F_SC_ROWS[k]
        m = float(np.mean(v))
        ok = lo <= m <= hi
        old_ok &= ok
        rs = RESTATED.get(k)
        rtxt = (f"{rs[0]:+.2f} to {rs[1]:+.2f} | {rs[0] <= m <= rs[1]}") if rs else "report-only | —"
        lines.append(f"| {k} | {m:+.3f} | {' '.join(f'{x:+.3f}' for x in v)} | {lo:+.2f} to {hi:+.2f} | {ok} | {rtxt} |")
    lines += ["", f"**Counterfactual with the DC rows at their old bands (review B1):** "
              f"{'NOT ADOPTED (a DC row fails its old band)' if not old_ok else counterfactual_text}"]
    return lines


def at4_report():
    """AT4_r per seed and arm against the sign check, the old band and the mindset-off arm (registration §2)."""
    arms = {"base": "base-r7h", "v8f-r7": "v8f-r7", "h30": "v8f-r7-h30", "h78": "v8f-r7-h78", "mindset off": "v8f-r7-msoff"}
    lines = ["", "## AT4 against both rules (report-only)", "",
             _SB.lit("model/score_v8f_r7.py@91-1"), "|---|---|---|---|"]
    for name, tag in arms.items():
        v = [json.loads(C.out_path(tag, s).read_text())["stats"]["AT4_r"] for s in SEEDS]
        lines.append(f"| {name} | {' '.join(f'{x:+.3f}' for x in v)} | {sum(x > 0 for x in v)}/5 | {sum(.05 <= x <= .20 for x in v)}/5 |")
    return lines


def undo_report():
    """Pre-stated before r7's result was read (correction-sequence reviews, 3 Nov): r7's verdict with corrections #3 (DC
    rows report-only), #4 (AT4 sign check) and #5 (shift-gated H match) each undone alone and all together, and with
    the DC rows under the blind review's re-stated bands. Report-only: the registered verdict above decides."""
    import dataclasses
    dc_all = ([CalibRow(k, b, "selfconcept", f"year1.observed.{k}", "{:+.3f}") for k, b in T.V8F_SC_ROWS.items() if k in DC_ROWS])
    dc_restated = [CalibRow(k, RESTATED[k], "selfconcept", f"year1.observed.{k}", "{:+.3f}") for k in RESTATED]

    def verdict(spec, at4_old=False):
        saved = T.CORRECTED.get("AT4_r")
        try:
            if at4_old:
                T.CORRECTED.pop("AT4_r", None)
            lines, _ = SC.run(spec, standard=False, write=False)
        finally:
            if saved is not None:
                T.CORRECTED["AT4_r"] = saved
        return next((ln for ln in lines if ln.startswith("**Verdict")), "verdict not found")
    variants = [
        ("#3 undone (DC rows calibrated on their old bands)", dataclasses.replace(SPEC, calibration=SPEC.calibration + dc_all), False),
        ("#4 undone (AT4 on its old band .05-.20)", SPEC, True),
        ("#5 undone (H arms by the outcome match)", dataclasses.replace(SPEC, match_rule="outcome"), False),
        ("#3, #4 and #5 all undone", dataclasses.replace(SPEC, calibration=SPEC.calibration + dc_all, match_rule="outcome"), True),
        ("DC1 and DC4 on the blind review's re-stated bands", dataclasses.replace(SPEC, calibration=SPEC.calibration + dc_restated), False),
    ]
    out = ["", "## Verdicts with the candidate-prompted corrections undone (report-only; pre-stated before r7 was read)", ""]
    for name, spec, at4 in variants:
        out.append(f"- {name}: {verdict(spec, at4)[:160]}")
    return out


def main(standard=True):
    check_pins()
    lines, res = SC.run(SPEC, standard=standard)
    cf = next((ln for ln in lines if "ounterfactual" in ln), "as the scorer's counterfactual above")
    extra = dc_report(cf.strip()) + at4_report() + undo_report()
    print("\n".join(lines + extra))
    with open(SC.OUT / "v8f-r7-RESULT.md", "a") as f:
        f.write("\n".join(extra) + "\n")


if __name__ == "__main__":
    import sys
    main(standard="--registered-only" not in sys.argv)
