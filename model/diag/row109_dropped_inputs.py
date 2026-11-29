"""
Fix-queue row 109 (21 Nov 2026): the cost of run 4's cut, measured. Emulator run 4 (emulator/emulator_v4.py docstring,
INPUTS) dropped 12 inputs and held them at their C2 values in every world: G_STAB, S0, NOTICE_K, REFUTE, SKIP_PAV, MIS_K,
PK0, SC_MAX, ANSWER_AI_P, G_UNANCHORED, G_LESSON, PROF_RATE; emulator_v5 (row 31) still does (its DROPPED). Run 4 stated
the cost and did not measure it: G_STAB and S0 dominate evaluator design (d) (E10, game-based mastery minus one-session
drill at 30 days; emulator/README.md, run 3's Sobol table and run 4's step 6), so E10's ROBUST (+) across worlds left
out the two constants that drive it. This row measures (A) E10's advice over G_STAB x S0 and (B) every advice comparison
row 108 read (E1, E2, E3, E6, E7, E9, and E10) with each of the 12 dropped inputs at each end of its range, one at a
time. DEVELOPMENT EVIDENCE ON SPENT SEEDS: a reading on the release base, not a fit, a registration or a flight.
No pinned file is edited and emulator_v5.py is not touched: constants are set per job on a clone (lab/clone_lab.py,
frozen at HEAD, no edits). No corpus is opened; nothing unpublished is read; ASSISTments 2012 and sealed data are
not touched (spent seeds only, asserted by clone_lab in every job). This docstring is the pre-registration; the file is
committed alone, before any run of it (no smoke run was made).

BASE (REL, the release base): Vbc + G9_R102 1 + OCC_SD 0.32 = {G9 1, G9_F1_SESS 4, G9_F1_RTRACE True,
G9_R102 1, OCC_SD 0.32}, at HEAD's other defaults (QUIT_CURVE 0; ELIM_NO_CORRECT 1 since), evaluator harness
evaluate.R58_DESIGN_FIX True, as rows 239 and 242 set it. Row 402 (P13's before and after sittings share an occasion draw
under OCC_SD) does not touch the evaluator comparisons; the base is stated here so the reader knows OCC_SD is on.
Row 108 issued its verdicts on RBQ (QUIT_CURVE 2, H2's candidate) with RB (QUIT_CURVE 0, OCC_SD 0) beside; REL is RB +
OCC_SD .32 on today's tree, so its labels are re-read here (stage B's base) rather than borrowed.

THE RULE (row 108's, imported from diag/row108_advice.py, not copied: classify, summarise, M, M_SENS, K). g in learner SD
units per seed (paired difference / pooled learner SD of the two arms), g-bar over seeds, SE = SD / sqrt(n), I3 = g-bar
+- 3 SE. ARM AHEAD (I3 >= +m), NO MATERIAL DIFFERENCE (I3 inside (-m, +m)), REFERENCE AHEAD (I3 <= -m), else OPEN. The
margin m = .05 SD is a judgement (row 233, David's to set); .02 and .10 are printed beside and decide nothing. The
readout is row 108's eva_readout (N 400; each design's arms on branches of one warm world), imported. Stage A's E10-only
readout is the same function with quit_curve's RUNS_NEEDED and EVAL_KEYS narrowed to design (d) and E10 for the job
(e10_readout below); FL1c checks it equals the full readout's E10 exactly.

RANGES (emulator/emulator.py INPUTS, "the screen's pre-registered range, on the screen's scale"; read with
V1.to_values, so u = .5 is C2 and the ends are u = 0 and 1): x0.5..x2 in the log for G_STAB 3.0, S0 1.0, NOTICE_K 8.0,
REFUTE .2, SKIP_PAV .6, MIS_K 4.0, SC_MAX 1.6, G_LESSON .35, PROF_RATE .05; odds x0.5..x2 for PK0 .10, ANSWER_AI_P .95,
G_UNANCHORED .125. Setup asserts that V1's defaults equal the clone's world.py values. The screen's box is a judgement
(x2 either way, the same for every constant); none of these 12 has a published estimate in constants.yaml (row 26 lists
NOTICE_K, MIS_K, SC_MAX, G_LESSON, G_UNANCHORED, PK0, PROF_RATE, SKIP_PAV as judgement with no source; S0 and G_STAB are
flagged `unsourced`). G_STAB's one external anchor (row 19; constants.yaml notes): FSRS's default e^w8 is about 6.5,
times (11 - D) for difficulty D in 1-10, so the FSRS slot it replaces spans 6.5-65. That is a software default fitted to
adult flashcard reviews, NOT READ here (no paper, no FSRS parameter file opened for this row), so it is a lead: the
WIDENED box below takes it as G_STAB's upper range, and the screen box stays the primary.
  A  E10 over G_STAB x S0. G_STAB in {1.5, 2.1213, 3, 4.2426, 6} (screen, x2^(-1, -.5, 0, .5, 1)) plus {13, 30, 65}
     (row 19's FSRS slot, unread); S0 in {.5, .7071, 1, 1.4142, 2} (screen) plus {.25, 4} (x4 either way: S0 has no source
     at all, so its range is widened as for an unpublished value, a judgement). 8 x 7 = 56 points; SCREEN BOX = the 25
     points with G_STAB in [1.5, 6] and S0 in [.5, 2]; WIDENED BOX = all 56. Seeds 0-7 per point (spent); the C2 point
     (3, 1) is REL itself, read on all 31 spent seeds (FL1a).
  B  One at a time, every comparison: each of the 12 at u = 0 and u = 1 (24 ends), seeds 0-7, the full readout; REL on
     all 31 spent seeds as the base.

STATISTICS.
  A  per point: row 108's summarise(g, d) over its 8 seeds (unpaired; 31 at C2) -> its label at m. E10's base class is
     REL's label (31 seeds).
  B  per comparison c and end p, paired with REL on seeds 0-7: Delta_s = g_p,s - g_REL,s; shift = mean Delta, SE_D its
     paired SE; MOVES when |shift| >= 3 SE_D. The end's estimate g_p = g-bar_REL(31) + shift, SE_p = sqrt(SE_REL(31)^2 +
     SE_D^2), classified by row 108's classify at m. DOES NOT REACH when the per-seed d (raw difference) of c is
     bit-identical to REL's on all 8 seeds.
  Interval reported everywhere: I3, the 95% t interval, the raw difference d with its SE beside g (E10's learner SD is
  small, about .02, so a small raw difference is a large g: printed beside, deciding nothing).

VERDICTS (strings fixed here; thresholds above).
  A, for each box (SCREEN, WIDENED), in this order:
    "ROW 109 E10 <BOX>: NOT SETTLED FOR ADVICE: RECOMMENDATION CHANGES AT <points (label)>" if any point's label is
        SETTLED in a class other than REL's;
    "ROW 109 E10 <BOX>: OPEN AT <points>: NOT SETTLED AT 8 SEEDS" if any point is OPEN (none changes);
    "ROW 109 E10 <BOX>: SETTLED FOR ADVICE: <REL's class> AT EVERY POINT (smallest g <v> [I3] at G_STAB <a>, S0 <b>)".
    The registered primary is the SCREEN box; the WIDENED box is reported beside it and is the row's answer to row 19's
    range. If REL's own E10 label is OPEN, A reports "ROW 109 E10: BASE OPEN" and the points' labels only.
  B, per comparison:
    "ROW 109 <c>: BASE OPEN (<REL label>): SHIFTS ONLY" if REL's label is OPEN;
    "ROW 109 <c>: THE CUT CHANGES THE RECOMMENDATION AT <ends (label)>" if any end is SETTLED in another class;
    "ROW 109 <c>: NOT RESOLVED AT 8 SEEDS AT <ends>" if any end is OPEN (none changes);
    "ROW 109 <c>: THE CUT COSTS NO RECOMMENDATION (<REL's class> at all 24 ends; largest shift <v> at <end>)".
    Beside each: the ends that DO NOT REACH it and the ends that MOVE it at 3 SE.
  OVERALL: "ROW 109: E10 SETTLED FOR ADVICE OVER G_STAB AND S0" or "ROW 109: E10 NOT SETTLED FOR ADVICE ...", then the
    B lines. Recommendation (to David; no decision is made here): if nothing changes, emulator_v5's DROPPED may stay
    dropped for advice with the measured shifts disclosed; if something changes, the input that changes it re-enters
    the ensemble (row 31) or its range is set from a source.

FLOOR (nothing in A or B is read unless FL0-FL4 pass, else "ROW 109: FLOOR FAIL: NOT READ (<checks>)"; a failure is
fixed only by a dated amendment committed before the read it affects). Control centres computed before registering:
  FL0 EXPLICIT C2: REL with all 12 set explicitly to their C2 values (spec C2X) equals REL by digest, seed 0, on the full
      readout. Centre: identical (setting a constant to its value changes nothing).
  FL1 REPRODUCTION.
      a  E10 on REL equals row 108's kept RB records' E10 (d, g, both learner SDs; diag/out/row108-advice/records/
         evs-n400/edit/RB) exactly, all 31 seeds. Expected exact: E10 is the fact engine (evaluate.run_facts: W.build
         then patterns._facts and update_stability on a branch), and neither build (world.py l. 1184-1416) nor that path
         reads OCC_SD (l. 3346, a sitting's eta), ELIM_NO_CORRECT (l. 2487, attempt) or QUIT_CURVE; read from the code
         before writing this. If it is not exact, "BASE DIFFERS" with the per-seed differences, and the amendment names
         the commit that explains it (the brief's "or state why the base differs").
      b  Reported, not gating: RBE0 = Vbc + G9_R102 1 + ELIM_NO_CORRECT 0 (row 108's RB on today's tree, OCC_SD 0),
         seeds 0-1, every E against row 108's kept RB; and REL's 31-seed labels beside row 108's RB labels: why the base
         differs for the other comparisons.
      c  The E10-only readout equals the full readout's E10 (d, g, SDs) on REL, seeds 0-7, exactly.
  FL2 PLANTS (on real records, parent side; resolution shown before anything is read).
      a  A flip of E10: stage A's records at (G_STAB 13, S0 1) with every seed's g and d negated. A's classifier must
         label that point SETTLED FOR ADVICE: REFERENCE AHEAD and list it among the changes. (A plant in data shaped
         like the real records: same spread, the opposite sign.)
      b  A shift of .10 SD (two margins) added to E9's per-seed g at B's end S0 hi. E9's REL label is expected NO
         MATERIAL DIFFERENCE (row 108: g +.004 RBQ, +.014 RB); the planted end must read ARM AHEAD and be listed as a
         change. If REL's E9 is not NO MATERIAL DIFFERENCE, the plant goes on E6 instead (same test).
  FL3 INERT (E10): NOTICE_0 x2 (its C2 value 2.0 -> 4.0; an input known not to reach E10: it is read only in
      attempt() (l. 2208) and a sitting's response (l. 3351), neither on the fact path nor in build) on the E10-only
      readout, seeds 0-7: E10 digest equal to REL's on every seed. Centre exactly 0 by code reading.
  FL4 MIRROR (stage B's comparisons): M32 = REL with OCC_SD -0.32, the full readout, seeds 0-7, paired with REL. Centre 0
      in distribution (row 239's argument: z is N(0, 1) from its own stream, symmetric and independent of every other
      draw, so -.32 z and +.32 z have the same joint law; a control the size of the treatment, OCC_SD itself). Pass: at
      most 1 of E1, E2, E3, E6, E7, E9 moves at 3 paired SE (t with 7 df: P(|t| >= 3) = .020 each, so 2 or more of 6 by
      chance has probability about .006), and E10 is bit-identical (OCC_SD is not on the fact path).

PRIORS (before any run). E10 does not move under the 10 non-memory inputs: none is read in build or on the fact path
(world.py: NOTICE_K l. 2208/3351, REFUTE 2723/2851, SKIP_PAV 2606, MIS_K 2074, PK0 2530, SC_MAX 1746-1755/2724,
ANSWER_AI_P 2304-2309, G_UNANCHORED 2003/2030, G_LESSON 2000-2029/3391, PROF_RATE 2536), so those 20 ends should DO NOT
REACH E10. G_STAB and S0 move E10 (run 3's Sobol). Larger G_STAB makes both arms' items more durable; with
retrievability clipped at .95 on the fact path the gap may shrink at G_STAB 30-65, so the WIDENED box is where a change
would sit, if anywhere. E1-E9 at the screen's ends: shifts of a few hundredths of an SD; E7 (base g about -.09, SE .012
at 31) and E6 (about -.02) are the likeliest to be NOT RESOLVED at 8 seeds.

COMPUTE AND PLACEMENT (local only). Full readout: 65-71 s a job at one worker (row
108's kept records' `seconds`); the E10-only readout is design (d) alone (one W.build and the fact engine), estimated
5-10 s. Jobs: E10-only 55 x 8 + 31 + 8 (FL3) = 479; full 31 (REL) + 24 x 8 (B) + 8 (FL4) + 2 (RBE0) + 1 (C2X) = 234.
At 4 workers (nproc 4, nice 10, one BLAS thread each), with 20% contention: about 479 x 8 x 1.2 / 4 = 19 min and 234 x
70 x 1.2 / 4 = 82 min; about 1 h 40 min wall. Peak memory about .4 GB a worker, under the bash cgroup's limit by far.
Stages run in order: (1) floor jobs, (2) A, (3) REL 31 and M32, (4) B's ends. If the measured time of stages 1-3
projects stage 4 past 2 h 15 min total, stage 4 runs on seeds 0-5 (registered fallback; SEs then from 6 seeds) and the
report says so. Launched detached (setsid) with a tracked watcher beside it (CLAUDE.md); resumable (a finished record is
never re-run). Scratch under shared.paths.scratch_root() (LDA_SCRATCH_DIR = a working copy's row109/), deleted
at the end; records kept in diag/out/row109/records/ (about 3 MB).

AMENDMENT 1 (21 Nov, 07:58, after the first report and before any of A or B was read; no read rule, threshold, range or
  verdict string changes). The first report printed "ROW 109: FLOOR FAIL: NOT READ (FL2a)": FL0, FL1a, FL1c, FL2b, FL3
  and FL4 passed (FL1a exact on all 31 seeds; FL1b: RBE0 equals row 108's RB on every E, seeds 0-1; FL4: no comparison
  moved, E10 bit-identical). FL2a's flipped point read "SETTLED FOR ADVICE: ARM AHEAD", not REFERENCE AHEAD. The cause is
  the plant's design, not the instrument: negating a point's records flips that point's OWN sign, and the registration
  assumed (13, 1) reads ARM AHEAD like the base. A flipped point that reads ARM AHEAD means the unplanted point reads
  REFERENCE AHEAD at (G_STAB 13, S0 1). DISCLOSED: that one fact about stage A was learned from the failed floor, before
  this amendment; nothing else in A or B was printed or read. The flip now goes on a synthetic point built from REL's
  own E10 records on seeds 0-7, negated (its class is the base's by construction, whatever A holds): it must read
  REFERENCE AHEAD and be listed among the changes. The registered FL2a and its floor verdict are reported beside the
  amended one in report.json (`registered_floor_verdict`, floor.FL2a_flip_plant.registered).

    LDA_SCRATCH_DIR=<scratch>/row109 EMU_SCRATCH=<scratch>/row109/emu python3 diag/row109_dropped_inputs.py setup
    LDA_SCRATCH_DIR=<scratch>/row109 EMU_SCRATCH=<scratch>/row109/emu python3 diag/row109_dropped_inputs.py go [hours] [seeds_b]
    LDA_SCRATCH_DIR=<scratch>/row109 EMU_SCRATCH=<scratch>/row109/emu python3 diag/row109_dropped_inputs.py report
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
sys.path.insert(0, str(HERE))
import row108_advice as R108  # noqa: E402  (row 108's rule and readout; imported, not copied)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, SPENT, paired_sign  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "lab"
OUT = HERE / "out" / "row109"
KEEP = OUT / "records"
R108_RB = HERE / "out" / "row108-advice" / "records" / "evs-n400" / "edit" / "RB"
PYPATH = [str(HERE), str(WM / "lab")]
SEEDS = sorted(SPENT)
assert len(SEEDS) == 31
S8 = SEEDS[:8]
DROPPED = ["G_STAB", "S0", "NOTICE_K", "REFUTE", "SKIP_PAV", "MIS_K", "PK0", "SC_MAX", "ANSWER_AI_P", "G_UNANCHORED",
           "G_LESSON", "PROF_RATE"]
DF = {"evaluate.R58_DESIGN_FIX": True}
REL_SET = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1, "OCC_SD": 0.32}
G_STAB_LV = [1.5, 3 / math.sqrt(2), 3.0, 3 * math.sqrt(2), 6.0, 13.0, 30.0, 65.0]
S0_LV = [0.25, 0.5, 1 / math.sqrt(2), 1.0, math.sqrt(2), 2.0, 4.0]
SCREEN = lambda g, s: 1.5 - 1e-9 <= g <= 6 + 1e-9 and 0.5 - 1e-9 <= s <= 2 + 1e-9  # noqa: E731
PLANT_PT = (13.0, 1.0)
B_COMPS = ["E1", "E2", "E3", "E6", "E7", "E9", "E10"]
MIRROR_COMPS = ["E1", "E2", "E3", "E6", "E7", "E9"]
FULL = Readout.custom("row108_advice:eva_readout", {}, name="evs-n400")
E10R = Readout.custom("row109_dropped_inputs:e10_readout", {}, name="e10-n400")


# ------------------------------------------------------------------------------------------------ job side
def e10_readout(root, spec, seed, params):
    """row 108's eva_readout with quit_curve's runs and keys narrowed to design (d) and E10 (this job's process only)."""
    import quit_curve as QC
    QC.RUNS_NEEDED = [(d, w) for d, w in QC.RUNS_NEEDED if d == "d-catalogue-adult-italian" and w == "base"]
    QC.EVAL_KEYS = {"E10": QC.EVAL_KEYS["E10"]}
    assert QC.RUNS_NEEDED == [("d-catalogue-adult-italian", "base")] and QC.EVAL_KEYS["E10"][0] == QC.RUNS_NEEDED[0][0]
    return R108.eva_readout(root, spec, seed, params)


# ------------------------------------------------------------------------------------------------ parent side
def ranges():
    """{input: (lo, C2, hi)} from emulator.py's INPUTS on the screen's scales (V1.to_values at u = 0, .5, 1)."""
    sys.path.insert(0, str(WM / "emulator"))
    import emulator as V1
    sys.path.remove(str(WM / "emulator"))
    names = [n for n, _, _ in V1.INPUTS]
    out = {}
    for c in DROPPED:
        i = names.index(c)
        vals = []
        for x in (0.0, 1.0):
            u = [0.5] * V1.D
            u[i] = x
            vals.append(V1.to_values(u)[c])
        out[c] = (vals[0], float(V1.INPUTS[i][1]), vals[1])  # C2 is INPUTS' literal default (to_values(.5) may round)
    return out


def a_name(g, s):
    return f"A_g{g:.4f}_s{s:.4f}"


def specs():
    sp = {"REL": {"set": dict(REL_SET), "harness": dict(DF)},
          "M32": {"set": {**REL_SET, "OCC_SD": -0.32}, "harness": dict(DF)},
          "RBE0": {"set": {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1, "ELIM_NO_CORRECT": 0},
                   "harness": dict(DF)},
          "N0X2": {"set": {**REL_SET, "NOTICE_0": 4.0}, "harness": dict(DF)}}
    rg = ranges()
    sp["C2X"] = {"set": {**REL_SET, **{c: rg[c][1] for c in DROPPED}}, "harness": dict(DF)}
    for g in G_STAB_LV:
        for s in S0_LV:
            if (g, s) != (3.0, 1.0):
                sp[a_name(g, s)] = {"set": {**REL_SET, "G_STAB": g, "S0": s}, "harness": dict(DF)}
    for c in DROPPED:
        for end, v in (("lo", rg[c][0]), ("hi", rg[c][2])):
            sp[f"B_{c}_{end}"] = {"set": {**REL_SET, c: v}, "harness": dict(DF)}
    return sp


def lab():
    return Lab(SCR, keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze()
    sys.path.insert(0, str(L.dir / "edit" / layout.MODEL_REL))
    import world as W
    rg = ranges()
    for c in DROPPED:
        assert abs(getattr(W, c) - rg[c][1]) < 1e-12, (c, getattr(W, c), rg[c][1])
    assert W.NOTICE_0 == 2.0 and W.QUIT_CURVE == 0 and W.ELIM_NO_CORRECT == 1 and W.OCC_SD == 0.0
    for k, v in specs().items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir, "\nranges", json.dumps(rg))


def _run(L, jobs, deadline):
    r = L.run(jobs, workers=4, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def b_seeds(arg=None):
    return S8[: int(arg)] if arg else S8


def go(hours, seeds_b=None):
    deadline = time.time() + float(hours) * 3600
    L = lab()
    j = lambda ro, sp, s: L.job(ro, "edit", sp, s, pythonpath=PYPATH)  # noqa: E731
    stages = [
        [j(FULL, "C2X", 0), j(FULL, "REL", 0)] + [j(FULL, "RBE0", s) for s in (0, 1)]
        + [j(E10R, "REL", s) for s in SEEDS] + [j(E10R, "N0X2", s) for s in S8],
        [j(E10R, a_name(g, s), sd) for g in G_STAB_LV for s in S0_LV if (g, s) != (3.0, 1.0) for sd in S8],
        [j(FULL, "REL", s) for s in SEEDS] + [j(FULL, "M32", s) for s in S8],
        [j(FULL, f"B_{c}_{e}", s) for c in DROPPED for e in ("lo", "hi") for s in b_seeds(seeds_b)],
    ]
    for i, jobs in enumerate(stages):
        t0 = time.time()
        if not _run(L, jobs, deadline):
            return print("chunk ended; run go again")
        print(f"stage {i + 1} done in {time.time() - t0:.0f} s", flush=True)
    print("all runs done; run report")


def _load(L, ro, spec, seeds):
    r = L.load(ro, "edit", spec, seeds, strict=True)
    assert len(r) == len(seeds), (ro.name, spec, len(r), len(seeds))
    return sorted(r, key=lambda x: x["seed"])


def _comp(recs, c, f):
    return [r["stats"]["comp"][c][f] for r in recs]


def _cls_of(label):
    return label.split(": ", 1)[1] if label.startswith("SETTLED") else None


def classify_a(points, base_label):
    """points: {(g, s): summarise-output}. Stage A's verdict pieces for a set of points."""
    base_cls = _cls_of(base_label)
    changes = [(p, v["primary"]["label"]) for p, v in points.items()
               if v["primary"]["settled"] and _cls_of(v["primary"]["label"]) != base_cls]
    opens = [p for p, v in points.items() if not v["primary"]["settled"]]
    return base_cls, changes, opens


def verdict_a(points, base_label, box):
    if not base_label.startswith("SETTLED"):
        return f"ROW 109 E10: BASE OPEN ({base_label})"
    base_cls, changes, opens = classify_a(points, base_label)
    fmt = lambda p: f"G_STAB {p[0]:.4g}, S0 {p[1]:.4g}"  # noqa: E731
    if changes:
        return (f"ROW 109 E10 {box}: NOT SETTLED FOR ADVICE: RECOMMENDATION CHANGES AT "
                + "; ".join(f"{fmt(p)} ({lb})" for p, lb in changes))
    if opens:
        return f"ROW 109 E10 {box}: OPEN AT " + "; ".join(fmt(p) for p in opens) + ": NOT SETTLED AT 8 SEEDS"
    p = min(points, key=lambda q: points[q]["g"])
    v = points[p]
    return (f"ROW 109 E10 {box}: SETTLED FOR ADVICE: {base_cls} AT EVERY POINT (smallest g {v['g']:+.3f} "
            f"[{v['primary']['I3'][0]:+.3f}, {v['primary']['I3'][1]:+.3f}] at {fmt(p)})")


def b_end(base_recs31, base8, end8, c, base_sum, plant=0.0):
    import numpy as np
    from scipy import stats as st
    g0 = np.array(_comp(base8, c, "g"))
    g1 = np.array(_comp(end8, c, "g")) + plant
    D = g1 - g0
    n = len(D)
    sh, se_d = float(D.mean()), float(D.std(ddof=1) / math.sqrt(n))
    gp = base_sum["g"] + sh
    sep = math.sqrt(base_sum["se_g"] ** 2 + se_d ** 2)
    t = st.t.ppf(0.975, n - 1)
    d0, d1 = np.array(_comp(base8, c, "d")), np.array(_comp(end8, c, "d"))
    return {"shift": sh, "se_shift": se_d, "moves": abs(sh) >= R108.K * se_d if se_d > 0 else sh != 0,
            "g": gp, "se": sep, "ci95_shift": [sh - t * se_d, sh + t * se_d],
            "d_shift": float((d1 - d0).mean()), "se_d_shift": float((d1 - d0).std(ddof=1) / math.sqrt(n)),
            "reaches": not bool(np.array_equal(d0, d1)) or plant != 0.0,
            "primary": R108.classify(gp, sep, R108.M),
            "sensitivity": {str(m): R108.classify(gp, sep, m)["label"] for m in R108.M_SENS}}


def verdict_b(c, base_sum, ends):
    bl = base_sum["primary"]["label"]
    if not base_sum["primary"]["settled"]:
        return f"ROW 109 {c}: BASE OPEN ({bl}): SHIFTS ONLY"
    bc = _cls_of(bl)
    ch = [(e, v["primary"]["label"]) for e, v in ends.items() if v["primary"]["settled"] and _cls_of(v["primary"]["label"]) != bc]
    op = [e for e, v in ends.items() if not v["primary"]["settled"]]
    if ch:
        return f"ROW 109 {c}: THE CUT CHANGES THE RECOMMENDATION AT " + "; ".join(f"{e} ({lb})" for e, lb in ch)
    if op:
        return f"ROW 109 {c}: NOT RESOLVED AT 8 SEEDS AT " + ", ".join(op)
    e = max(ends, key=lambda q: abs(ends[q]["shift"]))
    return (f"ROW 109 {c}: THE CUT COSTS NO RECOMMENDATION ({bc} at all {len(ends)} ends; largest shift "
            f"{ends[e]['shift']:+.4f} at {e})")


def report():
    import numpy as np
    L = lab()
    rg = ranges()
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS; a reading on the release base, not a fit",
           "commit": L.meta["commit"], "base": {"set": REL_SET, "harness": DF}, "margin": R108.M, "k": R108.K,
           "ranges": rg, "G_STAB_levels": G_STAB_LV, "S0_levels": S0_LV}
    nb = len(L.load(FULL, "edit", f"B_{DROPPED[0]}_lo", S8))
    SB = S8[:nb] if nb in (6, 8) else S8
    out["stage_B_seeds"] = SB
    # ---- floor
    rel_full31 = _load(L, FULL, "REL", SEEDS)
    rel0 = [r for r in rel_full31 if r["seed"] == 0][0]
    c2x = _load(L, FULL, "C2X", [0])[0]
    FL0 = c2x["digest"] == rel0["digest"]
    rel_e10 = _load(L, E10R, "REL", SEEDS)
    rb = {s: json.loads((R108_RB / f"seed{s}.json").read_text()) for s in SEEDS}
    keys = ("d", "g", "sd_arm", "sd_ref", "n_arm", "n_ref", "sd_pooled")
    diffs = {r["seed"]: {k: r["stats"]["comp"]["E10"][k] - rb[r["seed"]]["stats"]["comp"]["E10"][k] for k in keys}
             for r in rel_e10 if any(r["stats"]["comp"]["E10"][k] != rb[r["seed"]]["stats"]["comp"]["E10"][k] for k in keys)}
    FL1a = {"exact": not diffs, "differing_seeds": diffs}
    rbe0 = _load(L, FULL, "RBE0", [0, 1])
    FL1b = {"RBE0_vs_row108_RB": {r["seed"]: {e: r["stats"]["E"][e] - rb[r["seed"]]["stats"]["E"][e] for e in r["stats"]["E"]}
                                  for r in rbe0},
            "RBE0_equal_every_E": all(r["stats"]["E"] == rb[r["seed"]]["stats"]["E"] for r in rbe0)}
    full8 = {r["seed"]: r for r in rel_full31 if r["seed"] in S8}
    FL1c = all(r["stats"]["comp"]["E10"] == full8[r["seed"]]["stats"]["comp"]["E10"] for r in rel_e10 if r["seed"] in S8)
    n0 = _load(L, E10R, "N0X2", S8)
    rel_e10_8 = {r["seed"]: r for r in rel_e10 if r["seed"] in S8}
    FL3 = all(r["digest"] == rel_e10_8[r["seed"]]["digest"] for r in n0)
    m32 = _load(L, FULL, "M32", S8)
    mir = {c: paired_sign([b["stats"]["comp"][c]["g"] - full8[b["seed"]]["stats"]["comp"][c]["g"] for b in m32], k=R108.K)
           for c in MIRROR_COMPS}
    n_moved = sum(v["sign"] != "0" for v in mir.values())
    e10_same = all(b["stats"]["comp"]["E10"] == full8[b["seed"]]["stats"]["comp"]["E10"] for b in m32)
    FL4 = {"per_comparison": mir, "n_moved": n_moved, "E10_bit_identical": e10_same, "pass": n_moved <= 1 and e10_same}
    # stage A records (needed for FL2a)
    base_e10 = R108.summarise(_comp(rel_e10, "E10", "g"), _comp(rel_e10, "E10", "d"))
    pts = {(3.0, 1.0): base_e10}
    arecs = {}
    for g in G_STAB_LV:
        for s in S0_LV:
            if (g, s) == (3.0, 1.0):
                continue
            rr = _load(L, E10R, a_name(g, s), S8)
            arecs[(g, s)] = rr
            pts[(g, s)] = R108.summarise(_comp(rr, "E10", "g"), _comp(rr, "E10", "d"))
    pl = arecs[PLANT_PT]
    pts_pl = dict(pts)
    pts_pl[PLANT_PT] = R108.summarise([-x for x in _comp(pl, "E10", "g")], [-x for x in _comp(pl, "E10", "d")])
    _, ch_pl, _ = classify_a(pts_pl, base_e10["primary"]["label"])
    FL2a_registered = {"planted_label": pts_pl[PLANT_PT]["primary"]["label"],
                       "pass": pts_pl[PLANT_PT]["primary"]["label"] == "SETTLED FOR ADVICE: REFERENCE AHEAD"
                       and PLANT_PT in [p for p, _ in ch_pl]}
    # Amendment 1: the flip goes on a synthetic point made of REL's own seeds 0-7, whose class is the base's by
    # construction, so the plant cannot coincide with the real reading at the point it sits on
    syn = [r for r in rel_e10 if r["seed"] in S8]
    pts_a1 = dict(pts)
    pts_a1[("PLANT", "REL-flipped")] = R108.summarise([-x for x in _comp(syn, "E10", "g")],
                                                      [-x for x in _comp(syn, "E10", "d")])
    _, ch_a1, _ = classify_a(pts_a1, base_e10["primary"]["label"])
    lab_a1 = pts_a1[("PLANT", "REL-flipped")]["primary"]["label"]
    FL2a = {"registered": FL2a_registered, "amended_label": lab_a1,
            "pass": lab_a1 == "SETTLED FOR ADVICE: REFERENCE AHEAD" and ("PLANT", "REL-flipped") in [p for p, _ in ch_a1]}
    # stage B base and FL2b
    base_b = {c: R108.summarise(_comp(rel_full31, c, "g"), _comp(rel_full31, c, "d")) for c in B_COMPS}
    base8 = [full8[s] for s in SB]
    pc = "E9" if base_b["E9"]["primary"]["label"] == "SETTLED FOR ADVICE: NO MATERIAL DIFFERENCE" else "E6"
    endrec = {f"{c}_{e}": _load(L, FULL, f"B_{c}_{e}", SB) for c in DROPPED for e in ("lo", "hi")}
    pe = b_end(rel_full31, base8, endrec["S0_hi"], pc, base_b[pc], plant=0.10)
    FL2b = {"comparison": pc, "end": "S0_hi", "planted": pe,
            "pass": pe["primary"]["label"] == "SETTLED FOR ADVICE: ARM AHEAD" and
            "CHANGES" in verdict_b(pc, base_b[pc], {"S0_hi": pe})}
    checks = {"FL0": FL0, "FL1a": FL1a["exact"], "FL1c": FL1c, "FL2a": FL2a["pass"], "FL2b": FL2b["pass"],
              "FL3": FL3, "FL4": FL4["pass"]}
    out["floor"] = {"FL0_explicit_C2": FL0, "FL1a_E10_reproduces_row108_RB": FL1a, "FL1b_reported": FL1b,
                    "FL1c_E10_readout_equals_full": FL1c, "FL2a_flip_plant": FL2a, "FL2b_shift_plant": FL2b,
                    "FL3_inert_NOTICE_0": FL3, "FL4_mirror": FL4, "checks": checks}
    failed = [k for k, v in checks.items() if not v]
    if failed:
        out["verdict"] = f"ROW 109: FLOOR FAIL: NOT READ ({', '.join(failed)})"
        return _write(out)
    # ---- A
    fmtp = lambda p: f"G_STAB {p[0]:.4g}, S0 {p[1]:.4g}"  # noqa: E731
    out["A"] = {fmtp(p): {"G_STAB": p[0], "S0": p[1], "screen": SCREEN(*p), **v} for p, v in pts.items()}
    scr = {p: v for p, v in pts.items() if SCREEN(*p)}
    out["A_verdict"] = {"SCREEN": verdict_a(scr, base_e10["primary"]["label"], "SCREEN BOX"),
                        "WIDENED": verdict_a(pts, base_e10["primary"]["label"], "WIDENED BOX")}
    # ---- B
    B, vb = {}, {}
    for c in B_COMPS:
        ends = {e: b_end(rel_full31, base8, r, c, base_b[c]) for e, r in endrec.items()}
        B[c] = {"base": base_b[c], "ends": ends, "not_reached_by": [e for e, v in ends.items() if not v["reaches"]],
                "moved_by": [e for e, v in ends.items() if v["moves"]]}
        vb[c] = verdict_b(c, base_b[c], ends)
    out["B"] = B
    out["B_verdict"] = vb
    out["base_vs_row108_RB"] = {c: {"REL": base_b[c]["primary"]["label"], "REL_g": base_b[c]["g"]} for c in B_COMPS}
    a_ok = out["A_verdict"]["SCREEN"].startswith("ROW 109 E10 SCREEN BOX: SETTLED")
    out["registered_floor_verdict"] = "ROW 109: FLOOR FAIL: NOT READ (FL2a)" if not FL2a_registered["pass"] else "FLOOR PASS"
    out["verdict"] = ("ROW 109: E10 SETTLED FOR ADVICE OVER G_STAB AND S0" if a_ok else
                      "ROW 109: E10 NOT SETTLED FOR ADVICE OVER G_STAB AND S0 (" + out["A_verdict"]["SCREEN"] + ")")
    return _write(out)


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(out, indent=1, default=str) + "\n")
    print(out.get("verdict"))
    print(json.dumps(out.get("floor", {}).get("checks"), default=str))
    for k in ("A_verdict", "B_verdict"):
        if k in out:
            print(json.dumps(out[k], indent=1))
    return out


if __name__ == "__main__":
    a = sys.argv[2:]
    {"setup": setup, "go": lambda: go(a[0] if a else 1.9, a[1] if len(a) > 1 else None),
     "report": report}[sys.argv[1]]()
