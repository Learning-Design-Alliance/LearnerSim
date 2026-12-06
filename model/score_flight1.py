"""
The registered analysis for flight 1's pre-flight check (rig 3b), scoped to flight 1:
reviews/2026-11-05-flight1-preflight.md, written before any run of this candidate.

Candidate: the v8h stack unchanged (the c2 value stack + GAME_HARD 2 + GAME_BASE -6.25 + OBS_2PL + the goal ->
harvesting cut; value constants at their current values, nothing staged from the value re-fit), plus every staged
fix that touches a flight-critical row, applied in memory (never written into targets.py):
- staged_check.overlay: STAGED_ESTIMAND_1, STAGED_MAPPING_1's sign bands for LF_rt and IL1_d1,
  STAGED_OFF_AGE_1's LC sign band on LC_rho_cr_mid (HARNESS_1104);
- IL1_d1's re-derived band [[sealed], [sealed]] (targets.STAGED_GRADES_1, reviews/2026-11-05-blind-bands-IL1-LF.yaml). AT4_r's
  re-derived band is NOT applied (AT4_r stays on its sign band, fit-only, not counted); AT5_d stays report-only;
- HARNESS_P8REL = 1, P8 counted on P8_pre_post_dis against the blind band [[sealed], [sealed]]
  (reviews/2026-11-05-blind-band-P8.yaml); the observed P8_pre_post is printed with its counterfactual;
- HARNESS_IAFM = 1: C1 and C2 (targets.STAGED_HELDOUT_1) as held-out tests; their null-first condition is the
  floor's null worlds (out/audit/iafm-floor.json F4, F5), not the base re-run (FloorNullBand below);
- graded scoring and the registry; report-only role for V8E5_effort_on_value_given_sc;
- W1_INDEP_SITTING = 1 is the estimator harness's setting (estimator_recovery.py, default 1); no simulator run reads it.

Scope: the GO rows and the counted verdict read only the GATED rows: rows owned by a mechanism in flight 1's
computed cone (flight_readiness.compute -> flights[next-answers].cone; a row's owners are the mechanisms whose held-out
test it is (model-map, via held-out) and the mechanisms owning a constant fitted on it), plus the rows adopted for
flight 1 by decision (C1/C2). Every other row (value and motivation) is printed report-only; harm is checked on
every carried pattern (gated harm, no-veto set), so a value or motivation row can block by harm only.

    python3 score_flight1.py --gated                       # print the gated set computed from the cones (no run read)
    python3 score_flight1.py --stage-a 0,1,2,3,4           # stage A of the spent-seed GO pass
    python3 score.py --go score_flight1 --seeds 0,1,2,3,4  # the GO pass, after stage B
    python3 score_flight1.py --cross-rival 0,1,2,3,4       # stage C (after a clean GO only): dry run, decides nothing
    python3 score_flight1.py                               # counted seeds 62-66 (only after a clean GO and the review)
"""
from __future__ import annotations

import collections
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

COUNTED_SEEDS = [62, 63, 64, 65, 66]  # reserved, unspent (work queue; the v8h registration left them unspent)
# Attempt 2 (registration amendment of 5 Nov): the candidate adds OCC_SD 0.32 (sourced, soft); C1/C2 read the
# re-derived direction bands now in targets.STAGED_HELDOUT_1. Attempt 1's scorer is this file at an earlier commit.
ATTEMPT = 2
CAND = "f1occ"     # attempt 1: "f1"
BASE = "base-f1"   # unchanged: the base carries no candidate switch; its attempt-1 runs (seeds 0-4) are reused
OCC_SD = 0.32
CANDIDATE_SWITCHES = ("V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8F_CA=0.30,GAME_HARD=2.0,"
                      "GAME_BASE=-6.25,OBS_2PL=1,HARV_MAP=0.0,HARV_PAP=0.0,V8E2_PSI=0.0,OCC_SD=0.32")
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
CANDIDATE_FIXES = _SB.restore("model/score_flight1.py:CANDIDATE_FIXES", {  # BASE-FAIL bookkeeping (review condition (c), 5 Nov): what in the candidate aims at each row
    "P8_pre_post_dis": "OCC_SD N: occasion error, sourced blind",
    "V8E_r_effort_pre": "the value stack (V8E/V8F switches): a calibration row of it (tuned by V8F_AV/V8F_BI/V8F_BV)",
    "V8F_TE1_r_effort_score": "the value stack (V8E/V8F switches): a calibration row of it (tuned by V8F_AV/V8F_BI/V8F_BV)",
    "V8F_TE3_effort_given_sc": "the value stack (V8E/V8F switches): a calibration row of it (tuned by V8F_AV/V8F_BI/V8F_BV)",
    "V8E4_PF2_value_direct": "the value stack (V8E/V8F switches): a calibration row of it (tuned by V8F_BV)",
})
ATTEMPT1_BANDS = _SB.restore("model/score_flight1.py:ATTEMPT1_BANDS", {})
OCC_CHECK_BAND = (0.03, 0.08)  # the same-day vs one-week retest drop, read before any GO pass
DC_ROWS_RESTATED = {"DC1_near": (-.06, .08), "DC4_near_minus_far": (-.05, .15)}  # latent readout (as v8h)
K = 2.0
HARM_REF = "harm-reference-f1.json"
P8_BLIND_BAND = (0.872, 0.922)  # reviews/2026-11-05-blind-band-P8.yaml (blind; disattenuated scale)
MOTIVATION = {"value-achievement", "goals-behaviour", "belonging-identity", "self-concept-comparison"}
FLIGHT1_BY_DECISION = {"IAFM_theta_below_mastery": "the firm-target ruling of 4 Nov 2026", "IAFM_theta": "the firm-target ruling of 4 Nov 2026", "IAFM_delta_positive": "the firm-target ruling of 4 Nov 2026",
                       "IAFM_delta": "the firm-target ruling of 4 Nov 2026"}
REPORT_ONLY_BY_DECISION = {"V8E5_effort_on_value_given_sc": "(Grade 9 source read on readouts)"}
FLIGHT1_PROXIES = ["LF_rt", "LC_rho_cr_mid", "P5_item_repeat", "IL1_d1"]  # flight.yaml next-answers (LC on its midrank key)
MEMORY_RIVALS = {"r1": "MEM_FLOOR=2 MEM_C=1", "r2": "MEM_SAV=1 SAV_K=1", "r3": "MEM_INTF=1 INTF_WG=1"}  # env, as memory_ensemble


class FloorNullBand(tuple):
    """A counted band whose null-first condition is met by the detection floor's null worlds (iafm-floor.json: F4 no
    learning fails C2 dir, F5 mastery fails C1 dir), not by the base re-run, which carries the same learning mechanism and
    is no null world for these clauses. score.counted_rule is wrapped to read such a band with use_null=False."""


_counted_rule = SC.counted_rule


def _counted_rule_f1(c, n, band, rule="band", k=4, direction=1, use_null=True, **kw):
    if isinstance(band, FloorNullBand):
        use_null = False
    return _counted_rule(c, n, tuple(band), rule, k, direction, use_null=use_null, **kw)


SC.counted_rule = _counted_rule_f1
# `python3 score.py --go score_flight1` runs score.py as __main__, a second copy of the module that imports this one: the
# wrapper must reach that copy's run() too, or the C1/C2 null rule silently reverts to the base re-run (found 5 Nov in
# attempt 2's stage B: --go read NO-GO on C1's null-first rule while the same spec scored in-process read GO).
_main = sys.modules.get("__main__")
if _main is not None and _main is not SC and getattr(_main, "counted_rule", None) is not None and hasattr(_main, "Spec"):
    _main.counted_rule = _counted_rule_f1


def gated_rows():
    """{row: owners in the cone} for the gated rows, and {row: why} for the report-only ones, from the computed cone."""
    import flight_readiness as FR
    g = FR.gather()
    c = FR.compute(g)
    f1 = next(f for f in c["flights"] if f["id"] == "next-answers")
    cone = set(f1["cone"])
    crit = sorted(r["subsystem"] for r in f1["roles"] if r["role"] != "not needed")
    own_const = collections.defaultdict(set)
    for mid, m in g["mechs"].items():
        for cn in (m["certainty"].get("support") or {}).get("constant_names") or []:
            own_const[cn].add(mid)
    own = collections.defaultdict(set)
    for l in g["mm"]["mechanism_target_links"]:
        if l["via"] == "held-out":
            own[l["target"]].add(l["mechanism"])
    for k, cs in g["tuned_by"].items():
        for cn in cs:
            own[k] |= own_const.get(cn, set())
    ents = g["ents"]
    rows = sorted({k for k, e in ents.items() if e.get("role") == "held-out"} | set(T.V8F_CALIB) | set(T.V8F_SC_ROWS)
                  | set(T.V8F_RE_ROWS) | {"RE2", "P2-SC"})
    gated, report = {}, {}
    for k in rows:
        if k in REPORT_ONLY_BY_DECISION:
            report[k] = "report-only by decision: " + REPORT_ONLY_BY_DECISION[k]
        elif own[k] & cone:
            gated[k] = sorted(own[k] & cone)
        elif k in FLIGHT1_BY_DECISION:
            gated[k] = ["adopted for flight 1 by " + FLIGHT1_BY_DECISION[k]]
        else:
            report[k] = ("owned by motivation only: " + ", ".join(sorted(own[k])) if own[k] and own[k] <= MOTIVATION
                         else "owners outside the cone: " + (", ".join(sorted(own[k])) or "none"))
    return {"cone": sorted(cone), "critical_subsystems": crit, "gated": gated, "report_only": report}


# The gated set as registered (reviews/2026-11-05-flight1-preflight.md s3), frozen before any run by --gated --write:
# the scorer recomputes it from the cones and refuses to score if they have moved.
GATED_FILE = SC.OUT / "flight1-gated-rows.json"
_APPLIED = {}


def apply_staged():
    if _APPLIED:
        return _APPLIED
    band, ro, item, note = SCK.overlay()
    cal = dict(T.V8F_CALIB)
    corrected, calib = {}, {}
    for k, b in band.items():
        (calib if k in cal else corrected)[k] = tuple(b)
    corrected["IL1_d1"] = tuple(T.STAGED_GRADES_1["IL1_d1"])  # AT4_r not applied; AT5_d report-only
    T.CORRECTED.update(corrected)
    for k in ro:
        T.STAT_IN_DOUBT[k] = "staged report-only (flight 1): " + note.get(k, "")
    T._CURRENT = None
    _APPLIED.update({"corrected": corrected, "calibration": calib, "report_only": sorted(ro),
                     "not_applied": {_SB.lit("model/score_flight1.py@160-1"): ": back to its sign band, fit-only, not counted",
                                     "AT5_d": "harness change not built: report-only",
                                     "value re-fit": ": nothing staged from it",
                                     "rows": "no staged check on spent seeds (as v8h)"}})
    return _APPLIED


_REG_LOAD = TR.load


def staged_registry(path=TR.REGISTRY):
    """targets.yaml with IL1_d1's re-derived band task applied (adequacy and role recomputed) and a
    P8_pre_post_dis entry: P8_pre_post's record with the blind disattenuated band, its size clause's adequacy recomputed."""
    reg = copy.deepcopy(_REG_LOAD(path))
    ents = TR.entries(reg)
    il1 = tuple(T.STAGED_GRADES_1["IL1_d1"])
    for c in ents["IL1_d1"].get("clauses") or []:
        bt = c.get("band_task") if isinstance(c, dict) else None
        if isinstance(bt, dict) and bt.get("status") == "re-derived" and tuple(bt.get("band") or ()) == il1:
            c["band_adequacy"] = TG.band_adequacy("IL1_d1", c["id"], il1)
            c["role"] = TG.clause_role(c["grade"], c["band_adequacy"])
    if "P8_pre_post_dis" not in ents:
        e = copy.deepcopy(ents["P8_pre_post"])
        e["key"] = "P8_pre_post_dis"
        e["band"] = list(P8_BLIND_BAND)
        e["band_from"] = "reviews/2026-11-05-blind-band-P8.yaml (blind re-derivation)"
        e["harness"]["statistic"] = ("P8_pre_post / sqrt(rel_pre * rel_post), rel = r between two fresh random 40-item "
                                     "forms in one sitting (patterns.parallel_rel, HARNESS_P8REL = 1)")
        for c in e.get("clauses") or []:
            if c.get("id") == "size":
                c["text"] = "fall-spring maths correlation, disattenuated, in [0.872, 0.922]"
                c["band_adequacy"] = TG.band_adequacy("P8_pre_post_dis", "size", P8_BLIND_BAND)
                c["role"] = TG.clause_role(c["grade"], c["band_adequacy"])
        reg["entries"].append(e)
    return reg


def held_out_counted(gated):
    """Every gated held-out row with a band under the overlay (rule band, 4 of 5, null first); P8 on its disattenuated
    key. The registry and grading decide which are counted."""
    cur = dict(T.current())
    cur.update({k: tuple(v) for k, v in T.STAGED_HELDOUT_1.items()})
    ents = TR.entries(_REG_LOAD())
    out = {}
    for k in sorted(gated):
        e = ents.get(k)
        if e is None or e.get("role") != "held-out" or k not in cur or k in T.STAT_IN_DOUBT:
            continue
        if k == "LC_rho":  # read on LC_rho_cr_mid (HARNESS_1104), which has no registry entry; reported (as v8h)
            continue
        if k == "P8_pre_post":
            out["P8_pre_post_dis"] = Counted(key="P8_pre_post_dis", band=P8_BLIND_BAND, rule="band", k=4, direction=1)
            continue
        band = FloorNullBand(cur[k]) if k in FLIGHT1_BY_DECISION else tuple(cur[k])
        out[k] = Counted(key=k, band=band, rule="band", k=4, direction=1)
    return out


def calib_rows(keys, cal, sc_bands):
    rows = []
    for k in keys:
        if k in cal:
            rows.append(CalibRow(k, cal[k], "patterns", "V8E_r_value_pre_gc4" if k == "V8E_r_value_pre" else k))
        elif k in ("DV1_r_maths_verbal", "BF1_context", "BF2_ratio"):
            rows.append(CalibRow(k, sc_bands[k], "selfconcept", f"year1.observed.{k}", "{:+.3f}"))
        elif k in DC_ROWS_RESTATED:
            rows.append(CalibRow(k, DC_ROWS_RESTATED[k], "selfconcept", f"year1.latent.{k}", "{:+.3f}"))
        elif k in T.V8F_RE_ROWS:
            rows.append(CalibRow(k, T.V8F_RE_ROWS[k], "selfconcept", f"reciprocal_latent.{k}"))
        elif k == "RE2":
            rows.append(CalibRow("RE2", T.V8F_RE2, "selfconcept", "RE2_observed"))
        elif k == "P2-SC":
            rows.append(CalibRow("P2-SC", T.V8F_P2_SC, "selfconcept", "year2.latent.DV1_r_maths_verbal", "{:+.3f}"))
    return rows


# the calibration rows v8h carried (its build_spec), split by the gate
V8H_CALIB = (list(T.V8F_CALIB) + ["DV1_r_maths_verbal", "BF1_context", "BF2_ratio"] + list(DC_ROWS_RESTATED)
             + list(T.V8F_RE_ROWS) + ["RE2", "P2-SC"])


def build(seeds=COUNTED_SEEDS):
    gr = json.loads(GATED_FILE.read_text())
    apply_staged()
    cal = dict(T.V8F_CALIB)
    cal.update(_APPLIED["calibration"])
    gated_cal = [k for k in V8H_CALIB if k in gr["gated"]]
    report_cal = [k for k in V8H_CALIB if k not in gr["gated"]]
    spec = SC.Spec(
        version=f"flight1-preflight-a{ATTEMPT}", seeds=list(seeds), candidate=CAND, base=BASE, null=BASE,
        null_label="base re-run (C1/C2: the floor's null worlds)",
        zero_arms={"psi .05": f"{CAND}-psi05"}, match_arms={"h30": f"{CAND}-h30", "h78": f"{CAND}-h78"},
        counted=held_out_counted(gr["gated"]), calibration=calib_rows(gated_cal, cal, T.V8F_SC_ROWS),
        calibration_held=True, sc_tag=CAND,
        harm_mode="gated", harm_reference=HARM_REF, match_rule="shift-gated", match_k=K,
        near_null_compare="verdict+calibration", counterfactual_rules=False,
        target_registry=True, fits=("GAME_BASE", "V8F_CA", "V8F_BI", "V8E2_PSI"), graded_scoring=True,
        report_keys=["OCC_retest_drop", "OCC_rt_same", "OCC_rt_week", "P8_pre_post", "P8_rel_pre", "P8_rel_post", "IAFM_theta", "IAFM_delta", "AT4_r", "AT5_d", "IL1_d1", "IL1_d30", "LF_rt",
                     "LC_rho_cr_mid", "P5_item_repeat", "G1R_pap", "V8E_r_value_pre", "V8E_r_value_pre_exp"],
        label_adopted=f"PRE-FLIGHT PASS (flight 1 scope; attempt {ATTEMPT})", label_not_adopted="PRE-FLIGHT FAIL (flight 1 scope)")
    return spec, calib_rows(report_cal, cal, T.V8F_SC_ROWS), gr


def ensure_harm_reference():
    apply_staged()
    return SC.ensure_harm_reference_file(SC.OUT / HARM_REF)


def report_only_lines(rows, cand_tag, seeds):
    """Value and motivation rows: printed with band status and what they would read if gated; never decide."""
    spec = dataclasses.replace(SPEC, calibration=rows)
    arm = SC.load(cand_tag, seeds)
    sc = [json.loads((SC.OUT / f"explore-selfconcept-{cand_tag}-seed{s}.json").read_text()) for s in seeds]
    ok, cal, rep = SC.calibration_rows(spec, arm, seeds, sc)
    edges = SC.edge_rows(SC.go_rows(dataclasses.replace(spec, counted={}), arm, seeds, sc))
    return ["", "## Value and motivation rows (report-only; harm checked above, never a band or a margin)", "",
            "Pooled: " + "; ".join(rep) + ".",
            f"Counterfactual if gated: calibration {'held' if ok else 'NOT held'}; rows at the edge: "
            + ("; ".join(f"{e['label']} {e['mean']:.3f} in {SC._band_txt(e['band'])}" for e in edges) or "none") + "."]


def p8_counterfactual(seeds, cand, null):
    c, n = SC.load(cand, seeds), SC.load(null, seeds)
    r = _counted_rule([c[s][0]["P8_pre_post"] for s in seeds], [n[s][0]["P8_pre_post"] for s in seeds], T.current()["P8_pre_post"])
    return [f"- counterfactual (not counted; replaced by P8_pre_post_dis): P8_pre_post observed {r['mean']:+.3f} "
            f"({r['in_band']}/{len(seeds)} in {T.current()['P8_pre_post']}); null {r['null_mean']:+.3f}: "
            f"{'pass' if r['ok'] else 'fail'}"]


TR.load = staged_registry
if GATED_FILE.exists():
    SPEC, REPORT_ROWS, GATED = build()
    HARM_REF_SHA = ensure_harm_reference()


def cross_rival(seeds, cand=CAND):
    """: every flight prediction (flight 1's proxies and the kept counted tests) under each carried memory rival
    (tags f1-mem-r1..r3, MEMORY_RIVALS) and beside the estimator flag. A prediction is RIVAL-INDEPENDENT when the
    candidate and every rival agree on in-band (pooled mean); otherwise RIVAL-DEPENDENT, and the flight may not state it.
    The estimator flag (traces/estimator_flag.json) is not a rival spread: none of these simulator statistics reads the
    estimator's interval, so each is printed with the flag's measured miscalibration beside it, and flight 1's real-data
    predictions that condition on the interval (coverage, false mastery) are estimator-dependent by construction."""
    cur = dict(T.current())
    bands = {"LF_rt": cur["LF_rt"], "LC_rho_cr_mid": tuple(T.STAGED_OFF_AGE_1["corrected"]["LC_rho"]),
             "P5_item_repeat": cur.get("P5_item_repeat"), "IL1_d1": tuple(T.STAGED_GRADES_1["IL1_d1"])}
    kept = SC.apply_target_registry(SPEC)[0].counted
    bands.update({n: tuple(t.band) for n, t in kept.items()})
    tags = {"candidate": cand, **{r: f"{cand}-mem-{r}" for r in MEMORY_RIVALS}}
    arms = {lab: SC.load(t, seeds) for lab, t in tags.items()}
    L = ["", "## Cross-rival check (memory rivals r1-r3, estimator flag)", "",
         "| Prediction | Band | " + " | ".join(tags) + " | Verdict |", "|---|---|" + "---|" * len(tags) + "---|"]
    out = {}
    for k, b in bands.items():
        m = {lab: float(np.mean([a[s][0][k] for s in seeds])) for lab, a in arms.items()}
        inb = {lab: b[0] <= v <= b[1] for lab, v in m.items()}
        v = ("rival-independent " + ("pass" if inb["candidate"] else "fail")) if len(set(inb.values())) == 1 else "RIVAL-DEPENDENT"
        out[k] = {"band": list(b), "means": m, "in_band": inb, "verdict": v}
        L.append(f"| {k} | {SC._band_txt(b)} | " + " | ".join(f"{m[l]:+.3f}" for l in tags) + f" | {v} |")
    ef = json.loads((SC.OUT.parent / "traces" / "estimator_flag.json").read_text())
    L += ["", f"Estimator flag ({ef['flag']}, {ef['configuration']}): no prediction above reads the estimator's interval "
          "(depends: none tested, traces/estimator_flag.json); flight 1's coverage and false-mastery predictions on real "
          "learners are estimator-dependent by construction. False mastery split by slow and fast learners is "
          "not computed by Part J: an open build item before the flight, not before this registration's verdict."]
    n_ind = sum(v["verdict"].startswith("rival-independent") for v in out.values())
    return L, out, f"{n_ind} of {len(out)} flight predictions rival-independent"


def verdict_string(summ, cr_line):
    """The counted verdict (registration s6), stated in one line."""
    kept = summ.get("counted", {})
    k_ok = sum(v["ok"] for v in kept.values())
    return (f"FLIGHT 1 PRE-FLIGHT (rig 3b): {'PASS' if summ['adopted'] else 'FAIL'}: counted real tests "
            f"{k_ok}/{len(kept)} pass ({', '.join(f'{n} ' + ('pass' if v['ok'] else 'fail') for n, v in kept.items())}); "
            f"gated calibration {'held' if summ['calibration_replicated'] else 'NOT held'}; vetoing harm "
            f"{', '.join(summ['harmed']) or 'none'}; near-null and matched arms "
            f"{'same' if all(v.get('verdict+calibration_same', True) for v in summ['near_null'].values()) and all(v['no_harm_same'] for v in summ['matched_arms'].values()) else 'DIFFER'}; "
            f"cross-rival: {cr_line}.")


def attempt1_counterfactual(summ, cr_line, seeds):
    """Review condition (a), PROCESS 10: C1 and C2 under attempt 1's direction bands (before re-derivation), and
    the verdict string with those two tests substituted. Report-only: decides nothing. is the decision David
    should see (PROCESS 30)."""
    c, n = SC.load(CAND, seeds), SC.load(BASE, seeds)
    alt = copy.deepcopy(summ)
    L = ["", "## Counterfactual under attempt 1's C1/C2 bands (PROCESS 10; review condition (a); report-only)", ""]
    for k, b in ATTEMPT1_BANDS.items():
        r = _counted_rule([c[s][0][k] for s in seeds], [n[s][0][k] for s in seeds], b, use_null=False)
        L.append(f"- {k} on {SC._band_txt(b)}: {CAND} {r['mean']:+.3f} ({r['in_band']}/{len(seeds)} in band): "
                 f"{'pass' if r['ok'] else 'fail'} (registered band {SC._band_txt(SPEC.counted[k].band)}: "
                 f"{'pass' if summ['counted'][k]['ok'] else 'fail'})")
        alt["counted"][k] = {**alt["counted"][k], "ok": r["ok"]}
    alt["adopted"] = summ["adopted"] and all(v["ok"] for v in alt["counted"].values())
    L.append("- verdict string with those two tests substituted (other parts as scored): " + verdict_string(alt, cr_line))
    L.append("- size keys beside the direction tests (review finding 4; fit bands, never counted): " + "; ".join(
        f"{k} {np.mean([c[s][0][k] for s in seeds]):+.3f} in {SC._band_txt(T.STAGED_HELDOUT_1[k])}"
        for k in ("IAFM_theta", "IAFM_delta")))
    return L


P8_SOURCE_NOTE = ("P8 disclosure (review condition (b)): OCC_SD's sourced range and P8's band share a source, the NWEA MAP "
                  "Growth Technical Report 2024-25 (Tables 7.7 and 7.10): the OCC_SD note uses it as the ceiling of f, the P8 "
                  "band its fall-spring column. The point value f .06 comes from the G-studies and the adult estimate; the "
                  "source agent read the earlier screen value 0.3 (chosen with P8 in view) before searching.")


def check_gated_frozen():
    live = gated_rows()
    reg = json.loads(GATED_FILE.read_text())
    if live["gated"] != reg["gated"] or live["cone"] != reg["cone"]:
        raise SystemExit("refused: flight 1's cone or gated set moved since the registration (out/flight1-gated-rows.json)")


def stage_a(seeds):
    spec = dataclasses.replace(SPEC, seeds=list(seeds), zero_arms={}, match_arms={}, spent_screen=True,
                               version=f"flight1-a{ATTEMPT}-go-spent-stageA")
    lines, summ = SC.run(spec, standard=False, write=False)
    return lines, summ, spec


def main(argv):
    if "--gated" in argv:
        TR.load = _REG_LOAD
        gr = gated_rows()
        if "--write" in argv:
            GATED_FILE.write_text(json.dumps(gr, indent=1, sort_keys=True) + "\n")
        print(json.dumps(gr, indent=1, sort_keys=True))
        return 0
    TR.load = _REG_LOAD
    check_gated_frozen()
    TR.load = staged_registry
    print(f"harm reference {HARM_REF} sha256 {HARM_REF_SHA}")
    if "--occ-check" in argv:  # the harness check, before any GO pass; reads only the OCC_* keys
        tag = argv[argv.index("--occ-check") + 1]
        seeds = [int(x) for x in argv[argv.index("--occ-check") + 2].split(",")]
        if any(s not in SC.IL1_SPENT_SEEDS for s in seeds):
            print("refused: the harness check reads spent seeds only")
            return 1
        vals = {s: {k: json.loads(SC.C.out_path(tag, s).read_text())["stats"][k]
                    for k in ("OCC_rt_same", "OCC_rt_week", "OCC_retest_drop")} for s in seeds}
        m = float(np.mean([v["OCC_retest_drop"] for v in vals.values()]))
        ok = OCC_CHECK_BAND[0] <= m <= OCC_CHECK_BAND[1]
        print(json.dumps({"tag": tag, "seeds": seeds, "per_seed": vals, "pooled_drop": m, "band": OCC_CHECK_BAND,
                          "verdict": "PASS" if ok else "FAIL"}, indent=1))
        return 0 if ok else 3
    if "--stage-a" in argv:
        seeds = [int(x) for x in argv[argv.index("--stage-a") + 1].split(",")]
        bad = [s for s in seeds if s not in SC.IL1_SPENT_SEEDS]
        if bad:
            print(f"refused: seeds {bad} are not spent")
            return 1
        lines, summ, spec = stage_a(seeds)
        extra = p8_counterfactual(seeds, CAND, BASE) + report_only_lines(REPORT_ROWS, CAND, seeds)
        txt = "\n".join(lines + extra)
        (SC.OUT / f"flight1-a{ATTEMPT}-go-stageA.md").write_text(txt + "\n")
        (SC.OUT / f"flight1-a{ATTEMPT}-go-stageA.json").write_text(json.dumps(summ, indent=1, default=SC._js) + "\n")
        print(txt)
        print("STAGE A:", summ.get("go"))
        return 0
    if "--cross-rival" in argv:  # stage C of the spent pass, only after a clean GO: report-only, decides nothing
        seeds = [int(x) for x in argv[argv.index("--cross-rival") + 1].split(",")]
        if any(s not in SC.IL1_SPENT_SEEDS for s in seeds):
            print("refused: a spent-seed cross-rival dry run reads spent seeds only")
            return 1
        cl, cr, cr_line = cross_rival(seeds)
        (SC.OUT / f"flight1-a{ATTEMPT}-go-crossrival.md").write_text("\n".join(cl + ["", cr_line]) + "\n")
        print("\n".join(cl + ["", cr_line]))
        return 0
    lines, summ = SC.run(SPEC)
    cl, cr, cr_line = cross_rival(SPEC.seeds)
    v = verdict_string(summ, cr_line)
    txt = "\n".join(lines + p8_counterfactual(SPEC.seeds, CAND, BASE) + ["", P8_SOURCE_NOTE]
                    + report_only_lines(REPORT_ROWS, CAND, SPEC.seeds) + cl
                    + attempt1_counterfactual(summ, cr_line, SPEC.seeds) + ["", f"**{v}**"])
    (SC.OUT / f"flight1-preflight-a{ATTEMPT}-RESULT.md").write_text(txt + "\n")
    (SC.OUT / f"flight1-preflight-a{ATTEMPT}-cross-rival.json").write_text(json.dumps({"rows": cr, "verdict": v}, indent=1) + "\n")
    print(txt)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
