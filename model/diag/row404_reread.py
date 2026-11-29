"""
Row 404 (24 Nov 2026): world.py's defaults are now the release base (D0026), so running the code as it stands is the
release base. This script re-reads the two tests that were read on an older base, the V1 quitting-curve test
(diag/v1_quit_curve.py) and row 262's FAM_HALF_X test (diag/row262_fam_half.py), on the release base as it now is
(release_base.REL, with R401_SD 3, FACT_FIX 1, QUIT_CURVE 2, ...). DEVELOPMENT EVIDENCE ON SPENT SEEDS: nothing here is
a registration and no default is changed by it. This docstring is the pass rule; it was committed before any run.

Their recorded readings: the quitting test on world defaults "BRING TO DAVID" (G2_share IN -> OUT; H1_bottom OUT -> IN)
and on the earlier release base (diag/v1_release_base_reread.py: G9 family and OCC_SD only, FACT_FIX 0) "BRING TO
DAVID" (G2_share and V8E_ach_to_value IN -> OUT; known answers B2 and B6_novice gained; advice FLOOR FAIL: NOT READ).
Row 262 on world defaults "KEEP 3 AND DISCLOSE"; on the earlier release base "BRING TO DAVID" (H1_bottom IN -> OUT).
QUIT_CURVE 2 was adopted into the base since (D0009), and FAM_HALF_X 3 kept (the maintainer's decision).

ARMS, seeds 0-9 paired, patterns.main at N 1500 on discrimination_v2.BASE_OV (the harness flags) and world defaults:
  rel   world defaults, which equal release_base.REL (asserted: release_base.WORLD_DEFAULTS_ARE_REL, and every REL
        constant on the imported module).
  qc0   rel + QUIT_CURVE 0 (the quitting rule before the curve).
  fam1  rel + FAM_HALF_X 1 (row 262).
The quitting test reads the curve ON as the arm and OFF as the base, as its template did: base qc0, arm rel. Row 262's
reads base rel, arm fam1. The code check, the verdict rule, EDGE, the 3-SD list and the FACT-ENGINE marks are
diag/v1_release_base_reread.py's, imported from it (_code_check, _targets, _fact_contrasts).

QUITTING TEST (arm rel against base qc0):
  P0 EXPRESSES. On seed 0 at least one of v1_release_base_reread.QUIT_KEYS differs between qc0 and rel. Else INERT.
  VERDICTS. As the template: every tuned or held-out target with a band, mean over seeds 0-9; IN -> OUT a HARM,
     OUT -> IN a GAIN, EDGE labelled and counting.
  KNOWN ANSWERS. clone_lab Readout.ka() (N 400), seeds 0-9, on edit/ of a clone frozen at this commit with no edits:
     spec qc0 {"set": {QUIT_CURVE: 0}} as base against spec rel {} as arm (ka_compare); PASS -> not PASS (B6's
     composite and reported-only B1_0d included) a HARM, not PASS -> PASS a GAIN.
  DESIGN ADVICE (reported, not a criterion). Row 108's readout (row108_advice.eva_readout, N 400), harness
     evaluate.R58_DESIGN_FIX True: qc0_df against rel_df on the 31 spent seeds (0-31 less 12), paired; labels for E1,
     E2, E3, E6, E7, E9, every label that differs listed; row 210's quitting share. Floor: F0 null (head/ base {}
     against edit/ base {}, digest and stats, seed 0); F2 plant (rel_df + R55_WE 2 against rel_df, seeds 0-7: E6's
     paired change + at 3 SE, E1, E2, E3, E9 equal per seed); F3 resolution on rel_df; F4 the switch takes (E4 differs
     on every seed). F0 or F2 failing: FLOOR FAIL: NOT READ.
  DECISION. No HARM: "ADOPT FOR V1" (the curve stays in the base unquestioned). Any HARM: "BRING TO DAVID".
ROW 262 (arm fam1 against base rel):
  P0 EXPRESSES on v1_release_base_reread.FAM_KEYS, seed 0. VERDICTS as above. DECISION: 0 flips "KEEP 3 AND DISCLOSE";
     >= 1 flip "BRING TO DAVID".
CHANGED FROM THE RECORDED. For each test, the decision string, the set of target harms and gains and the known-answer
harms and gains are compared with the recorded readings above, and every difference is listed.

Rounded once, from the unrounded means. Raw runs live in R404_SCRATCH and are deleted once the report is written;
aggregates go to out/row404-reread/ (result.json, ka.json).

    R404_SCRATCH=<dir> R404_WORKERS=3 python3 diag/row404_reread.py run     # resumable
    python3 diag/row404_reread.py job <seed> <rel|qc0|fam1>                 # one patterns.main run
    R404_SCRATCH=<dir> python3 diag/row404_reread.py report
"""
from __future__ import annotations

import contextlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path[:0] = [str(WM), str(HERE)]
import release_base as RB  # noqa: E402
import v1_release_base_reread as V  # noqa: E402

OUT = WM / "out" / "row404-reread"
SEEDS = V.SEEDS
EVS_SEEDS, PLANT_SEEDS = V.EVS_SEEDS, V.PLANT_SEEDS
ARMS = {"rel": {}, "qc0": {"QUIT_CURVE": 0}, "fam1": {"FAM_HALF_X": 1.0}}
DF = V.DF
PYPATH = V.PYPATH
RECORDED = {
    "quit": {"world defaults": {"decision": "BRING TO DAVID", "target_harms": ["G2_share"],
                                "target_gains": ["H1_bottom"], "ka_harms": [], "ka_gains": []},
             "earlier release base": {"decision": "BRING TO DAVID", "target_harms": ["G2_share", "V8E_ach_to_value"],
                                      "target_gains": [], "ka_harms": [], "ka_gains": ["B2", "B6_novice"]}},
    "fam": {"world defaults": {"decision": "KEEP 3 AND DISCLOSE", "target_harms": [], "target_gains": []},
            "earlier release base": {"decision": "BRING TO DAVID", "target_harms": ["H1_bottom"], "target_gains": []}},
}


def _scr():
    s = os.environ.get("R404_SCRATCH")
    assert s, "set R404_SCRATCH"
    return Path(s)


def job(seed, arm):
    import discrimination_v2 as D
    seed = int(seed)
    assert seed in D.SPENT_DEV, seed
    assert arm in ARMS, arm
    assert RB.WORLD_DEFAULTS_ARE_REL, "world.py's defaults are not the release base"
    os.chdir(WM)
    os.environ["OVERRIDE"] = ",".join([D.BASE_OV] + [f"{k}={v}" for k, v in ARMS[arm].items()])
    os.environ["TAG"] = f"r404-{arm}"
    t0 = time.time()
    import world as W
    for k, v in {**RB.REL, **ARMS[arm]}.items():
        assert getattr(W, k) == v, (k, getattr(W, k), v)
    import patterns as P
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = WM / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    runs = _scr() / "runs"
    runs.mkdir(parents=True, exist_ok=True)
    tmp = runs / f"{arm}-seed{seed}.tmp"
    tmp.write_text(json.dumps({"arm": arm, "seed": seed, "override": os.environ["OVERRIDE"], "code": D._code_now(),
                               "consts": {k: getattr(W, k) for k in list(RB.REL) + ["FAM_HALF_X"]},
                               "seconds": round(time.time() - t0, 1), "stats": d["stats"]}, default=float))
    tmp.replace(runs / f"{arm}-seed{seed}.json")


def _patterns_stage(workers):
    runs = _scr() / "runs"
    runs.mkdir(parents=True, exist_ok=True)
    todo = [(a, s) for s in SEEDS for a in ARMS if not (runs / f"{a}-seed{s}.json").exists()]
    live = []
    while todo or live:
        while todo and len(live) < workers:
            a, s = todo.pop(0)
            log = open(runs / f"{a}-seed{s}.log", "w")
            live.append((subprocess.Popen(["nice", "-n", "15", sys.executable, __file__, "job", str(s), a], cwd=WM,
                                          stdout=log, stderr=subprocess.STDOUT), a, s))
            print(f"start {a} {s}", flush=True)
        time.sleep(5)
        for p, a, s in list(live):
            if p.poll() is not None:
                live.remove((p, a, s))
                print(f"done {a} {s} rc={p.returncode}", flush=True)


def _lab():
    sys.path.insert(0, str(WM / "lab"))
    from clone_lab import Lab, Readout
    lab = Lab(_scr() / "lab", keep=False)
    if not lab.meta_path.exists():
        lab.freeze()
    lab.add_spec("rel", {})
    lab.add_spec("qc0", {"set": {"QUIT_CURVE": 0}})
    lab.add_spec("rel_df", {"harness": dict(DF)})
    lab.add_spec("qc0_df", {"set": {"QUIT_CURVE": 0}, "harness": dict(DF)})
    lab.add_spec("rel_df_55", {"set": {"R55_WE": 2}, "harness": dict(DF)})
    return lab, Readout


def _lab_stage(workers):
    lab, Readout = _lab()
    from clone_lab import ka_compare
    RD = V._evs(Readout)
    OUT.mkdir(parents=True, exist_ok=True)
    if not (OUT / "ka.json").exists():
        h = lab.known_answers("qc0", "edit", SEEDS, Readout.ka(), workers=workers, nice=15)
        e = lab.known_answers("rel", "edit", SEEDS, Readout.ka(), workers=workers, nice=15)
        ka = ka_compare(h, e)
        ka.update({"spec": "rel (edit) against qc0 (edit)", "commit": lab.meta["commit"],
                   "label": "development evidence on spent seeds"})
        (OUT / "ka.json").write_text(json.dumps(ka, indent=1, default=float) + "\n")
    stages = [[lab.job(RD, t, "base", 0, pythonpath=PYPATH) for t in ("head", "edit")],
              [lab.job(RD, "edit", sp, s, pythonpath=PYPATH) for sp in ("rel_df", "rel_df_55") for s in PLANT_SEEDS],
              [lab.job(RD, "edit", sp, s, pythonpath=PYPATH) for sp in ("qc0_df", "rel_df") for s in EVS_SEEDS]]
    for jobs in stages:
        r = lab.run(jobs, workers=workers, nice=15)
        assert not r.get("failed"), r.get("failed")


def run(workers=3):
    _patterns_stage(workers)
    _lab_stage(workers)
    print("all runs done; run report", flush=True)


def _ka(ka):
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
    fact_c, fact_designs = V._fact_contrasts(ka)
    return {"harms": ka_h, "gains": ka_g, "other_changes": ka_other, "fact_engine_contrasts": fact_c,
            "fact_engine_designs": fact_designs,
            "rows": {c: {k: r.get(k) for k in ("head_verdict", "edit_verdict", "head_sign", "edit_sign", "head_g",
                                                "edit_g", "change_D", "identical")} for c, r in ka["rows"].items()}}


def _advice():
    import numpy as np
    import row108_advice as R8
    from clone_lab import paired_sign
    lab, Readout = _lab()
    RD = V._evs(Readout)
    h0 = lab.load(RD, "head", "base", [0], strict=True)
    e0 = lab.load(RD, "edit", "base", [0], strict=True)
    F0 = bool(h0 and e0 and h0[0]["digest"] == e0[0]["digest"] and h0[0]["stats"] == e0[0]["stats"])

    def ld(sp, seeds):
        r = sorted(lab.load(RD, "edit", sp, seeds, strict=True), key=lambda x: x["seed"])
        assert [x["seed"] for x in r] == list(seeds), (sp, len(r))
        return r
    p0, p1 = ld("rel_df", PLANT_SEEDS), ld("rel_df_55", PLANT_SEEDS)
    ch = paired_sign([b["stats"]["E"]["E6"] - a["stats"]["E"]["E6"] for a, b in zip(p0, p1)], k=V.K)
    same = {e: all(a["stats"]["E"][e] == b["stats"]["E"][e] for a, b in zip(p0, p1)) for e in ("E1", "E2", "E3", "E9")}
    F2 = {"E6_change": ch, "unmoved_bit_identical": same, "pass": ch["sign"] == "+" and all(same.values())}
    base, arm = ld("qc0_df", EVS_SEEDS), ld("rel_df", EVS_SEEDS)
    F4 = {"E4_differs_every_seed": all(a["stats"]["E"]["E4"] != b["stats"]["E"]["E4"] for a, b in zip(base, arm)),
          "E4_base": float(np.mean([r["stats"]["E"]["E4"] for r in base])),
          "E4_arm": float(np.mean([r["stats"]["E"]["E4"] for r in arm]))}
    F3 = {c: R8.floor_f3([r["stats"]["comp"][c]["g"] for r in arm]) for c in R8.ROW}
    out = {"seeds": EVS_SEEDS, "harness": DF,
           "floor": {"F0_null": F0, "F2_plant_R55": F2, "F3_resolution": F3, "F4_switch_takes": F4}}
    if not (F0 and F2["pass"]):
        out["verdict"] = "FLOOR FAIL: NOT READ"
        return out
    comps = {}
    for nm, recs in (("base", base), ("arm", arm)):
        comps[nm] = {}
        for c in V.ADVICE:
            s = R8.summarise([r["stats"]["comp"][c]["g"] for r in recs], [r["stats"]["comp"][c]["d"] for r in recs])
            comps[nm][c] = {k: s[k] for k in ("g", "se_g", "d", "se_d", "P_plus")} | {"label": s["primary"]["label"],
                                                                                      "I3": s["primary"]["I3"]}
    changed = {c: {"base": comps["base"][c]["label"], "arm": comps["arm"][c]["label"]} for c in V.ADVICE
               if comps["base"][c]["label"] != comps["arm"][c]["label"]}
    for c in V.ADVICE:
        if c in R8.ROW and not F3[c]["pass"]:
            comps["arm"][c]["note"] = "F3 fails: PLANT TOO SMALL AT THIS MARGIN (the label is not settled advice)"
    share = {}
    for nm, recs in (("base", base), ("arm", arm)):
        e1 = np.array([r["stats"]["E"]["E1"] for r in recs])
        e2 = np.array([r["stats"]["E"]["E2"] for r in recs])
        share[nm] = {"E1": paired_sign(e1, k=V.K), "E2": paired_sign(e2, k=V.K),
                     "E1_minus_E2": paired_sign(e1 - e2, k=V.K), "share": float((e1.mean() - e2.mean()) / e1.mean())}
    out.update({"comparisons": comps, "changed": changed, "row210_share": share, "verdict": "FLOOR PASS; READ"})
    return out


def _against_recorded(test, now):
    out = {}
    for where, rec in RECORDED[test].items():
        diff = {k: {"recorded": v, "now": now.get(k)} for k, v in rec.items()
                if (sorted(now.get(k) or []) if isinstance(v, list) else now.get(k)) != (sorted(v) if isinstance(v, list) else v)}
        out[where] = {"changed": bool(diff), "differences": diff}
    return out


def report():
    runs = _scr() / "runs"
    R = {a: {s: json.loads((runs / f"{a}-seed{s}.json").read_text()) for s in SEEDS} for a in ARMS}
    for a, rr in R.items():
        for r in rr.values():
            for k, v in {**RB.REL, **ARMS[a]}.items():
                assert r["consts"][k] == v, (a, k, r["consts"][k])
    ents = __import__("targets_files").load(WM)["entries"]
    res = {"design": "diag/row404_reread.py docstring (pass rule committed before any run)",
           "label": "development evidence on spent seeds", "seeds": SEEDS, "release_base": RB.REL,
           "world_defaults_are_rel": RB.WORLD_DEFAULTS_ARE_REL,
           "rel_seconds_mean": sum(r["seconds"] for r in R["rel"].values()) / len(SEEDS)}
    OUT.mkdir(parents=True, exist_ok=True)

    B, A = R["qc0"], R["rel"]
    code, only = V._code_check(B, A)
    q = {"base": "qc0 (QUIT_CURVE 0)", "arm": "rel (QUIT_CURVE 2)", "code": code, "harness_only": only}
    b0, a0 = B[0]["stats"], A[0]["stats"]
    q["P0"] = {"quit_keys": {k: {"base": b0.get(k), "arm": a0.get(k)} for k in V.QUIT_KEYS},
               "expresses": any(b0.get(k) != a0.get(k) for k in V.QUIT_KEYS)}
    if not q["P0"]["expresses"]:
        q["decision"] = "INERT"
    else:
        q.update(V._targets(B, A, ents))
        q["known_answers"] = _ka(json.loads((OUT / "ka.json").read_text()))
        q["design_advice"] = _advice()
        q["decision"] = "ADOPT FOR V1" if not (q["target_harms"] + q["known_answers"]["harms"]) else "BRING TO DAVID"
        q["against_recorded"] = _against_recorded("quit", {
            "decision": q["decision"], "target_harms": q["target_harms"], "target_gains": q["target_gains"],
            "ka_harms": q["known_answers"]["harms"], "ka_gains": q["known_answers"]["gains"]})
    res["quit_curve"] = q

    B, A = R["rel"], R["fam1"]
    code, only = V._code_check(B, A)
    f = {"base": "rel (FAM_HALF_X 3)", "arm": "fam1 (FAM_HALF_X 1)", "harness_only": only}
    b0, a0 = B[0]["stats"], A[0]["stats"]
    f["P0"] = {"named": {k: {"base": b0.get(k), "arm": a0.get(k)} for k in V.FAM_KEYS},
               "expresses": any(b0.get(k) != a0.get(k) for k in V.FAM_KEYS)}
    if not f["P0"]["expresses"]:
        f["decision"] = "INERT"
    else:
        f.update(V._targets(B, A, ents))
        f["decision"] = "KEEP 3 AND DISCLOSE" if not f["flips"] else "BRING TO DAVID"
        f["against_recorded"] = _against_recorded("fam", {
            "decision": f["decision"], "target_harms": f["target_harms"], "target_gains": f["target_gains"]})
    res["fam_half_x_1"] = f
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    for nm, r in (("QUIT_CURVE", q), ("FAM_HALF_X 1", f)):
        print(nm, r["decision"], "flips:", {k: (v["kind"], v["sign"], round(v["base"], 4), round(v["arm"], 4))
                                            for k, v in r.get("flips", {}).items()},
              "moved:", len(r.get("moved_3sd", {})))
        for where, d in r.get("against_recorded", {}).items():
            print("  against", where + ":", "CHANGED" if d["changed"] else "unchanged", d["differences"] or "")
    print("KA harms", q.get("known_answers", {}).get("harms"), "gains", q.get("known_answers", {}).get("gains"),
          "| advice", q.get("design_advice", {}).get("verdict"), q.get("design_advice", {}).get("changed"))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    {"run": lambda: run(int(os.environ.get("R404_WORKERS", "3"))),
     "job": lambda: job(sys.argv[2], sys.argv[3]),
     "report": report}[cmd]()
