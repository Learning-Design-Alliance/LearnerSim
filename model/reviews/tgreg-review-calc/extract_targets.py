"""Source-side extract of targets.yaml rows for the targets-registration review judges (11 Nov 2026). Keeps only the
fields a source states (band, age, estimand age and reliability, staged evidence, clause grades and roles); drops every
field derived from model output (discriminating, uncertainty.mc_se, first_outcome_read, first_model_read, fitted_by,
staged, mapping records). No model value is written."""
import yaml, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
WM = HERE.parents[1]
import sys  # noqa: E402
sys.path.insert(0, str(WM)); import targets_files; sys.path.pop(0)  # noqa: E402  (the registry's parts, read as one)
KEYS = ["G2_partial", "G3_pap", "IL1_d1", "AT5_d", "B1_test", "H1_bottom_1101b", "H1_top_1101b", "M4_density", "TG_routine",
        "TK_trap", "Z3_increase", "N2_bottom", "KPa_diff", "P4_novice", "AT1_d", "G4_skip", "NWa_r", "P1_gain_1101b",
        "P1_share_1101b"]
KEEP_STAGED = ("verdict", "sample_age", "stratum", "citation", "band", "bands", "bands_as_printed", "printed",
               "age_status_when_adopted", "decision_flag", "decision_flag_resolved", "decision_taken", "band_widened",
               "band_width_flag_resolved", "clause_restatement", "harness_owed", "instrument_match", "effective")
reg = targets_files.load(WM)
E = {e["key"]: e for e in reg["entries"]}
out = []
for k in KEYS:
    e = E[k]
    est = e.get("estimand") or {}
    row = {"key": k, "role": e.get("role"), "band": e.get("band"), "age_status": e.get("age_status"),
           "source_citation": (e.get("source") or {}).get("citation") if isinstance(e.get("source"), dict) else e.get("source"),
           "estimand_population_age": est.get("population_age"), "estimand_reliability": est.get("reliability"),
           "uncertainty_reference_reliability": (e.get("uncertainty") or {}).get("reference_reliability"),
           "uncertainty_reliability_range": (e.get("uncertainty") or {}).get("reliability_range"),
           "clauses": [{x: c.get(x) for x in ("id", "grade", "role", "band_adequacy", "status")} |
                       ({"band_task": {y: (c.get("band_task") or {}).get(y) for y in ("status", "band")}} if c.get("band_task") else {})
                       for c in e.get("clauses") or []]}
    for f in ("age_match_staged", "replication_staged", "respecification_staged"):
        s = e.get(f)
        if s:
            row[f] = {x: s.get(x) for x in KEEP_STAGED if x in s}
            row[f]["grades_reconciled"] = [{x: g.get(x) for x in ("clause", "reconciled", "grade")} for g in s.get("grades_reconciled") or []]
    out.append(row)
(HERE / "targets-extract.yaml").write_text("# Source side only (extract_targets.py); no model output.\n" +
                                           yaml.safe_dump(out, sort_keys=False, width=118, allow_unicode=True))
print(len(out))
