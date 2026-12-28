#!/usr/bin/env python3
"""Write the work tables from the model's own registries, so they stay in step with the model.

Nothing here is kept by hand. Each row is read off a registry the model already keeps, and the tables are rewritten
whole on every run:

  kind                 read from                                         a row for every ...
  mechanism-rung       model/mechanisms.yaml, certainty.rung             mechanism below C6: its next rung, what blocks
                                                                         it (rung_blockers) and the next step it names
  unsourced-constant   model/constants.yaml                              constant flagged `unsourced` whose role is not
                                                                         structural (judgement, fitted or sourced)
  target-estimand      model/targets*.yaml (target_registry.ladder)      target short of T1: the estimand fields it has
                                                                         not established and nobody has settled:
                                                                         a field recorded as not reported in a source
                                                                         read in full is done (`settled`), and a
                                                                         held-out row's fields are kept privately
  target-fingerprint   model/targets*.yaml, discriminating               target no ablation singles out (discriminating
                                                                         is not `yes`): no mechanism's fingerprint
  target-age           model/targets*.yaml, age_status                   target whose source is not on-age (PART, OFF
                                                                         or unknown)
  rival-unscored       model/mechanisms.yaml, rivals[]                   named rival with no recorded evidence
                                                                         (repo_evidence empty): built and unscored, or
                                                                         not yet built
  experiment           model/mechanisms.yaml, rivals[].predictions       data prediction that tells a rival from the
                                                                         current form or another rival: a study design
                                                                         to run (the evidence already recorded for that
                                                                         rival is shown; read it before designing)

The output is a file, never a GitHub issue. A row becomes an issue only when contributing/backlog.yaml names it
(tools/backlog.py), which it does for the few that matter most; a constant that moves nothing does not need one. Each row
has a stable id (`<kind>/<entry>`), and shows its issue number where it has one. Constants are
listed in the order of contributing/constant-order.txt, those the results lean on most first. When
contributing/constant-effects.json is present (the sizes, once a release has published them), each row shows them too.

    python3 tools/issue_list.py            # write contributing/open-issues.md and contributing/open-issues.json
    python3 tools/issue_list.py --check    # exit 1 if the committed files differ from a fresh run
    python3 tools/issue_list.py --counts   # counts per kind only

The maintainers' overlay, contributing/issue-pruning.yaml, is applied last (`prune`): entries held while their work is
under way elsewhere, what would source a constant where a search has said, and rows no registry produces. Without it the
list is the registries' alone.

Reads only; standard library and PyYAML (and model/target_registry.py for the target ladder).
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
MODEL = ROOT / "model"
OUT_MD = ROOT / "contributing" / "open-issues.md"
OUT_JSON = ROOT / "contributing" / "open-issues.json"
PRUNING = ROOT / "contributing" / "issue-pruning.yaml"
EFFECTS = ROOT / "contributing" / "constant-effects.json"
ORDER = ROOT / "contributing" / "constant-order.txt"
BACKLOG = ROOT / "contributing" / "backlog.yaml"
REPO_URL = "https://github.com/Learning-Design-Alliance/LearnerSim"
sys.path.insert(0, str(MODEL))

RUNGS = ("C0", "C1", "C2", "C3", "C4", "C5", "C6")
RUNG_TEMPLATE = {  # .github/ISSUE_TEMPLATE file a rung's evidence is filed with
    "C0": "rung-c1-review.yml", "C1": "rung-c1-review.yml", "C2": "rung-c2-switch-closed-form.yml",
    "C3": "rung-c3-rival-test.yml", "C4": "rung-c4-data-test.yml", "C5": "rung-c5-flight-proposal.yml",
    "C6": "rung-c6-steward-run.yml"}
KIND_TITLE = {
    "mechanism-rung": "Help a mechanism climb a rung",
    "unsourced-constant": "Source a constant",
    "target-estimand": "Fill a target's estimand (T1)",
    "target-fingerprint": "Give a target a fingerprint",
    "target-age": "Confirm a target's age match",
    "rival-unscored": "Build or score a rival",
    "experiment": "Run an experiment that separates a rival",
    "maintenance": "New targets waiting for data",
}


def short(x, n=240) -> str:
    s = " ".join(str(x or "").split())
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"


def mechanisms() -> list:
    return yaml.safe_load((MODEL / "mechanisms.yaml").read_text(encoding="utf-8"))["mechanisms"]


def mechanism_issues(M) -> list:
    out = []
    for m in M:
        c = m.get("certainty") or {}
        rung = c.get("rung") or "none"
        if rung == RUNGS[-1]:
            continue
        nxt = RUNGS[0] if rung not in RUNGS else RUNGS[RUNGS.index(rung) + 1]
        step = c.get("next_step") or {}
        out.append({
            "id": f"mechanism-rung/{m['id']}", "kind": "mechanism-rung",
            "title": f"{m['id']}: from {rung} to {nxt}",
            "labels": ["kind:mechanism-rung", f"rung:{nxt}"],
            "template": RUNG_TEMPLATE[nxt],
            "entry": {"file": "model/mechanisms.yaml", "id": m["id"]},
            "rung": rung, "next_rung": nxt, "focus_score": c.get("focus_score"),
            "blockers": short(c.get("rung_blockers"), 400),
            "next_step": short(step.get("action") if isinstance(step, dict) else step, 400),
        })
    return sorted(out, key=lambda i: (-(i["focus_score"] or 0), i["id"]))


NO_COUNTERPART = "no measured counterpart"


def source_need(c: dict, needs: dict) -> str:
    """What would source the constant: the search's own words where one is recorded, else what its range rests on now."""
    if c["name"] in needs:
        return needs[c["name"]]
    r = c.get("range") or {}
    if NO_COUNTERPART in " ".join(str(r.get("basis") or "").split()):
        return "Nobody measures it directly: fit it to a published result, by a rule written first"
    return {"sourced": "A study that gives one value (its range is already sourced)",
            "analogue": "A study in the model's own units (its range comes from a nearby measure)",
            }.get(r.get("kind"), "Any published measure of it (its range is a judgement)")


def constant_issues() -> list:
    needs = (yaml.safe_load(PRUNING.read_text(encoding="utf-8")) or {}).get("needs") or {} if PRUNING.exists() else {}
    effects = json.loads(EFFECTS.read_text(encoding="utf-8"))["constants"] if EFFECTS.exists() else {}
    names = [x for x in ORDER.read_text(encoding="utf-8").split("\n") if x and x[0] != "#"] if ORDER.exists() else []
    place = {n: k for k, n in enumerate(names)}
    sys.path.insert(0, str(MODEL))
    import constants_registry as CR
    out = []
    for file, c in [(f, c) for f, entries in CR.by_file() for c in entries]:
        flags = c.get("flags") or []
        if "unsourced" not in flags or c.get("role") == "structural":
            continue
        drives = c.get("drives") or []
        out.append({
            "id": f"unsourced-constant/{c['name']}", "kind": "unsourced-constant",
            "title": f"Source {c['name']} ({c['role']})",
            "labels": ["kind:source", "kind:unsourced-constant"] + (["load-bearing"] if "load-bearing" in flags else []),
            "template": "add-source.yml",
            "entry": {"file": f"model/{file}", "id": c["name"]},
            "role": c["role"], "value": short(c.get("value"), 80), "drives": len(drives),
            "load_bearing": "load-bearing" in flags,
            "used_as": short(c.get("quantity_used"), 200), "line": c.get("line"),
            **({"targets_moved": (effects.get(c["name"]) or {}).get("moved"),
                "largest_move": (effects.get(c["name"]) or {}).get("largest")} if effects else {}),
            "would_source": source_need(c, needs),
        })
    return sorted(out, key=lambda i: (place.get(i["entry"]["id"], len(place)), i["id"]))


NOT_REPORTED = re.compile(r"unspecified: (as \w+\W+)?(not reported in|the source states no) ")


def settled(e: dict, field: str) -> bool:
    """Whether an estimand field nobody has filled is done all the same: the source was read in full and the entry records
    that it does not report the field, which is one of the two ways CONTRIBUTING.md closes it."""
    full = str((e.get("source") or {}).get("read_level", "")).upper().startswith("FULL")
    return full and bool(NOT_REPORTED.match(str((e.get("estimand") or {}).get(field)) + " "))


def target_issues() -> list:
    import target_registry as T
    ents = T.entries(T.load())
    out = []
    for k, e in sorted(ents.items()):
        held_out = "estimand" in (e.get("sealed_fields") or [])  # recorded, but not in this repository (D0068)
        missing = [] if held_out else [f for f in T.estimand_unstated(e) if not settled(e, f)]
        base = {"entry": {"file": "model/targets.yaml (and parts)", "id": k}, "role": e.get("role"),
                "rung": T.LADDER[T.ladder_rung(e)].split()[0] if T.ladder_rung(e) >= 0 else "none"}
        cite = short((e.get("source") or {}).get("citation"), 160)
        if missing:
            out.append({"id": f"target-estimand/{k}", "kind": "target-estimand", "title": f"{k}: state its estimand",
                        "labels": ["kind:target", "kind:target-estimand", "ladder:T1"], "template": "add-source.yml",
                        "missing": missing, "source": cite, **base})
        disc = (e.get("discriminating") or {}).get("value")
        if disc != "yes":
            out.append({"id": f"target-fingerprint/{k}", "kind": "target-fingerprint",
                        "title": f"{k}: no ablation singles it out",
                        "labels": ["kind:target", "kind:target-fingerprint", "ladder:T4"],
                        "template": "rung-c4-data-test.yml", "discriminating": disc,
                        "basis": short((e.get("discriminating") or {}).get("basis"), 200), **base})
        # no target-age issue: age is a lever, not a rung (T5 retired, 1 Dec 2026); a source's ages are part of its
        # estimand, which the target-estimand issue above already asks for
    return out


def rival_issues(M) -> tuple[list, list]:
    riv, exp = [], []
    for m in M:
        for j, r in enumerate(m.get("rivals") or []):
            name = r.get("id") or r.get("name") or f"rival-{j + 1}"
            rid = f"{m['id']}/{name}"
            has_ev = bool(r.get("repo_evidence"))
            built = bool(r.get("switch"))
            if not has_ev:
                riv.append({"id": f"rival-unscored/{rid}", "kind": "rival-unscored",
                            "title": f"{m['id']}: {'score' if built else 'build and score'} the rival '{name}'",
                            "labels": ["kind:rival", "rung:C3"], "template": "propose-rival.yml",
                            "entry": {"file": "model/mechanisms.yaml", "id": rid}, "built": built,
                            "switch": short(r.get("switch"), 120), "mechanism": short(r.get("mechanism"), 300),
                            "prediction": short(r.get("discriminating_prediction") or r.get("falsification_signature"), 300)})
            ev = r.get("repo_evidence")
            for n, p in enumerate(r.get("predictions") or []):
                if p.get("kind") != "data":
                    continue
                exp.append({"id": f"experiment/{rid}/{n + 1}", "kind": "experiment",
                            "title": f"{m['id']}: does '{name}' or '{p.get('vs', 'current')}' hold in data?",
                            "labels": ["kind:experiment", "rung:C4"], "template": "experiment.yml",
                            "entry": {"file": "model/mechanisms.yaml", "id": rid},
                            "hypothesis": short(r.get("mechanism"), 300), "against": p.get("vs"),
                            "prediction": short(p.get("statement"), 400),
                            "recorded_evidence": short(ev if isinstance(ev, str) else json.dumps(ev, default=str), 200)
                            if has_ev else "none",
                            "n": "from a simulator power run, planted at the size the two forms disagree by "
                                 "(not yet computed)"})
    return riv, exp


def build_raw() -> list:
    M = mechanisms()
    riv, exp = rival_issues(M)
    return mechanism_issues(M) + constant_issues() + target_issues() + riv + exp


def prune(raw: list) -> tuple[list, list]:
    """Apply contributing/issue-pruning.yaml, the maintainers' reviewed overlay on the generated tables:
      held     {id: reason}  entries left out while their work is under way elsewhere (they return when removed)
      extra    [{id, title, labels, note}]  rows no registry produces (kind `maintenance`)
    Returns the list and the held ids no longer in the generated list (reported, so the overlay stays current)."""
    if not PRUNING.exists():
        return raw, []
    P = yaml.safe_load(PRUNING.read_text(encoding="utf-8")) or {}
    held = dict(P.get("held") or {})
    out = [i for i in raw if i["id"] not in held]
    for x in P.get("extra") or []:
        out.append({"id": x["id"], "kind": "maintenance", "title": x["title"], "labels": list(x.get("labels", [])),
                    "note": short(x.get("note", ""), 1200)})
    return out, sorted(set(held) - {i["id"] for i in raw})


def issue_numbers() -> dict:
    """The rows that also have an open GitHub issue: {row id: number}, from contributing/backlog.yaml."""
    rows = yaml.safe_load(BACKLOG.read_text(encoding="utf-8"))["issues"] if BACKLOG.exists() else []
    return {r["id"]: r["issue"] for r in rows if r.get("id") and r.get("issue")}


def build() -> list:
    return prune(build_raw())[0]


def cell(s) -> str:
    return str(s if s is not None else "").replace("|", "\\|").replace("\n", " ")


def markdown(issues: list) -> str:
    kinds = list(KIND_TITLE)
    num = issue_numbers()
    count = {k: sum(1 for i in issues if i["kind"] == k) for k in kinds}
    L = ["# Work tables: everything the model's registries still lack", "",
         "**Looking for somewhere to start? Read [BACKLOG.md](BACKLOG.md)**, the short list of open issues that matter "
         "most. This file is the full list behind it. Anyone may take any row, whether or not it has an issue, or start a "
         "study no row names (CONTRIBUTING.md). Say which row in your pull request; no issue is needed.", "",
         "Written by `python3 tools/issue_list.py`; do not edit by hand. Every row is read off a registry the model "
         "keeps (the tool's docstring says which), so the tables move with the model.", "",
         "| kind | rows | issue template |", "|---|---:|---|"]
    tmpl = {"mechanism-rung": "per rung (`rung-c*.yml`)", "unsourced-constant": "`add-source.yml`",
            "target-estimand": "`add-source.yml`", "target-fingerprint": "`rung-c4-data-test.yml`",
            "target-age": "`add-source.yml`", "rival-unscored": "`propose-rival.yml`", "experiment": "`experiment.yml`",
            "maintenance": "none"}
    L += [f"| [{KIND_TITLE[k]}](#{k}) | {count[k]} | {tmpl[k]} |" for k in kinds]
    L += ["", f"{len(issues)} rows in all. Ids are stable (`<kind>/<entry>`); `open-issues.json` holds every field.", ""]
    cols = {
        "mechanism-rung": [("mechanism", lambda i: i["entry"]["id"]), ("rung", "rung"), ("next", "next_rung"),
                           ("focus", "focus_score"), ("what blocks it", "blockers"), ("next step", "next_step")],
        "unsourced-constant": [("constant", lambda i: f"`{i['entry']['id']}`"), ("value", "value"),
                               ("line in model/world.py", "line"), ("role", "role"),
                               *([("targets moved", lambda i: "not screened" if i["targets_moved"] is None
                                   else i["targets_moved"]), ("largest move", "largest_move")] if EFFECTS.exists() else []),
                               ("used as", "used_as"),
                               ("what would source it", "would_source")],
        "target-estimand": [("target", lambda i: i["entry"]["id"]), ("role", "role"), ("ladder", "rung"),
                            ("fields not established", lambda i: ", ".join(i["missing"])), ("source", "source")],
        "target-fingerprint": [("target", lambda i: i["entry"]["id"]), ("role", "role"),
                               ("discriminating", "discriminating"), ("basis", "basis")],
        "target-age": [("target", lambda i: i["entry"]["id"]), ("role", "role"), ("age", "age_status"),
                       ("note", "age_note")],
        "rival-unscored": [("mechanism / rival", lambda i: i["entry"]["id"]),
                           ("built", lambda i: "switch built" if i["built"] else "not built"),
                           ("rival", "mechanism"), ("what would tell it apart", "prediction")],
        "experiment": [("mechanism / rival", lambda i: i["entry"]["id"]), ("against", "against"),
                       ("prediction to test in data", "prediction"),
                       ("evidence already recorded", "recorded_evidence")],
        "maintenance": [("target", "title"), ("note", "note")],
    }
    for k in kinds:
        L += [f"## {KIND_TITLE[k]}", "", f'<a id="{k}"></a>', ""]
        rows = [i for i in issues if i["kind"] == k]
        if not rows:
            L += ["None open.", ""]
            continue
        if k == "unsourced-constant":
            L += ["The constants the model's results lean on most come first.", ""]
        if k == "unsourced-constant" and EFFECTS.exists():
            E = json.loads(EFFECTS.read_text(encoding="utf-8"))
            L += [f"How many of {E['targets']} targets move by one seed standard deviation or more when the "
                  "constant goes to either end of its range. The largest move is in the same unit. " + E["limits"]
                  + f" (Commit {E['simulator_commit'][:7]}.)", ""]
        c = cols[k] + [("issue", lambda i: f"[#{num[i['id']]}]({REPO_URL}/issues/{num[i['id']]})" if i["id"] in num else "")]
        L += ["| " + " | ".join(h for h, _ in c) + " |", "|" + "---|" * len(c)]
        for i in rows:
            L.append("| " + " | ".join(cell(f(i) if callable(f) else i.get(f)) for _, f in c) + " |")
        L.append("")
    return "\n".join(L)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--counts", action="store_true")
    a = ap.parse_args()
    issues, stale_overlay = prune(build_raw())
    if stale_overlay:
        print(f"note: {len(stale_overlay)} held id(s) in {PRUNING.relative_to(ROOT)} are no longer in the generated list "
              f"(remove them): {', '.join(stale_overlay[:8])}{' ...' if len(stale_overlay) > 8 else ''}")
    if a.counts:
        for k in KIND_TITLE:
            print(f"{k:20s} {sum(1 for i in issues if i['kind'] == k)}")
        return 0
    md = markdown(issues)
    js = json.dumps({"generated_by": "tools/issue_list.py", "issues": issues}, indent=1, ensure_ascii=False) + "\n"
    if a.check:
        stale = [p.relative_to(ROOT).as_posix() for p, t in ((OUT_MD, md), (OUT_JSON, js))
                 if not p.exists() or p.read_text(encoding="utf-8") != t]
        print("issue list current" if not stale else f"issue list stale: {', '.join(stale)} (run tools/issue_list.py)")
        return 1 if stale else 0
    OUT_MD.parent.mkdir(exist_ok=True)
    OUT_MD.write_text(md, encoding="utf-8")
    OUT_JSON.write_text(js, encoding="utf-8")
    print(f"wrote {OUT_MD.relative_to(ROOT)} and {OUT_JSON.relative_to(ROOT)}: {len(issues)} issues")
    return 0


if __name__ == "__main__":
    sys.exit(main())
