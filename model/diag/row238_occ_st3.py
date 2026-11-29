"""
Fix-queue row 238 (19 Nov): the two statistics lab/callers.py names as reading G9 / G9_R102 / restudy that row 219's
readouts did not compute, occ_retest (OCC_rt_same, OCC_rt_week, OCC_retest_drop) and st3_stability (ST3_r1, ST3_r2,
ST3_r1b, ST3_true_r1, ST3_true_r2, ST3_true_r1b, ST3a_drop), read on Vbc and on Vbc + G9_R102, paired by seed. DEVELOPMENT
EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: not a flight result, a registration or an adoption. This docstring is
the pre-registration; it was committed alone, before any run. No pinned file, registry or targets file is edited: the
clone (lab/clone_lab.py, Lab.freeze() at HEAD, no edits) runs patterns.main as it stands.

WHY. Row 219's preflight (out/row219/preflight-TVbcR.json) names occ_retest and st3_stability as callers of what G9_R102
changes; both are computed only under patterns.HARNESS_OCCRT and patterns.HARNESS_ST3 (default 0), which neither row
219's TGT nor MAIN readout switched on. David adopts G9_R102 after rows 237 and 238 are read; this reads 238.

READOUT. MAIN238: diag/main_reads_103_104.main_readout unchanged, with patterns.HARNESS_OCCRT=1 and
patterns.HARNESS_ST3=1 appended to its harness override string (emulator_v2.H, patched in the job process only). Both
harnesses run on branches with their own streams, so every other statistic patterns.main returns must be unchanged
(floor F0). N 1500, C2, seeds 0-3 (row 219's seeds, so F0 can compare against its kept records). The record keeps the
harness keys and the digest of every other statistic.

SPECS (world constants by "set"): TVbc = Vbc (G9 1, G9_F1_SESS 4, G9_F1_RTRACE True); TVbcR = Vbc + G9_R102 1;
TVbcO = Vbc + OCC_SD 0.3 (the plant, floor F1).

FLOOR (nothing is read unless F0 and F1 pass; else "FLOOR FAIL: NOT READ" naming the check):
  F0  The harnesses are additive: on TVbc and TVbcR, seeds 0-3, the digest of every non-harness statistic equals row
      219's kept MAIN record (diag/out/row219/records/main-c2-n1500/edit/<spec>/seed<s>.json; seed 0 of TVbc and all
      of TVbcR are row 219's own runs, seeds 1-3 of TVbc are h1-memory-v2's kept records, which row 219's F1 tied to it).
  F1  Planted move: OCC_SD 0.3 adds a person-by-occasion error shared by one sitting's forms and fresh a week later, so
      it must RAISE OCC_retest_drop (TVbcO vs TVbc) by more than 3 paired SE. If it does not, the instrument cannot see
      a move of that size and no OCC null is read. There is no cheap plant of known direction for ST3 (its waves span
      the whole run); its nulls are reported only with their 3-SE resolution, as row 219 did for its unplanted keys.
  F2  G9_R102 takes: TVbcR differs from TVbc in the harness keys or the rest digest on some seed; else
      "G9_R102: INERT ON OCC AND ST3" (not a failure: the caller is named but does not move).

READ (TVbcR vs TVbc, paired by seed, h1_memory._paired at k = 3, the rule row 219 used): for each statistic its change,
paired SE and "MOVES +", "MOVES -" or "NO CLEAR MOVE (3 SE = x)". Against what each has:
  OCC_retest_drop  source criterion .06, band [.03, .08] (reviews/2026-11-05-occ-sd-source.md; OCC_SD's harness
                   check; report-only, not in targets.bands()).
  ST3_r1b          K48's one-year stability band [.71, .94] (PREREGISTRATION "ST3a multi-lag stability harness": the
                   Y2->Y3 one-year stability reported when the parked harness is switched on).
  ST3a_drop        sign only (> 0 passes; ST3a is PARKED: the design does not test what ST3a means).
  the rest         no band: sign and size only.
  Band direction: "toward", "away" or "inside" by distance to the band of the seed means, as row 219's beyond().
VERDICT: "ROW 238 READ: NO BANDED KEY AWAY" if neither OCC_retest_drop nor ST3_r1b moves away from its band at 3 SE
and ST3a_drop does not change sign; else "ROW 238 READ: AWAY (<keys>)", a disclosure for David's adoption decision
(all three keys are report-only or parked, so it is not a failed target), next action: read the key's mechanism under
G9_R102 (new fix-queue row). Either way every statistic's move is listed.

    nice -n 10 python3 diag/row238_occ_st3.py setup | runs | report
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout  # noqa: E402
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402

SCR = _paths.scratch_root() / "row238"
OUT = HERE / "out" / "row238"
KEEP = OUT / "records"
R219 = HERE / "out" / "row219" / "records" / "main-c2-n1500" / "edit"
H1 = HERE / "out" / "h1-memory-v2" / "records"
PYPATH = [str(HERE), str(WM / "lab")]
SEEDS = [0, 1, 2, 3]
VBC = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True}
SPECS = {"TVbc": {"set": dict(VBC)}, "TVbcR": {"set": {**VBC, "G9_R102": 1}},
         "TVbcO": {"set": {**VBC, "OCC_SD": 0.3}}}
HKEYS = ("OCC_", "ST3")
RD = Readout.custom("row238_occ_st3:readout", {"n": 1500}, name="main238-c2-n1500")
BANDS = {"OCC_retest_drop": (0.03, 0.08), "ST3_r1b": (0.71, 0.94)}


def readout(root, spec, seed, params):
    import clone_lab as CL
    import emulator_v2 as V2
    import main_reads_103_104 as M
    V2.H = V2.H + ",patterns.HARNESS_OCCRT=1,patterns.HARNESS_ST3=1"
    r = M.main_readout(root, spec, seed, params)
    allst = r["stats"]["all"]
    h = {k: v for k, v in allst.items() if k.startswith(HKEYS)}
    rest = {k: v for k, v in allst.items() if not k.startswith(HKEYS)}
    assert {"OCC_retest_drop", "ST3a_drop"} <= set(h), sorted(h)
    return {"stats": h, "rest_digest": CL.digest(rest), "digest": CL.digest(allst)}


def lab():
    return Lab(SCR / "lab", keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze()
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("clone at", sha)


def runs():
    L = lab()
    js = [L.job(RD, "edit", sp, s, pythonpath=PYPATH) for s in SEEDS for sp in SPECS]
    r = L.run(js, workers=int(os.environ.get("WORKERS", "3")))
    print(json.dumps({k: v for k, v in r.items() if k != "done"}, default=str)[:2000])


def _recs(L, spec):
    return L.load(RD, "edit", spec, SEEDS, strict=True)


def _kept_digest(spec, seed):
    p = R219 / spec / f"seed{seed}.json"
    if not p.exists() and spec == "TVbc":
        p = next(H1.glob(f"main-c2-n1500/edit/TVbc/seed{seed}.json"))
    return json.loads(p.read_text())["digest"]


def report():
    import h1_memory as H
    L = lab()
    R = {sp: _recs(L, sp) for sp in SPECS}
    F0 = {f"{sp} s{r['seed']}": r["rest_digest"] == _kept_digest(sp, r["seed"]) for sp in ("TVbc", "TVbcR") for r in R[sp]}
    plant = H._paired(R["TVbc"], R["TVbcO"]).get("OCC_retest_drop", {})
    F1 = bool(plant.get("sign") == "+")
    F2 = any(a["digest"] != b["digest"] for a, b in zip(R["TVbc"], R["TVbcR"]))
    ok = all(F0.values()) and F1
    rep = {"F0_harness_additive": F0, "F1_plant_OCC_SD_0.3": plant, "F1_pass": F1,
           "F2": "G9_R102 TAKES" if F2 else "G9_R102: INERT ON OCC AND ST3",
           "floor": "FLOOR PASS" if ok else "FLOOR FAIL: NOT READ (" + ", ".join(
               [k for k, v in F0.items() if not v] + ([] if F1 else ["F1"])) + ")"}
    if ok:
        keys = H._paired(R["TVbc"], R["TVbcR"])
        away = []
        for k, v in keys.items():
            if v.get("identical"):
                v["read"] = "IDENTICAL"
                continue
            v["read"] = f"MOVES {v['sign']}" if v["moves_3se"] else f"NO CLEAR MOVE (3 SE = {3 * v['se']:.4f})"
            if k in BANDS:
                lo, hi = BANDS[k]
                d = lambda x: max(lo - x, 0.0, x - hi)  # noqa: E731
                v["band"] = [lo, hi]
                v["band_move"] = ("away" if d(v["after"]) > d(v["before"]) else
                                  "toward" if d(v["after"]) < d(v["before"]) else "inside")
                if v["moves_3se"] and v["band_move"] == "away":
                    away.append(k)
        st = keys.get("ST3a_drop", {})
        if not st.get("identical") and st.get("moves_3se") and (st["before"] > 0) != (st["after"] > 0):
            away.append("ST3a_drop (sign)")
        rep["reads"] = keys
        rep["verdict"] = "ROW 238 READ: NO BANDED KEY AWAY" if not away else f"ROW 238 READ: AWAY ({', '.join(away)})"
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    print(json.dumps({k: v for k, v in rep.items() if k != "reads"}, indent=1, default=float))
    for k, v in sorted(rep.get("reads", {}).items()):
        if v.get("identical"):
            print(f"  {k}: identical")
        else:
            print(f"  {k}: {v['before']:+.4f} -> {v['after']:+.4f} ({v['change']:+.4f}, SE {v['se']:.4f}) {v['read']}"
                  f" {v.get('band', '')} {v.get('band_move', '')}")


if __name__ == "__main__":
    {"setup": setup, "runs": runs, "report": report}[sys.argv[1]]()
