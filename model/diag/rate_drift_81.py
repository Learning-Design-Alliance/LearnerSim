"""
Fix-queue row 81 (approved week-1 item, David): the rival the screen meant to test under `effort/no-rate-drift`, read
on a CLONE, with PLAYBOOK 12.2 step 2a's expressibility floor, and given a state. DEVELOPMENT EVIDENCE ON SPENT SEEDS
AND SPENT TARGETS: nothing here is a flight result, a registration or a calibration, and no constant is adopted.
This docstring is the pre-registration; it was committed on its own (with the guard's dated amendment in
diag/missing_switches.py's docstring) before any run.

WHY. The rival screen set DRIFT_SD 0 for `effort/no-rate-drift`, but world.py reads DRIFT_SD only when "C" is in
world.RIVAL (world.py: build's w.drift, school_day's AR(1) update), and RIVAL is "" at HEAD: the switch was inert, the
base, and read PARK (equifinal) (rival audit: "drift is drawn only under RIVAL C; the base already has none"). So the
claim "the learning rate does not drift" IS THE BASE, and the form that differs from the base is DRIFT ON: v7a's rival C
(PREREGISTRATION.md "v7a"), an AR(1) drift on each learner's log learning rate, SD DRIFT_SD .4, half-life DRIFT_HALF
120 days, unrelated to standing. That form is screened here: drift on against off.

PINNED FILES ARE NOT EDITED, AND THE CLONE HAS NO EDIT: RIVAL, DRIFT_SD and DRIFT_HALF are world.py constants that
apply_overrides already reads, so the rival is an OVERRIDE (a string constant cannot travel by "set": the targets
readout writes repr()). head/ and edit/ are byte copies (asserted by their recorded hashes), so the null check is the
hash identity. lab/clone_lab.py; scratch shared/paths scratch_root()/drift81 (RSCREEN_SCRATCH points there for
rival_screen's KA spec loader). One worker at nice 10, one BLAS thread. Spent seeds 0-3. Per-seed records kept in
diag/out/rate-drift-81/records/ (clone_lab KEEP).

SPECS. DRIFT = {"override": ["RIVAL=C"]} (v7a's values, world.py defaults DRIFT_SD .4, DRIFT_HALF 120). PLANT =
{"override": ["RIVAL=C", "DRIFT_SD=1.2"]}: three times the drift, the instrument's check.

READOUTS (the rival screen's and Amendment 3's own, imported unchanged, same N and seeds):
  EVA  rival_screen.readout_eva (run 4's evaluator job at the centre, E1-E13), N 400.
  KA   rival_screen.readout_ka (B1-B8 at C0; known_answers.SPECS less B9), N 400.
  TGT  the 33 C2 targets (clone_lab Readout.targets), N 1500.
  SIG  missing_switches.readout_sig (patterns.main at C2 + HARNESS_IAFM, every statistic), N 500.
Comparison and flags by rival_screen.eva_compare, ka_compare, tgt_compare and classify (k = 3), imported unchanged.

THE SIGNATURE. v7a pre-registered three signatures to tell its rivals apart; for C: "the correlation between learners'
growth slope over the year and their starting level (C lowers it)" = patterns.main's SIG_slope_start_r, direction "-"
against the base; no printed size (the source is the programme's own v7a pre-registration; no literature value was
read). Reported beside, not judged: P8_pre_gain (v7a's purpose, P8b: prior level should not predict gains; C lowers
it), SIG_retest_r (rival A's signature; C should leave it), P8_pre_post.

FLOORS (nothing is read unless they pass; each failure is named and NOT READ):
  R0  the instrument is the screen's: head/base EVA comparison means, KA contrast D and the 33 targets' head means over
      seeds 0-3 equal diag/out/rival-screen/screen.json's base values (as recorded under `effort/no-rate-drift`, whose
      base is the screen's base) to 1e-9. Then the screen's floors F0-F3 (out/rival-screen/floor.json: null, planted
      rival, planted target, inert reshuffle; all FLOOR PASS) cover the EVA, KA and TGT flags here. Else the flags are
      "FLOOR FAIL: NOT READ" (the signature is still judged on SIG, whose floor is SP).
  I1  not inert: DRIFT's digest differs from head/base's on every readout at seed 0. If it equals on all four: "IS THE
      BASE" (a bug in the override; nothing read).
  SP  the signature readout sees drift: PLANT moves SIG_slope_start_r "-" at 3 paired SE (missing_switches.judge_floor).
      If not: the signature is SIGNATURE UNRESOLVED (the readout cannot see the rival's effect at three times its
      size), queued as a readout.

VERDICTS (fixed here; PLAYBOOK 12.0: settled with evidence, or a next action and a fix-queue row).
  Expressibility (12.2 2a), by missing_switches.judge_floor on SIG_slope_start_r, DRIFT vs base:
    "EXPRESSIBLE (sign; no printed size)" if "-" at 3 SE; "NOT YET EXPRESSIBLE (no change clear at 3 SE)" if SP passed
    and DRIFT is null (the switch at its value cannot produce its signature on the readout; next action a switch fix or
    the dial's range, with a row); "NOT YET EXPRESSIBLE (wrong direction)" if "+".
  State of DRIFT, only if EXPRESSIBLE (as missing_switches.classify_all does for the screen's rivals):
    a screen class with ENSEMBLE or CANDIDATE FIX (rival_screen.classify): that class, with its next action and row
      (ENSEMBLE: a discriminating-design search; CANDIDATE FIX: a joint fit with the switch as a dial);
    else "TESTED: DISFAVOURED" if any KA-AWAY or target AWAY flag, with what moved, how far and the SE;
    else missing_switches.open_substate: "OPEN: NEEDS A DESIGN" (a real SIZE flag), "OPEN: NEEDS A JOINT FIT" (targets
      MOVED inside or sideways), "OPEN: NEEDS A TARGET" (nothing moves beyond seed SD): with a row; for NEEDS A TARGET
      the signature statistic (r(start, growth) over a school year) goes to the data-expert as a candidate target.
  `effort/no-rate-drift` itself: "IS THE BASE", settled, with the guard's evidence (its screen record equals the
  base's on every readout; diag/missing_switches.py inert_guard) and this file's result as its rival's state.

    python3 diag/rate_drift_81.py setup    # freeze (no edits), specs DRIFT and PLANT
    python3 diag/rate_drift_81.py floor    # R0 (head/base EVA, KA, TGT seeds 0-3), I1 (seed 0), SP (SIG base, PLANT)
    python3 diag/rate_drift_81.py run      # DRIFT on EVA, KA, TGT, SIG, seeds 0-3
    python3 diag/rate_drift_81.py report   # diag/out/rate-drift-81/report.json
"""
from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
REPO = layout.repo(WM)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))
SCR = _paths.scratch_root() / "drift81"
os.environ.setdefault("RSCREEN_SCRATCH", str(SCR))  # rival_screen._ka_specs reads it (registered under not_data)
OUT = HERE / "out" / "rate-drift-81"
KEEP = OUT / "records"
SEEDS = [0, 1, 2, 3]
WORKERS = 1
K = 3.0
RID = "effort/no-rate-drift"
SPECS = {"DRIFT": {"override": ["RIVAL=C"]}, "PLANT": {"override": ["RIVAL=C", "DRIFT_SD=1.2"]}}
SIGNATURE = "SIG_slope_start_r"
REPORTED = ("P8_pre_gain", "SIG_retest_r", "P8_pre_post")


def _mods():
    sys.path.insert(0, str(HERE))
    import rival_screen as RS
    import missing_switches as MS
    sys.path.pop(0)
    return RS, MS


def readouts():
    RS, _ = _mods()
    KA = RS._ka_specs()
    specs = {k: v for k, v in KA.SPECS.items() if k != "B9"}
    R = Readout
    return {"EVA": R.custom("rival_screen:readout_eva", {"n": 400}, name="eva-n400"),
            "KA": R.custom("rival_screen:readout_ka", {"n": 400, "specs": specs}, name="ka-c0-n400"),
            "TGT": R.targets(1500),
            "SIG": R.custom("missing_switches:readout_sig", {"n": 500}, name="sig-n500")}


def lab():
    return Lab(SCR / "lab", keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze()
    for k, v in SPECS.items():
        L.add_spec(k, v)
    m = L.meta
    assert m["hashes"]["head"] == m["hashes"]["edit"], "edit/ must be a byte copy of head/"
    print("clone at", sha, "in", L.dir)


def _jobs(L, rd, tree, name, seeds):
    return [L.job(rd, tree, name, s, pythonpath=[str(HERE)]) for s in seeds]


def _run(L, js):
    res = L.run(js, workers=WORKERS, quiet=False)
    for f in res["failed"]:
        print("FAILED:", f, flush=True)
    assert not res["failed"], "jobs failed"


def _st(L, rd, tree, name, seeds=SEEDS):
    return {r["seed"]: r["stats"] for r in L.load(rd, tree, name, seeds, strict=True)}


def floor():
    L = lab()
    R = readouts()
    OUT.mkdir(parents=True, exist_ok=True)
    m = L.meta
    assert m["hashes"]["head"] == m["hashes"]["edit"], "edit/ is not a byte copy of head/"
    js = []
    for k in ("EVA", "KA", "TGT", "SIG"):
        js += _jobs(L, R[k], "head", "base", SEEDS) + _jobs(L, R[k], "edit", "DRIFT", [0])
    js += _jobs(L, R["SIG"], "edit", "PLANT", SEEDS)
    _run(L, js)
    RS, MS = _mods()
    KA = RS._ka_specs()
    scr = json.loads((HERE / "out" / "rival-screen" / "screen.json").read_text())["rivals"][RID]
    be, bk, bt = _st(L, R["EVA"], "head", "base"), _st(L, R["KA"], "head", "base"), _st(L, R["TGT"], "head", "base")
    worst = {"EVA": 0.0, "KA": 0.0, "TGT": 0.0}
    ev, _, _ = RS.eva_compare(be, be)
    for c, row in ev.items():
        worst["EVA"] = max(worst["EVA"], abs(row["base"]["mean"] - scr["eva"][c]["base"]["mean"]))
    kv, _, _ = RS.ka_compare(KA, bk, bk)
    for c, row in kv.items():
        if c in scr["ka"]:
            worst["KA"] = max(worst["KA"], abs(row["base"]["D"] - scr["ka"][c]["base"]["D"]))
    for k, row in scr["tgt_rows"].items():
        h = [bt[s][k] for s in SEEDS]
        if all(x is not None for x in h):
            worst["TGT"] = max(worst["TGT"], abs(sum(h) / len(h) - row["head"]))
    out = {"R0": {"max_abs_diff": worst, "reproduces": all(v <= 1e-9 for v in worst.values())}}
    out["I1"] = {k: {"base": L.load(R[k], "head", "base", [0])[0]["digest"],
                     "drift": L.load(R[k], "edit", "DRIFT", [0])[0]["digest"]} for k in R}
    for v in out["I1"].values():
        v["differs"] = v["base"] != v["drift"]
    sb, sp = _st(L, R["SIG"], "head", "base"), _st(L, R["SIG"], "edit", "PLANT")
    out["SP"] = MS.judge_floor([sb[s][SIGNATURE] for s in SEEDS], [sp[s][SIGNATURE] for s in SEEDS], "-")
    out["SP"]["verdict_floor"] = "FLOOR PASS" if out["SP"]["verdict"].startswith("EXPRESSIBLE") else "FLOOR FAIL: NOT READ"
    out["inert"] = not any(v["differs"] for v in out["I1"].values())
    (OUT / "floor.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps(out, indent=1, default=float))


def run():
    L = lab()
    R = readouts()
    f = json.loads((OUT / "floor.json").read_text())
    assert not f["inert"], "IS THE BASE: the override did nothing; nothing is run"
    js = []
    for k in ("EVA", "KA", "TGT", "SIG"):
        js += _jobs(L, R[k], "edit", "DRIFT", SEEDS)
    _run(L, js)
    print("DRIFT jobs done")


def report():
    import numpy as np
    L = lab()
    R = readouts()
    RS, MS = _mods()
    KA = RS._ka_specs()
    f = json.loads((OUT / "floor.json").read_text())
    rep = {"label": "development evidence on spent seeds and targets; fix-queue row 81", "floor": f,
           "commit": L.meta["commit"], "seeds": SEEDS, "k": K, "rival": "drift on (RIVAL C, DRIFT_SD .4, DRIFT_HALF 120)"}
    sb, sd = _st(L, R["SIG"], "head", "base"), _st(L, R["SIG"], "edit", "DRIFT")
    ex = MS.judge_floor([sb[s][SIGNATURE] for s in SEEDS], [sd[s][SIGNATURE] for s in SEEDS], "-")
    if f["SP"]["verdict_floor"] != "FLOOR PASS" and not ex["verdict"].startswith("EXPRESSIBLE"):
        ex["verdict"] = "SIGNATURE UNRESOLVED (the readout does not see drift at three times its size)"
    rep["expressibility"] = {"signature": SIGNATURE, **ex}
    rep["reported"] = {}
    for k in REPORTED:
        b = np.array([sb[s][k] for s in SEEDS])
        d = np.array([sd[s][k] for s in SEEDS])
        ps = MS.psign(d - b)
        rep["reported"][k] = {"base": float(b.mean()), "drift": float(d.mean()), "change": ps["mean"], "paired_se": ps["se"],
                              "sign_k3": ps["sign"]}
    be, bk = _st(L, R["EVA"], "head", "base"), _st(L, R["KA"], "head", "base")
    re_, rk = _st(L, R["EVA"], "edit", "DRIFT"), _st(L, R["KA"], "edit", "DRIFT")
    ev, ef, es = RS.eva_compare(be, re_)
    kv, kf, ka = RS.ka_compare(KA, bk, rk)
    tg = RS.tgt_compare(L, R["TGT"], "DRIFT", SEEDS)
    flags_ok = f["R0"]["reproduces"]
    flags = {"advice": ef, "size": es, "ka_toward": kf, "ka_away": ka, "tgt_in": tg["IN"], "tgt_moved": tg["MOVED"],
             "tgt_away": tg["AWAY"]}
    cls = RS.classify(ef, kf, tg["IN"], tg["MOVED"], ka, es) if flags_ok else "FLOOR FAIL: NOT READ"
    rep["screen"] = {"eva": ev, "ka": kv, "tgt": {k: tg[k] for k in ("MOVED", "IN", "AWAY", "loose_moved_beyond_seed_sd")},
                     "tgt_rows": {k: {x: r[x] for x in ("head", "edit", "change", "head_seed_sd", "paired_se", "identical")}
                                  for k, r in tg["side_effects"]["rows"].items()},
                     "flags": flags, "class": cls,
                     "max_dp_pos": max(abs(v["p_pos_rival"] - v["p_pos_base"]) for c, v in ev.items() if not v.get("level_only"))}
    away = ka + [f"target {k} away" for k in tg["AWAY"]]
    v = ex["verdict"]
    if not flags_ok:
        state = "FLOOR FAIL: NOT READ (R0)"
    elif not v.startswith("EXPRESSIBLE"):
        state = v
    elif "ENSEMBLE" in cls or "CANDIDATE FIX" in cls:
        state = cls
    elif away:
        state = "TESTED: DISFAVOURED"
    else:
        state = MS.open_substate({"flags": flags, "eva": ev})
    rep["state"] = state
    rep["away"] = away
    rep["no_rate_drift"] = {"state": "IS THE BASE", "settled": True,
                            "evidence": "screen record equal to the base's on every readout (inert_guard); world.py reads "
                                        "DRIFT_SD only under RIVAL C"}
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    print(json.dumps({k: rep[k] for k in ("expressibility", "reported", "state", "away")}, indent=1, default=float))
    print("flags:", json.dumps(flags), "class:", cls)
    for k, r in rep["screen"]["tgt_rows"].items():
        if abs(r["change"]) > r["head_seed_sd"]:
            print(f"  {k:32s} {r['head']:+.4f} -> {r['edit']:+.4f} ({r['change']:+.4f}, SE {r['paired_se']:.4f}, sd {r['head_seed_sd']:.4f})")


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    {"setup": setup, "floor": floor, "run": run, "report": report}.get(
        cmd, lambda: (_ for _ in ()).throw(SystemExit(__doc__)))()


if __name__ == "__main__":
    main()
