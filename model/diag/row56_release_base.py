"""
Fix-queue row 56 (known answer B7, pretesting) re-tested on the V1 RELEASE BASE (decision, David, 21 Nov 2026:
"Yes, go with 1, 2 and 3"; item 1). DEVELOPMENT EVIDENCE ON SPENT SEEDS. No default changes here; adoption is
David's. This docstring is the pass rule; it was committed alone (with its two scratch variables under not_data in
data/data-sources.json), before any run of this script. Before committing, only an import and compile check was made;
no simulation ran.

WHY AGAIN. world.py's R56_POT (default 0.0 = off; ~l. 3728) potentiates the study that follows a failed, unassisted
retrieval attempt on the same component the same day: that study's gain is multiplied by (1 + R56_POT) (_r56_apply,
called after world.lessons, case_lesson and restudy, and after the evaluator's lesson in evaluator/workarounds.py
~216). Every earlier read was on world defaults or Vbc (rows 56, 83, 175; H1 17 Nov): on Vbc at .317 B7 rose
+.043 -> +.115 (toward the source) while the held-out B8 rose -.025 -> +.046 (away; Sinha & Kapur 2021 report no benefit
or a small cost at grades 2-5), and B8 stayed away across .00-.43. V1 ships the release base, so it is read there.

THE BASE (release_base.py; imported, not retyped): REL = {G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1,
OCC_SD .32}, HEAD's other defaults (QUIT_CURVE 0, FAM_HALF_X 3, ELIM_NO_CORRECT 1, R55_WE 0), and the evaluator flag
release_base.HARNESS (evaluate.R58_DESIGN_FIX True: restudy takes time, pays effort, can quit; it reaches B7's
extended-study arm). FACT_FIX and FACT_FIX_GROWTH stay 0 (separate, pending David): never set by a spec here, and every
job asserts both are 0 on the imported world module after its readout.

THE SETTINGS. R56_POT .317 (row 83: the mean of Richland, Kornell & Kao 2009 Exps 1-5, equal time, ratios 1.339, 1.315,
1.281, 1.222, 1.429; ontology/claims.yaml `pretest-vs-extended-study-richland-kornell-kao-2009-five-experiments`) is the
CANDIDATE and the one the decision is about. The range ends: 0 (off; it is the release base itself, so its read is P1)
and .429 (Richland Exp 5, the top of the equal-time range across both papers). Disclosed: says the constant is
"now sourced to Kornell, Hays & Bjork 2009 Exp 1 (read in full)"; that experiment's ratio is .41/.31 = 1.323 (p. 991)
but its test trials had 13 s against 5 s (diag/SOURCE-CHECKS.md), and it lies inside the range run here. The brief for
this run names .317 and the range; .323 is not run.

SEEDS. Spent development seeds 0-9 (clone_lab asserts SPENT in every job). Known answers (KA): clone_lab Readout.ka's
battery (diag/known_answers.SPECS, N 400) through readout_ka_checked below (the same readout, plus the FACT_FIX
assertion). Targets (DV2): patterns.main at discrimination_v2.BASE_OV plus the spec's constants
(row266_fact_growth.readout_main_ov, imported, through readout_dv2_checked), N 1500, every stat.

THE CLONE. lab/clone_lab.py frozen at HEAD (this commit or later; recorded) with NO edits: head/ and edit/ are byte
copies, so every spec runs on edit/ and is paired by seed with the base spec on edit/ (v1_release_base_reread.py's
Amendment 1). Specs (names bound once):
  rel     {"set": REL, "harness": HARNESS}                       the release base
  rel0    rel + R56_POT 0.0 set explicitly                      P1
  p317    rel + R56_POT .317                                    the candidate
  p429    rel + R56_POT .429                                    the upper range end
  plant   rel + R56_POT 3.0                                     the detection floor (F1)
  rel_nd, p317_nd: as rel and p317 without HARNESS (REPORTED ONLY: the earlier reads had no R58_DESIGN_FIX)
DV2 uses {"set": REL} and {"set": REL + R56_POT} only (patterns.main reads no evaluator flag); spec names dv_rel,
dv_rel0, dv_p317, dv_p429.

DV2 BASE REUSE (stated before any run). Row 266 part 4 kept DV2 records of {"set": REL} on seeds 0-9 made by this same
readout (out/row266-fact-growth/records/main-ov/edit/rel/, clone in an earlier commit). They are used as the DV2 base for
seeds 1-9 if and only if (i) `git diff <this lab's commit>` is empty for every simulator module
(world.py, patterns.py, response.py, open_tasks.py, consolidate.py, iafm.py, targets.py, explore_selfconcept.py,
clean_switches.py; harness scripts are not compared) and (ii) dv_rel seed 0 run here equals the kept seed 0's stats
exactly. Otherwise dv_rel seeds 1-9 are run here, and that is recorded.

PASS RULE (fixed here, before any run). The decision is about p317.
  F1 FLOOR (the instrument can see potentiation where it is read): plant against rel, KA seeds 0-9: B7's paired change
     in D (plant minus rel, per seed) has sign "+" at 2 SE, AND B8's has sign "+" at 2 SE. If either fails:
     "NOT READ: FLOOR FAIL (<contrast>)", and nothing below is read.
  P0 THE SWITCH EXPRESSES: R56_POT == .317 took in every p317 job (clone_lab asserts the spec), and B7's per-seed D at
     p317 differs from rel's on at least one seed (ka_compare's `identical` is False). Else "NOT A CANDIDATE: P0 FAIL
     (inert)".
  P1 OFF IS THE RELEASE BASE: rel0 equals rel by record digest on every KA seed 0-9 and on DV2 seed 0. Else "NOT A
     CANDIDATE: P1 FAIL", and nothing else is read.
  P2 B7 MOVES TOWARD ITS PUBLISHED SIZE AND ITS VERDICT, all three:
     (a) B7's verdict at p317 is PASS (known_answers' rule: sign "+" at 2 seed SE);
     (b) B7's paired change in D (p317 minus rel) has sign "+" at 2 SE (clone_lab.ka_compare, k = 2);
     (c) |z| falls: z = (g - .45) / sqrt(.161^2 + .25^2 + se_g^2), |z(p317)| < |z(rel)|. The size is Richland, Kornell
         & Kao 2009 Exp 4 (B7's design at B7's one-week delay, p. 249, Fig. 4: d .45, SE .161; widening .25 for
         undergraduates reading prose against maths at 8-11), diag/SOURCE-CHECKS.md "Row 73", as row72_73_switches.py's
         size clause uses it. known_answers.PUBLISHED has no B7 entry; this is that row's sizing, not a new one.
     Any one failing: "NOT A CANDIDATE: P2 FAIL (<part>)".
  P3 NO HARM (p317 against rel, paired seeds), each harm listed:
     P3a TARGETS: every targets.yaml entry with role tuned or held-out and a band, DV2 seeds 0-9, row 262's verdict code
         (row266_fact_fix._p3a, imported): IN -> OUT, or computable -> NOT COMPUTABLE, is a harm (EDGE labelled, still a
         harm); OUT -> IN reported.
     P3b KNOWN ANSWERS: every contrast whose verdict goes PASS -> not PASS (B6's composite included; B1_0d, reported
         only by known_answers.REPORTED_ONLY, is listed and is not a harm); a verdict going NOT EXPRESSIBLE either way is
         listed. B8 MOVING AWAY IS A HARM even with its verdict unchanged: B8's paired change in D has sign "+" at 2 SE
         (toward the "+" that Sinha & Kapur's grades 2-5 result rules out). Every verdict change of any contrast, either
         way, is listed with its g before and after.
  DECISION (strings fixed here):
     "ADOPT FOR V1"                           F1, P0, P1, P2 pass and P3 finds no harm;
     "CANDIDATE WITH HARM: <harm>; <harm>..." F1, P0, P1, P2 pass and P3 finds at least one harm (each listed with its
                                              direction);
     "NOT A CANDIDATE: <failed criterion>"    P0, P1 or P2 fails;
     "NOT READ: FLOOR FAIL (<contrast>)"      F1 fails.
  THE RANGE (reported, decides nothing): p429 is read by the same P0, P2 and P3 rules, with its own would-be string;
     the 0 end is P1. Also reported: rel_nd against p317_nd (B7, B8 and every verdict change); every KA contrast's g,
     se_g and verdict at rel, p317, p429 and plant; B7's z at each; DV2 stats moving by 3 base SDs (P3a's `moved`), and
     the count of target keys bit-identical to the base.

AMENDMENT 1 (22 Nov 2026, during the run, before any result was read). The run stopped with a TypeError in _reuse
(a tuple of module names added to a list) after P1 had passed (rel0 = rel on KA seeds 0-9 and DV2 seed 0, digests) and
the KA records of plant, p317, p429, rel_nd and p317_nd were written; none of them had been read or tabulated, and no
DV2 arm had run. Fix: list(SIM_MODULES). Parent side only (the clone's copy of this file, used by the jobs for the
readouts, is unchanged in every function a job calls). No criterion, setting, seed or string changes; the run resumes
from its kept records.

A MODERATOR OF POTENTIATION (age or task) is not built here. The literature search beside this run is reported in the
row's work queue entry and README, not used: a moderator is run only if a primary source gives a size and an amendment
pre-registering it is committed before its run.

Reads no corpus and nothing unpublished. Scratch: R56R_SCRATCH (the lab; deleted after the report). Workers:
R56R_WORKERS (default 2). Kept records (per-seed aggregates): out/row56-release-base/records/. Results:
out/row56-release-base/result.json. Rounded once, from unrounded values, where printed.

    R56R_SCRATCH=<dir> python3 diag/row56_release_base.py run       # resumable: P1, then the rest, then report
    R56R_SCRATCH=<dir> python3 diag/row56_release_base.py report
"""
from __future__ import annotations

import json
import math
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
from release_base import REL, HARNESS  # noqa: E402

OUT = WM / "out" / "row56-release-base"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL
SEEDS = tuple(range(10))
POT = {"p317": 0.317, "p429": 0.429, "plant": 3.0}
B7_PUB = (0.45, 0.161, 0.25)  # Richland, Kornell & Kao 2009 Exp 4, p. 249: d, SE of d; widening (SOURCE-CHECKS row 73)
K = 2.0
KEPT_R266 = WM / "out" / "row266-fact-growth" / "records" / "main-ov" / "edit" / "rel"
R266_COMMIT = layout.history('an earlier commit')
SIM_MODULES = ("world.py", "patterns.py", "response.py", "open_tasks.py", "consolidate.py", "iafm.py", "targets.py",
               "explore_selfconcept.py", "clean_switches.py")
KA_SPECS = {"rel": {"set": dict(REL), "harness": dict(HARNESS)},
            "rel0": {"set": {**REL, "R56_POT": 0.0}, "harness": dict(HARNESS)},
            **{k: {"set": {**REL, "R56_POT": v}, "harness": dict(HARNESS)} for k, v in POT.items()},
            "rel_nd": {"set": dict(REL)},
            "p317_nd": {"set": {**REL, "R56_POT": POT["p317"]}}}
DV_SPECS = {"dv_rel": {"set": dict(REL)}, "dv_rel0": {"set": {**REL, "R56_POT": 0.0}},
            "dv_p317": {"set": {**REL, "R56_POT": POT["p317"]}}, "dv_p429": {"set": {**REL, "R56_POT": POT["p429"]}}}


# ------------------------------------------------------------------------------------------------ job side
def _no_fact_fix():
    W = sys.modules["world"]
    assert W.FACT_FIX == 0 and W.FACT_FIX_GROWTH == 0, "FACT_FIX / FACT_FIX_GROWTH must stay 0 here"


def readout_ka_checked(root, spec, seed, params):
    """clone_lab's known-answer readout, then the FACT_FIX assertion."""
    import __main__  # the job process runs lab/clone_lab.py as __main__
    assert not {"FACT_FIX", "FACT_FIX_GROWTH"} & set(spec.get("set", {}))
    r = __main__.READOUTS["ka"](root, spec, seed, params)
    _no_fact_fix()
    return r


def readout_dv2_checked(root, spec, seed, params):
    """row266_fact_growth.readout_main_ov (patterns.main at BASE_OV + the spec), then the FACT_FIX assertion."""
    assert not {"FACT_FIX", "FACT_FIX_GROWTH"} & set(spec.get("set", {}))
    import row266_fact_growth as G  # from the clone's diag (the job's pythonpath)
    r = G.readout_main_ov(root, spec, seed, params)
    _no_fact_fix()
    return r


# ------------------------------------------------------------------------------------------------ parent side
def _lab():
    sys.path.insert(0, str(WM / "lab"))
    from clone_lab import Lab, Readout, known_answers_module
    scr = os.environ.get("R56R_SCRATCH")
    assert scr, "set R56R_SCRATCH"
    lab = Lab(Path(scr) / "lab", keep=OUT / "records")
    if not lab.meta_path.exists():
        lab.freeze(extra_files=[f"{WMREL}/diag/row56_release_base.py", f"{WMREL}/diag/row266_fact_growth.py",
                                f"{WMREL}/release_base.py"])
    for name, spec in {**KA_SPECS, **DV_SPECS}.items():
        lab.add_spec(name, spec)
    rd = {"KA": Readout.custom("row56_release_base:readout_ka_checked",
                               {"n": 400, "specs": known_answers_module().SPECS}, name="ka-n400"),
          "DV2": Readout.custom("row56_release_base:readout_dv2_checked", {}, name="main-ov")}
    return lab, rd


def _jobs(lab, rd, spec, seeds):
    return [lab.job(rd, "edit", spec, s, pythonpath=[lab.dir / "edit" / WMREL / "diag"]) for s in seeds]


def _workers():
    return dict(workers=int(os.environ.get("R56R_WORKERS", "2")), nice=15)


def _p1(lab, rd):
    a, b = (lab.load(rd["KA"], "edit", s, SEEDS, strict=True) for s in ("rel", "rel0"))
    c, d = (lab.load(rd["DV2"], "edit", s, [0], strict=True) for s in ("dv_rel", "dv_rel0"))
    ka = len(a) == len(b) == len(SEEDS) and all(x["digest"] == y["digest"] for x, y in zip(a, b))
    dv = len(c) == len(d) == 1 and c[0]["digest"] == d[0]["digest"]
    return {"ka_identical_all_seeds": bool(ka), "dv2_seed0_identical": bool(dv), "pass": bool(ka and dv)}


def _reuse(lab, rd):
    """DV2 BASE REUSE (docstring): the simulator modules unchanged since row 266's clone and seed 0 reproduced."""
    diff = subprocess.run(["git", "diff", "--quiet", R266_COMMIT, lab.meta["commit"], "--"] + list(SIM_MODULES), cwd=WM)
    c = lab.load(rd["DV2"], "edit", "dv_rel", [0], strict=True)
    kept0 = KEPT_R266 / "seed0.json"
    same = False
    if c and kept0.exists():
        k0 = json.loads(kept0.read_text())
        same = (k0["spec"] == DV_SPECS["dv_rel"] and
                json.dumps(k0["stats"], sort_keys=True) == json.dumps(c[0]["stats"], sort_keys=True))
    return {"sim_modules_unchanged_since": R266_COMMIT if diff.returncode == 0 else None,
            "seed0_reproduced": bool(same), "ok": bool(diff.returncode == 0 and same)}


def run():
    lab, rd = _lab()
    W = _workers()
    print(lab.run(_jobs(lab, rd["KA"], "rel", SEEDS) + _jobs(lab, rd["KA"], "rel0", SEEDS)
                  + _jobs(lab, rd["DV2"], "dv_rel", [0]) + _jobs(lab, rd["DV2"], "dv_rel0", [0]), **W), flush=True)
    p1 = _p1(lab, rd)
    print("P1", p1, flush=True)
    if not p1["pass"]:
        return report()
    print(lab.run([j for sp in ("plant", "p317", "p429", "rel_nd", "p317_nd") for j in _jobs(lab, rd["KA"], sp, SEEDS)],
                  **W), flush=True)
    todo = _jobs(lab, rd["DV2"], "dv_p317", SEEDS) + _jobs(lab, rd["DV2"], "dv_p429", SEEDS)
    if not _reuse(lab, rd)["ok"]:
        todo += _jobs(lab, rd["DV2"], "dv_rel", SEEDS[1:])
    print(lab.run(todo, **W), flush=True)
    return report()


def _z7(c):
    g0, s0, w = B7_PUB
    return (c["g"] - g0) / math.sqrt(s0 ** 2 + w ** 2 + c["se_g"] ** 2)


def _ka_read(T, base, arm, KA):
    from clone_lab import ka_compare
    cmp_ = ka_compare(T[base], T[arm], k=K)
    hb, he = T[base]["contrasts"], T[arm]["contrasts"]
    changes, harms = [], []
    for cid in hb:
        vb, ve = hb[cid].get("verdict"), he.get(cid, {}).get("verdict")
        if vb != ve:
            changes.append({"contrast": cid, "base": vb, "arm": ve, "g_base": hb[cid].get("g"), "g_arm": he[cid].get("g"),
                            "reported_only": cid in KA.REPORTED_ONLY})
            if vb == "PASS" and cid not in KA.REPORTED_ONLY:
                gb, ga = hb[cid].get("g"), he.get(cid, {}).get("g")
                harms.append(f"{cid} PASS -> {ve} (g {gb:+.3f} -> {ga:+.3f})" if None not in (gb, ga)
                             else f"{cid} PASS -> {ve}")
    b8 = cmp_["rows"].get("B8", {}).get("change_D", {})
    if b8.get("sign") == "+":
        harms.append(f"B8 moves away (paired change in D {b8['mean']:+.4f}, SE {b8['se']:.4f}; g "
                     f"{hb['B8']['g']:+.3f} -> {he['B8']['g']:+.3f})")
    b7 = cmp_["rows"]["B7"]
    z0, z1 = _z7(hb["B7"]), _z7(he["B7"])
    p2 = {"a_verdict": he["B7"]["verdict"], "b_change_D": b7["change_D"], "z_base": z0, "z_arm": z1,
          "a": he["B7"]["verdict"] == "PASS", "b": b7["change_D"]["sign"] == "+", "c": abs(z1) < abs(z0)}
    p2["pass"] = p2["a"] and p2["b"] and p2["c"]
    return {"compare_rows": cmp_["rows"], "identical": cmp_["identical"], "verdict_changes": changes, "ka_harms": harms,
            "B7": {"base": {k: hb["B7"][k] for k in ("g", "se_g", "D", "se", "verdict")},
                   "arm": {k: he["B7"][k] for k in ("g", "se_g", "D", "se", "verdict")}},
            "B8": {"base": {k: hb["B8"][k] for k in ("g", "se_g", "D", "se", "verdict")},
                   "arm": {k: he["B8"][k] for k in ("g", "se_g", "D", "se", "verdict")}, "change_D": b8},
            "P0_expresses": not b7.get("identical", True), "P2": p2}


def report():
    lab, rd = _lab()
    sys.path.insert(0, str(WM / "lab"))
    sys.path.insert(0, str(HERE))
    from clone_lab import ka_table, known_answers_module
    KA = known_answers_module()
    res = {"design": "diag/row56_release_base.py docstring (pass rule committed alone before any run)",
           "label": "development evidence on spent seeds; nothing adopted", "commit": lab.meta["commit"],
           "release_base": {"REL": REL, "HARNESS": HARNESS}, "settings": POT, "b7_published": B7_PUB}
    res["P1"] = p1 = _p1(lab, rd)
    if not p1["pass"]:
        res["decision"] = "NOT A CANDIDATE: P1 FAIL"
        return _write(res)
    T = {sp: ka_table(lab.load(rd["KA"], "edit", sp, SEEDS, strict=True)) for sp in KA_SPECS}
    res["ka_tables"] = {sp: {c: {k: v.get(k) for k in ("g", "se_g", "D", "se", "sign", "verdict", "expected")}
                             for c, v in t["contrasts"].items()} for sp, t in T.items()}
    for sp in ("rel", "p317", "p429", "plant"):
        res["ka_tables"][sp]["B7"]["z_published"] = _z7(T[sp]["contrasts"]["B7"])
    reads = {arm: _ka_read(T, "rel", arm, KA) for arm in ("plant", "p317", "p429")}
    reads["p317_nd"] = _ka_read(T, "rel_nd", "p317_nd", KA)
    res["ka"] = reads
    fl = {c: reads["plant"]["compare_rows"][c]["change_D"]["sign"] == "+" for c in ("B7", "B8")}
    res["F1"] = {"plant_R56_POT": POT["plant"], "signs_plus": fl, "pass": all(fl.values())}
    import row266_fact_fix as F
    reuse = _reuse(lab, rd)
    res["dv2_base"] = reuse
    B = {r["seed"]: r["stats"] for r in lab.load(rd["DV2"], "edit", "dv_rel", SEEDS, strict=True)}
    if reuse["ok"]:
        for s in SEEDS[1:]:
            B[s] = json.loads((KEPT_R266 / f"seed{s}.json").read_text())["stats"]
        res["dv2_base"]["source"] = f"seed 0 here; seeds 1-9 row 266's kept rel records ({KEPT_R266.relative_to(WM)})"
    else:
        res["dv2_base"]["source"] = "dv_rel seeds 0-9 run here"
    assert set(B) == set(SEEDS), "DV2 base missing"
    p3a = {}
    for arm in ("p317", "p429"):
        A = {r["seed"]: r["stats"] for r in lab.load(rd["DV2"], "edit", f"dv_{arm}", SEEDS, strict=True)}
        assert set(A) == set(SEEDS), f"DV2 {arm} missing"
        p3a[arm] = F._p3a(B, A)
        p3a[arm]["all_stats_identical"] = all(json.dumps(A[s], sort_keys=True) == json.dumps(B[s], sort_keys=True)
                                              for s in SEEDS)
    res["P3a"] = p3a
    verdicts = {}
    for arm in ("p317", "p429"):
        r = reads[arm]
        fails = []
        if not r["P0_expresses"]:
            fails.append("P0 FAIL (inert)")
        if not r["P2"]["pass"]:
            fails.append("P2 FAIL (" + ", ".join(p for p in "abc" if not r["P2"][p]) + ")")
        harms = [f"target {k} IN -> OUT" + (" (EDGE)" if k in p3a[arm]["edge_harms"] else "") for k in p3a[arm]["harms"]]
        harms += r["ka_harms"]
        if not res["F1"]["pass"]:
            s = "NOT READ: FLOOR FAIL (" + ", ".join(c for c, ok in fl.items() if not ok) + ")"
        elif fails:
            s = "NOT A CANDIDATE: " + "; ".join(fails)
        elif harms:
            s = "CANDIDATE WITH HARM: " + "; ".join(harms)
        else:
            s = "ADOPT FOR V1"
        verdicts[arm] = {"string": s, "harms": harms, "fails": fails}
    res["verdicts"] = verdicts
    res["decision"] = verdicts["p317"]["string"]
    res["range_note"] = "R56_POT 0 is the release base (P1); p429 is reported and decides nothing"
    return _write(res)


def _write(res):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(res["decision"])
    return res


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]]()
