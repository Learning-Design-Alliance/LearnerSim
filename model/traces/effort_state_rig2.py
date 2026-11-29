"""Rig 2 (scale model, N = 500, spent seeds 0-2) for the effort-state candidate: rules in
traces/effort_state_rig.md ("Rig 2"), written before any run. Arms: the flight-1 attempt-2 candidate (f1occ, its
switches and harness flags as a working note not in this repository) and the same plus STATE_HL_SHORT = <rig 1's value>.

    sh traces/effort_state_rig/run2.sh            # the six runs (one core, resume-safe)
    python3 traces/effort_state_rig2.py           # traces/effort_state_rig/rig2.json and the tables

Reads only the runs' own patterns JSON. No corpus; nothing unpublished.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
OUT = WM / "out"
RIG = HERE / "effort_state_rig"
SEEDS = [0, 1, 2]
import os
ARMS = {"f1": "f1occ-hc500", "cand": os.environ.get("CAND_TAG", "esr2-f1occ500-hl03")}  # f1: the 5 Nov runs (seed 0 re-run identical on 440 stats)
REF = "f1occ-hc500"  # drift check: the seed-0 re-run (esr2-f1occ500) is compared with it below


def load(tag):
    out = []
    for s in SEEDS:
        p = OUT / f"patterns-v7k-ee-{tag}-seed{s}.json"
        out.append(json.loads(p.read_text())["stats"])
    return out


def num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and np.isfinite(v)


def safe_stats():
    txt = (OUT / "WINDTUNNEL.md").read_text()
    return {m.group(1) for m in re.finditer(r"^\| (\S+) \|.*\*\*safe\*\* \|$", txt, re.M)}


def roles():
    import yaml
    d = __import__("targets_files").load(WM)
    ents = d.get("entries", d) if isinstance(d, dict) else d
    out = {}
    for e in (ents if isinstance(ents, list) else ents.values()):
        if isinstance(e, dict) and "key" in e:
            out[e["key"]] = e.get("role")
    return out


def main():
    import score as SC
    import score_flight1 as F
    arms = {a: load(t) for a, t in ARMS.items()}
    ref = load(REF)
    rerun = json.loads((OUT / "patterns-v7k-ee-esr2-f1occ500-seed0.json").read_text())["stats"]
    keys = sorted(set.intersection(*[set(r) for a in arms.values() for r in a]))
    keys = [k for k in keys if all(num(r[k]) for a in arms.values() for r in a)]
    drift = {k: abs(rerun[k] - ref[0][k]) for k in keys if num(rerun.get(k)) and num(ref[0].get(k))}
    spec, _, gr = F.build()
    rows = [(c.label, c.band, c.path) for c in spec.calibration if c.source == "patterns"]
    rows += [(n, tuple(t.band), t.key) for n, t in spec.counted.items()]
    safe, rl = safe_stats(), roles()
    gated = []
    for label, band, key in rows:
        rec = {"row": label, "key": key, "band": [float(band[0]), float(band[1])], "kind": "counted" if label in spec.counted else "calibration",
               "safe_at_n500": key in safe}
        for a, rs in arms.items():
            v = [r.get(key) for r in rs]
            if not all(num(x) for x in v):
                rec[a] = None
                continue
            m, sd = float(np.mean(v)), float(np.std(v, ddof=1))
            rec[a] = {"mean": m, "sd": sd, "in_band": bool(band[0] <= m <= band[1]),
                      "edge": bool(SC.edge_rows([(label, v, tuple(band))]))}
        if rec["f1"] and rec["cand"]:
            sd = np.sqrt((rec["f1"]["sd"] ** 2 + rec["cand"]["sd"] ** 2) / 2)
            rec["shift"] = rec["cand"]["mean"] - rec["f1"]["mean"]
            rec["shift_sd"] = float(rec["shift"] / sd) if sd > 0 else None
            rec["left_band"] = rec["f1"]["in_band"] and not rec["cand"]["in_band"]
            rec["entered_band"] = (not rec["f1"]["in_band"]) and rec["cand"]["in_band"]
        gated.append(rec)
    moved = []
    for k in keys:
        a, b = np.array([r[k] for r in arms["f1"]]), np.array([r[k] for r in arms["cand"]])
        sd = np.sqrt((a.var(ddof=1) + b.var(ddof=1)) / 2)
        z = (b.mean() - a.mean()) / (sd * np.sqrt(2 / 3)) if sd > 0 else (np.inf if b.mean() != a.mean() else 0.0)
        if abs(z) >= 3:
            moved.append({"key": k, "f1": float(a.mean()), "cand": float(b.mean()), "z": float(z), "role": rl.get(k),
                          "safe_at_n500": k in safe})
    moved.sort(key=lambda x: -abs(x["z"]))
    out = {"arms": ARMS, "seeds": SEEDS, "n_keys": len(keys),
           "code_drift_vs_5nov_f1occ_hc500": {"keys_compared": len(drift), "max_abs_diff": max(drift.values()) if drift else None,
                                              "keys_differing": sorted(k for k, v in drift.items() if v > 0)[:30]},
           "gated_rows": gated, "moved_z3": moved,
           "summary": {"gated_left_band": [g["row"] for g in gated if g.get("left_band")],
                       "gated_entered_band": [g["row"] for g in gated if g.get("entered_band")],
                       "gated_cand_edge_or_out": [g["row"] for g in gated if g.get("cand") and (g["cand"]["edge"])],
                       "gated_f1_edge_or_out": [g["row"] for g in gated if g.get("f1") and (g["f1"]["edge"])],
                       "moved_z3_by_role": {r: [m["key"] for m in moved if m["role"] == r] for r in sorted({str(m["role"]) for m in moved})}}}
    (RIG / os.environ.get("RIG2_OUT", "rig2.json")).write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps(out["summary"], indent=1))
    print(json.dumps(out["code_drift_vs_5nov_f1occ_hc500"], indent=1))


if __name__ == "__main__":
    main()
