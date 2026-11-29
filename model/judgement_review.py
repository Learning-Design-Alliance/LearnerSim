"""
Judgement-parameter review (12 Nov 2026): one record per JUDGEMENT setting of the constant-provenance audit (316), plus
the 23 LITERATURE-CALIBRATED (fitted) constants on the target side, with the sensitivity screen's influence, the prior
recorded before any search, the literature found, its agreement with our value and a one-line rationale for the rest.
Read-only on every model file: no value is changed here.

Inputs (read-only):
  out/audit/constant-provenance.json            the 444 records (class, owner, value, configs)
  constants.yaml                                 registry role and fit records (target rows of fitted constants)
  out/judgement-screen/screen.json               phase 1 (judgement_screen.py): influence I, T, E, C and signed z
  out/audit/judgement-parameters-priors-2026-11-12.md   phase 2 priors, committed before any search
  out/audit/judgement-parameters-literature.yaml        phase 2 findings, one entry per reviewed constant (hand-written;
                                                 every DOI checked against Crossref by `--verify-dois`)
Outputs:
  out/audit/judgement-parameters-2026-11-12.json        one record per constant
  out/audit/judgement-parameters-literature-map.json    name -> literature sources, agreement and grade: the mapping
                                                 constant_provenance.py can read later (it has no literature-source
                                                 field today, so it is not edited and its --check is untouched)

    python3 judgement_review.py                 # write both JSON files and print the summary counts
    python3 judgement_review.py --check         # exit 1 if either JSON on disk differs from a fresh build
    python3 judgement_review.py --verify-dois   # query Crossref for every DOI in the literature YAML (network)

Basis (David, 12 Nov): how the value was set, independent of what the literature says.
  fitted-to-targets       registry role `fitted` (the 23 literature-calibrated constants and eight of the nine
                          tuned-hazy-bands constants) or a recorded refit (GAME_BASE on G2_share)
  hand-tuned-to-targets   chosen to meet target rows without a fit record (GOAL_SCALE: selected by eye for G2_share and
                          self-concept recovery, rederivation-1 s2; SC_A and SC_C: solved by algebra from K14 DC3 band
                          centres, rederivation-1 s8; V8E2_BV: solved for r(test effort, value) = .79)
  direct-literature       a judgement value the review finds a direct published estimate for, agreeing (grade A or B)
  judgement               everything else
For fitted and hand-tuned constants the research is a target, not a setting: the record names the targets, whether a
direct estimate of the same quantity exists, and how any divergence is classed (construct mismatch, model limitation,
source limitation, unresolved). A model-limitation divergence is a finding for the release, not an error to fix.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.request
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
AUD = HERE / "out" / "audit"
OUT = AUD / "judgement-parameters-2026-11-12.json"
MAP = AUD / "judgement-parameters-literature-map.json"
LIT = AUD / "judgement-parameters-literature.yaml"
PRIORS = AUD / "judgement-parameters-priors-2026-11-12.md"
SCREEN = HERE / "out" / "judgement-screen" / "screen.json"

HAND_TUNED = {
    "GOAL_SCALE": "G2_share and self-concept recovery (selected by eye at v5b2; nominally G1, which fails at 0.3; "
                  "rederivation-1 s2)",
    "SC_A": "K14 DC3 near/far ratio centres (+.05, -.12), solved by algebra before any run (rederivation-1 s8)",
    "SC_C": "K14 DC3 near/far ratio centres (+.05, -.12), solved by algebra before any run (rederivation-1 s8)",
    "V8E2_BV": "r(test effort, value) = .79 (Penk & Richter 2017's r(effort, importance)), solved for",
}
REFIT = {"GAME_BASE": "G2_share (Baker et al. 2004 gaming share), refit (tuned-hazy-bands section 5)"}
AGREEMENT = ("agree", "outside range", "different construct", "no direct estimate")
DIVERGENCE = ("none", "construct mismatch", "model limitation", "source limitation", "unresolved")


def priors() -> dict:
    """name -> prior text, from the committed priors table (a row may name several constants)."""
    out = {}
    for line in PRIORS.read_text().splitlines():
        m = re.match(r"^\|\s*([A-Z0-9_, ]+?)\s*\|\s*([^|]*?)\s*\|\s*([^|]*?)\s*\|$", line)
        if not m or m.group(1).strip() == "constant":
            continue
        for n in m.group(1).split(","):
            out[n.strip()] = m.group(3).strip()
    return out


def screen() -> dict:
    if not SCREEN.exists():
        return {}
    s = json.loads(SCREEN.read_text())
    out = {}
    for r in s["ranking"]:
        best = max(r["levels"], key=lambda lv: lv["I"])
        zt = {k: v for lv in r["levels"] for k, v in lv["zT"].items() if abs(v) >= 3}
        ze = {k: v for lv in r["levels"] for k, v in lv["zE"].items() if abs(v) >= 3}
        out[r["name"]] = {"rank": r["rank"], "I": r["I"], "T": r["T"], "E": r["E"], "C": r["C"], "Tmax": r.get("Tmax"),
                          "I2": r.get("I2"),
                          "detected": r["detected"], "T_levels": r.get("T_levels"),
                          "levels": {lv["tag"].split("@")[-1]: {"value": lv["value"], "I": round(lv["I"], 3)}
                                     for lv in r["levels"]},
                          "best_level": best["tag"].split("@")[-1],
                          "held_out_moved_3sd": sorted({k for k in zt}),
                          "evaluator_moved_3sd": sorted({k for k in ze})}
    out["_meta"] = {k: s[k] for k in ("null", "placebo", "full_size_scale", "screened", "scored", "detected",
                                      "held_out_keys_scored", "held_out_keys_dropped", "eval_keys", "failures")}
    return out


def unscreened_reason(r: dict) -> str | None:
    if r["kind"] != "world.py module constant":
        return {"world.py in-function literal": "in-function literal: not settable by OVERRIDE without editing world.py",
                "world.py function default": "function default: not settable by OVERRIDE without editing world.py",
                "evaluator default": "evaluator design default: the designs run it as given",
                }.get(r["kind"], "spec default category: categorical intake default, never a number")
    if "base" not in r["configs"]:
        c = r["configs"]
        if not c:
            return "not read at world.py's defaults or on the traced stacks (switch-gated, off)"
        return f"not read at world.py's defaults (read only in: {', '.join(c)})"
    if r["name"] == "FAMILY":
        return "structural pairing (dict): no numeric range"
    return None


def basis(name: str, reg: dict, lit: dict, prov_class: str) -> tuple:
    e = reg.get(name, {})
    fit = e.get("fit") or {}
    if name in HAND_TUNED:
        return "hand-tuned-to-targets", HAND_TUNED[name]
    if name in REFIT:
        return "fitted-to-targets", REFIT[name]
    if e.get("role") == "fitted":
        rows = fit.get("target_rows")
        return "fitted-to-targets", ", ".join(map(str, rows)) if rows else (fit.get("record") or "fit record")
    L = lit.get(name) or {}
    if L.get("agreement") == "agree" and L.get("grade") in ("A", "B"):
        return "direct-literature", None
    return "judgement", None


LITERAL_RATIONALE = {  # in-function literals, function defaults and evaluator defaults: (class, one line)
    "omega science->maths loading": ("structural assumption", "coupling structure (three science components also in maths); not settable without editing world.py; needs a source (coupling.md s1)"),
    "omega history->verbal loading": ("structural assumption", "coupling structure; not settable without editing world.py; needs a source"),
    "omega argument loadings science<->history": ("structural assumption", "coupling structure; not settable without editing world.py; needs a source"),
    "ceiling common cause 0.25 b + 0.15 h": ("structural assumption", "shared learner factor behind cross-topic correlation; not settable without editing world.py; needs a source"),
    "starting level 0.12 k-tilde exp(0.2 h)": ("needs a source", "starting level and the forgetting floor's lower bound ('no source', prior-spread audit); not settable without editing world.py, so unscreened; likely influential"),
    "self-concept build draws 0.3 / 0.5": ("scale choice", "initial self-concept spread; sets V8E_SIG0 = hypot(.3, .5); scale of an internal state"),
    "choose(newest_share=0.7)": ("convenience default", "curriculum design: share of practice on the newest component (a platform policy, not a learner parameter)"),
    "choose(composite_share=0.3)": ("convenience default", "curriculum design: share of composite items (a platform policy)"),
    "practice_game(days=40)": ("convenience default", "length of the practice-game harness window"),
    "mis_set(spill=SPILL)": ("structural assumption", "reads SPILL at definition time (fix queue row 14: an override of SPILL only partly applies)"),
}


def rationale(r: dict, scr: dict, why_unscreened: str | None, L: dict, meta: dict) -> tuple:
    """(class, one line). Classes: scale choice, convenience default, insensitive across range, structural assumption,
    needs a source, not read at defaults, reviewed (phase 2), fitted (target side)."""
    if L.get("rationale"):
        return "structural assumption", L["rationale"]
    if r["name"] in LITERAL_RATIONALE:
        return LITERAL_RATIONALE[r["name"]]
    if r["provenance_class"] == "LITERATURE-CALIBRATED":
        return "fitted (target side)", "fitted to published target rows; see fitted_or_tuned_to and divergence"
    if r["kind"] == "evaluator default":
        b = r.get("basis", "")
        if "bracket" in b or "/ 2 and x 2" in b:
            return "scale choice", "plausible-world bracket for the evaluator's range (x0.5/x2 by judgement)"
        return "convenience default", "evaluator design or report default: " + b[:120]
    if r["kind"].startswith("spec default"):
        return "convenience default", "categorical intake default, never a number (check_specs.py); 'unknown' where no source"
    if why_unscreened and "not read at world.py's defaults" in why_unscreened:
        return "not read at defaults", why_unscreened + "; its influence belongs to the switch's own study"
    if why_unscreened:
        return "structural assumption", why_unscreened
    s = scr.get(r["name"])
    if s is None:
        return "needs a source", "screened, no completed run"
    lev = "both levels" if len(s["levels"]) > 1 else "upper level only (Amendment 3)"
    if L:
        return ("needs a source" if s["detected"] or (s.get("I2") or 0) > 1 else "insensitive across range",
                f"reviewed (phase 2): {L.get('agreement')}, grade {L.get('grade')}; screen I {s['I']:.2f}, {lev}")
    if s["detected"]:
        return "needs a source", f"influential (I {s['I']:.2f} >= 1, {lev}) with no review entry"
    if (s.get("I2") or 0) > 1:
        return "needs a source", (f"insensitive on the registered reading (I {s['I']:.2f}, {lev}); the secondary reading moves "
                                  f"one held-out key by {s['Tmax']:.1f} base SDs at N 500 (Tmax95 {meta['null']['Tmax95']:.1f})")
    return "insensitive across range", (f"I {s['I']:.2f} < 1 at {lev} (no held-out key beyond Tmax95 "
                                        f"{meta['null']['Tmax95']:.1f}, no evaluator output beyond E95 {meta['null']['E95']:.1f}); "
                                        "a judgement value is adequate at this resolution")


def build() -> dict:
    prov = json.loads((AUD / "constant-provenance.json").read_text())["records"]
    reg = {e["name"]: e for e in yaml.safe_load((HERE / "constants.yaml").read_text())["entries"]}
    lit = (yaml.safe_load(LIT.read_text()) or {}).get("constants", {}) if LIT.exists() else {}
    pri = priors()
    scr = screen()
    meta = scr.get("_meta", {})
    recs = []
    for r in prov:
        if r["provenance_class"] not in ("JUDGEMENT", "LITERATURE-CALIBRATED"):
            continue
        name = r["name"]
        why = unscreened_reason(r)
        L = lit.get(name) or {}
        b, targets = basis(name, reg, lit, r["provenance_class"])
        s = scr.get(name)
        rat = rationale(r, scr, why, L, meta)
        rec = {"name": name, "kind": r["kind"], "provenance_class": r["provenance_class"],
               "owner_mechanism": r["mechanism_owner"], "shared_with": r.get("shared_with", []),
               "value": r["value"], "registry_role": r.get("registry_role"), "configs": r.get("configs", []),
               "basis": b, "fitted_or_tuned_to": targets,
               "screened": why is None and r["provenance_class"] == "JUDGEMENT", "not_screened_because": why,
               "influence": s, "prior": pri.get(name),
               "reviewed": bool(L), "sources": L.get("sources", []), "published_value_or_range": L.get("published"),
               "agreement": L.get("agreement"), "grade": L.get("grade"),
               "direct_estimate_exists": L.get("direct_estimate_exists"),
               "divergence": L.get("divergence", "none" if L else None), "note": L.get("note"),
               "rationale_class": rat[0], "rationale": rat[1]}
        for f, allowed in (("agreement", AGREEMENT), ("divergence", DIVERGENCE)):
            assert rec[f] is None or rec[f] in allowed, (name, f, rec[f])
        recs.append(rec)
    names = {x["name"] for x in recs}
    stray = sorted(set(lit) - names)
    assert not stray, f"literature entries for constants not in scope: {stray}"
    return {"review": "judgement-parameter review, 12 Nov 2026 (judgement_review.py)",
            "inputs": ["out/audit/constant-provenance.json", "constants.yaml", "out/judgement-screen/screen.json",
                       str(PRIORS.relative_to(HERE)), str(LIT.relative_to(HERE))],
            "screen": meta, "records": recs}


def lit_map(res: dict) -> dict:
    return {"use": "name -> literature found by the judgement-parameter review; for constant_provenance.py to read "
                   "when it gains a literature-source field (values unchanged; agreement says whether ours fits)",
            "constants": {r["name"]: {"sources": r["sources"], "published": r["published_value_or_range"],
                                      "agreement": r["agreement"], "grade": r["grade"], "basis": r["basis"],
                                      "divergence": r["divergence"]}
                          for r in res["records"] if r["reviewed"]}}


def verify_dois():
    lit = yaml.safe_load(LIT.read_text())["constants"]
    seen = {}
    for name, L in lit.items():
        for s in L.get("sources", []):
            doi = s.get("doi")
            if not doi or doi in seen:
                continue
            try:
                req = urllib.request.Request(f"https://api.crossref.org/works/{doi}",
                                             headers={"User-Agent": "judgement-review/1.0"})
                with urllib.request.urlopen(req, timeout=30) as f:
                    m = json.load(f)["message"]
                seen[doi] = f"OK {m.get('author', [{}])[0].get('family')} {m['issued']['date-parts'][0][0]}: {m['title'][0][:80]}"
            except Exception as e:  # noqa: BLE001
                seen[doi] = f"FAIL {type(e).__name__}"
    for d, v in seen.items():
        print(d, v)
    return all(v.startswith("OK") for v in seen.values())


def summary(res):
    recs = res["records"]
    J = [r for r in recs if r["provenance_class"] == "JUDGEMENT"]
    from collections import Counter
    print("judgement records", len(J), "fitted records", len(recs) - len(J))
    print("basis", dict(Counter(r["basis"] for r in recs)))
    print("reviewed", sum(r["reviewed"] for r in recs), "agreement", dict(Counter(r["agreement"] for r in recs if r["reviewed"])))
    print("judgement -> direct-literature", sum(r["basis"] == "direct-literature" for r in J))
    print("divergence", dict(Counter(r["divergence"] for r in recs if r["reviewed"])))


def tables(res, top=40):
    """Markdown tables for the report (printed; pasted into out/audit/judgement-parameters-2026-11-12.md)."""
    recs = {r["name"]: r for r in res["records"]}
    rk = sorted([r for r in recs.values() if r["influence"]], key=lambda r: r["influence"]["rank"])
    f = lambda x: "-" if x is None else f"{x:.2f}"
    out = ["| rank | constant | owner | value | I | T | Tmax | E | C | levels | moved (abs z >= 3) | basis | literature | grade |",
           "|---:|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|---|"]
    for r in rk[:top]:
        s = r["influence"]
        mv = ", ".join(s["held_out_moved_3sd"][:3] + s["evaluator_moved_3sd"][:3]) or "-"
        out.append(f"| {s['rank']} | `{r['name']}` | {r['owner_mechanism']} | {r['value']} | {f(s['I'])} | {f(s['T'])} | "
                   f"{f(s.get('Tmax'))} | {f(s['E'])} | {f(s['C'])} | {'/'.join(sorted(s['levels']))} | {mv} | {r['basis']} | "
                   f"{r['agreement'] or 'not reviewed'} | {r['grade'] or '-'} |")
    print("\n".join(out))
    print()
    out = ["| constant | basis | value | published value or range | agreement | grade | divergence | sources |",
           "|---|---|---|---|---|---|---|---|"]
    for r in sorted([r for r in recs.values() if r["reviewed"]], key=lambda r: (r["provenance_class"] != "JUDGEMENT", r["name"])):
        src = "; ".join((s_.get("citation", "").split(".")[0] + (f" doi {s_['doi']}" if s_.get("doi") else "")) for s_ in r["sources"]) or "-"
        out.append(f"| `{r['name']}` | {r['basis']} | {r['value']} | {r['published_value_or_range']} | {r['agreement']} | {r['grade']} | "
                   f"{r['divergence']} | {src} |")
    print("\n".join(out))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--tables", action="store_true")
    ap.add_argument("--verify-dois", action="store_true")
    a = ap.parse_args(argv)
    if a.verify_dois:
        return 0 if verify_dois() else 1
    res = build()
    if a.tables:
        tables(res)
        return 0
    txt = json.dumps(res, indent=1, default=str) + "\n"
    mp = json.dumps(lit_map(res), indent=1, default=str) + "\n"
    if a.check:
        ok = OUT.exists() and OUT.read_text() == txt and MAP.exists() and MAP.read_text() == mp
        print("OK" if ok else "STALE: re-run judgement_review.py")
        return 0 if ok else 1
    OUT.write_text(txt)
    MAP.write_text(mp)
    summary(res)
    return 0


if __name__ == "__main__":
    sys.exit(main())
