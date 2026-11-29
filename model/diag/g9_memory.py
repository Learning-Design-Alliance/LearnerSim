"""
G9: a memory level below the component, as three rival forms, tested on the known-answer battery and row 30's readout
on a CLONE of the simulator (fix-queue rows 46, 52, 53, 56; RIVAL-AUDIT.md gap G9). DEVELOPMENT EVIDENCE ON SPENT
SEEDS AND SPENT TARGETS: nothing here is a flight result, a registration or a calibration, and no constant is
adopted. This docstring is the pre-registration; it was committed before any run.

THE FINDING UNDER TEST. The known-answer battery (diag/known_answers.py, out/known-answers/) showed that what the check
reads (component knowledge theta) forgets nothing at the scale of days to weeks (component half-lives near 195 days),
and that retrieval builds no more durable knowledge than restudy. So the testing effect (B1, row 30), spacing (B2) and
probably pretesting (B7) cannot appear whatever the constants. HYPOTHESIS: one structural addition, a memory level below
the component with its own day-to-week dynamics that the check reads, moves these together.

PINNED FILES ARE NOT EDITED. The machinery is lab/clone_lab.py: `setup` freezes head/ and edit/ at HEAD, applies
diag/known_answers_fix.patch to edit/ (its harness flags R30_NO_QUIT, R30_RESTUDY_EFFORT, R30_RESTUDY_TIME are needed
for the no-quitting configurations; every one of its flags stays off here), then this script's G9 edits (G9_SHARED and
one block per form), each an exact-anchor replacement. Every new flag defaults to off, and off is the HEAD code path.
Scratch: $G9_SCRATCH (default shared/paths scratch_root()/g9), under 500 MB; per-job records are small.
One worker at nice 10, one thread. Seeds: spent only (0-5 for readouts, 0-3 for targets), asserted by clone_lab.

THE LEVEL (shared by every form; G9 = 0 off, 1 F1, 2 F2, 3 F3). Per learner and component, a labile trace: G (the
stored labile gain) and ret (its current retrievability, 0-1). theta holds G x ret, so the check, which reads theta,
reads the level. Gains route into it from: attempt() (short items and composites), restudy(), lessons() (the
curriculum's), case_lesson() and the evaluator's lesson path (workarounds.lesson). Other theta writers (a peer's
explanation, correct_error, discussion, summer use, XFER transfer) stay outside it (durable, as now). Knowledge held
before the switch acts (build) is durable. Each EVENT on a component is one of: a successful retrieval (an attempt whose
answer came by recall, via_recall), a failed retrieval followed by the answer (world practice shows the answer after
every attempt), or a study (restudy, a lesson); guessed, gamed and copied attempts are not events (as for item memory).
  - decay_to (the world's clock): ret falls by the form's law; theta loses G x (ret_old - ret_new) (not below theta0).
  - an event: the form updates its storage; ret is raised by the form's rule, restoring G x (ret_new - ret_old) to
    theta (relearning; capped at the limit L); then the event's own gain dg (from the world's existing gain rule,
    unchanged) is added, G += dg / ret.
  - R, the retrieval strength AT an event: for an attempt, the attempt's own probability of a correct answer p (the
    world's accessibility of the item now); for a study, the noise-free expected correctness of the component,
    1 / (1 + exp(-(ability(theta) - mean item difficulty of the component))) (no draw).
The 195-day component decay still runs on theta after the level's loss (a small double count on the labile part,
documented, not corrected). None of it draws a random number, so the main stream is unchanged when G9 is on until a
changed theta changes a probability.

F1  STORAGE VS RETRIEVAL STRENGTH (new theory of disuse; Bjork & Bjork 1992, "A new theory of disuse and an old theory
    of stimulus fluctuation", in Healy, Kosslyn & Shiffrin (eds), From learning processes to cognitive processes,
    Erlbaum, pp. 35-67: a book chapter, NO DOI). State: storage ss (never falls) and the day of the last event. ret(t) =
    exp(-(t - t_ev) / (T1 (1 + ss))): storage slows the loss of retrieval strength. At an event: ss += A (1 - R), with
    A = A_R for a successful retrieval and A_S for a study or a failed retrieval followed by the answer (a re-exposure:
    study at low retrieval strength); ret -> 1. Retrieval adds more storage than study (A_R > A_S); gains are larger
    when retrieval strength is low (1 - R), which is where spacing acts.
    RULE FOR ITS CONSTANTS (written first; published numbers, judgement in the mapping, labelled):
      Roediger & Karpicke 2006 (10.1111/j.1467-9280.2006.01693.x) Experiment 2, free recall of a prose passage after
      four 5-minute periods: SSSS, SSST, STTT. Recall at 5 min .83, .78, .71; at one week .40, .56, .61 (the one-week
      differences, about 21 and 5 points, are as the learning-wiki claim page quotes Karpicke 2017; the 5-minute values
      are as the article's Figure 2 is commonly reported and were not re-read from the PDF here). Retention over the
      week, f = week / 5 min, read as exp(-7 / tau), tau = T1 (1 + ss). Mapping (judgement): one R&K period = one event;
      the first study of new material is at R = 0; every later period is at R = rbar = .75 (the 5-minute recall level,
      .71-.83); a test period without feedback adds storage only through its successes, rbar (1 - rbar) A_R; a study
      period adds (1 - rbar) A_S. Units: A_S = 1 (storage in units of one first study). Then
        SSSS: ss = 1 + 3 (1 - rbar)          -> T1 = tau_SSSS / (1 + ss)      (T1 about 3.5 days)
        STTT: ss = 1 + 3 rbar (1 - rbar) A_R -> A_R = (tau_STTT / T1 - 2) / (3 rbar (1 - rbar))   (about 20)
      SSST is held out: its predicted tau is printed beside the observed one (a check of the mapping, not a fit).
      The battery's B1 is judged against Rowland 2014 / Adesope 2017, whose estimates include R&K: B1's size is partly
      built in by this rule (flagged; the same circularity as known_answers' kappa).
F2  ACT-R BASE-LEVEL ACTIVATION WITH SPACING-DEPENDENT DECAY (Pavlik & Anderson 2005, 10.1207/s15516709cog0000_14,
    checked against Crossref 16 Nov: title "Practice and Forgetting Effects on Vocabulary Memory: An Activation-Based
    Model of the Spacing Effect", first author Pavlik, 2005). Each event is a presentation j at psychological time t_j
    (seconds; time between days scaled by h). Activation m(t) = ln sum_j (t - t_j)^-d_j, d_j = c exp(m(t_j)) + a (a
    presentation made while activation is high decays fast: the spacing effect). ret(t) = 1 / (1 + exp((tau - m) / s)),
    the model's recall probability, read as the retrievable share of the stored labile gain (judgement). Every event
    kind is a presentation (the 2005 model has no retrieval-vs-study term: F2 predicts spacing, not the testing effect).
    RULE FOR ITS CONSTANTS: the article's fitted values, a = .177, c = .217, tau = -.704, s = .255, h = .025, used
    unchanged. These were recalled, not re-read: the article's host could not be reached from this session (flagged;
    the main session should check them against the paper). Psychological time: t = h x 86400 x calendar day + the
    learner's seconds within the day; each event advances that learner's clock by 15 s (judgement: about one attempt,
    RT_BASE plus RT_PER_ELEM x ~3.7 elements). The newest G9_NMAX = 24 presentations per learner and component are
    kept; beyond that the two oldest are merged into one weighted term (mean time, mean decay, summed weight): an
    approximation needed for the school world's hundreds of presentations.
F3  FSRS STABILITY, the form the world already uses for item memory (Ye, Su & Cao 2022, 10.1145/3534678.3539081; Su et
    al. 2023, 10.1109/TKDE.2023.3251721; both checked against Crossref 16 Nov), extended to the component's labile
    trace so the check reads it. State: stability S (days) and the day of the last event. ret(t) = (1 + F t / S)^-C.
    At an event, update_stability's own rule: success S x grow(p) (S0 if new), grow = 1 + G_STAB S^-S_EXP (exp(R_EFF
    (1 - p)) - 1); failure followed by the answer max(S FAIL_FRAC, FB_S S0) (v7k's feedback rule); study S (1 +
    STUDY_FRAC (grow - 1)) (STUDY_FRAC S0 if new), grow at R. ret -> 1 (FSRS: a review restores retrievability).
    RULE FOR ITS CONSTANTS: the world's own item-memory constants (FSRS_C, FSRS_F, S0, G_STAB, S_EXP, R_EFF,
    FAIL_FRAC, STUDY_FRAC, FB_S) unchanged. (Mozer et al. 2009's MCM, a NeurIPS paper with no DOI, is the named
    multiscale alternative; not built: F3 is the smaller extension of what the world already has.)
Not run as a form: TWO_STORE (v7i, a labile store with daily consolidation, switched off in v7j): it ages only through
school_day's day_start/day_end, so the evaluator's delayed checks (decay_to on a branch) never see it (a harness gap,
recorded, not tested here).

READOUTS (all on edit/, seeds 0-5, N 400):
  BAT  the known-answer battery: known_answers.py's SPECS and CONTRASTS reused unchanged (B1-B8; B9 is excluded: the
       fact engine never reads `order` and calls neither attempt() nor restudy(), so no form can move it, row 57).
  R30  row 30's readout: design a's massed retrieval and massed restudy arms checked at 0, 2, 7 and 30 days (RK), then
       design a as written (A); R.readout's sign-pattern verdict; RK g at 7 days with z from g .5 (as known_answers).
CONFIGURATIONS: C0 (HEAD at defaults), C0q (no quitting in the design: the published dose delivered), and per form
Fn = C0 + G9 n, Fnq = C0q + G9 n. Row 30 also on FIXH (no quitting, restudy pays effort and takes time; known_answers'
design-fault fixes) and Fnh = FIXH + G9 n.

FLOORS (no form's number is read unless they pass):
  N0  null: every flag off, edit/ reproduces head/ bit for bit (clone_lab digest of the full output) on BAT, R30 and the
      33-target readout, seed 0.
  P1  planted form: F1 with T1 .05 days, A_S 0, A_R 1e4, no quitting (restudied and lesson-only gains vanish within a
      day, retrieved ones last): B1 (retrieval - restudy at 7 days) must read "+" at 2 seed SE, and its effect must be
      at least twice its seed SE (clone_lab.plant_visible); else "FLOOR FAIL: NOT READ" / "PLANT TOO SMALL: NOT READ".

REPORTING (PLAYBOOK 12.5: uncertainties carried, not gates). Per configuration and contrast: D and g with 95% intervals
(t over seeds), P(expected sign) (for a null P(|g| <= .2)), z from the published size (known_answers.PUBLISHED: value,
spread, widening, each labelled), and known_answers' verdict string beside them. Per form against its reference (Fn vs
C0, Fnq vs C0q): the paired change in g per contrast with its seed SE, and its DIRECTION ("toward" the expected sign by
more than 2 SE of the paired change, "away", or "no clear move"; for a null, toward = |g| falls). GAP MEASURES (fixed
here): Z = sum of |z| over the contrasts with a published size (B1, B2, B3, B4, B5); W = sum of (1 - P(expected)) over
B1, B2, B3, B4, B5, B6_novice, B6_reversal, B7, B8. Form verdicts:
  "NARROWS THE GAP" (Z and W both fall against the reference), "WIDENS THE GAP" (both rise), "MIXED";
  hypothesis: "ONE LEVEL MOVES B1, B2, B7 TOGETHER" if each moves toward its expected sign, else "PARTIAL: <moved>";
  collateral: "NULLS HOLD" if B3 and B4 still pass (|g| <= .2) and B8 is not "+", else "COLLATERAL: <list>".
  Row 30: R.readout's verdict, and "ROW 30 MOVES TOWARD" if RK D at 7 days falls by more than 2 paired SE.
The form that narrows the gap most is the one with the largest fall in Z (W beside it). Every number is development
evidence; the constants of F1-F3 are candidates with wide priors, not adopted or refused.

SIDE EFFECTS: clone_lab.target_side_effects on the 33 C2 targets (head base vs edit Fn, seeds 0-3, N 1500), every key
moved beyond one head seed SD named with its sign and band direction. The level changes attempt(), restudy(), lessons(),
case_lesson() and decay_to(), which every statistic of a world built with G9 on calls, so every report-only key (LE_d,
P9_testing, the fact paradigms) is a caller; they are listed by a search of the callers and not run here. A form that
fixes the battery but moves tuned targets is reported as how much re-tuning it implies (keys moved, keys moved away
from or out of their band), not refused.

    python3 diag/g9_memory.py rule       # print the constants each rule gives (no simulation)
    python3 diag/g9_memory.py setup      # freeze the clone, apply known_answers_fix.patch and the G9 edits
    python3 diag/g9_memory.py floor      # N0, P1 -> out/g9/floor.json
    python3 diag/g9_memory.py battery    # BAT for C0, C0q, Fn, Fnq -> out/g9/battery.json
    python3 diag/g9_memory.py row30      # R30 -> out/g9/row30.json
    python3 diag/g9_memory.py targets    # side effects -> out/g9/targets-Fn.json
    python3 diag/g9_memory.py patch      # diag/g9_F1.patch, g9_F2.patch, g9_F3.patch (each applies to HEAD alone)
    python3 diag/g9_memory.py report     # out/g9/report.json (graded tables, gap measures, verdicts)

RUNNER FIX (16 Nov, after the first floor attempt failed to start and before any number was read): clone_lab's
null_check passes no import path, so the battery readout's job could not import this module; the floor now runs the
null-check jobs itself with the import path (same jobs, same digest comparison). The default scratch is shared/paths'
scratch_root()/g9 (a repo check refused a hard-coded session path).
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
from clone_lab import Lab, Readout, row30_schedules, plant_visible, WMREL as _W  # noqa: E402
sys.path.remove(str(WM / "lab"))
assert _W == WMREL
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))
SCR = Path(os.environ.get("G9_SCRATCH") or (_paths.scratch_root() / "g9"))
OUT = HERE / "out" / "g9"
SEEDS = [0, 1, 2, 3, 4, 5]
WORKERS = 1
PYPATH = [str(HERE), str(WM / "lab")]

# ------------------------------------------------------------------------------------------------ the rules
RK2 = {"SSSS": (0.83, 0.40), "SSST": (0.78, 0.56), "STTT": (0.71, 0.61)}  # R&K 2006 Exp 2: (5 min, 1 week)
RBAR = 0.75


def f1_rule():
    tau = {c: 7.0 / -math.log(w / m) for c, (m, w) in RK2.items()}
    ss_ssss = 1 + 3 * (1 - RBAR)
    t1 = tau["SSSS"] / (1 + ss_ssss)
    a_r = (tau["STTT"] / t1 - 2) / (3 * RBAR * (1 - RBAR))
    ss_ssst = 1 + 2 * (1 - RBAR) + RBAR * (1 - RBAR) * a_r
    return {"T1": t1, "A_S": 1.0, "A_R": a_r, "rbar": RBAR, "tau_obs": tau,
            "SSST_held_out": {"tau_pred": t1 * (1 + ss_ssst), "tau_obs": tau["SSST"]}}


F1 = f1_rule()
F2 = {"a": 0.177, "c": 0.217, "tau": -0.704, "s": 0.255, "h": 0.025, "ev_s": 15.0, "nmax": 24}

# ------------------------------------------------------------------------------------------------ the clone edits
G9_CONST = (
    "# G9 (diag/g9_memory.py; NOT REGISTERED, default 0 = off = HEAD): a memory level below the component. Per learner and\n"
    "# component a labile trace, G (stored labile gain) and ret (its retrievability); theta holds G x ret, so every reader\n"
    "# of theta (the check included) reads it. 1 F1 storage vs retrieval strength (Bjork & Bjork 1992), 2 F2 ACT-R\n"
    "# activation (Pavlik & Anderson 2005), 3 F3 FSRS stability (the item-memory rule, at the component). No draws.\n"
    "G9 = 0\n"
    f"G9_T1, G9_AS, G9_AR = {F1['T1']!r}, {F1['A_S']!r}, {F1['A_R']!r}  # F1: rule from Roediger & Karpicke 2006 Exp 2\n"
    f"G9_A, G9_C, G9_TAU, G9_S, G9_H = {F2['a']}, {F2['c']}, {F2['tau']}, {F2['s']}, {F2['h']}  # F2: Pavlik & Anderson 2005\n"
    f"G9_EV_S, G9_NMAX = {F2['ev_s']}, {F2['nmax']}  # F2: seconds per event (judgement); presentations kept (approximation)\n")

G9_SHARED = [
    ("world.py", "GOAL_SCALE = 0.3  # v5b2", G9_CONST + "GOAL_SCALE = 0.3  # v5b2"),
    ("world.py",
     "    if MEM_FLOOR or MEM_INTF:\n        _mem_decay(w, cal, used, t_prev, t_now)\n",
     "    if G9:\n        _g9_decay(w, cal)\n"
     "    if MEM_FLOOR or MEM_INTF:\n        _mem_decay(w, cal, used, t_prev, t_now)\n"),
    ("world.py",
     "            w.theta[i, k] += g * np.maximum(0, 1 - w.theta[i, k] / L[i, k])\n",
     "            g9_dg = g * np.maximum(0, 1 - w.theta[i, k] / L[i, k])\n"
     "            w.theta[i, k] += g9_dg\n"),
    ("world.py",
     "            w.prac_n[ir, kr] += 1\n",
     "            w.prac_n[ir, kr] += 1\n"
     "            if G9:  # the level: retrieval events (not guessed, gamed or copied), then this attempt's gains\n"
     "                ev = r & ~guess[is_short]\n"
     "                _g9_event(w, i[ev], k[ev], via_recall[is_short][ev].astype(int), p[is_short][ev], cal)\n"
     "                _g9_add(w, i, k, g9_dg)\n"
     "                _g9_tick(w, i, cal)\n"),
    ("world.py",
     "            w.theta[np.ix_(i, comps)] = th + 0.7 * gain[m][:, None] * mult * np.maximum(0, 1 - th / Lm)\n",
     "            w.theta[np.ix_(i, comps)] = th + 0.7 * gain[m][:, None] * mult * np.maximum(0, 1 - th / Lm)\n"
     "            if G9:\n"
     "                ev = retr[m] & ~guess[m]\n"
     "                for c_, kc in enumerate(comps):\n"
     "                    _g9_event(w, i[ev], np.full(ev.sum(), kc), y[m][ev].astype(int), p[m][ev], cal)\n"
     "                    _g9_add(w, i, np.full(len(i), kc), w.theta[i, kc] - th[:, c_])\n"
     "                _g9_tick(w, i, cal)\n"),
    ("world.py",
     "apply_overrides(globals())\nif STATE_HL_SHORT",
     "# ---- G9: the shared level (diag/g9_memory.py)\n"
     "def _g9_init(w: World):\n"
     "    if getattr(w, 'g9_G', None) is not None:\n"
     "        return\n"
     "    if TWO_STORE or MEM_FLOOR or MEM_INTF or MEM_SAV:\n"
     "        raise NotImplementedError('G9 is built on the one-store decay without the memory rivals')\n"
     "    n, kk = w.theta.shape\n"
     "    w.g9_G, w.g9_ret = np.zeros((n, kk)), np.ones((n, kk))\n"
     "    w.g9_clk, w.g9_cday = np.zeros(n), np.full(n, -1)\n"
     "    w.g9_dbar = w.delta_item[:K * ITEMS_PER_COMP].reshape(K, ITEMS_PER_COMP).mean(1)\n"
     "    _G9_FORMS[G9]['init'](w)\n"
     "\n"
     "\n"
     "def _g9_tick(w: World, i, cal):\n"
     "    \"\"\"Each learner's seconds within the day (F2's psychological time); reset on a new day.\"\"\"\n"
     "    i = np.unique(i)\n"
     "    new = w.g9_cday[i] != cal\n"
     "    w.g9_clk[i[new]] = 0.0\n"
     "    w.g9_cday[i] = cal\n"
     "    w.g9_clk[i] += G9_EV_S\n"
     "\n"
     "\n"
     "def _g9_set_ret(w: World, i, k, new):\n"
     "    \"\"\"Move ret to new, moving theta by G x the change (a rise is capped at the limit; a fall stops at theta0).\"\"\"\n"
     "    d = w.g9_G[i, k] * (new - w.g9_ret[i, k])\n"
     "    th = w.theta[i, k]\n"
     "    w.theta[i, k] = np.where(d >= 0, th + np.minimum(d, np.maximum(w.limit()[i, k] - th, 0)),\n"
     "                             np.maximum(th + d, np.minimum(th, w.theta0[i, k])))\n"
     "    w.g9_ret[i, k] = new\n"
     "\n"
     "\n"
     "def _g9_event(w: World, i, k, kind, R, cal):\n"
     "    \"\"\"kind 1 successful retrieval, 0 failed retrieval followed by the answer, 2 study; R retrieval strength.\"\"\"\n"
     "    if not len(i):\n"
     "        return\n"
     "    _g9_init(w)\n"
     "    _g9_set_ret(w, i, k, _G9_FORMS[G9]['event'](w, i, k, np.asarray(kind), np.asarray(R, float), cal))\n"
     "\n"
     "\n"
     "def _g9_add(w: World, i, k, dg):\n"
     "    up = dg > 0\n"
     "    if up.any():\n"
     "        _g9_init(w)\n"
     "        i, k = i[up], k[up]\n"
     "        w.g9_G[i, k] += dg[up] / np.maximum(w.g9_ret[i, k], 1e-6)\n"
     "\n"
     "\n"
     "def _g9_decay(w: World, cal):\n"
     "    if getattr(w, 'g9_G', None) is None:\n"
     "        return\n"
     "    i, k = np.nonzero(w.g9_G > 0)\n"
     "    if len(i):\n"
     "        _g9_set_ret(w, i, k, np.minimum(w.g9_ret[i, k], _G9_FORMS[G9]['ret'](w, i, k, cal)))\n"
     "\n"
     "\n"
     "def _g9_study(w: World, th0):\n"
     "    \"\"\"After a study (lesson, restudy): an event at the component's expected correctness, then its gains.\"\"\"\n"
     "    dg = w.theta - th0\n"
     "    i, k = np.nonzero(dg > 0)\n"
     "    if not len(i):\n"
     "        return\n"
     "    _g9_init(w)\n"
     "    R = 1 / (1 + np.exp(-(ability(th0[i, k]) - w.g9_dbar[k])))\n"
     "    cal = calendar(w.day)\n"
     "    _g9_event(w, i, k, np.full(len(i), 2), R, cal)\n"
     "    _g9_add(w, i, k, dg[i, k])\n"
     "    _g9_tick(w, i, cal)\n"
     "\n"
     "\n"
     "def _g9_wrap(fn):\n"
     "    def wrapped(w: World, *a, **k):\n"
     "        if not G9:\n"
     "            return fn(w, *a, **k)\n"
     "        th0 = w.theta.copy()\n"
     "        r = fn(w, *a, **k)\n"
     "        _g9_study(w, th0)\n"
     "        return r\n"
     "    wrapped.__name__, wrapped.__doc__ = fn.__name__, fn.__doc__\n"
     "    return wrapped\n"
     "\n"
     "\n"
     "lessons, case_lesson, restudy = _g9_wrap(lessons), _g9_wrap(case_lesson), _g9_wrap(restudy)  # noqa: F811\n"
     "_G9_FORMS = {}\n"
     "# ---- G9 forms\n"
     "\n"
     "\n"
     "apply_overrides(globals())\nif STATE_HL_SHORT"),
    ("evaluator/workarounds.py",
     "    if W.MEM_SAV or W.MEM_INTF:\n        W._mem_gain(w, th0, pk0)",
     "    if W.MEM_SAV or W.MEM_INTF:\n        W._mem_gain(w, th0, pk0)\n"
     "    if getattr(W, 'G9', 0):  # diag/g9_memory.py: the lesson's gains enter the level below the component\n"
     "        W._g9_study(w, th0)"),
]

FORM_ANCHOR = "# ---- G9 forms\n"
G9_FORMS = {
    1: ("# F1: storage vs retrieval strength (Bjork & Bjork 1992; constants by diag/g9_memory.py's rule)\n"
        "def _g9_f1_init(w):\n"
        "    w.g9_ss, w.g9_tev = np.zeros_like(w.theta), np.zeros_like(w.theta)\n"
        "\n"
        "\n"
        "def _g9_f1_ret(w, i, k, cal):\n"
        "    return np.exp(-np.maximum(cal - w.g9_tev[i, k], 0) / (G9_T1 * (1 + w.g9_ss[i, k])))\n"
        "\n"
        "\n"
        "def _g9_f1_event(w, i, k, kind, R, cal):\n"
        "    np.add.at(w.g9_ss, (i, k), np.where(kind == 1, G9_AR, G9_AS) * np.clip(1 - R, 0, 1))\n"
        "    w.g9_tev[i, k] = cal\n"
        "    return np.ones(len(i))\n"
        "\n"
        "\n"
        "_G9_FORMS[1] = {'init': _g9_f1_init, 'ret': _g9_f1_ret, 'event': _g9_f1_event}\n"),
    2: ("# F2: ACT-R base-level activation with spacing-dependent decay (Pavlik & Anderson 2005)\n"
        "def _g9_f2_init(w):\n"
        "    n, kk = w.theta.shape\n"
        "    w.g9_tj, w.g9_dj = np.zeros((n, kk, G9_NMAX)), np.zeros((n, kk, G9_NMAX), np.float32)\n"
        "    w.g9_wj, w.g9_nj = np.zeros((n, kk, G9_NMAX), np.float32), np.zeros((n, kk), np.int16)\n"
        "\n"
        "\n"
        "def _g9_f2_m(w, i, k, t):\n"
        "    wj = w.g9_wj[i, k].astype(float)\n"
        "    lag = np.maximum(np.asarray(t, float)[:, None] - w.g9_tj[i, k], 1.0)\n"
        "    s = (wj * lag ** -w.g9_dj[i, k].astype(float)).sum(1)\n"
        "    with np.errstate(divide='ignore'):\n"
        "        return np.where(s > 0, np.log(np.maximum(s, 1e-300)), -np.inf)\n"
        "\n"
        "\n"
        "def _g9_f2_p(m):\n"
        "    with np.errstate(over='ignore'):\n"
        "        return 1 / (1 + np.exp((G9_TAU - m) / G9_S))\n"
        "\n"
        "\n"
        "def _g9_f2_ret(w, i, k, cal):\n"
        "    return _g9_f2_p(_g9_f2_m(w, i, k, np.full(len(i), G9_H * 86400.0 * cal)))\n"
        "\n"
        "\n"
        "def _g9_f2_event(w, i, k, kind, R, cal):\n"
        "    clk = np.where(w.g9_cday[i] == cal, w.g9_clk[i], 0.0)\n"
        "    t = G9_H * 86400.0 * cal + clk\n"
        "    m = _g9_f2_m(w, i, k, t)\n"
        "    d = G9_C * np.exp(m) + G9_A\n"
        "    full = w.g9_nj[i, k] >= G9_NMAX\n"
        "    if full.any():  # merge the two oldest presentations into one weighted term\n"
        "        fi, fk = i[full], k[full]\n"
        "        w0, w1 = w.g9_wj[fi, fk, 0].astype(float), w.g9_wj[fi, fk, 1].astype(float)\n"
        "        tm = (w0 * w.g9_tj[fi, fk, 0] + w1 * w.g9_tj[fi, fk, 1]) / (w0 + w1)\n"
        "        dm = (w0 * w.g9_dj[fi, fk, 0] + w1 * w.g9_dj[fi, fk, 1]) / (w0 + w1)\n"
        "        for a_ in (w.g9_tj, w.g9_dj, w.g9_wj):\n"
        "            a_[fi, fk, 1:-1] = a_[fi, fk, 2:]\n"
        "            a_[fi, fk, -1] = 0\n"
        "        w.g9_tj[fi, fk, 0], w.g9_dj[fi, fk, 0], w.g9_wj[fi, fk, 0] = tm, dm, w0 + w1\n"
        "        w.g9_nj[fi, fk] -= 1\n"
        "    j = w.g9_nj[i, k].astype(int)\n"
        "    w.g9_tj[i, k, j], w.g9_dj[i, k, j], w.g9_wj[i, k, j] = t, d, 1.0\n"
        "    w.g9_nj[i, k] += 1\n"
        "    return _g9_f2_p(_g9_f2_m(w, i, k, t + 1.0))\n"
        "\n"
        "\n"
        "_G9_FORMS[2] = {'init': _g9_f2_init, 'ret': _g9_f2_ret, 'event': _g9_f2_event}\n"),
    3: ("# F3: FSRS stability at the component (the item-memory rule and constants, update_stability)\n"
        "def _g9_f3_init(w):\n"
        "    w.g9_S, w.g9_tev = np.zeros_like(w.theta), np.zeros_like(w.theta)\n"
        "\n"
        "\n"
        "def _g9_f3_ret(w, i, k, cal):\n"
        "    return retrievability(w.g9_S[i, k], cal - w.g9_tev[i, k])\n"
        "\n"
        "\n"
        "def _g9_f3_event(w, i, k, kind, R, cal):\n"
        "    S = w.g9_S[i, k]\n"
        "    grow = 1 + G_STAB * np.maximum(S, 1e-6) ** -S_EXP * (np.exp(R_EFF * (1 - R)) - 1)\n"
        "    ok = np.where(S > 0, S * grow, S0)\n"
        "    fail = np.maximum(S * FAIL_FRAC, FB_S * S0)\n"
        "    study = np.where(S > 0, S * (1 + STUDY_FRAC * (grow - 1)), STUDY_FRAC * S0)\n"
        "    w.g9_S[i, k] = np.minimum(np.select([kind == 1, kind == 0], [ok, fail], study), HALF_MAX)\n"
        "    w.g9_tev[i, k] = cal\n"
        "    return np.ones(len(i))\n"
        "\n"
        "\n"
        "_G9_FORMS[3] = {'init': _g9_f3_init, 'ret': _g9_f3_ret, 'event': _g9_f3_event}\n"),
}


def form_edits(forms):
    """The shared edits plus the given forms' blocks (each inserted before the forms anchor, which stays unique)."""
    return G9_SHARED + [("world.py", FORM_ANCHOR, FORM_ANCHOR + G9_FORMS[f] + "\n\n") for f in forms]


# ------------------------------------------------------------------------------------------------ specs
NOQ = {"evaluate.R30_NO_QUIT": True}
FIXH = {"evaluate.R30_NO_QUIT": True, "evaluate.R30_RESTUDY_EFFORT": True, "evaluate.R30_RESTUDY_TIME": True}
SPECS = {"C0q": {"harness": dict(NOQ)}, "FIXH": {"harness": dict(FIXH)},
         "PLANT": {"set": {"G9": 1, "G9_T1": 0.05, "G9_AS": 0.0, "G9_AR": 1e4}, "harness": dict(NOQ)}}
for _f in (1, 2, 3):
    SPECS[f"F{_f}"] = {"set": {"G9": _f}}
    SPECS[f"F{_f}q"] = {"set": {"G9": _f}, "harness": dict(NOQ)}
    SPECS[f"F{_f}h"] = {"set": {"G9": _f}, "harness": dict(FIXH)}
BAT_CFGS = ["base", "C0q", "F1", "F1q", "F2", "F2q", "F3", "F3q"]
R30_CFGS = ["base", "FIXH", "F1", "F2", "F3", "F1h", "F2h", "F3h"]
REF = {"F1": "base", "F2": "base", "F3": "base", "F1q": "C0q", "F2q": "C0q", "F3q": "C0q",
       "F1h": "FIXH", "F2h": "FIXH", "F3h": "FIXH"}
RD_BAT = Readout.custom("g9_memory:battery_readout", {"n": 400}, name="ka-battery-n400")
RD_R30 = Readout.design("a-spaced-retrieval", n=400, schedules=row30_schedules(), name="row30-n400")
RD_TGT = Readout.targets()


def lab():
    return Lab(SCR / "lab")


# ------------------------------------------------------------------------------------------------ job side
def battery_readout(root, spec, seed, params):
    """known_answers.battery_job's body on the clone_lab tree (B1-B8; B9 excluded)."""
    import numpy as np
    import importlib
    import clone_lab as CL
    KA = importlib.import_module("known_answers")
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    CL._assert_tree(root)
    CL._apply_spec(W, {"evaluate": E, "workarounds": WA, "world": W}, spec)
    W.N_LEARNERS = int(params.get("n", 400))
    WA.install_hints_switch(W)
    levers = C.load_levers()
    plans = {k: C.compile_design(v, levers) for k, v in KA.SPECS.items() if k != "B9"}
    starts = {p["start"]["day"] for p in plans.values()}
    assert len(starts) == 1, starts
    start = starts.pop()
    w = W.build(seed)
    while w.day < start:
        W.school_day(w)
    masks = E.group_masks(W, w, "all")
    res = {}
    for key, plan in plans.items():
        targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
        res[key] = {a["name"]: E.run_arm(W, W.branch(w), a, plan, targets, seed) for a in plan["arms"]}
    CL._assert_tree(root)
    rec = {"masks": {k: np.asarray(v).tolist() for k, v in masks.items()}, "res": res}
    return {"stats": KA.summarise_battery(rec), "digest": CL.digest(res)}


# ------------------------------------------------------------------------------------------------ driver
def _ka():
    sys.path.insert(0, str(HERE))
    import known_answers as KA
    import row30_restudy as R
    return KA, R


def setup():
    L = lab()
    sha = L.freeze()
    L.apply_patch(HERE / "known_answers_fix.patch", label="known_answers_fix.patch (flags off)")
    L.apply_edits(form_edits([1, 2, 3]), label="g9 shared + F1 F2 F3")
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def recs(L, rd, cfg, seeds=SEEDS):
    tree = "head" if cfg == "head" else "edit"
    return [{"seed": r["seed"], "summary": r["stats"]} for r in L.load(rd, tree, "base" if cfg == "head" else cfg, seeds)]


def floor():
    KA, R = _ka()
    L = lab()
    OUT.mkdir(parents=True, exist_ok=True)
    out = {"null": {}}
    for rd in (RD_BAT, RD_R30, RD_TGT):  # clone_lab.null_check, with the custom readout's import path
        L.run([L.job(rd, t, "base", 0, pythonpath=PYPATH) for t in ("head", "edit")], workers=WORKERS)
        h, e = (L.load(rd, t, "base", [0]) for t in ("head", "edit"))
        assert h and e, "null-check jobs failed"
        out["null"][rd.name] = {"head": h[0]["digest"], "edit": e[0]["digest"], "identical": h[0]["digest"] == e[0]["digest"]}
    L.run([L.job(RD_BAT, "edit", "PLANT", s, pythonpath=PYPATH) for s in SEEDS], workers=WORKERS)
    b1 = KA.contrast(recs(L, RD_BAT, "PLANT"), KA.CONTRASTS[0])
    vis = plant_visible(b1["D"], b1["se"])
    ok = all(v["identical"] for v in out["null"].values())
    out["P1"] = {"B1": b1, "visible": vis}
    out["verdict"] = ("FLOOR FAIL: NOT READ" if not ok else "PLANT TOO SMALL: NOT READ" if not vis
                      else "FLOOR PASS" if b1["sign"] == "+" else "FLOOR FAIL: NOT READ")
    (OUT / "floor.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: v["identical"] for k, v in out["null"].items()}), out["verdict"],
          f"B1 plant D {b1['D']:+.3f} se {b1['se']:.3f} g {b1['g']:+.2f}")


def _floor_ok():
    fl = json.loads((OUT / "floor.json").read_text())
    assert fl["verdict"] == "FLOOR PASS", "floor did not pass: nothing is read"


def battery(cfgs=None):
    _floor_ok()
    L = lab()
    cfgs = cfgs or BAT_CFGS
    L.run([L.job(RD_BAT, "edit", c, s, pythonpath=PYPATH) for c in cfgs for s in SEEDS], workers=WORKERS)
    print("battery jobs done")


def row30(cfgs=None):
    _floor_ok()
    L = lab()
    cfgs = cfgs or R30_CFGS
    L.run([L.job(RD_R30, "edit", c, s) for c in cfgs for s in SEEDS], workers=WORKERS)
    print("row 30 jobs done")


def targets(forms=("F1", "F2", "F3")):
    _floor_ok()
    L = lab()
    for f in forms:
        rep = L.target_side_effects(f, workers=WORKERS)
        (OUT / f"targets-{f}.json").write_text(json.dumps(rep, indent=1) + "\n")
        print(f, "moved:", rep["moved_beyond_seed_sd"], "away:", rep["moved_away_from_band"],
              "identical", rep["identical_keys"], "of", rep["n_keys"])


def patch():
    """One patch per form (shared level + that form), built on a fresh HEAD copy, each checked to apply to HEAD."""
    import tempfile
    out = {}
    for f in (1, 2, 3):
        with tempfile.TemporaryDirectory(dir=SCR) as td:
            L = Lab(Path(td) / "p")
            L.freeze(files=[f"{WMREL}/world.py", f"{WMREL}/evaluator/workarounds.py"])
            L.apply_edits(form_edits([f]), label=f"g9 F{f}")
            out[f"F{f}"] = L.export_patch(HERE / f"g9_F{f}.patch")
    (OUT / "patches.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({k: (v["applies_to_frozen_commit"], v["moved_since_freeze"]) for k, v in out.items()}))


# ------------------------------------------------------------------------------------------------ report
JUDGED = ["B1", "B2", "B3", "B4", "B5", "B6_novice", "B6_reversal", "B7", "B8"]
SIZED = ["B1", "B2", "B3", "B4", "B5"]


def report():
    import numpy as np
    KA, R = _ka()
    L = lab()
    fl = json.loads((OUT / "floor.json").read_text())
    rep = {"label": "development evidence on spent seeds and targets; graded per PLAYBOOK 12.5",
           "floor": fl["verdict"], "rules": {"F1": F1, "F2": F2, "F3": "world item-memory constants"},
           "battery": {}, "moves": {}, "gap": {}, "verdicts": {}, "row30": {}}
    tab = {}
    for cfg in BAT_CFGS:
        rr = recs(L, RD_BAT, cfg)
        if len(rr) < len(SEEDS):
            continue
        tab[cfg] = {}
        for c in KA.CONTRASTS:
            if c[1] == "B9":
                continue
            r = KA.contrast(rr, c)
            u = KA.unc(r["D"], r["se"], r["g"], r["se_g"], r["n_seeds"], c[6], KA.PUBLISHED.get(c[0]))
            u.update({"verdict": r["verdict"], "sign": r["sign"], "per_seed_g": None, "per_seed": r["per_seed"]})
            tab[cfg][c[0]] = u
    rep["battery"] = tab
    for cfg, ref in REF.items():
        if cfg not in tab or ref not in tab:
            continue
        mv = {}
        for c in KA.CONTRASTS:
            cid, exp = c[0], c[6]
            if cid not in JUDGED:
                continue
            a, b = tab[cfg][cid], tab[ref][cid]
            d = np.array(a["per_seed"]) - np.array(b["per_seed"])
            se = float(d.std(ddof=1) / np.sqrt(len(d)))
            ch = float(d.mean())
            if exp == "null":
                dirn = "toward" if abs(a["g"]) < abs(b["g"]) and abs(ch) > 2 * se else (
                    "away" if abs(a["g"]) > abs(b["g"]) and abs(ch) > 2 * se else "no clear move")
            else:
                s = 1 if exp == "+" else -1
                dirn = "toward" if s * ch > 2 * se else ("away" if s * ch < -2 * se else "no clear move")
            mv[cid] = {"change_D": ch, "se": se, "g_ref": b["g"], "g": a["g"], "direction": dirn}
        rep["moves"][cfg] = mv
        Z = {x: sum(abs(tab[x][c]["z_from_published"]) for c in SIZED) for x in (cfg, ref)}
        Wm = {x: sum(1 - tab[x][c]["p_expected"] for c in JUDGED) for x in (cfg, ref)}
        rep["gap"][cfg] = {"Z": Z[cfg], "Z_ref": Z[ref], "W": Wm[cfg], "W_ref": Wm[ref], "ref": ref}
        gv = ("NARROWS THE GAP" if Z[cfg] < Z[ref] and Wm[cfg] < Wm[ref] else
              "WIDENS THE GAP" if Z[cfg] > Z[ref] and Wm[cfg] > Wm[ref] else "MIXED")
        moved = [c for c in ("B1", "B2", "B7") if mv[c]["direction"] == "toward"]
        hv = "ONE LEVEL MOVES B1, B2, B7 TOGETHER" if len(moved) == 3 else f"PARTIAL: {', '.join(moved) or 'none'}"
        col = [c for c in ("B3", "B4") if tab[cfg][c]["verdict"] != "PASS"] + (
            ["B8"] if tab[cfg]["B8"]["verdict"] != "PASS" else [])
        cv = "NULLS HOLD" if not col else f"COLLATERAL: {', '.join(col)}"
        rep["verdicts"][cfg] = {"gap": gv, "hypothesis": hv, "collateral": cv}
    pub = KA.PUBLISHED["B1"]
    pubrk = (-pub[0], pub[1], pub[2], pub[3] + "; oriented restudy - retrieval")
    r30 = {}
    for cfg in R30_CFGS:
        rr = recs(L, RD_R30, cfg)
        if len(rr) < len(SEEDS):
            continue
        rd = R.readout(rr)
        x = rd["RK"]["delayed_7"]
        se_g = abs(x["se"] * x["g"] / x["D"]) if x["D"] else float("nan")
        u = KA.unc(x["D"], x["se"], x["g"], se_g, len(rr), "-", pubrk)
        r30[cfg] = {"readout": rd, "verdict": rd["verdict"], "RK7": u, "recs": rr}
    for cfg, e in r30.items():
        ref = REF.get(cfg)
        if ref and ref in r30:
            c = KA.paired(e["recs"], r30[ref]["recs"], "RK", "D", "delayed_7")
            e["change_RK7"] = c
            e["row30_move"] = ("ROW 30 MOVES TOWARD" if c["change"] < -2 * c["se"] else
                               "ROW 30 MOVES AWAY" if c["change"] > 2 * c["se"] else "ROW 30 NO CLEAR MOVE")
    for e in r30.values():
        e.pop("recs")
    rep["row30"] = r30
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    for cfg, t in tab.items():
        print(f"--- {cfg}")
        for cid, u in t.items():
            z = f" z {u['z_from_published']:+.2f}" if "z_from_published" in u else ""
            print(f"  {cid:12s} g {u['g']:+.2f} [{u['g_95'][0]:+.2f},{u['g_95'][1]:+.2f}] P {u['p_expected']:.2f}{z} {u['verdict']}")
    for cfg, g in rep["gap"].items():
        print(cfg, f"Z {g['Z']:.2f} (ref {g['Z_ref']:.2f}) W {g['W']:.2f} (ref {g['W_ref']:.2f})", rep["verdicts"][cfg],
              {c: m["direction"] for c, m in rep["moves"][cfg].items()})
    for cfg, e in r30.items():
        rk, a = e["readout"]["RK"], e["readout"]["A"]
        print(cfg, " ".join(f"{rk[c]['D']:+.3f}{rk[c]['sign']}" for c in ("immediate", "delayed_2", "delayed_7", "delayed_30")),
              f"A30 {a['delayed_30']['D']:+.3f} g7 {rk['delayed_7']['g']:+.2f} z {e['RK7']['z_from_published']:+.2f}",
              e["verdict"], e.get("row30_move", ""))


def diagnose(seed=0):
    """EXPLORATORY (added after the battery was read): B1's arms under each form on the edit tree, seed 0, N 400: per
    arm on the target components, theta gained by the session, the labile gain G and its share of the session gain,
    the form's storage, and the retrievability left at 7 days. In this process, on the clone, one job at nice 10."""
    import numpy as np
    import clone_lab as CL
    root = SCR / "lab" / "edit" / WMREL
    CL._use(root)
    sys.path.extend(PYPATH)
    KA, _ = _ka()
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    W.N_LEARNERS = 400
    WA.install_hints_switch(W)
    plan = C.compile_design(KA.SPECS["B1"], C.load_levers())
    out = {}
    for f in (1, 2, 3):
        W.G9 = f
        w = W.build(seed)
        while w.day < plan["start"]["day"]:
            W.school_day(w)
        tg = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
        out[f"F{f}"] = {}
        for a in plan["arms"]:
            b = W.branch(w)
            th0 = b.theta[:, tg].copy()
            E.run_arm(W, b, a, plan, tg, seed)
            G, ret = b.g9_G[:, tg], b.g9_ret[:, tg]
            c = W.branch(b)
            W.decay_to(c, W.calendar(b.day) + 7)
            st = {1: lambda x: x.g9_ss, 2: lambda x: x.g9_nj, 3: lambda x: x.g9_S}[f](b)[:, tg]
            out[f"F{f}"][a["name"]] = {
                "session_gain": float((b.theta[:, tg] - th0).mean()), "G_retrievable": float((G * ret).mean()),
                "storage_mean": float(np.mean(st)), "storage_median": float(np.median(st)),
                "ret_7d": float((c.g9_ret[:, tg] * c.g9_G[:, tg]).sum() / max((G * ret).sum(), 1e-9)),
                "theta_loss_7d": float((b.theta[:, tg] - c.theta[:, tg]).mean())}
    W.G9 = 0
    (OUT / "diagnose.json").write_text(json.dumps({"label": "exploratory, seed 0, N 400, B1 arms", **out}, indent=1) + "\n")
    print(json.dumps(out, indent=1))


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "rule":
        print(json.dumps({"F1": F1, "F2": F2}, indent=1))
    elif cmd == "setup":
        setup()
    elif cmd == "floor":
        floor()
    elif cmd == "battery":
        battery(sys.argv[2:] or None)
    elif cmd == "row30":
        row30(sys.argv[2:] or None)
    elif cmd == "targets":
        targets(tuple(sys.argv[2:]) or ("F1", "F2", "F3"))
    elif cmd == "patch":
        patch()
    elif cmd == "report":
        report()
    elif cmd == "diagnose":
        diagnose()
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main()
