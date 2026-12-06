"""
The staged target evidence as a registration would adopt it (the simulator target registration of 11 Nov 2026,
reviews/2026-11-11-simulator-targets-registration.md, final under). Reads only the SOURCE side of targets.yaml and
never compares a model value with a band; through target_registry.headline it reads out/discrimination.json (which
ablations moved a statistic at the default age) and through target_uncertainty the Monte Carlo SDs of
out/harm-reference.json (review note N1). It never writes targets.yaml: the live record, and every past verdict read against it, stay as they are until the
registration is reviewed and adopted. Flight 2 reads targets.yaml at an earlier commit from git and is untouched either way.

What is adopted, item by item (each an `items` row of the manifest):
  age_match      targets.yaml `age_match_staged`: age status -> age_status_when_adopted; band -> the staged on-age band
                 (`bands` size, else dir; target_uncertainty._staged_band); clause grades -> `grades_reconciled`
  replication    `replication_staged`: clause grades -> `grades_reconciled`; the live band stays (an off-age replication
                 bears on the evidence grade, not on the band)
  respecification `respecification_staged` (KP-a re-source): band -> the re-sourced size band; grades -> reconciled
  band_task      a clause's `band_task` with status re-derived: that clause's band -> the re-derived band
  uncertainty    target_uncertainty.py --staged: each target's tier (core-candidate | descriptive) and form
An item is HELD (not adopted by this draft, listed for the review) when its own record says it cannot be adopted as
staged: an unresolved `decision_flag` (a decision for David), an owed harness change (`harness_owed`), a staged
verdict that contradicts its own adopted age status (NO-ON-AGE-ESTIMATE with age_status_when_adopted ON), or a band task
that could not be derived. A held age match keeps its live age status in the HELD view; the AS-STAGED view adopts it.

The REGISTERED view is the one the final registration adopts (section 11 there): the as-staged view with
  DECIDED      keys whose held item was decided (N2_bottom, P4_novice; C1: IL1_d1): the live band and age
               status stay, the blind reconciled grades are adopted on their own; keys are not age-supported
  still held   KPa_diff (harness owed; its reason in the registration): its live state stays
  ROLE_CAP     NWa_r dir (review N2) and P1_share_1101b size (C8) stay fit bands, flagged, until David rules
  TG_routine   the restated clause and no reliability range (C7); [[sealed], [sealed]] stays with the live band

    python3 target_adoption.py            write out/registration/targets-2026-11-11-adoption.json and print the funnel
    python3 target_adoption.py --check    the manifest is current with targets.yaml, and the adopted view is consistent
                                          (every adopted band finite or one-sided, no live field changed)
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
from pathlib import Path

import target_registry as R
import target_uncertainty as TU
import target_grades as TG

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "registration" / "targets-2026-11-11-adoption.json"


REGISTRATION = "reviews/2026-11-11-simulator-targets-registration.md"
# Held items decided before the counted run (final registration section 11): the live band and age status stay; the blind
# reconciled grades are adopted on their own (C1 for IL1_d1; the same for two keys, which left open).
DECIDED = {
    "N2_bottom": {"by": "(David, 11 Nov)", "age_supported": False,
                  "note": "pooled band kept; not age-supported at the source's age (on-age interval contains zero)"},
    "P4_novice": {"by": "(David, 11 Nov); grades as C1", "age_supported": False,
                  "note": "pooled band kept; not age-supported at ages 8-11 (on-age interval contains zero)"},
    "IL1_d1": {"by": "C1 (review recommendation)", "age_supported": None,
               "note": "ON rejected: its own record reads NO-ON-AGE-ESTIMATE and Taylor 2008 is inside the meta-analysis "
                       "and from Rohrer's lab, so N does not lift; its fresh blind grades adopted on their own"},
}
# Clauses whose adopted grade would make them acceptance clauses, kept fit bands (flagged) until David rules.
ROLE_CAP = {
    ("NWa_r", "dir"): "review N2: the on-age match rests on the age-match rule's fallback (sample 6-10, M 8.0); not an "
                      "acceptance clause on the fallback alone until David rules",
    ("P1_share_1101b", "size"): "C8: the widened +-1 SD rule leaves out XES3G5M's [sealed]; a fit band until David "
                                "confirms the rule knowing the coverage, or a prediction-interval form is adopted",
}


def _registered_tg_routine(e: dict) -> None:
    """C7: the adopted TG_routine entry takes the restated clause (Ashman et al. 2020, age 10) and no reliability
    range (Ashman's is unspecified); the Spearman-Brown range [.59, .73] belongs to Schwartz et al.'s grade-8 test and
    stays with the live band the age run reads."""
    s = e.get("age_match_staged") or {}
    r = s.get("clause_restatement") or {}
    for c in e.get("clauses") or []:
        if c.get("id") == "no-effect":
            c["status"] = "restated"
            c["role"] = "not-in-force"
    e["clauses"] = list(e.get("clauses") or []) + [{
        "id": "dir", "text": r.get("text"), "band": r.get("band"), "grade": "hazy", "role": "report-only",
        "band_adequacy": TG.band_adequacy(e["key"], "dir", r.get("band")), "status": "in-force",
        "restated_from": "no-effect", "age": str(r.get("id")), "basis": "decision_taken (David, 10 Nov): report-only "
        "until a second independent on-age study agrees; grade hazy, the reconciled grade of the clause it restates"}]
    e["unreported"] = [dict(u, widening={"owed": "Ashman et al. 2020's reliability: unspecified (C7)"})
                       if u.get("field") == "estimand.reliability" else u for u in e.get("unreported") or []]


def _band_of(e: dict):
    s = e.get("respecification_staged") or {}
    for c in s.get("clauses") or []:
        if c.get("id") == "size" and isinstance(c.get("band"), list):
            return [float(x) for x in c["band"]]
    return TU._staged_band(e)


def _held_reasons(k: str, e: dict) -> list:
    out = []
    s = e.get("age_match_staged") or {}
    if s.get("decision_flag") and not (s.get("decision_flag_resolved") and s.get("decision_taken")):
        out.append("decision for David: " + str(s["decision_flag"]).split(". Decision")[0][:200])
    if s and s.get("verdict") == "NO-ON-AGE-ESTIMATE" and s.get("age_status_when_adopted") == "ON":
        out.append("staged verdict NO-ON-AGE-ESTIMATE but age_status_when_adopted ON (the on-age study, if any, must be named "
                   "and accepted by the review)")
    r = e.get("respecification_staged") or {}
    if r.get("harness_owed"):
        out.append("harness owed: " + str(r["harness_owed"])[:200])
    return out


def _notes(e: dict) -> list:
    """Facts the review reads that do not hold the item: a band task that could not be derived leaves its clause's live
    band in place (nothing to adopt for that clause)."""
    return [f"band task {c.get('id')} not derivable: the clause keeps its live band"
            for c in e.get("clauses") or [] if (c.get("band_task") or {}).get("status") == "not-derivable"]


def adopt(reg: dict, hold: bool, decided: dict | None = None) -> tuple:
    """The adopted registry (a copy) and the list of item records. hold: True leaves HELD items at their live state.
    decided: keys whose held item was decided (DECIDED): their reconciled grades only are adopted."""
    new = copy.deepcopy(reg)
    items = []
    for e in new.get("entries") or []:
        k = e.get("key")
        live = next(x for x in reg["entries"] if x.get("key") == k)
        kinds = [f for f in ("age_match_staged", "replication_staged", "respecification_staged") if e.get(f)]
        kinds += ["band_task"] if any((c.get("band_task") or {}).get("status") == "re-derived" for c in e.get("clauses") or []) else []
        if not kinds:
            continue
        held = _held_reasons(k, live)
        rec = {"key": k, "role": e.get("role"), "kinds": kinds, "held": held, "notes": _notes(live), "live_band": live.get("band"),
               "live_age_status": live.get("age_status")}
        s = e.get("age_match_staged") or e.get("replication_staged") or e.get("respecification_staged") or {}
        # a reconciled grade is `reconciled` where that holds a grade, else `grade` (BF1_context writes the rule there)
        recon = {g["clause"]: (g["reconciled"] if g.get("reconciled") in TG.GRADES else g.get("grade"))
                 for g in s.get("grades_reconciled") or [] if (g.get("reconciled") in TG.GRADES or g.get("grade") in TG.GRADES)}
        d = (decided or {}).get(k)
        if d:  # decided: live band and age status stay; the reconciled grades alone are adopted
            for c in e.get("clauses") or []:
                if c.get("id") in recon:
                    c["grade"] = recon[c["id"]]
                    c["band_adequacy"] = (TG.band_adequacy(k, c["id"], e.get("band")) if c.get("band_adequacy") != "no-band"
                                          else "no-band")
                    c["role"] = TG.clause_role(c["grade"], c["band_adequacy"])
                    c["status"] = "in-force"
            if d.get("age_supported") is False:
                e["age_supported"] = False
            rec.update(adopted="grades only", decision=d["by"], decision_note=d["note"], band=e.get("band"),
                       age_status=e.get("age_status"),
                       grades={c["id"]: c.get("grade") for c in e.get("clauses") or [] if c.get("id") in recon},
                       roles={c["id"]: c.get("role") for c in e.get("clauses") or [] if c.get("id") in recon})
            items.append(rec)
            continue
        if hold and held:
            rec.update(adopted=False)
            items.append(rec)
            continue
        if e.get("age_match_staged") and e["age_match_staged"].get("age_status_when_adopted"):
            e["age_status"] = e["age_match_staged"]["age_status_when_adopted"]
        b = _band_of(live)
        if b is not None and not e.get("replication_staged"):
            e["band"] = b
        for c in e.get("clauses") or []:
            bt = c.get("band_task") or {}
            if bt.get("status") == "re-derived" and isinstance(bt.get("band"), list) and c.get("id") in ("dir", "size"):
                c["band_rederived"] = [float(x) for x in bt["band"]]
            if c.get("id") in recon:
                c["grade"] = recon[c["id"]]
                c["band_adequacy"] = TG.band_adequacy(k, c["id"], e.get("band")) if c.get("band_adequacy") != "no-band" else "no-band"
                c["role"] = TG.clause_role(c["grade"], c["band_adequacy"])
                c["status"] = "in-force"
        if s.get("clause_restatement"):  # the grades stay on the old clause ids; the review checks the restated text
            rec["restated_clause"] = s["clause_restatement"]
        rec.update(adopted=True, band=e.get("band"), age_status=e.get("age_status"),
                   grades={c["id"]: c.get("grade") for c in e.get("clauses") or [] if c.get("id") in recon},
                   roles={c["id"]: c.get("role") for c in e.get("clauses") or [] if c.get("id") in recon})
        items.append(rec)
    return new, items


def registered(reg: dict) -> tuple:
    """The view the final registration adopts: decided items (DECIDED) take their grades alone, still-held items stay
    live, ROLE_CAP keeps two clauses fit bands, TG_routine takes its restated clause without a reliability range."""
    new, items = adopt(reg, hold=True, decided=DECIDED)
    by = {e.get("key"): e for e in new.get("entries") or []}
    for (k, cid), why in ROLE_CAP.items():
        for c in by[k].get("clauses") or []:
            if c.get("id") == cid and c.get("role") == "acceptance":
                c["role"], c["role_capped"] = "fit-band", why
    _registered_tg_routine(by["TG_routine"])
    for i in items:
        e = by[i["key"]]
        i["roles"] = {c["id"]: c.get("role") for c in e.get("clauses") or [] if c.get("id") in (i.get("roles") or {})}
        caps = [c["role_capped"] for c in e.get("clauses") or [] if c.get("role_capped")]
        if caps:
            i["role_capped"] = caps
        if i["key"] == "TG_routine":
            i["registered"] = "restated clause dir (age 8-11) in force, report-only; no-effect restated; no reliability range"
    return new, items


def registered_tiers(new: dict) -> dict:
    """target_uncertainty's records on the registered entries (their adopted band, age status and clause grades)."""
    import collections
    recs = {k: TU.record(k, e, staged=False) for k, e in sorted(R.entries(new).items())}
    forms = collections.Counter((r["role"], r["form"]) for r in recs.values())
    return {"core_candidates": list(TU.CORE_CANDIDATES), "core_admitted": [],
            "core_candidate_forms": {k: recs[k]["form"] for k in TU.CORE_CANDIDATES if k in recs},
            "forms": {f"{role}/{f}": forms[(role, f)] for role in ("held-out", "tuned", "diagnostic")
                      for f in ("interval", "direction", "contested", "not-scored")}}


def acceptance_clauses(new: dict) -> list:
    """Every clause in force with role acceptance in a view, as key.clause."""
    return sorted(f"{k}.{c['id']}" for k, e in R.entries(new).items() for c in e.get("clauses") or []
                  if c.get("role") == "acceptance" and c.get("status", "in-force") == "in-force")


def funnel(reg: dict) -> dict:
    h = R.headline(reg)
    ents = R.entries(reg)
    return {"held-out": h["held-out"], "counted": h["counted"], "credited": h["credited"], "age-matched": h["age-matched"],
            "discriminating": h["discriminating"], "test-capable": R.test_capable(ents, h["discriminating"])}


def ladder(reg: dict) -> dict:
    c = R.ladder_counts(reg)
    return {"rungs": list(R.LADDER), "reach": c["reach"], "reach_held_out": c["reach_held_out"]}


def tiers(staged: bool) -> dict:
    import collections
    recs = TU.build(staged)
    forms = collections.Counter((r["role"], r["form"]) for r in recs.values())
    return {"core_candidates": list(TU.CORE_CANDIDATES), "core_admitted": [],
            "core_candidate_forms": {k: recs[k]["form"] for k in TU.CORE_CANDIDATES if k in recs},
            "forms": {f"{role}/{f}": forms[(role, f)] for role in ("held-out", "tuned", "diagnostic")
                      for f in ("interval", "direction", "contested", "not-scored")}}


def build() -> dict:
    reg = R.load()
    staged, items = adopt(reg, hold=False)
    held_view, _ = adopt(reg, hold=True)
    reg_view, reg_items = registered(reg)
    return {"registration": REGISTRATION,
            "targets_yaml_sha256": __import__("targets_files").sha256(HERE),  # every part (targets_files.py)
            "note": "source side only; no model output read; targets.yaml not written",
            "items": items,
            "held": {i["key"]: i["held"] for i in items if i["held"]},
            "registered": {"items": reg_items,
                           "still_held": sorted(i["key"] for i in reg_items if i.get("adopted") is False),
                           "decided": {k: v["by"] for k, v in DECIDED.items()},
                           "role_capped": {f"{k}.{c}": v for (k, c), v in ROLE_CAP.items()},
                           "acceptance_clauses": acceptance_clauses(reg_view),
                           "acceptance_clauses_live": acceptance_clauses(reg)},
            "funnel": {"live": funnel(reg), "as_staged": funnel(staged), "held_items_kept_live": funnel(held_view),
                       "registered": funnel(reg_view)},
            "ladder": {"live": ladder(reg), "as_staged": ladder(staged), "held_items_kept_live": ladder(held_view),
                       "registered": ladder(reg_view)},
            "uncertainty": {"live": tiers(False), "staged": tiers(True), "registered": registered_tiers(reg_view)}}


def _line(name: str, f: dict) -> str:
    return (f"{name}: {f['held-out']} held-out -> {f['counted']} counted -> {f['credited']} credited -> "
            f"{f['age-matched']} age-matched -> {len(f['discriminating'])} discriminating "
            f"({', '.join(f['discriminating'])}); test-capable {len(f['test-capable'])} ({', '.join(f['test-capable'])})")


def check() -> list:
    P = []
    if not OUT.exists():
        return [f"{OUT.relative_to(HERE)} missing: run target_adoption.py"]
    m = json.loads(OUT.read_text())
    cur = build()
    if m.get("targets_yaml_sha256") != cur["targets_yaml_sha256"]:
        P.append("the manifest was built from a different targets.yaml: rebuild it (target_adoption.py)")
    elif json.loads(json.dumps(cur, default=float)) != m:
        P.append("the manifest differs from a rebuild on the same targets.yaml")
    reg = R.load()
    before = json.dumps(reg, sort_keys=True, default=str)
    adopt(reg, hold=False)
    registered(reg)
    if json.dumps(reg, sort_keys=True, default=str) != before:
        P.append("adopt() or registered() changed the live registry object")
    rv = {e["key"]: e for e in registered(reg)[0]["entries"]}
    lv = R.entries(reg)
    for k in DECIDED:  # decided keys keep their live band and age status (C1)
        if rv[k].get("band") != lv[k].get("band") or rv[k].get("age_status") != lv[k].get("age_status"):
            P.append(f"{k}: the registered view changed its band or age status, which its decision keeps live")
    for (k, cid) in ROLE_CAP:
        if any(c.get("id") == cid and c.get("role") == "acceptance" for c in rv[k].get("clauses") or []):
            P.append(f"{k}.{cid}: an acceptance clause in the registered view (ROLE_CAP)")
    if R.widened_band(rv["TG_routine"]) is not None:
        P.append("TG_routine: the registered view still widens Ashman's band over Schwartz's reliability range (C7)")
    for i in cur["items"]:
        b = i.get("band")
        if i.get("adopted") and b is not None and not (isinstance(b, list) and len(b) == 2 and b[0] <= b[1]):
            P.append(f"{i['key']}: adopted band {b} is not an interval")
    return P


def main(argv=None) -> int:
    a = argv if argv is not None else sys.argv[1:]
    if "--check" in a:
        P = check()
        for p in P:
            print(p)
        print(f"target adoption: {len(P)} problem(s)")
        return 1 if P else 0
    m = build()
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(m, indent=1, default=float) + "\n")
    print(f"wrote {OUT.relative_to(HERE)}: {len(m['items'])} staged items, {len(m['held'])} held")
    for name in ("live", "as_staged", "held_items_kept_live", "registered"):
        print("  " + _line(name, m["funnel"][name]))
        print("    ladder (all / held-out): " + ", ".join(
            f"{r.split()[0]} {x}/{y}" for r, x, y in zip(m["ladder"][name]["rungs"], m["ladder"][name]["reach"],
                                                         m["ladder"][name]["reach_held_out"])))
    for k, v in m["held"].items():
        print(f"  HELD {k}: " + "; ".join(v))
    return 0


if __name__ == "__main__":
    sys.exit(main())
