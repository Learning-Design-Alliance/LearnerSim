"""
BASE: none of its own; it formats the final calibration re-scores' results (diag/final_rescores.py states the base).

Writes diag/out/final-rescores/SUMMARY.md from each re-score's result.json and the run's timing: per re-score the two
questions' verdicts (is the default rejected; which alternative leads), the recommendation, the targets that decided it,
the inadequacies, and the compute used. Reporting only: it reads no record of its own and decides nothing.

    python3 diag/final_rescores_summary.py [timing.json]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "final-rescores"
ORDER = (("R1", "row408-constants"), ("R8", "pk0-mixture"), ("R9", "r407-new"), ("R3", "e3-forgetting"),
         ("R4", "worked-example"), ("R5", "sleep-form"), ("R6", "storage-refit"))


def _p(x):
    return f"{x:.3f}"


def main(timing=None):
    L = ["# The final calibration's rival re-scores (25 Nov 2026)", "",
         "Registration and amendments: `diag/final_rescores.py` (docstring); placement: `PLACEMENT.md`. DEVELOPMENT "
         "EVIDENCE ON SPENT SEEDS. Settings only: no default, band, target, check or reference changed; the calibration "
         "pass adopts what is decided.", "",
         "Base for every re-score: the release base 27c8636ceda0d0c5 plus, as overrides, R401_SDF 2, NOTICE_K 8, "
         "SKIP_PAV .53, Q_RUN .74, SKIP_FORM 1 at SKIP_K 2.0 (row 412 records no base-rate recalibration: SKIP_BASE stays "
         "-3.5 and the skip share rises from about .035 to .116), EFF_HALF .4441 (ln .5 / ln .21) with ENG_EPISODE 1, and "
         "the reviewed bands as targets.bands() holds them.", "",
         "Q1: the default is REJECTED when its posterior against the admissible sourced alternatives is at most .05 and "
         "its bootstrap 97.5% bound at most .20. Q2: the leading alternative among the alternatives alone. A rejected "
         "default is replaced by the leader; runners-up disclosed.", ""]
    rows = []
    for rid, d in ORDER:
        f = OUT / d / "result.json"
        if not f.exists():
            L += [f"## {rid} ({d})", "", "No result.", ""]
            continue
        r = json.loads(f.read_text())
        L += [f"## {r['name']} ({d})", ""] + [f"    {x}" for x in r["verdict"]] + [""]
        if "q1" in r:
            q1, q2 = r["q1"], r.get("q2")
            dd = q1["families"][r["default"]]
            lead = q2["top"] if q2 else None
            lq = q2["families"][lead] if q2 else None
            drv = q1.get("drivers_top_vs_runner_up") or {}
            top3 = ", ".join(f"{t} {x:+.2f}" for t, x in sorted(drv.items(), key=lambda kv: -abs(kv[1]))[:3])
            L += [f"- Default {r['default']}: p {_p(dd['posterior'])} [{_p(dd['boot_2.5'])}, {_p(dd['boot_97.5'])}], "
                  f"P(top) {_p(dd['p_top'])}: {'REJECTED' if r['rejected'] else 'NOT REJECTED'}.",
                  (f"- Leader among the alternatives: {lead} p {_p(lq['posterior'])} [{_p(lq['boot_2.5'])}, "
                   f"{_p(lq['boot_97.5'])}], P(top) {_p(lq['p_top'])}." if lq else "- No admissible alternative."),
                  f"- Top of Q1: {q1['top']} against {q1.get('runner_up')}; deciding targets (log-lik of the best cells): "
                  f"{top3 or 'n/a'}.",
                  f"- Recommended default: {r['recommended']}.", ""]
            rows.append((r["name"], r["default"], "REJECTED" if r["rejected"] else "not rejected",
                         f"{_p(dd['posterior'])} [{_p(dd['boot_2.5'])}, {_p(dd['boot_97.5'])}]",
                         f"{lead} {_p(lq['posterior'])}" if lq else "none", r["recommended"]))
        else:
            rows.append((r["name"], r.get("default", "-"), "not read", "-", "-", r.get("default", "-") + " (stays)"))
    L += ["## Table", "", "| re-score | default | Q1 | default p [95%] | Q2 leader (p among alternatives) | recommended |",
          "|---|---|---|---|---|---|"] + ["| " + " | ".join(x) + " |" for x in rows] + [""]
    rec = {}
    for rid, d in ORDER:
        f = OUT / d / "result.json"
        if f.exists():
            r = json.loads(f.read_text())
            rec[rid] = (r.get("recommended", r.get("default")), r.get("default"))
    a4 = OUT / "e3-forgetting" / "result-amendment4.json"
    if a4.exists():
        r = json.loads(a4.read_text())
        L += ["## E3 forgetting, Amendment 4 (beside the registered FLOOR FAIL)", "", r["amendment"] + ".", ""]
        L += [f"    {x}" for x in r["verdict"]] + [""]
    bes = ["## Beside, deciding nothing", ""]
    for rid, d in ORDER[:3]:
        f = OUT / d / "result.json"
        if not f.exists():
            continue
        r = json.loads(f.read_text())
        u = r.get("unconstrained")
        if u:
            bes.append(f"- {r['name']}, every cell admitted (the guard's UNRESOLVED and INADMISSIBLE cells included): "
                       + "; ".join(f"{fm} {_p(u['families'][fm]['posterior'])} [{_p(u['families'][fm]['boot_2.5'])}, "
                                   f"{_p(u['families'][fm]['boot_97.5'])}]" for fm in u["order"]) + ".")
        nb = r.get("named_beside")
        if nb and rid == "R1":
            bes.append("- The guard's named keys on PAT (N 1500, 16 seeds, motivation settings on), per cell: "
                       + "; ".join(f"{c}: " + ", ".join(f"{k} {v['mean']:.3f} ({'in' if v['in_band'] else 'OUT'})"
                                                         for k, v in x.items()) for c, x in nb.items()) + ".")
    L += bes + [""]
    moved = [rid for rid in ("R8", "R9") if rid in rec and rec[rid][0] != rec[rid][1]]
    L += ["Row 412's skip form: " + ("RE-READ NEEDED (" + ", ".join(moved) + " recommends a change)." if moved else
          "no re-read needed (neither PK0 nor R407_NEW is recommended to change)."), ""]
    L += ["## Reused, not re-run", "",
          "- Row 412's skip form (independent causes I at SKIP_K 2): its read already sits on this base except the PK0 "
          "mixture and R407_NEW; it is re-read only if either is recommended above.",
          "- Pretesting's R56_POT .11248: a validity test (B8 reads -.059, PASS, on the current base).",
          "- E3's fitted laws POW-FIT, EXP-FIT, POW-WE (100 or more nats behind); their constants were also reused, not "
          "refitted, for MCM and RSIM.",
          "- Sleep arms C2, C3, C4, C1-NS, C4-NG; storage arms RK, PR, CAP8, NF (far behind in their tests).",
          "- Row 422's START_RHO and LESSON_PREP: not scored here (another study owns that question).", ""]
    if timing:
        t = json.loads(Path(timing).read_text())
        tot = sum(v["sum_s"] for v in t.values())
        L += ["## Compute", "", f"Local only, $0 rented. Lab jobs: {tot / 3600:.1f} core-hours over "
              f"{sum(v['n'] for v in t.values())} jobs.", "", "| readout | jobs | median s | max s | core-hours |",
              "|---|---|---|---|---|"]
        L += [f"| {k} | {v['n']} | {v['median_s']:.0f} | {v['max_s']:.0f} | {v['sum_s'] / 3600:.2f} |"
              for k, v in sorted(t.items())]
        L.append("")
    e3 = OUT / "e3-forgetting" / "result.json"
    if e3.exists() and "seconds" in json.loads(e3.read_text()):
        sec = json.loads(e3.read_text())["seconds"]
        L += [f"E3 scoring jobs: {sum(sum(v) for v in sec.values()) / 3600:.1f} core-hours (world caches beside).", ""]
    (OUT / "SUMMARY.md").write_text("\n".join(L) + "\n")
    print((OUT / "SUMMARY.md").read_text())


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
