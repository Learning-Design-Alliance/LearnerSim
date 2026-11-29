"""
Spread reports for flight.yaml revision 4's `untested-in-isolation` flags (rule: traces/windtunnel_rig1.md, section
"Revision 4", written before the runs). For each of the 13 mechanisms with no isolated test, its null (an OVERRIDE run
of patterns.py on spent seeds 0 and 1, N = 1,500) against the base runs of the same seeds, on flight 1's proxy targets.
DEPENDS when |mean paired delta| > 2 SE, SE = per_seed_sd (targets.yaml mc_se) x sqrt(1/2 + 1/2); a missing or NaN
value counts as DEPENDS. Writes traces/untested_spread/<mechanism>.json ({depends, rows}) and a summary table.

    python3 traces/untested_spread.py <dir of null runs> <dir of base runs>
    python3 traces/untested_spread.py <null dir> <base dir> --only chunking --base-pattern <pattern with {s}>

Null runs are <dir>/<mechanism>-s<seed>.json (patterns.py output); base runs <dir>/wtb-s<seed>.patterns.json.
`--only` writes one mechanism's report and replaces (or adds) only its row in SUMMARY.md, against the base files named
by `--base-pattern` (chunking, 6 Nov: sent it down this route after B07; its base is re-run at the current code,
README.md "Chunking flies flagged").
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT)); import targets_files; sys.path.pop(0)  # noqa: E402  (the registry's parts, read as one)
SEEDS = (0, 1)
NULLS = {
    "attribution-persistence": "no_attribution", "cognitive-load": "GAMMA_L=0, GAMMA_R=0", "coupling": "no_coupling",
    "effort-state": "no_state", "familiarity-recognition": "no_familiarity", "item-memory": "MEM_FAST=0, MEM_DUR=0",
    "lesson-attachment": "ENC_FLOOR=1 (partial)", "misconceptions": "no_misconceptions",
    "option-elimination": "no_elimination", "peer-help-networks": "no_peers",
    "response-and-within-task-learning": "RATE_B=0, RATE_V=0 (partial)", "task-class-rich-tasks": "no_task_class",
    "transfer-span": "no_span", "chunking": "no_chunks (DISC_H0=0)"}
ORIGINAL_13 = [m for m in NULLS if m != "chunking"]


def main(null_dir, base_dir, only=None, base_pattern="wtb-s{s}.patterns.json"):
    hand = yaml.safe_load((ROOT / "flight.yaml").read_text().split("# --- written by")[0])
    proxies = next(f for f in hand["flights"] if f["id"] == "next-answers")["proxies"]
    T = {e["key"]: e for e in targets_files.load(ROOT)["entries"]}
    sd = {k: T[k]["uncertainty"]["mc_se"]["per_seed_sd"] for k in proxies}
    base = {s: json.loads((Path(base_dir) / base_pattern.format(s=s)).read_text())["stats"] for s in SEEDS}
    out_dir = HERE / "untested_spread"
    out_dir.mkdir(exist_ok=True)
    table = []
    for m in ([only] if only else ORIGINAL_13):
        null = NULLS[m]
        rows, dep = [], []
        runs = {}
        for s in SEEDS:
            f = Path(null_dir) / f"{m}-s{s}.json"
            runs[s] = json.loads(f.read_text())["stats"] if f.exists() else None
        for k in proxies:
            ds = []
            for s in SEEDS:
                v = None if runs[s] is None else runs[s].get(k)
                b = base[s].get(k)
                ds.append(float(v) - float(b) if v is not None and b is not None and math.isfinite(float(v)) else float("nan"))
            delta = sum(ds) / len(ds)
            se = sd[k] * math.sqrt(1 / len(SEEDS) + 1 / len(SEEDS))
            verdict = "DEPENDS" if not math.isfinite(delta) or abs(delta) > 2 * se else "holds"
            if verdict == "DEPENDS":
                dep.append(k)
            rows.append({"key": k, "delta": delta, "per_seed_delta": ds, "se": se, "z": delta / se if se else None,
                         "verdict": verdict})
        rep = {"mechanism": m, "null": null, "seeds": list(SEEDS), "n": 1500, "flag": f"untested-{m}",
               "rule": "traces/windtunnel_rig1.md, Revision 4", "depends": dep, "rows": rows}
        if only:
            rep["base"] = base_pattern
            rep["rule"] += "; README.md 'Chunking flies flagged'"
        (out_dir / f"{m}.json").write_text(json.dumps(rep, indent=1) + "\n")
        table.append(f"| {m} | {null} | " + " | ".join(f"{r['delta']:+.3f} ({r['z']:+.1f}){' **D**' if r['verdict'] == 'DEPENDS' else ''}"
                                                     for r in rows) + " |")
    if only:
        f = out_dir / "SUMMARY.md"
        lines = [l for l in f.read_text().splitlines() if not l.startswith(f"| {only} |")]
        f.write_text("\n".join(lines + table) + "\n")
        print("\n".join(table))
        return
    md = ["| Mechanism | Null | " + " | ".join(f"{k} delta (z)" for k in proxies) + " |",
          "|---|---|" + "---|" * len(proxies)] + table
    (out_dir / "SUMMARY.md").write_text("# Untested-in-isolation spread (flight 1 proxies)\n\nD = DEPENDS (|z| > 2).\n\n"
                                        + "\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    a = sys.argv[1:]
    kw = {}
    if "--only" in a:
        kw["only"] = a[a.index("--only") + 1]
    if "--base-pattern" in a:
        kw["base_pattern"] = a[a.index("--base-pattern") + 1]
    main(a[0], a[1], **kw)
