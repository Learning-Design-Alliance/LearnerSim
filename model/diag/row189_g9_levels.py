"""
Fix-queue row 189 (20 Nov 2026): G9's F2 (ACT-R activation with spacing-dependent decay, Pavlik & Anderson 2005) and
F3 (the world's FSRS item rule at the component) are NOT YET EXPRESSIBLE (world readout) (row 105, diag/g9_states_105.py,
out/g9-states-105/): each form's own law gives its spacing signature on its own trace, but B2's check does not carry it
(F2 dS28 +.0010, SE .0016; F3 interaction -.0040, SE .0006). This script (1) finds the level that carries each signature
and measures why the check loses it, (2) reruns the expressibility floor on that level, (3) carries F2's constants as
dials over Pavlik & Anderson 2005 Table 1's data sets and G9_EV_S, and (4) only for a form that becomes expressible,
reads what it moves against it. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: a floor and a screen,
not a fit, a registration or a flight; no constant is adopted. It opens no corpus and reads nothing unpublished.
This docstring is the pre-registration; it is committed alone, before any run of this script that computes a
statistic (a smoke run at N 40 on throwaway scratch checked only that the jobs run; no value was printed or read).
No pinned file is edited (world.py, patterns.py, simulator-statistic files, flight2_*, score_flight2, mechanisms.yaml,
targets.yaml, target_registry.py): F2, F3 and F3's one new flag are edits to the clone's edit/ tree only.

THE BASE. The release base, as rows 89 (diag/row89_summer.py) and 195 (diag/row195_quit.py) and 72-73 set it up:
REL = G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1; the evaluator jobs (this file's readout and the battery) carry
harness evaluate.R58_DESIGN_FIX; the targets readout carries the world constants only (TREL). Rows 72/73's flags are
not in world.py and stay off. QUIT_CURVE is world.py's default 0, as row 89 and rows 72-73 left it (row 195 used 2;
not here). A form replaces F1 on the same world: Fn = G9 n (F1's dials are inert under G9 2 and 3).

SOURCES. F2's constants: Pavlik & Anderson 2005, Cognitive Science 29(4), 559-586, doi:10.1207/s15516709cog0000_14,
Table 1, p. 572 (re-read from the PDF David supplied, 20 Nov 2026; diag/SOURCE-CHECKS.md row 59 entry). (a, c) per data
set: Experiment (.177, .217), Experiment reduced model (.172, .250), Bahrick 1979 / Bahrick & Phelps 1987 (.217, .143),
Rumelhart 1967 (.149, .495), Young 1971 (.300, .419), Glenberg 1976 (.058, .283); tau -.704 and s .255 fixed in every
column; h .025 in the first three columns and n/a in the last three (no between-session time), kept at .025 here; the
encoding scalar b (3.79 for Bahrick, .352 for Glenberg) is not in the code and is not carried (stated limit).
G9_EV_S (15 s of psychological time per event) is the code's judgement, dialled at 5 and 45 s (judgement: a third and
three times). F3's constants are the world's own item-memory constants, unchanged.

WHY THE CHECK CAN LOSE THE SIGNATURE (read from world.py at HEAD and known_answers.SPECS before writing this; each is a
hypothesis the reads below measure, none was computed):
  D  DESIGN. B2's battery design gives every arm the lesson on day 0 (L0), so the massed arm (4 retrievals on day 7) is
     itself spaced a week from its first presentation; the spaced arm (2 on day 0, 2 on day 7) adds two presentations
     right after the lesson, which F2 decays fast (high activation) and F3 barely grows (retrievability near 1). Row 72's
     Amendment 1 found the same symmetry for v7f and named the source's design, Rohrer & Taylor 2007 Exp 1 (pp. 486-487,
     Fig. 2a): Massers practised right after the tutorial in session 1 and were tested a week later; Spacers practised
     in sessions 1 and 2 and were tested a week after session 2 (B2RT below).
  R  F3'S INPUT. In the world an event's R is the attempt's own p (or the component's noise-free expected correctness
     for a study), which reads the durable component and barely falls over a week; FSRS's spacing term grows stability
     by exp(R_EFF (1 - R)) - 1, so at the battery's practice accuracy (about .26) every event grows stability as if
     spaced, massed repeats included. Row 105's E1 gave F3 its trace's own retrievability. Row 58's (c) is the same
     fix for F1 (R read on the trace). For F2 (c) is empty: F2's law takes no R; its decay reads its own activation.
  L  DILUTION. The check reads theta = durable + G x ret; the labile gain G is small next to the durable part, so a
     difference in ret of a few points moves the check by G x that.

THE CLONE. lab/clone_lab.py Lab.freeze() at the commit of this file (DEFAULT_FILES); edit/ = HEAD plus
  - F2: diag/g9_memory.py G9_FORMS[2], unchanged (the block row 105 read);
  - F3: G9_FORMS[3] with one flag: G9_F3_RTRACE (default False = the block row 105 read): on, an event's R is the
    trace's own FSRS retrievability retrievability(S, cal - t_ev) (0 for a new trace, whose first event takes S0 or
    STUDY_FRAC S0 whatever R is), for every event kind. F3C = G9 3 + G9_F3_RTRACE True ("R on the trace", row 58's (c)
    generalised: FSRS's own R, not .75 x ret, because .75 is F1's R&K mapping and FSRS's R at a review is the predicted
    recall itself).
  Every flag off and G9 0 is HEAD byte for byte. Scratch shared.paths scratch_root()/row189; records kept in
  diag/out/row189/records/. Spent seeds only (clone_lab asserts it). Three workers at nice 10, one BLAS thread each.

SPECS (DF = harness evaluate.R58_DESIGN_FIX on every evaluator job; T-twins carry the world constants only):
  NOL       no labile level: DF only (G9 0). The reference for the check level (row 105 read against base C0).
  REL/TREL  the release base (F1, Vbc, row 102).
  F2/TF2    G9 2 at the Experiment column.  F3/TF3  G9 3.  F3C/TF3C  G9 3, G9_F3_RTRACE True.
  F2 dials (G9 2): F2red (.172, .250), F2bah (.217, .143), F2rum (.149, .495), F2you (.300, .419), F2gle (.058, .283),
            F2ev5 (Experiment column, G9_EV_S 5), F2ev45 (G9_EV_S 45); twins T<name>.

THE LEVEL READOUT (`expr_readout`, this file; one warm world per job, every arm on a branch, as the battery). Designs:
  B2    known_answers.SPECS["B2"] unchanged: L0 then heavy_massed (4 retrievals day 7) / light_massed (2, day 7) /
        spaced (2 + 2 on days 0 and 7); end day 7; checks at the end (immediate), +7 and +28 days.
  B2RT  row 72's Amendment 1 designs with a 28-day check added: B2RT-massed (L0, then 4 retrievals on day 0; end day 0)
        and B2RT-spaced (L0, then 2 on day 0 and 2 on day 7; end day 7); checks at each arm's end, +7, +28.
  At every check (immediately before the evaluator's 40-item check scores the branch; WA.test_score_items is wrapped,
  nothing is drawn) three levels are read per learner, averaged over the two target components:
    C   the check score (the world readout, row 105's);
    T   ret, the trace's own retrievability (the form's recall probability for F2, FSRS R for F3, F1's for REL; 1 where
        no trace exists) - "R and ret on the trace";
    LG  G x ret, the labile share of theta, i.e. of what the check reads.
  Per design, level and check t: S(t) = mean(spaced) - mean(massed) (B2: spaced vs heavy_massed; B2RT: spaced vs
  massed). Per form F, paired by seed against NOL (no labile level: T = 1 and LG = 0 throughout, so at T and LG the
  form's own value is read):  dS28 = S_F(28) - S_NOL(28);  dI = [S_F(28) - S_F(imm)] - [S_NOL(28) - S_NOL(imm)].
  Signature at a cell (level, design), k = 3 (clone_lab.paired_sign): PRESENT if dS28 or dI is "+"; WRONG DIRECTION
  if neither is "+" and one is "-"; else ABSENT (3 SE printed beside). Row 105's rule, on more levels and designs.
  Seeds 0-5, N 400 (row 105's). REL's own cells are reported beside (F1's signature), deciding nothing.

DETECTION FLOOR (first; nothing real is read unless N0-N2 and FP3 pass; a cell whose FP1 fails is BLIND and its form
  readings are not read; a failure is fixed by a dated amendment).
  N0  NULL: edit/ base equals head/ base by digest, seed 0, on the level readout and the battery (KA); and on the 33
      targets when step 4 runs.
  N1  REPRODUCTION: under REL the level readout's B2 check means and variances (immediate, delayed_7, delayed_28, all
      learners, every arm) and B2RT's delayed_7 equal rows 72-73's kept REL records (diag/out/row72-73/records/ka-n400
      and ka-b2rt-n400, edit/REL) to 1e-12 on every seed 0-5. When step 4 runs: KA REL equals rows 72-73's kept KA REL
      by digest (seeds 0-5), and TREL equals row 219's kept TVbcR by digest (seeds 0-3).
  N2  THE FORMS TAKE: on seed 0 the level readout's digest differs between REL, F2, F3 and F3C pairwise.
  FP1 PLANT (readout hook, spec REL): at each delayed check of the reference (massed) arm, every target trace loses
      delta = .06 of its retrievability (ret -> ret (1 - delta), moved into theta by world._g9_set_ret, so theta loses
      G x ret x delta). delta is sized to the smaller form signature on its own trace at B2's dose (row 105's E1: F2
      S4(28) .061; F3 .127). Its predicted sign on dS28 is "+" at T, LG and C on both designs; a cell SEES the plant if
      PL - REL on dS28 is "+" at 3 paired SE (seeds 0-5). The plant's C / T ratio is the measured dilution.
  FP3 INERT (leak check, the same size): the plant's operation with the same delta, arm and checks, on the maths
      components the check does not read. Must not be named ("+" or "-" at 3 paired SE) on dS28 or dI at any cell.
      It shows the hook and branch machinery do not leak into the targets; it is not a test of a mechanism.

EXPRESSIBILITY (12.2 step 2a, per form, at its constants): the cells read are those where FP1 passes.
  "ROW 189 <F>: EXPRESSIBLE ON THE CHECK (<design>): dS28 <x> (SE <se>), dI <x> (SE <se>)"   C PRESENT on a design;
  "ROW 189 <F>: EXPRESSIBLE ON THE TRACE (<levels> on <designs>); THE CHECK DOES NOT CARRY IT (C: <state per design>)"
      T or LG PRESENT on a design, C not: the law acts on the world's own trace in the world's own runs and the
      labile share of theta carries (LG) or not, but the check dilutes it below resolution;
  "ROW 189 <F>: NOT EXPRESSIBLE AT ANY LEVEL READ (<state per cell>)".
  Either EXPRESSIBLE label opens step 4 (the form acts in the world at its literature's sign at a named level; what it
  moves is then a consequence of that law). F3 as coded and F3C are judged separately; if only F3C is expressible, F3
  as coded is "NOT YET EXPRESSIBLE (form input: R)" and step 4 reads F3C (a different variant from out/g9's F3, whose
  records are then not read against it). F2 is judged at every Table 1 point and EV_S dial; F2 is expressible where
  any point is, and step 4 reads each expressible point. The mechanism decomposition (D, R, L) is read off the cells:
  D = B2RT minus B2 at the same level; R = F3C minus F3; L = the plant's transmission C / T and LG / T.

STEP 4 (only for an expressible form or point; read on the release base, the registered reading):
  33 targets (Readout.targets, N 1500, seeds 0-3) T<F> against TREL, paired; KA battery B1-B9 (Readout.ka, N 400,
  seeds 0-5) <F> against REL, for F2 at the Experiment column, F3 and F3C only (dial points: targets only). Rows 72-73's
  rules and code (diag/row72_73_switches.tgt_read, ka_beside, verdict): a target AWAY = away from or out of its band
  with |change| >= 3 paired SE; a KA contrast AWAY at 3 paired SE, the form's own contrast (B2) excepted.
  "TESTED: DISFAVOURED: <what moved away, change, SE>" if any target or KA contrast is AWAY;
  "TESTED: NOT DISFAVOURED: leans to the form on <targets toward at 3 SE>; to the base on <away at 2-3 SE>" otherwise.
  F2 overall: "TESTED: DISFAVOURED ACROSS TABLE 1" if the Experiment column and every expressible data-set point is
  DISFAVOURED; "TESTED: DISFAVOURED AT <points>; NOT DISFAVOURED AT <points>" if they differ (the dial line decides
  nothing alone; the EV_S points are reported beside).
  BESIDE, deciding nothing: out/g9's records read against the form by row 105's rule (out/g9-states-105/report.json
  states.<F>.records_moves; at C0, 2 SE, 16 Nov tree), for F2 and F3 as coded only. (19 Nov): summer loss is a
  long gap in the memory model, so P13_summer_loss moving is a memory result, read like any other target.
  A form NOT EXPRESSIBLE at every level stays "OPEN: NOT YET EXPRESSIBLE (<reason>)", with its next action.
  CAVEAT on every verdict: each form is read at its own (or Table 1's) constants on a base whose G9 dials (AR, AS,
  P13's calibration) were fitted under F1; a form refitted to B1, B2 and P13 as row 102 did for F1 could read
  otherwise (row 31's ensemble, not this).

PRIORS (written before any run). F3 as coded: T on B2 about 0 or negative (R = p about .26 grows every event alike, and
  massed4's four day-7 successes compound); F3C: T on B2 small (the lesson's day-0 trace makes the massed arm's day-7
  review a spaced one), positive on B2RT. F2: T positive on B2RT, small on B2. C: diluted; the plant's C / T about .1 or
  less; the forms likely EXPRESSIBLE ON THE TRACE (B2RT), not on the check. Step 4 for F2 at the Experiment column:
  P13 about 1.5 (out/g9), DISFAVOURED; the faster-decay data sets (Young, Rumelhart: larger c) worse, Glenberg (a .058)
  and EV_S 5 less; F3/F3C: P13 about 1.4, DISFAVOURED.

PLACEMENT (section 11; local only; the limit is the bash cgroup's 13,674 MB).
  | job | per unit (source) | peak memory | count | core-min |
  | level readout, N 400 | about 10 s (B2 + B2RT is 5 arms of the battery's ~30; KA 15-19 s, diag/out/h1-memory) |
  |   about .4 GB (row 219) | 15 specs x 6 + 2 PL/IN x 6 + 2 null = about 104 | about 20 |
  | KA, N 400 | 15-19 s (h1-memory, h4-ablation-arms) | .4 GB | 4 x 6 + 2 = 26 | about 8 |
  | targets, N 1500 | 77-125 s (h4-ablation-arms, h1-memory TVbc) | .4 GB | (1 + up to 10) x 4 + 2 = up to 46 | about 80 |
  About 110 core-minutes, about 40 minutes wall at 3 workers, under the one-hour line; 3 x .4 GB against 13.7 GB.
  Launched detached at nice 10, a tracked watcher beside it; resumable (clone_lab skips finished records).

AMENDMENT 1 (19 Nov 2026, about 23:15 Denver; written after the floor ran and before any form statistic was computed or
  read: the F2, F3 and F3C seed-0 records exist only for N2's digest comparison). WHAT WAS SEEN (out/row189/floor.json):
  N0, N1 (largest difference 0) and N2 pass; FP1 sees the plant at every cell (dS28 B2: C +.0037, SE .00014; T +.0207,
  SE .0009; LG +.0080, SE .0003; B2RT: C +.0041 (.0002), T +.0204 (.0009), LG +.0080 (.0003); C / T .18 and .20, LG / T
  .39); FP3 FAILED at C only: the inert reads exactly 0 at T and LG on both designs but moves C by -.00020 (SE .00004) on
  B2 and -.00017 (SE .00005) on B2RT (dS28 and dI alike), so the registered verdict is "FLOOR FAIL: NOT READ".
  WHY: the registered inert's premise was wrong. The check's response (workarounds._score) reads the target's limit,
  world.limit() = k_tilde + theta M^T, and M is dense (checked on a seed-0 world: each target component 5 and 6 has a
  non-zero coupling to all 47 other components, every domain). So no component is unread by the check; lowering other
  components' theta lowers the targets' limits. That is a second path from the labile level to the check (growth
  coupling), a world property, not a leak of the hook: the hook leaves the targets' own traces and labile shares exactly
  unchanged (T and LG: 0 on every seed).
  AMENDED FP3: judged at T and LG only (passes as seen); at C the inert's move is reported as the measured coupling path,
  not a pass or fail. It is opposite in sign to the plant and 5% of its C size, so it cannot manufacture a "+" at C;
  a form's C-level PRESENT is read as registered. Nothing else changes: thresholds, k, seeds, cells, labels and step 4
  stand. The report carries the registered floor verdict beside the amended one, and every C-level reading carries this
  caveat.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row189_g9_levels.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row189_g9_levels.py go [hours]   # floor, levels, step 4; resumable
    LDA_SCRATCH_DIR=<scratch> python3 diag/row189_g9_levels.py report                  # diag/out/row189/report.json
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, WMREL  # noqa: E402
import clone_lab as CL  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row189"
OUT = HERE / "out" / "row189"
KEEP = OUT / "records"
PYPATH = [str(HERE), str(WM / "lab")]
WORKERS = 3
SEEDS = [0, 1, 2, 3, 4, 5]
TGT_SEEDS = [0, 1, 2, 3]
K3 = 3.0
DELTA = 0.06
DF = {"evaluate.R58_DESIGN_FIX": True}
REL = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1}
TABLE1 = {"F2red": (0.172, 0.250, "Experiment, reduced model"), "F2bah": (0.217, 0.143, "Bahrick 1979; Bahrick & Phelps 1987"),
          "F2rum": (0.149, 0.495, "Rumelhart 1967"), "F2you": (0.300, 0.419, "Young 1971"),
          "F2gle": (0.058, 0.283, "Glenberg 1976")}
WORLDS = {"REL": REL, "F2": {"G9": 2}, "F3": {"G9": 3}, "F3C": {"G9": 3, "G9_F3_RTRACE": True},
          "F2ev5": {"G9": 2, "G9_EV_S": 5.0}, "F2ev45": {"G9": 2, "G9_EV_S": 45.0}}
WORLDS.update({k: {"G9": 2, "G9_A": a, "G9_C": c} for k, (a, c, _) in TABLE1.items()})
F2_POINTS = ["F2"] + list(TABLE1) + ["F2ev5", "F2ev45"]
FORMS = ["F2", "F3", "F3C"] + F2_POINTS[1:]
SPECS = {"NOL": {"harness": dict(DF)}}
SPECS.update({k: {"set": dict(v), "harness": dict(DF)} for k, v in WORLDS.items()})
SPECS.update({"T" + k: {"set": dict(v)} for k, v in WORLDS.items()})
LEVELS = ("C", "T", "LG")
DESIGNS = {"B2": (("B2", "spaced"), ("B2", "heavy_massed")), "B2RT": (("B2RT-spaced", "spaced"), ("B2RT-massed", "massed"))}
CHECKS = ("immediate", "delayed_7", "delayed_28")
ROW72 = HERE / "out" / "row72-73" / "records"
ROW219_TR = HERE / "out" / "row219" / "records" / "targets-n1500" / "edit" / "TVbcR"

F3_ANCHOR = "    S = w.g9_S[i, k]\n"
F3_FLAG = ("    if G9_F3_RTRACE:  # row 189: R read on the trace (FSRS's own retrievability; a new trace's R is unused)\n"
           "        R = np.where(S > 0, retrievability(S, cal - w.g9_tev[i, k]), 0.0)\n")
CONST_ANCHOR = "G9_R102_AR, G9_R102_AS = 159.62183336038407, 0.5\n"
CONST_NEW = CONST_ANCHOR + ("# Row 189 (diag/row189_g9_levels.py; clone only): F3's event R read on the trace (FSRS retrievability)\n"
                            "G9_F3_RTRACE = False\n")


def edits():
    import g9_memory as GM
    f3 = GM.G9_FORMS[3]
    assert f3.count(F3_ANCHOR) == 1
    f3 = f3.replace(F3_ANCHOR, F3_ANCHOR + F3_FLAG)
    a = GM.FORM_ANCHOR
    return [("world.py", CONST_ANCHOR, CONST_NEW), ("world.py", a, a + GM.G9_FORMS[2] + "\n\n" + f3 + "\n\n")]


def rd(name, n=400):
    return {"x": Readout.custom("row189_g9_levels:expr_readout", {"n": n, "plant": None}, name=f"lev-n{n}"),
            "pl": Readout.custom("row189_g9_levels:expr_readout", {"n": n, "plant": "PL"}, name=f"lev-pl-n{n}"),
            "in": Readout.custom("row189_g9_levels:expr_readout", {"n": n, "plant": "IN"}, name=f"lev-in-n{n}"),
            "ka": Readout.ka(), "tgt": Readout.targets()}[name]


def lab():
    return Lab(SCR / "lab", keep=KEEP)


# ------------------------------------------------------------------------------------------------ job side
def _designs(KA):
    b2rt = {"B2RT-massed": KA._spec("B2RT-massed", [KA._arm("massed", [KA.L0, KA._ph("Massed 4", "retrieval", [0], 4)],
                                                          ref=True)], 0, [7, 28]),
            "B2RT-spaced": KA._spec("B2RT-spaced", [KA._arm("spaced", [KA.L0, KA._ph("Spaced 2+2", "retrieval", [0, 7], 2)],
                                                          ref=True)], 7, [7, 28])}
    return {"B2": KA.SPECS["B2"], **b2rt}


def expr_readout(root, spec, seed, params):
    """B2 and B2RT on branches of one warm world; per check the score (C), the trace's ret (T) and G x ret (LG) on the
    targets, per learner, read just before the check scores the branch. params['plant']: None, 'PL' or 'IN'."""
    import numpy as np
    import clone_lab as CLj
    KA = CLj.known_answers_module()
    os.environ["OVERRIDE"] = ",".join(spec.get("override", []))
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    CLj._assert_tree(root)
    CLj._apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W}, spec)
    W.N_LEARNERS = int(params.get("n", 400))
    WA.install_hints_switch(W)
    levers = C.load_levers()
    plans = {k: C.compile_design(v, levers) for k, v in _designs(KA).items()}
    starts = {p["start"]["day"] for p in plans.values()}
    assert len(starts) == 1, starts
    plant = params.get("plant")
    assert plant in (None, "PL", "IN")
    st = {"ref": False, "n": 0, "rec": None, "targets": None}
    orig = WA.test_score_items

    def wrapped(W_, c, d, comps, *a, **kw):
        tg = list(st["targets"])
        delayed = st["n"] > 0
        st["n"] += 1
        has = getattr(c, "g9_G", None) is not None
        if plant and st["ref"] and delayed and has:
            if plant == "PL":
                ks = tg
            else:
                ks = [W.comp(W.MATHS, q) for q in range(W.PER_DOMAIN) if W.comp(W.MATHS, q) not in tg]
            for k in ks:
                i = np.flatnonzero(c.g9_G[:, k] > 0)
                if len(i):
                    W._g9_set_ret(c, i, np.full(len(i), k), c.g9_ret[i, k] * (1 - DELTA))
        if has:
            ret, G = c.g9_ret[:, tg], c.g9_G[:, tg]
        else:
            ret, G = np.ones((c.theta.shape[0], len(tg))), np.zeros((c.theta.shape[0], len(tg)))
        st["rec"].append({"T": ret.mean(1), "LG": (G * ret).mean(1), "th": c.theta[:, tg].mean(1)})
        return orig(W_, c, d, comps, *a, **kw)

    WA.test_score_items = wrapped
    try:
        start = starts.pop()
        w = W.build(seed)
        while w.day < start:
            W.school_day(w)
        res, lev = {}, {}
        for key, plan in plans.items():
            targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
            res[key], lev[key] = {}, {}
            for a in plan["arms"]:
                st.update({"ref": a["name"] == "heavy_massed" if key == "B2" else key == "B2RT-massed", "n": 0, "rec": [],
                           "targets": targets})
                res[key][a["name"]] = E.run_arm(W, W.branch(w), a, plan, targets, seed)
                names = ["immediate"] + [f"delayed_{x}" for x in plan["checks"]["delayed_days"]]
                assert len(st["rec"]) == len(names), (len(st["rec"]), names)
                lev[key][a["name"]] = {nm: {x: np.asarray(r[x], float) for x in ("T", "LG", "th")}
                                       for nm, r in zip(names, st["rec"])}
    finally:
        WA.test_score_items = orig
    CLj._assert_tree(root)
    summ = {}
    for key, arms in res.items():
        summ[key] = {}
        for an, o in arms.items():
            s = {}
            for ck in CHECKS:
                v = np.asarray(o[ck], float)
                s[f"C|{ck}"] = [float(v.mean()), float(v.var())]
                for x in ("T", "LG", "th"):
                    u = lev[key][an][ck][x]
                    s[f"{x}|{ck}"] = [float(u.mean()), float(u.var())]
            summ[key][an] = s
    raw = {"res": res, "lev": {k: {a: {c: {x: v.tolist() for x, v in d.items()} for c, d in o.items()}
                                   for a, o in ar.items()} for k, ar in lev.items()}}
    return {"stats": summ, "digest": CLj.digest(raw), "score_digest": CLj.digest(res)}


# ------------------------------------------------------------------------------------------------ driver
def setup():
    L = lab()
    sha = L.freeze()
    L.apply_edits(edits(), label="row 189: G9 F2 and F3 (g9_memory.G9_FORMS) + G9_F3_RTRACE, all off")
    L.add_spec("base", {})
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("lab frozen at", sha[:9])


def J(L, r, spec, seeds, tree="edit"):
    return [L.job(rd(r), tree, spec, s, pythonpath=PYPATH) for s in seeds]


def _run(L, jobs, deadline=None):
    r = L.run(jobs, workers=WORKERS, deadline=deadline)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def _recs(L, r, spec, seeds, tree="edit"):
    x = L.load(rd(r), tree, spec, seeds, strict=True)
    assert [y["seed"] for y in x] == list(seeds), f"missing {r} {tree} {spec}"
    return x


def _ps(v):
    return CL.paired_sign(v, k=K3)


def floor_jobs(L):
    jobs = []
    for r in ("x", "ka"):
        jobs += J(L, r, "base", [0], "head") + J(L, r, "base", [0])
    for sp in ("REL", "NOL"):
        jobs += J(L, "x", sp, SEEDS)
    jobs += J(L, "pl", "REL", SEEDS) + J(L, "in", "REL", SEEDS)
    jobs += [j for sp in ("F2", "F3", "F3C") for j in J(L, "x", sp, [0])]
    return jobs


def _S(rec, design, level, ck):
    (ds, a_s), (dm, a_m) = DESIGNS[design]
    s = rec["stats"]
    return s[ds][a_s][f"{level}|{ck}"][0] - s[dm][a_m][f"{level}|{ck}"][0]


def cell(L, spec, ref, r="x", r_ref="x"):
    """Per design and level: dS28 and dI (spec minus ref, paired by seed) at 3 SE, and the spec's own S(t)."""
    import numpy as np
    a = {x["seed"]: x for x in _recs(L, r_ref, ref, SEEDS)}
    b = {x["seed"]: x for x in _recs(L, r, spec, SEEDS)}
    out = {}
    for d in DESIGNS:
        out[d] = {}
        for lv in LEVELS:
            S = lambda rec, ck: _S(rec, d, lv, ck)  # noqa: E731
            d28 = [S(b[s], "delayed_28") - S(a[s], "delayed_28") for s in SEEDS]
            dI = [(S(b[s], "delayed_28") - S(b[s], "immediate")) - (S(a[s], "delayed_28") - S(a[s], "immediate"))
                  for s in SEEDS]
            p, q = _ps(d28), _ps(dI)
            sig = ("PRESENT" if "+" in (p["sign"], q["sign"]) else "WRONG DIRECTION" if "-" in (p["sign"], q["sign"])
                   else "ABSENT")
            out[d][lv] = {"dS28": p, "dI": q, "state": sig,
                          "S": {ck: float(np.mean([S(b[s], ck) for s in SEEDS])) for ck in CHECKS},
                          "S_ref": {ck: float(np.mean([S(a[s], ck) for s in SEEDS])) for ck in CHECKS}}
    return out


def floor_report(L):
    f0 = {r: _recs(L, r, "base", [0], "head")[0]["digest"] == _recs(L, r, "base", [0])[0]["digest"] for r in ("x", "ka")}
    worst = 0.0
    for s in SEEDS:
        mine = _recs(L, "x", "REL", [s])[0]["stats"]
        ka = json.loads((ROW72 / "ka-n400" / "edit" / "REL" / f"seed{s}.json").read_text())["stats"]["summary"]["B2"]
        rt = json.loads((ROW72 / "ka-b2rt-n400" / "edit" / "REL" / f"seed{s}.json").read_text())["stats"]["summary"]
        for arm in ("heavy_massed", "light_massed", "spaced"):
            for ck in CHECKS:
                worst = max(worst, *(abs(x - y) for x, y in zip(mine["B2"][arm][f"C|{ck}"], ka[arm][f"{ck}|all"])))
        for dk, arm in (("B2RT-massed", "massed"), ("B2RT-spaced", "spaced")):
            worst = max(worst, *(abs(x - y) for x, y in zip(mine[dk][arm]["C|delayed_7"], rt[dk][arm]["delayed_7|all"])))
    f1 = {"max_abs_diff": worst, "reproduces": worst <= 1e-12}
    dg = {sp: _recs(L, "x", sp, [0])[0]["digest"] for sp in ("REL", "F2", "F3", "F3C")}
    f2 = {"distinct": len(set(dg.values())) == 4}
    pl = cell(L, "REL", "REL", r="pl")
    inn = cell(L, "REL", "REL", r="in")
    fp1 = {d: {lv: {"dS28": pl[d][lv]["dS28"], "sees": pl[d][lv]["dS28"]["sign"] == "+"} for lv in LEVELS} for d in DESIGNS}
    for d in DESIGNS:
        t = pl[d]["T"]["dS28"]["mean"]
        for lv in ("C", "LG"):
            fp1[d][lv]["ratio_to_T"] = pl[d][lv]["dS28"]["mean"] / t if t else None
    fp3 = {d: {lv: {"dS28": inn[d][lv]["dS28"], "dI": inn[d][lv]["dI"],
                    "named": inn[d][lv]["dS28"]["sign"] != "0" or inn[d][lv]["dI"]["sign"] != "0"} for lv in LEVELS}
           for d in DESIGNS}
    fp3_reg = not any(fp3[d][lv]["named"] for d in DESIGNS for lv in LEVELS)
    fp3_ok = not any(fp3[d][lv]["named"] for d in DESIGNS for lv in ("T", "LG"))  # Amendment 1: C is reported
    base_ok = all(f0.values()) and f1["reproduces"] and f2["distinct"]
    ok = base_ok and fp3_ok
    return {"N0_null": f0, "N1_reproduction": f1, "N2_forms_take": {**f2, "digests": dg}, "FP1_plant": fp1,
            "FP3_inert": {**fp3, "pass_registered": fp3_reg, "pass_amendment1_T_LG": fp3_ok,
                          "C_coupling_path": {d: fp3[d]["C"]["dS28"] for d in DESIGNS}},
            "registered_verdict": "FLOOR PASS" if (base_ok and fp3_reg) else "FLOOR FAIL: NOT READ",
            "pass": ok, "verdict": ("FLOOR PASS (AMENDMENT 1: FP3 at T and LG; C's inert move is the growth-coupling path)"
                                    if ok else "FLOOR FAIL: NOT READ")}


def expr_label(name, c, fp1):
    seen = {(d, lv) for d in DESIGNS for lv in LEVELS if fp1[d][lv]["sees"]}
    pres = [(d, lv) for d in DESIGNS for lv in LEVELS if (d, lv) in seen and c[d][lv]["state"] == "PRESENT"]
    on_c = [d for d, lv in pres if lv == "C"]
    if on_c:
        d = on_c[0]
        x = c[d]["C"]
        return ("EXPRESSIBLE ON THE CHECK", f"ROW 189 {name}: EXPRESSIBLE ON THE CHECK ({', '.join(on_c)}): dS28 "
                f"{x['dS28']['mean']:+.4f} (SE {x['dS28']['se']:.4f}), dI {x['dI']['mean']:+.4f} (SE {x['dI']['se']:.4f})")
    if pres:
        cs = "; ".join(f"{d} {c[d]['C']['state'] if (d, 'C') in seen else 'BLIND'}" for d in DESIGNS)
        where = ", ".join(f"{lv} on {d}" for d, lv in pres)
        return ("EXPRESSIBLE ON THE TRACE", f"ROW 189 {name}: EXPRESSIBLE ON THE TRACE ({where}); THE CHECK DOES NOT CARRY "
                f"IT (C: {cs})")
    states = "; ".join(f"{lv}/{d} {c[d][lv]['state'] if (d, lv) in seen else 'BLIND'}" for d in DESIGNS for lv in LEVELS)
    return ("NOT EXPRESSIBLE", f"ROW 189 {name}: NOT EXPRESSIBLE AT ANY LEVEL READ ({states})")


def levels(L):
    return {f: cell(L, f, "NOL") for f in FORMS + ["REL"]}


def expressible(L, fl):
    return {f: expr_label(f, c, fl["FP1_plant"]) for f, c in levels(L).items() if f != "REL"}


def step4_forms(ex):
    return [f for f in ("F2", "F3", "F3C") + tuple(F2_POINTS[1:]) if ex[f][0] != "NOT EXPRESSIBLE"]


def go(hours=None):
    deadline = time.time() + 3600 * float(hours) if hours else None
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    if not _run(L, floor_jobs(L), deadline):
        return print("chunk ended (floor); run go again")
    f = floor_report(L)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1, default=float) + "\n")
    print(f["verdict"], flush=True)
    if not f["pass"]:
        return
    if not _run(L, [j for sp in FORMS for j in J(L, "x", sp, SEEDS)], deadline):
        return print("chunk ended (levels); run go again")
    ex = expressible(L, f)
    which = step4_forms(ex)
    print("step 4 for", which, flush=True)
    if not which:
        return print("no form expressible: step 4 not run")
    jobs = J(L, "tgt", "base", [0], "head") + J(L, "tgt", "base", [0]) + J(L, "tgt", "TREL", TGT_SEEDS)
    ka_forms = [w for w in which if w in ("F2", "F3", "F3C")]
    if ka_forms:
        jobs += J(L, "ka", "REL", SEEDS)
    for w in which:
        jobs += J(L, "tgt", "T" + w, TGT_SEEDS)
        if w in ka_forms:
            jobs += J(L, "ka", w, SEEDS)
    print("reads done" if _run(L, jobs, deadline) else "chunk ended (step 4); run go again", flush=True)


def report():
    import row72_73_switches as R72
    L = lab()
    f = floor_report(L)
    rep = {"what": "row 189 (diag/row189_g9_levels.py): the level that carries G9 F2's and F3's spacing signatures, the "
                   "expressibility floor on it, F2's Table 1 dials, and (for an expressible form) its moves on the release "
                   "base; development evidence on spent seeds and targets",
           "clone_commit": L.meta["commit"], "quit_curve": 0, "delta": DELTA, "floor": f}
    OUT.mkdir(parents=True, exist_ok=True)
    if not f["pass"]:
        (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
        return print(f["verdict"])
    lv = levels(L)
    rep["levels"] = lv
    ex = {k: expr_label(k, c, f["FP1_plant"]) for k, c in lv.items() if k != "REL"}
    rep["expressibility"] = {k: v[1] for k, v in ex.items()}
    if ex["F3"][0] == "NOT EXPRESSIBLE" and ex["F3C"][0] != "NOT EXPRESSIBLE":
        rep["expressibility"]["F3"] += " => NOT YET EXPRESSIBLE (form input: R); F3C is the expressible variant"
    dec = {}
    for d in DESIGNS:
        for lvl in LEVELS:
            dec[f"R (F3C - F3) {lvl}/{d} dS28"] = lv["F3C"][d][lvl]["dS28"]["mean"] - lv["F3"][d][lvl]["dS28"]["mean"]
    for fm in ("F2", "F3", "F3C", "REL"):
        for lvl in LEVELS:
            dec[f"D (B2RT - B2) {fm} {lvl} dS28"] = lv[fm]["B2RT"][lvl]["dS28"]["mean"] - lv[fm]["B2"][lvl]["dS28"]["mean"]
    dec["L plant C/T and LG/T"] = {d: {x: f["FP1_plant"][d][x].get("ratio_to_T") for x in ("C", "LG")} for d in DESIGNS}
    rep["decomposition"] = dec
    rep["f2_dial_line"] = {p: {"constants": WORLDS[p], "source": TABLE1.get(p, (None, None, "EV_S dial (judgement)"))[2],
                               "label": ex[p][1],
                               "cells": {d: {x: {"dS28": lv[p][d][x]["dS28"]["mean"], "se": lv[p][d][x]["dS28"]["se"],
                                                 "state": lv[p][d][x]["state"]} for x in LEVELS} for d in DESIGNS}}
                           for p in F2_POINTS}
    which = step4_forms(ex)
    st = {}
    if which:
        nt = {r: _recs(L, "tgt", "base", [0], "head")[0]["digest"] == _recs(L, "tgt", "base", [0])[0]["digest"]
              for r in ("tgt",)}
        n1t = {s: _recs(L, "tgt", "TREL", [s])[0]["digest"] == json.loads((ROW219_TR / f"seed{s}.json").read_text())["digest"]
               for s in TGT_SEEDS}
        rep["step4_floor"] = {"N0_targets": nt["tgt"], "N1_TREL_vs_row219": n1t}
        if any(w in ("F2", "F3", "F3C") for w in which):
            rep["step4_floor"]["N1_KA_REL_vs_row72"] = {
                s: _recs(L, "ka", "REL", [s])[0]["digest"] == json.loads((ROW72 / "ka-n400" / "edit" / "REL" /
                                                                            f"seed{s}.json").read_text())["digest"]
                for s in SEEDS}
        s4ok = rep["step4_floor"]["N0_targets"] and all(n1t.values()) and all(
            rep["step4_floor"].get("N1_KA_REL_vs_row72", {0: True}).values())
        rep["step4_floor"]["pass"] = s4ok
        for w in which:
            tg = R72.tgt_read(L, w)
            kb = R72.ka_beside(L, w, "B2") if w in ("F2", "F3", "F3C") else {}
            v, leans = R72.verdict(tg, kb)
            if not v.startswith("TESTED: DISFAVOURED"):
                v = ("TESTED: NOT DISFAVOURED: leans to the form on " + (", ".join(leans["toward"]) or "none") +
                     "; to the base on " + (", ".join(leans["away_2_3se"]) or "none"))
            st[w] = {"verdict": v if s4ok else "FLOOR FAIL: NOT READ", "targets": tg, "KA_beside": kb,
                     "P13_summer_loss": tg["rows"].get("P13_summer_loss")}
    rep["step4"] = st
    g105 = json.loads((HERE / "out" / "g9-states-105" / "report.json").read_text())
    rep["out_g9_records_beside"] = {fm: g105["states"][fm]["records_moves"] for fm in ("F2", "F3")}
    states = {}
    for fm in ("F2", "F3"):
        if fm == "F3" and ex["F3"][0] == "NOT EXPRESSIBLE":
            states["F3"] = ("OPEN: NOT YET EXPRESSIBLE (form input: R); F3C: " + st["F3C"]["verdict"]) if "F3C" in st \
                else "OPEN: NOT YET EXPRESSIBLE (" + ex["F3"][1] + "; F3C: " + ex["F3C"][1] + ")"
            continue
        if fm == "F2":
            pts = [p for p in ["F2"] + list(TABLE1) if p in st]
            if not pts:
                states["F2"] = "OPEN: NOT YET EXPRESSIBLE (" + ex["F2"][1] + ")"
                continue
            dis = [p for p in pts if st[p]["verdict"].startswith("TESTED: DISFAVOURED")]
            nd = [p for p in pts if p not in dis]
            if not nd and "F2" in dis:
                states["F2"] = "TESTED: DISFAVOURED ACROSS TABLE 1 (" + ", ".join(dis) + ")"
            elif dis:
                states["F2"] = f"TESTED: DISFAVOURED AT {', '.join(dis)}; NOT DISFAVOURED AT {', '.join(nd)}"
            else:
                states["F2"] = "TESTED: NOT DISFAVOURED AT " + ", ".join(nd)
            continue
        states[fm] = st[fm]["verdict"] if fm in st else "OPEN: NOT YET EXPRESSIBLE (" + ex[fm][1] + ")"
    if "F3C" in st:
        states["F3C"] = st["F3C"]["verdict"]
    rep["states"] = states
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    print(json.dumps({"floor": f["verdict"], "expressibility": rep["expressibility"], "states": states}, indent=1))


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "go":
        return go(sys.argv[2] if len(sys.argv) > 2 else None)
    {"setup": setup, "report": report}.get(cmd, lambda: (_ for _ in ()).throw(SystemExit(__doc__)))()


if __name__ == "__main__":
    main()
