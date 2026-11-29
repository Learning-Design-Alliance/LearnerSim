"""
Fix-queue row 243 (20 Nov 2026): where does the missing summer spread come from? (David, 19 Nov): summer loss is
a long gap in the memory model, not a mechanism of its own; the summer check is SU5 on true scores (r(latent year gain,
latent summer change), counted band -.20 to -.65, reviews/2026-11-04-su5-blind-target-review.md; out/audit/memory.md
sections 10-13) with SU1's spread beside it (SU1_sd_change_ratio, band .20-.35) and P13_summer_loss (.05-.35) as the
guard. On the release base summer change is too tightly tied to the year's gain: row 89's SIG readout, TREL seeds 0-3:
SU5_true_r -.73, -.78, -.78, -.69; SU1 .171, .177, .176, .172; P13 .22, .24, .30, .31; no learner rises (SU2 0). This
script compares two sources of the missing spread, each dialled to SU5-true and SU1 with P13 as the guard:
  (A) SUMMER USE: world.py SUMMER_USE (default off; the rival summer/use, out/audit/summer-use.md) with its dials
      US_RATE, US_G, US_SD (US_RH stays .25);
  (B) LEARNERS DIFFERING IN FORGETTING RATE: no summer-specific mechanism. world.py has no switch for it (read 20 Nov:
      each component's half-life is set by its lesson's anchor strength, KC_HALF exp(BETA_LAMBDA (A - ENC_MID)), so the
      only per-learner variation in forgetting today is tied to how well the lesson was anchored, i.e. to the year's
      gain), so one is staged here as a clone edit (below; default off = HEAD byte for byte) and written out as
      diag/row243_forget_rate.patch for adoption.
DEVELOPMENT EVIDENCE ON SPENT SEEDS: a dial search and a screen, not a fit, a registration or a flight; no
constant is adopted. It opens no corpus and reads nothing unpublished; ECLS-K:2011 half A stays unopened. No pinned
file is edited (world.py, patterns.py, simulator-statistic files, flight2_*, score_flight2, mechanisms.yaml,
targets.yaml, target_registry.py): (B) is an edit to the clone's edit/ tree only. This docstring is the
pre-registration; it is committed alone, before any run of this script that computes a statistic (a smoke run on
throwaway scratch at small N checked only that the jobs run; no value was printed or read).

THE BASE. The release base, as rows 89, 189 and 196 set it up: REL = G9 1, G9_F1_SESS 4, G9_F1_RTRACE True,
G9_R102 1; evaluator jobs (the KA battery) carry harness evaluate.R58_DESIGN_FIX; the SIG and targets readouts carry the
world constants only (T-twins). QUIT_CURVE is world.py's default 0, as rows 89, 189 and 196 used. Rows 72/73's flags are
not in world.py and stay off.

(B) AS STAGED (edit/ tree; FR_SD 0.0 = off = HEAD byte for byte; every new line is guarded by `if FR_SD`):
  Each learner has a memory clock speed m = exp(FR_SD z - FR_C FR_SD^2 / 2), z standard normal from its own stream
  [seed, 9943] (drawn once, lazily, on the first forgetting computation that needs it; no other draw changes), independent
  of every other learner trait (a stated limit: a forgetting rate correlated with ability or home is not tried). m
  multiplies elapsed calendar time in EVERY forgetting computation of the component store, not only the break's: the
  one-store decay and familiarity decay (decay_to's t_prev, t_now), G9 F1's retrievability (dt in _g9_f1_ret), the
  spacing rule's reading of the gap (space(): v7h's R = 1 / (1 + gap / half) and v7f's 1 - exp(-gap / SP_T); the
  new-day test keeps the raw gap), and summer use's own decay (only reached with SUMMER_USE on; not run here). A fast
  forgetter's year is spaced practice on a faster clock, and the break is its longest gap: summer loss stays spacing on
  a longer timescale. FR_C 1 makes the clock's mean 1 (the base's average forgetting kept in expectation); FR_C 0 makes
  its median 1 (the mean clock rises with the spread). The item-level memory, the memory rivals (MEM_*, TWO_STORE) and
  R30's lab store are not touched (off on the base).

SPECS (T-twins for SIG and targets carry the world constants only; plain names for KA carry DF):
  REL / TREL                the release base.
  A grid (REL + SUMMER_USE 1, US_RH .25):  US_SD 1.0: US_RATE {4, 8, 16, 32} x US_G {.05, .10, .20} (12 points);
                            US_SD 1.5 and 2.0: (US_RATE, US_G) in {(4, .10), (8, .10), (4, .20), (8, .20)} (8 points).
                            20 points, named A<rate>g<100 US_G>s<10 US_SD> (A16g10s10 is row 89's SUb).
  B grid (REL + FR_SD, FR_C): FR_SD {.25, .50, .75, 1.0, 1.5, 2.0} x FR_C {1, 0}: 12 points, named B<100 FR_SD>c<FR_C>.
  EDGE EXTENSION (once, seeds 0-1, only if the source has no in-band point at stage 1 and its nearest point (smallest
  D, below) sits on the grid's edge in a dial that increases spread): B: FR_SD 3.0 at FR_C 1 and 0; A: US_SD 3.0 at the
  four (US_RATE, US_G) pairs above, and (64, .10, 1.0).

THE CLONE. lab/clone_lab.py Lab.freeze() at the commit of this file, DEFAULT_FILES plus diag/missing_switches.py and
this file; edit/ = HEAD + the (B) edits (edits() below). Scratch shared.paths scratch_root()/row243; records kept in
diag/out/row243/records/. Spent seeds only (clone_lab asserts it). Three workers at nice 10, one BLAS thread each.

READOUTS (statistics: which code computes them).
  SIG  diag/missing_switches.readout_sig unchanged (patterns.main at C2 + HARNESS_IAFM, N 500, every statistic; name
       sig-n500): the summer rows are computed by patterns.py at the break (lines 2246-2284: the expected score on form
       1301 over the components taught by the summer, mean of SU_R sittings with noise common to before and after, at
       day 0, the break's eve and the first day back). Read: SU5_true_r, SU1_sd_change_ratio, P13_summer_loss; beside,
       deciding nothing: SU2_share_rising (report-only), SU3_monthly_sd_ratio, SU4_home_r2 (guard <= .10),
       SU_year_gain_sd_ratio, P13r_loss_over_gain, SU5_obs_r, SU_mean_uses. This is row 89's SIG readout (the statistics
       traces/summer_use_measure.py and traces/m1s_grid.py were written to check now live in patterns.py; those traces
       are not run).
  SIGH this file's sig_hook: SIG with a hook on world.decay_to for the floor (plant / inert, below); otherwise SIG.
  TGT  Readout.targets() (the 33 C2 rows, N 1500, seeds 0-3), rows 72-73's rules and code (row72_73_switches.tgt_read).
  KA   Readout.ka() (the known-answer battery B1-B9, N 400, seeds 0-5), row72_73_switches.ka_beside with no own contrast
       (a memory change has none: every contrast counts).

STAGES.
  0 FLOOR (below).  1 GRID: every A and B point on SIG seeds 0-1.  1b EDGE EXTENSION if its condition holds.
  2 CONFIRMATION on FRESH seeds 4-7 (selection inflates stage-1 means near a band edge): per source, the in-band point
    of stage 1 with the smallest D; if it fails, the next by D (at most two per source); TREL on seeds 4-7 for the
    paired changes. If a source has no in-band point, its smallest-D point is run on 4-7 for the report (cannot close).
  3 ELSEWHERE (row 189's step 4): for each source, its confirmed point, or if none its stage-2 point (beside, deciding
    nothing for closure): TGT T<point> against TREL (seeds 0-3), KA <point> against REL (seeds 0-5).

D (the band distance of a point, from the means of the seeds read): D = max over SU5_true_r [-.65, -.20],
  SU1_sd_change_ratio [.20, .35], P13_summer_loss [.05, .35] of |mean - centre| / half-width. D <= 1 is IN BAND on all
  three.

DETECTION FLOOR (first; nothing is read unless it passes; FLOOR FAIL means NOT READ, fixed by a dated amendment).
  N0  NULL: SIG base head = edit by digest, seed 0 (the edits are inert while FR_SD is 0); at stage 3 also TGT and KA.
  F1  REPRODUCTION: SIG TREL seeds 0-3 equal row 89's kept TREL records by digest (diag/out/row89/records/sig-n500/
      edit/TREL), and SIG TA16g10s10 seeds 0-1 equal row 89's TSUb (the A engine is row 89's). At stage 3: TGT TREL
      seeds 0-3 = row 219's kept TVbcR, KA REL seeds 0-5 = rows 72-73's kept REL (both by digest).
  N2  (B) TAKES: SIG TB050c1 seed 0's digest differs from TREL's.
  FP  PLANTED SPREAD, sized to what is missing (hook "plant", spec TREL, seeds 0-3): at the main world's first crossing
      of the break's first day c0 (inside the decay_to call that applies the break, after it), every learner's taught
      maths components (last_prac >= 0) move by one common shift eps_i = PL sd z_i (theta clipped to [theta0, limit];
      peak follows), z_i standard normal on stream [seed, 9944], sd the learners' SD of their mean taught maths theta
      at that moment, PL = .10: a summer change independent of the year's gain. If the score were linear in theta it
      would take SU1 from .17 to about .20 and SU5 from -.75 to about -.65, the size of the gap. FP passes when PL minus
      TREL is "+" at 3 paired SE (clone_lab.paired_sign, k 3) on BOTH SU1_sd_change_ratio and SU5_true_r (direction:
      SU5 toward 0). Its measured changes are the readout's sensitivity, reported.
  FI  INERT, a change the readout truly cannot read (hook "inert"): the same shift, size, stream and learners, applied
      at the main world's first decay_to call past the first day back c1 (cal > c1, after the break is applied and the
      summer rows are computed at day 180): the summer statistics are read before it can act. Every one of SU5_true_r,
      SU1, P13 must equal TREL's exactly on every seed 0-3 (a leak of the hook or its stream would show; a difference
      of any size fails). Row 189 found an inert on other components is not inert (dense growth coupling); row 196 used
      other learners; here no learner or component is spared, so the inert is the same operation after the read.
  RES RESOLUTION: the seed SE (4 seeds) of TREL's SU5_true_r <= .03 and of SU1 <= .01 at seeds 0-3. Failing, stage 2
      reads 8 fresh seeds (4-11) instead of 4, TREL with them.
  FS  TREL's SU2_share_rising is 0 on every seed 0-3 (pure decay raises no level); reported, a failure is a finding.

VERDICTS (pre-registered; read at stage 2 on seeds 4-7, paired against TREL on the same seeds; k = 3).
  A point CLOSES when D <= 1 on its seeds-4-7 means AND its paired changes against TREL are "+" at 3 SE on both
  SU5_true_r (toward 0) and SU1_sd_change_ratio (direction checked, not only magnitude). Per source X (A summer use,
  B forgetting-rate variation):
    "ROW 243 <X>: CLOSES AT <point>: SU5 <m> (SE <se>; change <c>, SE <se>), SU1 <m> (...), P13 <m> (...); in-band
        region at stage 1: <points>"
    "ROW 243 <X>: DOES NOT CLOSE: nearest <point> D <d>: SU5 <m>, SU1 <m>, P13 <m> (<which out, and which way>);
        in-band region at stage 1: <points or none>"
  ELSEWHERE per source point (stage 3; rows 72-73's verdict): "<X> ELSEWHERE: PUSHES OUT: <target or KA contrast,
    change, SE>" (any target away from or out of its band at 3 paired SE, or any KA contrast away at 3 paired SE), or
    "<X> ELSEWHERE: NOTHING PUSHED OUT AT 3 SE (leans toward <...>; away at 2-3 SE <...>)". A source that CLOSES but
    PUSHES OUT is reported "<X> CLOSES THE SUMMER ROWS BUT IS NOT A FIX: <...>" and counts as NOT closing below.
  OVERALL (counting only sources that close and push nothing out):
    "ROW 243: ONLY FORGETTING-RATE VARIATION (B) CLOSES IT: SUPPORTS 'SUMMER LOSS IS SPACING ON A LONGER TIMESCALE'"
    "ROW 243: BOTH CLOSE IT: FORGETTING-RATE VARIATION IS SUFFICIENT (SUPPORTS THE READING); SUMMER USE IS NOT NEEDED
        FOR THE SPREAD AND STAYS A RIVAL"
    "ROW 243: ONLY SUMMER USE (A) CLOSES IT: THE READING IS NOT SUPPORTED BY FORGETTING-RATE VARIATION; SUMMER USE STAYS
        A RIVAL WITH A ROLE"
    "ROW 243: NEITHER CLOSES IT: <why each fails>"
    "ROW 243: NOT READ: <which floor>"
  With each, the dial region per source (every grid point's stage-1 means and D).

PRIORS (written before any run). (B) moves SU5 toward 0 for two reasons: a fast forgetter loses more over the break and
  also gained less during the year (it forgets between lessons), which couples low gain to large loss, against the
  base's large-gain-large-loss tie; SU1 rises. With FR_C 1, P13 falls as the spread grows (loss is concave in the clock);
  with FR_C 0 it rises. Expected to close near FR_SD .5-1.0, and to move memory targets and KA's spacing contrasts
  elsewhere (B1, B2), possibly out. (A): row 89's dial points (US_SD 1) reach SU5 -.65 only where P13 falls toward 0
  or below (SUd -.55 with P13 -.23); a larger US_SD (use concentrated in few learners) buys spread for less mean gain,
  so A may close only at US_SD 1.5-2.0, if at all.

PLACEMENT (section 11; local only; the limit is the bash cgroup's 13,674 MB).
  | job | per unit (source) | peak memory | count | core-min |
  | SIG, N 500 | 185.7 s (diag/out/row89/records/sig-n500/edit/TREL/seed0.json, seconds) | under .5 GB (row 89) |
  |   floor 17 + grid 61 + extension up to 14 + stage 2 up to 20 (40 if RES fails) = up to 112 (132) | up to 347 (409) |
  | TGT, N 1500 | 142.1 s (row 219 TVbcR seed 0 record) | .4 GB | 2 + 4 + 8 = 14 | 33 |
  | KA, N 400 | 20.9 s (rows 72-73 REL seed 0 record) | .4 GB | 2 + 6 + 12 = 20 | 7 |
  About 6.5 core-hours at most (7.5 if RES fails), about 2.2 hours wall at three workers: over the one-hour line, so launched detached at
  nice 10 with a tracked watcher restarted until it ends; resumable (clone_lab skips finished records).

    LDA_SCRATCH_DIR=<scratch> python3 diag/row243_summer_spread.py setup
    LDA_SCRATCH_DIR=<scratch> nice -n 10 python3 diag/row243_summer_spread.py go [hours]   # all stages; resumable
    LDA_SCRATCH_DIR=<scratch> python3 diag/row243_summer_spread.py report                  # diag/out/row243/report.json
    python3 diag/row243_summer_spread.py smoke <scratch dir>                               # small N; no values printed
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)

HERE = Path(__file__).resolve().parent
WM = HERE.parent
REPO = layout.repo(WM)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, WMREL  # noqa: E402
import clone_lab as CL  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

SCR = _paths.scratch_root() / "row243"
OUT = HERE / "out" / "row243"
KEEP = OUT / "records"
PYPATH = [str(HERE), str(WM / "lab")]
WORKERS = 3
K3 = 3.0
PL = 0.10
S1 = [0, 1]
SF = [0, 1, 2, 3]
S2 = [4, 5, 6, 7]
S2W = list(range(4, 12))
KA_SEEDS = [0, 1, 2, 3, 4, 5]
DF = {"evaluate.R58_DESIGN_FIX": True}
REL = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1}
BANDS = {"SU5_true_r": (-0.65, -0.20), "SU1_sd_change_ratio": (0.20, 0.35), "P13_summer_loss": (0.05, 0.35)}
MAIN = list(BANDS)
BESIDE = ["SU2_share_rising", "SU3_monthly_sd_ratio", "SU4_home_r2", "SU_year_gain_sd_ratio", "P13r_loss_over_gain",
          "SU5_obs_r", "SU_mean_uses"]
ROW89 = HERE / "out" / "row89" / "records" / "sig-n500" / "edit"
ROW219_TR = HERE / "out" / "row219" / "records" / "targets-n1500" / "edit" / "TVbcR"
ROW72_KA = HERE / "out" / "row72-73" / "records" / "ka-n400" / "edit" / "REL"


def a_name(r, g, sd):
    return f"A{r:g}g{round(g * 100)}s{round(sd * 10)}"


def b_name(sd, c):
    return f"B{round(sd * 100):03d}c{c}"


def a_world(r, g, sd):
    return {**REL, "SUMMER_USE": 1, "US_RATE": float(r), "US_G": float(g), "US_SD": float(sd)}


def b_world(sd, c):
    return {**REL, "FR_SD": float(sd), "FR_C": float(c)}


A_PTS = [(r, g, 1.0) for r in (4, 8, 16, 32) for g in (0.05, 0.10, 0.20)]
A_PTS += [(r, g, sd) for sd in (1.5, 2.0) for (r, g) in ((4, 0.10), (8, 0.10), (4, 0.20), (8, 0.20))]
B_PTS = [(sd, c) for c in (1, 0) for sd in (0.25, 0.50, 0.75, 1.0, 1.5, 2.0)]
A_EXT = [(r, g, 3.0) for (r, g) in ((4, 0.10), (8, 0.10), (4, 0.20), (8, 0.20))] + [(64, 0.10, 1.0)]
B_EXT = [(3.0, 1), (3.0, 0)]
WORLDS = {"REL": REL}
WORLDS.update({a_name(*p): a_world(*p) for p in A_PTS + A_EXT})
WORLDS.update({b_name(*p): b_world(*p) for p in B_PTS + B_EXT})
GRID = {"A": [a_name(*p) for p in A_PTS], "B": [b_name(*p) for p in B_PTS]}
EXT = {"A": [a_name(*p) for p in A_EXT], "B": [b_name(*p) for p in B_EXT]}
SPECS = {k: {"set": dict(v), "harness": dict(DF)} for k, v in WORLDS.items()}
SPECS.update({"T" + k: {"set": dict(v)} for k, v in WORLDS.items()})
LABEL = {"A": "A (summer use)", "B": "B (forgetting-rate variation)"}

# ------------------------------------------------------------------------------------------------ the (B) edits
CONST_ANCHOR = "US_RH, US_SD, US_RATE, US_G = 0.25, 1.0, 4.0, 0.05\n"
CONST_NEW = CONST_ANCHOR + (
    "# Row 243 (diag/row243_summer_spread.py; clone only; 0.0 = off = HEAD): learners differing in forgetting rate. Each\n"
    "# learner's memory clock runs m = exp(FR_SD z - FR_C FR_SD^2 / 2) times as fast (z on its own stream [seed, 9943])\n"
    "# in every forgetting computation of the component store: decay_to (one-store and familiarity), G9 F1's\n"
    "# retrievability, the spacing rule's gap, and summer use's decay. FR_C 1: mean clock 1; FR_C 0: median clock 1.\n"
    "FR_SD, FR_C = 0.0, 1.0\n")
FN_ANCHOR = "def summer_use(w: World, c0: int, c1: int):\n"
FN_NEW = ("def _fr_m(w: World):\n"
          "    \"\"\"Row 243: each learner's memory clock speed (drawn once, on its own stream).\"\"\"\n"
          "    m = getattr(w, 'fr_m', None)\n"
          "    if m is None:\n"
          "        z = np.random.default_rng([int(w.seed), 9943]).standard_normal(w.theta.shape[0])\n"
          "        m = w.fr_m = np.exp(FR_SD * z - FR_C * FR_SD ** 2 / 2)\n"
          "    return m\n\n\n" + FN_ANCHOR)
DECAY_ANCHOR = "    t_now = np.maximum(0, cal - w.last_prac)\n"
DECAY_NEW = DECAY_ANCHOR + ("    if FR_SD:\n"
                            "        t_prev, t_now = t_prev * _fr_m(w)[:, None], t_now * _fr_m(w)[:, None]\n")
RET_ANCHOR = "    return np.exp(-np.maximum(cal - w.g9_tev[i, k], 0) / (G9_T1 * (1 + w.g9_ss[i, k])))\n"
RET_NEW = ("    dt = np.maximum(cal - w.g9_tev[i, k], 0)\n"
           "    if FR_SD:\n"
           "        dt = dt * _fr_m(w)[i]\n"
           "    return np.exp(-dt / (G9_T1 * (1 + w.g9_ss[i, k])))\n")
SP_ANCHOR = "        ii, kk, ok = i[new], k[new], y[new]\n"
SP_NEW = SP_ANCHOR + "        gn = gap[new] * _fr_m(w)[ii] if FR_SD else gap[new]\n"
SU_ANCHOR = "        hl = w.half[i, k]\n"
SU_NEW = SU_ANCHOR + "        mi = _fr_m(w)[i] if FR_SD else 1\n"


def edits():
    return [("world.py", CONST_ANCHOR, CONST_NEW), ("world.py", FN_ANCHOR, FN_NEW),
            ("world.py", DECAY_ANCHOR, DECAY_NEW), ("world.py", RET_ANCHOR, RET_NEW),
            ("world.py", SP_ANCHOR, SP_NEW),
            ("world.py", "np.exp(-gap[new] / SP_T)", "np.exp(-gn / SP_T)"),
            ("world.py", "R = 1 / (1 + gap[new] / w.half[ii, kk])", "R = 1 / (1 + gn / w.half[ii, kk])"),
            ("world.py", SU_ANCHOR, SU_NEW),
            ("world.py", "        f = (1 + (ref - lp) / hl) / (1 + (d - lp) / hl)\n",
             "        f = (1 + (ref - lp) * mi / hl) / (1 + (d - lp) * mi / hl)\n"),
            ("world.py", "        ff = (1 + (ref - lp) / hf) / (1 + (d - lp) / hf)\n",
             "        ff = (1 + (ref - lp) * mi / hf) / (1 + (d - lp) * mi / hf)\n")]


# ------------------------------------------------------------------------------------------------ job side
def sig_hook(root, spec, seed, params):
    """missing_switches.readout_sig with the floor's hook on world.decay_to (docstring, FP and FI)."""
    import numpy as np
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    n = int(params["n"])
    hook = params["hook"]
    assert hook in ("plant", "inert"), hook
    ov = [f"N_LEARNERS={n}", V2.R5, V2.H, "patterns.HARNESS_IAFM=1"] + list(spec.get("override", [])) \
        + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)  # the same string readout_sig sets: world is imported once, here
    import world as W
    c0 = W.calendar(W.SUMMER_AT - 1) + 1
    c1 = W.calendar(W.SUMMER_AT)
    orig = W.decay_to

    def shift(w):
        mc = slice(W.comp(W.MATHS, 0), W.comp(W.MATHS, 0) + W.PER_DOMAIN)
        th = w.theta[:, mc]
        taught = w.last_prac[:, mc] >= 0
        lvl = np.where(taught, th, np.nan)
        lv = np.nanmean(lvl, axis=1)
        sd = float(np.nanstd(lv[np.isfinite(lv)], ddof=1))
        z = np.random.default_rng([int(w.seed), 9944]).standard_normal(th.shape[0])
        new = np.clip(th + (PL * sd * z)[:, None], w.theta0[:, mc], w.limit()[:, mc])
        w.theta[:, mc] = np.where(taught, new, th)
        w.peak = np.maximum(w.peak, w.theta)

    def decay_hook(w, cal):
        if hook == "plant":
            fire = w.decay_cal < c0 < cal
        else:
            fire = w.decay_cal >= c1 and cal > c1
        fire = fire and not getattr(w, "h243_done", False)
        r = orig(w, cal)
        if fire:
            w.h243_done = True
            shift(w)
        return r
    W.decay_to = decay_hook
    import missing_switches as MS
    return MS.readout_sig(root, spec, seed, {"n": n})


# ------------------------------------------------------------------------------------------------ parent side
def lab():
    return Lab(SCR / "lab", keep=KEEP)


def rd(name):
    return {"sig": Readout.custom("missing_switches:readout_sig", {"n": 500}, name="sig-n500"),
            "pl": Readout.custom("row243_summer_spread:sig_hook", {"n": 500, "hook": "plant"}, name="sig-plant-n500"),
            "in": Readout.custom("row243_summer_spread:sig_hook", {"n": 500, "hook": "inert"}, name="sig-inert-n500"),
            "tgt": Readout.targets(), "ka": Readout.ka()}[name]


def setup():
    L = lab()
    sha = L.freeze(extra_files=[f"{WMREL}/diag/missing_switches.py", f"{WMREL}/diag/row243_summer_spread.py"])
    L.apply_edits(edits(), label="row 243: per-learner forgetting clock FR_SD, FR_C (default off)")
    L.add_spec("base", {})
    for k, v in SPECS.items():
        L.add_spec(k, v)
    print("lab frozen at", sha[:9])


def write_patch():
    """diag/row243_forget_rate.patch: the edits as a unified diff against HEAD's world.py (for adoption)."""
    import difflib
    src = (WM / "world.py").read_text()
    new = src
    for _, a, b in edits():
        assert new.count(a) == 1, a
        new = new.replace(a, b)
    rel = f"{WMREL}/world.py"
    d = difflib.unified_diff(src.splitlines(True), new.splitlines(True), f"a/{rel}", f"b/{rel}")
    (HERE / "row243_forget_rate.patch").write_text("".join(d))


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


def _stats(L, spec, seeds, r="sig"):
    return {x["seed"]: x["stats"] for x in _recs(L, r, spec, seeds)}


def _ps(v):
    return CL.paired_sign(v, k=K3)


def _mse(xs):
    xs = [x for x in xs if x is not None and not (isinstance(x, float) and math.isnan(x))]
    n = len(xs)
    if not n:
        return {"mean": None, "se": None, "n": 0}
    m = sum(xs) / n
    sd = math.sqrt(sum((x - m) ** 2 for x in xs) / (n - 1)) if n > 1 else float("nan")
    return {"mean": m, "se": sd / math.sqrt(n), "n": n}


def dist(means):
    out = 0.0
    for k, (lo, hi) in BANDS.items():
        c, h = (lo + hi) / 2, (hi - lo) / 2
        out = max(out, abs(means[k] - c) / h)
    return out


def point(L, name, seeds):
    st = _stats(L, "T" + name, seeds)
    m = {k: _mse([st[s].get(k) for s in seeds]) for k in MAIN + BESIDE}
    return {"means": {k: v["mean"] for k, v in m.items()}, "se": {k: v["se"] for k, v in m.items()},
            "D": dist({k: m[k]["mean"] for k in MAIN})}


def floor_jobs(L):
    return (J(L, "sig", "base", [0], "head") + J(L, "sig", "base", [0]) + J(L, "sig", "TREL", SF)
            + J(L, "sig", "T" + a_name(16, 0.10, 1.0), S1) + J(L, "sig", "T" + b_name(0.5, 1), [0])
            + J(L, "pl", "TREL", SF) + J(L, "in", "TREL", SF))


def floor(L):
    f = {}
    d = [_recs(L, "sig", "base", [0], t)[0]["digest"] for t in ("head", "edit")]
    f["N0"] = {"sig_head_equals_edit": d[0] == d[1], "pass": d[0] == d[1]}
    f1 = {f"TREL s{s}": _recs(L, "sig", "TREL", [s])[0]["digest"] ==
          json.loads((ROW89 / "TREL" / f"seed{s}.json").read_text())["digest"] for s in SF}
    f1.update({f"A16g10s10 s{s} = row 89 TSUb": _recs(L, "sig", "T" + a_name(16, 0.10, 1.0), [s])[0]["digest"] ==
               json.loads((ROW89 / "TSUb" / f"seed{s}.json").read_text())["digest"] for s in S1})
    f["F1"] = {**f1, "pass": all(f1.values())}
    n2 = _recs(L, "sig", "T" + b_name(0.5, 1), [0])[0]["digest"] != _recs(L, "sig", "TREL", [0])[0]["digest"]
    f["N2"] = {"B050c1_differs": n2, "pass": n2}
    t = _stats(L, "TREL", SF)
    pl = _stats(L, "TREL", SF, "pl")
    inn = _stats(L, "TREL", SF, "in")
    fp = {k: _ps([pl[s][k] - t[s][k] for s in SF]) for k in MAIN}
    f["FP"] = {"changes": fp, "pass": fp["SU1_sd_change_ratio"]["sign"] == "+" and fp["SU5_true_r"]["sign"] == "+"}
    diffs = {k: [inn[s][k] - t[s][k] for s in SF] for k in MAIN}
    f["FI"] = {"diffs": diffs, "pass": all(x == 0 for v in diffs.values() for x in v)}
    res = {k: _mse([t[s][k] for s in SF])["se"] for k in ("SU5_true_r", "SU1_sd_change_ratio")}
    f["RES"] = {"se": res, "pass": res["SU5_true_r"] <= 0.03 and res["SU1_sd_change_ratio"] <= 0.01}
    su2 = [t[s]["SU2_share_rising"] for s in SF]
    f["FS"] = {"TREL_SU2": su2, "zero": all(x == 0 for x in su2)}
    f["pass"] = all(f[k]["pass"] for k in ("N0", "F1", "N2", "FP", "FI"))
    f["verdict"] = "FLOOR PASS" if f["pass"] else "FLOOR FAIL: NOT READ (" + ", ".join(
        k for k in ("N0", "F1", "N2", "FP", "FI") if not f[k]["pass"]) + ")"
    return f


def grid(L, src, ext=False):
    names = GRID[src] + (EXT[src] if ext else [])
    return {n: point(L, n, S1) for n in names}


def needs_ext(g, src):
    """Edge extension: no in-band point and the nearest point on an edge of a spread-increasing dial."""
    if any(v["D"] <= 1 for v in g.values()):
        return False
    best = min(g, key=lambda n: (g[n]["D"], n))
    w = WORLDS[best]
    if src == "B":
        return w["FR_SD"] == 2.0
    return w["US_SD"] == 2.0 or w["US_RATE"] == 32.0 or w["US_G"] == 0.20


def cands(g):
    inb = sorted([n for n, v in g.items() if v["D"] <= 1], key=lambda n: (g[n]["D"], n))
    return inb, (inb[:2] if inb else [min(g, key=lambda n: (g[n]["D"], n))])


def s2_seeds(fl):
    return S2 if fl["RES"]["pass"] else S2W


def confirm(L, name, seeds):
    p = point(L, name, seeds)
    t = _stats(L, "TREL", seeds)
    b = _stats(L, "T" + name, seeds)
    ch = {k: _ps([b[s][k] - t[s][k] for s in seeds]) for k in MAIN + ["SU2_share_rising", "SU3_monthly_sd_ratio"]}
    closes = p["D"] <= 1 and ch["SU5_true_r"]["sign"] == "+" and ch["SU1_sd_change_ratio"]["sign"] == "+"
    return {**p, "changes": ch, "closes": closes}


def stage2(L, src, g, seeds, deadline):
    """Returns (status, results): runs the first candidate, then the second only if the first fails."""
    inb, cs = cands(g)
    res = {}
    for n in cs:
        if not _run(L, J(L, "sig", "T" + n, seeds), deadline):
            return None, res
        res[n] = confirm(L, n, seeds)
        if res[n]["closes"] or not inb:
            break
    return True, res


def go(hours=None):
    deadline = time.time() + 3600 * float(hours) if hours else None
    L = lab()
    L.check_hashes()
    OUT.mkdir(parents=True, exist_ok=True)
    if not _run(L, floor_jobs(L), deadline):
        return print("chunk ended (floor); run go again")
    f = floor(L)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1, default=float) + "\n")
    print(f["verdict"], flush=True)
    if not f["pass"]:
        return
    if not _run(L, [j for src in "AB" for n in GRID[src] for j in J(L, "sig", "T" + n, S1)], deadline):
        return print("chunk ended (grid); run go again")
    for src in "AB":
        if needs_ext(grid(L, src), src):
            print("edge extension", src, flush=True)
            if not _run(L, [j for n in EXT[src] for j in J(L, "sig", "T" + n, S1)], deadline):
                return print("chunk ended (extension); run go again")
    seeds = s2_seeds(f)
    if not _run(L, J(L, "sig", "TREL", seeds), deadline):
        return print("chunk ended (TREL stage 2); run go again")
    picks = {}
    for src in "AB":
        g = grid(L, src, ext=needs_ext(grid(L, src), src))
        ok, res = stage2(L, src, g, seeds, deadline)
        if ok is None:
            return print("chunk ended (stage 2); run go again")
        closed = [n for n, v in res.items() if v["closes"]]
        picks[src] = closed[0] if closed else list(res)[0]
    print("stage 3 for", picks, flush=True)
    jobs = (J(L, "tgt", "base", [0], "head") + J(L, "tgt", "base", [0]) + J(L, "tgt", "TREL", CL.TARGET_SEEDS)
            + J(L, "ka", "base", [0], "head") + J(L, "ka", "base", [0]) + J(L, "ka", "REL", KA_SEEDS))
    for n in picks.values():
        jobs += J(L, "tgt", "T" + n, CL.TARGET_SEEDS) + J(L, "ka", n, KA_SEEDS)
    print("reads done" if _run(L, jobs, deadline) else "chunk ended (stage 3); run go again", flush=True)


def _fmt(p, k):
    c = p["changes"][k]
    return f"{p['means'][k]:+.3f} (SE {p['se'][k]:.3f}; change {c['mean']:+.4f}, SE {c['se']:.4f})"


def _why(means):
    out = []
    for k, (lo, hi) in BANDS.items():
        x = means[k]
        if x < lo:
            out.append(f"{k} {x:+.3f} below {lo}")
        elif x > hi:
            out.append(f"{k} {x:+.3f} above {hi}")
    return "; ".join(out) or "all in band"


def report():
    import row72_73_switches as R72
    L = lab()
    f = floor(L)
    rep = {"what": "row 243 (diag/row243_summer_spread.py): the source of the missing summer spread, summer use (A) "
                   "against learners differing in forgetting rate (B), dialled to SU5-true and SU1 with P13 as the guard; "
                   "development evidence on spent seeds",
           "clone_commit": L.meta["commit"], "edits": L.meta["edits"], "quit_curve": 0, "bands": BANDS, "floor": f}
    OUT.mkdir(parents=True, exist_ok=True)
    if not f["pass"]:
        rep["verdict"] = "ROW 243: NOT READ: " + f["verdict"]
        (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
        return print(rep["verdict"])
    seeds = s2_seeds(f)
    rep["TREL_stage1"] = point(L, "REL", S1)
    rep["TREL_stage2"] = point(L, "REL", seeds)
    rep["stage2_seeds"] = seeds
    rep["grid"], rep["stage2"], rep["source_verdict"], rep["elsewhere"], rep["closes"] = {}, {}, {}, {}, {}
    s3floor = None
    for src in "AB":
        ext = needs_ext(grid(L, src), src)
        g = grid(L, src, ext=ext)
        rep["grid"][src] = {"extension_run": ext, "points": {n: {**v, "world": WORLDS[n]} for n, v in g.items()}}
        inb, cs = cands(g)
        res = {}
        for n in cs:
            try:
                res[n] = confirm(L, n, seeds)
            except AssertionError:
                break
            if res[n]["closes"] or not inb:
                break
        rep["stage2"][src] = res
        region = ", ".join(inb) or "none"
        closed = [n for n, v in res.items() if v["closes"]]
        if closed:
            n = closed[0]
            p = res[n]
            v = (f"ROW 243 {LABEL[src]}: CLOSES AT {n}: SU5 {_fmt(p, 'SU5_true_r')}, SU1 {_fmt(p, 'SU1_sd_change_ratio')}, "
                 f"P13 {_fmt(p, 'P13_summer_loss')}; in-band region at stage 1: {region}")
        else:
            n = list(res)[0]
            p = res[n]
            dirs = ", ".join(f"{k} change {p['changes'][k]['mean']:+.4f} (SE {p['changes'][k]['se']:.4f}, sign "
                             f"{p['changes'][k]['sign']})" for k in MAIN)
            v = (f"ROW 243 {LABEL[src]}: DOES NOT CLOSE: nearest {n} D {p['D']:.2f}: SU5 {p['means']['SU5_true_r']:+.3f}, "
                 f"SU1 {p['means']['SU1_sd_change_ratio']:.3f}, P13 {p['means']['P13_summer_loss']:.3f} "
                 f"({_why(p['means'])}; {dirs}); in-band region at stage 1: {region}")
        rep["source_verdict"][src] = v
        # stage 3
        if s3floor is None:
            nt = _recs(L, "tgt", "base", [0], "head")[0]["digest"] == _recs(L, "tgt", "base", [0])[0]["digest"]
            nk = _recs(L, "ka", "base", [0], "head")[0]["digest"] == _recs(L, "ka", "base", [0])[0]["digest"]
            ft = {s: _recs(L, "tgt", "TREL", [s])[0]["digest"] ==
                  json.loads((ROW219_TR / f"seed{s}.json").read_text())["digest"] for s in CL.TARGET_SEEDS}
            fk = {s: _recs(L, "ka", "REL", [s])[0]["digest"] ==
                  json.loads((ROW72_KA / f"seed{s}.json").read_text())["digest"] for s in KA_SEEDS}
            s3floor = {"N0_tgt": nt, "N0_ka": nk, "F1_TREL_vs_row219": ft, "F1_KA_REL_vs_row72": fk,
                       "pass": nt and nk and all(ft.values()) and all(fk.values())}
            rep["stage3_floor"] = s3floor
        tg = R72.tgt_read(L, n)
        kb = R72.ka_beside(L, n, None)
        vv, leans = R72.verdict(tg, kb)
        if not s3floor["pass"]:
            ev = f"{LABEL[src]} ELSEWHERE: FLOOR FAIL: NOT READ"
            pushes = None
        elif vv.startswith("TESTED: DISFAVOURED"):
            ev = f"{LABEL[src]} ELSEWHERE ({n}): PUSHES OUT: " + vv[len("TESTED: DISFAVOURED: "):]
            pushes = True
        else:
            ev = (f"{LABEL[src]} ELSEWHERE ({n}): NOTHING PUSHED OUT AT 3 SE (leans toward "
                  f"{', '.join(leans['toward']) or 'none'}; away at 2-3 SE {', '.join(leans['away_2_3se']) or 'none'})")
            pushes = False
        rep["elsewhere"][src] = {"point": n, "verdict": ev, "targets": tg, "KA": kb,
                                 "deciding": bool(closed)}
        if closed and pushes:
            rep["source_verdict"][src] += (f" => {LABEL[src]} CLOSES THE SUMMER ROWS BUT IS NOT A FIX: "
                                           + vv[len("TESTED: DISFAVOURED: "):])
        rep["closes"][src] = bool(closed) and pushes is False
    a, b = rep["closes"]["A"], rep["closes"]["B"]
    if b and not a:
        o = "ROW 243: ONLY FORGETTING-RATE VARIATION (B) CLOSES IT: SUPPORTS 'SUMMER LOSS IS SPACING ON A LONGER TIMESCALE'"
    elif a and b:
        o = ("ROW 243: BOTH CLOSE IT: FORGETTING-RATE VARIATION IS SUFFICIENT (SUPPORTS THE READING); SUMMER USE IS NOT "
             "NEEDED FOR THE SPREAD AND STAYS A RIVAL")
    elif a:
        o = ("ROW 243: ONLY SUMMER USE (A) CLOSES IT: THE READING IS NOT SUPPORTED BY FORGETTING-RATE VARIATION; SUMMER "
             "USE STAYS A RIVAL WITH A ROLE")
    else:
        o = "ROW 243: NEITHER CLOSES IT: " + " | ".join(rep["source_verdict"][s] for s in "AB")
    rep["verdict"] = o
    (OUT / "report.json").write_text(json.dumps(rep, indent=1, default=float) + "\n")
    print(json.dumps({"floor": f["verdict"], "sources": rep["source_verdict"],
                      "elsewhere": {s: rep["elsewhere"][s]["verdict"] for s in "AB"}, "verdict": o}, indent=1))


def smoke(scratch):
    """Small N on a throwaway lab: the edits apply, the hooks and B and A run under SIG, TGT and KA; no value printed."""
    L = Lab(Path(scratch) / "row243-smoke", keep=False)
    if not L.meta_path.exists():
        L.freeze(extra_files=[f"{WMREL}/diag/missing_switches.py"])
        L.apply_edits(edits(), label="smoke")
        for k in ("TREL", "T" + b_name(1.0, 1), "T" + a_name(8, 0.10, 2.0), b_name(1.0, 1)):
            L.add_spec(k, SPECS[k])
    js = []
    for nm, fn, extra in (("s", "missing_switches:readout_sig", {}), ("p", "row243_summer_spread:sig_hook",
                                                                       {"hook": "plant"}),
                          ("i", "row243_summer_spread:sig_hook", {"hook": "inert"})):
        r = Readout.custom(fn, {"n": 400, **extra}, name=f"smoke-{nm}4")
        js.append(L.job(r, "edit", "TREL", 0, pythonpath=PYPATH))
    r = Readout.custom("missing_switches:readout_sig", {"n": 400}, name="smoke-s4")
    js += [L.job(r, "edit", "T" + b_name(1.0, 1), 0, pythonpath=PYPATH),
           L.job(r, "edit", "T" + a_name(8, 0.10, 2.0), 0, pythonpath=PYPATH),
           L.job(Readout.targets(n=200), "edit", "T" + b_name(1.0, 1), 0, pythonpath=PYPATH),
           L.job(Readout.ka(n=60), "edit", b_name(1.0, 1), 0, pythonpath=PYPATH)]
    r = L.run(js, workers=3)
    print("failed:", r.get("failed"), "left:", r.get("left"))


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "setup":
        setup()
    elif cmd == "go":
        go(sys.argv[2] if len(sys.argv) > 2 else None)
    elif cmd == "report":
        report()
    elif cmd == "smoke":
        smoke(sys.argv[2])
    elif cmd == "patch":
        write_patch()
    else:
        print(__doc__)
