"""
Pattern/pack evaluator v0: run a compiled design (compile.py) across a small ensemble of plausible worlds, then
aggregate what the simulator says for the design's learners, with ranges, direction agreement, evidence levels, the
alignment checker's flags beside it, and the hole log. DESCRIPTIVE SIMULATION ON SPENT DEVELOPMENT SEEDS, NOT A
VALIDATED PREDICTION AND NOT A COUNTED TEST.

How a design runs (component engine, school maths 8-11).
- One job = (design, world, seed), in its own process. The world's constants are set as module attributes before
  build (OVERRIDE semantics, the install pattern of rival_attribution_rc.install; each one is asserted after it is set).
  No model file is edited; world.py and every pinned or frozen file are imported only.
- The world is built at N learners and run through school_day to the design's start (year 1 day 46 or year 2 day 181,
  compile.py). The design's target components sit ahead of the taught position, so the ordinary curriculum never
  practises them. A population setting (content above grade) scales the cohort's knowledge of the targets.
- Each arm runs on its own branch of that warm world (W.branch), so arms share learners and history. Sessions run on
  the school day reached at each calendar offset; between sessions W.school_day runs the curriculum (effort, beliefs,
  belonging and peers stay live). In a session (harness v1, 12 Nov; workarounds.py, each tested against world.py):
  the lesson is the curriculum's lesson path targeted at the design's components (workarounds.lesson: lessons()'s
  attachment, encoding and half-life rule; v0 used W.case_lesson('tell'), which skips them); practice is W.attempt
  (logged, so response time, guessing and misconception errors are read from the world's own log), with session effort
  drawn once as school_day draws it (effort() minus .05 per slot) and the world's own quit rule applied after each
  failure as school_day applies it (quit_chance); hints off is attempt(hints=False) (HELP_PROP 0 for the call, help_ok
  kept True so guessing, gaming and attribution run); restudy is workarounds.restudy (W.restudy plus one practice item's
  study stability, an approximation); a mastery rule stops a learner on a skill once the last `window` attempts reach
  `criterion`.
- Checks: 40 constructed-response (or MC) items on the targets, one fixed form for every arm, at the world's own item
  difficulties (workarounds.test_score_items; W.test_score draws its own table and ignores the world's) at the design's
  end day; delayed checks on a branch after W.end_of_day (the day of the last session is ended: its gain enters the
  forgetting floor) and W.decay_to (no practice in between).
- Worlds: constants (`set`), a clean switch (clean_switches.py), or rival_coupling_cc's GC/AE switches; with
  `run: {product_safe: true}` every world also runs clean_switches no_item_memory, and outputs are labelled.
- Fact engine (word lists): the fact paradigm of patterns.py (_facts: recall from item memory only), one TYPING
  component's 20 items as the list; a practice op is graded retrieval (patterns._retrieve's rule) or, for a restudy
  op, one ungraded study of every fact per round (p9_testing's restudy arm; FACT_ACTIVITY); checks are expected recall
  at the end and after each delay.

Seeds: spent development seeds only (a working note not in this repository: 0-31 spent); the job refuses any other. Compute: nice -n 15, at most
two processes, one thread each.

    python3 evaluate.py run [designs/*.yaml] [--workers 2]    # every job not yet in runs/ (gitignored)
    python3 evaluate.py job <design.yaml> <world> <seed>      # one job (what run launches)
    python3 evaluate.py aggregate [designs/*.yaml]            # out/<design>.json and .md, out/holes.json, HOLES.md
"""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
MODEL = HERE.parent
RUNS = HERE / "runs" / "v1"  # harness v1 (12 Nov: workarounds.py); v0's runs stay in runs/<design>/ (gitignored)
OUT = HERE / "out"
sys.path.insert(0, str(MODEL))
sys.path.insert(0, str(HERE))
import compile as C  # noqa: E402
import dont_know as DK  # noqa: E402
import start_worlds as SW  # noqa: E402
import ties as TI  # noqa: E402
import unsure as US  # noqa: E402
import workarounds as WA  # noqa: E402

SPENT_SEEDS = set(range(0, 32)) - {12}  # a working note not in this repository: 0-31 spent; 12 avoided (patterns.py es1_answers fault at small N)
FORM = 9101  # one fixed check form for every arm and world
FACT_DIFF = 2.0  # the fact paradigm's difficulty mean (p9_testing, sp1f_spacing)
NOT_SIMULATED_WITHOUT_ATTEMPTS = ("time_on_task_min", "completion", "disengaged_share")
R30_NO_QUIT = False  # row 30 candidate E1 (off = HEAD)
R30_RESTUDY_EFFORT = False  # row 30 candidate E2 (off = HEAD)
R30_RESTUDY_TIME = False  # known-answers: a restudy pass takes attempt()'s base time (off = HEAD)
R58_DESIGN_FIX = False  # diag/g9_f1_timescale.py: restudy takes time, pays effort, can quit (off = HEAD)
# Row 196 (diag/row196_presentation.patch): an op's presentation sets the extraneous elements (world item_ext) of
# every item of the target components for the op only: integrated 0, split 2 (the world's top level: presentation,
# visual search), split-1 1 (dial). Judgement in the mapping; ops without the key (every design before row 196) are HEAD.
PRESENTATION_EXT = {"integrated": 0, "split": 2, "split-1": 1}
# A design search over the worked briefs found: run_facts ran every practice op as graded retrieval with the answer shown, so a
# restudy arm was that retrieval arm to every digit. On, a restudy op studies every fact once per round as p9_testing's
# restudy arm does (fact_update_stability(study=True) and the seen stamp; no grade, no draw, so no practice accuracy).
# False is the code before the fix (checks/test_fact_engine_levers.py).
FACT_ACTIVITY = True
# An explained answer counted as a short worked example: OFF by default, and an ASSUMPTION when on. After each try whose answer came with an explanation, the learners who read it also get one
# W.restudy of that skill: the gain LearnerSim already gives for studying without trying, and its study time (WD_RESTUDY_S). No new number. Not for a rapid guess, a gamed or copied answer, nor for a
# try that was itself a worked example (the same text would count twice). Only inside the calibrated range, ages 8 to 11 in school maths. For anybody else, and for word lists, the switch does nothing
# and the two kinds of answer stay a comparison LearnerSim can't make. What it rests on, why a stricter reading would not build it yet, and the rival: levers.yaml, feedback.explanation.
#     EVALUATOR_EXPLAINED_AS_STUDY=1 python3 evaluate.py run designs/x.yaml      (and the same for aggregate)
EXPLAINED_AS_STUDY = {"0": False, "1": True}[os.environ.get("EVALUATOR_EXPLAINED_AS_STUDY", "0")]
EXPLAINED_SAYS = ("ASSUMPTION, NOT A FINDING: an explained answer is counted here as a short worked example (EVALUATOR_EXPLAINED_AS_STUDY). Every difference below that involves explained answers follows from that "
                  "choice. It fits three large trials with school pupils on the next problem. They tested neither a whole set of explanations nor a later day; two smaller studies with a later test found no gain.")
OUTPUT_KEYS = ("immediate", "delayed_7", "delayed_30", "practice_accuracy", "time_on_task_min", "completion",
               "disengaged_share", "misconception_errors", "self_concept_change", "belonging_change", "curriculum_attempts")


# ------------------------------------------------------------------------------------------------ one job

def install(world_name: str, n: int, levers: dict, product_safe: bool = False, seed: int | None = None):
    """Configure the world module before build, in this process; assert each setting took. Returns the module.
    Order: rival_coupling_cc.install for a coupling switch (it re-asserts N, C_COUPLING, RATE_B and KC_HALF at their
    defaults, so it goes first), then the world's constants, then its clean switch, then product-safe's no_item_memory,
    then N and the evaluator's hints switch (workarounds.install_hints_switch)."""
    assert "world" not in sys.modules, "install must run before world is imported"
    import clean_switches as CS
    ws = levers["worlds"][world_name]
    if ws.get("coupling_switch"):
        import rival_coupling_cc as RC
        W, _ = RC.install({**ws["coupling_switch"], "N": int(n)})
        if seed is not None:  # discrimination v2's switch assertions (GC 0: limit = k_tilde; AE 0: no anchor spread)
            import discrimination_v2 as DV
            DV._switch_check(W, ws["coupling_switch"], seed)
    else:
        import world as W
    for k, v in (ws.get("set") or {}).items():
        assert hasattr(W, k), f"{world_name}: {k} is not a world constant"
        setattr(W, k, type(getattr(W, k))(v))
        assert getattr(W, k) == type(getattr(W, k))(v), f"{world_name}: {k} did not take"
    for sw in ([ws["switch"]] if ws.get("switch") else []) + (["no_item_memory"] if product_safe else []):
        CS.install(sw, W)
    W.N_LEARNERS = int(n)
    WA.install_hints_switch(W)
    return W


def group_masks(W, w, subset: str) -> dict:
    """Terciles (and the analysis subset) by general maths level at the design's start; terciles by maths
    self-concept and by mastery-approach goal for the population fields that read them."""
    m0 = W.comp(W.MATHS, 0)
    lvl = (w.theta / w.limit())[:, m0:m0 + W.PER_DOMAIN].mean(1)
    q1, q2 = np.quantile(lvl, [1 / 3, 2 / 3])
    t = {"t1": lvl <= q1, "t2": (lvl > q1) & (lvl <= q2), "t3": lvl > q2}
    lo, hi = np.quantile(lvl, [0.25, 0.75])
    sub = {"all": np.ones(len(lvl), bool), "bottom_third": t["t1"], "top_third": t["t3"],
           "middle_half": (lvl >= lo) & (lvl <= hi)}[subset]
    return {"subset": sub, **t}


def run_component(plan, world_name, seed, levers) -> dict:
    W = install(world_name, plan["run"]["n_learners"], levers, plan.get("product_safe", False), seed)
    ws = levers["worlds"][world_name]
    w = SW.start_world(W, seed, plan["start"]["day"])  # simulated, or read back where EVALUATOR_WORLDS names a folder
    targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
    ps = plan["population_settings"]
    f_above = (ws.get("population") or {}).get("above_factor", ps["above_factor"])
    L = w.limit()
    for k in targets:
        if f_above:
            for a in ("theta", "theta0", "peak"):
                getattr(w, a)[:, k] *= f_above
        elif ps.get("below_factor"):
            for a in ("theta", "peak"):
                getattr(w, a)[:, k] = np.minimum(getattr(w, a)[:, k] * ps["below_factor"], 0.95 * L[:, k])
    masks = group_masks(W, w, ps["subset"])
    if ws.get("whole_class"):  # nothing by thirds of the class is stored for this version
        assert ps["subset"] == "all", f"{world_name} is run for the whole class only"
        masks = {"subset": masks["subset"]}
    res, state = {}, {}
    for arm in plan["arms"]:
        b = W.branch(w)
        res[arm["name"]] = run_arm(W, b, arm, plan, targets, seed)
        state[arm["name"]] = TI.end_state(b)
    return {"masks": {k: v.tolist() for k, v in masks.items()}, "arms": res, "state": state}


def run_arm(W, b, arm, plan, targets, seed) -> dict:
    n = W.N_LEARNERS
    every = np.arange(n)
    hrng = np.random.default_rng([seed, 4401])  # the harness's own draws (assisted share, interleaved order)
    cal0 = W.calendar(b.day)
    beta0, bel0 = b.beta[:, W.MATHS].copy(), W.belonging(b)[:, W.MATHS].copy()
    log0 = len(b.log["learner"])
    acc = {k: np.zeros(n) for k in ("rt", "att", "corr", "guess", "trap", "mis", "sess", "quit", "design_logged")}
    b.board = bool(arm["leaderboard"])
    hi = max(k % W.PER_DOMAIN for k in targets)
    for sess in arm["sessions"]:
        while W.calendar(b.day) < cal0 + sess["day"]:
            W.school_day(b)
        tau = W.effort(b, every, W.MATHS)
        quit_s = np.zeros(n, bool)
        gslot = [0]
        for op in sess["ops"]:
            on = [targets[k - 1] for k in op["skills"]] if "skills" in op else targets  # the skills the phase names, or all
            if op["op"] == "lesson":  # the curriculum's lesson path, targeted (workarounds.lesson; harness v1)
                WA.lesson(W, b, every, on)
                continue
            quit_s |= practice(W, b, op, on, tau, acc, hrng, hi, gslot)
        acc["sess"] += 1
        acc["quit"] += quit_s
    while W.calendar(b.day) < cal0 + plan["checks"]["end_day"]:
        W.school_day(b)
    b.board = False
    all_l = np.concatenate(b.log["learner"][log0:]) if len(b.log["learner"]) > log0 else np.array([], int)
    curriculum = np.bincount(all_l.astype(int), minlength=n) - acc["design_logged"]
    cal_end = W.calendar(b.day)
    ck = plan["checks"]
    out = {}

    def check(c):  # test_score's fixed form at the world's own item difficulties (workarounds.test_score_items)
        return WA.test_score_items(W, c, W.MATHS, targets, n_items=40, form=FORM, fmt=ck["format"], options=ck["mc_options"])
    out["immediate"] = check(W.branch(b))
    for lag in ck["delayed_days"]:
        c = W.branch(b)
        W.end_of_day(c)  # the last session's day is ended before the jump, so its gain enters the forgetting floor
        W.decay_to(c, cal_end + lag)
        out[f"delayed_{lag}"] = check(c)
    with np.errstate(invalid="ignore", divide="ignore"):
        out["practice_accuracy"] = np.where(acc["att"] > 0, acc["corr"] / acc["att"], np.nan)
        out["time_on_task_min"] = acc["rt"] / 60.0
        out["completion"] = np.where(acc["sess"] > 0, 1 - acc["quit"] / acc["sess"], np.nan)
        out["disengaged_share"] = np.where(acc["att"] > 0, acc["guess"] / acc["att"], np.nan)
        out["misconception_errors"] = np.where(acc["trap"] > 0, acc["mis"] / acc["trap"], np.nan)
    out["self_concept_change"] = (b.beta[:, W.MATHS] - beta0) / beta0.std()
    out["belonging_change"] = W.belonging(b)[:, W.MATHS] - bel0
    out["curriculum_attempts"] = curriculum.astype(float)
    return {k: np.asarray(v, float).tolist() for k, v in out.items()}


def _restudy_fixed(W, b, op, targets, tau, acc, gslot) -> np.ndarray:
    """A restudy block with the design faults fixed (row 58). Each pass takes attempt()'s base time and pays its
    effort and fatigue weight (one slot), on the learners still studying; after it a learner quits the block with
    quit_chance x the chance they would fail a retrieval item on the component now (noise-free), the hazard a
    retrieval attempt would carry (judgement). Returns the learners who quit."""
    stopped = np.zeros(W.N_LEARNERS, bool)
    dbar = b.delta_item[:W.K * W.ITEMS_PER_COMP].reshape(W.K, W.ITEMS_PER_COMP).mean(1)
    for _ in range(op["attempts_per_skill"]):
        for k in targets:
            idx = np.flatnonzero(~stopped)
            if not len(idx):
                return stopped
            WA.restudy(W, b, idx, k, scale=1 / (1 + np.exp(-(1.5 + tau[idx] - 0.05 * gslot[0]))))
            gslot[0] += 1
            acc["rt"][idx] += W.RT_BASE * (0.6 + 0.4 / (1 + np.exp(-(1.5 + tau[idx]))))
            p = 1 / (1 + np.exp(-(W.ability(b.theta[idx, k]) - dbar[k])))
            # row 184 (b), adopted by the maintainer on 19 Nov: the pass's sitting slot, so restudy faces retrieval's position term under QUIT_CURVE
            stopped[idx[b.rng.random(len(idx)) < W.quit_chance(b, idx, W.MATHS, slot=gslot[0] - 1) * (1 - p)]] = True
    return stopped


def practice(W, b, op, targets, tau, acc, hrng, hi, gslot) -> np.ndarray:
    """One practice block. Returns the learners who quit in it."""
    n = W.N_LEARNERS
    every = np.arange(n)
    stopped = np.zeros(n, bool)
    quit_ = np.zeros(n, bool)
    used_s = np.zeros(n)
    budget = op.get("budget_s")
    hints = op["hints"] != "off"  # off: attempt(hints=False), help_ok stays True (workarounds.install_hints_switch)
    if op["activity"] == "restudy" and R58_DESIGN_FIX:
        return _restudy_fixed(W, b, op, targets, tau, acc, gslot)
    if op["activity"] == "restudy":
        for _ in range(op["attempts_per_skill"]):
            for k in targets:
                if R30_RESTUDY_EFFORT:  # row 30 candidate E2: attempt()'s effort and fatigue weight, one slot each
                    WA.restudy(W, b, every, k, scale=1 / (1 + np.exp(-(1.5 + tau - 0.05 * gslot[0]))))
                    gslot[0] += 1
                else:
                    WA.restudy(W, b, every, k)  # W.restudy plus one item's study stability (approximation)
                if R30_RESTUDY_TIME:  # attempt()'s RT_BASE and rush factor, no draw (no budget reads it here)
                    acc["rt"] += W.RT_BASE * (0.6 + 0.4 / (1 + np.exp(-(1.5 + tau))))
        return quit_
    pres = op.get("presentation")
    if pres is not None:  # row 196: restored after the block (the checks and the curriculum see the world's own)
        ext0 = b.item_ext.copy()
        for k in targets:
            b.item_ext[k * W.ITEMS_PER_COMP:(k + 1) * W.ITEMS_PER_COMP] = PRESENTATION_EXT[pres]
        try:
            return _practice_body(W, b, op, targets, tau, acc, hrng, hi, gslot, n, every, stopped, quit_, used_s, budget,
                                  hints)
        finally:
            b.item_ext[:] = ext0
    return _practice_body(W, b, op, targets, tau, acc, hrng, hi, gslot, n, every, stopped, quit_, used_s, budget, hints)


def with_options(plan) -> dict:
    """The plan, marked where the switch EXPLAINED_AS_STUDY applies: component engine, inside the calibrated range, a practice phase with explained answers. Otherwise the same plan, untouched. A marked
    plan has a run id of its own, so its runs and reports never mix with the default ones."""
    ops = [op for arm in plan["arms"] for s in arm["sessions"] for op in s["ops"] if op.get("feedback") == "explanation"]
    if not (EXPLAINED_AS_STUDY and ops and plan["engine"] == "component" and plan["range_uncertainty"]["in_range"] and not plan["out_of_range"]):
        return plan
    for op in ops:
        op["explained_as_study"] = True
    plan["explained_as_study"] = True
    plan["run_id"] += "-explained-as-study"
    return plan


def read_explanation(W, b, idx, k, guess, assist) -> np.ndarray:
    """EXPLAINED_AS_STUDY: the learners in idx who read the explanation (not guess, not assist) study skill k once. Returns them. No draw."""
    who = idx[~np.asarray(guess, bool) & ~np.asarray(assist, bool)]
    if len(who):
        W.restudy(b, who, k)
    return who


def n_items(op) -> tuple:
    """(whole items a skill, the share of learners who do one more) in a session of `attempts_per_skill` tries' time, where the design gives a worked example a time of its own (run.example_time, a share of the problem's).
    Without it, the attempts asked for and 0."""
    n, t = op["attempts_per_skill"], op.get("example_time")
    if not t:
        return n, 0.0
    x = n / (1 - op["assist"] + op["assist"] * t)
    whole = int(np.floor(x + 1e-9))
    return whole, x - whole if x - whole > 1e-9 else 0.0


def _practice_body(W, b, op, targets, tau, acc, hrng, hi, gslot, n, every, stopped, quit_, used_s, budget, hints):
    m = op.get("mastery")
    if m:
        seq = [(k, int(m["max_attempts"])) for k in targets]
    else:
        whole, more = n_items(op)
        ks = np.repeat(targets, whole)
        if more:  # an item left over, for that share of the learners, written as -1 - its skill
            ks = np.concatenate([[k] * whole + [-1 - k] for k in targets])
        if op["order"] == "interleaved":
            ks = hrng.permutation(ks)
        seq = [(int(k), 1) for k in ks]
    for k, reps in seq:
        does = True
        if k < 0:
            k, does = -1 - k, hrng.random(n) < more
        hist = np.full((n, int(m["window"])), np.nan) if m else None
        done = np.zeros(n, bool)
        for r in range(reps):
            active = ~stopped & ~done & (used_s < budget if budget else True) & does
            idx = np.flatnonzero(active)
            if not len(idx):
                break
            assist = hrng.random(len(idx)) < op["assist"]
            y = W.attempt(b, idx, W.MATHS, np.full(len(idx), k), np.full(len(idx), -1), assist=assist,
                          tau=tau[idx] - 0.05 * gslot[0], cued=np.full(len(idx), op["order"] == "blocked"),
                          fmt=op["fmt"], sel_hi=hi, log=True, hints=hints, **world_feedback(op))
            gslot[0] += 1
            rt, guess = b.log["rt"][-1], b.log["guess"][-1]
            if op.get("example_time"):  # attempt() timed an example as a problem, in its result and on the learner's clock
                own = np.where(assist, op["example_time"], 1.0) * rt
                b.wd_t[idx] = np.minimum(b.wd_t[idx] + own - rt, W.WD_DAY_MAX)
                rt = own
            # row 251 (the maintainer's re-baselining, 20 Nov): misconception errors only (the fragment's readout), not option elimination's landings
            mis, item = b.log["miserr"][-1] & ~b.log["miserr_elim"][-1], b.log["item"][-1].astype(int)
            trap = b.item_trap[item]
            acc["rt"][idx] += rt
            acc["att"][idx] += 1
            acc["corr"][idx] += y
            acc["guess"][idx] += guess
            acc["trap"][idx] += trap
            acc["mis"][idx] += mis & trap
            acc["design_logged"][idx] += 1
            used_s[idx] += rt
            if op.get("explained_as_study"):
                who = read_explanation(W, b, idx, k, guess, assist)
                acc["rt"][who] += W.WD_RESTUDY_S
                used_s[who] += W.WD_RESTUDY_S
            failed = idx[~y]
            if len(failed) and not R30_NO_QUIT:  # row 30 candidate E1 skips the quit rule
                q = failed[b.rng.random(len(failed)) < (
                    W.quit_chance(b, failed, W.MATHS, slot=gslot[0] - 1) if getattr(W, "QUIT_CURVE", 0)
                    else W.quit_chance(b, failed, W.MATHS))]  # row 12: the session slot is the sitting position
                stopped[q] = True
                quit_[q] = True
            if m:
                hist[idx] = np.roll(hist[idx], 1, axis=1)
                hist[idx, 0] = y
                full = ~np.isnan(hist).any(1)
                done |= full & (np.nanmean(np.where(full[:, None], hist, 0), 1) >= m["criterion"])
    if op.get("feedback") == "refutation":
        for k in targets:
            if k in b.mis_comps:
                W.refutation_lesson(b, every, k)
    return quit_


# The design spec's feedback types (SPEC.md) -> world.py's feedback-type lever (world.FEEDBACK_TYPES). The default
# (immediate_correct) and refutation pass nothing, so attempt() runs as before the lever (byte-identical); refutation's
# end-of-session lesson is applied separately. explanation maps to elaborated, which the world runs as correct_answer
# (its transfer gain is the levers.yaml hole no-elaborated-feedback). corrective, epistemic and feed_forward have no rule:
# each runs as the nearest kind there is (levers.yaml, feedback.<kind>), corrective as the right answer, the others, which
# need not give it, as right or wrong only. What runs is therefore not about them, and the report says so (dont_know.py).
SPEC_TO_WORLD_FEEDBACK = {"immediate_correct": None, "refutation": None, "explanation": "elaborated", "kr": "kr",
                          "corrective": None, "epistemic": "kr", "feed_forward": "kr",
                          "none": "none"}


def world_feedback(op) -> dict:
    """attempt()'s feedback keyword for a practice op: {} for the default, so the call is the pre-lever call."""
    f = SPEC_TO_WORLD_FEEDBACK[op.get("feedback", "immediate_correct")]
    return {} if f is None else {"feedback": f}


class PopulationSettingNotApplied(ValueError):
    """A plan carries a population setting the engine that would run it does not apply (fix-queue rows 232, 252)."""


def unapplied_population_settings(plan, world_settings=None) -> dict:
    """The plan's population settings that differ from the whole class at grade (an analysis subset other than 'all',
    an above or below knowledge factor), plus a levers world's own population block."""
    bad = {f: v for f, v in plan["population_settings"].items() if (f == "subset" and v != "all") or (f != "subset" and v)}
    bad.update({f"world.{f}": v for f, v in ((world_settings or {}).get("population") or {}).items() if v})
    return bad


def run_facts(plan, world_name, seed, levers) -> dict:
    # Row 252: the fact engine applies no population setting (compile_design clears them and logs the gap), so a plan
    # or world that still carries one is refused rather than read on the whole class.
    bad = unapplied_population_settings(plan, levers["worlds"].get(world_name))
    if bad:
        raise PopulationSettingNotApplied(
            f"run_facts applies no population setting; refused for design {plan.get('design')!r}, world "
            f"{world_name!r}: {bad}")
    W = install(world_name, plan["run"]["n_learners"], levers, plan.get("product_safe", False), seed)
    import patterns as P
    w = W.build(seed)
    n = W.N_LEARNERS
    res, state = {}, {}
    for arm in plan["arms"]:
        b = W.branch(w)
        k = W.comp(W.TYPING, 3)
        every, items, diff, recall_p = P._facts(b, k, FACT_DIFF, 7701)
        n_f = len(items) // n
        cal0 = W.calendar(b.day)
        att, corr = np.zeros(n), np.zeros(n)
        for sess in arm["sessions"]:
            cal = cal0 + sess["day"]
            for op in sess["ops"]:
                if op["op"] == "lesson":
                    W.fact_update_stability(b, every, items, None, np.zeros(len(items)), cal, study=True)
                    W.stamp_seen(b, every, items, cal)  # row 401
                    continue
                m = op.get("mastery")
                rounds = int(m["max_attempts"]) if m else op["attempts_per_skill"]
                if FACT_ACTIVITY and op.get("activity") == "restudy":
                    if m:
                        raise ValueError("run_facts: a mastery rule needs graded attempts; a restudy op has none")
                    for _ in range(rounds):  # p9_testing's restudy arm: one study of every fact, no grade, no draw
                        W.fact_update_stability(b, every, items, None, recall_p(cal), cal, study=True)
                        W.stamp_seen(b, every, items, cal)  # row 401
                    continue
                done = np.zeros(n, bool)
                for _ in range(rounds):
                    who = ~done[every]
                    if not who.any():
                        break
                    # patterns._retrieve's constructed-response path, with the outcome kept for practice accuracy
                    p = recall_p(cal, who)
                    y = b.rng.random(len(p)) < p
                    W.fact_update_stability(b, every[who], items[who], y, p, cal,
                                            feedback=P.FEEDBACK and W.feedback_shows_answer(
                                                world_feedback(op).get("feedback")))
                    W.stamp_seen(b, every[who], items[who], cal)  # row 401
                    np.add.at(att, every[who], 1)
                    np.add.at(corr, every[who][y], 1)
                    if m:
                        share = np.bincount(every[who][y], minlength=n) / np.maximum(np.bincount(every[who], minlength=n), 1)
                        done |= (share >= m["criterion"]) & (np.bincount(every[who], minlength=n) > 0)
        cal_end = cal0 + plan["checks"]["end_day"]
        out = {"immediate": recall_p(cal_end).reshape(n, n_f).mean(1)}
        for lag in plan["checks"]["delayed_days"]:
            out[f"delayed_{lag}"] = recall_p(cal_end + lag).reshape(n, n_f).mean(1)
        out["practice_accuracy"] = np.where(att > 0, corr / np.maximum(att, 1), np.nan)
        res[arm["name"]] = {k: np.asarray(v, float).tolist() for k, v in out.items()}
        state[arm["name"]] = TI.end_state(b)
    return {"masks": {"subset": [True] * n}, "arms": res, "state": state}


def job(spec_path, world_name, seed):
    seed = int(seed)
    assert seed in SPENT_SEEDS, f"seed {seed} is not a spent development seed"
    spec = C.load_spec(spec_path)
    levers = C.load_levers()
    plan = with_options(C.compile_design(spec, levers))
    assert world_name in plan["worlds"], world_name
    t0 = time.time()
    r = (run_facts if plan["engine"] == "facts" else run_component)(plan, world_name, seed, levers)
    path = RUNS / plan["run_id"] / f"{world_name}-seed{seed}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    rec = {"design": plan["design"], "world": world_name, "seed": seed, "n_learners": plan["run"]["n_learners"],
           "product_safe": plan["product_safe"], "harness": WA.HARNESS, "seconds": round(time.time() - t0, 1),
           **({"explained_as_study": True} if plan.get("explained_as_study") else {}), **r}
    path.write_text(json.dumps(rec) + "\n")
    print(f"{plan['design']} {world_name} seed {seed}: {rec['seconds']} s", flush=True)


# ------------------------------------------------------------------------------------------------ run all

def run_all(specs, workers=2):
    """Every job not yet run. Jobs that start from the same classroom share it (start_worlds.py), in EVALUATOR_WORLDS or
    in a temporary folder."""
    if os.environ.get(SW.ENV):
        return _run_all(specs, workers)
    with tempfile.TemporaryDirectory(prefix="evaluator-worlds-") as d:
        return _run_all(specs, workers, dict(os.environ, **{SW.ENV: d}))


def _run_all(specs, workers, env=None):
    todo = []
    for sp in specs:
        plan = with_options(C.compile_design(C.load_spec(sp)))
        for wn in plan["worlds"]:
            for s in plan["run"]["seeds"]:
                if not (RUNS / plan["run_id"] / f"{wn}-seed{s}.json").exists():
                    todo.append((sp, wn, s))
    print(f"{len(todo)} jobs, {workers} at a time", flush=True)
    live = []
    (RUNS / "logs").mkdir(parents=True, exist_ok=True)
    t0 = time.time()
    while todo or live:
        while todo and len(live) < workers:
            sp, wn, s = todo.pop(0)
            log = open(RUNS / "logs" / f"{Path(sp).stem}-{wn}-seed{s}.txt", "w")
            live.append((subprocess.Popen(["nice", "-n", "15", sys.executable, str(HERE / "evaluate.py"), "job", str(sp), wn,
                                           str(s)], cwd=HERE, env=env, stdout=log, stderr=subprocess.STDOUT), sp, wn, s))
        time.sleep(0.5)
        for p, sp, wn, s in list(live):
            if p.poll() is not None:
                live.remove((p, sp, wn, s))
                if p.returncode:
                    print(f"FAILED {sp} {wn} {s} (see runs/logs)", flush=True)
    print(f"done in {time.time() - t0:.0f} s", flush=True)


# ------------------------------------------------------------------------------------------------ aggregate

def _mean(v, m):
    v = np.asarray(v, float)[np.asarray(m, bool)]
    v = v[~np.isnan(v)]
    return float(v.mean()) if len(v) else float("nan")


def first_seed(rec) -> dict:
    """Each arm's mean scores in the default world on the first seed. checks/test_examples_current.py simulates them again, to show when a committed report is older than the simulator."""
    every = [True] * len(rec["masks"]["subset"])
    out = {a: {o: _mean(v, every) for o, v in by.items()} for a, by in rec["arms"].items()}
    return {a: {o: None if np.isnan(x) else round(x, 9) for o, x in by.items()} for a, by in out.items()}


def not_simulated(spec, plan, levers) -> list:
    """What each arm and the reference differ in that LearnerSim has no rule for, and what research says about it (dont_know.py). Reads the specification only: no run, no number."""
    pop, _, arms = C.adapt(spec)
    arms = [C.expand_catalogue(a, levers, None)[0] if "catalogue" in a and not a.get("phases") else a for a in arms]
    choices = {a["name"]: DK.read(a, pop, C.PRINCIPLE_LEVERS) for a in arms}
    ref = plan["reference"]
    blocks = [DK.for_pair(plan, choices, levers.get("research") or {}, a["name"], ref, pop["age_years"]) for a in arms if a["name"] != ref]
    return [b for b in blocks if b]


def aggregate_design(spec_path, levers=None) -> dict:
    levers = levers or C.load_levers()
    spec = C.load_spec(spec_path)
    plan = with_options(C.compile_design(spec, levers))
    design = plan["design"]
    W_ = levers["worlds"]
    recs = {}
    for f in sorted((RUNS / plan["run_id"]).glob("*-seed*.json")):
        r = json.loads(f.read_text())
        assert r.get("harness") == WA.HARNESS, f"{f}: run from another harness version; re-run it"
        assert bool(r.get("explained_as_study")) == bool(plan.get("explained_as_study")), f"{f}: run with the other setting of EXPLAINED_AS_STUDY"
        recs.setdefault(r["world"], {})[r["seed"]] = r
    missing = [(w, s) for w in plan["worlds"] for s in plan["run"]["seeds"] if s not in recs.get(w, {})]
    if missing:
        raise SystemExit(f"{design}: {len(missing)} runs missing, e.g. {missing[:3]}; run `evaluate.py run` first")
    arms = [a["name"] for a in plan["arms"]]
    ref = plan["reference"]
    outs = [o for o in plan["requested_outputs"] if o in plan["outputs"]]
    groups = ["subset", "t1", "t2", "t3"] if plan["engine"] == "component" else ["subset"]
    # per world, per seed, per arm, per output, per group: the mean over learners
    val = {}
    for w in plan["worlds"]:
        for s, r in recs[w].items():
            for a in arms:
                for o in outs:
                    practised = ~np.isnan(np.asarray(r["arms"][a]["practice_accuracy"], float)) \
                        if "practice_accuracy" in r["arms"][a] else True
                    for g in groups if not W_[w].get("whole_class") else ["subset"]:
                        m = np.asarray(r["masks"][g], bool)
                        if o in NOT_SIMULATED_WITHOUT_ATTEMPTS:  # restudy-only learners: not simulated, not zero
                            m = m & practised
                        val[(w, s, a, o, g)] = _mean(r["arms"][a][o], m)
    seeds = plan["run"]["seeds"]
    counted = [w for w in plan["worlds"] if not W_[w].get("exclude_from_range")]
    by_third = [w for w in counted if not W_[w].get("whole_class")]

    def wmean(w, a, o, g, diff=False):
        xs = [val[(w, s, a, o, g)] - (val[(w, s, ref, o, g)] if diff else 0) for s in seeds]
        return float(np.mean(xs)), float(np.std(xs, ddof=1)) if len(xs) > 1 else float("nan")

    table = {}
    for o in outs:
        table[o] = {"label": plan["outputs"][o]["label"], "arms": {}, "comparisons": {}, "by_prior_tercile": {}}
        for a in arms:
            per_world = {w: wmean(w, a, o, "subset")[0] for w in plan["worlds"]}
            m, sd = wmean("base", a, o, "subset")
            rng = [min(per_world[w] for w in counted), max(per_world[w] for w in counted)]
            table[o]["arms"][a] = {"base": m, "base_seed_sd": sd, "range": rng, "per_world": per_world,
                                   "level": plan["outputs"][o]["absolute"][a]["level"]}
            if a == ref:
                continue
            per_world_d = {w: wmean(w, a, o, "subset", diff=True)[0] for w in plan["worlds"]}
            dm, dsd = wmean("base", a, o, "subset", diff=True)
            se = dsd / np.sqrt(len(seeds))
            clear = bool(abs(dm) > 2 * se) if not np.isnan(se) else False
            sign = np.sign(dm)
            agree = float(np.mean([US.shares(per_world_d[w], sign, US.least(o)) for w in counted])) \
                if (sign != 0 and not np.isnan(dm)) else float("nan")
            positive = float(np.mean([per_world_d[w] > 0 for w in counted]))
            table[o]["comparisons"][a] = {
                "vs": ref, "base_diff": dm, "base_diff_seed_se": se, "direction": ("higher" if dm > 0 else "lower") if clear else "unclear (within 2 seed SE)",
                "range": [min(per_world_d[w] for w in counted), max(per_world_d[w] for w in counted)],
                "share_worlds_agreeing": agree, "share_worlds_positive": positive, "per_world": per_world_d,
                "level": plan["outputs"][o]["comparison"][a]["level"],
                "excluded_worlds": {w: per_world_d[w] for w in plan["worlds"] if w not in counted}}
            tie = TI.find([r for w in plan["worlds"] for r in recs[w].values()], a, ref, o)
            dep = [] if tie else US.depends_on({w: [val[(w, s, a, o, "subset")] - val[(w, s, ref, o, "subset")] for s in seeds] for w in counted}, US.least(o))
            if dep:  # a named direction that a counted world doesn't share (unsure.py)
                table[o]["comparisons"][a]["unsure"] = {"depends_on": dep, "says": US.sentence(dep, {w: W_[w]["plain"] for w in counted if w != "base"})}
            if tie:  # the same for every learner in every world: no size and no winner (ties.py)
                table[o]["comparisons"][a].update(direction=TI.CANT_TELL, tie={"kind": tie, "says": TI.SAYS[tie]})
            if plan["engine"] == "component" and o in ("immediate", "delayed_7", "delayed_30"):
                table[o]["by_prior_tercile"][a] = {
                    g: {"base_diff": wmean("base", a, o, g, diff=True)[0],
                        "range": [min(wmean(w, a, o, g, diff=True)[0] for w in by_third),
                                  max(wmean(w, a, o, g, diff=True)[0] for w in by_third)]} for g in ("t1", "t2", "t3")}
    secs = sum(r["seconds"] for w in recs for r in recs[w].values())
    checker = alignment(plan)
    runtime_holes = runtime_findings(plan, table, levers)
    label = "DESCRIPTIVE SIMULATION ON SPENT DEVELOPMENT SEEDS; NOT A VALIDATED PREDICTION"
    if plan["product_safe"]:
        label += "; " + plan["product_safe_label"]
    if plan.get("explained_as_study"):  # no difference in this design may read as a finding
        for row in table.values():
            for c in row["comparisons"].values():
                if not c.get("tie"):
                    c.update(direction=f"{c['direction']} (by assumption)", level=0, by_assumption=True)
    agg = {**({"ran_instead": plan["ran_instead"]} if plan.get("ran_instead") else {}),  # first: whose results these are
           "design": plan["run_id"], "title": plan["title"] + (" [product-safe]" if plan["product_safe"] else ""),
           "label": label, "product_safe": plan["product_safe"], "harness": WA.HARNESS,
           "engine": plan["engine"], "reference": ref, "start": plan["start"],
           "population": plan["population"], "assumed": plan["assumed"], "out_of_range": plan["out_of_range"],
           "range_uncertainty": plan["range_uncertainty"],
           "worlds": {w: {"status": W_[w]["status"], "note": W_[w]["note"], "counted": w in counted} for w in plan["worlds"]},
           "run": {"n_learners": plan["run"]["n_learners"], "seeds": seeds, "jobs": len(plan["worlds"]) * len(seeds),
                   "cpu_seconds": round(secs, 1)},
           "first_seed": first_seed(recs["base"][seeds[0]]),
           "decision_check": plan["checks"]["decision_check"], "checks": plan["checks"],
           "outputs": table, "levels": plan["outputs"], "mapping": plan["mapping"], "alignment": checker,
           "levers_used": plan["levers_used"], "levers_differing": plan["levers_differing"],
           "holes": plan["holes"] + runtime_holes}
    if plan["not_for_part_of_class"]:
        agg["not_for_part_of_class"] = plan["not_for_part_of_class"]
    if plan["run"].get("example_time"):
        agg["example_time"] = plan["run"]["example_time"]
    if plan.get("explained_as_study"):
        agg["assumption"] = EXPLAINED_SAYS
    agg["not_simulated"] = not_simulated(spec, plan, levers)
    if plan.get("ignored"):
        agg.update({"ignored": plan["ignored"]})
    return agg


def alignment(plan) -> dict:
    """principles/check_alignment.py on each arm, with the designer's own intake. The per-principle model-check states
    the checker reads from the pattern-status ledger (out/ledger/pattern-status.json, which replaced STATUS.md; row 199)
    are dropped here: this evaluator reads no pass/miss record."""
    sys.path.insert(0, str(MODEL / "principles"))
    import check_alignment as CA
    out = {}
    for a in plan["arms"]:
        r = CA.check(a["checker_pattern"], plan["intake"])
        for m in r["model"]["represented"].values():
            m.pop("checks", None)
        out[a["name"]] = r
    return out


def runtime_findings(plan, table, levers) -> list:
    """Holes the runs themselves show: a broken ablation that still changes the design, and lever-specific worlds
    that leave the design's comparisons unchanged (the lever has no channel to the asked-for outcomes)."""
    holes = []
    W_ = levers["worlds"]
    for o in ("delayed_30",):
        if o not in table or "no_forgetting" not in plan["worlds"]:
            continue
        for a, row in table[o]["arms"].items():
            imm = table["immediate"]["arms"][a]["per_world"]["no_forgetting"] if "immediate" in table else None
            d30 = row["per_world"]["no_forgetting"]
            if imm is not None and imm - d30 > 0.01:
                h = C.hole("no-forgetting-broken", "BROKEN/OVER-BROAD ABLATION",
                           f"observed in this design: under no_forgetting the arm '{a}' still loses {imm - d30:.3f} "
                           f"proportion correct between the end-of-design check and 30 days later",
                           "world.py space (HALF_MAX cap), decay_to", plan["design"], "worlds.no_forgetting", "code fix",
                           W_["no_forgetting"]["hole"]["remedy"], 3)
                holes.append(h)
                break
    dc = plan["checks"]["decision_check"]
    survive = []
    for o, row in table.items():
        if o not in (dc, "immediate"):
            continue
        for a, c in row["comparisons"].items():
            d0, se = c["base_diff"], c["base_diff_seed_se"]
            if np.isnan(d0):
                continue
            tol = max(2 * se, 0.002) if not np.isnan(se) else 0.002
            for w in plan["worlds"]:
                ws = W_[w]
                if ws["status"] not in ("clean", "sensitivity") or w == "base" or w == "no_quitting":
                    continue
                if not (set(ws.get("for", [])) & set(plan["levers_differing"].get(a, []))):
                    continue
                d1 = c["per_world"][w]
                if abs(d1 - d0) <= tol and abs(d0) <= tol:
                    holes.append(C.hole(f"lever-null-ineffective:{w}", "BROKEN/OVER-BROAD ABLATION",
                                        f"design {plan['design']}: world '{w}' (the null of a lever this design varies) "
                                        f"leaves the {o} comparison '{a}' vs '{c['vs']}' where it was ({d0:+.3f} base, "
                                        f"{d1:+.3f} under it): the lever has no channel to this outcome",
                                        ws.get("note", ""), plan["design"], f"worlds.{w}", "code fix",
                                        "check the lever's path to the outcome; if none is meant, say so in levers.yaml", 2,
                                        scope="world"))
                elif abs(d0) > tol and np.sign(d1) == np.sign(d0) and abs(d1) >= 0.75 * abs(d0):
                    survive.append(f"{o} '{a}' vs '{c['vs']}' under {w} ({ws.get('off_means') or ws.get('mechanism', w) + ' off'}): {d1:+.3f} "
                                   f"against {d0:+.3f}")
        nq = row["comparisons"]
        for a, c in nq.items():
            if "no_quitting" in c["excluded_worlds"] and not np.isnan(c["base_diff"]) and abs(c["base_diff"]) > 0.002:
                d1 = c["excluded_worlds"]["no_quitting"]
                if abs(d1) < 0.6 * abs(c["base_diff"]):
                    holes.append(C.hole("dose-carried-by-quitting", "WEAK MECHANISM",
                                        f"design {plan['design']}: with quitting off, the {o} difference '{a}' vs "
                                        f"'{c['vs']}' falls from {c['base_diff']:+.3f} to {d1:+.3f}: most of it is "
                                        f"practice lost to quitting (completion is a level-1 output; the model's "
                                        f"effort carry is about four times the measured value)",
                                        "world.py quit_chance; evaluate.py practice()", plan["design"], "worlds.no_quitting",
                                        "study", "refit effort carry and quitting to measured values (board: synth-completion) "
                                        "before a design comparison that changes session length is read", 3, scope="output"))
    if survive:
        holes.append(C.hole("comparison-not-carried-by-its-lever", "WEAK MECHANISM",
                            f"design {plan['design']}: differences survive switching off the mechanism their evidence "
                            f"level is read from, so something else in the world carries them: " + "; ".join(survive),
                            "evaluator levers.yaml worlds", plan["design"], "worlds", "study",
                            "decompose the difference (dose, effort, item memory, the lever's mechanism) before quoting "
                            "its level; then test the carrying path, not the named one", 3, scope="output"))
    return holes


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("cmd", choices=["run", "job", "aggregate"])
    ap.add_argument("args", nargs="*")
    ap.add_argument("--workers", type=int, default=2)
    a = ap.parse_args(argv)
    if a.cmd == "job":
        job(*a.args)
        return 0
    specs = a.args or sorted(str(p) for p in (HERE / "designs").glob("*.yaml"))
    if a.cmd == "run":
        run_all(specs, min(a.workers, 2))
        return 0
    import report
    report.write_all(specs)
    return 0


if __name__ == "__main__":
    sys.exit(main())
