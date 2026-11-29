"""
work queue row 405 (David, 22 Nov 2026): diagnose E10, game-based mastery minus one-session drill, read at 30
days. On the release base (row 403 Addendum 1) E10 reads g -.0136 [-.0144, -.0128], NO MATERIAL DIFFERENCE, and drill
is ahead for FACT_G_STAB <= 7.5 (-.184 at 3, -.072 at 7.5). A spaced, multi-session arm doing no better than one massed
session at 30 days runs against the spacing literature, so E10 is held out of the advice until this is done.
DEVELOPMENT EVIDENCE ON SPENT SEEDS: a diagnosis, not a fit, a registration or a flight. No pinned file is
edited (world.py, patterns.py, the simulator-statistic files, flight2_*, score_flight2, mechanisms.yaml, targets.yaml,
target_registry.py); no corpus is opened; no sealed data; ASSISTments 2012 is not touched; spent seeds only (asserted
by clone_lab in every job). This docstring is the pre-registration; the file is committed alone, before any run of it
(no smoke run was made). Dates America/Denver; written 22 Nov 2026, 12:50.

QUESTIONS (row 405). (1) Which fact-engine path sets the 30-day gap between the arms: storage per session, FACT_G_STAB's
growth, FACT_FIX_SHOWN's shown-answer rule, or the quitting curve's effect on exposure; decompose by switching one path
at a time on the release base (one-at-a-time and leave-one-out) and record the exposure each arm actually gets.
(2) Is the drill arm's single session credited with growth only spaced sessions should earn? (3) What does each arm's
30-day retention look like against a sourced spacing contrast (Cepeda et al. 2006, 2008, read at the primary source,
diag/SOURCE-CHECKS.md "Row 405")? (4) A verdict from the set below, with the proposed fix or next row; no fix applied.

CODE TRACED BEFORE WRITING THIS (world.py at an earlier commit; evaluator/evaluate.py run_facts 319-369; the design file).
- E10's arms (evaluator/designs/d-catalogue-adult-italian.yaml; levers.yaml catalogue_defaults): one_session_drill =
  a lesson (one study of all 20 facts) then 15 retrieval rounds over every fact, all on day 0; game_based_mastery = a
  lesson on day 0 then retrieval sessions on days 0, 1, 3, 7, 14, each a sequence of rounds over all 20 facts that stops
  for a learner once a round's share correct >= .8 (max 12 rounds). Both tested at end_day 14 + 30 = day 44, so the
  drill's last practice is 44 days before the test and the mastery arm's 30.
- Each retrieval: p = fact_recall_p = sigmoid(logit clip(R, .02, .95) + MEM_FAST e^(-lag_seen / 1.2) - diff + u)
  (world.py 2211-2219), R = (1 + (19/81) t / S)^-.5 (1067-1068), diff ~ N(2.0, .7), u ~ N(0, FACT_SD .46) per learner.
  Then fact_update_stability (2222-2252): with FACT_FIX_GROWTH 1 a success multiplies S by
  1 + FACT_G_STAB S^-.17 (e^(.8 (1 - p)) - 1) (FACT_G_STAB 15, row 266's fit, unsourced), a first study sets
  S = FACT_G_S_STUDY 6.75; with FACT_FIX_SHOWN 1 a failure with the answer shown leaves S where it was (FACT_G_STUDY_FRAC
  0, so the study adds nothing and the cap at the success binds only when lower). The rule is applied to EVERY success,
  same day or not: nothing in the fact engine limits storage per session (G9_F1_SESS caps per-day storage on the skill
  path only, world.py 874, 3813-3817).
- Inside a session R = 1 (lag 0) is clipped to .95 and the boost is the full 1.2, so p ~ .9 for a typical fact and each
  same-day success multiplies S by about 1 + 1.31 S^-.17 at FACT_G_STAB 15 (x1.95 at S 6.75).
- QUIT_CURVE: run_facts runs a fixed schedule with no quitting; the quitting curve is read on the component engine
  (attempt / school_day), so by code reading it does not reach E10. It is switched anyway, as a check.
- The delayed test reads the same clip: R <= .95, so once S is large enough that R(t) >= .95 (S >= about 96 days at
  t 44, 65 at t 30) more storage changes nothing (a ceiling). Not on the row's list; added here because it decides
  whether any storage difference between the arms is visible at 30 days.
PRIORS (arithmetic on the equations above at stated points, a typical fact diff 2, u 0, one mastery round a session;
no world built): at FACT_G_STAB 15 the drill's 15 same-day successes take S from 6.75 to about 4,400 days and the
mastery arm's five sessions to about 610; both R at test >= .99, clipped to .95: no difference (the base reading). At
FACT_G_STAB 3: drill 61 days (R .925), mastery 32 (R .906): drill ahead (row 403's -.184). With same-day repeats
growing S by FSRS-6's same-day rule (below) the drill stays near 6.75 days (R at day 44 about .63, p about .19) while
the mastery arm still reaches the clip: mastery far ahead. So the expected answer is (a) the same-day growth path and
(b) the clip; FACT_FIX_SHOWN and QUIT_CURVE expected to move little or nothing. The run decides.

THE BASE: release_base, imported; REL, HARNESS from it (REL_OVERRIDE is not needed: every variant is a clone_lab spec).
Every spec is {"set": {**REL, <variant>}, "harness": {**HARNESS}, ["plan": {...}]}. Every job wraps quit_curve._set_world
(the one place row 108's readout installs constants) and, at each install, asserts the release base with
release_base.assert_settings on the module's values, with the keys a spec declares switched off the base
(plan.row405.off_base, only FACT_FIX_SHOWN and QUIT_CURVE may be) replaced by REL's before the check and themselves
asserted equal to the spec; every install's values are recorded (stats.rel_took). With nothing declared it is exactly
release_base.assert_module. The clone: lab/clone_lab.py frozen at HEAD, no edit (edit/ = head/).

THE READOUT (job side, dx_readout): row 115's adv_readout with row 109's E10-only narrowing (row 403's procedure),
imported and called unchanged, with this file's wrappers installed on the world module first, by attribute (no file
edited): world.fact_update_stability and world.fact_recall_p, which run_facts and patterns._facts call through the
module. With no row405 plan the wrappers only count (no draw, no write): FL1 checks that. They record, per arm and
learner: retrieval attempts, successes, sessions (distinct days with an attempt), facts retrieved at least once, days
per fact, and the log-growth of S credited by successes, split into the day's first event for that fact (a lesson
counts as an event) and same-day repeats, beside what FSRS-6's same-day rule would have credited the same repeats;
and at each delayed test, mean recall p, mean latent R before the clip, the share of facts at the clip (R >= .95), and
the median and geometric mean of S. After the E10 run, in the same job, the Cepeda 2008 replica (KA-C08, below) runs on
a fresh build of the same world with the same settings.

THE PATHS (each a switch; "switched" = its alternative form; the base form is REL as it stands):
  SD  storage per session. Switched: a success on a fact that was already studied or retrieved earlier the same
      calendar day multiplies S by FSRS-6's same-day factor for a Good review, max(1, e^(w17 (G - 3 + w18)) S^-w19)
      = max(1, 1.05072 S^-.0658) (w17 .5425, w18 .0912, w19 .0658; the max(1, .) for ratings >= 2: srs-benchmark
      models/fsrs_v6.py stability_short_term, read for row 19, diag/SOURCE-CHECKS.md "Row 19"), in place of the engine's
      inter-day growth; failures, studies and a day's first event keep the engine's rule. Sourced form (adult
      flashcard users; same population caveat as row 19).
  FG  FACT_G_STAB's growth. Switched: FACT_G_STAB 3.0 (G_STAB's value, the fact engine's scale before row 266 part 4).
      Neither level is sourced (row 19: inter-day 27-58, same-day .24-1.5).
  SH  FACT_FIX_SHOWN's shown-answer rule. Switched: FACT_FIX_SHOWN 0 (a failure with the answer shown halves S first).
  QC  the quitting curve. Switched: QUIT_CURVE 0.
  CL  the recall ceiling at the delayed tests. Switched: at the delayed tests only (calendar day after the last
      practice: E10's day 21 and 44; KA-C08's final test), R is clipped to [.02, .999] instead of [.02, .95]; practice
      and the immediate test keep .95. Unsourced either way: it shows whether storage the arms differ in is visible.
  The 2^5 = 32 cells of all five, every one at all 31 spent seeds (E10 and KA-C08 each job). One-at-a-time (OAT_p) =
  REL with p alone switched; leave-one-out (LOO_p) = all switched but p; ALL = all switched. Shapley share phi_p of
  g(ALL) - g(REL) over the 32 cells, per seed, then mean and SE (and the same on raw d).

FLOOR (nothing below is read unless FL1-FL6 pass, else "ROW 405: FLOOR FAIL: NOT READ (<checks>)"; a failure is fixed
only by a dated amendment committed before the read it affects, and the report gives the registered verdict beside):
  FL1 REPRODUCTION: REL (no row405 plan) with the wrappers in place reproduces row 403 Addendum 1's kept REL E10
      records (diag/out/row403/a1/records/rb-e10-n400/edit/REL): digest, d, g and both SDs equal on all 31 seeds.
      Centre: identical (since an earlier commit the release base gained R56_POT, component engine only, world.py 2561 and
      3741-3768; row 403's clone carried row 115's SLOT_TAU patch, inert at default, row 115 FL0).
  FL2 INERT BY CODE: NOTICE_0 x2 (2.0 -> 4.0; read only in attempt() and a sitting's response, not on the fact path):
      E10 digest equal to REL's on all 31 seeds. Centre exactly 0.
  FL3 THE SWITCHES TOOK: (a) every job's recorded installs equal its spec (REL elsewhere); (b) in every SD cell the
      drill arm's credited same-day log-growth a fact (mean over learners) equals the FSRS-6 counterfactual to 1e-9, every
      same-day success's S equals FSRS-6's to 1e-9, and in every non-SD
      cell the wrappers changed no S (asserted in the job; recorded); (c) in every CL cell the delayed tests were read
      at .999 (count > 0) and the job's own re-computation at .95 equalled the engine's p (asserted, recorded).
  FL4 PLANTED SPACING EFFECT, RIGHT SIGN AND SIZE: PLUS = REL with +.30 logit added at the delayed tests to every fact
      retrieved on two or more distinct days (in E10 only the mastery arm's facts qualify: a planted spacing benefit);
      MINUS the same with -.30. PLUS must read SETTLED FOR ADVICE: ARM AHEAD and MINUS REFERENCE AHEAD (row 108's rule),
      and each one's paired raw-d shift from REL must lie within 5% of the shift the job computes from the unplanted and
      planted p of the same facts (stats.dx expected_d_shift), with the same sign: the instrument reads a known spacing
      effect at the right sign and size, through the same test channel the ceiling acts on.
  FL5 INERT CONTROL, FAMILY-MATCHED: INERT = the same +.30 logit in the same channel, applied to every fact of BOTH arms,
      so the link between the boost and spacing is broken: E10's paired g shift from REL must be within +-.02 SD (mean
      over 31 seeds) and its label must equal REL's. (No permutation null is used anywhere.)
  FL6 DECOMPOSITION IDENTITY: per seed, sum of phi_p = g(ALL) - g(REL) to 1e-9, and OAT and LOO cells are the factorial's.

THE RULE (row 108's, imported: summarise, classify; M .05 SD, a judgement, .02 and .10 beside; K 3). g = paired
difference / pooled learner SD per seed; I3 = g-bar +- 3 SE; SETTLED FOR ADVICE: ARM AHEAD (I3 >= +m), NO MATERIAL
DIFFERENCE (inside (-m, +m)), REFERENCE AHEAD (<= -m), else OPEN.

QUESTION 2, registered line: "ROW 405 Q2: DRILL CREDITED WITH SAME-DAY GROWTH: YES (...)" if on REL (a) same-day
repeats carry >= 50% of the drill arm's credited log-growth from retrievals and (b) they credit at least ln 2 a fact
more than FSRS-6's same-day rule would for the same repeats; otherwise "... : NO (...)". The mastery arm's figures beside.

QUESTION 1, registered lines: per path "ROW 405 PATH <p>: OAT <label> g [I3]; LOO <label> g [I3]; phi <phi> (SE)";
"ROW 405 QC REACHES E10: NO (bit-identical on 31 of 31 seeds)" or "YES (...)"; and, on REL, per arm the exposure line
"ROW 405 EXPOSURE <arm>: sessions s, attempts a a fact, facts seen f of 20, days a fact k".
EXPOSURE-EQUATED CELL (stage 2, rule fixed here): EQ = REL with the drill arm's attempts_per_skill set to
round(mean attempts a fact of the mastery arm on REL over the 31 seeds), so both arms retrieve each fact about equally
often; its E10 is read by the same rule.

QUESTION 3. (a) E10 arms: each arm's mean recall at day 44, latent R and clip share, and the mastery / drill ratio, on
REL, SD, CL, SD+CL and SPLIT40 (below). (b) KA-C08, the source's own design on the fact engine (Cepeda, Vul, Rohrer,
Wixted & Pashler 2008, pp. 1096-1098): a lesson (one study) then retrieval with the answer shown, cycling each fact until
it has been answered correctly once (max 10 cycles), on day 0; after a gap g, a second session of two retrieval passes
over every fact with the answer shown; a final test (recall p, no draw) RI days after the second session. Gaps 0, 1, 11,
21 at RI 35; 0 and 1 at RI 7; 20 facts (theirs 32), fresh branches of the job's world. Source (p. 1099): at RI 35 the
best included gap was 11 days, +59% recall over a zero gap, d .6; at RI 7 gap 1, +10%, d 1.3. Cepeda et al. 2006 Table 1
(p. 359): RI 8-30 days, massed 32.8% against spaced 62.2% (ratio 1.90). Registered band for the RI-35 ratio
recall(g 11) / recall(g 0): [1.2, 2.5] (the source's 1.59-1.90 widened for adult trivia against model facts and
20 items). Line per cell: "ROW 405 KA-C08 <cell>: ratio r [lo, hi] (95% over seeds), d d: INSIDE THE SOURCE BAND" |
"BELOW THE BAND, RIGHT SIGN" (1.02 <= r < 1.2) | "NO SPACING EFFECT" (.98 < r < 1.02) | "WRONG SIGN" (r <= .98) |
"ABOVE THE BAND" (r > 2.5).

PRIMARY VERDICT (registered; first that applies):
  1. "ROW 405: FLOOR FAIL: NOT READ (<checks>)".
  2. "ROW 405: E10 GAP IS AN ENGINE ARTEFACT (<paths>)" where <paths> lists, in the order SD, CL, FG, SH, every path p
     whose base form the gap rests on: OAT_p reads SETTLED FOR ADVICE: ARM AHEAD, or ALL reads SETTLED FOR ADVICE: ARM
     AHEAD and LOO_p does not read ARM AHEAD. SD counts only if Q2 reads YES. Names: SD "storage per session: same-day
     repeats grow memory as inter-day reviews do", CL "recall ceiling at .95", FG "FACT_G_STAB's growth", SH
     "FACT_FIX_SHOWN's shown-answer rule". QC is never listed (not a fact-engine path; its base form is dataset-derived).
  3. "ROW 405: E10 GAP REFLECTS EXPOSURE, NOT SPACING" if EQ reads SETTLED FOR ADVICE: ARM AHEAD and the drill arm
     retrieves each fact at least 1.5 times as often as the mastery arm on REL.
  4. "ROW 405: E10 IS CONSISTENT WITH THE SPACING SOURCE" if REL's E10 reads SETTLED FOR ADVICE: ARM AHEAD and KA-C08 on
     REL is INSIDE THE SOURCE BAND.
  5. "ROW 405: UNDECIDED".
  Every other qualifying line is printed beside the primary. The proposed fix or next row is named in the report, not
  applied.

BESIDE (deciding nothing): SPLIT5, SPLIT40, SPLIT65 = SD with FACT_G_STAB 5, 40, 65 (row 19's inter-day band and its
centre: the split rule asks row 401's refit to build); SPLIT40CL = SPLIT40 with CL; SDSHORT and SDFEW = SD under
the catalogue schedules SHORT [0,1,2,3,4] and FEW [0,7,14] (row 115's plumbing; design input).

COMPUTE AND PLACEMENT (section 11; local only). Row 403's E10-only jobs took 0.4 s
of readout each plus about 3 s of interpreter start; KA-C08 adds six short branches (well under a second, by the size of
run_facts). Peak about .4 GB a worker; 4 CPUs; 4 workers, nice 10, one BLAS thread each. Jobs: 32 cells + N0X2, PLUS,
MINUS, INERT, SPLIT5/40/65, SPLIT40CL, SDSHORT, SDFEW = 42 specs x 31 seeds = 1,302, about 1,302 x 4.5 s / 4 = 25 min;
stage 2 (EQ) 31 jobs. Launched detached (setsid nohup) with a tracked watcher (CLAUDE.md), resumable (a finished record
is never re-run; checkpoint = the per-job records, kept under the scratch's row405/records, not committed: aggregates
only go to diag/out/row405/).

AMENDMENT 1 (22 Nov 2026, Denver, 13:10; committed before the report is re-run under it). The registered report ran
once and printed "ROW 405: FLOOR FAIL: NOT READ (FL3b)"; its other lines were printed with it and were seen (disclosed;
nothing in the paths, cells, rules or verdict strings is changed). FL3b failed on its tolerance, not on the switch:
world.stab is float32 (world.py 1256), so S x FSRS-6's factor is stored rounded to float32. Only the cells with SD and
SH together fail (max |S - S x factor| 1.19e-7; the drill's credited same-day log-growth differs from FSRS-6's by
4.5e-9 a fact), because only there does a failure halve S below 2.13 days, where the factor exceeds 1 (above it the
factor is exactly 1 and the store is exact). The 1e-9 bound was below float32's resolution. Amended FL3b: every
same-day success's S equals FSRS-6's to 2.5e-7 absolute (float32 eps 1.19e-7 x the largest S at which the factor
exceeds 1, 2.13, rounded up), and the drill arm's credited same-day log-growth a fact equals the counterfactual to 1e-6;
the non-SD part (the wrappers change no S) is unchanged. The report gives the registered verdict beside the amended one.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row405_e10_diagnosis.py setup
    LDA_SCRATCH_DIR=<scratch> python3 diag/row405_e10_diagnosis.py go [hours]
    LDA_SCRATCH_DIR=<scratch> python3 diag/row405_e10_diagnosis.py report
"""
from __future__ import annotations

import itertools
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
sys.path.insert(0, str(WM))
import release_base as RB  # noqa: E402  (the release base, defined once:)
sys.path.remove(str(WM))
sys.path.insert(0, str(HERE))
import row108_advice as R108  # noqa: E402  (row 108's rule)
import row115_eval_defaults as R115  # noqa: E402  (row 115's readout and plumbing, row 109's E10-only narrowing)
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Lab, Readout, SPENT  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

REL = dict(RB.REL)
HARNESS = dict(RB.HARNESS)
SCR = _paths.scratch_root() / "row405"
LABDIR = SCR / "lab"
KEEP = SCR / "records"
OUT = HERE / "out" / "row405"
R403_KEEP = HERE / "out" / "row403" / "a1" / "records" / "rb-e10-n400" / "edit" / "REL"
PYPATH = [str(HERE), str(WM / "lab")]
SEEDS = sorted(SPENT)
assert len(SEEDS) == 31
DX = Readout.custom("row405_e10_diagnosis:dx_readout", {}, name="dx-e10-ka-n400")

PATHS = ["SD", "FG", "SH", "QC", "CL"]
NAMES = {"SD": "storage per session: same-day repeats grow memory as inter-day reviews do",
         "CL": "recall ceiling at .95", "FG": "FACT_G_STAB's growth", "SH": "FACT_FIX_SHOWN's shown-answer rule",
         "QC": "the quitting curve"}
FSRS6_SAME = (math.exp(0.5425 * (0 + 0.0912)), 0.0658)  # Good: e^(w17 (G - 3 + w18)), w19
DELTA = 0.30
CLIP_HI = 0.999
KA_CONDS = [(35, 0), (35, 1), (35, 11), (35, 21), (7, 0), (7, 1)]
KA_BAND = (1.2, 2.5)
ARM, REF = "game_based_mastery", "one_session_drill"
SHORT, FEW = [0, 1, 2, 3, 4], [0, 7, 14]


# ------------------------------------------------------------------------------------------------ specs
def cell_name(bits):
    on = [p for p, b in zip(PATHS, bits) if b]
    return "C_" + ("+".join(on) if on else "REL")


def cell_spec(bits=(0, 0, 0, 0, 0), extra_set=None, plan405=None, plan115=None):
    on = dict(zip(PATHS, bits))
    s = dict(REL)
    off = []
    if on["FG"]:
        s["FACT_G_STAB"] = 3.0
    if on["SH"]:
        s["FACT_FIX_SHOWN"] = 0
        off.append("FACT_FIX_SHOWN")
    if on["QC"]:
        s["QUIT_CURVE"] = 0
        off.append("QUIT_CURVE")
    for k, v in (extra_set or {}).items():
        assert k not in REL, k
        s[k] = v
    p = dict(plan405 or {})
    if on["SD"]:
        p["sd"] = True
    if on["CL"]:
        p["clip_test"] = True
    if off:
        p["off_base"] = off
    spec = {"set": s, "harness": dict(HARNESS)}
    plan = {}
    if p:
        plan["row405"] = p
    if plan115:
        plan["row115"] = plan115
    if plan:
        spec["plan"] = plan
    check = {**s, **{k: REL[k] for k in off}}
    RB.assert_settings(check, "row 405 spec")
    return spec


CELLS = [tuple(b) for b in itertools.product((0, 1), repeat=len(PATHS))]


def specs(n_eq=None) -> dict:
    sp = {cell_name(b): cell_spec(b) for b in CELLS}
    sp["C_REL"] = {"set": dict(REL), "harness": dict(HARNESS)}  # exactly row 403's REL spec content (FL1)
    sp["N0X2"] = cell_spec(extra_set={"NOTICE_0": 4.0})
    sp["PLUS"] = cell_spec(plan405={"plant": DELTA})
    sp["MINUS"] = cell_spec(plan405={"plant": -DELTA})
    sp["INERT"] = cell_spec(plan405={"inert": DELTA})
    sd = (1, 0, 0, 0, 0)
    for g in (5.0, 40.0, 65.0):
        sp[f"SPLIT{int(g)}"] = cell_spec(sd, extra_set={"FACT_G_STAB": g})
    sp["SPLIT40CL"] = cell_spec((1, 0, 0, 0, 1), extra_set={"FACT_G_STAB": 40.0})
    sp["SDSHORT"] = cell_spec(sd, plan115={"catalogue": {"spacing": {"sessions": SHORT}}})
    sp["SDFEW"] = cell_spec(sd, plan115={"catalogue": {"spacing": {"sessions": FEW}}})
    if n_eq is not None:
        sp["EQ"] = cell_spec(plan405={"eq_attempts": int(n_eq)})
    return sp


STAGE1 = None  # filled lazily: every spec but EQ


# ------------------------------------------------------------------------------------------------ job side
class Instr:
    """Counting wrappers on world.fact_update_stability and world.fact_recall_p, plus this file's switches."""

    def __init__(self, W, sw):
        import numpy as np
        self.np, self.W, self.sw = np, W, sw
        self.sd = bool(sw.get("sd"))
        self.clip_test = bool(sw.get("clip_test"))
        self.plant = float(sw.get("plant", 0.0))
        self.inert = float(sw.get("inert", 0.0))
        self.ka_mode = False
        self.orig_fus, self.orig_frp = W.fact_update_stability, W.fact_recall_p
        self.br = {}  # id(branch) -> state
        self.order = []
        self.end_day = None
        self.n_clip_calls = 0
        self.max_nonsd_change = 0.0
        self.max_sd_err = 0.0
        W.fact_update_stability, W.fact_recall_p = self.fus, self.frp

    def restore(self):
        self.W.fact_update_stability, self.W.fact_recall_p = self.orig_fus, self.orig_frp

    def st(self, w):
        np = self.np
        k = id(w)
        if k not in self.br:
            n = w.theta.shape[0]
            self.br[k] = {"w": w, "ka": self.ka_mode, "cal0": None, "test_after": None,
                          "day_seen": np.full(w.stab.shape, -10 ** 9, np.int64),
                          "item_day": np.full(w.stab.shape, -10 ** 9, np.int64),
                          "ndays": np.zeros(w.stab.shape, np.int32), "seen": np.zeros(w.stab.shape, bool),
                          "att": np.zeros(n), "succ": np.zeros(n), "sess": np.zeros(n),
                          "last_day": np.full(n, -10 ** 9, np.int64), "lg_first": np.zeros(n), "lg_same": np.zeros(n),
                          "lg_same_fsrs": np.zeros(n), "n_same": np.zeros(n), "tests": {}, "facts": None}
            if not self.ka_mode:
                self.order.append(k)
        return self.br[k]

    def fus(self, w, idx, item, success, p, cal, study=False, feedback=False):
        np = self.np
        s = self.st(w)
        if study and s["cal0"] is None:
            s["cal0"] = int(cal)
            s["facts"] = (np.asarray(idx).copy(), np.asarray(item).copy())
            if self.end_day is not None and not s["ka"]:
                s["test_after"] = int(cal) + int(self.end_day)
        Sb = w.stab[idx, item].astype(float).copy()
        same = s["day_seen"][idx, item] == cal
        self.orig_fus(w, idx, item, success, p, cal, study=study, feedback=feedback)
        if not study:
            succ = np.asarray(success, bool)
            eng = w.stab[idx, item].astype(float)
            fs = np.where(Sb > 0, np.maximum(1.0, FSRS6_SAME[0] * np.maximum(Sb, 1e-12) ** -FSRS6_SAME[1]), 1.0)
            m = same & succ & (Sb > 0)
            if self.sd and m.any():
                w.stab[idx[m], item[m]] = Sb[m] * fs[m]
            Sa = w.stab[idx, item].astype(float)
            if self.sd:
                self.max_sd_err = max(self.max_sd_err, float(np.max(np.abs(Sa[m] - Sb[m] * fs[m]), initial=0.0)))
            else:
                self.max_nonsd_change = max(self.max_nonsd_change, float(np.max(np.abs(Sa - eng), initial=0.0)))
            lg = np.where(succ & (Sb > 0), np.log(np.maximum(Sa, 1e-300) / np.maximum(Sb, 1e-300)), 0.0)
            np.add.at(s["lg_same"], idx[same], lg[same])
            np.add.at(s["lg_first"], idx[~same], lg[~same])
            np.add.at(s["lg_same_fsrs"], idx[m], np.log(fs[m]))
            np.add.at(s["n_same"], idx[m], 1)
            np.add.at(s["att"], idx, 1)
            np.add.at(s["succ"], idx[succ], 1)
            s["seen"][idx, item] = True
            newd = s["item_day"][idx, item] != cal
            s["ndays"][idx[newd], item[newd]] += 1
            s["item_day"][idx, item] = cal
            ul = np.unique(idx)
            nd = s["last_day"][ul] != cal
            s["sess"][ul[nd]] += 1
            s["last_day"][ul] = cal
        s["day_seen"][idx, item] = cal

    def _p(self, w, every, items, diff, cal, m, hi):
        np, W = self.np, self.W
        R = np.clip(W.retrievability(w.stab[every[m], items[m]], cal - w.rev_day[every[m], items[m]]), 0.02, hi)
        boost = W.MEM_FAST * np.exp(-(cal - w.last_seen[every[m], items[m]]) / W.MEM_FAST_DAYS)
        x = np.log(R / (1 - R)) + boost - diff[m]
        if W.FACT_FIX:
            x = x + W.fact_u(w)[every[m]]
        return 1 / (1 + np.exp(-x))

    def frp(self, w, every, items, diff, cal, who=None):
        np = self.np
        out = self.orig_frp(w, every, items, diff, cal, who)
        s = self.br.get(id(w))
        if s is None or s["test_after"] is None or cal <= s["test_after"]:
            return out
        m = slice(None) if who is None else who
        chk = self._p(w, every, items, diff, cal, m, 0.95)
        assert np.allclose(chk, out, rtol=0, atol=1e-12), "re-computed recall at .95 differs from the engine's"
        if self.clip_test:
            out = self._p(w, every, items, diff, cal, m, CLIP_HI)
            self.n_clip_calls += 1
        unpl = out
        if not s["ka"]:
            lo = np.log(out / (1 - out))
            if self.plant:
                lo = lo + self.plant * (s["ndays"][every[m], items[m]] >= 2)
            if self.inert:
                lo = lo + self.inert
            if self.plant or self.inert:
                out = 1 / (1 + np.exp(-lo))
        if who is None:
            n = w.theta.shape[0]
            S = w.stab[every, items].astype(float)
            Rl = self.W.retrievability(S, cal - w.rev_day[every, items])
            s["tests"][int(cal - s["test_after"])] = {
                "p": out.reshape(n, -1).mean(1), "p_unplanted": unpl.reshape(n, -1).mean(1),
                "R_latent": float(Rl.mean()), "clip_share": float((Rl >= 0.95).mean()),
                "S_median": float(np.median(S)), "S_geomean": float(np.exp(np.log(np.maximum(S, 1e-12)).mean()))}
        return out

    def arm_summary(self, s, name):
        np = self.np
        nf = self.W.ITEMS_PER_COMP
        ev, it = s["facts"]
        out = {"arm": name, "sessions": float(s["sess"].mean()), "attempts_per_learner": float(s["att"].mean()),
               "attempts_per_fact": float(s["att"].mean() / nf), "success_rate": float(s["succ"].sum() / max(s["att"].sum(), 1)),
               "facts_seen": float(s["seen"][ev, it].reshape(-1, nf).sum(1).mean()),
               "days_per_fact": float(s["ndays"][ev, it].mean()),
               "lg_first_per_fact": float(s["lg_first"].mean() / nf), "lg_same_per_fact": float(s["lg_same"].mean() / nf),
               "lg_same_fsrs_per_fact": float(s["lg_same_fsrs"].mean() / nf),
               "same_successes_per_fact": float(s["n_same"].mean() / nf)}
        tot = out["lg_first_per_fact"] + out["lg_same_per_fact"]
        out["same_share"] = out["lg_same_per_fact"] / tot if tot > 0 else float("nan")
        out["tests"] = {str(k): {kk: (float(np.mean(v)) if kk.startswith("p") else v) for kk, v in t.items()}
                        for k, t in s["tests"].items()}
        return out


def _ka_c08(W, P, seed, instr):
    """Cepeda et al. 2008's design on the fact engine (docstring KA-C08); per condition, per-learner final recall."""
    import numpy as np
    instr.ka_mode = True
    w = W.build(seed)
    k = W.comp(W.TYPING, 3)
    n = W.N_LEARNERS
    res = {}
    for ri, gap in KA_CONDS:
        b = W.branch(w)
        every, items, diff, recall_p = P._facts(b, k, 2.0, 7701)
        cal0 = W.calendar(b.day)
        W.fact_update_stability(b, every, items, None, np.zeros(len(items)), cal0, study=True)
        b.last_seen[every, items] = cal0
        done = np.zeros(len(items), bool)
        for _ in range(10):
            who = ~done
            if not who.any():
                break
            p = recall_p(cal0, who)
            y = b.rng.random(len(p)) < p
            W.fact_update_stability(b, every[who], items[who], y, p, cal0, feedback=True)
            b.last_seen[every[who], items[who]] = cal0
            done[np.flatnonzero(who)[y]] = True
        cal2 = cal0 + gap
        for _ in range(2):
            p = recall_p(cal2)
            y = b.rng.random(len(p)) < p
            W.fact_update_stability(b, every, items, y, p, cal2, feedback=True)
            b.last_seen[every, items] = cal2
        instr.st(b)["test_after"] = int(cal2)
        f = recall_p(cal2 + ri).reshape(n, -1).mean(1)
        res[f"ri{ri}_g{gap}"] = {"mean": float(f.mean()), "sd": float(f.std(ddof=1)), "unlearned_share": float((~done).mean())}
    instr.ka_mode = False
    return res


def dx_readout(root, spec, seed, params):
    import compile as C
    import numpy as np
    import patterns as P
    import quit_curve as QC
    import world as W
    sw = dict((spec.get("plan") or {}).get("row405") or {})
    assert set(sw) <= {"sd", "clip_test", "plant", "inert", "eq_attempts", "off_base"}, sw
    off = list(sw.get("off_base", []))
    assert set(off) <= {"FACT_FIX_SHOWN", "QUIT_CURVE"}, off
    inner = {k: v for k, v in spec.items() if k != "plan"}
    if (spec.get("plan") or {}).get("row115"):
        inner["plan"] = {"row115": spec["plan"]["row115"]}
    took = []
    _sw = QC._set_world

    def set_world(W_, sets, defaults):
        _sw(W_, sets, defaults)
        vals = {k: getattr(W_, k) for k in REL}
        for k in off:
            assert vals[k] == type(vals[k])(spec["set"][k]), (k, vals[k])
        if off:
            RB.assert_settings({**vals, **{k: REL[k] for k in off}}, "row 405 job")
        else:
            RB.assert_module(W_)
        took.append({**vals, "FACT_G_STAB": W_.FACT_G_STAB, "NOTICE_0": W_.NOTICE_0})

    QC._set_world = set_world
    instr = Instr(W, sw)
    _cd = C.compile_design
    seen = {}

    def compile_design(spec_, *a, **k):
        plan = _cd(spec_, *a, **k)
        instr.end_day = int(plan["checks"]["end_day"])
        seen["arms"] = [a_["name"] for a_ in plan["arms"]]
        if sw.get("eq_attempts") is not None:
            n_eq = int(sw["eq_attempts"])
            hit = 0
            for a_ in plan["arms"]:
                if a_["name"] != REF:
                    continue
                for sess in a_["sessions"]:
                    for op in sess["ops"]:
                        if op.get("op") != "lesson":
                            assert not op.get("mastery") and "attempts_per_skill" in op, op
                            op["attempts_per_skill"] = n_eq
                            hit += 1
            assert hit == 1, hit
        return plan

    C.compile_design = compile_design
    try:
        r = R115.adv_readout(root, inner, seed, {"e10": True})
        assert len(instr.order) == len(seen["arms"]), (len(instr.order), seen)
        arms = {nm: instr.arm_summary(instr.br[k], nm) for nm, k in zip(seen["arms"], instr.order)}
        # expected raw-d shift of a planted run: planted minus unplanted delayed_30 means, arm minus reference
        e30 = {nm: instr.br[k]["tests"].get(30) for nm, k in zip(seen["arms"], instr.order)}
        exp_shift = float((e30[ARM]["p"].mean() - e30[ARM]["p_unplanted"].mean())
                          - (e30[REF]["p"].mean() - e30[REF]["p_unplanted"].mean()))
        unpl_d = float(e30[ARM]["p_unplanted"].mean() - e30[REF]["p_unplanted"].mean())
        QC._set_world(W, dict(spec["set"]), {})  # KA-C08: the same settings, a fresh build
        W.N_LEARNERS = 400
        ka = _ka_c08(W, P, seed, instr)
    finally:
        QC._set_world = _sw
        C.compile_design = _cd
        instr.restore()
    r["stats"]["dx"] = {"arms": arms, "expected_d_shift": exp_shift, "unplanted_d": unpl_d,
                        "n_clip_calls": instr.n_clip_calls, "max_nonsd_change": instr.max_nonsd_change,
                        "max_sd_err": instr.max_sd_err, "switches": sw}
    r["stats"]["ka"] = ka
    r["stats"]["rel_took"] = [dict(t) for t in {json.dumps(t, sort_keys=True): t for t in took}.values()]
    return r


# ------------------------------------------------------------------------------------------------ parent side
def lab():
    return Lab(LABDIR, keep=KEEP)


def setup():
    L = lab()
    sha = L.freeze()
    sys.path.insert(0, str(L.dir / "edit" / layout.MODEL_REL))
    import world as W
    assert W.FACT_G_STAB == 15.0 and W.NOTICE_0 == 2.0 and W.FACT_G_S_STUDY == 6.75 and W.FACT_G_STUDY_FRAC == 0.0
    for k, v in specs().items():
        L.add_spec(k, v)
    print("clone at", sha, "in", L.dir)


def _run(L, jobs, deadline):
    r = L.run(jobs, workers=4, deadline=deadline, quiet=False)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def _load(L, name, seeds=SEEDS):
    r = L.load(DX, "edit", name, seeds, strict=True)
    assert len(r) == len(seeds), (name, len(r))
    return sorted(r, key=lambda x: x["seed"])


def n_eq_from(L):
    rel = _load(L, "C_REL")
    import numpy as np
    return int(round(float(np.mean([r["stats"]["dx"]["arms"][ARM]["attempts_per_fact"] for r in rel]))))


def go(hours):
    deadline = time.time() + float(hours) * 3600
    L = lab()
    j = lambda sp, s: L.job(DX, "edit", sp, s, pythonpath=PYPATH)  # noqa: E731
    names1 = [k for k in specs() if k != "EQ"]
    t0 = time.time()
    order = ["C_REL", "N0X2", "PLUS", "MINUS", "INERT"] + [n for n in names1 if n not in ("C_REL", "N0X2", "PLUS", "MINUS", "INERT")]
    if not _run(L, [j(n, s) for n in order for s in SEEDS], deadline):
        return print("chunk ended; run go again", flush=True)
    print(f"stage 1 done in {time.time() - t0:.0f} s", flush=True)
    n_eq = n_eq_from(L)
    sp = specs(n_eq)
    L.add_spec("EQ", sp["EQ"])
    (SCR / "n_eq.json").write_text(json.dumps({"n_eq": n_eq}) + "\n")
    t0 = time.time()
    if not _run(L, [j("EQ", s) for s in SEEDS], deadline):
        return print("chunk ended; run go again", flush=True)
    print(f"stage 2 (EQ at {n_eq}) done in {time.time() - t0:.0f} s; all runs done; run report", flush=True)


# ------------------------------------------------------------------------------------------------ reading
def _gd(recs):
    return [r["stats"]["comp"]["E10"]["g"] for r in recs], [r["stats"]["comp"]["E10"]["d"] for r in recs]


def _brief(s):
    p = s["primary"]
    return {"g": s["g"], "se_g": s["se_g"], "I3": p["I3"], "label": p["label"], "d": s["d"], "se_d": s["se_d"],
            "sensitivity": s.get("sensitivity")}


def _fmt(b):
    return f"g {b['g']:+.4f} [{b['I3'][0]:+.4f}, {b['I3'][1]:+.4f}] {b['label']}"


def _arm_mean(recs, arm, key):
    import numpy as np
    return float(np.mean([r["stats"]["dx"]["arms"][arm][key] for r in recs]))


def _test(recs, arm, lag, key):
    import numpy as np
    return float(np.mean([r["stats"]["dx"]["arms"][arm]["tests"][str(lag)][key] for r in recs]))


def shapley(vals):
    """vals: {bits: per-seed array}; returns {path: per-seed phi array}."""
    import numpy as np
    n = len(PATHS)
    phi = {}
    for i, p in enumerate(PATHS):
        tot = 0
        for b in CELLS:
            if b[i]:
                continue
            k = sum(b)
            wgt = math.factorial(k) * math.factorial(n - k - 1) / math.factorial(n)
            b1 = tuple(1 if j == i else x for j, x in enumerate(b))
            tot = tot + wgt * (np.asarray(vals[b1]) - np.asarray(vals[b]))
        phi[p] = tot
    return phi


def ka_line(cell, recs):
    import numpy as np
    r11 = np.array([x["stats"]["ka"]["ri35_g11"]["mean"] for x in recs])
    r0 = np.array([x["stats"]["ka"]["ri35_g0"]["mean"] for x in recs])
    s11 = np.array([x["stats"]["ka"]["ri35_g11"]["sd"] for x in recs])
    s0 = np.array([x["stats"]["ka"]["ri35_g0"]["sd"] for x in recs])
    ratio = r11 / r0
    d = (r11 - r0) / np.sqrt((s11 ** 2 + s0 ** 2) / 2)
    rm, se = float(ratio.mean()), float(ratio.std(ddof=1) / math.sqrt(len(ratio)))
    from scipy import stats as st
    t = st.t.ppf(0.975, len(ratio) - 1)
    if rm > KA_BAND[1]:
        tag = "ABOVE THE BAND"
    elif rm >= KA_BAND[0]:
        tag = "INSIDE THE SOURCE BAND"
    elif rm >= 1.02:
        tag = "BELOW THE BAND, RIGHT SIGN"
    elif rm > 0.98:
        tag = "NO SPACING EFFECT"
    else:
        tag = "WRONG SIGN"
    conds = {c: float(np.mean([x["stats"]["ka"][c]["mean"] for x in recs])) for c in recs[0]["stats"]["ka"]}
    r7 = float(np.mean([x["stats"]["ka"]["ri7_g1"]["mean"] / x["stats"]["ka"]["ri7_g0"]["mean"] for x in recs]))
    return {"ratio": rm, "ci95": [rm - t * se, rm + t * se], "d": float(d.mean()), "tag": tag, "conds": conds,
            "ri7_ratio_g1_g0": r7,
            "line": f"ROW 405 KA-C08 {cell}: ratio {rm:.3f} [{rm - t * se:.3f}, {rm + t * se:.3f}], d {float(d.mean()):+.2f}: {tag}"}


REGISTERED_TOL = (1e-9, 1e-9)  # FL3b as registered
AMENDED_TOL = (2.5e-7, 1e-6)  # Amendment 1: float32 storage


def report():
    """Amendment 1: the floor is read under the registered and the amended FL3b; the primary verdict is the amended one."""
    global SD_TOL, LG_TOL
    SD_TOL, LG_TOL = REGISTERED_TOL
    reg = _report(write=False)
    SD_TOL, LG_TOL = AMENDED_TOL
    out = _report(write=False)
    out["registered_verdict"] = reg["verdict"]
    out["registered_floor_checks"] = reg["floor"]["checks"]
    out["amendment"] = "Amendment 1: FL3b at float32 tolerance (max S error 2.5e-7, drill log-growth 1e-6)"
    _write(out)


SD_TOL, LG_TOL = AMENDED_TOL


def _report(write=True):
    import numpy as np
    L = lab()
    names = list(specs())
    n_eq_f = SCR / "n_eq.json"
    n_eq = json.loads(n_eq_f.read_text())["n_eq"] if n_eq_f.exists() else None
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS; a diagnosis on the release base, not a fit",
           "commit": L.meta["commit"], "base": {"set": REL, "harness": HARNESS}, "margin": R108.M, "k": R108.K,
           "n_eq": n_eq}
    recs = {n: _load(L, n) for n in names}
    if n_eq is not None:
        recs["EQ"] = _load(L, "EQ")
    summ = {n: R108.summarise(*_gd(v)) for n, v in recs.items()}
    rel = recs["C_REL"]
    # ---------------- floor
    k403 = lambda s: json.loads((R403_KEEP / f"seed{s}.json").read_text())  # noqa: E731
    fl1 = {}
    for r in rel:
        o = k403(r["seed"])
        c, oc = r["stats"]["comp"]["E10"], o["stats"]["comp"]["E10"]
        fl1[r["seed"]] = (r["digest"] == o["digest"] and all(c[f] == oc[f] for f in ("d", "g", "sd_arm", "sd_ref")))
    FL1 = all(fl1.values())
    FL2 = all(a["digest"] == b["digest"] for a, b in zip(recs["N0X2"], rel))
    took_bad = []
    for n, v in recs.items():
        want = specs(n_eq)[n]["set"] if n != "EQ" else specs(n_eq)["EQ"]["set"]
        for r in v:
            for t in r["stats"]["rel_took"]:
                for k_ in list(REL) + ["FACT_G_STAB", "NOTICE_0"]:
                    exp = want.get(k_, {"FACT_G_STAB": 15.0, "NOTICE_0": 2.0}.get(k_))
                    if t[k_] != exp:
                        took_bad.append(f"{n} seed {r['seed']}: {k_} {t[k_]} != {exp}")
    sd_cells = [n for n in recs if (specs(n_eq).get(n, {}).get("plan") or {}).get("row405", {}).get("sd")]
    cl_cells = [n for n in recs if (specs(n_eq).get(n, {}).get("plan") or {}).get("row405", {}).get("clip_test")]
    fl3b = all(r["stats"]["dx"]["max_sd_err"] <= SD_TOL for n in sd_cells for r in recs[n]) and all(
        r["stats"]["dx"]["max_nonsd_change"] == 0.0 for n in recs if n not in sd_cells for r in recs[n])
    fl3b_drill = all(abs(r["stats"]["dx"]["arms"][REF]["lg_same_per_fact"] - r["stats"]["dx"]["arms"][REF]["lg_same_fsrs_per_fact"]) <= LG_TOL
                     for n in sd_cells for r in recs[n])
    fl3c = all(r["stats"]["dx"]["n_clip_calls"] > 0 for n in cl_cells for r in recs[n]) and all(
        r["stats"]["dx"]["n_clip_calls"] == 0 for n in recs if n not in cl_cells for r in recs[n])
    FL3 = {"a_took": not took_bad, "b_sd_exact": fl3b and fl3b_drill, "c_clip": fl3c, "bad": took_bad[:20]}
    base = summ["C_REL"]
    fl4 = {}
    for n, want in (("PLUS", "SETTLED FOR ADVICE: ARM AHEAD"), ("MINUS", "SETTLED FOR ADVICE: REFERENCE AHEAD")):
        rd = np.array(_gd(recs[n])[1]) - np.array(_gd(rel)[1])
        ex = np.array([r["stats"]["dx"]["expected_d_shift"] for r in recs[n]])
        ok_size = bool(np.all(np.sign(rd) == np.sign(ex)) and abs(rd.mean() - ex.mean()) <= 0.05 * abs(ex.mean()))
        fl4[n] = {"label": summ[n]["primary"]["label"], "g": summ[n]["g"], "read_d_shift": float(rd.mean()),
                  "expected_d_shift": float(ex.mean()), "size_ok": ok_size,
                  "pass": summ[n]["primary"]["label"] == want and ok_size}
    FL4 = all(v["pass"] for v in fl4.values())
    gi = np.array(_gd(recs["INERT"])[0]) - np.array(_gd(rel)[0])
    FL5d = {"g_shift": float(gi.mean()), "label": summ["INERT"]["primary"]["label"],
            "pass": abs(float(gi.mean())) <= 0.02 and summ["INERT"]["primary"]["label"] == base["primary"]["label"]}
    gv = {b: np.array(_gd(recs[cell_name(b)])[0]) for b in CELLS}
    gv[(0,) * 5] = np.array(_gd(rel)[0])
    dv = {b: np.array(_gd(recs[cell_name(b)])[1]) for b in CELLS}
    dv[(0,) * 5] = np.array(_gd(rel)[1])
    phi_g, phi_d = shapley(gv), shapley(dv)
    ALLB = (1,) * 5
    ident = float(np.max(np.abs(sum(phi_g.values()) - (gv[ALLB] - gv[(0,) * 5]))))
    FL6 = ident <= 1e-9
    checks = {"FL1": FL1, "FL2": FL2, "FL3a": FL3["a_took"], "FL3b": FL3["b_sd_exact"], "FL3c": FL3["c_clip"],
              "FL4": FL4, "FL5": FL5d["pass"], "FL6": FL6}
    out["floor"] = {"FL1_reproduces_row403_a1": fl1, "FL2_notice0_inert": FL2, "FL3": FL3, "FL4_plants": fl4,
                    "FL5_inert_family": FL5d, "FL6_identity_max_err": ident, "checks": checks}
    failed = [k for k, v in checks.items() if not v]
    # ---------------- question 1: the factorial
    cells = {cell_name(b): {"bits": dict(zip(PATHS, b)), **_brief(summ[cell_name(b)] if b != (0,) * 5 else base)} for b in CELLS}
    q1, path_lines = {}, []
    for i, p in enumerate(PATHS):
        oat = tuple(1 if j == i else 0 for j in range(5))
        loo = tuple(0 if j == i else 1 for j in range(5))
        so, sl = _brief(summ[cell_name(oat)]), _brief(summ[cell_name(loo)])
        ph, pd_ = phi_g[p], phi_d[p]
        q1[p] = {"OAT": so, "LOO": sl, "phi_g": float(ph.mean()), "phi_g_se": float(ph.std(ddof=1) / math.sqrt(len(ph))),
                 "phi_d": float(pd_.mean()), "phi_d_se": float(pd_.std(ddof=1) / math.sqrt(len(pd_))),
                 "reaches": bool(np.any(dv[oat] != dv[(0,) * 5]))}
        path_lines.append(f"ROW 405 PATH {p} ({NAMES[p]}): OAT {_fmt(so)}; LOO {_fmt(sl)}; phi {q1[p]['phi_g']:+.4f} "
                          f"({q1[p]['phi_g_se']:.4f})")
    qc_same = sum(int(a["digest"] == b["digest"]) for a, b in zip(recs[cell_name((0, 0, 0, 1, 0))], rel))
    qc_line = (f"ROW 405 QC REACHES E10: NO (bit-identical on {qc_same} of 31 seeds)" if qc_same == 31 else
               f"ROW 405 QC REACHES E10: YES (bit-identical on {qc_same} of 31 seeds)")
    allb = _brief(summ[cell_name(ALLB)])
    exp_lines, exposure = [], {}
    for arm in (REF, ARM):
        e = {k_: _arm_mean(rel, arm, k_) for k_ in ("sessions", "attempts_per_fact", "facts_seen", "days_per_fact",
                                                   "success_rate", "lg_first_per_fact", "lg_same_per_fact",
                                                   "lg_same_fsrs_per_fact", "same_successes_per_fact")}
        e["same_share"] = e["lg_same_per_fact"] / (e["lg_same_per_fact"] + e["lg_first_per_fact"])
        exposure[arm] = e
        exp_lines.append(f"ROW 405 EXPOSURE {arm}: sessions {e['sessions']:.2f}, attempts {e['attempts_per_fact']:.2f} a fact, "
                         f"facts seen {e['facts_seen']:.2f} of 20, days a fact {e['days_per_fact']:.2f}")
    exposure_by_cell = {n: {arm: {k_: _arm_mean(v, arm, k_) for k_ in ("sessions", "attempts_per_fact", "facts_seen",
                                                                        "lg_first_per_fact", "lg_same_per_fact")}
                            for arm in (REF, ARM)} for n, v in recs.items()}
    out["q1"] = {"cells": cells, "paths": q1, "ALL": allb, "path_lines": path_lines, "qc_line": qc_line,
                 "exposure_REL": exposure, "exposure_lines": exp_lines, "exposure_by_cell": exposure_by_cell}
    # ---------------- question 2
    dr = exposure[REF]
    q2_yes = dr["same_share"] >= 0.5 and dr["lg_same_per_fact"] - dr["lg_same_fsrs_per_fact"] >= math.log(2)
    q2 = (f"ROW 405 Q2: DRILL CREDITED WITH SAME-DAY GROWTH: {'YES' if q2_yes else 'NO'} (same-day share "
          f"{dr['same_share']:.3f}; credited {dr['lg_same_per_fact']:.2f} log units a fact against FSRS-6's "
          f"{dr['lg_same_fsrs_per_fact']:.2f}; mastery arm share {exposure[ARM]['same_share']:.3f}, "
          f"{exposure[ARM]['lg_same_per_fact']:.2f} vs {exposure[ARM]['lg_same_fsrs_per_fact']:.2f})")
    out["q2"] = {"yes": bool(q2_yes), "line": q2}
    # ---------------- question 3
    ret = {}
    for n in ["C_REL", "C_SD", "C_CL", "C_SD+CL", "SPLIT40", "SPLIT40CL", "C_FG", "C_SD+FG"] + (["EQ"] if n_eq else []):
        if n not in recs:
            continue
        v = recs[n]
        row = {arm: {"p44": _test(v, arm, 30, "p"), "R_latent44": _test(v, arm, 30, "R_latent"),
                     "clip_share44": _test(v, arm, 30, "clip_share"), "S_median44": _test(v, arm, 30, "S_median")}
               for arm in (REF, ARM)}
        row["ratio_mastery_over_drill"] = row[ARM]["p44"] / row[REF]["p44"]
        ret[n] = row
    ka = {n: ka_line(n, v) for n, v in recs.items() if n in ["C_REL", "C_SD", "C_CL", "C_SD+CL", "C_FG", "C_SH", "C_QC",
                                                              "SPLIT5", "SPLIT40", "SPLIT65", "SPLIT40CL", "C_SD+FG",
                                                              cell_name(ALLB)]}
    out["q3"] = {"e10_retention": ret, "ka_c08": ka,
                 "source": {"cepeda2008_p1099": {"ri35_best_gap": 11, "gain": 0.59, "d": 0.6, "ri7_best_gap": 1,
                                                 "ri7_gain": 0.10, "ri7_d": 1.3},
                            "cepeda2006_table1_p359": {"ri": "8-30 days", "massed": 32.8, "spaced": 62.2, "se": 8.8},
                            "band_ratio": list(KA_BAND)}}
    # ---------------- beside
    out["beside"] = {n: _brief(summ[n]) for n in ["SPLIT5", "SPLIT40", "SPLIT65", "SPLIT40CL", "SDSHORT", "SDFEW",
                                                   "PLUS", "MINUS", "INERT", "N0X2"] + (["EQ"] if n_eq else [])}
    # ---------------- verdict
    lines = []
    if failed:
        verdict = f"ROW 405: FLOOR FAIL: NOT READ ({', '.join(failed)})"
    else:
        art = []
        for p in ("SD", "CL", "FG", "SH"):
            o = q1[p]["OAT"]["label"] == "SETTLED FOR ADVICE: ARM AHEAD"
            nec = allb["label"] == "SETTLED FOR ADVICE: ARM AHEAD" and not q1[p]["LOO"]["label"].endswith("ARM AHEAD")
            if (o or nec) and (p != "SD" or q2_yes):
                art.append(p)
        if art:
            lines.append("ROW 405: E10 GAP IS AN ENGINE ARTEFACT (" + "; ".join(NAMES[p] for p in art) + ")")
        if n_eq is not None and summ["EQ"]["primary"]["label"] == "SETTLED FOR ADVICE: ARM AHEAD" and \
                exposure[REF]["attempts_per_fact"] >= 1.5 * exposure[ARM]["attempts_per_fact"]:
            lines.append("ROW 405: E10 GAP REFLECTS EXPOSURE, NOT SPACING")
        if base["primary"]["label"] == "SETTLED FOR ADVICE: ARM AHEAD" and ka["C_REL"]["tag"] == "INSIDE THE SOURCE BAND":
            lines.append("ROW 405: E10 IS CONSISTENT WITH THE SPACING SOURCE")
        verdict = lines[0] if lines else "ROW 405: UNDECIDED"
        out["artefact_paths"] = art
    out["verdict"] = verdict
    out["verdict_lines"] = lines
    if write:
        _write(out)
    return out


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    if "registered_verdict" in out:
        print("REGISTERED:", out["registered_verdict"], json.dumps(out["registered_floor_checks"]))
    print(out["verdict"])
    print(json.dumps(out["floor"]["checks"]))
    for k in ("q1",):
        if k in out:
            for ln in out[k]["path_lines"] + [out[k]["qc_line"]] + out[k]["exposure_lines"]:
                print(ln)
            print("ALL", _fmt(out[k]["ALL"]))
    if "q2" in out:
        print(out["q2"]["line"])
    if "q3" in out:
        for n, v in out["q3"]["ka_c08"].items():
            print(v["line"])
        for n, v in out["q3"]["e10_retention"].items():
            print(n, {a: round(v[a]["p44"], 4) for a in (REF, ARM)}, round(v["ratio_mastery_over_drill"], 3))
    for n, v in out.get("beside", {}).items():
        print("beside", n, _fmt(v))
    for ln in out.get("verdict_lines", []):
        print(ln)


if __name__ == "__main__":
    a = sys.argv[2:]
    {"setup": setup, "go": lambda: go(a[0] if a else 1.9), "report": report}[sys.argv[1]]()
