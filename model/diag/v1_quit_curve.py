"""
Decision (David, 21 Nov 2026: "For V1 switch it on and test it"): can the measured quitting curve (QUIT_CURVE 2)
be switched on for the V1 base? DEVELOPMENT EVIDENCE ON SPENT SEEDS: nothing here is a registration and no
default is changed by this script. This docstring is the pass rule; it was committed alone, before any run.

THE SWITCH. world.py QUIT_CURVE (0 off: the old rule, bit-identical; 1 position term; 2 position term and the flattened
error-run step), QC_GAMMA .433, QC_KSTEP .181, QC_T0 6, from the stopping-hazard study
(out/candidate_quit_curve.json; dataset-derived, unpublished). Under 2, quit_chance's logit gains QC_GAMMA x
log2(max(t, QC_T0) / QC_T0) at sitting position t = slot + 1, and Q_RUN x err_run becomes Q_RUN x min(err_run, 1) +
QC_KSTEP x [err_run >= 2]. Rows 184 (a, b) give PS1/PS2's quit call and restudy's quit a slot, read
only under the switch; measured PS2_quit +.0066, PS2_share +.0064, PS1_spin -.0080 under QUIT_CURVE 2.

THE ARM. OVERRIDE = discrimination_v2.BASE_OV + "QUIT_CURVE=2"; no code edit. The base is discrimination_v2
Amendment 3's base runs (world defaults: QUIT_CURVE 0, G9 0), seeds 0-9, read from V1Q_BASE. Before this file was
written, the sha256 of every module in those runs' "code" field (world.py, patterns.py, targets.py, response.py,
iafm.py, consolidate.py, open_tasks.py, clean_switches.py) was checked against this tree: all equal. Arm runs: seeds
0-9, the same seeds, paired, written to V1Q_SCRATCH. The code check is row 262's Amendment 1 rule: the fingerprints of
base and arm must agree on every module both list, world.py and patterns.py must be among them, and a module listed by
one only must be harness (clean_switches.py, diag/v1_quit_curve.py, and the harness modules discrimination_v2 or this
script import: diag/*, lab/*), recorded.

PASS RULE (fixed here, before any run):
  R0 REPRODUCES. The base seed 0 re-run now under BASE_OV on this tree gives stats equal to the stored base seed 0
     (every key, exactly). Else the stored base is not this code's: stop, record BASE DOES NOT REPRODUCE.
  P0 EXPRESSES. QUIT_CURVE == 2 on the imported module (asserted per job), and on seed 0 at least one quitting statistic
     (PS1_spin, PS2_quit, PS2_share, quit_day_share, V8E4_quit_day_share, AT3_quit, V8E2_EVC3_value_quit) differs from
     the base. Else record INERT and stop.
  VERDICTS (row 262's rule). For every target in targets.yaml with role tuned or held-out and a band [lo, hi]: IN if
     lo <= mean over seeds 0-9 <= hi, else OUT; a non-finite or missing value on any seed: NOT COMPUTABLE (listed).
     Computed for base and arm on the same seeds. A FLIP IN -> OUT is a HARM; OUT -> IN is a GAIN (reported). A flip
     whose base or arm mean lies within one seed SE of the nearest band edge is labelled EDGE; it still counts. Every
     flip is reported with its direction (arm minus base, sign) and whether it moved toward or away from the band.
  KNOWN ANSWERS. The battery (clone_lab Readout.ka(), N 400, diag/known_answers.SPECS) on spent seeds 0-9, spec base {}
     on head/ against spec {QUIT_CURVE: 2} on edit/ of a clone frozen at this commit with no edits
     (Lab.ka_side_effects). Each contrast's verdict is known_answers' own (sign at 2 SE against the expected sign).
     A contrast PASS on base and not PASS on the arm (B6's composite included, reported-only B1_0d included) is a HARM;
     not PASS -> PASS is a GAIN; any other change of verdict or sign is reported. NOT EXPRESSIBLE is reported, not
     scored.
  DESIGN ADVICE (reported, not a criterion; disclosure 9 already states quitting's share of E1). Row 108's readout
     (diag/row108_advice.eva_readout: quit_curve's E1-E13 procedure plus each comparison's learner SDs, N 400) with
     row 108's harness flag evaluate.R58_DESIGN_FIX True, on world defaults (base_df) and with QUIT_CURVE 2 (qc2_df),
     all 31 spent seeds (0-31 less 12), paired; row 108's statistic and labels (row108_advice.summarise: g-bar, SE, the
     k = 3 interval against the margin m = .05) for E1, E2, E3, E6, E7, E9; every comparison whose label differs
     between the two is listed, and row 210's quitting share (E1 - E2) / E1 on each. Its floor, as row 108's: F0 null
     (head/ base {} equals edit/ base {}, digest, seed 0); F2 plant (qc2_df + R55_WE 2 against qc2_df, seeds 0-7: E6's
     paired change + at 3 SE and E1, E2, E3, E9 equal per seed); F3 resolution per row-108 comparison (row108_advice.
     floor_f3 on qc2_df); F4 the switch takes (E4 differs on every seed). F1 (reproducing H1's Vbc records) does not
     apply: this is not that stack. If F0 or F2 fails the advice is FLOOR FAIL: NOT READ (the decision does not use it).
  READ AND REPORTED (not criteria): every statistic in patterns.main's stats whose paired change is >= 3 base SDs (SD
     over base seeds 0-9), with sign and role. Rounded once, from the unrounded means.
  DECISION. No HARM (no target IN -> OUT, no KA PASS -> not PASS): "ADOPT FOR V1" (the main session then sets the
     default and registers QC_GAMMA, QC_KSTEP and QC_T0 as requires). Any HARM: "BRING TO DAVID", each harm
     listed with its direction.

    V1Q_BASE=<dv3 copy>/out/discrimination-v2/runs V1Q_SCRATCH=<dir> python3 diag/v1_quit_curve.py run   # resumable
    python3 diag/v1_quit_curve.py job <seed> [base]                                  # one patterns.main run
    V1Q_BASE=... V1Q_SCRATCH=... python3 diag/v1_quit_curve.py report   # out/v1-quit-curve/result.json
"""
from __future__ import annotations

import contextlib
import json
import math
import os
import subprocess
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
OUT = WM / "out" / "v1-quit-curve"
SEEDS = list(range(10))
EVS_SEEDS = sorted(set(range(32)) - {12})
PLANT_SEEDS = list(range(8))
QUIT_KEYS = ("PS1_spin", "PS2_quit", "PS2_share", "quit_day_share", "V8E4_quit_day_share", "AT3_quit",
             "V8E2_EVC3_value_quit")
ADVICE = ["E1", "E2", "E3", "E6", "E7", "E9"]
K = 3.0
DF = {"evaluate.R58_DESIGN_FIX": True}
PYPATH = [str(HERE), str(WM / "lab")]


def _dirs():
    b, s = os.environ.get("V1Q_BASE"), os.environ.get("V1Q_SCRATCH")
    assert b and s, "set V1Q_BASE and V1Q_SCRATCH"
    return Path(b), Path(s)


# ------------------------------------------------------------------------------------------------ patterns.main
def job(seed, which="qc2"):
    import discrimination_v2 as D
    seed = int(seed)
    assert seed in D.SPENT_DEV, seed
    assert which in ("qc2", "base"), which
    _, scr = _dirs()
    os.chdir(WM)
    os.environ["OVERRIDE"] = ",".join([D.BASE_OV] + (["QUIT_CURVE=2"] if which == "qc2" else []))
    os.environ["TAG"] = f"v1q-{which}"
    t0 = time.time()
    import world as W
    assert W.QUIT_CURVE == (2 if which == "qc2" else 0), W.QUIT_CURVE
    import patterns as P
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = WM / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    runs = scr / "runs"
    runs.mkdir(parents=True, exist_ok=True)
    tmp = runs / f"{which}-seed{seed}.tmp"
    tmp.write_text(json.dumps({"arm": which, "seed": seed, "override": os.environ["OVERRIDE"], "code": D._code_now(),
                               "quit_curve": W.QUIT_CURVE, "seconds": round(time.time() - t0, 1), "stats": d["stats"]},
                              default=float))
    tmp.replace(runs / f"{which}-seed{seed}.json")


def _patterns_stage(workers):
    _, scr = _dirs()
    runs = scr / "runs"
    runs.mkdir(parents=True, exist_ok=True)
    todo = [("base", 0)] + [("qc2", s) for s in SEEDS]
    todo = [t for t in todo if not (runs / f"{t[0]}-seed{t[1]}.json").exists()]
    live = []
    while todo or live:
        while todo and len(live) < workers:
            w, s = todo.pop(0)
            log = open(runs / f"{w}-seed{s}.log", "w")
            live.append((subprocess.Popen(["nice", "-n", "15", sys.executable, __file__, "job", str(s), w], cwd=WM,
                                          stdout=log, stderr=subprocess.STDOUT), w, s))
            print(f"start {w} {s}", flush=True)
        time.sleep(5)
        for p, w, s in list(live):
            if p.poll() is not None:
                live.remove((p, w, s))
                print(f"done {w} {s} rc={p.returncode}", flush=True)


# ------------------------------------------------------------------------------------------------ clone lab (EVS, KA)
def _lab():
    sys.path.insert(0, str(WM / "lab"))
    from clone_lab import Lab, Readout
    _, scr = _dirs()
    lab = Lab(scr / "lab", keep=False)
    if not lab.meta_path.exists():
        lab.freeze()
    lab.add_spec("base", {})
    lab.add_spec("qc2", {"set": {"QUIT_CURVE": 2}})
    lab.add_spec("base_df", {"harness": dict(DF)})
    lab.add_spec("qc2_df", {"set": {"QUIT_CURVE": 2}, "harness": dict(DF)})
    lab.add_spec("qc2_df_55", {"set": {"QUIT_CURVE": 2, "R55_WE": 2}, "harness": dict(DF)})
    return lab, Readout


def _evs(Readout):
    return Readout.custom("row108_advice:eva_readout", {}, name="evs-n400")


def _lab_stage(workers):
    lab, Readout = _lab()
    RD = _evs(Readout)
    stages = [[lab.job(RD, t, "base", 0, pythonpath=PYPATH) for t in ("head", "edit")],
              [lab.job(RD, "edit", sp, s, pythonpath=PYPATH) for sp in ("qc2_df", "qc2_df_55") for s in PLANT_SEEDS],
              [lab.job(RD, "edit", sp, s, pythonpath=PYPATH) for sp in ("base_df", "qc2_df") for s in EVS_SEEDS]]
    for jobs in stages:
        r = lab.run(jobs, workers=workers, nice=15)
        assert not r.get("failed"), r.get("failed")
    ka = lab.ka_side_effects("qc2", seeds=SEEDS, readout=Readout.ka(), preflight=False, workers=workers, nice=15)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "ka.json").write_text(json.dumps(ka, indent=1, default=float) + "\n")


def run(workers=3):
    _patterns_stage(workers)
    _lab_stage(workers)
    print("all runs done; run report", flush=True)


# ------------------------------------------------------------------------------------------------ report
def _num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def _mse(runs, k):
    v = [runs[s]["stats"].get(k) for s in SEEDS]
    if not all(_num(x) for x in v):
        return None
    m = sum(v) / len(v)
    sd = math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))
    return m, sd / math.sqrt(len(v)), sd


def _code_check(B, A):
    cb = {json.dumps(r["code"], sort_keys=True) for r in B.values()}
    ca = {json.dumps(r["code"], sort_keys=True) for r in A.values()}
    assert len(cb) == 1 and len(ca) == 1, "base or arm runs come from more than one code version"
    fb, fa = json.loads(cb.pop()), json.loads(ca.pop())
    shared = set(fb) & set(fa)
    assert {"world.py", "patterns.py"} <= shared, "world.py or patterns.py missing from a fingerprint"
    assert all(fb[f] == fa[f] for f in shared), "a shared module differs between base and arm"
    only = sorted(set(fb) ^ set(fa))
    assert all(f == "clean_switches.py" or f.startswith(("diag/", "lab/")) for f in only), \
        f"non-harness modules in one fingerprint only: {only}"
    return {f: fb[f] for f in sorted(shared)}, only


def report():
    import yaml
    base_dir, scr = _dirs()
    B = {s: json.loads((base_dir / f"base-seed{s}.json").read_text()) for s in SEEDS}
    A = {s: json.loads((scr / "runs" / f"qc2-seed{s}.json").read_text()) for s in SEEDS}
    R0 = json.loads((scr / "runs" / "base-seed0.json").read_text())
    assert all(a["quit_curve"] == 2 for a in A.values()) and R0["quit_curve"] == 0
    code, only = _code_check(B, A)
    _code_check({0: B[0]}, {0: R0})
    res = {"design": "diag/v1_quit_curve.py docstring (pass rule committed before any run)",
           "label": "development evidence on spent seeds", "seeds": SEEDS, "code": code, "harness_only": only}
    rep = R0["stats"] == B[0]["stats"]
    res["R0"] = {"reproduces": rep, "n_keys": len(B[0]["stats"]),
                 "differing": sorted(k for k in set(R0["stats"]) | set(B[0]["stats"])
                                     if R0["stats"].get(k) != B[0]["stats"].get(k))}
    b0, a0 = B[0]["stats"], A[0]["stats"]
    p0 = {k: {"base": b0.get(k), "arm": a0.get(k)} for k in QUIT_KEYS}
    expresses = any(b0.get(k) != a0.get(k) for k in QUIT_KEYS)
    res["P0"] = {"quit_keys": p0, "expresses": expresses}
    OUT.mkdir(parents=True, exist_ok=True)
    if not rep or not expresses:
        res["decision"] = "BASE DOES NOT REPRODUCE" if not rep else "INERT"
        (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
        return print(res["decision"])

    ents = __import__("targets_files").load(WM)["entries"]
    roles = {e["key"]: e.get("role") for e in ents}
    verdicts, harms, gains, nc = {}, [], [], []
    for e in ents:
        if e.get("role") not in ("tuned", "held-out") or not isinstance(e.get("band"), list):
            continue
        k, (lo, hi) = e["key"], e["band"]
        b, a = _mse(B, k), _mse(A, k)
        if b is None or a is None:
            verdicts[k] = {"role": e["role"], "verdict": "NOT COMPUTABLE", "base_ok": b is not None,
                           "arm_ok": a is not None}
            nc.append(k)
            continue
        vin = lambda m: lo <= m <= hi
        dist = lambda m: 0.0 if vin(m) else min(abs(m - lo), abs(m - hi))
        edge = lambda m, se: min(abs(m - lo), abs(m - hi)) <= se
        r = {"role": e["role"], "band": [lo, hi], "base": b[0], "base_se": b[1], "arm": a[0], "arm_se": a[1],
             "change": a[0] - b[0], "base_in": vin(b[0]), "arm_in": vin(a[0]),
             "toward_band": dist(a[0]) < dist(b[0]), "away_from_band": dist(a[0]) > dist(b[0])}
        r["flip"] = r["base_in"] != r["arm_in"]
        r["edge"] = r["flip"] and (edge(b[0], b[1]) or edge(a[0], a[1]))
        verdicts[k] = r
        if r["flip"]:
            (harms if r["base_in"] else gains).append(k)
    moved = {}
    for k in sorted(set(B[0]["stats"]) & set(A[0]["stats"])):
        b, a = _mse(B, k), _mse(A, k)
        if b is None or a is None or b[2] == 0:
            continue
        diffs = [A[s]["stats"][k] - B[s]["stats"][k] for s in SEEDS]
        z = (sum(diffs) / len(diffs)) / b[2]
        if abs(z) >= K:
            moved[k] = {"role": roles.get(k, "unregistered"), "z_base_sd": z, "base": b[0], "arm": a[0],
                        "sign": "+" if z > 0 else "-"}
    res.update({"verdicts": verdicts, "target_harms": harms, "target_gains": gains, "not_computable": nc,
                "edge_flips": [k for k in harms + gains if verdicts[k]["edge"]], "moved_3sd": moved})

    # known answers
    ka = json.loads((OUT / "ka.json").read_text())
    ka_h, ka_g, ka_other = [], [], {}
    for cid, r in ka["rows"].items():
        hv, ev = r.get("head_verdict", r.get("head")), r.get("edit_verdict", r.get("edit"))
        if hv == "PASS" and ev != "PASS":
            ka_h.append(cid)
        elif hv != "PASS" and ev == "PASS":
            ka_g.append(cid)
        elif hv != ev or r.get("head_sign") != r.get("edit_sign"):
            ka_other[cid] = {"base": hv, "arm": ev, "base_sign": r.get("head_sign"), "arm_sign": r.get("edit_sign")}
    for cid in ("B6",):
        hb, eb = ka["head"]["contrasts"].get(cid), ka["edit"]["contrasts"].get(cid)
        if hb and eb and hb.get("verdict") == "PASS" and eb.get("verdict") != "PASS" and cid not in ka_h:
            ka_h.append(cid)
    res["known_answers"] = {"harms": ka_h, "gains": ka_g, "other_changes": ka_other,
                            "rows": {c: {k: r.get(k) for k in ("head_verdict", "edit_verdict", "head_sign", "edit_sign",
                                                                "head_g", "edit_g", "change_D", "identical")}
                                     for c, r in ka["rows"].items()}}

    # design advice
    res["design_advice"] = _advice()
    allh = harms + ka_h
    res["decision"] = "ADOPT FOR V1" if not allh else "BRING TO DAVID"
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(res["decision"], "target harms:", harms, "gains:", gains, "KA harms:", ka_h, "KA gains:", ka_g,
          "moved:", len(moved), "advice changes:", res["design_advice"].get("changed"))


def _advice():
    import numpy as np
    import row108_advice as R8
    from clone_lab import paired_sign
    lab, Readout = _lab()
    RD = _evs(Readout)
    h0 = lab.load(RD, "head", "base", [0], strict=True)
    e0 = lab.load(RD, "edit", "base", [0], strict=True)
    F0 = bool(h0 and e0 and h0[0]["digest"] == e0[0]["digest"] and h0[0]["stats"] == e0[0]["stats"])

    def ld(sp, seeds):
        r = sorted(lab.load(RD, "edit", sp, seeds, strict=True), key=lambda x: x["seed"])
        assert [x["seed"] for x in r] == list(seeds), (sp, len(r))
        return r
    p0, p1 = ld("qc2_df", PLANT_SEEDS), ld("qc2_df_55", PLANT_SEEDS)
    ch = paired_sign([b["stats"]["E"]["E6"] - a["stats"]["E"]["E6"] for a, b in zip(p0, p1)], k=K)
    same = {e: all(a["stats"]["E"][e] == b["stats"]["E"][e] for a, b in zip(p0, p1)) for e in ("E1", "E2", "E3", "E9")}
    F2 = {"E6_change": ch, "unmoved_bit_identical": same, "pass": ch["sign"] == "+" and all(same.values())}
    base, arm = ld("base_df", EVS_SEEDS), ld("qc2_df", EVS_SEEDS)
    F4 = {"E4_differs_every_seed": all(a["stats"]["E"]["E4"] != b["stats"]["E"]["E4"] for a, b in zip(base, arm)),
          "E4_base": float(np.mean([r["stats"]["E"]["E4"] for r in base])),
          "E4_arm": float(np.mean([r["stats"]["E"]["E4"] for r in arm]))}
    F3 = {c: R8.floor_f3([r["stats"]["comp"][c]["g"] for r in arm]) for c in R8.ROW}
    out = {"seeds": EVS_SEEDS, "harness": DF, "floor": {"F0_null": F0, "F2_plant_R55": F2, "F3_resolution": F3,
                                                       "F4_switch_takes": F4}}
    if not (F0 and F2["pass"]):
        out["verdict"] = "FLOOR FAIL: NOT READ"
        return out
    comps = {}
    for nm, recs in (("base", base), ("arm", arm)):
        comps[nm] = {}
        for c in ADVICE:
            s = R8.summarise([r["stats"]["comp"][c]["g"] for r in recs], [r["stats"]["comp"][c]["d"] for r in recs])
            comps[nm][c] = {k: s[k] for k in ("g", "se_g", "d", "se_d", "P_plus")} | {"label": s["primary"]["label"],
                                                                                      "I3": s["primary"]["I3"]}
    changed = {c: {"base": comps["base"][c]["label"], "arm": comps["arm"][c]["label"]} for c in ADVICE
               if comps["base"][c]["label"] != comps["arm"][c]["label"]}
    for c in ADVICE:
        if c in R8.ROW and not F3[c]["pass"]:
            comps["arm"][c]["note"] = "F3 fails: PLANT TOO SMALL AT THIS MARGIN (the label is not settled advice)"
    share = {}
    for nm, recs in (("base", base), ("arm", arm)):
        e1 = np.array([r["stats"]["E"]["E1"] for r in recs])
        e2 = np.array([r["stats"]["E"]["E2"] for r in recs])
        share[nm] = {"E1": paired_sign(e1, k=K), "E2": paired_sign(e2, k=K), "E1_minus_E2": paired_sign(e1 - e2, k=K),
                     "share": float((e1.mean() - e2.mean()) / e1.mean())}
    out.update({"comparisons": comps, "changed": changed, "row210_share": share, "verdict": "FLOOR PASS; READ"})
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    {"run": lambda: run(int(os.environ.get("V1Q_WORKERS", "3"))),
     "job": lambda: job(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "qc2"),
     "report": report}[cmd]()
