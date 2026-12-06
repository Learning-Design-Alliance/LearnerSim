"""
The registered analysis for v8h (reviews/2026-11-04-v8h-registration.md): the next registration (rig 3b pre-flight check),
written before any v8h run, as a spec for the standing scorer.

Candidate: the c2 value stack + GAME_HARD 2 + GAME_BASE -6.25 (the vpre base) + OBS_2PL + the goal ->
harvesting cut, with the staged target corrections applied in memory by `apply_staged()` (never written into
targets.py, so every past scorer re-scores unchanged):
- staged_check.overlay: STAGED_ESTIMAND_1, STAGED_MAPPING_1's sign bands for LF_rt and IL1_d1,
  STAGED_OFF_AGE_1's LC_rho sign band (on LC_rho_cr_mid, HARNESS_1104), report-only keys;
- targets.STAGED_GRADES_1 (re-derived bands): AT4_r [[sealed], [sealed]] and IL1_d1 [[sealed], [sealed]]; AT5_d stays report-only
  (its harness change is not built);
- the value-harness key: calibration row V8E_r_value_pre reads V8E_r_value_pre_gc4 on (.168, .271) (STAGED_PATH_1);
- the registry overlay: a clause whose band was re-derived (band_task) has its adequacy and role recomputed on the
  applied band, so AT4_r's firm dir clause becomes an acceptance clause (counts it).
Deferred (registration file s1): C1/C2 iAFM (agent not finished), AT5_d, the rows.

    python3 score_v8h.py                      # counted seeds (only after a clean GO and the review)
    python3 score.py --go score_v8h --seeds 0,1,2,3,4      # the spent-seed GO pass
    python3 score_v8h.py --stage-a 0,1,2,3,4  # stage A of the GO pass (base, candidate, self-concept; s3 of the file)
"""
from __future__ import annotations

import copy
import dataclasses
import hashlib
import json
import sys

import numpy as np

import score as SC
import staged_check as SCK
import target_grades as TG
import target_registry as TR
import targets as T
from score import CalibRow, Counted
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)

COUNTED_SEEDS = [62, 63, 64, 65, 66]  # the next unspent five (every seed 0-61 has output on disk)
DC_ROWS_RESTATED = {"DC1_near": (-.06, .08), "DC4_near_minus_far": (-.05, .15)}  # latent readout
K = 2.0  # shift-gated H match
HARM_REF = "harm-reference-v8h.json"
DEFERRED_KEYS = {"IAFM_theta_below_mastery", "IAFM_theta", "IAFM_delta_positive", "IAFM_delta"}  # not ready
MEMORY_ENSEMBLE = SC.OUT.parent / "traces" / "memory_ensemble.json"

_APPLIED = {}


def apply_staged():
    """Apply the staged corrections in memory (idempotent). Returns the record of what moved."""
    if _APPLIED:
        return _APPLIED
    band, ro, item, note = SCK.overlay()
    cal = dict(T.V8F_CALIB)
    corrected, calib = {}, {}
    for k, b in band.items():
        if k in cal:
            calib[k] = tuple(b)
        else:
            corrected[k] = tuple(b)
    for k, b in T.STAGED_GRADES_1.items():
        if k in ro:  # AT5_d: report-only until its harness change is built
            continue
        corrected[k] = tuple(b)
    T.CORRECTED.update(corrected)
    for k in ro:
        T.STAT_IN_DOUBT[k] = "staged report-only (v8h): " + note.get(k, "")
    T._CURRENT = None
    _APPLIED.update({"corrected": corrected, "calibration": calib, "report_only": sorted(ro),
                     "deferred": {"AT5_d": _SB.lit("model/score_v8h.py@69-1"),
                                  "IAFM_*": ": harness floor not finished; HARNESS_IAFM off",
                                  "rows": "no staged check on spent seeds; sign-only pass rules need code"}})
    return _APPLIED


_REG_LOAD = TR.load


def staged_registry(path=TR.REGISTRY):
    """targets.yaml with every re-derived band task whose band this registration applies made the clause's band: its
    adequacy and role recomputed by target_grades, nothing else changed."""
    reg = copy.deepcopy(_REG_LOAD(path))
    applied = {k: b for k, b in T.STAGED_GRADES_1.items() if k in (_APPLIED.get("corrected") or {})}
    for k, e in TR.entries(reg).items():
        if k not in applied:
            continue
        for c in e.get("clauses") or []:
            bt = c.get("band_task") if isinstance(c, dict) else None
            if isinstance(bt, dict) and bt.get("status") == "re-derived" and tuple(bt.get("band") or ()) == applied[k]:
                c["band_adequacy"] = TG.band_adequacy(k, c["id"], applied[k])
                c["role"] = TG.clause_role(c["grade"], c["band_adequacy"])
    return reg


def held_out_counted():
    """Every held-out row with a band under the overlay, as a counted test (rule band, 4 of 5, null first). The registry
    and grading decide which are counted (apply_target_registry)."""
    cur = T.current()
    ents = TR.entries(_REG_LOAD())
    out = {}
    for k, e in sorted(ents.items()):
        if e.get("role") != "held-out" or k in DEFERRED_KEYS or k not in cur or k in T.STAT_IN_DOUBT:
            continue
        if k == "LC_rho":  # staged: LC is read on LC_rho_cr_mid (HARNESS_1104), which has no registry entry; reported
            continue
        out[k] = Counted(key=k, band=tuple(cur[k]), rule="band", k=4, direction=1)
    return out


def build_spec(seeds=COUNTED_SEEDS):
    apply_staged()
    cal = dict(T.V8F_CALIB)
    cal.update(_APPLIED["calibration"])
    sc_kept = {k: b for k, b in T.V8F_SC_ROWS.items() if k in ("DV1_r_maths_verbal", "BF1_context", "BF2_ratio")}
    rows = ([CalibRow(k, b, "patterns", "V8E_r_value_pre_gc4" if k == "V8E_r_value_pre" else k) for k, b in cal.items()]
            + [CalibRow(k, b, "selfconcept", f"year1.observed.{k}", "{:+.3f}") for k, b in sc_kept.items()]
            + [CalibRow(k, b, "selfconcept", f"year1.latent.{k}", "{:+.3f}") for k, b in DC_ROWS_RESTATED.items()]
            + [CalibRow(k, b, "selfconcept", f"reciprocal_latent.{k}") for k, b in T.V8F_RE_ROWS.items()]
            + [CalibRow("RE2", T.V8F_RE2, "selfconcept", "RE2_observed")]
            + [CalibRow("P2-SC", T.V8F_P2_SC, "selfconcept", "year2.latent.DV1_r_maths_verbal", "{:+.3f}")])
    return SC.Spec(
        version="v8h", seeds=list(seeds), candidate="v8h", base="base-v8h", null="base-v8h", null_label="base re-run",
        zero_arms={"psi .05": "v8h-psi05"}, match_arms={"h30": "v8h-h30", "h78": "v8h-h78"},
        counted=held_out_counted(), calibration=rows, calibration_held=True, sc_tag="v8h",
        harm_mode="gated", harm_reference=HARM_REF, match_rule="shift-gated", match_k=K,
        near_null_compare="verdict+calibration", counterfactual_rules=False,
        target_registry=True, fits=("GAME_BASE", "V8F_CA", "V8F_BI", "V8E2_PSI"), graded_scoring=True,
        report_keys=["AT5_d", "AT3_quit", "IL1_d1", "IL1_d30", "IL3_high", "IL3_low", "G1R_pap", "G2_partial", "G2_share",
                     "N2_bottom", "LC_rho_cr_mid", "V8E_r_value_pre", "V8E_r_value_pre_exp", "LF_rt"],
        label_adopted=("ADOPTED (v8h: the c2 value stack + GAME_HARD 2 + GAME_BASE -6.25 + OBS_2PL + the goal -> "
                       "harvesting cut, with the staged estimand-audit, value-harness, LC, IL1 and re-derived AT4/IL1 bands; "
                       "graded scoring)"),
        label_not_adopted="NOT ADOPTED")


def ensure_harm_reference():
    """The c3 reference no longer matches the overlay (live set and bands), so this registration rebuilds it under the
    overlay from the same pooled base runs (score.HARM_REFERENCE_TAGS, seeds 32-56) and pins it by its sha256."""
    apply_staged()
    return SC.ensure_harm_reference_file(SC.OUT / HARM_REF)


def memory_flags(keys):
    """Report-only: which of these rows depend on the memory choice beyond seed noise (memory ensemble band)."""
    d = json.loads(MEMORY_ENSEMBLE.read_text())
    dep = set(d.get("depends_beyond_noise", []))
    return sorted(k for k in keys if k in dep)


def il3_report(seeds, tag="v8h"):
    """: IL3 has no valid null check yet (item il3-null), so it is printed, never credited."""
    v = []
    for s in seeds:
        st = SC.stats(tag, s)["stats"]
        v.append(bool(st["IL3_high"] > st["IL3_low"]))
    return [f"IL3: full rule IL3_high > IL3_low {sum(v)}/{len(v)}; reduced rule: none defined, no null check "
            f"(item il3-null), so IL3 is printed and not credited on any seed."]


TR.load = staged_registry  # the registry overlay is what apply_target_registry and graded_not_counted read
SPEC = build_spec()
HARM_REF_SHA = ensure_harm_reference()


def stage_a(seeds):
    """Stage A of the spent-seed pass (registration s3): base, candidate and its self-concept file only. Calibration rows
    and counted tests, with the GO margin; any row out of its band makes the pass NO-GO whatever the other arms show."""
    spec = dataclasses.replace(SPEC, seeds=list(seeds), zero_arms={}, match_arms={}, spent_screen=True,
                               version="v8h-go-spent-stageA")
    lines, summ = SC.run(spec, standard=False, write=False)
    return lines, summ, spec


def main(argv):
    sha = HARM_REF_SHA
    print(f"harm reference {HARM_REF} sha256 {sha}")
    if "--stage-a" in argv:
        seeds = [int(x) for x in argv[argv.index("--stage-a") + 1].split(",")]
        bad = [s for s in seeds if s not in SC.IL1_SPENT_SEEDS]
        if bad:
            print(f"refused: seeds {bad} are not spent")
            return 1
        lines, summ, spec = stage_a(seeds)
        cal_keys = [r.path for r in spec.calibration if r.source == "patterns"]
        extra = ["", "## Memory band (report-only)",
                 "Rows depending on the memory choice beyond noise: "
                 + (", ".join(memory_flags(cal_keys + [t.key for t in SPEC.counted.values()])) or "none"),
                 "", "## IL3"] + il3_report(seeds)
        txt = "\n".join(lines + extra)
        (SC.OUT / "v8h-go-stageA.md").write_text(txt + "\n")
        print(txt)
        print("STAGE A:", summ.get("go"))
        return 0
    lines, summ = SC.run(SPEC)
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
