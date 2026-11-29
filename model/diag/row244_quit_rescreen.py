"""
Fix-queue row 244 (22 Nov 2026): re-screen the rival `attribution/error-run-quitting` as redefined in, on the V1
RELEASE BASE. DEVELOPMENT EVIDENCE ON SPENT SEEDS: a screen, not a fit, a registration or a flight. It reads no
corpus and nothing unpublished. This docstring is the pre-registration; the file is committed alone (with its
scratch variable under not_data in data/data-sources.json) before any run of it. Before that commit only an import and
compile check was made; no simulation ran. No default is changed and nothing is adopted (adoption is David's). No
pinned file is edited; FACT_FIX settings, bench_rent.py, flight2_secondaries.py and are untouched.

WHY. Row 195 screened the rival as row 88 defined it (Q_AB 0, Q_RUN .161). On QUIT_CURVE 2 the run term is
Q_RUN min(k, 1) + QC_KSTEP [k >= 2], so Q_RUN is an intercept on every failure and that rival was mostly a LEVEL change
(stops per failure .070 -> .044 in row 195's stop log). redefined it: Q_AB 0 (no failure put down to ability
raises the quit chance) with Q0 re-set so that stops per failure match the base. The rival then differs from the base
only in WHY learners quit (who stops), not HOW OFTEN.

THE BASE. release_base.REL and release_base.HARNESS, imported (never retyped): at this commit G9 1, G9_F1_SESS 4,
G9_F1_RTRACE True, G9_R102 1, OCC_SD .32, FACT_FIX 1, FACT_FIX_GROWTH 1, QUIT_CURVE 2; harness evaluate.R58_DESIGN_FIX
True. Every spec below carries REL whole; every job with a non-empty spec asserts release_base.assert_module on the
imported world module after its readout and records rel_ok (floor FQ). The report records REL and HARNESS as run.

ENGINE (row 195's, imported from diag/row195_quit.py, not copied): des_readout (design a-spaced-retrieval, the 7-variant
grid L8/L12/L24 x hints on/off plus M12-on mastery stopping, N 400, three arms on branches of one warm world, with the
inert in-memory hazard recorder), log_readout (the stop log, N 1500, 24 slots a sitting; 40 sittings, and Amendment 2's
120-sitting O/E form for SH2, with the PURE/U15/U30 hooks), variant_spec, VARIANTS, LOG, HOOKS, the inert PLANT_DRAW
edit (_drawedit), and the statistics helpers _ps, _cls, _sign. This file adds thin wrappers that call them and then
assert the release base, and reads targets through row266_fact_growth.readout_main_ov (patterns.main at
discrimination_v2's BASE_OV plus the spec) with row266_fact_fix._p3a's verdict code, as row 56 did.

CLONE. lab/clone_lab.py Lab.freeze() at this file's commit (DEFAULT_FILES plus this file, row195_quit.py,
row266_fact_growth.py, row266_fact_fix.py, release_base.py), then the PLANT_DRAW edit on edit/. Scratch $R244_SCRATCH
(required; a working copy); records kept in diag/out/row244-quit-rescreen/records/ (aggregates only).
Spent seeds only (clone_lab asserts SPENT in every job). Three workers at nice 15, one BLAS thread each.

SPECS (names bound once):
  rel    {set: REL, harness: HARNESS}                     THE BASE
  R2     rel + Q_AB 0, Q0 q* (q* from the calibration)     THE RIVAL AS REDEFINED (verdicts are read on it)
  RAB    rel + Q_AB 0 (Q0 left at -4.0)                    the attribution term at the base's Q0: the size reference
                                                           for F3, and row 195's sensitivity, read beside
  PK     rel + QC_KSTEP 1.0                                the floor plant (row 195's: the error-run step raised)
  PD     rel + PLANT_DRAW 1                                the inert (one extra draw at the start of build())
  base   {} on head/ and edit/                             F0 (the edit and the recorder are inert when off)
  TB, TR2, C<q>   the same constants with no harness, for the stop log; dv_rel, dv_R2 likewise for the targets.

CALIBRATION (defines q*; run first, on calibration seeds 25, 26, 27, 28, spent and used by no readout below).
  Statistic S: stops per failure in row 195's 40-sitting stop log (readout r244-log-n1500; the statistic row 195
  reported as .070 for its base). d(q) = paired mean over the 4 seeds of S(C<q>) - S(TB), C<q> = REL + Q_AB 0 + Q0 q.
  Step 1, coarse grid q in {-4.0, -3.9, ..., -2.5} (16 points). DIRECTION CHECK: d(-4.0) < 0 at 3 SE (Q_AB 0 at the
  base's Q0 must lower the level; if not, the redefinition is not what it says). Bracket: the first adjacent pair with
  d(q_lo) < 0 <= d(q_hi); none: calibration fails.
  Step 2, fine grid q_lo + .01 j, j = 1..9. q* = the evaluated q (coarse or fine) with the smallest |d|, ties to the
  lower q. TOLERANCE: |d(q*)| <= .001 (1.4% of .070). Prior: q* about -3.6 (the share of failures put down to ability
  times Q_AB 1), so q* > -4.0.
  Failing the direction check, the bracket or the tolerance: "ROW 244: NOT READ: CALIBRATION (<which>)", and nothing
  else is run.
  FC (held-out check of the match, on screen seeds 0-7, TB against TR2, the same statistic): |D| <= .002 (twice the
  tolerance, for seeds the search never saw). Failing it: "ROW 244: NOT READ: FC (level not matched: D <x>)". D and its
  z are reported either way; |z| >= 3 there also enters the distinguishability list (a real level difference inside
  the tolerance is still a difference).

SEEDS. Advice grid: rel and R2 on spent seeds 0-11, 13-16 (16, as row 195's Amendment 3); RAB, PK and PD on 0-7 (8;
floors and sensitivity only). Confirmation of advice candidates: rel and R2 on fresh spent seeds 17-24. Stop log and
SH2: 0-7. Targets: 0-9 (row266_fact_fix.DV2_SEEDS).

STATISTICS (row 195's). Per cell (variant v, statistic s), D = spec - rel per seed, paired mean, SE = seed SD / sqrt n,
z = D / SE. Advice statistics g_rs (massed_restudy - massed_practice, 30 days, pooled learner SD) and g_sp
(spaced_retrieval - massed_practice); classes with margin m .05 (a judgement, row 108): ARM AHEAD (g >= m), NO MATERIAL
DIFFERENCE (|g| < m), REFERENCE AHEAD (g <= -m); a g is settled in a class when g +- 3 SE lies inside it.
Readouts LH_mp (logit of the model's mean quit chance per failure in massed practice) and LQ_mp (logit of massed
practice's completion).

FLOORS (first; a failure is NOT READ and is fixed only by a dated amendment):
  F0  edit/ base equals head/ base by record digest at seed 0.
  FQ  every rel/R2/RAB/PK/PD job reports quit_curve 2, and every job with a non-empty spec reports rel_ok.
  F1  PLANT, DIRECTION: PK's D on LH_mp is "+" at 3 SE on all 7 variants (the planted sign; a "-" anywhere fails).
  F2  INERT: PD flags at most 1 of the 28 cells (7 variants x g_rs, g_sp, LH_mp, LQ_mp) at |z| >= 4.
  F3  SIZE: |D(PK, LH_mp)| at L12-on is between 1/3 and 3 times |D(RAB, LH_mp)| at L12-on (RAB is the attribution
      term the rival removes, at the base's level: the plant is the size of the thing). Row 195's ratio on its base
      was 2.6 (PK .476, RAB .184); stated here because it is near the edge.
  FR  RESOLUTION (per advice cell, R2 against rel, 16 seeds): 3 SE(D) <= .05. A cell failing it cannot support SETTLED.
  FC  as above.

ADVICE VERDICT (on R2; RAB read beside with the same rules on its 8 seeds, labelled SENSITIVITY, decides nothing).
  CANDIDATE: an advice cell with |z| >= 4 (14 advice cells; row 88's threshold) and either |D| >= .05 or rel's and
  R2's g settled in different classes. The two largest |D| candidates run on seeds 17-24; CONFIRMED there when D has
  the same sign at 3 SE and either |D| >= .05 or the classes differ there.
  "ROW 244: SEPARATED FOR ADVICE: <v>, <s>: Delta g <x> (SE <se>); B g <g>, R2 g <g>[; CLASS CHANGE]"   confirmed.
  "ROW 244: SETTLED FOR ADVICE ON THIS GRID: no variant separates the redefined rival (Q_AB 0, Q0 <q*>) from the base
      by .05 SD (largest |Delta g| <x> (SE <se>) at <v>, <s>; 3 SE bound <b> [inside | crosses] the .05 margin)"
      no candidate confirmed and FR passes on every advice cell. The bound is |D| + 3 SE of the largest |D| cell; a
      grid of 7 is a candidate settlement for the main session and David, not a closure.
  "ROW 244: NOT SETTLED: resolution fails at <cells>"   no candidate confirmed and FR fails somewhere.
  "ROW 244: NOT READ: <floor>"   any floor (F0, FQ, F1, F2, F3, FC, calibration) failed.
  Reported with it, deciding nothing further: every advice cell whose class differs between rel and R2 (both settled
  and different: CLASS CHANGE; settled on one side only: listed as such); the largest |Delta g| with SE; its 3 SE bound.

DISTINGUISHABILITY (is the redefined rival distinguishable from the base on any registered readout?). The registered
readouts and their thresholds: the 14 LH_mp and LQ_mp cells, |z| >= 4; S in the stop log (FC's D), |z| >= 3; SH2
(row 195 Amendment 2's split-half of O/E, 120 sittings, TB against TR2, seeds 0-7), |z| >= 3, read only if its floors
FB0' (PURE's SH2 within +-.03 of 0) and FB1' (U15 or U30 by s* as row 195, "+" at 3 SE, U30 > U15) pass; the 14 advice
cells through the advice verdict. Strings:
  "DISTINGUISHABLE ON: <readout D (SE)>; ..."   any readout over its threshold;
  "NOT DISTINGUISHABLE FROM THE BASE ON ANY REGISTERED READOUT"   none.
  SH2 keeps row 195's strings beside, prefixed "SH2:" (data margin .06, predicted direction D < 0):
  SEPARATES (D <= -.06, 3 SE), SEES THE RIVAL BELOW THE DATA'S RESOLUTION (D < 0 at 3 SE), MOVES THE WRONG WAY
  (D > 0 at 3 SE), DOES NOT SEPARATE.

TARGETS. dv_R2 against dv_rel, DV2 seeds 0-9, every targets.yaml entry with role tuned or held-out and a band
(row266_fact_fix._p3a): "TARGETS: NO TUNED OR HELD-OUT TARGET FLIPS" or "TARGETS FLIP: <key> (<role>) IN -> OUT
[EDGE] ...; <key> OUT -> IN ...". NOT COMPUTABLE on either side is listed.

PLACEMENT (section 11; local, under the bash cgroup's 14,338,744,320 bytes, three
workers). Times measured on row 195's base (no OCC_SD, FACT_FIX) and row 56's (no FACT_FIX, QUIT_CURVE); the first
records here re-measure them and the report records each job's seconds:
  job                     per unit   source                                                 units  core-min
  stop log, 40 sittings   15-17 s    diag/out/row195/records/r195-log-n1500 (seconds)         120       34
  DES 7 variants, N 400   42-44 s    diag/out/row195/records/r195-des-n400 (seconds)        58+16       54
  stop log, 120 sittings  34-37 s    diag/out/row195/records/r195-log2-n1500 (seconds)         40       24
  DV2 patterns.main       510-635 s  out/row56-release-base/records/main-ov (seconds)          20      190
  Peak memory about 400 MB a DES or log job (row 195); DV2 under 2 GB (three at once fit 14.3 GB). About 5 core-hours,
  1.8 hours at three workers: launched detached at nice 15 with a tracked watcher, resumable from kept records.

    R244_SCRATCH=<dir> python3 diag/row244_quit_rescreen.py run       # setup, calibration, screen, report (resumable)
    R244_SCRATCH=<dir> python3 diag/row244_quit_rescreen.py report    # diag/out/row244-quit-rescreen/report.json
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json  # noqa: E402
import sys  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
from release_base import REL, HARNESS  # noqa: E402
import release_base as RB  # noqa: E402
sys.path.remove(str(WM))
sys.path.insert(0, str(HERE))
import row195_quit as R195  # noqa: E402
sys.path.remove(str(HERE))
from clone_lab import Lab, Readout, WMREL  # noqa: E402  (row195_quit has loaded it)

OUT = HERE / "out" / "row244-quit-rescreen"
KEEP = OUT / "records"
PYPATH = [str(HERE), str(WM / "lab")]
WORKERS, NICE = 3, 15
SEEDS8 = list(range(8))
SEEDS16 = list(range(12)) + [13, 14, 15, 16]
CONF = list(range(17, 25))
CAL = [25, 26, 27, 28]
DV2_SEEDS = list(range(10))
COARSE = [round(-4.0 + 0.1 * i, 2) for i in range(16)]
TOL, FC_TOL = 0.001, 0.002
K3, ZS, M, MDATA = 3.0, 4.0, 0.05, 0.06
VARIANTS = R195.VARIANTS
ADV = ("g_rs", "g_sp")
SEARCH = ADV + ("LH_mp", "LQ_mp")
_ps, _cls, _sign = R195._ps, R195._cls, R195._sign


# ------------------------------------------------------------------------------------------------ job side
def _rel_ok(spec) -> bool:
    if not spec.get("set"):
        return False
    RB.assert_module(sys.modules["world"])
    return True


def des_readout(root, spec, seed, params):
    r = R195.des_readout(root, spec, seed, params)
    r["rel_ok"] = _rel_ok(spec)
    return r


def log_readout(root, spec, seed, params):
    r = R195.log_readout(root, spec, seed, params)
    r["rel_ok"] = _rel_ok(spec)
    return r


def dv2_readout(root, spec, seed, params):
    import row266_fact_growth as G
    r = G.readout_main_ov(root, spec, seed, params)
    r["rel_ok"] = _rel_ok(spec)
    return r


# ------------------------------------------------------------------------------------------------ parent side
RD_DES = Readout.custom("row244_quit_rescreen:des_readout", {"n": 400, "variants": VARIANTS}, name="r244-des-n400")
RD_LOG = Readout.custom("row244_quit_rescreen:log_readout", dict(R195.LOG), name="r244-log-n1500")
RD_DV2 = Readout.custom("row244_quit_rescreen:dv2_readout", {}, name="r244-main-ov")


def rd_log2(hook=None):
    p = {**R195.LOG, "sittings": 120, "stat": "oe"}
    if hook:
        p.update(R195.HOOKS[hook])
    return Readout.custom("row244_quit_rescreen:log_readout", p,
                          name="r244-log2-n1500" + ("-" + hook.lower() if hook else ""))


def cname(q):
    return f"C{q:+.2f}"


def rival_set(q):
    return {**REL, "Q_AB": 0.0, "Q0": float(q)}


def lab():
    scr = os.environ.get("R244_SCRATCH")
    assert scr, "set R244_SCRATCH"
    L = Lab(Path(scr) / "lab", keep=KEEP)
    if not L.meta_path.exists():
        sha = L.freeze(extra_files=[f"{WMREL}/diag/{f}" for f in ("row244_quit_rescreen.py", "row195_quit.py",
                                                                  "row266_fact_growth.py", "row266_fact_fix.py")]
                       + [f"{WMREL}/release_base.py"])
        L.apply_edits(R195._drawedit(), label="inert plant PLANT_DRAW (rival_screen.EDITS' build() edit)")
        print("lab frozen at", sha[:9], flush=True)
    specs = {"rel": {"set": dict(REL), "harness": dict(HARNESS)},
             "RAB": {"set": {**REL, "Q_AB": 0.0}, "harness": dict(HARNESS)},
             "PK": {"set": {**REL, "QC_KSTEP": 1.0}, "harness": dict(HARNESS)},
             "PD": {"set": {**REL, "PLANT_DRAW": 1}, "harness": dict(HARNESS)},
             "TB": {"set": dict(REL)}, "dv_rel": {"set": dict(REL)}}
    for k, v in specs.items():
        L.add_spec(k, v)
    return L


def J(L, r, spec, seeds, tree="edit"):
    return [L.job(r, tree, spec, s, pythonpath=PYPATH) for s in seeds]


def _run(L, jobs):
    r = L.run(jobs, workers=WORKERS, nice=NICE)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"


def _load(L, r, spec, seeds, tree="edit"):
    recs = L.load(r, tree, spec, seeds, strict=True)
    assert [x["seed"] for x in recs] == list(seeds), (r.name, spec, [x["seed"] for x in recs])
    return recs


def _S(L, spec, seeds):
    return [x["stats"]["stops_per_failure"] for x in _load(L, RD_LOG, spec, seeds)]


def _d(L, q):
    b = _S(L, "TB", CAL)
    return _ps([a - c for a, c in zip(_S(L, cname(q), CAL), b)])


def calibrate(L):
    """The registered Q0 search. Returns the calibration record (written to calibration.json)."""
    for q in COARSE:
        L.add_spec(cname(q), {"set": rival_set(q)})
    _run(L, J(L, RD_LOG, "TB", CAL) + [j for q in COARSE for j in J(L, RD_LOG, cname(q), CAL)])
    ds = {q: _d(L, q) for q in COARSE}
    cal = {"seeds": CAL, "tolerance": TOL, "S_TB": _ps(_S(L, "TB", CAL)), "coarse": {str(q): ds[q] for q in COARSE}}
    d0 = ds[-4.0]
    cal["direction"] = {"d(-4.0)": d0, "pass": d0["mean"] < 0 and abs(d0["z"]) >= K3}
    br = [(a, b) for a, b in zip(COARSE, COARSE[1:]) if ds[a]["mean"] < 0 <= ds[b]["mean"]]
    cal["bracket"] = br[0] if br else None
    fail = []
    if not cal["direction"]["pass"]:
        fail.append("direction")
    if not br:
        fail.append("no bracket on the grid")
    if not fail:
        lo = br[0][0]
        fine = [round(lo + 0.01 * j, 2) for j in range(1, 10)]
        for q in fine:
            L.add_spec(cname(q), {"set": rival_set(q)})
        _run(L, [j for q in fine for j in J(L, RD_LOG, cname(q), CAL)])
        for q in fine:
            ds[q] = _d(L, q)
        cal["fine"] = {str(q): ds[q] for q in fine}
        qs = min(ds, key=lambda q: (abs(ds[q]["mean"]), q))
        cal["q_star"] = qs
        cal["d_q_star"] = ds[qs]
        if abs(ds[qs]["mean"]) > TOL:
            fail.append(f"tolerance: |d(q*)| {abs(ds[qs]['mean']):.4f} > {TOL}")
    cal["fail"] = fail
    cal["pass"] = not fail
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "calibration.json").write_text(json.dumps(cal, indent=1, default=float) + "\n")
    print("calibration:", "q* " + str(cal.get("q_star")) if cal["pass"] else "FAIL " + "; ".join(fail), flush=True)
    return cal


def add_rival(L, q):
    L.add_spec("R2", {"set": rival_set(q), "harness": dict(HARNESS)})
    L.add_spec("TR2", {"set": rival_set(q)})
    L.add_spec("dv_R2", {"set": rival_set(q)})


def run():
    L = lab()
    cal = calibrate(L)
    if not cal["pass"]:
        return report()
    add_rival(L, cal["q_star"])
    jobs = J(L, RD_DES, "base", [0], tree="head") + J(L, RD_DES, "base", [0])
    jobs += J(L, RD_DES, "rel", SEEDS16) + J(L, RD_DES, "R2", SEEDS16)
    for sp in ("RAB", "PK", "PD"):
        jobs += J(L, RD_DES, sp, SEEDS8)
    jobs += J(L, RD_LOG, "TB", SEEDS8) + J(L, RD_LOG, "TR2", SEEDS8)
    jobs += J(L, rd_log2(), "TB", SEEDS8) + J(L, rd_log2(), "TR2", SEEDS8)
    for h in R195.HOOKS:
        jobs += J(L, rd_log2(h), "TB", SEEDS8)
    jobs += J(L, RD_DV2, "dv_rel", DV2_SEEDS) + J(L, RD_DV2, "dv_R2", DV2_SEEDS)
    _run(L, jobs)
    rep = report(final=False)
    if rep.get("advice", {}).get("candidates"):
        _run(L, J(L, RD_DES, "rel", CONF) + J(L, RD_DES, "R2", CONF))
    return report(final=True)


def cells(L, spec, seeds, stats=SEARCH, ref="rel"):
    A = {x["seed"]: x["stats"] for x in _load(L, RD_DES, ref, seeds)}
    B = {x["seed"]: x["stats"] for x in _load(L, RD_DES, spec, seeds)}
    out = {}
    for v in VARIANTS:
        for s_ in stats:
            d = _ps([B[s][v][s_] - A[s][v][s_] for s in seeds])
            b, r = _ps([A[s][v][s_] for s in seeds]), _ps([B[s][v][s_] for s in seeds])
            out[f"{v}|{s_}"] = {"D": d["mean"], "se": d["se"], "z": d["z"], "sign": _sign(d), "base": b["mean"],
                                "base_se": b["se"], "spec": r["mean"], "spec_se": r["se"],
                                "base_class": _cls(b) if s_ in ADV else None,
                                "spec_class": _cls(r) if s_ in ADV else None}
    return out


def _classes(c):
    out = []
    for k, x in c.items():
        if k.split("|")[1] in ADV and x["base_class"] != x["spec_class"]:
            kind = "CLASS CHANGE" if x["base_class"] and x["spec_class"] else "settled on one side only"
            out.append({"cell": k, "base_class": x["base_class"], "spec_class": x["spec_class"], "kind": kind,
                        "base": x["base"], "spec": x["spec"]})
    return out


def _advice(c, conf, fr, cand, q, floors_ok, bad, final, label):
    top = max([k for k in c if k.split("|")[1] in ADV], key=lambda k: abs(c[k]["D"]))
    x = c[top]
    bound = abs(x["D"]) + K3 * x["se"]
    cf = [k for k, y in conf.items() if y["confirmed"]]
    if not floors_ok:
        v = f"ROW 244: NOT READ: {', '.join(bad)}"
    elif cf:
        y = conf[cf[0]]
        cl = "; CLASS CHANGE" if y["base_class"] and y["spec_class"] and y["base_class"] != y["spec_class"] else ""
        v = (f"ROW 244: SEPARATED FOR ADVICE: {cf[0].replace('|', ', ')}: Delta g {y['D']:+.3f} (SE {y['se']:.3f}); "
             f"B g {y['base']:+.3f}, R2 g {y['spec']:+.3f}{cl}")
    elif cand and not final and label == "R2":
        v = "PENDING CONFIRMATION"
    elif not fr:
        v = (f"ROW 244: SETTLED FOR ADVICE ON THIS GRID: no variant separates the redefined rival (Q_AB 0, Q0 {q:.2f}) "
             f"from the base by .05 SD (largest |Delta g| {abs(x['D']):.3f} (SE {x['se']:.3f}) at "
             f"{top.replace('|', ', ')}; 3 SE bound {bound:.3f} {'inside' if bound < M else 'crosses'} the .05 margin)")
    else:
        v = f"ROW 244: NOT SETTLED: resolution fails at {', '.join(fr)}"
    return v, {"cell": top, "D": x["D"], "se": x["se"], "bound_3se": bound}


def report(final=True):
    L = lab()
    rep = {"label": "fix-queue row 244; development evidence on spent seeds; diag/row244_quit_rescreen.py "
                    "docstring is the pre-registration", "commit": L.meta["commit"],
           "release_base": {"REL": REL, "HARNESS": HARNESS}}
    cal = json.loads((OUT / "calibration.json").read_text()) if (OUT / "calibration.json").exists() else None
    rep["calibration"] = cal
    if not cal or not cal["pass"]:
        rep["verdict"] = "ROW 244: NOT READ: CALIBRATION (" + ("; ".join(cal["fail"]) if cal else "not run") + ")"
        return _write(rep)
    q = cal["q_star"]
    fl = {}
    h, e = _load(L, RD_DES, "base", [0], tree="head"), _load(L, RD_DES, "base", [0])
    fl["F0"] = h[0]["digest"] == e[0]["digest"]
    des = {sp: _load(L, RD_DES, sp, SEEDS16 if sp in ("rel", "R2") else SEEDS8) for sp in ("rel", "R2", "RAB", "PK", "PD")}
    others = [_load(L, RD_LOG, sp, SEEDS8) for sp in ("TB", "TR2")] + [_load(L, rd_log2(hh), "TB", SEEDS8) for hh in
                                                                      (None, "PURE", "U15", "U30")]
    others += [_load(L, rd_log2(), "TR2", SEEDS8)] + [_load(L, RD_DV2, sp, DV2_SEEDS) for sp in ("dv_rel", "dv_R2")]
    fl["FQ"] = (all(x["quit_curve"] == 2 and x["rel_ok"] for v in des.values() for x in v)
                and all(x["rel_ok"] for v in others for x in v))
    pk = cells(L, "PK", SEEDS8)
    fl["F1"] = {"PK_LH_mp": {v: {k: pk[f"{v}|LH_mp"][k] for k in ("D", "se", "sign")} for v in VARIANTS},
                "pass": all(pk[f"{v}|LH_mp"]["sign"] == "+" for v in VARIANTS)}
    pd = cells(L, "PD", SEEDS8)
    flagged = [k for k, c in pd.items() if abs(c["z"]) >= ZS]
    fl["F2"] = {"flagged": flagged, "max_abs_z": max(abs(c["z"]) for c in pd.values()), "pass": len(flagged) <= 1}
    rab = cells(L, "RAB", SEEDS8)
    a, b = abs(pk["L12-on|LH_mp"]["D"]), abs(rab["L12-on|LH_mp"]["D"])
    fl["F3"] = {"PK": a, "RAB": b, "ratio": a / b if b else None, "pass": bool(b) and 1 / 3 <= a / b <= 3}
    sb, sr = _S(L, "TB", SEEDS8), _S(L, "TR2", SEEDS8)
    dS = _ps([x - y for x, y in zip(sr, sb)])
    fl["FC"] = {"S_TB": _ps(sb), "S_TR2": _ps(sr), "D": dS, "pass": abs(dS["mean"]) <= FC_TOL}
    bad = [f for f in ("F0", "FQ", "F1", "F2", "F3", "FC")
           if not (fl[f] if isinstance(fl[f], bool) else fl[f]["pass"])]
    ok = not bad
    if "FC" in bad:
        bad[bad.index("FC")] = f"FC (level not matched: D {dS['mean']:+.4f})"
    rep["floors"] = fl
    rep["floors_pass"] = ok

    # advice, R2 on 16 seeds; RAB beside on 8
    out = {}
    for sp, seeds in (("R2", SEEDS16), ("RAB", SEEDS8)):
        c = cells(L, sp, seeds) if sp == "R2" else rab
        fr = [k for k in c if k.split("|")[1] in ADV and K3 * c[k]["se"] > M]
        cand = sorted([k for k in c if k.split("|")[1] in ADV and abs(c[k]["z"]) >= ZS and (
            abs(c[k]["D"]) >= M or (c[k]["base_class"] and c[k]["spec_class"]
                                   and c[k]["base_class"] != c[k]["spec_class"]))], key=lambda k: -abs(c[k]["D"]))[:2]
        conf = {}
        if cand and sp == "R2" and final:
            cc = cells(L, "R2", CONF, ADV)
            for k in cand:
                y = cc[k]
                y["confirmed"] = (y["sign"] != "0" and (y["D"] > 0) == (c[k]["D"] > 0) and (abs(y["D"]) >= M or (
                    y["base_class"] and y["spec_class"] and y["base_class"] != y["spec_class"])))
                conf[k] = y
        v, top = _advice(c, conf, fr, cand, q, ok, bad, final, sp)
        if sp == "RAB":
            v = "SENSITIVITY (RAB, Q_AB 0 at Q0 -4.0, 8 seeds): " + v + (
                f" (candidates, not confirmed for RAB: {', '.join(cand)})" if cand else "")
        out[sp] = {"cells": c, "FR_fail": fr, "candidates": cand, "confirmation": conf, "largest": top,
                   "class_differences": _classes(c), "verdict": v}
    rep["advice"] = {"candidates": out["R2"]["candidates"], **out}
    rep["verdict"] = out["R2"]["verdict"]

    # SH2 (row 195 Amendment 2's statistic) and its floors
    def sh2(spec, hook=None):
        recs = _load(L, rd_log2(hook), spec, SEEDS8)
        return [x["stats"]["SH2"]["sb"] for x in recs], recs
    tb, rtb = sh2("TB")
    s_star = _ps([x["stats"]["s_star"] for x in rtb])
    pure, u15, u30 = (_ps(sh2("TB", hh)[0]) for hh in ("PURE", "U15", "U30"))
    pf = u15 if s_star["mean"] <= .225 else u30
    shf = {"s_star": s_star, "FB0'": {"PURE": pure, "pass": abs(pure["mean"]) <= .03},
           "FB1'": {"s_f": "U15" if pf is u15 else "U30", "U15": u15, "U30": u30,
                    "pass": _sign(pf) == "+" and u30["mean"] > u15["mean"]}}
    shok = shf["FB0'"]["pass"] and shf["FB1'"]["pass"]
    tr, _ = sh2("TR2")
    d2 = _ps([x - y for x, y in zip(tr, tb)])
    if not shok:
        s2 = "SH2: SPLIT-HALF: NOT READ: " + ", ".join(f for f in ("FB0'", "FB1'") if not shf[f]["pass"])
    elif d2["mean"] <= -MDATA and abs(d2["z"]) >= K3:
        s2 = f"SH2: SPLIT-HALF SEPARATES: D {d2['mean']:+.3f} (SE {d2['se']:.3f})"
    elif d2["mean"] < 0 and abs(d2["z"]) >= K3:
        s2 = f"SH2: SPLIT-HALF SEES THE RIVAL BELOW THE DATA'S RESOLUTION: D {d2['mean']:+.3f} (SE {d2['se']:.3f})"
    elif d2["mean"] > 0 and abs(d2["z"]) >= K3:
        s2 = f"SH2: SPLIT-HALF MOVES THE WRONG WAY: D {d2['mean']:+.3f} (SE {d2['se']:.3f})"
    else:
        s2 = f"SH2: SPLIT-HALF DOES NOT SEPARATE: D {d2['mean']:+.3f} (SE {d2['se']:.3f})"
    rep["SH2"] = {"floors": shf, "floors_pass": shok, "TB": _ps(tb), "TR2": _ps(tr), "D": d2, "verdict": s2}

    # distinguishability
    c = out["R2"]["cells"]
    dist = [f"{k.replace('|', ' ')} D {x['D']:+.4f} (SE {x['se']:.4f})" for k, x in c.items()
            if k.split("|")[1] in ("LH_mp", "LQ_mp") and abs(x["z"]) >= ZS]
    if abs(dS["z"]) >= K3:
        dist.append(f"stops per failure (stop log) D {dS['mean']:+.4f} (SE {dS['se']:.4f})")
    if shok and abs(d2["z"]) >= K3:
        dist.append(f"SH2 D {d2['mean']:+.3f} (SE {d2['se']:.3f})")
    if out["R2"]["verdict"].startswith("ROW 244: SEPARATED"):
        dist.append("advice: " + out["R2"]["verdict"])
    rep["distinguishability"] = (("DISTINGUISHABLE ON: " + "; ".join(dist)) if dist
                                 else "NOT DISTINGUISHABLE FROM THE BASE ON ANY REGISTERED READOUT")
    rep["readout_cells_R2"] = {k: {kk: x[kk] for kk in ("D", "se", "z", "base", "spec")} for k, x in c.items()
                               if k.split("|")[1] in ("LH_mp", "LQ_mp")}

    # targets
    sys.path.insert(0, str(HERE))
    import row266_fact_fix as F
    sys.path.remove(str(HERE))
    B = {r["seed"]: r["stats"] for r in _load(L, RD_DV2, "dv_rel", DV2_SEEDS)}
    A = {r["seed"]: r["stats"] for r in _load(L, RD_DV2, "dv_R2", DV2_SEEDS)}
    p3 = F._p3a(B, A)
    roles = {k: v.get("role") for k, v in p3["verdicts"].items()}
    flips = [f"{k} ({roles[k]}) IN -> OUT" + (" [EDGE]" if k in p3.get("edge_harms", []) else "") for k in p3["harms"]]
    flips += [f"{k} ({roles[k]}) OUT -> IN" for k in p3.get("out_to_in", [])]
    nc = [k for k, v in p3["verdicts"].items() if v.get("verdict") == "NOT COMPUTABLE"]
    rep["targets"] = {"p3a": p3, "flips": flips, "not_computable": nc,
                      "verdict": ("TARGETS FLIP: " + "; ".join(flips)) if flips
                      else "TARGETS: NO TUNED OR HELD-OUT TARGET FLIPS"}
    rep["seconds"] = {sp: _ps([x["seconds"] for x in v]) for sp, v in des.items()}
    return _write(rep)


def _write(rep):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    print(rep["verdict"])
    for k in ("distinguishability",):
        if k in rep:
            print(rep[k])
    if "SH2" in rep:
        print(rep["SH2"]["verdict"])
    if "targets" in rep:
        print(rep["targets"]["verdict"])
    if "advice" in rep:
        print(rep["advice"]["RAB"]["verdict"])
    return rep


def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    {"run": run, "report": report}[a[0] if a else "report"]()


if __name__ == "__main__":
    main()
