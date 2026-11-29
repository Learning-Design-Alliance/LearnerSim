"""
Fix-queue rows 102 and 209 together: G9 F1's mapping constants fitted jointly to B1 and B2 at their primary sizes, with
P13_summer_loss read across the same grid as a second objective, on a CLONE of HEAD + H3 + H1 with Vbc on. DEVELOPMENT
EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: not a flight result, not a registration. Any setting chosen here is
a CALIBRATION on spent seeds to three readouts (B1, B2 and P13), and is disclosed as one wherever it is used. This
docstring is the pre-registration; it was committed alone, before any run. Pinned files are not edited: a chosen value
is written as a patch against the H1 patches (diag/), for the main session, with an update to H1's APPLY note.

THE MISSES. Under Vbc (G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, evaluator R58_DESIGN_FIX; diag/README.md "H1"), the
known-answer battery reads B1 (testing vs restudy, 7 d) g +.084 [+.054, +.115] against Rowland 2014's g .69 at >= 1 day
(z -2.35; ontology/claims.yaml testing-vs-restudy-delayed-rowland-2014) and B2 (spacing, equal dose, 7 d) g +.033
against Rohrer & Taylor 2007 Exp 1's d .617 (z -1.43; spacing-vs-massed-equal-dose-rohrer-taylor-2007-exp1). Row 30's
sign pattern is met and B7 (pretesting) has its sign (P 1.00). P13_summer_loss moved .250 -> .371 against its band
[.05, .35] and KC_HALF does not move it (row 209: the labile level forgets over the break).

THE DIALS (G9 F1's mapping constants; diag/g9_memory.py's rule and row 58's variants). G9_T1 (3.487 days, the
rule's base time scale) and G9_F1_BLOCK (0; row 58's (a), which broke the world: 6 targets away) are held fixed.
"Events per period" is read as the session cap G9_F1_SESS, the form of it row 58 kept. Levels (factor-2 steps for the
rates; Vbc's value marked *):
  G9_AR     19.95272917004801 x 2^j, j in -3..5 (Vbc j 0*)         storage per successful retrieval, x (1 - R)
  G9_AS     2^j, j in -4..2 (Vbc j 0*: the rule's unit)             storage per study or failed retrieval, x (1 - R)
  G9_F1_SESS 1, 2, 4*, 8, 16, 0 (0 = no cap, the top level)        events per learner, component and day that add storage
  G9_F1_RBAR .25, .5, .75*, .9, 1.0                                  R on the trace: R = RBAR x ret after the first event
Every point keeps G9 1, G9_F1_RTRACE True and the evaluator's R58_DESIGN_FIX (Vbc's form); only the four dials vary.

CLONE. lab/clone_lab.py frozen at HEAD; edit/ = HEAD + h3_plumbing.patch + the eight H1 patches in h1_memory.H1's
order (every flag off). Scratch shared/paths scratch_root()/row102-g9fit. One worker (the driver is launched with
`nice -n 10`; clone_lab runs each job at nice 10), one BLAS thread, spent seeds only, every chunk time-limited by
Lab.run(deadline=) so a 2 h cap cannot kill it (records resume). Every per-seed record kept in
diag/out/row102-g9fit/records/.

READOUTS.
  KA    the known-answer battery (Readout.ka, N 400), seeds 0-5, scored by clone_lab.ka_table with known_answers'
        PUBLISHED, which reads ontology/claims.yaml (B1 g .69, spread .064, widening .25; B2 d .617, spread .324,
        widening .25). z = (g - published) / sqrt(spread^2 + widening^2 + se_g^2), as known_answers.unc.
  R30   row 30's readout (design a, RK and A schedules, N 400), seeds 0-5; row30_restudy.readout's verdict.
  P13   custom (p13_readout below): emulator_v2.narrow's main trajectory up to P13_summer_loss and no further (build, the
        start test on a branch, school days 0-179, the 1301 test before and after decay_to over the break), C2 config
        (R5 + H) at N 1500, seeds 0-3. It must equal the targets readout's P13 bit for bit (floor F1); it costs about
        half a target run, which is what lets P13 be read at every grid point.
  TGT   the 33 C2 targets (Readout.targets, N 1500), seeds 0-3: on head base, Vbc, and every point the search accepts.
  Lab.side_effects_preflight is saved for every world spec before its first TGT run (preflight-<spec>.json).

THE OBJECTIVE AND THE TRADE-OFF (fixed here, before any run).
  zB1, zB2   as KA above, at each point.
  I13        P13's implausibility in run 4's form (emulator/emulator_v4.py, implaus): |P13 - .20| / sqrt(sd^2 / 4 +
             (hw / 2)^2 + (.25 hw)^2), hw = .15 the band half-width, sd the seed SD of P13 over seeds 0-3; .20 is the
             band centre (constants.yaml's fit plan for P13: "re-fit nearest band centres").
  J = zB1^2 + zB2^2 + I13^2. The exchange rate is one: a unit of squared standardised discrepancy on B1 or B2 trades
             for a unit on P13, each in its own registered uncertainty (the known answers' spread and widening; the
             emulator's band sigma and structural discrepancy). At Vbc this is roughly 5.5 + 2.0 + 4 (B1 dominant).
  CONSTRAINTS (read beside; a point that fails one stays on the reported surface with what failed, and is neither moved
  to nor chosen):
    C1  row 30's sign pattern: R30 verdict "SIGN PATTERN MET".
    C2  B7 keeps its sign: P(expected) >= .95 (Vbc 1.00).
    C3  the 33 targets (TGT, only where run: the search's accepted points): no key other than P13_summer_loss moves away
        from its band beyond one head seed SD against head base (clone_lab.side_effects, the H1 rule).
  B3, B4, B5, B6, B8, Z and W (h1_memory's measures) are reported at every point and decide nothing.

THE DESIGN (sequential; written before any run).
  S1  One-at-a-time lines through Vbc (the surface's main effects): G9_AR j in {-2, -1, +1, +2, +3}; G9_AS j in
      {-3, -2, -1, +1}; G9_F1_SESS in {1, 2, 8, 0}; G9_F1_RBAR in {.5, .9, 1.0}; plus Vbc. 17 points, KA + R30 + P13.
  S2  Pattern search from the start point: the S1 point with the lowest J that meets C1 and C2 and, on its TGT run, C3
      (tried in order of J, at most 3 tries; Vbc if none). Each round evaluates the neighbours of the current point (one
      level up and one level down on each dial, within the levels; at most 8) on KA + R30 + P13, then moves to the
      neighbour with the lowest J among those meeting C1 and C2, provided J falls by more than DELTA = .5 (the noise of
      J between neighbours on the same seeds, from P13's paired seed SD of about .015 at I13 near 2) and the neighbour
      meets C3 on its TGT run; if the best fails C3, the second best is tried; else the search stops.
  STOPPING RULE: stop at the first of (i) no neighbour moves (LOCAL OPTIMUM ON THE GRID), (ii) the current point has
      |zB1| <= 1, |zB2| <= 1 and P13 inside [.05, .35] (ALL THREE REACHED), (iii) 3 rounds (ROUND BUDGET), (iv) 48 grid
      points evaluated in all (POINT BUDGET).
  CHOSEN: the search's final point if its J is below Vbc's by more than DELTA; else none.

FLOOR (nothing below it is read unless every check passes; else "FLOOR FAIL: NOT READ", fixed by a dated amendment).
  F0  Null: every flag off, edit/ equals head/ bit for bit on KA, R30, P13 and TGT, seed 0.
  F1  Reproduction: Vbc (with the four dials set explicitly at Vbc's values) gives KA and R30 digests equal to H1's kept
      Vbc records (seeds 0-5), and TVbc and head base give TGT digests equal to H1's kept TVbc and head base (seeds 0-3);
      P13 readout equals the TGT readout's P13 exactly at head base and TVbc, seeds 0-3.
  F2  Planted: (a) PLANT_B1 = Vbc + G9_T1 .05, G9_AS 0, G9_AR 1e4 (g9_memory's P1: restudied gains vanish within a
      day, retrieved ones last): B1's paired change in D against Vbc is "+" at 3 SE and visible (clone_lab.plant_visible,
      effect >= 2 x its SE); (b) TPLANT_P13 = TVbc + G9_T1 1e6 (the labile level never forgets): P13's paired change
      against TVbc is "-" at 3 SE and visible. Either failing: "FLOOR FAIL: NOT READ" (or PLANT TOO SMALL: NOT READ).

VERDICTS (PLAYBOOK 12.0: each settles with its evidence or names its next action and fix-queue row).
  Per point: "B1 SIZE REACHED" (|z| <= 1) / "B1 SIZE SHORT" (z < -1) / "B1 SIZE OVER" (z > 1) / "B1 SIGN NOT REACHED"
  (g's 95% interval reaches 0); the same for B2; "P13 IN BAND" / "P13 ABOVE BAND" / "P13 BELOW BAND".
  Row 102:
    "ROW 102: B1 AND B2 REACHED AT <setting> (CALIBRATION ON SPENT SEEDS: B1, B2, P13 FITTED)" if the chosen point has
      |zB1| <= 1 and |zB2| <= 1. Next action: the patch and APPLY note; the main session re-validates on the applied
      tree; the setting counts only at a registration on fresh seeds.
    "ROW 102: TOWARD, NOT REACHED AT <setting> (CALIBRATION ...): J <Vbc> -> <chosen>; B1 z, B2 z" if a point is chosen
      and one of B1, B2 is still outside 1 z. Next action per remaining miss, each a fix-queue row: B2 -> a spacing
      credit at the day-to-week scale (rival form: storage gain growing with the gap between events, not only with
      1 - R); B1 -> a retrieval-specific durable credit, or G9's F3 with a state (row 105), as rival forms.
    "ROW 102: FORM MISS ON F1'S MAPPING CONSTANTS" if none is chosen: no admissible setting lowers J by more than DELTA.
      Recorded with its rivals (the two forms above); next actions as above.
  Row 209:
    "ROW 209: P13 IN BAND AT THE CHOSEN SETTING (CALIBRATION ...)" / "ROW 209: P13 ABOVE BAND AT THE CHOSEN SETTING
      (<P13>)"; and on the surface "ROW 209: P13 REACHES ITS BAND ON THE G9 SIDE AT <points>, AT <B1/B2 cost>" or
      "ROW 209: P13 NOT IN BAND AT ANY ADMISSIBLE POINT (lowest <P13> at <point>)". Next action when not reached: row
      25's floor form (a share of the gain above prior knowledge), and the band edge read against K15's conversions
      before tuning to it (row 209's own note).
  The trade-off surface is reported, not only the point: every evaluated point's B1, B2, P13, B7, row 30, J, Z and W,
  the S1 main-effect lines, and the Pareto set of admissible points over (zB1^2 + zB2^2, I13^2).
  Disclosure for any chosen setting: B1, B2 and P13 are fitted (no longer held out); B1 was already partly built in by
  the R&K rule (g9_memory); held out: B7, row 30, the other 32 targets, B3-B8.

    nice -n 10 python3 diag/row102_g9_fit.py setup
    nice -n 10 python3 diag/row102_g9_fit.py go [hours]    # floor -> S1 -> S2 -> confirm, resumable, stops at the deadline
    python3 diag/row102_g9_fit.py report                   # out/row102-g9fit/report.json
"""
from __future__ import annotations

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
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import (Lab, Readout, paired_sign, side_effects, ka_table, fit_config_bands,  # noqa: E402
                       plant_visible, row30_schedules, digest, WMREL)
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row102-g9fit"
OUT = HERE / "out" / "row102-g9fit"
KEEP = OUT / "records"
H1_KEEP = HERE / "out" / "h1-memory" / "records"
WORKERS = 1
PYPATH = [str(HERE), str(WM / "lab")]
KA_SEEDS = [0, 1, 2, 3, 4, 5]
R30_SEEDS = [0, 1, 2, 3, 4, 5]
P13_SEEDS = [0, 1, 2, 3]
TGT_SEEDS = [0, 1, 2, 3]
STACK = ["h3_plumbing.patch", "g9_f1_timescale.patch", "known_answers_fix.patch", "g9_f1_design_fix.patch",
         "vbc_55.patch", "h1_row56_pot.patch", "h1_row10_restudy_item.patch", "h1_row11_lesson_path.patch",
         "h1_row50_splits.patch"]

# ------------------------------------------------------------------------------------------------ the grid
AR0 = 19.95272917004801
AR_J = list(range(-3, 6))
AS_J = list(range(-4, 3))
SESS_L = [1, 2, 4, 8, 16, 0]
RBAR_L = [0.25, 0.5, 0.75, 0.9, 1.0]
VBC = (0, 0, 4, 0.75)  # (AR j, AS j, SESS, RBAR)
S1 = [(j, 0, 4, 0.75) for j in (-2, -1, 1, 2, 3)] + [(0, j, 4, 0.75) for j in (-3, -2, -1, 1)] + \
     [(0, 0, s, 0.75) for s in (1, 2, 8, 0)] + [(0, 0, 4, r) for r in (0.5, 0.9, 1.0)]
DELTA = 0.5
ROUNDS = 3
POINT_BUDGET = 48
DF = {"evaluate.R58_DESIGN_FIX": True}
BAND13 = (0.05, 0.35)
HW13 = (BAND13[1] - BAND13[0]) / 2
C13 = (BAND13[0] + BAND13[1]) / 2
DISC = 0.25


def name(p):
    j, a, s, r = p
    return f"ar{j:+d}_as{a:+d}_s{s}_r{int(round(r * 100))}"


def wset(p):
    j, a, s, r = p
    return {"G9": 1, "G9_F1_RTRACE": True, "G9_F1_SESS": int(s), "G9_AR": AR0 * 2.0 ** j, "G9_AS": 2.0 ** a,
            "G9_F1_RBAR": float(r)}


def neighbours(p):
    j, a, s, r = p
    out = []
    for jj in (j - 1, j + 1):
        if jj in AR_J:
            out.append((jj, a, s, r))
    for aa in (a - 1, a + 1):
        if aa in AS_J:
            out.append((j, aa, s, r))
    i = SESS_L.index(s)
    for ii in (i - 1, i + 1):
        if 0 <= ii < len(SESS_L):
            out.append((j, a, SESS_L[ii], r))
    i = RBAR_L.index(r)
    for ii in (i - 1, i + 1):
        if 0 <= ii < len(RBAR_L):
            out.append((j, a, s, RBAR_L[ii]))
    return out


# ------------------------------------------------------------------------------------------------ readouts
RD_TGT = Readout.targets()
RD_R30 = Readout.design("a-spaced-retrieval", n=400, schedules=row30_schedules(), name="row30-n400")
RD_P13 = Readout.custom("row102_g9_fit:p13_readout", {"n": 1500}, name="p13-n1500")
_RD_KA = None


def rd_ka():
    global _RD_KA
    if _RD_KA is None:
        _RD_KA = Readout.ka()
    return _RD_KA


def p13_readout(root, spec, seed, params):
    """emulator_v2.narrow's main trajectory up to P13_summer_loss, every call on the run's own world in its order."""
    import clone_lab as CL
    assert set(spec) <= {"set"}, spec
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    n = int(params.get("n", 1500))
    ov = ([f"N_LEARNERS={n}"] if n != 1500 else []) + [V2.R5, V2.H] + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["SEED"] = str(seed)
    os.environ["TAG"] = f"p13-{os.getpid()}-s{seed}"
    import world as W
    assert W.N_LEARNERS == n, W.N_LEARNERS
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    import patterns as P
    CL._assert_tree(root)
    assert not (P.HARNESS_ST3 or P.HARNESS_OCCRT)  # HARNESS_P8REL (1 since D0030) runs on its own branch and stream, left out
    w = W.build(seed)
    W.test_score(W.branch(w), W.MATHS, form=7101, upto=7)
    W.perceived_support(w)
    p13 = None
    for day in range(W.SCHOOL_DAYS):
        if day == 5:
            W.perceived_support(w)
        if day == W.SUMMER_AT:
            W.perceived_support(w)
            before = W.test_score(w, W.MATHS, form=1301)
            W.decay_to(w, W.calendar(day))
            after = W.test_score(w, W.MATHS, form=1301)
            p13 = float((before.mean() - after.mean()) / before.std(ddof=1))
            break
        W.school_day(w)
    CL._assert_tree(root)
    out = {"P13_summer_loss": p13}
    return {"stats": out, "digest": digest(out)}


# ------------------------------------------------------------------------------------------------ the lab
def lab():
    return Lab(SCR / "lab", keep=KEEP)


def spec_names(p):
    return name(p), "T" + name(p)


def ensure_spec(L, p):
    n, t = spec_names(p)
    L.add_spec(n, {"set": wset(p), "harness": dict(DF)})
    L.add_spec(t, {"set": wset(p)})
    return n, t


PLANTS = {"PLANT_B1": {"set": {**wset(VBC), "G9_T1": 0.05, "G9_AS": 0.0, "G9_AR": 1e4}, "harness": dict(DF)},
          "TPLANT_P13": {"set": {**wset(VBC), "G9_T1": 1e6}}}


def setup():
    L = lab()
    sha = L.freeze()
    for pf in STACK:
        L.apply_patch(HERE / pf, label=f"{pf} (flags off)")
    for k, v in PLANTS.items():
        L.add_spec(k, v)
    ensure_spec(L, VBC)
    print("clone at", sha, "in", L.dir)


def _run(L, jobs, deadline):
    r = L.run(jobs, workers=WORKERS, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def _preflight(L, spec):
    p = OUT / f"preflight-{spec}.json"
    if not p.exists():
        OUT.mkdir(parents=True, exist_ok=True)
        p.write_text(json.dumps(L.side_effects_preflight(spec), indent=1, default=str) + "\n")


def _rec(L, rd, tree, spec, seed):
    r = L.load(rd, tree, spec, [seed], strict=True)
    assert r, f"missing {rd.name} {tree} {spec} s{seed}"
    return r[0]


def _kept(rd_name, tree, spec, s):
    return json.loads((H1_KEEP / rd_name / tree / spec / f"seed{s}.json").read_text())


# ------------------------------------------------------------------------------------------------ floor
def floor(deadline):
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    vn, vt = spec_names(VBC)
    _preflight(L, "base")
    _preflight(L, vt)
    jobs = [L.job(rd, t, "base", 0, pythonpath=PYPATH) for rd in (rd_ka(), RD_R30, RD_P13, RD_TGT) for t in ("head", "edit")]
    jobs += [L.job(rd_ka(), "edit", vn, s, pythonpath=PYPATH) for s in KA_SEEDS]
    jobs += [L.job(RD_R30, "edit", vn, s, pythonpath=PYPATH) for s in R30_SEEDS]
    jobs += [L.job(RD_TGT, "head", "base", s, pythonpath=PYPATH) for s in TGT_SEEDS]
    jobs += [L.job(RD_TGT, "edit", vt, s, pythonpath=PYPATH) for s in TGT_SEEDS]
    jobs += [L.job(RD_P13, "head", "base", s, pythonpath=PYPATH) for s in P13_SEEDS]
    jobs += [L.job(RD_P13, "edit", vt, s, pythonpath=PYPATH) for s in P13_SEEDS]
    jobs += [L.job(rd_ka(), "edit", "PLANT_B1", s, pythonpath=PYPATH) for s in KA_SEEDS]
    jobs += [L.job(RD_P13, "edit", "TPLANT_P13", s, pythonpath=PYPATH) for s in P13_SEEDS]
    if not _run(L, jobs, deadline):
        return None
    F0 = {rd.name: _rec(L, rd, "head", "base", 0)["digest"] == _rec(L, rd, "edit", "base", 0)["digest"]
          for rd in (rd_ka(), RD_R30, RD_P13, RD_TGT)}
    F1 = {"ka_vbc": [_rec(L, rd_ka(), "edit", vn, s)["digest"] == _kept("ka-n400", "edit", "Vbc", s)["digest"] for s in KA_SEEDS],
          "r30_vbc": [_rec(L, RD_R30, "edit", vn, s)["digest"] == _kept("row30-n400", "edit", "Vbc", s)["digest"] for s in R30_SEEDS],
          "tgt_tvbc": [_rec(L, RD_TGT, "edit", vt, s)["digest"] == _kept("targets-n1500", "edit", "TVbc", s)["digest"] for s in TGT_SEEDS],
          "tgt_head": [_rec(L, RD_TGT, "head", "base", s)["digest"] == _kept("targets-n1500", "head", "base", s)["digest"] for s in TGT_SEEDS],
          "p13_head": [_rec(L, RD_P13, "head", "base", s)["stats"]["P13_summer_loss"] ==
                       _rec(L, RD_TGT, "head", "base", s)["stats"]["P13_summer_loss"] for s in P13_SEEDS],
          "p13_tvbc": [_rec(L, RD_P13, "edit", vt, s)["stats"]["P13_summer_loss"] ==
                       _rec(L, RD_TGT, "edit", vt, s)["stats"]["P13_summer_loss"] for s in P13_SEEDS]}
    tv = ka_table(L.load(rd_ka(), "edit", vn, KA_SEEDS, strict=True))["contrasts"]["B1"]["per_seed"]
    tp = ka_table(L.load(rd_ka(), "edit", "PLANT_B1", KA_SEEDS, strict=True))["contrasts"]["B1"]["per_seed"]
    a = paired_sign([y - x for x, y in zip(tv, tp)], k=3.0)
    pv = [_rec(L, RD_P13, "edit", vt, s)["stats"]["P13_summer_loss"] for s in P13_SEEDS]
    pp = [_rec(L, RD_P13, "edit", "TPLANT_P13", s)["stats"]["P13_summer_loss"] for s in P13_SEEDS]
    b = paired_sign([y - x for x, y in zip(pv, pp)], k=3.0)
    F2 = {"B1_plant": {**a, "visible": plant_visible(a["mean"], a["se"]), "pass": a["sign"] == "+"},
          "P13_plant": {**b, "visible": plant_visible(b["mean"], b["se"]), "pass": b["sign"] == "-",
                        "tvbc": pv, "plant": pp}}
    vis = F2["B1_plant"]["visible"] and F2["P13_plant"]["visible"]
    ok = all(F0.values()) and all(all(v) for v in F1.values()) and F2["B1_plant"]["pass"] and F2["P13_plant"]["pass"]
    verdict = "FLOOR PASS" if ok and vis else ("PLANT TOO SMALL: NOT READ" if ok else "FLOOR FAIL: NOT READ")
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS", "commit": L.meta["commit"],
           "F0": F0, "F1": F1, "F2": F2, "verdict": verdict}
    (OUT / "floor.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(json.dumps(out, indent=1, default=str))
    return verdict


def _floor_ok():
    f = json.loads((OUT / "floor.json").read_text())
    if f["verdict"] != "FLOOR PASS":
        raise SystemExit(f"{f['verdict']}: readouts are not read")


# ------------------------------------------------------------------------------------------------ evaluation of a point
def _point_jobs(L, p):
    n, t = ensure_spec(L, p)
    return ([L.job(rd_ka(), "edit", n, s, pythonpath=PYPATH) for s in KA_SEEDS]
            + [L.job(RD_R30, "edit", n, s, pythonpath=PYPATH) for s in R30_SEEDS]
            + [L.job(RD_P13, "edit", t, s, pythonpath=PYPATH) for s in P13_SEEDS])


def _tgt_jobs(L, p):
    n, t = ensure_spec(L, p)
    _preflight(L, t)
    return [L.job(RD_TGT, "edit", t, s, pythonpath=PYPATH) for s in TGT_SEEDS]


def _b_verdict(b, u):
    if u["g_95"][0] <= 0:
        return f"{b} SIGN NOT REACHED"
    z = u["z_from_published"]
    return f"{b} SIZE REACHED" if abs(z) <= 1 else (f"{b} SIZE SHORT" if z < -1 else f"{b} SIZE OVER")


_CACHE = {}


def evaluate_point(L, p):
    """Every readout of a point that the search reads (KA, R30, P13), scored; None if a record is missing."""
    if p in _CACHE:
        return _CACHE[p]
    import numpy as np
    sys.path.insert(0, str(HERE))
    import row30_restudy as R
    n, t = spec_names(p)
    ka = L.load(rd_ka(), "edit", n, KA_SEEDS, strict=True)
    r30 = L.load(RD_R30, "edit", n, R30_SEEDS, strict=True)
    p13 = L.load(RD_P13, "edit", t, P13_SEEDS, strict=True)
    if len(ka) < len(KA_SEEDS) or len(r30) < len(R30_SEEDS) or len(p13) < len(P13_SEEDS):
        return None
    c = ka_table(ka)["contrasts"]
    rd = R.readout([{"seed": r["seed"], "summary": r["stats"]} for r in r30])
    v13 = np.array([r["stats"]["P13_summer_loss"] for r in p13])
    sd13 = float(v13.std(ddof=1))
    I13 = abs(float(v13.mean()) - C13) / math.sqrt(sd13 ** 2 / len(v13) + (HW13 / 2) ** 2 + (DISC * HW13) ** 2)
    zb1, zb2 = c["B1"]["z_from_published"], c["B2"]["z_from_published"]
    sized = ["B1", "B2", "B3", "B4", "B5"]
    judged = sized + ["B6_novice", "B6_reversal", "B7", "B8"]
    m13 = float(v13.mean())
    e = {"point": list(p), "name": n, "dials": wset(p),
         "B1": {k: c["B1"].get(k) for k in ("g", "g_95", "p_expected", "z_from_published")},
         "B2": {k: c["B2"].get(k) for k in ("g", "g_95", "p_expected", "z_from_published")},
         "B7": {k: c["B7"].get(k) for k in ("g", "g_95", "p_expected")},
         "others": {b: {k: c[b].get(k) for k in ("g", "p_expected", "z_from_published", "verdict")}
                    for b in ("B3", "B4", "B5", "B6_novice", "B6_reversal", "B8") if b in c},
         "Z": sum(abs(c[b]["z_from_published"]) for b in sized), "W": sum(1 - c[b]["p_expected"] for b in judged),
         "R30": {"verdict": rd["verdict"], "D": {k: rd["RK"][k]["D"] for k in ("immediate", "delayed_2", "delayed_7", "delayed_30")},
                 "A30": rd["A"]["delayed_30"]["D"]},
         "P13": {"mean": m13, "per_seed": v13.tolist(), "sd": sd13, "I13": I13},
         "zB1": zb1, "zB2": zb2, "J": zb1 ** 2 + zb2 ** 2 + I13 ** 2, "KAterm": zb1 ** 2 + zb2 ** 2,
         "verdicts": [_b_verdict("B1", c["B1"]), _b_verdict("B2", c["B2"]),
                      "P13 IN BAND" if BAND13[0] <= m13 <= BAND13[1] else ("P13 ABOVE BAND" if m13 > BAND13[1] else "P13 BELOW BAND")]}
    e["C1"] = rd["verdict"] == "SIGN PATTERN MET"
    e["C2"] = c["B7"]["p_expected"] >= 0.95
    e["all_three"] = abs(zb1) <= 1 and abs(zb2) <= 1 and BAND13[0] <= m13 <= BAND13[1]
    _CACHE[p] = e
    return e


def targets_check(L, p):
    """C3 on the point's TGT run against head base; None if a record is missing."""
    n, t = spec_names(p)
    tb = L.load(RD_TGT, "edit", t, TGT_SEEDS, strict=True)
    if len(tb) < len(TGT_SEEDS):
        return None
    th = {r["seed"]: r["stats"] for r in L.load(RD_TGT, "head", "base", TGT_SEEDS, strict=True)}
    se = side_effects(th, {r["seed"]: r["stats"] for r in tb}, bands=fit_config_bands(L.dir / "head" / WMREL))
    away = [k for k in se["moved_away_from_band"] if k != "P13_summer_loss"]
    return {"ok": not away, "away_other_than_P13": away, "moved": se["moved_beyond_seed_sd"],
            "P13": se["rows"]["P13_summer_loss"], "rows": se["rows"]}


# ------------------------------------------------------------------------------------------------ the design
def run_points(L, pts, deadline):
    jobs = []
    for p in pts:
        jobs += _point_jobs(L, p)
    return _run(L, jobs, deadline)


def search(deadline):
    """S1 then S2 by the pre-registered rules; stateless (re-derived from records), so it resumes after a deadline."""
    _floor_ok()
    L = lab()
    trace = {"S1": [name(p) for p in [VBC] + S1], "starts_tried": [], "rounds": [], "stop": None}
    if not run_points(L, [VBC] + S1, deadline):
        return None, trace
    ev = {p: evaluate_point(L, p) for p in [VBC] + S1}
    # the start point
    cands = sorted([p for p in ev if ev[p]["C1"] and ev[p]["C2"]], key=lambda p: ev[p]["J"])
    start = None
    for p in cands[:3]:
        if not _run(L, _tgt_jobs(L, p), deadline):
            return None, trace
        tc = targets_check(L, p)
        trace["starts_tried"].append({"point": name(p), "J": ev[p]["J"], "C3": tc["ok"], "away": tc["away_other_than_P13"]})
        if tc["ok"]:
            start = p
            break
    if start is None:
        start = VBC
        trace["start_note"] = "no S1 point met C1-C3 in 3 tries: Vbc"
    cur = start
    trace["start"] = name(cur)
    path = [cur]
    evaluated = set(ev)
    for rnd in range(1, ROUNDS + 1):
        cur_e = evaluate_point(L, cur)
        if cur_e["all_three"]:
            trace["stop"] = "ALL THREE REACHED"
            break
        nb = [q for q in neighbours(cur)]
        new = [q for q in nb if q not in evaluated]
        if len(evaluated) + len(new) > POINT_BUDGET:
            trace["stop"] = "POINT BUDGET"
            break
        if not run_points(L, nb, deadline):
            return None, trace
        evaluated |= set(nb)
        ev.update({q: evaluate_point(L, q) for q in nb})
        ok = sorted([q for q in nb if ev[q]["C1"] and ev[q]["C2"]], key=lambda q: ev[q]["J"])
        rec = {"round": rnd, "from": name(cur), "J_from": cur_e["J"],
               "neighbours": {name(q): {"J": ev[q]["J"], "C1": ev[q]["C1"], "C2": ev[q]["C2"]} for q in nb}, "tries": []}
        moved = None
        for q in ok[:2]:
            if not ev[q]["J"] < cur_e["J"] - DELTA:
                break
            if not _run(L, _tgt_jobs(L, q), deadline):
                return None, trace
            tc = targets_check(L, q)
            rec["tries"].append({"point": name(q), "J": ev[q]["J"], "C3": tc["ok"], "away": tc["away_other_than_P13"]})
            if tc["ok"]:
                moved = q
                break
        rec["moved_to"] = name(moved) if moved else None
        trace["rounds"].append(rec)
        if moved is None:
            trace["stop"] = "LOCAL OPTIMUM ON THE GRID"
            break
        cur = moved
        path.append(cur)
    else:
        trace["stop"] = trace["stop"] or "ROUND BUDGET"
    if trace["stop"] is None:
        trace["stop"] = "ALL THREE REACHED" if evaluate_point(L, cur)["all_three"] else "ROUND BUDGET"
    trace["path"] = [name(p) for p in path]
    trace["final"] = name(cur)
    trace["n_points"] = len(evaluated)
    return (ev, cur, path), trace


def go(hours):
    deadline = time.time() + float(hours) * 3600
    OUT.mkdir(parents=True, exist_ok=True)
    if not (OUT / "floor.json").exists():
        v = floor(deadline)
        if v is None:
            print("INCOMPLETE (floor): re-run go", flush=True)
            sys.exit(3)
    _floor_ok()
    res, trace = search(deadline)
    (OUT / "search-trace.json").write_text(json.dumps(trace, indent=1, default=str) + "\n")
    if res is None:
        print("INCOMPLETE (search): re-run go", flush=True)
        sys.exit(3)
    print("SEARCH DONE:", trace["stop"], trace["path"], flush=True)


# ------------------------------------------------------------------------------------------------ report
def _pareto(pts):
    out = []
    for p in pts:
        a, b = p["KAterm"], p["P13"]["I13"] ** 2
        if not any((q["KAterm"] <= a and q["P13"]["I13"] ** 2 <= b) and (q["KAterm"] < a or q["P13"]["I13"] ** 2 < b)
                   for q in pts if q is not p):
            out.append(p["name"])
    return out


def report():
    _floor_ok()
    L = lab()
    res, trace = search(deadline=time.time())  # reads only: every record must exist
    assert res is not None, "the search is not finished: run go"
    ev, cur, path = res
    vb = ev[VBC]
    surface = sorted(ev.values(), key=lambda e: e["J"])
    adm = [e for e in surface if e["C1"] and e["C2"]]
    chosen = cur if ev[cur]["J"] < vb["J"] - DELTA else None
    rep = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS", "commit": L.meta["commit"],
           "floor": json.loads((OUT / "floor.json").read_text())["verdict"], "trace": trace,
           "objective": "J = zB1^2 + zB2^2 + I13^2 (docstring)", "vbc": vb,
           "surface": surface, "pareto_admissible": _pareto(adm)}
    lines = {}
    for lab_, idx in (("G9_AR", 0), ("G9_AS", 1), ("G9_F1_SESS", 2), ("G9_F1_RBAR", 3)):
        lines[lab_] = [{"value": e["dials"][lab_], "B1_g": e["B1"]["g"], "zB1": e["zB1"], "B2_g": e["B2"]["g"], "zB2": e["zB2"],
                        "P13": e["P13"]["mean"], "I13": e["P13"]["I13"], "J": e["J"], "B7_P": e["B7"]["p_expected"],
                        "R30": e["R30"]["verdict"]}
                       for p, e in sorted(ev.items(), key=lambda x: x[1]["dials"][lab_])
                       if p in [VBC] + S1 and all(p[i] == VBC[i] for i in range(4) if i != idx)]
    rep["S1_lines"] = lines
    tgt = {}
    for p in set(path) | ({chosen} if chosen else set()):
        tc = targets_check(L, p)
        if tc is not None:
            tgt[name(p)] = {k: tc[k] for k in ("ok", "away_other_than_P13", "moved", "P13")}
    rep["targets_on_path"] = tgt
    # row 102
    if chosen is None:
        r102 = "ROW 102: FORM MISS ON F1'S MAPPING CONSTANTS"
    else:
        e = ev[chosen]
        cal = "(CALIBRATION ON SPENT SEEDS: B1, B2, P13 FITTED)"
        if abs(e["zB1"]) <= 1 and abs(e["zB2"]) <= 1:
            r102 = f"ROW 102: B1 AND B2 REACHED AT {name(chosen)} {cal}"
        else:
            r102 = (f"ROW 102: TOWARD, NOT REACHED AT {name(chosen)} {cal}: J {vb['J']:.2f} -> {e['J']:.2f}; "
                    f"B1 z {vb['zB1']:+.2f} -> {e['zB1']:+.2f}, B2 z {vb['zB2']:+.2f} -> {e['zB2']:+.2f}")
    rep["row102"] = r102
    rep["chosen"] = None if chosen is None else {"name": name(chosen), "dials": wset(chosen), "eval": ev[chosen],
                                                  "disclosure": "calibration on spent seeds and spent targets: B1, B2 and "
                                                  "P13 fitted (no longer held out); B1 partly built in by the R&K rule; held "
                                                  "out: B7, row 30, the other 32 targets, B3-B8"}
    if chosen is not None:
        e = ev[chosen]
        n, t = spec_names(chosen)
        tc = targets_check(L, chosen)
        tvbc = {r["seed"]: r["stats"] for r in L.load(RD_TGT, "edit", spec_names(VBC)[1], TGT_SEEDS, strict=True)}
        tch = {r["seed"]: r["stats"] for r in L.load(RD_TGT, "edit", t, TGT_SEEDS, strict=True)}
        rep["chosen"]["targets_vs_head"] = {k: tc[k] for k in ("ok", "away_other_than_P13", "moved", "P13")}
        sv = side_effects(tvbc, tch, bands=fit_config_bands(L.dir / "head" / WMREL))
        rep["chosen"]["targets_vs_TVbc"] = {k: sv[k] for k in ("moved_beyond_seed_sd", "moved_away_from_band")}
        rep["row209_chosen"] = (f"ROW 209: P13 IN BAND AT THE CHOSEN SETTING ({e['P13']['mean']:.3f}; CALIBRATION ON SPENT SEEDS)"
                                if BAND13[0] <= e["P13"]["mean"] <= BAND13[1] else
                                f"ROW 209: P13 ABOVE BAND AT THE CHOSEN SETTING ({e['P13']['mean']:.3f})")
    inb = [e for e in adm if BAND13[0] <= e["P13"]["mean"] <= BAND13[1]]
    if inb:
        rep["row209_surface"] = ("ROW 209: P13 REACHES ITS BAND ON THE G9 SIDE AT " + ", ".join(
            f"{e['name']} (P13 {e['P13']['mean']:.3f}; B1 z {e['zB1']:+.2f}, B2 z {e['zB2']:+.2f})" for e in inb))
    else:
        lo = min(adm, key=lambda e: e["P13"]["mean"]) if adm else None
        rep["row209_surface"] = ("ROW 209: P13 NOT IN BAND AT ANY ADMISSIBLE POINT" +
                                 (f" (lowest {lo['P13']['mean']:.3f} at {lo['name']})" if lo else ""))
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=str) + "\n")
    print("floor", rep["floor"], "| stop", trace["stop"], "| path", trace["path"])
    print(f"{'point':24s} {'B1 g':>6s} {'zB1':>6s} {'B2 g':>6s} {'zB2':>6s} {'P13':>6s} {'I13':>5s} {'J':>6s} {'B7 P':>5s} R30")
    for e in surface:
        print(f"{e['name']:24s} {e['B1']['g']:+.3f} {e['zB1']:+.2f} {e['B2']['g']:+.3f} {e['zB2']:+.2f} "
              f"{e['P13']['mean']:.3f} {e['P13']['I13']:.2f} {e['J']:6.2f} {e['B7']['p_expected']:.2f} {e['R30']['verdict']}")
    print("pareto (admissible):", rep["pareto_admissible"])
    print(rep["row102"])
    print(rep.get("row209_chosen", ""), "|", rep["row209_surface"])
    print("targets on path:", json.dumps(tgt, default=str)[:1500])


if __name__ == "__main__":
    {"setup": setup, "go": lambda: go(sys.argv[2] if len(sys.argv) > 2 else 1.8), "report": report}[sys.argv[1]]()
