"""
Fix-queue rows 227 and 190: B5 (Taylor & Rohrer 2010) against IL1_d1 on the discrimination constants, and IL1's
30-day clause, on the release base (HEAD + H3 + H1 + row 102's patch, Vbc and G9_R102 on; row 101's clone and stack).
DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: a reading, not a fit, a registration or a flight. This
docstring is the pre-registration; it was committed alone, before any run. No pinned file is edited; nothing is chosen.

WHAT THE SOURCES SAY (read before this was written; the record is diag/README.md "Row 227 and row 190", and
ontology/claims.yaml carries each estimate with its location):
  - Taylor & Rohrer 2010 (B5; doi:10.1002/acp.1598): 24 fourth graders, ONE practice session (8 partial and 3 full
    problems per kind, four kinds, feedback after each), spacing equated inside the session by filler tasks, test one
    day later (4 problems, no feedback). Blocked practice was near ceiling (99% partial, 98% full; interleaved 68%,
    79%). Test 1: blocked 38% vs interleaved 77%, d 1.21 (p. 842). Errors on Test 1: discrimination errors 46% blocked
    vs 10% interleaved, fabrication 15% vs 13% (p. 844): the blocked deficit is almost all choosing the wrong formula
    for a procedure the child could execute. The authors' own caveat (pp. 844-845): blocked practice at ceiling may
    have enlarged the effect.
  - Rohrer, Dedrick & Stershic 2015 (IL1's band; doi:10.1037/edu0000001, ERIC ED557355): 126 seventh graders, 10
    assignments over 3 months, one kind interleaved and one blocked within student, a review before the test. 1 day:
    80% vs 64%, d .42 [.07, .77]; 30 days: 74% vs 42%, d .79 [.43, 1.15]; schedule x delay F(1, 124) = 2.84, p = .09.
    The authors say the effect "probably reflects the spacing effect", which interleaving here carried (blocked
    problems sat in one assignment).
  - Brunmair & Richter 2019 (doi:10.1037/bul0000209): mathematical tasks g .34 [.11, .57], k 45, tau^2 .23 (p. 1041;
    Table 2, p. 1043), so the next maths study's true effect has a spread of about .48 around .34.
  So the IL1 harness (one session, uncued interleaved vs cued blocked, test one day later, spacing at the day scale
  equal) has the DESIGN of B5's source and the BAND of Rohrer 2015's spacing-confounded classroom study; and B5's
  design (two sessions a week apart, 4 per skill each, check the next day) does not match its own source's dose.

THE QUESTION (row 227 (b), as row 101's author put it). On the release base every SIM_MAX x DISC_G setting that raises
B5 raises IL1_d1 about [sealed] times as fast. Row 101's records show both arms of B5 near floor (BASE: blocked test .19,
blocked PRACTICE .27, against the source's 38% and 99%). Is the rate gap B5's floor compressing g? Read B5's design
at a mid-range blocked accuracy, at the dial settings row 101 read IL1_d1 on, and see whether the IL1/B5 rate changes.

CLONE AND BASE. lab/clone_lab.py frozen at HEAD; edit/ = HEAD + row101_disc_fit.STACK (H3, the eight H1 patches,
row 102's patch; every flag off). Points are row 101's: BASE (SIM_MAX .6, DISC_G .08) and its five Amendment 1 points
s100_g0320, s140_g0080, s140_g1280, s200_g0080, s200_g1280, each = row101_disc_fit.wset (BASE_SET + the two dials) with
its harness flag R58_DESIGN_FIX; the removal plant none_g0080 (SIM_MAX 0). One worker, nice 10, one BLAS thread,
spent seeds only, chunks time-limited by Lab.run(deadline=), every per-seed record kept in diag/out/row227-il-b5/records.

THE READOUT (B5V, custom, N 400, seeds 0-5). The known-answer battery's component procedure (clone_lab.readout_ka: one
warm world to the shared start, each arm on a branch, summarised by known_answers.summarise_battery), on six variants
of B5's design only. A gap found while writing this: readout_ka ignores a plan's population settings (it never applies
evaluate.run_component's above/below knowledge scaling), so `content_vs_grade: below` would be silently inert there.
This readout applies run_component's rule itself (theta and peak of the target components x f, capped at .95 of the
limit) on a branch before the arms, and the floor checks it is not inert.
  V0  B5 as registered (diag/known_answers.SPECS["B5"]).
  V1  V0 with content_vs_grade "below" (the evaluator's own lever, f 1.5).
  V2  T&R's dose: lesson day 0, ONE practice session on day 0 with 11 attempts per skill (8 + 3 in the source),
      blocked vs interleaved, check the next day (day 1). Three skills, confusable, as V0.
  V3  V2 with "below" (f 1.5).
  V4  V0 with f 3.0 (a stronger level of the same scaling; the evaluator has no other content-level lever).
  V5  V2 with f 3.0.
  Per variant: g = known_answers.contrast's rule (interleaved minus blocked on `immediate`, over the pooled SD, per
  seed), the arms' immediate and practice accuracies, and practice g beside T&R's d -2.02.

FLOOR (nothing below is read unless it passes; else "FLOOR FAIL: NOT READ", fixed by a dated amendment).
  F0  Null: flags off, edit/ equals head/ bit for bit on B5V, seed 0.
  F1  Reproduction: V0's B5 summary at BASE and at s200_g1280 equals row 101's kept KA records' B5 summary exactly
      (every key, seeds 0-5). This shows the readout is B5's.
  F2  Not inert: V1's summary differs from V0's and V4's from V1's on every seed at BASE.
  F3  Through discrimination: under the plant (SIM_MAX 0) each variant's g is within 3 seed SE of 0. A variant that
      fails F3 is reported and not used for a verdict (its advantage does not come through discrimination).
  F4  Visible: for each variant used, the change in g from BASE to s200_g1280 exceeds 2 paired SE (clone_lab
      plant_visible); else the variant cannot measure a rate and is reported only.

MID. A variant is MID if its BASE blocked immediate accuracy (mean over seeds) is in [.35, .65]. The MID variant read
for the verdict is the one (passing F3 and F4) whose BASE blocked accuracy is closest to T&R's .38; ties to the lower
index. IL1_d1 per point is read from row 101's kept patterns.main records (diag/out/row101-discfit/records/main-c2-n1500,
seeds 0-3, TBASE and T<point>), not re-run.

THE STATISTIC. Per variant v, the IL1/B5 rate b_v = sum_P dIL1(P) dg_v(P) / sum_P dg_v(P)^2 over the five points
(least squares through the origin; d = point minus BASE, seed means). Its 95% interval and the ratio b_m / b_0's: a
seed bootstrap, 4000 draws, numpy default_rng(227), resampling the six B5V seeds and the four main seeds independently
(paired within each readout across points).

VERDICTS (PLAYBOOK 12.0: each settles with its evidence or names its next action).
  Check:
    "MID NOT REACHED" if no variant is MID. Next: row for a content-level lever (test_score difficulty offset; the
      evaluator hole no-content-level-lever), then this check again.
    "COMPRESSION: B5's FLOOR EXPLAINS THE RATE GAP" if b_m / b_0 <= .5 and its 95% interval lies below 1.
    "PARTIAL COMPRESSION" if the interval lies below 1 and b_m / b_0 > .5.
    "NO COMPRESSION: THE RATE GAP IS NOT B5's FLOOR" if the interval reaches 1 or lies above it.
    Beside it: "B5 AT THE SOURCE'S ACCURACY READS IN BAND ON BASE" if V_m at BASE has |z| <= 1 against B5's published
      size (1.21, spread .45, widening .15), else its z; and the same z with tau .48 added to the spread (a reading).
  Row 227 (the mapping, fixed here):
    in band at BASE -> "ROW 227: A DESIGN MISMATCH (B5's design does not match its source's accuracy)": next action,
      re-specify B5's design to the source's dose and accuracy (a known_answers row), then re-read row 101's surface.
    COMPRESSION or PARTIAL, not in band -> "ROW 227: A DESIGN MISMATCH AND A SOURCE CONFLICT": the floor explains (part
      of) the rate gap; the level gap that remains is Rohrer 2015's .42 against T&R's 1.21, two draws from a maths
      distribution with tau .48: disclose, widen both (proposed, not applied: pinned files), carry both in the joint fit.
    NO COMPRESSION -> "ROW 227: A SOURCE CONFLICT AND A FORM QUESTION": disclose and widen as above; the form question
      (why the IL1 harness gains more from discrimination than B5's design at matched accuracy) goes to a new row with
      its rival.
  Every variant's g, z, arms and rate are reported whatever the verdict.

ROW 190 READING (R190, decides nothing; a reading for the row). patterns.main at C2, N 1500, seeds 0-3, on TBASE
(Vbc + G9_R102) and on base (flags off: G9 off), with il_interleaving's arm mask and its four test calls captured, so
each arm's 1-day and 30-day mean test score is read beside IL1_d1 and IL1_d30. Floor: TBASE's IL1_d1 and IL1_d30 equal
row 101's kept TBASE main records exactly, and the recomputed d's equal patterns' own. Reported: per arm the 1-to-30-day
loss, under each form, and which arm's loss makes IL1_d30 fall under Vbc.

    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row227_il_b5.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row227_il_b5.py go [hours]      # floor, B5V, R190; resumable
    LDA_SCRATCH_DIR=<scratch> python3 diag/row227_il_b5.py report                     # out/row227-il-b5/report.json
"""
from __future__ import annotations

import copy
import json
import math
import os
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(HERE))
import row101_disc_fit as R101  # noqa: E402
sys.path.remove(str(HERE))
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, plant_visible, known_answers_module  # noqa: E402
sys.path.remove(str(WM / "lab"))

SCR = R101._paths.scratch_root() / "row227-il-b5"
OUT = HERE / "out" / "row227-il-b5"
KEEP = OUT / "records"
R101_KEEP = HERE / "out" / "row101-discfit" / "records"
PYPATH = [str(HERE), str(WM / "lab")]
SEEDS = [0, 1, 2, 3, 4, 5]
MAIN_SEEDS = [0, 1, 2, 3]
POINTS = ["s100_g0320", "s140_g0080", "s140_g1280", "s200_g0080", "s200_g1280"]
PT = {"s100_g0320": (4, 5), "s140_g0080": (6, 3), "s140_g1280": (6, 7), "s200_g0080": (8, 3), "s200_g1280": (8, 7)}
PLANT = "none_g0080"
MID = (0.35, 0.65)
TR_BLOCKED_TEST = 0.38
B5_PUB, B5_SPREAD, B5_WIDEN, TAU_MATHS = 1.21, 0.45, 0.15, 0.23 ** 0.5
VARIANTS = ["V0", "V1", "V2", "V3", "V4", "V5"]
SCALE = {"V4": 3.0, "V5": 3.0}  # V1 and V3 take the compiled plan's below_factor (1.5)


def variant_specs():
    KA = known_answers_module()
    b5 = KA.SPECS["B5"]

    def var(name, below=False, tr=False):
        s = copy.deepcopy(b5)
        s["name"], s["title"] = f"ka-{name}", name
        if below:
            s["population"]["content_vs_grade"] = "below"
        if tr:
            for a in s["arms"]:
                a["phases"][1]["sessions"] = [0]
                a["phases"][1]["attempts_per_skill"] = 11
            s["checks"] = {"end_day": 1, "delayed_days": [7]}
        return s
    return {"V0": copy.deepcopy(b5), "V1": var("B5-below", below=True), "V2": var("B5-tr", tr=True),
            "V3": var("B5-tr-below", below=True, tr=True), "V4": var("B5-f3"), "V5": var("B5-tr-f3", tr=True)}


_RD = None


def rd_b5v():
    global _RD
    if _RD is None:
        _RD = Readout.custom("row227_il_b5:b5v_readout", {"n": 400, "specs": variant_specs(), "scale": SCALE},
                             name="b5v-n400")
    return _RD


RD_R190 = Readout.custom("row227_il_b5:il_arms_readout", {"n": 1500}, name="il-arms-c2-n1500")


# ------------------------------------------------------------------------------------------------ job side
def b5v_readout(root, spec, seed, params):
    """readout_ka's component procedure on the B5 variants, with evaluate.run_component's knowledge scaling applied."""
    import numpy as np
    import clone_lab as CL
    KA = CL.known_answers_module()
    os.environ["OVERRIDE"] = ",".join(spec.get("override", []))
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    CL._assert_tree(root)
    levers = C.load_levers()
    CL._apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W}, spec)
    W.N_LEARNERS = int(params.get("n", 400))
    WA.install_hints_switch(W)
    plans = {k: C.compile_design(v, levers) for k, v in params["specs"].items()}
    assert all(p["engine"] == "component" for p in plans.values())
    starts = {p["start"]["day"] for p in plans.values()}
    assert len(starts) == 1, starts
    start = starts.pop()
    w = W.build(seed)
    while w.day < start:
        W.school_day(w)
    masks = E.group_masks(W, w, "all")
    res, applied = {}, {}
    for key, plan in plans.items():
        targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
        f = params.get("scale", {}).get(key) or plan["population_settings"].get("below_factor")
        assert not plan["population_settings"].get("above_factor")
        if f:
            b0 = W.branch(w)
            L = b0.limit()
            for k in targets:  # evaluate.run_component's below rule
                for a in ("theta", "peak"):
                    getattr(b0, a)[:, k] = np.minimum(getattr(b0, a)[:, k] * f, 0.95 * L[:, k])
        else:
            b0 = w
        applied[key] = f
        res[key] = {a["name"]: E.run_arm(W, W.branch(b0), a, plan, targets, seed) for a in plan["arms"]}
    CL._assert_tree(root)
    raw = {"masks": masks, "res": res}
    return {"stats": {"summary": KA.summarise_battery(raw), "scale": applied}, "digest": CL.digest(raw)}


def il_arms_readout(root, spec, seed, params):
    """patterns.main at C2 (main_reads_103_104.main_readout), with il_interleaving's arm mask and test scores captured."""
    import numpy as np
    assert not (spec.get("harness") or spec.get("plan") or spec.get("switch") or spec.get("override")), "world-side only"
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    n = int(params.get("n", 1500))
    ov = ([f"N_LEARNERS={n}"] if n != 1500 else []) + [V2.R5, V2.H] + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["TAG"] = f"main104-{os.getpid()}-s{seed}"  # as main_readout sets it, before patterns is imported
    import world as W
    import patterns as P
    cap = {"in": False, "a": None, "y": []}
    o_arms, o_ts, o_il = P.arms, W.test_score, P.il_interleaving

    def arms(*a, **kw):
        r = o_arms(*a, **kw)
        if cap["in"] and cap["a"] is None:
            cap["a"] = np.asarray(r, bool).copy()
        return r

    def test_score(*a, **kw):
        r = o_ts(*a, **kw)
        if cap["in"] and kw.get("form") in (6114, 6115):
            cap["y"].append(np.asarray(r[0], float).mean(1))
        return r

    def il(*a, **kw):
        cap["in"] = True
        try:
            return o_il(*a, **kw)
        finally:
            cap["in"] = False
    P.arms, W.test_score, P.il_interleaving = arms, test_score, il
    import main_reads_103_104 as M  # on the job's path (PYPATH)
    r = M.main_readout(root, spec, seed, params)
    a, y = cap["a"], cap["y"]
    assert a is not None and len(y) == 4, (a is None, len(y))
    out = {}
    for lag, (y0, y1) in ((1, y[0:2]), (30, y[2:4])):
        s = (y0 + y1) / 2
        out[f"d{lag}"] = float((s[a].mean() - s[~a].mean()) / s.std(ddof=1))
        out[f"interleaved_{lag}"], out[f"blocked_{lag}"] = float(s[a].mean()), float(s[~a].mean())
        out[f"sd_{lag}"] = float(s.std(ddof=1))
    il1 = r["stats"]["by_fn"]["il_interleaving"]
    out["IL1_d1"], out["IL1_d30"] = il1["IL1_d1"], il1["IL1_d30"]
    out["IL1_prac_blocked"], out["IL1_prac_interleaved"] = il1["IL1_prac_blocked"], il1["IL1_prac_interleaved"]
    import clone_lab as CL
    return {"stats": {"arms": out, "all": r["stats"]["all"]}, "digest": CL.digest(out)}


# ------------------------------------------------------------------------------------------------ parent side
def lab():
    return Lab(SCR / "lab", keep=KEEP)


def specs():
    out = {"BASE": {"set": dict(R101.BASE_SET), "harness": dict(R101.DF)}, "TBASE": {"set": dict(R101.BASE_SET)},
           PLANT: {"set": {**R101.BASE_SET, "SIM_MAX": 0.0, "DISC_G": 0.08}, "harness": dict(R101.DF)}}
    for nm, p in PT.items():
        assert R101.name(p) == nm, (nm, R101.name(p))
        out[nm] = {"set": R101.wset(p), "harness": dict(R101.DF)}
    return out


def setup():
    L = lab()
    sha = L.freeze()
    for pf in R101.STACK:
        L.apply_patch(HERE / pf, label=f"{pf} (flags off)")
    for k, v in specs().items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _run(L, jobs, deadline):
    r = L.run(jobs, workers=1, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def go(hours):
    deadline = time.time() + float(hours) * 3600
    L = lab()
    rd = rd_b5v()
    jobs = [L.job(rd, t, "base", 0, pythonpath=PYPATH) for t in ("head", "edit")]
    jobs += [L.job(rd, "edit", sp, s, pythonpath=PYPATH) for sp in ["BASE", "s200_g1280", PLANT] + [p for p in POINTS if p != "s200_g1280"] for s in SEEDS]
    if not _run(L, jobs, deadline):
        return print("chunk ended; run go again")
    jobs = [L.job(RD_R190, "edit", sp, s, pythonpath=PYPATH) for sp in ("TBASE", "base") for s in MAIN_SEEDS]
    if not _run(L, jobs, deadline):
        return print("chunk ended; run go again")
    print("all runs done; run report")


def _load(L, rd, spec, seeds):
    r = L.load(rd, "edit", spec, seeds, strict=True)
    assert len(r) == len(seeds), (rd.name, spec, len(r))
    return sorted(r, key=lambda x: x["seed"])


def _g(summ, v, key="immediate"):
    s = summ[v]
    x, y = s["interleaved"][f"{key}|all"], s["blocked"][f"{key}|all"]
    return (x[0] - y[0]) / math.sqrt((x[1] + y[1]) / 2), x[0] - y[0]


def _main_il1(spec):
    return [json.loads((R101_KEEP / "main-c2-n1500" / "edit" / spec / f"seed{s}.json").read_text())["stats"]["all"]["IL1_d1"]
            for s in MAIN_SEEDS]


def report():
    import numpy as np
    L = lab()
    rd = rd_b5v()
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS; a reading, not a fit",
           "commit": L.meta["commit"]}
    # floor
    h0, e0 = L.load(rd, "head", "base", [0], strict=True), L.load(rd, "edit", "base", [0], strict=True)
    F0 = h0[0]["digest"] == e0[0]["digest"]
    recs = {sp: _load(L, rd, sp, SEEDS) for sp in ["BASE", PLANT] + POINTS}
    F1 = {}
    for sp in ("BASE", "s200_g1280"):
        kept = [json.loads((R101_KEEP / "ka-n400" / "edit" / sp / f"seed{s}.json").read_text())["stats"]["summary"]["B5"]
                for s in SEEDS]
        F1[sp] = [r["stats"]["summary"]["V0"] == k for r, k in zip(recs[sp], kept)]
    b = recs["BASE"]
    F2 = {"V1_vs_V0": [r["stats"]["summary"]["V1"] != r["stats"]["summary"]["V0"] for r in b],
          "V4_vs_V1": [r["stats"]["summary"]["V4"] != r["stats"]["summary"]["V1"] for r in b],
          "scale_applied": b[0]["stats"]["scale"]}
    G = {sp: {v: np.array([_g(r["stats"]["summary"], v)[0] for r in recs[sp]]) for v in VARIANTS} for sp in recs}
    F3, F4 = {}, {}
    for v in VARIANTS:
        gp = G[PLANT][v]
        F3[v] = {"g": float(gp.mean()), "se": float(gp.std(ddof=1) / math.sqrt(len(gp))),
                 "pass": bool(abs(gp.mean()) <= 3 * gp.std(ddof=1) / math.sqrt(len(gp)))}
        d = G["s200_g1280"][v] - G["BASE"][v]
        se = float(d.std(ddof=1) / math.sqrt(len(d)))
        F4[v] = {"change": float(d.mean()), "se": se, "visible": bool(plant_visible(float(d.mean()), se))}
    floor_ok = F0 and all(all(x) for x in F1.values()) and all(F2["V1_vs_V0"]) and all(F2["V4_vs_V1"])
    out["floor"] = {"F0_null": F0, "F1_reproduction": F1, "F2_not_inert": F2, "F3_plant": F3, "F4_visible": F4,
                    "verdict": "FLOOR PASS" if floor_ok else "FLOOR FAIL: NOT READ"}
    # per variant
    il1 = {sp: np.array(_main_il1("T" + sp if sp != "BASE" else "TBASE")) for sp in ["BASE"] + POINTS}
    var = {}
    for v in VARIANTS:
        row = {}
        for sp in ["BASE"] + POINTS:
            S = [r["stats"]["summary"][v] for r in recs[sp]]
            m = lambda arm, k: float(np.mean([s[arm][f"{k}|all"][0] for s in S]))
            g = G[sp][v]
            row[sp] = {"g": float(g.mean()), "se_g": float(g.std(ddof=1) / math.sqrt(len(g))),
                       "blocked_test": m("blocked", "immediate"), "interleaved_test": m("interleaved", "immediate"),
                       "blocked_practice": m("blocked", "practice_accuracy"),
                       "interleaved_practice": m("interleaved", "practice_accuracy"),
                       "practice_g": float(np.mean([_g(r["stats"]["summary"], v, "practice_accuracy")[0] for r in recs[sp]])),
                       "completion_blocked": m("blocked", "completion"), "completion_interleaved": m("interleaved", "completion"),
                       "IL1_d1": float(il1[sp].mean())}
            se = row[sp]["se_g"]
            row[sp]["z"] = (row[sp]["g"] - B5_PUB) / math.sqrt(B5_SPREAD ** 2 + B5_WIDEN ** 2 + se ** 2)
            row[sp]["z_tau"] = (row[sp]["g"] - B5_PUB) / math.sqrt(B5_SPREAD ** 2 + B5_WIDEN ** 2 + TAU_MATHS ** 2 + se ** 2)
        dg = np.array([G[p][v].mean() - G["BASE"][v].mean() for p in POINTS])
        dI = np.array([il1[p].mean() - il1["BASE"].mean() for p in POINTS])
        var[v] = {"points": row, "rate": float((dI * dg).sum() / (dg * dg).sum()), "dg": dg.tolist(), "dIL1": dI.tolist(),
                  "mid": MID[0] <= row["BASE"]["blocked_test"] <= MID[1], "F3": F3[v]["pass"], "F4": F4[v]["visible"]}
    # bootstrap of the rates
    rng = np.random.default_rng(227)
    boots = {v: [] for v in VARIANTS}
    for _ in range(4000):
        i6 = rng.integers(0, len(SEEDS), len(SEEDS))
        i4 = rng.integers(0, len(MAIN_SEEDS), len(MAIN_SEEDS))
        dI = np.array([il1[p][i4].mean() - il1["BASE"][i4].mean() for p in POINTS])
        for v in VARIANTS:
            dg = np.array([G[p][v][i6].mean() - G["BASE"][v][i6].mean() for p in POINTS])
            boots[v].append((dI * dg).sum() / (dg * dg).sum())
    boots = {v: np.array(x) for v, x in boots.items()}
    for v in VARIANTS:
        var[v]["rate_95"] = np.percentile(boots[v], [2.5, 97.5]).tolist()
        var[v]["rate_ratio_to_V0"] = var[v]["rate"] / var["V0"]["rate"]
        var[v]["rate_ratio_95"] = np.percentile(boots[v] / boots["V0"], [2.5, 97.5]).tolist()
    out["variants"] = var
    # verdicts
    if not floor_ok:
        out["verdict"] = "FLOOR FAIL: NOT READ"
    else:
        mids = [v for v in VARIANTS[1:] if var[v]["mid"] and var[v]["F3"] and var[v]["F4"]]
        if not mids:
            out["verdict"] = "MID NOT REACHED"
            out["row227"] = "next: a content-level lever (test_score difficulty offset; hole no-content-level-lever), then this check again"
        else:
            m = min(mids, key=lambda v: (abs(var[v]["points"]["BASE"]["blocked_test"] - TR_BLOCKED_TEST), VARIANTS.index(v)))
            r, lo, hi = var[m]["rate_ratio_to_V0"], *var[m]["rate_ratio_95"]
            if hi < 1 and r <= 0.5:
                v1 = "COMPRESSION: B5's FLOOR EXPLAINS THE RATE GAP"
            elif hi < 1:
                v1 = "PARTIAL COMPRESSION"
            else:
                v1 = "NO COMPRESSION: THE RATE GAP IS NOT B5's FLOOR"
            zb = var[m]["points"]["BASE"]["z"]
            inband = abs(zb) <= 1
            v2 = ("B5 AT THE SOURCE'S ACCURACY READS IN BAND ON BASE" if inband else
                  f"B5 AT THE SOURCE'S ACCURACY ON BASE: g {var[m]['points']['BASE']['g']:+.3f}, z {zb:+.2f} "
                  f"(z {var[m]['points']['BASE']['z_tau']:+.2f} with tau .48)")
            out.update({"mid_variant": m, "mids": mids, "verdict": v1, "beside": v2})
            out["row227"] = ("ROW 227: A DESIGN MISMATCH (B5's design does not match its source's accuracy)" if inband else
                             "ROW 227: A DESIGN MISMATCH AND A SOURCE CONFLICT" if v1 != "NO COMPRESSION: THE RATE GAP IS NOT B5's FLOOR"
                             else "ROW 227: A SOURCE CONFLICT AND A FORM QUESTION")
    # row 190 reading
    try:
        rt, rb = _load(L, RD_R190, "TBASE", MAIN_SEEDS), _load(L, RD_R190, "base", MAIN_SEEDS)
        kept = [json.loads((R101_KEEP / "main-c2-n1500" / "edit" / "TBASE" / f"seed{s}.json").read_text())["stats"]["all"]
                for s in MAIN_SEEDS]
        fl = {"reproduces_row101_TBASE": [r["stats"]["arms"]["IL1_d1"] == k["IL1_d1"] and r["stats"]["arms"]["IL1_d30"] == k["IL1_d30"]
                                          for r, k in zip(rt, kept)],
              "recomputed_d_equal": [abs(r["stats"]["arms"]["d1"] - r["stats"]["arms"]["IL1_d1"]) < 1e-12 and
                                     abs(r["stats"]["arms"]["d30"] - r["stats"]["arms"]["IL1_d30"]) < 1e-12 for r in rt + rb]}
        r190 = {"floor": fl}
        for nm, rr in (("Vbc_base", rt), ("G9_off", rb)):
            A = [r["stats"]["arms"] for r in rr]
            mean = lambda k: float(np.mean([a[k] for a in A]))
            se = lambda f: float(np.std([f(a) for a in A], ddof=1) / math.sqrt(len(A)))
            r190[nm] = {k: mean(k) for k in A[0]}
            r190[nm]["loss_interleaved"] = mean("interleaved_1") - mean("interleaved_30")
            r190[nm]["loss_blocked"] = mean("blocked_1") - mean("blocked_30")
            r190[nm]["loss_gap_se"] = se(lambda a: (a["interleaved_1"] - a["interleaved_30"]) - (a["blocked_1"] - a["blocked_30"]))
            r190[nm]["d30_minus_d1"] = mean("d30") - mean("d1")
        out["row190_reading"] = r190
    except AssertionError as e:
        out["row190_reading"] = f"not run yet ({e})"
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps({k: out[k] for k in out if k not in ("variants",)}, indent=1, default=str))
    for v in VARIANTS:
        x = var[v]
        print(v, "BASE", {k: round(x["points"]["BASE"][k], 3) for k in ("g", "z", "blocked_test", "interleaved_test", "blocked_practice", "interleaved_practice")},
              "rate", round(x["rate"], 2), [round(t, 2) for t in x["rate_95"]], "ratio", round(x["rate_ratio_to_V0"], 2),
              [round(t, 2) for t in x["rate_ratio_95"]], "mid", x["mid"], "F3", x["F3"], "F4", x["F4"])


if __name__ == "__main__":
    {"setup": setup, "go": lambda: go(sys.argv[2] if len(sys.argv) > 2 else 1.5), "report": report}[sys.argv[1]]()
