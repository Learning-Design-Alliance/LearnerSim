"""
Fix-queue row 30: why does the design evaluator's design (a) have massed RESTUDY beating massed RETRIEVAL practice at 30
days (+0.063), against the best-supported result in the literature (testing beats restudy at a delay: Rowland 2014,
g = 0.50; Adesope et al. 2017, g = 0.51; Roediger & Karpicke 2006: restudy ahead at 5 minutes, testing ahead at 2 days
and 1 week)? Find the cause and test candidate fixes ON A CLONE of the simulator. DEVELOPMENT EVIDENCE ON SPENT SEEDS AND
SPENT TARGETS: nothing here is a flight result, a registration or a calibration, and no constant is adopted.

PINNED FILES ARE NOT EDITED. Flight 2 reads world.py, patterns.py and the simulator-statistic files. `setup` copies the
files the jobs load, with `git show HEAD:<path>`, into two scratch trees: head/ (untouched) and edit/ (the candidate
edits below, applied by this script as exact-anchor string replacements, each asserted to match once). Every job
asserts its world, evaluate, workarounds and patterns modules were loaded from the tree it asked for. The patch the main
session would apply is `diff head/ edit/` (diag/row30_fix.patch, written by `patch`).

WHAT DESIGN (a) DOES (read from evaluator/evaluate.py and world.py at HEAD before writing this). Both arms: one lesson on
two target components, then 12 operations per component in one session on day 0, blocked (all 12 on the first
component, then the second). Retrieval = W.attempt (effort-weighted gain, retrieval-effort bonus RE_C on a recalled
success, FAIL_LEARN on a failure, fatigue -.05 logit per slot, guessing, and the world's quit rule after each failure,
which ends the learner's session, including the second component's block). Restudy = W.restudy (gain FAIL_LEARN x
G_PRACTICE x rate, no effort factor, no fatigue, no time, cannot fail, cannot quit) plus one item's study stability.
The check (workarounds.test_score_items) reads COMPONENT knowledge theta (with familiarity and span); it does not read
item memory (stability, MEM_FAST). Component forgetting is hyperbolic with half-life ~KC_HALF = 195 days, and only a
new day's first retrieval changes a half-life (space()); a single-session design changes no half-life at all.

READOUT (fixed here). Two schedules from one warm world per seed (start, cohort and arms exactly design (a)'s):
  RK  : arms massed_practice (retrieval) and massed_restudy, checks at end_day 0 (same day: the "5 minute" check) and
        2, 7 and 30 days later (Roediger & Karpicke's 5 min / 2 d / 1 wk, plus 30 d).
  A   : design (a) unchanged (three arms; end_day 14, delayed 7 and 30). Its 30-day difference is the number row 30 cites.
D(t) = mean check score, restudy minus retrieval (paired: same learners, same branch point). Seeds 0-5 (spent), N 400.
Seed SE = SD over the six per-seed differences / sqrt(6). Sign at a delay: "+" if D > 2 SE, "-" if D < -2 SE, else "0".
Size (secondary): g = D / sqrt(mean of the two arms' within-seed learner variances), averaged over seeds.

THE TARGET IS THE SIGN PATTERN (check the direction, not the magnitude):
  RK: D(0) is "+" or "0" (restudy at least level at 5 minutes); D(7) is "-" and D(30) is "-" (testing ahead at 1 week
  and 30 days). D(2) is reported (R&K: testing ahead at 2 days) and does not decide. A: D_A(30) is "-".
Verdict strings per variant (fixed here):
  "SIGN PATTERN MET"                       RK pattern and D_A(30) "-".
  "TESTING AHEAD AT DELAYS, NO CROSSOVER"  D(7), D(30), D_A(30) "-" but D(0) "-" too.
  "SIGN WRONG AT A DELAY"                  D(7), D(30) or D_A(30) is "+" or "0".
Size, secondary: g at 7 and 30 days beside .50; "SIZE NEAR .5" if g(30) in [-.8, -.25] (testing ahead by .25-.8 SD).

CANDIDATE CAUSES, ablated one at a time from the base on the edit tree (each flag/constant at its HEAD value elsewhere):
 Design (evaluator harness; the candidates file's first suspect, a design fault, not a world fault):
  E1 no_quit        no quitting inside the design's practice blocks (retrieval gets its planned 12 + 12 attempts).
  E2 restudy_effort restudy's gain weighted by the same effort-and-fatigue factor an attempt's has,
                    sigmoid(1.5 + tau - .05 slot), each restudy taking a slot (restudy-no-effort hole).
  E3 extra_lesson   a second lesson before practice in both arms, so retrieval succeeds more often (practice accuracy
                    is ~.25 in design (a); the testing effect is reported for material learned to moderate success,
                    Rowland 2014's initial-success moderator).
 World constants (rows 18, 20, 25 and the retrieval-learning terms):
  W1 RE_C 0 / W1b RE_C 3          retrieval-effort bonus on a recalled success (default 1).
  W2 FAIL_LEARN .25 / W2b 1.0     gain on a failure; NOTE it also scales restudy's gain (default .5).
  W3 FAIL_FRAC .2                 row 20 (FSRS post-lapse share .1-.3; default .5).
  W4 G_STAB 20                    row 19 (FSRS slot 6.5-65; default 3).
  W5 floor_gain                   row 25: floor = theta0 + FLOOR_FRAC (peak - theta0) (a share of the gain above prior
                                  knowledge), clone flag R30_FLOOR_GAIN.
  W5b FLOOR_FRAC 0                no floor above the starting level.
  W6 SP_FAIL 1.0                  row 18 (a failed first-of-day retrieval no longer shrinks the half-life).
  W7 no_item_memory               clean switch; run 4's control (expected: not the cause).
 Structural candidates (clone code, default off and bit-identical when off):
  S1 check_mem      the check reads item memory: each check item's eta gains the attempt's item-memory term
                    MEM_FAST exp(-lag / MEM_FAST_DAYS) + MEM_DUR R(stability) (workarounds R30_CHECK_MEM). The
                    model puts the testing effect in item memory, and the check never reads it.
  S2 restudy_labile restudy's component gain is labile: it fades with e-folding R30_LAB_DAYS calendar days unless a
                    later recalled success on the component makes it durable (Bjork & Bjork's retrieval strength vs
                    storage strength; Kornell, Bjork & Garcia 2011). Values 1 and 7 days (judgement).
  S3 retrieval_half a recalled success lengthens the component's half-life on any day, not only a new day's first
                    retrieval: half x (1 + R30_RET_HALF (1 - p)), R30_RET_HALF 2 (= SP_G2, judgement) (testing slows
                    forgetting: Carpenter et al. 2008).
A candidate is a CAUSE if its ablation alone gives "SIGN PATTERN MET" or "TESTING AHEAD AT DELAYS"; a CONTRIBUTOR if it
moves D_A(30) toward negative by more than 2 SE of the paired change (variant minus base, per seed) without fixing the
sign; NOT A CAUSE otherwise (a move away from negative is reported as such).
COMBINATIONS (exploratory, labelled so): if no single candidate is a cause, the design faults found (E1, E2) are
combined with each structural candidate, then with each other, smallest set first; the first set meeting the sign
pattern is the proposed fix. A world-side fix needs a published basis (DOI checked against Crossref) or is labelled
judgement.

DETECTION FLOOR (first; no ablation is read unless it passes). PLANT: S2 with R30_LAB_DAYS = .05 (restudy's gain gone
within a day). By construction the RK delayed checks then see restudy at its lesson-only level and retrieval at least
there (an attempt's gain is never negative; the floor and half-life paths are untouched by the plant), and the 5-minute
check is unchanged (no decay before it). The floor PASSES if the readout reports D(0) "+", D(7) "-", D(30) "-" and
D_A(30) "-" on the plant, AND the null (every flag off on the edit tree) reproduces the head tree's per-learner
outputs bit for bit on seed 0. If the plant fails only for want of power at 6 seeds, it is rerun once on seeds 0-11
(12 excluded, so 0-11 less 12 plus 13); if it still fails: "FLOOR FAIL: NOT READ".

TARGETS (step 4, for any variant proposed as a fix that changes world.py). The 33 C2 rows of emulator/fit-config.json
(23 patterns.py keys by emulator_v2.narrow, 10 explore_selfconcept keys), config C2 (R5 + H override strings), N 1500,
seeds 0-3, on head/ and on edit/ with the fix. Reported: per key the change in mean and the head seed SD; keys moving by
more than one seed SD are listed. A design-only fix (evaluator) changes no target and is not run.

COMPUTE. At most 2 worker processes, nice 10, one thread each. Scratch under $ROW30_SCRATCH (default shared/paths
scratch_root()/row30), per-job JSON deleted after collation. Seeds: spent only (0-31 less 12), asserted.

ROW 39 (16 Nov, after every result above was read; process tooling, no number changes). The machinery is now
lab/clone_lab.py's: `setup` is Lab.freeze + apply_edits (lab.json in $ROW30_SCRATCH holds the commit and every file's
SHA-256, re-checked at every launch); the jobs run through Lab.run (resumable, --workers, default 2); the null check and
the plant are clone_lab.planted_floor; step 4 is Lab.target_side_effects; LE_d is a clone_lab custom readout
(le_readout); `patch` is Lab.export_patch. Records stay under $ROW30_SCRATCH/runs and are read back only if their spec,
readout and clone are the current ones. Every committed output was reproduced bit for bit on the moved script, except
the null check's two digests (clone_lab hashes the full output its own way; `identical` is unchanged) and the patch's
diff timestamps and file order, and the LE_d file's final newline (lab/out/row39-repro.json). readout_job, summarise, target_job, le_job, _use and
_assert_tree are kept as they were: known_answers.py imports them.

    python3 diag/row30_restudy.py setup            # head/ and edit/ trees; edit applied; null check is in `floor`
    python3 diag/row30_restudy.py floor            # null bit-identity + planted crossover -> diag/out/row30/floor.json
    python3 diag/row30_restudy.py run [variants]   # readout jobs
    python3 diag/row30_restudy.py combo A+B ...    # exploratory combinations
    python3 diag/row30_restudy.py aggregate [A+B ...]  # diag/out/row30/ablations.json
    python3 diag/row30_restudy.py targets <variant>  # step 4 -> diag/out/row30/targets-<variant>.json
    python3 diag/row30_restudy.py le-report <variant>  # LE_d -> diag/out/row30/targets-LE_d-<variant>.json
    python3 diag/row30_restudy.py patch [out]      # diag/row30_fix.patch (diff head/ edit/)
    python3 diag/row30_restudy.py le <seed> head|edit --combo <fix>   # one LE_d value (amendment, after the target run)
Each takes --workers N. (targets and le need EMU_SCRATCH set: emulator.py, imported for the narrow entry point,
refuses to load without it.)
"""
from __future__ import annotations

import argparse
import contextlib
import copy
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
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
WMREL = layout.MODEL_REL
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))
SCR = Path(os.environ.get("ROW30_SCRATCH") or (_paths.scratch_root() / "row30"))
OUT = Path(os.environ.get("ROW30_OUT") or (HERE / "out" / "row30"))  # ROW30_OUT: a reproduction writes elsewhere
SPENT = set(range(32)) - {12}
SEEDS = [0, 1, 2, 3, 4, 5]
SEEDS_WIDE = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13]
N_EVAL, N_TGT = 400, 1500
WORKERS = 2

FILES = [f"{WMREL}/{f}" for f in (
    "world.py", "patterns.py", "response.py", "open_tasks.py", "consolidate.py", "iafm.py", "targets.py",
    "explore_selfconcept.py", "clean_switches.py", "evaluator/levels.yaml", "principles/principles.yaml",
    "evaluator/compile.py", "evaluator/evaluate.py", "evaluator/workarounds.py", "evaluator/levers.yaml",
    "evaluator/designs/a-spaced-retrieval.yaml", "emulator/emulator.py", "emulator/emulator_v2.py",
    "emulator/fit-config.json")]

# ------------------------------------------------------------------------------------------------ the clone edits
# (file, anchor, replacement): each anchor must occur exactly once in the HEAD file. Every flag defaults to off, and off
# is the HEAD code path (the null check in `floor` verifies bit identity).
EDITS = [
    ("world.py",
     "MEM_FAST, MEM_FAST_DAYS = 1.2, 1.2\n",
     "MEM_FAST, MEM_FAST_DAYS = 1.2, 1.2\n"
     "# Row 30 candidates (diag/row30_restudy.py; all 0 = off = HEAD behaviour):\n"
     "# R30_FLOOR_GAIN 1: decay floor = theta0 + FLOOR_FRAC (peak - theta0), a share of the gain above prior knowledge (row 25).\n"
     "# R30_LAB_DAYS > 0: restudy's component gain is labile, fading with this e-folding (calendar days) unless a later\n"
     "#   recalled success on the component makes it durable (retrieval vs storage strength).\n"
     "# R30_RET_HALF > 0: a recalled success multiplies the component half-life by 1 + R30_RET_HALF (1 - p) on any day.\n"
     "R30_FLOOR_GAIN, R30_LAB_DAYS, R30_RET_HALF = 0, 0.0, 0.0\n"),
    ("world.py",
     "        factor = (1 + t_prev / w.half) / (1 + t_now / w.half)\n"
     "        floor = np.maximum(w.theta0, FLOOR_FRAC * w.peak)\n"
     "        above = used & (w.theta > floor)\n",
     "        if R30_LAB_DAYS > 0 and getattr(w, \"r30_lab\", None) is not None:\n"
     "            kept = w.r30_lab * np.exp(-(cal - w.decay_cal) / R30_LAB_DAYS)\n"
     "            w.theta = w.theta - (w.r30_lab - kept)\n"
     "            w.r30_lab = kept\n"
     "        factor = (1 + t_prev / w.half) / (1 + t_now / w.half)\n"
     "        if R30_FLOOR_GAIN:\n"
     "            floor = w.theta0 + FLOOR_FRAC * np.maximum(w.peak - w.theta0, 0)\n"
     "        else:\n"
     "            floor = np.maximum(w.theta0, FLOOR_FRAC * w.peak)\n"
     "        above = used & (w.theta > floor)\n"),
    ("world.py",
     "            space(w, ir, kr, cal, yr, g[r])\n",
     "            space(w, ir, kr, cal, yr, g[r])\n"
     "            if R30_RET_HALF > 0 or (R30_LAB_DAYS > 0 and getattr(w, \"r30_lab\", None) is not None):\n"
     "                rec = via_recall[is_short][r]\n"
     "                ia, ka = ir[rec], kr[rec]\n"
     "                if R30_RET_HALF > 0:\n"
     "                    pr = p[is_short][r][rec]\n"
     "                    w.half[ia, ka] = np.minimum(HALF_MAX, w.half[ia, ka] * (1 + R30_RET_HALF * (1 - pr)))\n"
     "                if R30_LAB_DAYS > 0 and getattr(w, \"r30_lab\", None) is not None:\n"
     "                    w.r30_lab[ia, ka] = 0.0\n"),
    ("world.py",
     "def restudy(w: World, idx, k: int):\n"
     "    \"\"\"Re-exposure to component k without retrieval: familiarity, and the gain of feedback without a\n"
     "    successful retrieval.\"\"\"\n"
     "    L = w.limit()\n"
     "    w.theta[idx, k] += FAIL_LEARN * G_PRACTICE * ROLE_GAIN_FAIL * rate(w, idx) * np.maximum(0, 1 - w.theta[idx, k] / L[idx, k])\n",
     "def restudy(w: World, idx, k: int, scale=None):\n"
     "    \"\"\"Re-exposure to component k without retrieval: familiarity, and the gain of feedback without a\n"
     "    successful retrieval. scale (row 30 candidate E2): multiplies the gain per learner.\"\"\"\n"
     "    L = w.limit()\n"
     "    gain = FAIL_LEARN * G_PRACTICE * ROLE_GAIN_FAIL * rate(w, idx) * np.maximum(0, 1 - w.theta[idx, k] / L[idx, k])\n"
     "    if scale is not None:\n"
     "        gain = gain * scale\n"
     "    w.theta[idx, k] += gain\n"
     "    if R30_LAB_DAYS > 0:\n"
     "        if getattr(w, \"r30_lab\", None) is None:\n"
     "            w.r30_lab = np.zeros_like(w.theta)\n"
     "        w.r30_lab[idx, k] += gain\n"),
    ("evaluator/workarounds.py",
     "def restudy(W, w, idx, k):\n"
     "    \"\"\"W.restudy on component k, plus study stability on one practice item per learner (APPROXIMATION).\"\"\"\n"
     "    idx = np.asarray(idx)\n"
     "    W.restudy(w, idx, k)\n",
     "def restudy(W, w, idx, k, scale=None):\n"
     "    \"\"\"W.restudy on component k, plus study stability on one practice item per learner (APPROXIMATION).\"\"\"\n"
     "    idx = np.asarray(idx)\n"
     "    if scale is None:\n"
     "        W.restudy(w, idx, k)\n"
     "    else:\n"
     "        W.restudy(w, idx, k, scale=scale)\n"),
    ("evaluator/workarounds.py",
     "    delta = np.broadcast_to(w.delta_item[item] + offset, (n, n_items))\n"
     "    a_it = np.broadcast_to(w.item_a[item], (n, n_items)) if W.OBS_2PL else None\n"
     "    return _score(W, w, d, k, delta, a_it, form, fmt, 0.0, select, raw, options, pool)\n",
     "    delta = np.broadcast_to(w.delta_item[item] + offset, (n, n_items))\n"
     "    a_it = np.broadcast_to(w.item_a[item], (n, n_items)) if W.OBS_2PL else None\n"
     "    if R30_CHECK_MEM:  # row 30 candidate S1: the check reads item memory as attempt() does (eta + mem)\n"
     "        cal = W.calendar(w.day)\n"
     "        lag = cal - w.last_seen[:, item]\n"
     "        R = W.retrievability(w.stab[:, item], cal - w.rev_day[:, item])\n"
     "        delta = delta - (W.MEM_FAST * np.exp(-lag / W.MEM_FAST_DAYS) + W.MEM_DUR * R)\n"
     "    return _score(W, w, d, k, delta, a_it, form, fmt, 0.0, select, raw, options, pool)\n"),
    ("evaluator/workarounds.py",
     "def test_score_items(",
     "R30_CHECK_MEM = False  # row 30 candidate S1 (off = HEAD)\n\n\n"
     "def test_score_items("),
    ("evaluator/evaluate.py",
     "    if op[\"activity\"] == \"restudy\":\n"
     "        for _ in range(op[\"attempts_per_skill\"]):\n"
     "            for k in targets:\n"
     "                WA.restudy(W, b, every, k)  # W.restudy plus one item's study stability (approximation)\n"
     "        return quit_\n",
     "    if op[\"activity\"] == \"restudy\":\n"
     "        for _ in range(op[\"attempts_per_skill\"]):\n"
     "            for k in targets:\n"
     "                if R30_RESTUDY_EFFORT:  # row 30 candidate E2: attempt()'s effort and fatigue weight, one slot each\n"
     "                    WA.restudy(W, b, every, k, scale=1 / (1 + np.exp(-(1.5 + tau - 0.05 * gslot[0]))))\n"
     "                    gslot[0] += 1\n"
     "                else:\n"
     "                    WA.restudy(W, b, every, k)  # W.restudy plus one item's study stability (approximation)\n"
     "        return quit_\n"),
    ("evaluator/evaluate.py",
     "            failed = idx[~y]\n"
     "            if len(failed):\n",
     "            failed = idx[~y]\n"
     "            if len(failed) and not R30_NO_QUIT:  # row 30 candidate E1 skips the quit rule\n"),
    ("evaluator/evaluate.py",
     "OUTPUT_KEYS = (",
     "R30_NO_QUIT = False  # row 30 candidate E1 (off = HEAD)\n"
     "R30_RESTUDY_EFFORT = False  # row 30 candidate E2 (off = HEAD)\n"
     "OUTPUT_KEYS = ("),
]

# variant -> world constants (set), harness flags (evaluate / workarounds module attributes), plan changes
VARIANTS = {
    "base": {},
    "E1_no_quit": {"harness": {"evaluate.R30_NO_QUIT": True}},
    "E2_restudy_effort": {"harness": {"evaluate.R30_RESTUDY_EFFORT": True}},
    "E3_extra_lesson": {"plan": "extra_lesson"},
    "W1_re_c_0": {"set": {"RE_C": 0.0}},
    "W1b_re_c_3": {"set": {"RE_C": 3.0}},
    "W2_fail_learn_025": {"set": {"FAIL_LEARN": 0.25}},
    "W2b_fail_learn_1": {"set": {"FAIL_LEARN": 1.0}},
    "W3_fail_frac_02": {"set": {"FAIL_FRAC": 0.2}},
    "W4_g_stab_20": {"set": {"G_STAB": 20.0}},
    "W5_floor_gain": {"set": {"R30_FLOOR_GAIN": 1}},
    "W5b_floor_frac_0": {"set": {"FLOOR_FRAC": 0.0}},
    "W6_sp_fail_1": {"set": {"SP_FAIL": 1.0}},
    "W7_no_item_memory": {"switch": "no_item_memory"},
    "S1_check_mem": {"harness": {"workarounds.R30_CHECK_MEM": True}},
    "S2_restudy_labile_1d": {"set": {"R30_LAB_DAYS": 1.0}},
    "S2b_restudy_labile_7d": {"set": {"R30_LAB_DAYS": 7.0}},
    "S3_retrieval_half": {"set": {"R30_RET_HALF": 2.0}},
    "PLANT_labile_005": {"set": {"R30_LAB_DAYS": 0.05}},
}
SINGLES = [v for v in VARIANTS if v not in ("base", "PLANT_labile_005")]


def merge(*names):
    out = {"set": {}, "harness": {}}
    for nm in names:
        v = VARIANTS[nm]
        out["set"].update(v.get("set", {}))
        out["harness"].update(v.get("harness", {}))
        for key in ("switch", "plan"):
            if key in v:
                assert key not in out, f"two {key}s"
                out[key] = v[key]
    return out


# ------------------------------------------------------------------------------------------------ the clone (clone_lab)
# Row 39 (16 Nov): the clone, the job runner, the flags-off bit check and the target side-effect report come from
# lab/clone_lab.py. SCR is the lab directory: head/ and edit/ sit at SCR/head and SCR/edit exactly as before, so _use()
# below (kept for known_answers.py, which imports it) resolves to the same trees.
def _cl():
    sys.path.insert(0, str(WM))
    try:
        from lab import clone_lab as CL
    finally:
        sys.path.remove(str(WM))
    return CL


def lab():
    return _cl().Lab(SCR)


def lab_spec(names):
    """VARIANTS names (one, or several merged) as a clone_lab spec: the same constants, flags, switch and plan change."""
    v = merge(*names)
    out = {}
    if v["set"]:
        out["set"] = v["set"]
    if v["harness"]:
        out["harness"] = v["harness"]
    if "switch" in v:
        out["switch"] = [v["switch"]]
    if "plan" in v:
        assert v["plan"] == "extra_lesson", v["plan"]
        out["plan"] = {"prepend_ops": [{"op": "lesson"}]}
    return out


def bind(L, names):
    """Register the spec under its run name ("A+B" for a combination) and return the name."""
    name = "+".join(names)
    L.add_spec(name, lab_spec(names))
    return name


def design_readout():
    """The READOUT above: design a, schedules RK and A, N 400 (clone_lab.row30_schedules)."""
    CL = _cl()
    return CL.Readout.design("a-spaced-retrieval", n=N_EVAL, schedules=CL.row30_schedules(), name=f"row30-design-a-n{N_EVAL}")


def le_readout_def():
    return _cl().Readout.custom("row30_restudy:le_readout", {"day": 300}, name="row30-LE_d")


def setup():
    L = lab()
    commit = L.freeze(files=FILES)
    L.apply_edits(EDITS, "row30 EDITS (diag/row30_restudy.py)")
    print(f"head/ and edit/ at {commit} in {SCR}")


def _use(tree):
    sys.dont_write_bytecode = True
    root = SCR / tree / WMREL
    for p in list(sys.path):
        if p.startswith(str(WM)) or p in ("", "."):
            sys.path.remove(p)
    sys.path.insert(0, str(root / "emulator"))
    sys.path.insert(0, str(root / "evaluator"))
    sys.path.insert(0, str(root))
    os.chdir(root)
    return root


def _assert_tree(root):
    for name in ("world", "evaluate", "workarounds", "patterns", "explore_selfconcept"):
        m = sys.modules.get(name)
        if m is not None:
            assert Path(m.__file__).resolve().is_relative_to(root), f"{name} loaded from {m.__file__}"


# ------------------------------------------------------------------------------------------------ one readout job
# readout_job, summarise, target_job and le_job run in the caller's process on SCR's trees. Row 30's own commands no
# longer call them (clone_lab's design and targets readouts are the same computation, reproduced bit for bit: lab/repro.py,
# row 39); known_answers.py imports them, so they stay as they were.


def readout_job(tree, variant, seed, spec):
    import numpy as np
    assert seed in SPENT
    root = _use(tree)
    import world as W
    import clean_switches as CS
    import compile as C
    import evaluate as E
    import workarounds as WA
    _assert_tree(root)
    for k, v in spec.get("set", {}).items():
        assert hasattr(W, k), k
        setattr(W, k, type(getattr(W, k))(v))
        assert getattr(W, k) == type(getattr(W, k))(v)
    if spec.get("switch"):
        CS.install(spec["switch"], W)
    for k, v in spec.get("harness", {}).items():
        mod, att = k.split(".")
        m = {"evaluate": E, "workarounds": WA}[mod]
        assert hasattr(m, att), k
        setattr(m, att, v)
    W.N_LEARNERS = N_EVAL
    WA.install_hints_switch(W)
    sp = C.load_spec(root / "evaluator/designs/a-spaced-retrieval.yaml")
    plan_a = C.compile_design(sp, C.load_levers())
    if spec.get("plan") == "extra_lesson":
        for arm in plan_a["arms"]:
            arm["sessions"][0]["ops"].insert(0, {"op": "lesson"})
    plan_rk = copy.deepcopy(plan_a)
    plan_rk["arms"] = [a for a in plan_rk["arms"] if a["name"] in ("massed_practice", "massed_restudy")]
    plan_rk["checks"] = {**plan_rk["checks"], "end_day": 0, "delayed_days": [2, 7, 30]}
    t0 = time.time()
    w = W.build(seed)
    while w.day < plan_a["start"]["day"]:
        W.school_day(w)
    targets = [W.comp(W.MATHS, q) for q in plan_a["start"]["targets"]]
    assert not plan_a["population_settings"].get("above_factor") and not plan_a["population_settings"].get("below_factor")
    res = {}
    for label, plan in (("RK", plan_rk), ("A", plan_a)):
        res[label] = {}
        for arm in plan["arms"]:
            res[label][arm["name"]] = E.run_arm(W, W.branch(w), arm, plan, targets, seed)
    _assert_tree(root)
    return {"tree": tree, "variant": variant, "seed": seed, "spec": spec, "seconds": round(time.time() - t0, 1),
            "res": res}


def summarise(rec):
    """Per schedule, check and arm: mean, learner variance; per arm practice accuracy and completion."""
    import numpy as np
    out = {}
    for label, arms in rec["res"].items():
        out[label] = {}
        for arm, o in arms.items():
            out[label][arm] = {k: [float(np.nanmean(o[k])), float(np.nanvar(o[k]))]
                               for k in o if k.startswith(("immediate", "delayed_", "practice_accuracy", "completion"))}
    return out


def run_variants(runs, workers):
    """runs: lists of VARIANTS names (a combination is several); the design readout on edit/ at SEEDS, through clone_lab
    (resumable, nice 10, a finished record reused only if its spec, readout and clone are the current ones)."""
    L = lab()
    rd = design_readout()
    jobs = [L.job(rd, "edit", bind(L, names), s) for names in runs for s in SEEDS]
    res = L.run(jobs, workers=workers)
    for f in res["failed"]:
        print("FAILED:", f, flush=True)


# ------------------------------------------------------------------------------------------------ readout


def load(tree, variant, seeds):
    """Finished design-readout records in row 30's shape ({"seed", "summary", ...}); clone_lab's stats are a superset of
    summarise()'s keys, computed the same way."""
    L = lab()
    return [{"tree": tree, "variant": variant, "seed": r["seed"], "spec": r["spec"], "seconds": r["seconds"],
             "summary": r["stats"]} for r in L.load(design_readout(), tree, variant, seeds, strict=True)]


def _as_row30(recs):
    return [{"seed": r["seed"], "summary": r["stats"]} for r in recs]


def readout(recs):
    import numpy as np
    keys = {"RK": ["immediate", "delayed_2", "delayed_7", "delayed_30"], "A": ["immediate", "delayed_7", "delayed_30"]}
    out = {"n_seeds": len(recs), "seeds": [r["seed"] for r in recs]}
    for label, ks in keys.items():
        out[label] = {}
        for k in ks:
            d = np.array([r["summary"][label]["massed_restudy"][k][0] - r["summary"][label]["massed_practice"][k][0]
                          for r in recs])
            sd_pool = np.array([np.sqrt((r["summary"][label]["massed_restudy"][k][1]
                                         + r["summary"][label]["massed_practice"][k][1]) / 2) for r in recs])
            se = float(d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 1 else float("nan")
            m = float(d.mean())
            sign = "+" if m > 2 * se else ("-" if m < -2 * se else "0")
            out[label][k] = {"D": m, "se": se, "sign": sign, "g": float(np.mean(d / sd_pool)), "per_seed": d.tolist(),
                             "restudy": float(np.mean([r["summary"][label]["massed_restudy"][k][0] for r in recs])),
                             "retrieval": float(np.mean([r["summary"][label]["massed_practice"][k][0] for r in recs]))}
        out[label]["practice_accuracy"] = float(np.mean([r["summary"][label]["massed_practice"]["practice_accuracy"][0] for r in recs]))
        out[label]["completion"] = float(np.mean([r["summary"][label]["massed_practice"]["completion"][0] for r in recs]))
    rk, a = out["RK"], out["A"]
    long_ok = rk["delayed_7"]["sign"] == "-" and rk["delayed_30"]["sign"] == "-" and a["delayed_30"]["sign"] == "-"
    if long_ok and rk["immediate"]["sign"] in ("+", "0"):
        v = "SIGN PATTERN MET"
    elif long_ok:
        v = "TESTING AHEAD AT DELAYS, NO CROSSOVER"
    else:
        v = "SIGN WRONG AT A DELAY"
    out["verdict"] = v
    g30 = rk["delayed_30"]["g"]
    out["size"] = "SIZE NEAR .5" if -0.8 <= g30 <= -0.25 else "SIZE NOT NEAR .5"
    return out


def change(recs_v, recs_b, label="A", k="delayed_30"):
    import numpy as np
    bs = {r["seed"]: r for r in recs_b}
    d = []
    for r in recs_v:
        b = bs[r["seed"]]
        dv = r["summary"][label]["massed_restudy"][k][0] - r["summary"][label]["massed_practice"][k][0]
        db = b["summary"][label]["massed_restudy"][k][0] - b["summary"][label]["massed_practice"][k][0]
        d.append(dv - db)
    d = np.array(d)
    return {"change": float(d.mean()), "se": float(d.std(ddof=1) / np.sqrt(len(d)))}


def classify(rd, ch):
    if rd["verdict"] in ("SIGN PATTERN MET", "TESTING AHEAD AT DELAYS, NO CROSSOVER"):
        return "CAUSE"
    if ch["change"] < -2 * ch["se"]:
        return "CONTRIBUTOR"
    if ch["change"] > 2 * ch["se"]:
        return "NOT A CAUSE (moves away: restudy further ahead)"
    return "NOT A CAUSE"


# ------------------------------------------------------------------------------------------------ floor


def floor(workers=WORKERS):
    """clone_lab.planted_floor: the null check (flags off, edit/ against head/ by full-output digest, seed 0), then the
    plant at SEEDS, widened once to SEEDS_WIDE if its pattern fails. No size check: the pre-registration above has none."""
    CL = _cl()
    OUT.mkdir(parents=True, exist_ok=True)
    L = lab()
    plant = bind(L, ["PLANT_labile_005"])
    want = lambda r: (r["RK"]["immediate"]["sign"] == "+" and r["RK"]["delayed_7"]["sign"] == "-"  # noqa: E731
                      and r["RK"]["delayed_30"]["sign"] == "-" and r["A"]["delayed_30"]["sign"] == "-")
    fl = CL.planted_floor(L, design_readout(), plant, SEEDS, lambda recs: readout(_as_row30(recs)), want,
                          wide_seeds=SEEDS_WIDE, workers=workers)
    nc = {"head_sha": fl["null"]["head"], "edit_sha": fl["null"]["edit"], "identical": fl["null"]["identical"]}
    rec = {"null": nc, "plant": fl["reading"], "seeds": fl["seeds"], "verdict": fl["verdict"]}
    (OUT / "floor.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(rec["verdict"], json.dumps(nc))


# ------------------------------------------------------------------------------------------------ aggregate


def aggregate(combos=()):
    fl = json.loads((OUT / "floor.json").read_text())
    assert fl["verdict"] == "FLOOR PASS", "floor did not pass: nothing is read"
    base = load("edit", "base", SEEDS)
    out = {"floor": fl["verdict"], "seeds": SEEDS, "n_learners": N_EVAL, "base": readout(base), "variants": {}}
    for v in SINGLES + [c for c in combos]:
        recs = load("edit", v, SEEDS)
        if len(recs) < len(SEEDS):
            continue
        rd = readout(recs)
        ch = change(recs, base)
        ch7 = change(recs, base, "RK", "delayed_7")
        out["variants"][v] = {"readout": rd, "change_A30": ch, "change_RK7": ch7,
                              "class": classify(rd, ch) if v in SINGLES else "combination (exploratory)"}
    (OUT / "ablations.json").write_text(json.dumps(out, indent=1) + "\n")
    rows = [("base", out["base"], None)] + [(k, v["readout"], v) for k, v in out["variants"].items()]
    print(f"{'variant':28s} {'D0':>7s} {'D2':>7s} {'D7':>7s} {'D30':>7s} {'A30':>7s} {'g30':>6s} {'acc':>5s} {'cmp':>5s}  verdict / class")
    for k, r, v in rows:
        rk, a = r["RK"], r["A"]
        print(f"{k:28s} " + " ".join(f"{rk[c]['D']:+.3f}{rk[c]['sign']}" for c in ("immediate", "delayed_2", "delayed_7", "delayed_30"))
              + f" {a['delayed_30']['D']:+.3f}{a['delayed_30']['sign']} {rk['delayed_30']['g']:+.2f} {rk['practice_accuracy']:.2f} {rk['completion']:.2f}  "
              + r["verdict"] + ("" if v is None else f" / {v['class']}"))


# ------------------------------------------------------------------------------------------------ targets (step 4)


def target_job(tree, names, seed):
    import numpy as np
    assert seed in SPENT
    root = _use(tree)
    sys.path.insert(0, str(root / "emulator"))
    import emulator_v2 as V2
    spec = merge(*names) if names else {}
    assert not spec.get("harness") and not spec.get("plan") and not spec.get("switch"), "world-side fixes only"
    ov = [V2.R5, V2.H] + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["SEED"] = str(seed)
    os.environ["TAG"] = f"row30-{tree}-{'+'.join(names) or 'base'}-s{seed}"
    import world as W
    assert W.N_LEARNERS == N_TGT, W.N_LEARNERS
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), k
    import patterns as P
    _assert_tree(root)
    stats = V2.narrow(P, W, seed)
    out = {k: (float(stats[k]) if stats.get(k) is not None else None) for k in V2.PAT_KEYS}
    import explore_selfconcept as X
    _assert_tree(root)
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        X.main()
    f = root / "out" / f"explore-selfconcept-{os.environ['TAG']}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    for k, path in V2.SC_PATHS.items():
        x = d
        for p_ in path:
            x = x[p_]
        if isinstance(x, dict):
            x = x[k]
        out[k] = float(x) if x is not None else None
    return out


def _world_side(names):
    spec = lab_spec(names)
    assert not spec.get("harness") and not spec.get("plan") and not spec.get("switch"), "world-side fixes only"
    return spec


def targets(names, workers=WORKERS):
    """Step 4 by clone_lab.target_side_effects (the 33 C2 keys, N 1500, seeds 0-3, head/ base against edit/ with the
    fix), written in row 30's layout: keys in the readout's order, no band columns (row 30 reported none)."""
    CL = _cl()
    OUT.mkdir(parents=True, exist_ok=True)
    L = lab()
    _world_side(names)
    tag = bind(L, names)
    rt = CL.Readout.targets(N_TGT)
    rep = L.target_side_effects(tag, seeds=(0, 1, 2, 3), readout=rt, bands={}, workers=workers)
    assert rep["seeds"] == [0, 1, 2, 3], rep["seeds"]
    order = list(L.load(rt, "head", "base", [0], strict=True)[0]["stats"])
    rows = {}
    for k in order:
        r = rep["rows"][k]
        sd, dlt = r["head_seed_sd"], r["change"]
        rows[k] = {"head": r["head"], "fix": r["edit"], "change": dlt, "head_seed_sd": sd,
                   "change_over_sd": dlt / sd if sd > 0 else (0.0 if dlt == 0 else float("inf")),
                   "identical": r["identical"]}
    moved = [k for k, r in rows.items() if abs(r["change"]) > r["head_seed_sd"]]
    rec = {"fix": names, "config": "C2 (R5 + H)", "n_learners": N_TGT, "seeds": [0, 1, 2, 3], "rows": rows,
           "moved_beyond_seed_sd": moved, "identical_keys": sum(r["identical"] for r in rows.values()), "n_keys": len(rows),
           "label": "development evidence on spent targets"}
    (OUT / f"targets-{tag}.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(f"{len(moved)} of {len(rows)} keys move by more than one head seed SD: {moved}; identical: {rec['identical_keys']}")


def _le(root, spec, seed):
    import emulator_v2 as V2
    os.environ["OVERRIDE"] = ",".join([V2.R5, V2.H] + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()])
    import world as W
    import patterns as P
    _assert_tree(root)
    w = W.build(seed)
    for _ in range(300):
        W.school_day(w)
    return P.le_transfer(w)["LE_d"]


def le_job(tree, names, seed):
    """Added after the target run (amendment, before reading LE_d): the one report-only key outside the 33 that calls
    W.restudy, LE_d (patterns.le_transfer, run on a branch at school day 300). Simple trajectory: build, school_day to
    day 300, le_transfer; head/ and edit/ through the same procedure, config C2, N 1500."""
    assert seed in SPENT
    root = _use(tree)
    sys.path.insert(0, str(root / "emulator"))
    return _le(root, merge(*names) if names else {}, seed)


def le_readout(root, spec, seed, params):
    """le_job as a clone_lab custom readout (the job process has already been pointed at `root`)."""
    assert not (spec.get("harness") or spec.get("plan") or spec.get("switch") or spec.get("override")), "world-side only"
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))  # emulator.py refuses to import without it
    v = float(_le(root, spec, seed))
    return {"stats": {"LE_d": v}, "digest": _cl().digest({"LE_d": v})}


def le_values(L, names, seeds, workers):
    """LE_d on head/ (base) and on edit/ with the fix, through clone_lab: ({seed: head}, {seed: edit})."""
    rd = le_readout_def()
    jobs = [L.job(rd, "head", "base", s, pythonpath=[HERE]) for s in seeds]
    if names:
        tag = bind(L, names)
        jobs += [L.job(rd, "edit", tag, s, pythonpath=[HERE]) for s in seeds]
    res = L.run(jobs, workers=workers)
    for f in res["failed"]:
        print("FAILED:", f, flush=True)
    h = {r["seed"]: r["stats"]["LE_d"] for r in L.load(rd, "head", "base", seeds, strict=True)}
    e = {r["seed"]: r["stats"]["LE_d"] for r in L.load(rd, "edit", "+".join(names), seeds, strict=True)} if names else {}
    return h, e


def le_report(names, workers=WORKERS):
    """out/row30/targets-LE_d-<fix>.json: LE_d at seeds 0-3, head/ against edit/ with the fix (the amendment's check)."""
    import numpy as np
    _world_side(names)
    seeds = [0, 1, 2, 3]
    hd, ed = le_values(lab(), names, seeds, workers)
    h = np.array([hd[s] for s in seeds])
    e = np.array([ed[s] for s in seeds])
    d = e - h
    rec = {"key": "LE_d", "role": "report-only", "fix": names, "config": "C2 (R5 + H)", "n_learners": N_TGT,
           "seeds": seeds, "procedure": "build, school_day to day 300, patterns.le_transfer (simple trajectory; head/ and "
           "edit/ alike)", "head": h.tolist(), "fix_values": e.tolist(), "head_mean": float(h.mean()),
           "fix_mean": float(e.mean()), "head_seed_sd": float(h.std(ddof=1)), "change": float(d.mean()),
           "change_se": float(d.std(ddof=1) / np.sqrt(len(d))),
           "label": "development evidence on spent targets; amendment after the 33-key run"}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / f"targets-LE_d-{'+'.join(names)}.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(f"LE_d {rec['head_mean']:+.4f} -> {rec['fix_mean']:+.4f} (change {rec['change']:+.4f}, SE {rec['change_se']:.4f})")


# ------------------------------------------------------------------------------------------------ patch


def patch(out=None):
    """clone_lab.export_patch: diff head/ edit/, checked to apply to the frozen commit."""
    out = Path(out) if out else HERE / "row30_fix.patch"
    print(json.dumps(lab().export_patch(out), indent=1))


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd")
    ap.add_argument("args", nargs="*")
    ap.add_argument("--combo", default=None)
    ap.add_argument("--workers", type=int, default=WORKERS)
    a = ap.parse_args(argv)
    if a.cmd == "setup":
        setup()
    elif a.cmd == "floor":
        floor(a.workers)
    elif a.cmd == "run":
        run_variants([[v] for v in (a.args or SINGLES + ["base"])], a.workers)
    elif a.cmd == "combo":  # combo NAME1+NAME2 ...: exploratory combinations, run under the name "A+B"
        run_variants([c.split("+") for c in a.args], a.workers)
    elif a.cmd == "aggregate":
        aggregate(a.args)
    elif a.cmd == "targets":
        targets(a.args, a.workers)
    elif a.cmd == "le":  # le <seed> head|edit [--combo fix]: prints that tree's LE_d
        seed, tree = int(a.args[0]), a.args[1]
        names = [c for c in (a.combo or "").split(",") if c] if tree == "edit" else []
        L, rd = lab(), le_readout_def()
        spec = bind(L, names) if names else "base"
        L.run([L.job(rd, tree, spec, seed, pythonpath=[HERE])], workers=a.workers)
        print(json.dumps({"seed": seed, "tree": tree, "LE_d": L.load(rd, tree, spec, [seed], strict=True)[0]["stats"]["LE_d"]}))
    elif a.cmd == "le-report":  # le-report <fix>: out/row30/targets-LE_d-<fix>.json
        le_report(a.args, a.workers)
    elif a.cmd == "patch":
        patch(a.args[0] if a.args else None)
    else:
        raise SystemExit(a.cmd)


if __name__ == "__main__":
    main()
