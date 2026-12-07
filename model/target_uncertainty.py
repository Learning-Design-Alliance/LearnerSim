"""
Per-target uncertainty for calibration and forecasting (UNCERTAINTY-DESIGN.md section 7 and 7.1, approved by David on
10 Nov 2026). Reads only the SOURCE side of targets.yaml: the band, the declared uncertainties (`unreported`, reliability
widening), age status and staged age matches, reconciled grades, construct flags and decisions. It never reads a model
output, so every width it gives is fixed before any model value for the target is compared with it.

Each target gets:
  tier     core-candidate (a candidate TO INVESTIGATE for the validation core, section 7.1.1; not yet admitted)
           | descriptive (informs calibration and the forecast; never cited as validation, 7.1.3)
  form     interval     a centre and SD from a finite band (read as the source's 95% interval), widened over the
                        cited reliability range (the scale factor 1/sqrt(r), integrated: hull over the range)
           direction    a one-sided band, or an off-age target with no printed age moderator: sign only
           contested    conflicting evidence: reported, low-information, not scored (7.2)
           not-scored   a construct a model coded with no human reference (CLAUDE.md), or no band
  centre, sd (interval form); sign and edge (direction form)

    python3 target_uncertainty.py               -> out/target-uncertainty.json and out/audit/target-uncertainty.md
    python3 target_uncertainty.py --staged      the same on the staged evidence (as a registration adopting it would)
    python3 target_uncertainty.py --check       internal consistency (every target classified, no NaN, sd > 0)

    import target_uncertainty as TU
    TU.implausibility(rec, model_value, model_var=0.0)   -> |z - f| / sqrt(V + model_var) for an interval target;
                                                            0 or inf for a direction target (sign kept or broken)
    TU.max_implausibility(recs, values)                  -> the largest over scored targets (section 7: cut 3)

Off-age TUNED targets (David, 10 Nov; UNCERTAINTY-DESIGN 7.2; rule out/audit/age-transport-default-2026-11-10.md): a
tuned target with no age_status ON and no adopted age match (under --staged a staged age match counts as adopted) is an
interval widened for age transport, sd = sqrt(sd_band^2 + V_transport). V_transport is the sample variance of the
source's printed age strata where the entry carries `age_strata`, else the default of its metric family (r-type, d-type,
or the relative fallback for other metrics), computed once from TRANSPORT_PAIRS below. Held-out targets are unchanged
(off-age with no adopted match: direction only). Diagnostic targets are unchanged (reported, never decide).

What it does not do (section 7): no correlations between targets (none was measured jointly), no model discrepancy
estimated from held-out targets, no mixture for conflicting evidence, no shift of an off-age centre.
"""
from __future__ import annotations

import json
import math
import re
import sys
from pathlib import Path

import target_registry as R

HERE = Path(__file__).resolve().parent
OUT_JSON = HERE / "out" / "target-uncertainty.json"
OUT_MD = HERE / "out" / "audit" / "target-uncertainty.md"
Z95 = 1.959964
CUT = 3.0  # section 7.3: the largest implausibility, a cut of 3 per target
# 7.1.1: to investigate, not admitted. AT4_r left on 12 Nov: its band [[sealed], [sealed]] is withdrawn and sign band
# restored, so it has no interval form (out/audit/at4r-miss-audit-2026-11-12.md).
CORE_CANDIDATES = ("P8_pre_post", "P1_gain_1101b", "G4_skip", "NWa_r")
# Decisions that return a target to a sign band: no staged band (band_task or age match) replaces the live sign band of
# these keys (staged_block). Every one-sided entry of targets.STAGED_AUDIT_AT4P8 must be listed here (--check).
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
SIGN_BAND_DECISIONS = _SB.restore("model/target_uncertainty.py:SIGN_BAND_DECISIONS", {
    "AT4_r": "(4 Nov; targets.STAGED_AUDIT_AT4P8, sign band (0, inf), fit-only, not counted) restored by "
             "(12 Nov): Sisk 2018's children [N, N] is a cross-sectional level r; the simulator accumulates forward "
             "for two years from a mindset independent of attainment",
})

# Age transport (out/audit/age-transport-default-2026-11-10.md, rule 1.1-1.7 and amendment 1A). Each qualifying pair is a
# pooled estimate and its age-match step-1 stratum, both printed by one source (or a sibling: its supplement), same
# metric. (source, key the record belongs to, family, pooled, on-age stratum, locator). Fixed once; not refitted.
TRANSPORT_PAIRS = (
    ("Mezulis et al. 2004", "AT1_d", "d", _SB.lit("model/target_uncertainty.py@67-1"), _SB.lit("model/target_uncertainty.py@67-2"),
     "pooled p. 721 (k 503); 8-11 years Table 3 p. 731 (k 111); reviews/2026-11-09-age-match-a.yaml"),
    ("Tetzlaff et al. 2025", "P4_novice", "d", _SB.lit("model/target_uncertainty.py@69-3"), _SB.lit("model/target_uncertainty.py@69-5"),
     "pooled abstract; Table 1 primary education, low prior knowledge (j 2, k 4); reviews/2026-11-10-ladder-search.yaml"),
    ("Tetzlaff et al. 2025", "P4_expert", "d", _SB.lit("model/target_uncertainty.py@71-6"), _SB.lit("model/target_uncertainty.py@71-7"),
     "pooled abstract / Table 1 (k 88); Table 1 primary education, high prior knowledge (j 2, k 4); "
     "reviews/2026-11-09-age-match-b.yaml"),
    ("Schwinger et al. 2014", "G4_skip", "r", _SB.lit("model/target_uncertainty.py@74-8"), _SB.lit("model/target_uncertainty.py@74-9"),
     "pooled abstract (k 49); Table 3 elementary school (k 6); reviews/2026-11-09-age-match-a.yaml"),
    ("Fritz et al. 2023", "G4_map", "r", _SB.lit("model/target_uncertainty.py@76-10"), _SB.lit("model/target_uncertainty.py@76-11"),
     "Table 4 mastery-approach (k 24 studies); Table 5 primary (2 effects); reviews/2026-11-09-age-match-b.yaml"),
    ("Simonsmeier et al. 2022", "P8_pre_gain", "r", _SB.lit("model/target_uncertainty.py@78-12"), _SB.lit("model/target_uncertainty.py@78-4"),
     "rNG pooled Table 2 (69 studies); Supplementary Table S1 primary education rNG (j 19); "
     "reviews/2026-11-10-ladder-search.yaml"),
    ("Fang et al. 2018", "BF1_context", "r", -0.28, -0.21,
     "pooled Results (k 56); age moderator primary (k 9); reviews/2026-11-10-tuned-age-match.yaml"),
    ("Moller et al. 2009", "P2_self_concept", "r", 0.10, 0.27,
     "Table 3 p. 1148 (k 69); p. 1152 before Year 7; reviews/2026-11-10-tuned-age-match.yaml"),
)
MIN_SOURCES = 5  # per family (amendment 1A.1: sources, not pairs)
# Metric family of each off-age tuned target, from estimand.unit (section 3 of the rule file). Anything not listed is
# classified by _family(); these are the cases the unit text alone does not settle.
FAMILY_OVERRIDE = {
    "V8F_TE3_effort_given_sc": "r",  # unstandardised coefficient, but the band is the converted standardised value
    "DC2_gap": "r",                  # a difference of standardised path coefficients
    "DC4_near_minus_far": "r",       # a difference of latent correlations
}


def _family(k: str, e: dict) -> str:
    if k in FAMILY_OVERRIDE:
        return FAMILY_OVERRIDE[k]
    u = str((e.get("estimand") or {}).get("unit") or "").lower()
    if any(w in u for w in ("ratio", "share", "proportion", "percentage", "unstandardi")):
        return "other"
    if any(w in u for w in ("cohen", "hedges", "smd", "standardised mean", "standardized mean", "d_av")):
        return "d"
    if any(w in u for w in ("correlation", "pearson", "coefficient", "beta", "path", " r ", "r (")):
        return "r"
    return "other"


def _r_to_d(r: float) -> float:
    return 2 * r / math.sqrt(1 - r * r)


def _by_source(rows):
    out = {}
    for src, *rest in rows:
        out.setdefault(src, []).append(rest)
    return out


def transport_defaults() -> dict:
    """The fixed defaults (rule 1.3-1.4 with amendment 1A): per family the source-weighted mean squared gap
    (stratum - pooled); a family with fewer than MIN_SOURCES sources takes the other family's pairs converted to its
    metric; the relative fallback c is the source-weighted RMS of |gap| / max(|pooled|, |stratum|) over all sources."""
    fam = {}
    for f in ("r", "d"):
        own = [p for p in TRANSPORT_PAIRS if p[2] == f]
        rows, conv = [(p[0], p[3], p[4]) for p in own], 0
        if len(_by_source(rows)) < MIN_SOURCES:
            other = [p for p in TRANSPORT_PAIRS if p[2] != f]
            cv = _r_to_d if f == "d" else (lambda d: d / math.sqrt(d * d + 4))
            rows += [(p[0], cv(p[3]), cv(p[4])) for p in other]
            conv = len(other)
        src = _by_source(rows)
        means = [sum((s - p) ** 2 for p, s in v) / len(v) for v in src.values()]
        shifts = [sum((s - p) * (1 if p >= 0 else -1) for p, s in v) / len(v) for v in src.values()]
        n = len(src)
        msh = sum(shifts) / n
        se = math.sqrt(sum((x - msh) ** 2 for x in shifts) / (n - 1) / n) if n > 1 else float("nan")
        med = sorted(means)[n // 2] if n % 2 else sum(sorted(means)[n // 2 - 1:n // 2 + 1]) / 2
        fam[f] = {"V": sum(means) / n if n >= MIN_SOURCES else None, "sources": n, "pairs": len(rows),
                  "converted_pairs": conv, "mean_shift": msh, "shift_se": se, "sensitivity_median_V": med / 0.455}
    src = _by_source([(p[0], p[3], p[4]) for p in TRANSPORT_PAIRS])
    ratios = [sum((abs(s - p) / max(abs(p), abs(s))) ** 2 for p, s in v) / len(v) for v in src.values()]
    c = math.sqrt(sum(ratios) / len(ratios)) if len(src) >= MIN_SOURCES else None
    return {"r": fam["r"], "d": fam["d"], "relative_c": c, "relative_sources": len(src)}


TRANSPORT = transport_defaults()


def _strata_var(e: dict):
    st = ((e.get("age_strata") or {}).get("strata") or {})
    v = [float(x) for x in st.values() if _finite(x)]
    if len(v) < 2:
        return None
    m = sum(v) / len(v)
    return sum((x - m) ** 2 for x in v) / (len(v) - 1)


def transport_var(k: str, e: dict, a: float, b: float):
    """V_transport and its basis for an off-age tuned target with band [a, b] (after reliability widening)."""
    sv = _strata_var(e)
    if sv is not None:
        return sv, f"source strata ({len(e['age_strata']['strata'])} printed)"
    f = _family(k, e)
    if f in ("r", "d") and TRANSPORT[f]["V"] is not None:
        return TRANSPORT[f]["V"], f"{f}-type default"
    if TRANSPORT["relative_c"] is not None:
        m = max(abs(a), abs(b))
        return (TRANSPORT["relative_c"] * m) ** 2, f"relative fallback (c {TRANSPORT['relative_c']:.3g} x {m:.3g})"
    return None, "no default"


def _finite(x) -> bool:
    return isinstance(x, (int, float)) and math.isfinite(x)


def _one_sided(band) -> bool:
    """A one-sided band: one finite edge, one infinite (a sign band at 0, or a threshold band such as [-.05, inf))."""
    return (isinstance(band, list) and len(band) == 2 and all(isinstance(x, (int, float)) for x in band)
            and (math.isfinite(band[0]) != math.isfinite(band[1])))


def staged_block(e: dict):
    """Why a staged band may NOT replace this record's live band, or None (restoring). A staged band is
    refused when (1) a decision has returned the target to a sign band (SIGN_BAND_DECISIONS); or, on a record whose live
    band is a sign band, (2) its uncertainty.declared_mismatch says the check is sign only, or (3) it declares a mismatch
    of temporal scope between the source's contrast and the simulator statistic's (a `mismatches` entry whose field names both
    contrast and timing, handling: declared). A re-derived interval transcribes the source and addresses none of these,
    so the sign band stands until a design-matched source or simulator statistic exists (PLAYBOOK 4.4, temporal scope). Separate
    contrast and timing_lag declarations (instrument, duration, dose) do not by themselves void a band; they stay
    declared on the record."""
    k = e.get("key")
    if k in SIGN_BAND_DECISIONS:
        return "a decision returns it to a sign band: " + SIGN_BAND_DECISIONS[k]
    if not _one_sided(e.get("band")):
        return None
    dm = (e.get("uncertainty") or {}).get("declared_mismatch")
    if isinstance(dm, str) and re.search(r"sign(\s+check)?\s+only", dm, re.I):
        return "declared_mismatch says sign check only"
    for m in (e.get("harness") or {}).get("mismatches") or []:
        f = str(m.get("field") or "").lower() if isinstance(m, dict) else ""
        if "contrast" in f and "timing" in f and m.get("handling") == "declared":
            return f"declared contrast/timing mismatch ({m.get('field')}): the source's estimand has another temporal scope"
    return None


def _staged_band(e: dict):
    """The band a registration adopting the staged evidence would use, or None: a staged age match first, else a band
    re-derived in a clause's band_task (status re-derived; it also applies from the next registration). None, whatever
    is staged, when staged_block(e) gives a reason: the record keeps its live sign band."""
    if staged_block(e):
        return None
    s = e.get("age_match_staged") or {}
    if not s:
        for cid in ("size", "dir"):
            for c in e.get("clauses") or []:
                bt = c.get("band_task") or {}
                if c.get("id") == cid and bt.get("status") == "re-derived" and isinstance(bt.get("band"), list):
                    return [float(bt["band"][0]), float(bt["band"][1])]
        return None
    b = (s.get("bands") or {}).get("size") or (s.get("bands") or {}).get("dir")
    if b is None and isinstance(s.get("band"), list) and len(s["band"]) == 2:
        b = s["band"]
    if b is None and isinstance(s.get("band"), str):
        import re
        m = re.search(r"\[\s*(-?[\d.]+|-?inf)\s*,\s*(-?[\d.]+|-?inf)\s*\]", s["band"])
        if m:
            b = [float(m.group(1)), float(m.group(2))]
    return [float(b[0]), float(b[1])] if b else None


def _reconciled(e: dict) -> dict:
    s = e.get("age_match_staged") or e.get("replication_staged") or {}
    return {g["clause"]: g["reconciled"] for g in s.get("grades_reconciled") or []}


def record(k: str, e: dict, staged: bool = False) -> dict:
    band = e.get("band")
    used = "live"
    if staged and _staged_band(e):
        band, used = _staged_band(e), "staged"
    rec = {"key": k, "role": e.get("role"), "pattern": e.get("pattern"), "band": band, "band_used": used,
           "tier": "core-candidate" if k in CORE_CANDIDATES else "descriptive", "notes": []}
    if staged and staged_block(e):
        rec["notes"].append("staged band not taken, live sign band kept: " + staged_block(e))
    if not (isinstance(band, list) and len(band) == 2):
        rec.update(form="not-scored")
        rec["notes"].append("no band")
        return rec
    lo, hi = float(band[0]), float(band[1])
    if e.get("construct_uncertainty"):
        rec.update(form="not-scored")
        rec["notes"].append("model-coded construct without a human reference")
        return rec
    if staged and _reconciled(e):
        grades = _reconciled(e)
    else:
        grades = {c.get("id"): c.get("grade") for c in e.get("clauses") or [] if c.get("status") == "in-force"}
    if grades.get("dir") == "contested" or grades.get("no-effect") == "contested" or (
            grades.get("size") == "contested" and "dir" not in grades):
        rec.update(form="contested")
        rec["notes"].append("conflicting evidence: reported, low-information, not scored")
        return rec
    if grades.get("size") == "contested" and _finite(lo) and _finite(hi):
        rec.update(form="direction", sign=+1 if (lo + hi) / 2 >= 0 else -1, edge=0.0)
        rec["notes"].append("size contested, direction kept: sign only")
        return rec
    if not (_finite(lo) and _finite(hi)):
        edge = lo if _finite(lo) else hi
        rec.update(form="direction", sign=+1 if _finite(lo) else -1, edge=edge)
        return rec
    age_ok = e.get("age_status") == "ON" or (staged and e.get("age_match_staged"))
    if not age_ok and e.get("role") == "held-out":
        rec.update(form="direction", sign=+1 if (lo + hi) / 2 >= 0 else -1, edge=0.0)
        rec["notes"].append(f"off-age ({e.get('age_status')}) with no adopted age match: direction only (7.2)")
        return rec
    wb = R.widened_band(dict(e, band=[lo, hi]))
    a, b = (wb if wb else [lo, hi])
    if wb and wb != [lo, hi]:
        rec["notes"].append(f"widened over the cited reliability range: [{lo}, {hi}] -> [{a:.4g}, {b:.4g}]")
    sd = (b - a) / (2 * Z95)
    if not age_ok and e.get("role") == "tuned":
        vt, basis = transport_var(k, e, a, b)
        if vt is None:
            rec.update(form="direction", sign=+1 if (lo + hi) / 2 >= 0 else -1, edge=0.0)
            rec["notes"].append(f"off-age tuned ({e.get('age_status')}), no transport default: direction only")
            return rec
        sd_band, sd = sd, math.sqrt(sd ** 2 + vt)
        rec.update(sd_band=sd_band, v_transport=vt)
        rec["notes"].append(f"off-age tuned ({e.get('age_status')}): widened for age transport (V_transport {vt:.4g}, "
                            f"{basis}; sd {sd_band:.4g} -> {sd:.4g})")
    rec.update(form="interval", centre=(a + b) / 2, sd=sd)
    if sd <= 0:
        rec["notes"].append("zero width")
    return rec


def implausibility(rec: dict, value: float, model_var: float = 0.0) -> float:
    if rec.get("form") == "interval":
        return abs(value - rec["centre"]) / math.sqrt(rec["sd"] ** 2 + model_var)
    if rec.get("form") == "direction":
        ok = (value > rec["edge"]) if rec["sign"] > 0 else (value < rec["edge"])
        return 0.0 if ok else math.inf
    return float("nan")


def max_implausibility(recs: dict, values: dict) -> tuple:
    scored = [(implausibility(recs[k], v), k) for k, v in values.items()
              if k in recs and recs[k].get("form") in ("interval", "direction")]
    return max(scored) if scored else (float("nan"), None)


def build(staged: bool = False) -> dict:
    ents = R.entries(R.load())
    return {k: record(k, e, staged) for k, e in sorted(ents.items())}


def check(recs: dict) -> list:
    P = []
    for k, r in recs.items():
        if r.get("form") not in ("interval", "direction", "contested", "not-scored"):
            P.append(f"{k}: unclassified")
        if r.get("form") == "interval" and not (_finite(r.get("centre")) and _finite(r.get("sd")) and r["sd"] > 0):
            P.append(f"{k}: interval form needs a finite centre and sd > 0")
        if r.get("role") == "tuned" and "v_transport" in r and not r["sd"] >= r["sd_band"]:
            P.append(f"{k}: age-transport widening narrowed the interval")
    ents = R.entries(R.load())
    for k in SIGN_BAND_DECISIONS:
        if k not in ents:
            P.append(f"{k}: SIGN_BAND_DECISIONS names a key targets.yaml does not hold")
            continue
        if not _one_sided(ents[k].get("band")):
            P.append(f"{k}: SIGN_BAND_DECISIONS names it but its live band {ents[k].get('band')} is not one-sided")
        st = record(k, ents[k], staged=True)  # the regression: the staged view keeps the live sign band
        if st.get("band_used") != "live" or st.get("form") == "interval":
            P.append(f"{k}: the staged view gives {st.get('form')} on a {st.get('band_used')} band; a decision keeps "
                     "its sign band")
    try:
        import targets as T
        for k, v in T.STAGED_AUDIT_AT4P8.items():
            if _one_sided([float(x) for x in v.get("band") or ()]) and k not in SIGN_BAND_DECISIONS:
                P.append(f"{k}: targets.STAGED_AUDIT_AT4P8 returns it to a sign band; SIGN_BAND_DECISIONS does not list it")
    except ImportError as ex:
        P.append(f"targets.py not importable for the sign-band cross-check: {ex}")
    for f, want in (("r", 0.01648), ("d", 0.111526)):
        got = TRANSPORT[f]["V"]
        if (want is None) != (got is None) or (want is not None and abs(got - want) > 5e-6):
            P.append(f"age transport: {f}-type default {got} differs from the recorded value (rule file section 2)")
    return P


def candidate_status(recs: dict) -> list:
    """Findings, not errors: a core candidate (7.1.1) that is not an interval target cannot enter the core as it stands."""
    return [f"{k}: {recs[k]['form']}" + ("" if recs[k]["form"] == "interval" else " (cannot enter the core as it stands)")
            for k in CORE_CANDIDATES if k in recs]


def main(argv=None) -> int:
    a = argv if argv is not None else sys.argv[1:]
    staged = "--staged" in a
    recs = build(staged)
    if "--check" in a:
        P = check(recs)
        for p in P:
            print(p)
        print(f"target uncertainty: {len(recs)} targets, {len(P)} problem(s)")
        print("core candidates (to investigate): " + "; ".join(candidate_status(recs)))
        return 1 if P else 0
    import collections
    tag = "staged" if staged else "live"
    out = OUT_JSON.with_name(f"target-uncertainty-{tag}.json") if staged else OUT_JSON
    out.write_text(json.dumps({"design": "UNCERTAINTY-DESIGN.md section 7 / 7.1 (approved 10 Nov 2026)", "bands": tag,
                               "cut": CUT, "targets": recs}, indent=1, default=float) + "\n")
    forms = collections.Counter((r["role"], r["form"]) for r in recs.values())
    md = [f"# Target uncertainty ({tag} bands; generated by target_uncertainty.py; do not edit)", "",
          "Section 7 of UNCERTAINTY-DESIGN.md. Interval targets carry a centre and SD (the band read as a 95% interval, "
          "widened over a cited reliability range where one exists); direction targets carry a sign only; contested and "
          "not-scored targets are reported, never scored. Core candidates are to investigate, not admitted (7.1.1).", "",
          "| role | interval | direction | contested | not-scored |", "|---|---|---|---|---|"]
    for role in ("held-out", "tuned", "diagnostic"):
        md.append(f"| {role} | " + " | ".join(str(forms[(role, f)]) for f in ("interval", "direction", "contested", "not-scored")) + " |")
    md += ["", "| target | role | tier | form | band used | centre | sd | notes |", "|---|---|---|---|---|---|---|---|"]
    order = {"held-out": 0, "tuned": 1, "diagnostic": 2}
    for k in sorted(recs, key=lambda k: (order.get(recs[k]["role"], 3), k)):
        r = recs[k]
        md.append(f"| {k} | {r['role']} | {r['tier']} | {r['form']} | {r['band_used']} | "
                  f"{r['centre']:.4g} | {r['sd']:.4g} |" if r["form"] == "interval" else
                  f"| {k} | {r['role']} | {r['tier']} | {r['form']} | {r['band_used']} | | |")
        md[-1] += " " + "; ".join(r["notes"]).replace("|", "/") + " |"
    md_out = OUT_MD.with_name(f"target-uncertainty-{tag}.md") if staged else OUT_MD
    md_out.write_text("\n".join(md) + "\n")
    print(f"wrote {out.relative_to(HERE)} and {md_out.relative_to(HERE)}; " + ", ".join(
        f"{role}: " + "/".join(str(forms[(role, f)]) for f in ("interval", "direction", "contested", "not-scored"))
        for role in ("held-out", "tuned", "diagnostic")) + " (interval/direction/contested/not-scored)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
