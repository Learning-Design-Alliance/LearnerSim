"""
Fix-queue row 12 (heavy batch 1, group H2): the measured quitting curve as a world.py patch behind a default-off flag,
built and read on a CLONE of the simulator. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS: nothing
here is a flight result, a registration or a calibration, and no constant is adopted. This docstring is the
pre-registration; it was committed alone, before any run. Pinned files (world.py, patterns.py, the simulator-statistic
files, flight2_*) are not edited: the patch is written against them on a clone_lab clone and exported for the main
session to apply after flight 2 (PLAYBOOK §12.3 stage 7; out/audit/advice-impact-ranking-2026-11-16.md, H2).

WHAT IS WRONG. world.py quit_chance (the after-failure stop of a day's or a session's practice) has no position term
and an error-run term Q_RUN = .5 per consecutive failure, without limit. The stopping-hazard study
(the stopping-hazard study, 12 Nov; README, out/candidate_quit_curve.json, out/posthoc.json) found, within
learner and holding the error run fixed, that a failure at attempts 9-96 of a sitting ends it more often than one at
attempts 1-6 (Mantel-Haenszel position odds ratios well above the rule's, withheld, in ASSISTments 2012-13 and
EdNet KT1; the rule predicts 1), and that a second consecutive failure raises the odds by about a fifth (OR 1.20; the
other corpus's interval withheld) and later ones add nothing (posthoc, k 3-7+); the rule gives e^.5 = 1.65
per step. The evaluator found design (a)'s spacing advice carried by quitting: E1 (spaced retrieval minus massed
practice, 30 days) is +.016 at HEAD and -.001 with quitting off (evaluator/out/a-spaced-retrieval.md, hole
dose-carried-by-quitting; evaluator/README.md).

THE CANDIDATE CURVE (form and constants fixed here; no constant is chosen by reading any readout of this script).
  logit q = [the rule's logit, every other term unchanged] with
    (P) position: + QC_GAMMA x log2(max(t, QC_T0) / QC_T0), t = the attempt's 1-based position in its sitting;
    (K) error run: Q_RUN x err_run is replaced by Q_RUN x min(err_run, 1) + QC_KSTEP x [err_run >= 2]: the rule's own
        step at the first failure (so the level at k = 1, is the rule's), one measured
        step from the second, flat after. A failure with err_run 0 (a gamed or composite attempt, whose run attribute()
        does not advance) keeps the rule's 0. (evaluator/STOPPING-CURVE.md's sketch, `- Q_RUN k + Q_RUN`, would add
        Q_RUN to such failures; that is corrected here.)
  QUIT_CURVE = 0: off, the rule as at HEAD (bit-identical). 1: (P) only. 2: (P) and (K), the candidate.
  Constants, each DATASET-DERIVED from an unpublished study on spent public logs (labelled so in world.py beside them):
    QC_GAMMA = .433: ASSISTments 2012-13 floor-calibrated gamma (candidate_quit_curve.json corpora.assist2012.gamma_cal
                     .43277 [.41724, .44962], after the floor's attenuation correction). The simulator applies the hazard directly, with no sitting frailty, so the calibrated value is
                     the one on its scale.
    QC_KSTEP = .181: log of ASSISTments' or_k2_vs_k1 1.19861 (candidate_quit_curve.json).
    QC_T0 = 6:       the study's reference positions 1-6 (its form log OR(t) = gamma log2(max(t, 6) / 6)).
    EdNet bound (sensitivity spec QC2E only, never a default): QC_GAMMA .188 (gamma_cal .18821), QC_KSTEP .137
                     (log 1.14668).
  ASSISTments is used because it is closer in age (grades 6-8; the simulator's learners are 8-11; neither corpus is).
  Licences (data/data-sources.json `licence`, read 17 Nov): assist2012, WPI ASSISTments terms (no redistribution,
  non-commercial research use); ednet-kt1, CC BY-NC 4.0 (no model training is a project rule). Only aggregate odds
  ratios from the study's out/ files enter here; no corpus is read by this script. Product rule: these values may be
  used in the simulator as research only; a product default needs the study published first (stopping-hazard README
  "Limits"; out/release/disclosures-draft.md section 1, which already lists the EdNet bound; if the patch is adopted the
  ASSISTments values join section 2's dataset-derived list).
  Where t comes from: school_day's slot (+1) for the curriculum's daily practice (each domain's practice is one
  sitting); the evaluator's session slot gslot (+1) for a design session (evaluate.practice; STOPPING-CURVE.md's
  choice; in a mastery design a learner who is done still advances the slot, so t is closer to elapsed session time
  there). quit_chance(w, idx, d, slot=None): slot None (any other caller, the H1 design fix's restudy quit included)
  applies no position term. Both call sites pass slot only when QUIT_CURVE is on, so callers that wrap quit_chance
  with the old three-argument signature (stopping_hazard.py, traces/attribution_rig.py) are untouched when it is off.

THE PATCH (EDITS below; exported as diag/h2_quit_curve.patch, world.py and evaluator/evaluate.py, applying to HEAD
alone). The clone: lab/clone_lab.py, frozen at HEAD; scratch shared/paths scratch_root()/
quit-curve. One worker at nice 10, one BLAS thread. Seeds spent only. Every per-seed record kept (clone_lab KEEP) in
diag/out/quit-curve/records/.

SPECS. base (flags off); QC1 {QUIT_CURVE 1}; QC2 {QUIT_CURVE 2} (the candidate); QC2E {QUIT_CURVE 2, QC_GAMMA .188,
QC_KSTEP .137} (EdNet bound).

FLOOR (nothing below it is read unless every part passes; otherwise "FLOOR FAIL: NOT READ"):
  F0  Flags off: edit/ reproduces head/ bit for bit (clone_lab digest) on the 33 targets, the known-answer battery
      (Readout.ka), the evaluator comparisons (EVALS below) and the stopping log (STOPLOG below), seed 0.
  F1  The simulated log reproduces the measured odds ratios. STOPLOG: per seed (0-3), N 1500, the world run by
      school_day to day 46, then 20 practice sittings, one per school day (school_day between them), each 24 slots of
      cued maths practice on the component being taught, through attempt() with the evaluator's effort (effort() at the
      sitting's start minus .05 a slot), stopped by quit_chance as evaluate.practice applies it. Each failure is
      recorded with its position t, its error run after the attempt and whether the sitting stopped there. The
      study's estimator, unchanged: the within-learner Mantel-Haenszel OR of stopping per failure, late (t 9-24; the
      sitting is 24 long) against early (t 1-6), strata learner x error-run bucket (1, 2, 3+; err_run 0 excluded), with
      the Robins-Breslow-Greenland SE; and the error-run step, the MH OR of stopping per failure at k = 2 against
      k = 1, strata learner x position bucket (1-6, 7-8, 9-12, 13-16, 17-24). Strata pool over seeds. Pass:
        (a) position under QC2 in the registered band: the measured range widened below to the lowest reading the
            study reports at any gap and above to the reading an instrument with no sitting frailty would give at
            ASSISTments' calibrated gamma (a simulated log has no sitting frailty to attenuate it);
        (b) position under base in [0.90, 1.20] (the rule has no position term);
        (c) the error-run step under QC2 in [1.05, 1.40] (measured 1.20)
            and under base in [1.40, 2.00] (the rule's e^.5 = 1.65, with the ability-attribution term beside it);
        (d) the plant is visible: |log OR(QC2 position) - log OR(base position)| >= 3 x the larger of their SEs
            (clone_lab.plant_visible, k 3), else "PLANT TOO SMALL: NOT READ".
      QC1 is read on the same log as a side reading (its position OR should match QC2's within the bands; its step
      should match base's).

READOUTS (only after the floor passes; every number reported with its paired seed SE, sign at k = 3 SE, the
clone_lab.paired_sign rule for several comparisons judged at once):
  EVALS  the run-4 step-6 comparisons E1-E13 (emulator/emulator.py EVAL_KEYS, copied below; E1 spaced retrieval -
         massed practice at 30 days, E2 the same with quitting off (levers.yaml no_quitting: Q0 -50, which the curve
         cannot overcome: its largest position term at t 24 is .87), E3 massed restudy - massed practice, E4 and E5 the
         two arms' completion, E6/E7 worked examples, E8/E9 leaderboard, E10 game-based mastery - one-session drill,
         E11-E13 single pack) computed as emulator.job_eva computes them (each design's own N, the hints workaround),
         on head/ base and edit/ QC1, QC2, QC2E, seeds 0-7 (paired by seed). Quitting's share of E1 is Q = E1 - E2,
         per seed.
  TGT    the 33 C2 targets (Readout.targets, N 1500, seeds 0-3): clone_lab.target_side_effects, QC2 and QC1 against
         head base, each preceded by side_effects_preflight (printed and saved).
  KA     the known-answer battery (Readout.ka, N 400, known_answers.SEEDS 0-5): clone_lab.ka_side_effects, QC2 against
         head base (preflight saved).
Expectation, written so the reading can be checked against it and NOT a verdict: the position term costs a long
sitting more than a short one, so massed practice (one 24-slot session) should lose more practice than spaced
retrieval (shorter sessions), raising E1 under QC1; the flattened step lets error streaks continue, which raises
completion most for low-accuracy learners in both arms; under QC2 the two partly cancel (STOPPING-CURVE.md: completion
of a 24-slot sitting at 65% accuracy .57 under the rule, .51-.60 under both terms), so E1's direction under QC2 is not
predicted.

VERDICTS (fixed here; PLAYBOOK §12.0: every verdict settles with its evidence or names its next action and fix-queue
row; none is a sink):
  Floor: "FLOOR PASS" (next: the readouts); "FLOOR FAIL: NOT READ" (next: the failing part is a defect in the patch or
    in the log's design; fix it as an amendment, dated, and rerun; row 12 stays OPEN with the failure named);
    "PLANT TOO SMALL: NOT READ" (next: lengthen the sittings to 48 slots and widen to seeds 0-7, as an amendment).
  E1 under the candidate (QC2, paired_sign over seeds, k 3):
    "E1 SPACED AHEAD UNDER THE MEASURED CURVE" (E1 > 0), "E1 MASSED AHEAD UNDER THE MEASURED CURVE" (E1 < 0),
    "E1 NOT SEPARATED FROM ZERO UNDER THE MEASURED CURVE" (|E1| <= 3 SE). Next action in every case: the main session
    re-reads E1 on HEAD + H1 + this patch (H2 is read on top of H1) and the release states E1 with the curve it rests on.
  E1's move (QC2 - base, paired): "E1 RISES UNDER THE CURVE" / "E1 FALLS UNDER THE CURVE" / "E1 NO CLEAR MOVE (3 SE)",
    with size and SE; the same for QC1 and QC2E beside it.
  Quitting's share (Q = E1 - E2 under QC2): "E1 STILL CARRIED BY QUITTING" (Q > 0 at 3 SE; next: the disclosure beside
    E1 stays, and the advice is reported as practice lost to quitting, not spacing; fix-queue row for the evaluator
    sweep of session length (row 115) carries it), "QUITTING WORKS AGAINST SPACING UNDER THE CURVE" (Q < 0; next: the
    same disclosure with the sign reversed), "QUITTING'S SHARE OF E1 NOT SEPARATED FROM ZERO" (next: SETTLED FOR
    ADVICE only if E1 and E2 agree in sign at 3 SE; otherwise OPEN: NEEDS A DESIGN, a longer-horizon or larger-N
    reading of E1, queued as a fix-queue row).
  Bound: "E1 SIGN DEPENDS ON THE CURVE'S SIZE" if QC2 and QC2E give opposite signs, both at 3 SE (next: OPEN: NEEDS A
    TARGET: an age-matched stopping curve, ages 8-11, data-expert; carried as a dial with the two corpora as its
    range); otherwise "E1 SIGN STABLE ACROSS THE TWO CORPORA'S CURVES" (or "NOT SEPARATED" where neither is at 3 SE).
  Every other comparison E2-E13: its paired change under QC2 with SE, listed as "MOVES AT 3 SE" or not; a comparison
    whose sign flips at 3 SE is named (next: re-read on HEAD + H1 + this patch in the main session).
  Targets: "TARGETS: NONE MOVED BEYOND ONE SEED SD" or "TARGETS: <n> MOVED (<k> TOWARD, <m> AWAY FROM BAND)" (next for
    any AWAY: re-tune the named key in the main session's H2 re-validation, as H1's P13_summer_loss); keys the
    preflight lists outside the 33 are named for the main session to read (row 30's LE_d lesson).
  Known answers: per contrast the paired change and |z| move (clone_lab.ka_compare); "KA: <list> TOWARD / AWAY / NO
    CLEAR MOVE"; a contrast moving AWAY is named for the H1+H2 re-read (next action, not a gate here).
  Patch: "PATCH READY FOR MAIN SESSION" if the floor passes and the exported patch applies to HEAD alone (git apply
    --check on the frozen commit and on the repository HEAD); else "PATCH NOT READY: <reason>" with its next action.
Uncarried pieces of the study, each a finding about the model to queue as a fix-queue row, not a reason to stop: the
simulator stops only after a failure, while the study found after-correct stopping rises with length by a similar factor
(s3, withheld); elapsed time (s4) is not a world quantity; the level at t 1-6 is somewhat high against
ASSISTments; the curve is not age-matched.

AMENDMENT 1 (17 Nov 2026, written after F1's first readings and before any readout: no E, target or known-answer
number has been run or read). The registered floor failed on F1(b) alone ("FLOOR FAIL: NOT READ", out/quit-curve/
floor.json, kept): the rule's own log reads a position OR of 0.767 [0.748, 0.787] (bins 7-8 .73, 9-12 .77, 13-16 .79,
17-24 .80), below the band [0.90, 1.20]. F0 passed (all four readouts bit-identical) and (a), (c) and (d) passed: QC2
reads 1.848 [1.804, 1.894], the step reads 1.740 under base and 1.232 under QC2, and QC1 reads 1.284 (bins .88, 1.04,
1.30, 1.64). HYPOTHESIS for (b), stated before testing it: the band assumed the study's synthetic null, whose error runs
reset at each sitting. In the simulator, as in the real logs, a run carries across sittings, and a
sitting the rule stopped ended on a failure, so the next one can start mid-streak; with the rule's unbounded step
(e^.5 per failure) the 3+ bucket then holds longer runs, and higher hazards, at positions 1-6 than at 9-24, so a
bucketed stratum reads below 1 by composition, not because position lowers the hazard. Under QC2 runs beyond 2 do not
change the hazard, so the bias should vanish there, as (a) and (c) suggest. TEST: the same estimator with a finer
stratum, learner x exact error run (1, 2, ..., 7, and 8+ together), on new logs (same procedure, same seeds; readout
stoplog-n1500-kexact). AMENDED F1(b'): the base position OR under the exact-run strata in [0.90, 1.20]. Everything else
in the floor is unchanged and stays required; the exact-run readings for QC1 and QC2 are reported beside the registered
ones (not gating). If (b') fails, the floor stays FAILED and the next action is a diagnosis of the within-sitting
hazard heterogeneity (helplessness and ability attribution accumulate inside a sitting), as a second amendment.
Finding to carry whatever (b') shows: on the study's own instrument the HEAD rule's simulated log reads 0.77, against
the two corpora's position odds ratios, so the rule's shortfall on long sittings is larger on that scale than the study's
replay (O/E) suggested.

    python3 diag/quit_curve.py setup      # freeze the clone at HEAD, apply EDITS (flags off), bind the specs
    python3 diag/quit_curve.py floor      # F0, F1 -> diag/out/quit-curve/floor.json
    python3 diag/quit_curve.py evals      # EVALS -> records
    python3 diag/quit_curve.py targets    # TGT (preflight first) -> diag/out/quit-curve/targets-<spec>.json
    python3 diag/quit_curve.py ka         # KA (preflight first) -> diag/out/quit-curve/ka-QC2.json
    python3 diag/quit_curve.py report     # verdicts -> diag/out/quit-curve/report.json
    python3 diag/quit_curve.py patch      # diag/h2_quit_curve.patch, checked against the frozen commit and HEAD
"""
from __future__ import annotations

import json
import math
import os
import subprocess
import sys
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
WMREL = layout.MODEL_REL
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, paired_sign, plant_visible, WMREL as _W  # noqa: E402
import clone_lab as CL  # noqa: E402  (applied_on_head, main_base: the pre-applied route)
sys.path.remove(str(WM / "lab"))
assert _W == WMREL
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))
SCR = _paths.scratch_root() / "quit-curve"
OUT = HERE / "out" / "quit-curve"
KEEP = OUT / "records"
WORKERS = 1
PYPATH = [str(HERE), str(WM / "lab")]
EVAL_SEEDS = list(range(8))
LOG_SEEDS = [0, 1, 2, 3]
K = 3.0

# ------------------------------------------------------------------------------------------------ the patch
CONSTS_OLD = "Q0, Q_RUN, Q_AB, Q_PI, Q_MAP, Q_CLIM = -4.0, 0.5, 1.0, 0.5, 0.5, 0.5\n"
CONSTS_NEW = CONSTS_OLD + (
    "# Fix-queue row 12 (heavy batch H2): the measured quitting curve, behind QUIT_CURVE (0 off: the rule above, bit-identical;\n"
    "# 1: position term; 2: position term and the flattened error-run step). quit_chance's slot is the attempt's 0-based\n"
    "# position in its sitting; t = slot + 1. Odds x (max(t, QC_T0) / QC_T0) ** QC_GAMMA; Q_RUN x err_run becomes\n"
    "# Q_RUN x min(err_run, 1) + QC_KSTEP x [err_run >= 2]. DATASET-DERIVED, UNPUBLISHED (the stopping-hazard study,\n"
    "# 12 Nov 2026, out/candidate_quit_curve.json): ASSISTments 2012-13, within-learner Mantel-Haenszel; QC_GAMMA = the\n"
    "# floor-calibrated gamma .43277 [.41724, .44962]; QC_KSTEP = log of the k 2 vs 1 OR 1.19861. EdNet KT1 bound (never a\n"
    "# default): .188, .137. Research use in the simulator only: a product default needs the study published first.\n"
    "QUIT_CURVE, QC_GAMMA, QC_KSTEP, QC_T0 = 0, 0.433, 0.181, 6\n")
SCHOOL_OLD = "            stopped[failed[w.rng.random(len(failed)) < quit_chance(w, failed, d)]] = True\n"
SCHOOL_NEW = ("            stopped[failed[w.rng.random(len(failed)) < (quit_chance(w, failed, d, slot=slot) if QUIT_CURVE\n"
              "                                                        else quit_chance(w, failed, d))]] = True\n")
QUIT_OLD = ("def quit_chance(w: World, idx, d):\n"
            "    g = goals(w, idx, d)\n"
            "    logit = (Q0 + Q_RUN * w.err_run[idx, d] + Q_AB * (w.last_attr[idx] == 1) - Q_PI * w.pi[idx]\n")
QUIT_NEW = ("def quit_chance(w: World, idx, d, slot=None):\n"
            "    \"\"\"Chance that a learner stops this sitting's practice after a failure. slot: the attempt's 0-based position in\n"
            "    its sitting, read only under QUIT_CURVE (None: no position term).\"\"\"\n"
            "    g = goals(w, idx, d)\n"
            "    run = Q_RUN * w.err_run[idx, d]\n"
            "    if QUIT_CURVE >= 2:  # row 12: the rule's step at the first failure, one measured step from the second, then flat\n"
            "        k = w.err_run[idx, d]\n"
            "        run = Q_RUN * np.minimum(k, 1) + QC_KSTEP * (k >= 2)\n"
            "    logit = (Q0 + run + Q_AB * (w.last_attr[idx] == 1) - Q_PI * w.pi[idx]\n")
QUIT_TAIL_OLD = ("        else:\n"
                 "            logit = logit - V8E2_QUIT * w.value[idx, d] / w.value[:, d].std()\n"
                 "    return 1 / (1 + np.exp(-logit))\n")
QUIT_TAIL_NEW = ("        else:\n"
                 "            logit = logit - V8E2_QUIT * w.value[idx, d] / w.value[:, d].std()\n"
                 "    if QUIT_CURVE and slot is not None:  # row 12: position t = slot + 1, flat to QC_T0\n"
                 "        logit = logit + QC_GAMMA * np.log2(np.maximum(np.asarray(slot) + 1, QC_T0) / QC_T0)\n"
                 "    return 1 / (1 + np.exp(-logit))\n")
EVAL_OLD = "                q = failed[b.rng.random(len(failed)) < W.quit_chance(b, failed, W.MATHS)]\n"
EVAL_NEW = ("                q = failed[b.rng.random(len(failed)) < (\n"
            "                    W.quit_chance(b, failed, W.MATHS, slot=gslot[0] - 1) if getattr(W, \"QUIT_CURVE\", 0)\n"
            "                    else W.quit_chance(b, failed, W.MATHS))]  # row 12: the session slot is the sitting position\n")
EDITS = [("world.py", CONSTS_OLD, CONSTS_NEW), ("world.py", SCHOOL_OLD, SCHOOL_NEW), ("world.py", QUIT_OLD, QUIT_NEW),
         ("world.py", QUIT_TAIL_OLD, QUIT_TAIL_NEW), ("evaluator/evaluate.py", EVAL_OLD, EVAL_NEW)]
SPECS = {"QC1": {"set": {"QUIT_CURVE": 1}}, "QC2": {"set": {"QUIT_CURVE": 2}},
         "QC2E": {"set": {"QUIT_CURVE": 2, "QC_GAMMA": 0.188, "QC_KSTEP": 0.137}}}

# ------------------------------------------------------------------------------------------------ readouts
EVAL_KEYS = {  # emulator/emulator.py EVAL_KEYS (itself judgement_screen.EVAL_KEYS), copied
    "E1": ("a-spaced-retrieval", "base", "spaced_retrieval", "massed_practice", "delayed_30", "subset"),
    "E2": ("a-spaced-retrieval", "no_quitting", "spaced_retrieval", "massed_practice", "delayed_30", "subset"),
    "E3": ("a-spaced-retrieval", "base", "massed_restudy", "massed_practice", "delayed_30", "subset"),
    "E4": ("a-spaced-retrieval", "base", "massed_practice", None, "completion", "subset"),
    "E5": ("a-spaced-retrieval", "base", "spaced_retrieval", None, "completion", "subset"),
    "E6": ("b-worked-examples-fading", "base", "worked_then_faded", "problem_solving", "immediate", "subset"),
    "E7": ("b-worked-examples-fading", "base", "worked_then_faded", "problem_solving", "immediate", "t3"),
    "E8": ("c-third-grade-leaderboard", "base", "leaderboard", "no_leaderboard", "curriculum_attempts", "subset"),
    "E9": ("c-third-grade-leaderboard", "base", "leaderboard", "no_leaderboard", "immediate", "subset"),
    "E10": ("d-catalogue-adult-italian", "base", "game_based_mastery", "one_session_drill", "delayed_30", "subset"),
    "E11": ("e-single-pack-retrieval", "base", "pack", None, "immediate", "subset"),
    "E12": ("e-single-pack-retrieval", "base", "pack", None, "delayed_30", "subset"),
    "E13": ("e-single-pack-retrieval", "base", "pack", None, "completion", "subset"),
}
RUNS_NEEDED = sorted({(v[0], v[1]) for v in EVAL_KEYS.values()})
RD_EVALS = Readout.custom("quit_curve:evals_readout", {}, name="evals-e1-e13")
RD_LOG = Readout.custom("quit_curve:stoplog_readout", {"n": 1500, "start": 46, "sittings": 20, "slots": 24},
                        name="stoplog-n1500")
RD_LOGX = Readout.custom("quit_curve:stoplog_readout", {"n": 1500, "start": 46, "sittings": 20, "slots": 24,
                                                         "kstrata": "exact"}, name="stoplog-n1500-kexact")
RD_TGT = Readout.targets()


def _set_world(W, sets: dict, defaults: dict):
    for k, v in sets.items():
        assert hasattr(W, k), f"{k} is not a world constant"
        defaults.setdefault(k, getattr(W, k))
        setattr(W, k, type(getattr(W, k))(v))
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"


def evals_readout(root, spec, seed, params):
    """emulator.job_eva's procedure on the clone tree, with the spec's world constants set under every design's world
    (the design world's own settings win: no_quitting's Q0 -50)."""
    import numpy as np
    import clone_lab as CL
    import compile as C
    import evaluate as E
    import workarounds as WA
    import world as W
    CL._assert_tree(root)
    assert set(spec) <= {"set"}, spec
    levers = C.load_levers()
    defaults = {}

    def install(world_name, n, levers_, product_safe=False, seed_=None):
        ws = levers_["worlds"][world_name]
        assert not ws.get("coupling_switch") and not ws.get("switch") and not product_safe, world_name
        _set_world(W, {**spec.get("set", {}), **(ws.get("set") or {})}, defaults)
        W.N_LEARNERS = int(n)
        WA.install_hints_switch(W)
        return W

    E.install = install
    raw, summ = {}, {}
    for design, world_name in RUNS_NEEDED:
        plan = C.compile_design(C.load_spec(root / "evaluator" / "designs" / f"{design}.yaml"), levers)
        r = (E.run_facts if plan["engine"] == "facts" else E.run_component)(plan, world_name, seed, levers)
        raw[f"{design}|{world_name}"] = r
        res = {}
        for a, outs in r["arms"].items():
            practised = ~np.isnan(np.asarray(outs["practice_accuracy"], float)) if "practice_accuracy" in outs else True
            for o, vals in outs.items():
                for g, m in r["masks"].items():
                    m = np.asarray(m, bool)
                    if o in E.NOT_SIMULATED_WITHOUT_ATTEMPTS:
                        m = m & practised
                    res[f"{a}|{o}|{g}"] = E._mean(vals, m)
        summ[f"{design}|{world_name}"] = res
        for k, v in defaults.items():
            setattr(W, k, v)
    CL._assert_tree(root)
    ev = {}
    for j, (design, world_name, arm, ref, o, g) in EVAL_KEYS.items():
        s = summ[f"{design}|{world_name}"]
        x = s.get(f"{arm}|{o}|{g}", float("nan"))
        ev[j] = float(x - s.get(f"{ref}|{o}|{g}", float("nan"))) if ref else float(x)
    return {"stats": {"E": ev}, "digest": CL.digest(raw)}


def stoplog_readout(root, spec, seed, params):
    """F1's simulated stopping log: per-stratum 2x2 counts for the position OR and the error-run step (docstring F1)."""
    import numpy as np
    import clone_lab as CL
    import world as W
    CL._assert_tree(root)
    assert set(spec) <= {"set"}, spec
    _set_world(W, spec.get("set", {}), {})
    W.N_LEARNERS = n = int(params["n"])
    T = int(params["slots"])
    curve = bool(getattr(W, "QUIT_CURVE", 0))
    w = W.build(seed)
    while w.day < int(params["start"]):
        W.school_day(w)
    every = np.arange(n)
    rows = []  # (learner, t, k, stop) per failure
    attempts = completed = 0
    for _ in range(int(params["sittings"])):
        W.school_day(w)
        q = min(W.PER_DOMAIN - 1, w.day // W.DAYS_PER_COMP)
        k = W.comp(W.MATHS, q)
        tau = W.effort(w, every, W.MATHS)
        stopped = np.zeros(n, bool)
        for slot in range(T):
            idx = np.flatnonzero(~stopped)
            if not len(idx):
                break
            y = W.attempt(w, idx, W.MATHS, np.full(len(idx), k), np.full(len(idx), -1), tau=tau[idx] - 0.05 * slot,
                          cued=np.ones(len(idx), bool), log=False)
            attempts += len(idx)
            failed = idx[~y]
            if not len(failed):
                continue
            p = W.quit_chance(w, failed, W.MATHS, slot=slot) if curve else W.quit_chance(w, failed, W.MATHS)
            st = w.rng.random(len(failed)) < p
            stopped[failed[st]] = True
            rows.append(np.column_stack([failed, np.full(len(failed), slot + 1), w.err_run[failed, W.MATHS], st]))
        completed += int((~stopped).sum())
    CL._assert_tree(root)
    R = np.concatenate(rows).astype(np.int64)
    if params.get("kstrata") == "exact":  # Amendment 1: the exact-run strata only, as MH sums (records stay small)
        return {"stats": {"position_kexact": mh_sums(_tables(R, "position", kexact=True)),
                          "position_bucketed": mh_sums(_tables(R, "position"))}, "digest": CL.digest(R)}
    out = {"position": _tables(R, "position"), "kstep": _tables(R, "kstep"),
           "bins": {f"{lo}-{hi}": _tables(R, "position", (lo, hi)) for lo, hi in ((7, 8), (9, 12), (13, 16), (17, 24))},
           "failures": int(len(R)), "stops": int(R[:, 3].sum()), "attempts": int(attempts),
           "completion": completed / (n * int(params["sittings"]))}
    return {"stats": out, "digest": CL.digest(R)}


def _pos_bucket(t):
    import numpy as np
    return np.digitize(t, [7, 9, 13, 17])  # 1-6, 7-8, 9-12, 13-16, 17-24


def _tables(R, kind, late=(9, 24), kexact=False):
    """Per-stratum [a, b, c, d] (exposed stop, exposed no stop, unexposed stop, unexposed no stop) as lists; only
    strata with both exposure levels present are kept (the others carry no MH information)."""
    import numpy as np
    learner, t, k, st = R[:, 0], R[:, 1], R[:, 2], R[:, 3].astype(bool)
    if kind == "position":
        m = (k >= 1) & (((t >= late[0]) & (t <= late[1])) | (t <= 6))
        expo = t >= late[0]
        stratum = learner * 16 + np.minimum(k, 8) if kexact else learner * 4 + np.minimum(k, 3)
    else:
        m = (k == 1) | (k == 2)
        expo = k == 2
        stratum = learner * 8 + _pos_bucket(t)
    s, e, y = stratum[m], expo[m], st[m]
    u, inv = np.unique(s, return_inverse=True)
    cell = np.zeros((len(u), 4), np.int64)
    np.add.at(cell, (inv, np.where(e, np.where(y, 0, 1), np.where(y, 2, 3))), 1)
    keep = ((cell[:, 0] + cell[:, 1]) > 0) & ((cell[:, 2] + cell[:, 3]) > 0)
    return cell[keep].tolist()


def mh_sums(cells) -> dict:
    """The Mantel-Haenszel and Robins-Breslow-Greenland sums over strata: additive over disjoint strata (and seeds)."""
    import numpy as np
    c = np.asarray(cells, float).reshape(-1, 4)
    a, b, cc, d = c.T
    n = c.sum(1)
    R, S = a * d / n, b * cc / n
    P, Q = (a + d) / n, (b + cc) / n
    return {"R": float(R.sum()), "S": float(S.sum()), "PR": float((P * R).sum()), "PSQR": float((P * S + Q * R).sum()),
            "QS": float((Q * S).sum()), "strata": int(len(c)), "a": int(a.sum())}


def mh_from_sums(sums) -> dict:
    t = {k: sum(x[k] for x in sums) for k in sums[0]}
    sR, sS = t["R"], t["S"]
    var = t["PR"] / (2 * sR ** 2) + t["PSQR"] / (2 * sR * sS) + t["QS"] / (2 * sS ** 2)
    return {"or": float(sR / sS), "log_or": float(math.log(sR / sS)), "se_log": float(math.sqrt(var)),
            "ci95": [float(math.exp(math.log(sR / sS) - 1.96 * math.sqrt(var))),
                     float(math.exp(math.log(sR / sS) + 1.96 * math.sqrt(var)))], "strata": t["strata"],
            "stops_exposed": t["a"]}


def mh(cells) -> dict:
    """Mantel-Haenszel OR over pooled strata, with the Robins-Breslow-Greenland SE of its log."""
    import numpy as np
    c = np.asarray(cells, float).reshape(-1, 4)
    a, b, cc, d = c.T
    n = c.sum(1)
    R, S = a * d / n, b * cc / n
    P, Q = (a + d) / n, (b + cc) / n
    sR, sS = R.sum(), S.sum()
    var = (P * R).sum() / (2 * sR ** 2) + (P * S + Q * R).sum() / (2 * sR * sS) + (Q * S).sum() / (2 * sS ** 2)
    return {"or": float(sR / sS), "log_or": float(math.log(sR / sS)), "se_log": float(math.sqrt(var)),
            "ci95": [float(math.exp(math.log(sR / sS) - 1.96 * math.sqrt(var))),
                     float(math.exp(math.log(sR / sS) + 1.96 * math.sqrt(var)))], "strata": int(len(c)),
            "stops_exposed": int(a.sum())}


# ------------------------------------------------------------------------------------------------ driver
def lab():
    return Lab(SCR / "lab", keep=KEEP)


def setup():
    # 18 Nov 2026 (post-flight-2 port): on a tree where these edits are already applied and committed, the
    # clone's head/ is main (clone_lab.main_base) and edit/ is HEAD, unedited; the floor then reads port = main.
    L = lab()
    if CL.applied_on_head("QUIT_CURVE, QC_GAMMA"):
        sha = L.freeze_applied()
    else:
        sha = L.freeze()
        L.apply_edits(EDITS, label="row 12 quit curve (QUIT_CURVE 0)")
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _null(L, rd):
    L.run([L.job(rd, t, "base", 0, pythonpath=PYPATH) for t in ("head", "edit")], workers=WORKERS)
    h, e = (L.load(rd, t, "base", [0]) for t in ("head", "edit"))
    assert h and e, f"null-check jobs failed: {rd.name}"
    return {"head": h[0]["digest"], "edit": e[0]["digest"], "identical": h[0]["digest"] == e[0]["digest"]}


def _log_read(L, tree, spec):
    recs = L.load(RD_LOG, tree, spec, LOG_SEEDS, strict=True)
    assert len(recs) == len(LOG_SEEDS), f"stoplog missing for {tree}/{spec}"
    pool = lambda key: [c for r in recs for c in r["stats"][key]]  # noqa: E731
    return {"position": mh(pool("position")), "kstep": mh(pool("kstep")),
            "bins": {b: mh([c for r in recs for c in r["stats"]["bins"][b]]) for b in recs[0]["stats"]["bins"]},
            "completion": [r["stats"]["completion"] for r in recs], "failures": sum(r["stats"]["failures"] for r in recs),
            "stops": sum(r["stats"]["stops"] for r in recs)}


def floor_amend1():
    """Amendment 1: F1(b') on the exact-run strata; F0 and F1(a), (c), (d) as registered (floor.json, unchanged)."""
    L = lab()
    f = json.loads((OUT / "floor.json").read_text())
    L.run([L.job(RD_LOGX, t, s, sd, pythonpath=PYPATH) for t, s in (("head", "base"), ("edit", "QC1"), ("edit", "QC2"))
           for sd in LOG_SEEDS], workers=WORKERS)
    rx = {}
    for t, s in (("head", "base"), ("edit", "QC1"), ("edit", "QC2")):
        recs = L.load(RD_LOGX, t, s, LOG_SEEDS, strict=True)
        assert len(recs) == len(LOG_SEEDS)
        rx[s] = {"position_kexact": mh_from_sums([r["stats"]["position_kexact"] for r in recs]),
                 "position_bucketed": mh_from_sums([r["stats"]["position_bucketed"] for r in recs]),
                 "same_log_as_registered": [r["digest"] for r in recs] == [r["digest"] for r in
                                                                       L.load(RD_LOG, t, s, LOG_SEEDS, strict=True)]}
    b_ok = 0.90 <= rx["base"]["position_kexact"]["or"] <= 1.20
    others = {k: v for k, v in f["F1"]["checks"].items() if k != "b_position_base"}
    ok = f["F0_pass"] and f["F1"]["visible"] and all(others.values()) and b_ok
    out = {"amendment": 1, "registered_verdict": f["verdict"], "b_prime_base_kexact_in_band": b_ok,
           "checks_kept": others, "readings_kexact": rx,
           "verdict": "FLOOR PASS" if ok else "FLOOR FAIL: NOT READ",
           "label": "development evidence on spent seeds"}
    (OUT / "floor-amend1.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({"b_prime": b_ok, "verdict": out["verdict"],
                      "kexact": {k: v["position_kexact"]["or"] for k, v in rx.items()},
                      "same_log": {k: v["same_log_as_registered"] for k, v in rx.items()}}, indent=1))


def floor():
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    rds = [RD_TGT, RD_EVALS, RD_LOG, Readout.ka()]
    out = {"F0": {rd.name: _null(L, rd) for rd in rds}}
    L.run([L.job(RD_LOG, t, s, sd, pythonpath=PYPATH) for t, s in (("head", "base"), ("edit", "QC1"), ("edit", "QC2"))
           for sd in LOG_SEEDS], workers=WORKERS)
    rd = {s: _log_read(L, t, s) for t, s in (("head", "base"), ("edit", "QC1"), ("edit", "QC2"))}
    b, c = rd["base"], rd["QC2"]
    chk = {"a_position_QC2": 1.37 <= c["position"]["or"] <= 2.37,
           "b_position_base": 0.90 <= b["position"]["or"] <= 1.20,
           "c_kstep_QC2": 1.05 <= c["kstep"]["or"] <= 1.40,
           "c_kstep_base": 1.40 <= b["kstep"]["or"] <= 2.00}
    eff = c["position"]["log_or"] - b["position"]["log_or"]
    res = max(c["position"]["se_log"], b["position"]["se_log"])
    visible = plant_visible(eff, res, k=K)
    f0 = all(v["identical"] for v in out["F0"].values())
    verdict = ("PLANT TOO SMALL: NOT READ" if not visible else
               "FLOOR PASS" if (f0 and all(chk.values())) else "FLOOR FAIL: NOT READ")
    out.update({"F1": {"readings": rd, "checks": chk, "plant_effect_log_or": eff, "resolution": res,
                       "visible": visible}, "F0_pass": f0, "verdict": verdict,
                "label": "development evidence on spent seeds"})
    (OUT / "floor.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({"F0": out["F0"], "checks": chk, "verdict": verdict,
                      "position": {k: v["position"]["or"] for k, v in rd.items()},
                      "kstep": {k: v["kstep"]["or"] for k, v in rd.items()}}, indent=1))


def _floor_ok():
    p = OUT / "floor-amend1.json"
    f = json.loads((p if p.exists() else OUT / "floor.json").read_text())
    if f["verdict"] != "FLOOR PASS":
        raise SystemExit(f"{f['verdict']}: readouts are not read")


def evals():
    _floor_ok()
    L = lab()
    jobs = [L.job(RD_EVALS, "head", "base", s, pythonpath=PYPATH) for s in EVAL_SEEDS]
    jobs += [L.job(RD_EVALS, "edit", sp, s, pythonpath=PYPATH) for sp in ("QC2", "QC1", "QC2E") for s in EVAL_SEEDS]
    print(L.run(jobs, workers=WORKERS))


def targets(specs=("QC2", "QC1")):
    _floor_ok()
    L = lab()
    for sp in specs:
        rep = L.target_side_effects(sp, workers=WORKERS)
        (OUT / f"targets-{sp}.json").write_text(json.dumps(rep, indent=1, default=str) + "\n")
        print(sp, rep["moved_beyond_seed_sd"], "away:", rep["moved_away_from_band"])


def ka(spec="QC2"):
    _floor_ok()
    L = lab()
    rep = L.ka_side_effects(spec, workers=WORKERS)
    (OUT / f"ka-{spec}.json").write_text(json.dumps(rep, indent=1, default=str) + "\n")
    print(json.dumps({k: v for k, v in rep.items() if k != "preflight"}, indent=1, default=str)[:4000])


def _E(L, tree, spec):
    recs = L.load(RD_EVALS, tree, spec, EVAL_SEEDS, strict=True)
    assert len(recs) == len(EVAL_SEEDS), f"evals missing: {tree}/{spec} {len(recs)}"
    return {r["seed"]: r["stats"]["E"] for r in recs}


def _sgn(v):
    return paired_sign([x for x in v if x == x], k=K)


def report():
    import numpy as np
    _floor_ok()
    L = lab()
    base = _E(L, "head", "base")
    E_ = {sp: _E(L, "edit", sp) for sp in ("QC1", "QC2", "QC2E")}
    seeds = EVAL_SEEDS
    col = lambda d, j: [d[s][j] for s in seeds]  # noqa: E731
    comps = {}
    for j in EVAL_KEYS:
        row = {"base": _sgn(col(base, j))}
        for sp, d in E_.items():
            row[sp] = _sgn(col(d, j))
            row[f"{sp}-base"] = _sgn(list(np.subtract(col(d, j), col(base, j))))
        comps[j] = row
    Qs = {sp: _sgn(list(np.subtract(col(d, "E1"), col(d, "E2")))) for sp, d in {"base": base, **E_}.items()}
    v = {}
    s = comps["E1"]["QC2"]["sign"]
    v["E1_under_candidate"] = {"+": "E1 SPACED AHEAD UNDER THE MEASURED CURVE", "-": "E1 MASSED AHEAD UNDER THE MEASURED CURVE",
                               "0": "E1 NOT SEPARATED FROM ZERO UNDER THE MEASURED CURVE"}[s]
    mv = lambda sp: {"+": "E1 RISES UNDER THE CURVE", "-": "E1 FALLS UNDER THE CURVE", "0": "E1 NO CLEAR MOVE (3 SE)"}[comps["E1"][f"{sp}-base"]["sign"]]  # noqa: E731
    v["E1_move"] = {sp: mv(sp) for sp in E_}
    q = Qs["QC2"]["sign"]
    if q == "+":
        v["quitting_share"] = "E1 STILL CARRIED BY QUITTING"
    elif q == "-":
        v["quitting_share"] = "QUITTING WORKS AGAINST SPACING UNDER THE CURVE"
    else:
        agree = comps["E1"]["QC2"]["sign"] == comps["E2"]["QC2"]["sign"] != "0"
        v["quitting_share"] = "QUITTING'S SHARE OF E1 NOT SEPARATED FROM ZERO" + (
            " (E1 and E2 agree in sign: SETTLED FOR ADVICE)" if agree else " (OPEN: NEEDS A DESIGN)")
    s2, sE = comps["E1"]["QC2"]["sign"], comps["E1"]["QC2E"]["sign"]
    v["bound"] = ("E1 SIGN DEPENDS ON THE CURVE'S SIZE" if {s2, sE} == {"+", "-"} else
                  "E1 SIGN STABLE ACROSS THE TWO CORPORA'S CURVES" if s2 == sE != "0" else
                  "E1 SIGN NOT SEPARATED UNDER AT LEAST ONE CORPUS'S CURVE")
    v["moves_at_3se"] = [j for j in EVAL_KEYS if comps[j]["QC2-base"]["sign"] != "0"]
    v["sign_flips_at_3se"] = [j for j in EVAL_KEYS if {comps[j]["base"]["sign"], comps[j]["QC2"]["sign"]} == {"+", "-"}]
    tg = {}
    for sp in ("QC2", "QC1"):
        p = OUT / f"targets-{sp}.json"
        if p.exists():
            t = json.loads(p.read_text())
            mvd = t["moved_beyond_seed_sd"]
            tow = sum(1 for x in mvd if "toward" in x)
            awy = len(t["moved_away_from_band"])
            tg[sp] = {"verdict": ("TARGETS: NONE MOVED BEYOND ONE SEED SD" if not mvd else
                                  f"TARGETS: {len(mvd)} MOVED ({tow} TOWARD, {awy} AWAY FROM BAND)"),
                      "moved": mvd, "away": t["moved_away_from_band"], "identical_keys": t["identical_keys"],
                      "n_keys": t["n_keys"],
                      "preflight_outside_33": t.get("preflight", {}).get("summary") if isinstance(t.get("preflight"), dict) else None}
    kp = OUT / "ka-QC2.json"
    kav = json.loads(kp.read_text()) if kp.exists() else None
    rep = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS AND SPENT TARGETS", "commit": L.meta["commit"],
           "floor": json.loads((OUT / "floor.json").read_text())["verdict"],
           "floor_amend1": json.loads((OUT / "floor-amend1.json").read_text())["verdict"]
           if (OUT / "floor-amend1.json").exists() else None, "seeds": seeds, "k": K,
           "verdicts": v, "comparisons": comps, "quitting_share_E1_minus_E2": Qs, "targets": tg,
           "ka": {k: kav[k] for k in kav if k != "preflight"} if kav else None}
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=str) + "\n")
    print(json.dumps({"verdicts": v, "E1": comps["E1"], "E2": comps["E2"], "Q": Qs, "targets": {k: x["verdict"] for k, x in tg.items()}},
                     indent=1))


def patch():
    """Export: diag/h2_quit_curve.patch (world.py), diag/h2_quit_curve_evaluator.patch (evaluate.py at HEAD) and
    diag/h2_quit_curve_evaluator_after_h1.patch (the same one-line change on evaluate.py after H1's known_answers_fix and
    g9_f1_design_fix patches, whose context the HEAD hunk does not match). Each is checked where it is meant to apply."""
    import tempfile
    L = lab()
    both = HERE / "h2_quit_curve_both.tmp"
    r = L.export_patch(both)
    txt = both.read_text()
    both.unlink()
    i = txt.index(f"--- a/{WMREL}/evaluator/evaluate.py")
    (HERE / "h2_quit_curve.patch").write_text(txt[:i])
    (HERE / "h2_quit_curve_evaluator.patch").write_text(txt[i:])
    chk = lambda pf, cwd: subprocess.run(["git", "apply", "--unsafe-paths", "--check", str(pf)], cwd=cwd,  # noqa: E731
                                         capture_output=True, text=True).returncode == 0
    r["world_applies_to_repo_head"] = chk(HERE / "h2_quit_curve.patch", REPO)
    r["evaluator_applies_to_repo_head"] = chk(HERE / "h2_quit_curve_evaluator.patch", REPO)
    h1 = [HERE / p for p in ("g9_f1_timescale.patch", "known_answers_fix.patch", "g9_f1_design_fix.patch")]
    with tempfile.TemporaryDirectory() as td:
        for f in ("world.py", "evaluator/evaluate.py", "evaluator/levers.yaml", "evaluator/compile.py",
                  "evaluator/workarounds.py"):
            q = Path(td) / WMREL / f
            q.parent.mkdir(parents=True, exist_ok=True)
            q.write_bytes(subprocess.check_output(["git", "show", f"HEAD:{WMREL}/{f}"], cwd=REPO))
        for pf in h1:
            subprocess.run(["git", "apply", "--unsafe-paths", str(pf)], cwd=td, check=True)
        ev = Path(td) / WMREL / "evaluator" / "evaluate.py"
        s = ev.read_text()
        assert s.count(EVAL_OLD) == 1
        (Path(td) / "after.py").write_text(s.replace(EVAL_OLD, EVAL_NEW))
        d = subprocess.run(["diff", "-u", str(ev), str(Path(td) / "after.py")], capture_output=True, text=True).stdout
        lines = d.splitlines(keepends=True)
        lines[0], lines[1] = f"--- a/{WMREL}/evaluator/evaluate.py\n", f"+++ b/{WMREL}/evaluator/evaluate.py\n"
        (HERE / "h2_quit_curve_evaluator_after_h1.patch").write_text("".join(lines))
        r["world_applies_after_h1"] = chk(HERE / "h2_quit_curve.patch", td)
        r["evaluator_after_h1_applies_after_h1"] = chk(HERE / "h2_quit_curve_evaluator_after_h1.patch", td)
    (OUT / "patch.json").write_text(json.dumps(r, indent=1) + "\n")
    print(json.dumps(r, indent=1))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    {"setup": setup, "floor": floor, "floor-amend1": floor_amend1, "evals": evals, "targets": targets, "ka": ka, "report": report,
     "patch": patch}[cmd]()
