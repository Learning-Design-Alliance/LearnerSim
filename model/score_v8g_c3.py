"""
The registered analysis for v8g c3 (the c2 candidate re-run on fresh seeds 57-61 under the gated harm rule; reviews/2026-11-03-v8g-c3-registration.md), the confirmation of the v8f r7 stack with V8E2_PSI 0 (reviews/2026-11-03-v8g-c1-registration.md), written before any seed 57-61 run, as a spec for the standing scorer.
Differences from score_v8f_r7.py: candidate r7 + V8E2_PSI 0 + V8F_CA .30 + V8F_BI .40 (re-fitted at psi 0); DC1 and DC4 calibration
rows on the blind review's re-stated bands, latent readout; shift-gated match at k 2, re-sized off v8f (); a psi .05 near-null arm that decides (standing near-null comparison plus its own self-concept rows); report-only
arm psi30 (the r7 stack) scored under criteria 1-2. The standing scorer's own verdict line is labelled as such; the
registered verdict is written last, into both out/v8g-c3-RESULT.md and out/v8g-c3-RESULT.json ("registered_verdict").

    python3 score_v8g_c3.py
"""
from __future__ import annotations

import json

import numpy as np

import consolidate as C
import score as SC
import targets as T
from score import CalibRow
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)

SEEDS = [57, 58, 59, 60, 61]
DC_ROWS = ("DC1_near", "DC2_far", "DC2_gap", "DC3_near_ratio", "DC3_far_ratio", "DC4_near_minus_far")
RESTATED = {"DC1_near": (-.06, .08), "DC4_near_minus_far": (-.05, .15)}  # blind review, 3 Nov; (latent readout)
K = 2.0  # re-sized off v8f, worst case (floor deciding, 4 statistics, 2 edges) .044 at k 2, .107 at 1.5
SC_KEPT = {k: b for k, b in T.V8F_SC_ROWS.items() if k not in DC_ROWS}
PINNED_NOT_CREDITED = {"C4", "KP-b", "EE1", "EE3", "S1", "P5", "PH"}
_NWH_CASES = [({"NWh_wicked_early": .01, "NWh_wicked_late": -.010, "NWh_flat_late": -.004}, True),
              ({"NWh_wicked_early": .01, "NWh_wicked_late": -.010, "NWh_flat_late": -.006}, False),
              ({"NWh_wicked_early": -.01, "NWh_wicked_late": -.010, "NWh_flat_late": .001}, False)]


def check_pins():
    assert set(SC.NOT_CREDITED) == PINNED_NOT_CREDITED, f"veto set changed since registration: {sorted(SC.NOT_CREDITED)}"
    assert all(C.nwh_check(st) == v for st, v in _NWH_CASES), "NW-h rule changed since registration"
    assert not C.nwh_check_old(_NWH_CASES[0][0]), "old NW-h rule changed"  # the counterfactual still uses it
    assert T.current()["AT4_r"] == (_SB.lit("model/score_v8g_c3.py@37-1"), float("inf")), "AT4 must be the sign check r7 registers"
    assert SPEC.harm_mode == "gated" and SPEC.harm_reference == "harm-reference.json", "c3 registers the gated harm rule"
    assert SC.GATE_K == 1.5 and SC.CARRIED_SHARE == 0.5, "gated rule parameters changed since registration"
    SC.load_harm_reference(SPEC.harm_reference)  # refuses a reference that no longer matches the live statistics
    import hashlib
    assert hashlib.sha256((SC.OUT / SPEC.harm_reference).read_bytes()).hexdigest() == "dbef8d3037bef9ba83b1197488f16db21dc4c91ec0d359ac44d5cad878a4df57", "harm reference changed since registration"
    assert SPEC.match_rule == "shift-gated" and SPEC.match_k == K, "c3 registers the shift-gated H match at k 2"
    dc = {r.label: r for r in SPEC.calibration if r.label in RESTATED}
    assert set(dc) == set(RESTATED), "DC1 and DC4 must be calibration rows"
    assert all(dc[k].band == RESTATED[k] and dc[k].path == f"year1.latent.{k}" for k in RESTATED), "DC rows: re-stated bands, latent"
    assert RESTATED == {"DC1_near": (-.06, .08), "DC4_near_minus_far": (-.05, .15)}, "re-stated bands changed since registration"
    assert SPEC.zero_arms == {"psi .05": "v8g-c3-psi05"} and SPEC.near_null_compare == "verdict+calibration", "near-null arm (psi .05)"
    import world as W
    assert W.V8E2_PSI == 0.30 and W.V8F_CA == 0.25, "world defaults (the r7 stack) changed; the job pins them explicitly"
    assert set(SC_KEPT) == {"DV1_r_maths_verbal", "BF1_context", "BF2_ratio"}, f"self-concept rows changed: {sorted(SC_KEPT)}"


SPEC = SC.Spec(
    version="v8g-c3", seeds=SEEDS, candidate="v8g-c3", base="base-c3h", null="v8e5-null-c3h",
    null_label="v8e5 configuration", extra_nulls={"base": "base-c3h"}, 
    other_arms={"v8e5 null": "v8e5-null-c3h", "mindset off": "v8g-c3-msoff", "r7 stack (psi .30)": "v8g-c3-psi30"}, match_arms={"h30": "v8g-c3-h30", "h78": "v8g-c3-h78"}, counted={}, zero_arms={"psi .05": "v8g-c3-psi05"},
    harm_mode="gated", harm_reference="harm-reference.json", match_rule="shift-gated", match_k=K,
    calibration=([CalibRow(k, b, "patterns", k) for k, b in T.V8F_CALIB.items()]
                 + [CalibRow(k, b, "selfconcept", f"year1.observed.{k}", "{:+.3f}") for k, b in SC_KEPT.items()]
                 + [CalibRow(k, b, "selfconcept", f"year1.latent.{k}", "{:+.3f}") for k, b in RESTATED.items()]
                 + [CalibRow(k, b, "selfconcept", f"reciprocal_latent.{k}") for k, b in T.V8F_RE_ROWS.items()]
                 + [CalibRow("RE2", T.V8F_RE2, "selfconcept", "RE2_observed")]
                 + [CalibRow("P2-SC", T.V8F_P2_SC, "selfconcept", "year2.latent.DV1_r_maths_verbal", "{:+.3f}")]),
    calibration_held=True, sc_tag="v8g-c3", pre_review=[],
    report_keys=["V8E2_r_sc_pre_within", "V8E5_EV1_sc_value_r", "AT3_beta", "AT4_r", "G2_partial", "G3_value", "C4S_bottom",
                 "C4S_gap", "P8_pre_gain", "P13_summer_loss", "P13r_loss_over_gain", "P1_gain_1101b", "N2_bottom",
                 "NWh_wicked_early", "NWh_wicked_late", "NWh_flat_late", "PH_style_intrusive_r", "LC_rho_cr_mid"],
    near_null_compare="verdict+calibration", counterfactual_rules=True,
    label_adopted=("ADOPTED (confirmation; calibration and no-harm only; adopts the V8E2+V8E4+VALUE_UNITS+V8E5 stack with V8F at "
                   "b_V 0, b_I .40, V8E2_PSI 0 and c_A .30 (re-fitted; the c2 candidate re-run on fresh seeds 57-61 and judged by the gated harm rule (c2 failed on AT5 under the count rule)); DC1 and DC4 on the blind "
                   "review's re-stated bands (latent); DC2/DC3 report-only by David's decision; AT4 sign check; shift-gated "
                   "H match at k 2, re-sized off v8f; psi 0 = lower edge of its fitted range 0-.50, chosen after a psi grid on spent seeds against the re-stated DC4 band, judged by the near-null rule with a psi .05 arm; c_A re-fitted at psi 0)"),
    label_not_adopted="NOT ADOPTED")



def dc_report():
    """The six DC rows on both readouts: pooled over the counted seeds, against their old bands and, for DC1 and DC4,
    the re-stated bands they are judged on (latent). DC2 and DC3 are report-only."""
    lines = ["", "## Self-concept DC rows (DC1, DC4 decide on the latent readout; the rest report-only)", "",
             "Old bands were set on the observed readout; on latent rows the \"in old\" column is information only.", "",
             "| Row | readout | pooled | per seed | old band | in old | re-stated band | in re-stated |",
             "|---|---|---|---|---|---|---|---|"]
    sc = [json.loads((SC.OUT / f"explore-selfconcept-v8g-c3-seed{s}.json").read_text()) for s in SEEDS]
    for k in DC_ROWS:
        for ro in ("latent", "observed"):
            v = [d["year1"][ro][k] for d in sc]
            lo, hi = T.V8F_SC_ROWS[k]
            m = float(np.mean(v))
            rs = RESTATED.get(k)
            rtxt = (f"{rs[0]:+.2f} to {rs[1]:+.2f} | {rs[0] <= m <= rs[1]}") if rs else "report-only | —"
            lines.append(f"| {k} | {ro} | {m:+.3f} | {' '.join(f'{x:+.3f}' for x in v)} | {lo:+.2f} to {hi:+.2f} | {lo <= m <= hi} | {rtxt} |")
    return lines


def at4_report():
    """AT4_r per seed and arm against the sign check, the old band and the mindset-off arm."""
    arms = {"base": "base-c3h", "v8g-c3": "v8g-c3", "h30": "v8g-c3-h30", "h78": "v8g-c3-h78", "mindset off": "v8g-c3-msoff",
            "r7 stack (psi .30)": "v8g-c3-psi30"}
    lines = ["", "## AT4 against both rules (report-only)", "",
             _SB.lit("model/score_v8g_c3.py@101-1"), "|---|---|---|---|"]
    for name, tag in arms.items():
        v = [json.loads(C.out_path(tag, s).read_text())["stats"]["AT4_r"] for s in SEEDS]
        lines.append(f"| {name} | {' '.join(f'{x:+.3f}' for x in v)} | {sum(x > 0 for x in v)}/5 | {sum(.05 <= x <= .20 for x in v)}/5 |")
    return lines


def undo_report():
    """Pre-stated before c3's result is read (c1 registration section 3): c3's verdict with each candidate-prompted
    correction undone alone and together, with DC1/DC4 on the observed readout, at r7's k 2, and the r7 stack (psi .30)
    under the same rubric. Report-only: the registered verdict above decides."""
    import dataclasses
    kept = [r for r in SPEC.calibration if r.label not in RESTATED]
    dc_old = [CalibRow(k, b, "selfconcept", f"year1.observed.{k}", "{:+.3f}") for k, b in T.V8F_SC_ROWS.items() if k in DC_ROWS]  # old bands were set on the observed readout
    dc_obs = [CalibRow(k, b, "selfconcept", f"year1.observed.{k}", "{:+.3f}") for k, b in RESTATED.items()]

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
    old3 = dataclasses.replace(SPEC, calibration=kept + dc_old)
    variants = [
        ("#3 undone (all six DC rows calibrated on their old bands)", old3, False),
        ("#4 undone (AT4 on its old band .05-.20)", SPEC, True),
        ("#5 undone (H arms by the outcome match)", dataclasses.replace(SPEC, match_rule="outcome"), False),
        ("#3, #4 and #5 all undone", dataclasses.replace(old3, match_rule="outcome"), True),
        ("DC1 and DC4 on the observed readout", dataclasses.replace(SPEC, calibration=kept + dc_obs), False),
        ("the old harm rule (section10 counts and edges, the rule c2 was judged by)", dataclasses.replace(SPEC, harm_mode="section10", harm_reference=""), False),
        ("the r7 stack (psi .30) under this rubric, criteria 1-2 only (no H arms at psi .30)",
         dataclasses.replace(SPEC, version="v8g-c3-psi30", candidate="v8g-c3-psi30", sc_tag="v8g-c3-psi30", other_arms={},
                             match_arms={}, zero_arms={}, label_adopted="ADOPTABLE ON CRITERIA 1-2 (r7 stack, report-only)"), False),
    ]
    out = ["", "## Counterfactuals (report-only; pre-stated before c3 was read)", ""]
    for name, spec, at4 in variants:
        out.append(f"- {name}: {verdict(spec, at4)}")
    return out


def psi05_selfconcept():
    """The near-null arm's self-concept calibration rows on its own self-concept runs (registered: decides). The
    standing scorer's near-null comparison reads the candidate's self-concept files for every arm, so the rows that
    psi moves (DC1, DC4) are judged here on the arm's own runs."""
    sc = [json.loads((SC.OUT / f"explore-selfconcept-v8g-c3-psi05-seed{s}.json").read_text()) for s in SEEDS]
    rows = [r for r in SPEC.calibration if r.source == "selfconcept"]
    out, ok_all = [], True
    for r in rows:
        m = float(np.mean([SC._get(d, r.path) for d in sc]))
        ok = r.band[0] <= m <= r.band[1]
        ok_all &= ok
        out.append(f"{r.label} {m:+.3f}{'' if ok else ' OUT'}")
    return ok_all, ["", f"## Near-null arm (psi .05): self-concept rows on its own runs (decides): {'all in band' if ok_all else 'a row fails'}",
                    "", "; ".join(out)]


def main(standard=True):
    check_pins()
    lines, res = SC.run(SPEC, standard=standard)
    ok05, l05 = psi05_selfconcept()
    final = res["adopted"] and ok05
    head = ["", f"**Registered verdict (standing scorer and the near-null arm's self-concept rows): "
                f"{SPEC.label_adopted if final else SPEC.label_not_adopted}.**"]
    lines = [ln.replace("**Verdict:", "**Standing scorer's verdict (criteria 1-3 and the near-null patterns comparison; not the registered verdict):", 1)
             if ln.startswith("**Verdict") else ln for ln in lines]
    extra = l05 + dc_report() + at4_report() + undo_report() + head
    print("\n".join(lines + extra))
    if standard:
        md = SC.OUT / "v8g-c3-RESULT.md"
        txt = md.read_text().replace("**Verdict:", "**Standing scorer's verdict (criteria 1-3 and the near-null patterns comparison; not the registered verdict):", 1)
        md.write_text(txt + "\n".join(extra) + "\n")
        js = SC.OUT / "v8g-c3-RESULT.json"
        d = json.loads(js.read_text())
        d["registered_verdict"] = SPEC.label_adopted if final else SPEC.label_not_adopted
        d["registered_adopted"] = bool(final)
        d["psi05_selfconcept_ok"] = bool(ok05)
        js.write_text(json.dumps(d, indent=1) + "\n")


if __name__ == "__main__":
    import sys
    main(standard="--registered-only" not in sys.argv)
