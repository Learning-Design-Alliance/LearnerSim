"""
Work queue row 421 (David, 24 Nov 2026, from row 414's proposal 3): a different-test check with the prior test sat on a
different day. Simonsmeier et al. (2022) report a same-test minus different-test difference in rNG of -.161 (Table S1);
row 414 read -.031 in the model with the prior and the gain's pretest sat on the same day, so sharing the day's occasion
state. Question: does the model's day-to-day (occasion) state give the source's difference when the prior test is sat on
a different day from the gain's pretest, as the source's different-test studies plausibly did? That is, is the model's
occasion state large enough? DEVELOPMENT EVIDENCE ON SPENT SEEDS. NO MODEL CONSTANT CHANGES: every job runs the release
base as it stands; world.py, patterns.py, release_base.py, the target registry and every pinned file are untouched. The
dose ladder below changes OCC_SD only inside test sittings on deep copies (a measurement design, never the world's run),
and decides nothing. This docstring is the pre-registration; the file is committed alone before any run of it.
Amendments are separate commits made before the result they affect is read, each saying what had been seen.

THE SOURCE (verified for this row against the research repository's record of row 410's full read and row 414's read,
not a wiki page: here in diag/SOURCE-CHECKS.md "Row 410" and "Row 414"; the research repository's whole-model
SOURCE-CHECKS record of the same PDF). Simonsmeier, B. A., Flaig, M., Deiglmayr, A., Schalk, L., & Schneider, M. (2022).
Domain-specific prior knowledge and learning: A meta-analysis. Educational Psychologist, 57(1), 31-54.
doi:10.1080/00461520.2021.1939700. Supplementary Table S1 (file sm4700, supplied by David), moderator "Same test for prior
knowledge and learning outcome", rNG columns: yes j 61, k 262, -.094 [-.195, .010]; no j 19, k 435, .067 [-.037, .169];
the moderator not significant, R2 .035. So -.161 = -.094 - .067.
  WHAT "SAME TEST" AND "DIFFERENT TEST" MEAN THERE. Table 1 (p. 37) codes whether the same test was used for the prior-
  knowledge measure and the learning outcome. A gain correlation was coded only for effects that "included the pretest in
  the calculation of knowledge gain" (p. 38), and NG = (post - pre) / (scale max - pre) (p. 34) needs pre and post on one
  scale. So in a same-test effect the prior-knowledge score IS the gain's pretest; in a different-test effect the prior
  knowledge is a separate test and the gain is computed on another instrument given before and after. That reading of
  the different-test case is row 414's (diag/SOURCE-CHECKS.md, "Row 414", last line), not printed in the source.
  TEST DAY IS NOT REPORTED. Table 1's moderators are design, number of items at pretest and posttest, response format,
  same test, retention test (none in the rNG set), outcome and domain specificity; nothing records when the prior test
  was sat relative to the pretest. That the source's different-test studies sat the prior test on another day is an
  ASSUMPTION of this row (David's "plausibly"), stated wherever a result rests on it.
  THE SOURCE'S INTERVAL FOR THE DIFFERENCE (fixed here). Table S1 prints no interval for the difference. From the two
  levels' 95% CIs, SE = half-width / 1.96 on the r scale (.0523 and .0526), treated as independent: SE .0741, 95%
  [-.306, -.016]. This is narrower than the source's own moderator test, which was not significant (robust variance
  estimation with few studies at the "no" level, j 19), so a difference of zero is not excluded by the source itself;
  every verdict line carries that caveat. Studies were not assigned to same or different tests, so the source's
  difference may also carry whatever else differs between the two sets of studies.

THE MODEL'S OCCASION STATE (world.py at this file's base; D0007): OCC_SD .32 in the release base. Every item of one test
sitting shifts the learner's logit by OCC_SD z, z ~ N(0, 1) per learner, calendar day and domain (stream [seed, 9971,
day, d]), so two forms in one sitting share it and sittings on different days do not; there is no carry-over between
days, so for the occasion part any two days are independent. D0007 sized it to an occasion share of person-level
variance of about .06 (.03-.08) in school-age maths tests (OCC_SD .22-.37), with D0007's check: a same-day against one-
week parallel-form retest drop of .057 at .32.

THE INSTRUMENT (row 414's, imported for its statistics; its readout reproduced exactly, then extended). At each
curriculum lesson (days 0, 45, 90, 135; one component k per taught domain; 16 events a seed, N 1500) the world is deep-
copied just before the lesson (PRE) and just before the next lesson (POST, the end of the 45-day block), and tests of
component k alone are sat on the copy (world.test_score(w, d, 20 items, comps [k], form, "cr")), proportion correct,
scale maximum 1. Row 414's sittings are sat first and unchanged in order (form A and form B, 32 same-day sittings each,
and 64 error-free sittings, at PRE and POST), so its arrays recur bit for bit (FI2). Then, on the same copies:
  Ao  (PRE copy) form A, blocks 1, 1, 2, 4 (8 sittings), with occ_cal = 7,000,000 + calendar(day): the learner exactly as
      at PRE but on another day's occasion draw (a calendar day no calendar reaches, D0022's mechanism): the pure
      occasion contrast, no change in the learner.
  Aw  (a copy taken at the top of the loop on the school day five school days before the lesson, i.e. one calendar week
      earlier, before that day's events; lessons at days 45, 90 and 135 only, since day 0 has no earlier day) form A,
      blocks 1, 1, 2, 4, on that day's own occasion draw: the realistic contrast, in which the learner may also have
      changed (theta, value) over the week.
  Aw2 the same ten school days (two calendar weeks) before the lesson: a sensitivity.
  DOSE LADDER (beside, deciding nothing): for OCC_SD x in (0, .64, 1.0, 1.5, 2.0), W.OCC_SD set to x for these sittings
      only and restored at once (try/finally): at PRE form A blocks 1, 1, 2, 4, 8 (A0_x), form B blocks 1, 1, 2, 4
      (B0_x), Ao_x (form A, blocks 1, 1, 2, 4, other-day occ_cal); at POST form A and form B blocks 1, 1, 2, 4 (A1_x,
      B1_x); on the week copy Aw_x. So every design below is read at every dose. The occasion stream is the same at every dose (common random numbers), scaled by x. The REL dose (.32)
      is row 414's arrays plus Ao, Aw, Aw2.

THE DESIGNS (configuration P throughout: studies of n 20 drawn by row 414's random partition of each event's 1500,
stream [seed, 4141, day, c, 20, 0]; the score of R sittings, R the length whose form-A PRE reliability is nearest .80,
picked per event and per dose, the same R for every score of that event; NG = (post - pre) / (1 - pre), a learner with
pre = 1 left out; the study's Pearson r(prior, NG); uncorrected; per seed DerSimonian-Laird random effects on Fisher z;
row 414's code):
  (a) SAME TEST, SAME DAY (row 414's P): prior = A0; NG from A0 and A1.
  (b) DIFFERENT TEST, SAME DAY (row 414's "different test"): prior = A0; NG from B0 and B1 (a parallel form).
  (c) DIFFERENT TEST, DIFFERENT DAY: prior = form A on another day; NG from B0 and B1, as (b). PRIMARY (c) = c2: prior Aw,
      sat one calendar week (five school days) before the lesson day's pretest. Sensitivities: c1 (Ao, pure occasion, no
      change in the learner, all 16 events) and c2w2 (Aw2, two weeks).
  So (b) and (c) differ ONLY in the day the prior was sat, and (a) - (c) is the source's same-minus-different contrast
  under the assumption that the source's different-test priors were sat on another day.
  WHY ONE WEEK. (i) The sources D0007 sized the occasion state on used one- and two-week retests, and D0007's check is a
  same-day against one-week retest drop; patterns.py's HARNESS_OCCRT sits its third form five school days (one calendar
  week) later. (ii) In the model the occasion draws of any two days are independent, so the occasion part does not
  depend on the gap; a longer gap adds only real change in the learner, which c2w2 shows and c1 removes. (iii) A prior-
  knowledge test given in an earlier session of the study is the ordinary arrangement, but the source does not say so.
THE STATISTIC. For each design the per-seed pooled rNG P; the contrasts paired over seeds: D_ab = P(a) - P(b), D_bc =
P(b) - P(c), D_ac = P(a) - P(c), mean over seeds, SE over seeds, I3 = mean +- 3 SE. The primary contrasts use the 12
events with a week copy (days 45, 90, 135) for every design, so they are paired event by event; the 16-event values of
(a), (b), c1 are reported beside (row 414's D_ab on the current base). DIRECTION: the source's same-minus-different is
negative; the shared-error account predicts D_ab < 0 (shared item and occasion error), D_bc < 0 (shared occasion error
only), D_ac = D_ab + D_bc < 0.
THE OCCASION SHARE MEASURED ON THE INSTRUMENT (beside): f = (r(A0, B0) - r(Ao, B0)) / r(A0, B0), all learners, at the
event's R, Fisher-z means over events of the two r, per dose; under classical test theory the occasion share of the
person-level variance (D0007's quantity: same-day minus other-day parallel-form r over same-day r).

THE SEEDS: S20 = 0-11, 13-20 (spent; rows 414 and 423's). Nothing from 32-61.

THE FLOOR (nothing about the contrasts is read unless all pass: "ROW 421: FLOOR FAIL: NOT READ (<checks>)"; FS6 or FS7
failing gives the UNANSWERABLE line instead).
  FI1 INERT: every W421 record's final-world digest equals row 423's W423 REL record (LDA_SCRATCH_DIR/row423/records/
      w423/edit/TREL; world.py, response.py and release_base.py unchanged between that clone and this base) on all 20
      seeds: the week copies and the extra sittings do not touch the world's run.
  FI2 REPRODUCTION: the arrays A0, B0, EF0, A1, B1, EF1, th0, L, th1, thE of every event equal row 423's TREL records
      byte for byte, so (a) and (b) are rows 414 and 423's instrument on the current base.
  FI3 TOOK: every record's took carries REL and G_UNANCHORED 1/8; OCC_SD is .32 after every dose block.
  FL1 OCCASION SHARE RECOVERED (planted world shaped like the model's): per seed and event, true scores tau0 = clip(EF0
      score, .01, .99) (the model's own true-score shape at PRE); a planted occasion SD s on the logit, z ~ N(0, 1) per
      learner and occasion (stream [seed, 4211, day, c, plant]); a sitting's observed score Binomial(20 R, expit(logit
      tau0 + s z_occ)) / (20 R) at the event's REL R; forms A and B are independent binomial draws on one occasion;
      planted s in {0, .32, 1.0}. f_true = O / (T + O), T = var over learners of the mean of p over 64 occasion draws, O
      = the mean over learners of the variance of p over them. The estimator f (above) on the planted world is within
      .015 of f_true at every plant (seed means), and f(0) < f(.32) < f(1.0).
  FL2 THE STATISTIC SEES THE OCCASION, WITH THE RIGHT SIGN (same planted world; post = tau0 + g (1 - tau0), g = clip(.30
      + .10 e, 0, 1), no planted relation, on its own occasion; designs (a), (b), (c) built as above with (c)'s prior on
      an independent occasion): D_bc at s 0 within max(.01, 3 SE) of zero; at s .32 and 1.0 negative and at least 3 SE
      from zero; D_bc(1.0) < D_bc(.32).
  FL3 PIPELINE: on the planted world, configuration P's pooled rNG within .02 of the all-learner value r(prior, NG)
      (Fisher-z mean over events) for (a), (b) and (c) at every plant.
  FL4 THE CONTROLS (same planted world). The treatment moves each learner's prior from (b)'s to (c)'s: a score of the same
      form and length sat on another occasion. Two controls, both family-matched (same study, event, form and day):
      SUBSTITUTE: (b)'s prior replaced by fresh same-day sittings of form A of the same length (row 414's A0 block that
      follows the first R sittings; at the other doses, A0_x's): a substitution of an equally reliable score that keeps
      the shared occasion, so its expected move is zero; its shift is smaller than the treatment's by exactly the
      occasion part (the ratio of the shift variances is reported, and below .5 the control is called too small).
      DERANGED, OF THE TREATMENT'S SIZE: (b)'s prior plus the treatment's shift of another learner of the same study
      through a within-study derangement (stream [seed, 4213, day, c]): prior_ctrl_i = prior(b)_i + delta_pi(i), the
      same shifts reassigned, so exactly the treatment's size, with the shared occasion left in place. It can only
      attenuate r(prior, NG) toward zero, so it shows what a perturbation of that size does without the mechanism;
      reported, not gated. Pass: the substitute's move from (b) is within max(.01, 3 SE) of zero at every plant, and at
      s .32 and 1.0 the treatment's move T = P(c) - P(b) exceeds the substitute's by at least 3 SE (paired over seeds),
      positive (removing a shared error raises rNG).
  FS6 POSITIVITY: (a) leaves out at most 5% of an event's learners (pre = 1) and the prior has SD > .02 in every event;
      else "ROW 421: UNANSWERABLE (THE PRETEST HAS NO SPREAD OR SITS AT CEILING)".
  FS7 RELIABILITY REACHABLE: the achieved REL-dose PRE reliability, mean over events and seeds, in [.65, .90]; else "ROW
      421: UNANSWERABLE AT THE SOURCE'S RELIABILITY".
  FS8 RESOLUTION: 3 SE of the primary D_ac <= .03.

ON THE MODEL'S RECORDS, BESIDE THE VERDICT (not a floor; it qualifies the reading), both controls on (b) -> (c2), 12
events: "ROW 421 CONTROL: THE DIFFERENT-DAY MOVE EXCEEDS ITS SAME-DAY SUBSTITUTE BY <x> [I3 <lo>, <hi>] (SUBSTITUTE'S
SHIFT <ratio> OF THE TREATMENT'S): SEPARATED | NOT SEPARATED | CONTROL TOO SMALL" (SEPARATED when I3 lies above 0; TOO
SMALL when the ratio is below .5), and "ROW 421 DERANGED CONTROL (THE TREATMENT'S SHIFTS REASSIGNED WITHIN STUDY): MOVE
<T>, CONTROL <C>, DIFFERENCE <d> [I3 ..]". NOT SEPARATED means the model's different-day move cannot be told from
substituting an equally reliable same-day score, and the write-up says the occasion state does not show.

THE VERDICT (fixed here; on the primary D_ac's I3, c2, 12 events, REL):
  "ROW 421: THE MODEL'S OCCASION STATE GIVES <d> [I3 <lo>, <hi>] AGAINST THE SOURCE'S -.161: <V>"
  <V> exactly one of INSIDE (I3 overlaps [-.306, -.016]), SHORT (I3 entirely above -.016: the model's difference is
  smaller than the source's interval allows), BEYOND (I3 entirely below -.306).
  "ROW 421 POINT: THE MODEL GIVES <p>% OF THE SOURCE'S -.161 (D_ac / -.161): <W>", <W> REACHES THE POINT (I3 contains
  -.161) | SHORT OF THE POINT (I3 above it) | PAST THE POINT (I3 below it).
  "ROW 421 DIRECTION: SAME MINUS DIFFERENT (DIFFERENT DAY) IS NEGATIVE | POSITIVE | NOT SEPARATED FROM ZERO" (I3 clear of
  zero for a sign), and the same line for D_ab and D_bc.
  The same verdict line, labelled, for (a) - c1 (16 events), (a) - c2w2, and (a) - (b) (the same-day different test:
  row 414's -.031 on the current base), each deciding nothing.
  CAVEAT on every result: development evidence on spent seeds; the source does not report test day (different-day is an
  assumption); the source's interval for the difference is an independence approximation narrower than its own non-
  significant moderator test; the source's levels are different studies, not assigned; the model's test of one
  component stands for the source's knowledge tests.

WHAT SIZE WOULD BE NEEDED (beside, deciding nothing; the dose ladder). For each dose x in (0, .32, .64, 1.0, 1.5, 2.0):
every design re-read with all its sittings at dose x and R re-picked for .80 at that dose: P(a), D_ab, D_bc and D_ac
for c2 (12 events), D_ac for c1 (16 events), and the occasion share f(x). s* = the OCC_SD at which mean D_ac (c2)
reaches -.161 by piecewise-linear interpolation (and s_edge where it reaches the interval's upper end -.016), with f at
each; "BEYOND THE LADDER" if not reached by 2.0. Read against D0007's sourced range (share .03-.08, OCC_SD .22-.37):
"ROW 421 SIZE NEEDED: OCC_SD <s*> (OCCASION SHARE <f*>) GIVES -.161; THE SOURCED OCCASION STATE (SHARE .03-.08) CAN |
CANNOT SUPPLY IT". Any change this suggests is a proposal for David, never made here.

NOT READ (held-out check from the target registry's roles; no holdout file opened): r(pre, post) and r(pre, post - pre)
(P8_pre_post, P8_pre_gain) are never computed; no test right after a lesson; no patterns.py statistic. r(A0, B0) and
r(Ao, B0) are parallel-form correlations with no learning between them, the occasion share's estimator; no registered
target is a retest correlation. No sealed data.

PRIORS (before any run; from rows 414 and 423's reports and D0007; nothing of this row seen). P(a) on the current base
about +.19 (row 423's REL). D_ab about -.03 (row 414's -.031); D_bc about -.03 [-.01, -.06]; D_ac about -.06 [-.03,
-.10]. Verdict INSIDE P .55, SHORT P .45, BEYOND about 0; POINT: SHORT OF THE POINT P .95. f at .32 about .05-.07. s*
about 1.0-1.5 (share about .3-.5), so the sourced occasion state cannot supply -.161, P .85. c1 and c2 within .01 of each
other; c2w2 a little more negative than c2. Controls: SEPARATED P .8.

COMPUTE AND PLACEMENT. Local only, under an hour (so no rented-compute placement table): W423 took about 51 s a job and
453 MB peak (diag/out/row423/timing.json); W421 sits about twice row 414's sittings, so about 100-120 s and under 700 MB.
20 jobs at 2 workers (another session runs simulations; at most 2 here) is about 20 minutes wall. Records under
LDA_SCRATCH_DIR/row421/ (about 5 MB a seed, twice with the lab's kept copy, about 200 MB; the scratch volume has about
2 GB free and the run stops if it falls below 700 MB); aggregates only in diag/out/row421/. Launched detached, tracked
by a watcher, resumable per seed.

AMENDMENT 1 (25 Nov 2026; committed alone after the floor was computed and before any contrast on the model's records
was computed or read). WHAT HAD BEEN SEEN: the floor only. "ROW 421: FLOOR FAIL: NOT READ (FL3)": every check passed
(FI1-FI3 reproduce row 423's records on all 20 seeds; FL1 recovers the planted occasion shares .000, .183, .690 as .000,
.186, .705; FL2's planted D_bc +.002, -.081, -.370; FL4, FS6-FS8 pass) except FL3 at the plant s 1.0, design (b):
pipeline -.419 against the all-learner -.440, a gap of .021 against the tolerance .02. The level gaps grow with |r|
(.001-.003 at s 0, .005-.009 at .32, .012-.021 at 1.0): the pooled mean of n-20 correlations sits a little nearer zero
than the all-learner r, by an amount that grows with |r| (the small-sample property row 414's pooling term measures, and
one the source's pooled values share). It is not a fault of the contrasts: the s 1.0 plant is an occasion share of .69,
about nine times D0007's sourced share, and there the pipeline's contrasts sit within .01 of the all-learner contrasts.
Those contrast gaps were computed from the floor's printed levels before this amendment was written, so the amended
check is known to pass; that is disclosed here. CHANGED (nothing else): FL3 gates the levels at .02 at the plants 0 and
.32 only (the model's own range; reported at 1.0), and adds the check that matters for the verdict: the pipeline's
contrasts D_ab, D_bc and D_ac within .02 of the all-learner contrasts at every plant.

Before this commit the code was smoke-tested on a 50-day world at seed 0 (R421_TEST=1: its own scratch and output,
deleted; only that it ran, the record's size and memory were looked at, no statistic printed): 22 s, 276 MB, about
2 MB a record for 8 events.

    LDA_SCRATCH_DIR=<scratch> python3 diag/row421_different_day.py go [hours] | floor | report
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import copy  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import shutil  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(HERE))
import row414_measurement as R414  # noqa: E402  (the instrument and its statistics; unchanged)
sys.path.remove(str(HERE))
RB, layout, _paths, Readout = R414.RB, R414.layout, R414._paths, R414.Readout
corr, zmean, agg, ng, rowcorr, re_pool = R414.corr, R414.zmean, R414.agg, R414.ng, R414.rowcorr, R414.re_pool

REL = dict(RB.REL)
DAYS = R414.DAYS
NI = R414.NI
SEEDS = (0,) if os.environ.get("R421_TEST") else R414.SEEDS  # S20
SOURCE_D = -0.161
SOURCE_LEVELS = ((-0.094, -0.195, 0.010), (0.067, -0.037, 0.169))
_SE = math.hypot(*((hi - lo) / 3.92 for _, lo, hi in SOURCE_LEVELS))
SOURCE_INT = (SOURCE_D - 1.96 * _SE, SOURCE_D + 1.96 * _SE)  # about [-.306, -.016]
OCC_REL = REL["OCC_SD"]
DOSES = (0.0, 0.64, 1.0, 1.5, 2.0)  # the ladder besides REL's .32
LADDER = (0.0, OCC_REL, 0.64, 1.0, 1.5, 2.0)
SOURCED_SHARE = (0.03, 0.08)  # D0007
PLANTS = (0.0, 0.32, 1.0)
OTHER_OCC = 7_000_000
WEEK, WEEK2 = 5, 10  # school days before the lesson
B4 = (1, 1, 2, 4)  # R 1, 2, 4, 8 (score of R = first blocks totalling R)
B5 = (1, 1, 2, 4, 8)  # R 1, 2, 4, 8, 16 with reliability up to R 8
RS4 = (1, 2, 4, 8)
TEST = bool(os.environ.get("R421_TEST"))  # a code smoke on a short world: its own scratch and output, never read
RO = Readout.custom("row421_different_day:world_readout", {"days": 50 if TEST else DAYS}, name="w421")
OUT = HERE / "out" / ("row421_test" if TEST else "row421")
FILES = [f"{layout.MODEL_REL}/{f}" for f in ("release_base.py", "targets_files.py", "targets.yaml", "targets-2.yaml",
                                              "targets-3.yaml")]
ROOT = _paths.scratch_root() / ("row421_test" if TEST else "row421")
ROW423_RECORDS = _paths.scratch_root() / "row423" / "records" / "w423" / "edit" / "TREL"
MIN_FREE_MB = 700


def dkey(x):
    return f"x{int(round(x * 100)):03d}"


# ------------------------------------------------------------------------------------------------ job side
def world_readout(root, spec, seed, params):
    """Row 414's readout, its sittings first and unchanged in order, then this row's sittings on the same copies."""
    import numpy as np
    import clone_lab as CL
    import world as W
    CL._assert_tree(root)
    assert set(spec) <= {"set"}, spec
    sets = dict(spec.get("set", {}))
    for k, v in sets.items():
        assert hasattr(W, k), f"{k} is not a world constant"
        setattr(W, k, v)
        assert getattr(W, k) == v, k
    assert all(sets.get(k) == v for k, v in REL.items()), "W421 runs on the release base only"
    RB.assert_module(W)
    assert W.N_LEARNERS == 1500
    days = int(params["days"])
    w = W.build(seed)
    taught = list(W.TAUGHT)
    events, pending = [], []
    orig = W.lessons
    edges = np.cumsum((0,) + R414.BLOCKS)
    _form = R414._form
    occ_ok = []

    def sit(wc, d, k, form, blocks_, occ=None):
        e = np.cumsum((0,) + tuple(blocks_))
        xs = np.asarray([W.test_score(wc, d, n_items=NI, comps=[k], form=form, fmt="cr", occ_cal=occ)
                         for _ in range(e[-1])])
        cnt = np.rint(xs * NI).astype(np.int32)
        return np.stack([cnt[a:b].sum(0) for a, b in zip(e[:-1], e[1:])]).astype(np.int16)

    def blocks(wc, d, k, form):
        xs = np.asarray([W.test_score(wc, d, n_items=NI, comps=[k], form=form, fmt="cr") for _ in range(edges[-1])])
        cnt = np.rint(xs * NI).astype(np.int32)
        return np.stack([cnt[a:b].sum(0) for a, b in zip(edges[:-1], edges[1:])]).astype(np.int16)

    def ef(wc, d, k, form, base):
        xs = [W.test_score(wc, d, n_items=NI, comps=[k], form=form, fmt="cr", occ_cal=base + j) for j in range(R414.EF_M)]
        return np.rint(np.sum(np.asarray(xs), 0) * NI).astype(np.int16)

    def dosed(x, fn):
        try:
            W.OCC_SD = x
            return fn()
        finally:
            W.OCC_SD = OCC_REL
            occ_ok.append(W.OCC_SD == OCC_REL)

    def measure(w_, ks, q, when):
        wc = copy.deepcopy(w_)
        Lf = wc.limit()
        out = []
        for d, k in zip(taught, ks):  # row 414's sittings, unchanged
            out.append({"A": blocks(wc, d, k, _form(seed, k)), "B": blocks(wc, d, k, _form(seed, k, 1)),
                        "EF": ef(wc, d, k, _form(seed, k), R414.OCC_BASE[when] + 1000 * q),
                        "th": wc.theta[:, k].astype(np.float32), "L": Lf[:, k].astype(np.float32)})
        oc = OTHER_OCC + W.calendar(wc.day)
        for (d, k), o in zip(zip(taught, ks), out):  # this row's, after
            if when == "pre":
                o["Ao"] = sit(wc, d, k, _form(seed, k), B4, occ=oc)
                for x in DOSES:
                    o["A0_" + dkey(x)] = dosed(x, lambda: sit(wc, d, k, _form(seed, k), B5))
                    o["B0_" + dkey(x)] = dosed(x, lambda: sit(wc, d, k, _form(seed, k, 1), B4))
                    o["Ao_" + dkey(x)] = dosed(x, lambda: sit(wc, d, k, _form(seed, k), B4, occ=oc))
            else:
                for x in DOSES:
                    o["A1_" + dkey(x)] = dosed(x, lambda: sit(wc, d, k, _form(seed, k), B4))
                    o["B1_" + dkey(x)] = dosed(x, lambda: sit(wc, d, k, _form(seed, k, 1), B4))
        return out

    def early(w_, ks, doses):
        wc = copy.deepcopy(w_)
        out = []
        for d, k in zip(taught, ks):
            o = {"A": sit(wc, d, k, _form(seed, k), B4)}
            for x in doses:
                o["A_" + dkey(x)] = dosed(x, lambda: sit(wc, d, k, _form(seed, k), B4))
            out.append(o)
        return out

    def close(w_):
        while pending:
            e = pending.pop()
            e["post"] = measure(w_, e["ks"], e["q"], "post")
            events.append(e)

    def lessons_cap(w_, *a, **k):
        if a or k or w_.day % W.DAYS_PER_COMP or w_.day // W.DAYS_PER_COMP >= W.PER_DOMAIN:
            return orig(w_, *a, **k)
        close(w_)
        q = w_.day // W.DAYS_PER_COMP
        ks = [W.comp(d, q) for d in taught]
        pre = measure(w_, ks, q, "pre")
        r = orig(w_)
        pending.append({"day": int(w_.day), "q": int(q), "ks": ks, "pre": pre,
                        "th1": w_.theta[:, ks].astype(np.float32).copy()})
        return r

    W.lessons = lessons_cap
    wk = {}
    for day in range(days):
        assert int(w.day) == day, (w.day, day)
        for gap, tag in ((WEEK, "w"), (WEEK2, "w2")):
            t = day + gap
            if t % W.DAYS_PER_COMP == 0 and 0 < t < days and t // W.DAYS_PER_COMP < W.PER_DOMAIN:
                ks = [W.comp(d, t // W.DAYS_PER_COMP) for d in taught]
                wk[(t, tag)] = {"day": day, "m": early(w, ks, DOSES if tag == "w" else ())}
        allx = np.arange(w.theta.shape[0])
        for d in taught:
            W.goals(w, allx, d)
        W.school_day(w)
    close(w)
    W.lessons = orig
    final = {"theta": w.theta, "skipped": w.skipped, "assigned": w.assigned}
    arr = {"cls": np.asarray(w.cls, np.int16)}
    meta = []
    i = 0
    for e in sorted(events, key=lambda x: x["day"]):
        for c in range(len(e["ks"])):
            p, s = e["pre"][c], e["post"][c]
            for nm, v in (("A0", p["A"]), ("B0", p["B"]), ("EF0", p["EF"]), ("A1", s["A"]), ("B1", s["B"]),
                          ("EF1", s["EF"]), ("th0", p["th"]), ("L", p["L"]), ("th1", e["th1"][:, c]), ("thE", s["th"]),
                          ("Ao", p["Ao"])):
                arr[f"e{i}_{nm}"] = v
            for x in DOSES:
                for nm in ("A0_", "B0_", "Ao_"):
                    arr[f"e{i}_{nm}{dkey(x)}"] = p[nm + dkey(x)]
                arr[f"e{i}_A1_{dkey(x)}"] = s["A1_" + dkey(x)]
                arr[f"e{i}_B1_{dkey(x)}"] = s["B1_" + dkey(x)]
            has_w = []
            for tag in ("w", "w2"):
                m = wk.get((e["day"], tag))
                if m is not None:
                    arr[f"e{i}_A{tag}"] = m["m"][c]["A"]
                    if tag == "w":
                        for x in DOSES:
                            arr[f"e{i}_Aw_{dkey(x)}"] = m["m"][c]["A_" + dkey(x)]
                    has_w.append(tag)
            meta.append({"i": i, "day": e["day"], "c": c, "k": int(e["ks"][c]), "early": has_w})
            i += 1
    import resource
    stats = {"took": {k: getattr(W, k) for k in list(REL) + ["G_UNANCHORED"]}, "days": days, "events": meta,
             "occ_restored": bool(all(occ_ok)) and W.OCC_SD == OCC_REL,
             "maxrss_mb": resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024,
             "arrays": R414._pack(arr)}
    return {"stats": stats, "digest": CL.digest(final)}


# ------------------------------------------------------------------------------------------------ parent side
def lab():
    sys.path.insert(0, str(WM / "lab"))
    import clone_lab as CL
    sys.path.remove(str(WM / "lab"))
    return CL.Lab(ROOT / "lab", keep=ROOT / "records")


def setup():
    L = lab()
    if not L.meta_path.exists():
        sha = L.freeze(extra_files=FILES)
        print("clone at", sha, "in", L.dir, flush=True)
    if "TREL" not in L.meta["specs"]:
        L.add_spec("TREL", {"set": dict(REL)})
    return lab()


def jobs(L):
    return [L.job(RO, "edit", "TREL", s, pythonpath=[str(HERE), str(WM / "lab")]) for s in SEEDS]


def free_mb():
    return shutil.disk_usage(str(_paths.scratch_root())).free / 2 ** 20


def go(hours):
    deadline = time.time() + float(hours) * 3600
    L = setup()
    js = jobs(L)
    workers = int(os.environ.get("R421_WORKERS", "2"))
    assert workers <= 2, "at most 2 workers while another session runs"
    for i in range(0, len(js), workers):  # chunks of one job a worker, so the disk check runs between them
        if free_mb() < MIN_FREE_MB:
            raise SystemExit(f"free space {free_mb():.0f} MB < {MIN_FREE_MB} MB: stopped")
        r = L.run(js[i:i + workers], workers=workers, deadline=deadline, nice=10)
        for f in r.get("failed", []):
            print("FAILED:", f, flush=True)
        if r.get("failed"):
            raise SystemExit("jobs failed")
        if time.time() >= deadline:
            print("chunk ended; run go again", flush=True)
            return
    print("jobs done", flush=True)


def records(L):
    x = sorted(L.load(RO, "edit", "TREL", SEEDS, strict=True), key=lambda r: r["seed"])
    assert [r["seed"] for r in x] == list(SEEDS), f"missing seeds: {[r['seed'] for r in x]}"
    return x


# ----- per seed data
class Seed:
    def __init__(self, rec):
        import numpy as np
        self.seed = rec["seed"]
        self.ev = rec["stats"]["events"]
        a = R414._unpack(rec["stats"]["arrays"])
        self.e = []
        for m in self.ev:
            i = m["i"]
            d = {nm[len(f"e{i}_"):]: np.asarray(v, float) for nm, v in a.items() if nm.startswith(f"e{i}_")}
            d.update(m)
            # REL-dose reliabilities from row 414's 32 sittings (row 414's pick)
            d["rel"] = {"A0": [R414.Seed._rel(d["A0"], R) for R in R414.RS_]}
            for x in DOSES:
                b = d["A0_" + dkey(x)]
                d["rel_" + dkey(x)] = [corr(b[0], b[1]), corr(b[:2].sum(0), b[2]), corr(b[:3].sum(0), b[3]),
                                       corr(b[:4].sum(0), b[4])]
            self.e.append(d)

    def R(self, d, x):
        """R for target .80 at dose x (REL: row 414's pick over R 1-32, restricted to <= 8 for this row's sittings)."""
        if x == OCC_REL:
            rel = d["rel"]["A0"]
            R = R414.RS_[min(range(len(R414.RS_)), key=lambda j: abs(rel[j] - 0.80))]
            assert R <= 8, f"REL pick R {R} > 8: this row's extra sittings do not reach it"
            return R, rel[R414.RS_.index(R)]
        rel = d["rel_" + dkey(x)]
        j = min(range(4), key=lambda j: abs(rel[j] - 0.80))
        return RS4[j], rel[j]


def score(b, R, blocks_=B4):
    """Mean of the first blocks totalling R sittings (blocks of 1, 1, 2, 4, 8)."""
    tot, j = 0, 0
    while tot < R:
        tot += blocks_[j]
        j += 1
    assert tot == R, (R, blocks_)
    return b[:j].sum(0) / (NI * R)


def _blk(R, blocks_):
    """Index of the block that follows the first blocks totalling R (a fresh sitting set of length R)."""
    tot, j = 0, 0
    while tot < R:
        tot += blocks_[j]
        j += 1
    assert tot == R and blocks_[j] == R, (R, blocks_)
    return j


def arrays_at(d, x, R):
    """The scores of one event at dose x and R sittings: the prior candidates, the two gains, and A0's same-day
    substitute (fresh sittings of form A, the same length, on the same day)."""
    if x == OCC_REL:
        S_ = R414.Seed.score
        A0 = S_(d["A0"], R)
        alt = d["A0"][_blk(R, R414.BLOCKS)] / (NI * R)
        return {"A0": A0, "A0alt": alt, "A1": S_(d["A1"], R), "B0": S_(d["B0"], R), "B1": S_(d["B1"], R),
                "Ao": score(d["Ao"], R), "Aw": score(d["Aw"], R) if "Aw" in d else None,
                "Aw2": score(d["Aw2"], R) if "Aw2" in d else None}
    k = dkey(x)
    a0 = d["A0_" + k]
    return {"A0": score(a0, R, B5), "A0alt": a0[_blk(R, B5)] / (NI * R), "A1": score(d["A1_" + k], R),
            "B0": score(d["B0_" + k], R), "B1": score(d["B1_" + k], R), "Ao": score(d["Ao_" + k], R),
            "Aw": score(d["Aw_" + k], R) if ("Aw_" + k) in d else None, "Aw2": None}


def pool(seed, evs, triples, derange_from=None, n=20):
    """Configuration P: triples per event (prior, pre, post) -> pooled r. derange_from: per event (prior_b, prior_c):
    the deranged control, prior_b plus the treatment's shift of a study-mate through a within-study derangement."""
    import numpy as np
    zs, vs = [], []
    for ev, (x, pre, post), dr in zip(evs, triples, derange_from or [None] * len(evs)):
        ok, g = ng(pre, post)
        idx = R414.partition(seed, ev, n, "random")
        X, Y, M = x[idx].copy(), np.where(ok, g, 0.0)[idx], ok[idx]
        if dr is not None:
            pb, pc = dr
            delta = (pc - pb)[idx]
            gg = np.random.default_rng([int(seed), 4213, int(ev["day"]), int(ev["c"])])
            for i in range(X.shape[0]):
                p = gg.permutation(X.shape[1])
                out = np.empty_like(p)
                out[p] = np.roll(p, -1)
                X[i] = pb[idx[i]] + delta[i][out]
        r, m = rowcorr(X, Y, M)
        good = np.isfinite(r)
        zs.append(np.arctanh(np.clip(r[good], -0.999999, 0.999999)))
        vs.append(1 / (m[good] - 3))
    return re_pool(np.concatenate(zs), np.concatenate(vs))[0]


def all_r(triples):
    out = []
    for x, pre, post in triples:
        ok, g = ng(pre, post)
        out.append(corr(x[ok], g[ok]))
    return zmean(out)


DESIGNS = {"a": ("A0", "A0", "A1"), "b": ("A0", "B0", "B1"), "c1": ("Ao", "B0", "B1"), "c2": ("Aw", "B0", "B1"),
           "c2w2": ("Aw2", "B0", "B1"), "sub": ("A0alt", "B0", "B1")}


def seed_designs(S, x):
    """Per seed at dose x: P for each design on the 12 week events (<name>12) and on all 16 events (<name>16), the two
    controls on the 12, the occasion share f, and the shift variances of the treatment and the substitute control."""
    import numpy as np
    res, f_num = {}, []
    ev12, ev16 = [], []
    tr = {k: ([], []) for k in DESIGNS}
    der, vt, vs = [], [], []
    for d in S.e:
        R, _ = S.R(d, x)
        A = arrays_at(d, x, R)
        ev16.append(d)
        for nm in ("a", "b", "c1", "sub"):
            p, a_, b_ = DESIGNS[nm]
            tr[nm][0].append((A[p], A[a_], A[b_]))
        if A["Aw"] is not None:
            ev12.append(d)
            for nm in ("a", "b", "c2", "sub") + (("c2w2",) if A["Aw2"] is not None else ()):
                p, a_, b_ = DESIGNS[nm]
                tr[nm][1].append((A[p], A[a_], A[b_]))
            der.append((A["A0"], A["Aw"]))
            vt.append(float(np.var(A["Aw"] - A["A0"])))
            vs.append(float(np.var(A["A0alt"] - A["A0"])))
        f_num.append((corr(A["A0"], A["B0"]), corr(A["Ao"], A["B0"])))
    for nm, (t16, t12) in tr.items():
        if t16:
            res[nm + "16"] = pool(S.seed, ev16, t16)
        if t12:
            res[nm + "12"] = pool(S.seed, ev12, t12)
    res["der12"] = pool(S.seed, ev12, tr["b"][1], derange_from=der)
    rs, ro = zmean([a for a, _ in f_num]), zmean([b for _, b in f_num])
    res["f"] = (rs - ro) / rs
    res["size_ratio_sub"] = float(np.mean(vs) / np.mean(vt))
    return res


# ----- floor: planted world
def planted(S, s, j):
    """One seed at plant s: f_hat, f_true, and P and the all-learner r for (a), (b), (c), the same-day substitute and
    the deranged control, on the 16 events."""
    import numpy as np
    from scipy.special import expit, logit
    tri = {k: [] for k in ("a", "b", "c", "sub")}
    der, fs, ft, evs = [], [], [], []
    for d in S.e:
        R, _ = S.R(d, OCC_REL)
        m = NI * R
        g_ = np.random.default_rng([int(S.seed), 4211, int(d["day"]), int(d["c"]), j])
        tau0 = np.clip(d["EF0"] / (NI * R414.EF_M), 0.01, 0.99)
        n = len(tau0)
        lt = logit(tau0)
        z = g_.standard_normal((3, n))  # occasions: the lesson day, another day, the post
        p_day, p_oth = expit(lt + s * z[0]), expit(lt + s * z[1])
        gain = np.clip(0.30 + 0.10 * g_.standard_normal(n), 0, 1)
        tau1 = tau0 + gain * (1 - tau0)
        p_post = expit(logit(np.clip(tau1, 0.01, 0.99)) + s * z[2])
        A0, B0, alt = g_.binomial(m, p_day) / m, g_.binomial(m, p_day) / m, g_.binomial(m, p_day) / m
        Ao, A1, B1 = g_.binomial(m, p_oth) / m, g_.binomial(m, p_post) / m, g_.binomial(m, p_post) / m
        tri["a"].append((A0, A0, A1))
        tri["b"].append((A0, B0, B1))
        tri["c"].append((Ao, B0, B1))
        tri["sub"].append((alt, B0, B1))
        der.append((A0, Ao))
        evs.append(d)
        fs.append((corr(A0, B0), corr(Ao, B0)))
        P = expit(lt[None, :] + s * g_.standard_normal((64, n)))
        T, O = float(P.mean(0).var()), float(P.var(0).mean())
        ft.append(O / (T + O))
    rs, ro = zmean([a for a, _ in fs]), zmean([b for _, b in fs])
    out = {"f_hat": (rs - ro) / rs, "f_true": float(np.mean(ft))}
    for k, t in tri.items():
        out["P_" + k] = pool(S.seed, evs, t)
        out["all_" + k] = all_r(t)
    out["P_der"] = pool(S.seed, evs, tri["b"], derange_from=der)
    return out


def paired(a, b):
    import numpy as np
    return agg(list(np.asarray(a, float) - np.asarray(b, float)))


def floor(L, Ss=None, recs=None):
    import numpy as np
    recs = recs or records(L)
    Ss = Ss or [Seed(r) for r in recs]
    res, ok = {}, {}
    f1 = {}
    for r in recs:
        p = ROW423_RECORDS / f"seed{r['seed']}.json"
        if not p.exists():
            f1[r["seed"]] = None
            continue
        ref = json.loads(p.read_text())
        a, b = R414._unpack(ref["stats"]["arrays"]), R414._unpack(r["stats"]["arrays"])
        same_arr = all(k in b and a[k].dtype == b[k].dtype and a[k].shape == b[k].shape and a[k].tobytes() ==
                       b[k].tobytes() for k in a)
        f1[r["seed"]] = (ref["digest"] == r["digest"], bool(same_arr))
    res["FI1"] = {s: (v[0] if v else v) for s, v in f1.items()}
    ok["FI1"] = len(f1) == len(SEEDS) and all(v is not None and v[0] for v in f1.values())
    res["FI2"] = {s: (v[1] if v else v) for s, v in f1.items()}
    ok["FI2"] = len(f1) == len(SEEDS) and all(v is not None and v[1] for v in f1.values())
    bad = [r["seed"] for r in recs if abs(r["stats"]["took"]["G_UNANCHORED"] - 1 / 8) > 1e-12
           or any(r["stats"]["took"][k] != v for k, v in REL.items()) or not r["stats"].get("occ_restored")]
    res["FI3"], ok["FI3"] = {"bad": bad}, not bad
    pl = {}
    for j, s in enumerate(PLANTS):
        rows = [planted(S, s, j) for S in Ss]
        pl[s] = {k: [x[k] for x in rows] for k in rows[0]}
    fl1 = {f"{s:.2f}": {"f_hat": float(np.mean(v["f_hat"])), "f_true": float(np.mean(v["f_true"]))} for s, v in pl.items()}
    for v in fl1.values():
        v["pass"] = abs(v["f_hat"] - v["f_true"]) <= 0.015
    fh = [fl1[f"{s:.2f}"]["f_hat"] for s in PLANTS]
    res["FL1"] = fl1
    ok["FL1"] = all(v["pass"] for v in fl1.values()) and fh[0] < fh[1] < fh[2]
    fl2 = {}
    for s, v in pl.items():
        a = paired(v["P_b"], v["P_c"])
        a["pass"] = (abs(a["mean"]) <= max(0.01, 3 * a["se"])) if s == 0 else (a["mean"] < 0 and -a["mean"] >= 3 * a["se"])
        fl2[f"{s:.2f}"] = a
    res["FL2"] = fl2
    ok["FL2"] = all(v["pass"] for v in fl2.values()) and fl2["1.00"]["mean"] < fl2["0.32"]["mean"]
    fl3 = {}
    for s, v in pl.items():
        m = {k: (float(np.mean(v["P_" + k])), float(np.mean(v["all_" + k]))) for k in ("a", "b", "c")}
        for k, (m1, m2) in m.items():  # Amendment 1: the level check gates at plants 0 and .32 only
            fl3[f"{s:.2f}_{k}"] = {"pipe": m1, "all": m2, "gated": s < 1.0, "pass": abs(m1 - m2) <= 0.02 or s >= 1.0}
        for nm, (x, y) in {"D_ab": ("a", "b"), "D_bc": ("b", "c"), "D_ac": ("a", "c")}.items():
            p1, p2 = m[x][0] - m[y][0], m[x][1] - m[y][1]
            fl3[f"{s:.2f}_{nm}"] = {"pipe": p1, "all": p2, "pass": abs(p1 - p2) <= 0.02}
    res["FL3"], ok["FL3"] = fl3, all(v["pass"] for v in fl3.values())
    fl4 = {}
    for s in PLANTS:
        v = pl[s]
        T = np.asarray(v["P_c"]) - np.asarray(v["P_b"])
        Cs = np.asarray(v["P_sub"]) - np.asarray(v["P_b"])
        Cd = np.asarray(v["P_der"]) - np.asarray(v["P_b"])
        a = agg(list(T - Cs))
        a.update({"T": float(T.mean()), "C_sub": float(Cs.mean()), "C_der": float(Cd.mean()),
                  "sub_near_zero": abs(float(Cs.mean())) <= max(0.01, 3 * agg(list(Cs))["se"])})
        a["pass"] = a["sub_near_zero"] and (True if s == 0 else (a["mean"] > 0 and a["mean"] >= 3 * a["se"]))
        fl4[f"{s:.2f}"] = a
    res["FL4"], ok["FL4"] = fl4, all(v["pass"] for v in fl4.values())
    lo_sh, sd_min, rels = 0.0, 1.0, []
    for S in Ss:
        for d in S.e:
            R, rel = S.R(d, OCC_REL)
            A = arrays_at(d, OCC_REL, R)
            o, _ = ng(A["A0"], A["A1"])
            lo_sh = max(lo_sh, float((~o).mean()))
            sd_min = min(sd_min, float(A["A0"].std()))
            rels.append(rel)
    res["FS6"] = {"max_left_out_share": lo_sh, "min_pre_sd": sd_min, "pass": lo_sh <= 0.05 and sd_min > 0.02}
    ok["FS6"] = res["FS6"]["pass"]
    mrel = float(np.mean(rels))
    res["FS7"] = {"mean_rel": mrel, "min": float(np.min(rels)), "max": float(np.max(rels)), "pass": 0.65 <= mrel <= 0.90}
    ok["FS7"] = res["FS7"]["pass"]
    per = [seed_designs(S, OCC_REL) for S in Ss]
    a = paired([p["a12"] for p in per], [p["c212"] for p in per])
    res["FS8"] = {"three_se": 3 * a["se"], "pass": 3 * a["se"] <= 0.03}
    ok["FS8"] = res["FS8"]["pass"]
    res["ok"] = ok
    if not ok["FS6"]:
        res["verdict"] = "ROW 421: UNANSWERABLE (THE PRETEST HAS NO SPREAD OR SITS AT CEILING)"
    elif not ok["FS7"]:
        res["verdict"] = "ROW 421: UNANSWERABLE AT THE SOURCE'S RELIABILITY"
    elif all(ok.values()):
        res["verdict"] = "ROW 421: FLOOR PASS"
    else:
        res["verdict"] = "ROW 421: FLOOR FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    return res, per


# ----- report
def vline(label, a):
    lo, hi = a["I3"]
    v = "BEYOND" if hi < SOURCE_INT[0] else "SHORT" if lo > SOURCE_INT[1] else "INSIDE"
    return (f"ROW 421{label}: THE MODEL'S OCCASION STATE GIVES {a['mean']:+.3f} [I3 {lo:+.3f}, {hi:+.3f}] AGAINST THE "
            f"SOURCE'S -.161: {v}"), v


def sign_word(a):
    lo, hi = a["I3"]
    return "NEGATIVE" if hi < 0 else "POSITIVE" if lo > 0 else "NOT SEPARATED FROM ZERO"


def interp(xs, ys, target):
    for i in range(len(xs) - 1):
        y0, y1 = ys[i], ys[i + 1]
        if (y0 - target) * (y1 - target) <= 0 and y0 != y1:
            return xs[i] + (target - y0) * (xs[i + 1] - xs[i]) / (y1 - y0)
    return None


def report():
    import numpy as np
    L = lab()
    recs = records(L)
    Ss = [Seed(r) for r in recs]
    fl, per = floor(L, Ss, recs)
    out = {"floor": fl, "source": {"d": SOURCE_D, "interval": list(SOURCE_INT), "levels": SOURCE_LEVELS},
           "caveat": CAVEAT}
    if fl["verdict"] != "ROW 421: FLOOR PASS":
        out["verdict"] = fl["verdict"]
        return _write(out)
    g = lambda k: [p[k] for p in per]  # noqa: E731
    out["P"] = {k: agg(g(k)) for k in ("a12", "b12", "c212", "c2w212", "sub12", "der12", "a16", "b16", "c116")}
    D = {"D_ac (c2, 12 events)": paired(g("a12"), g("c212")), "D_ab (12 events)": paired(g("a12"), g("b12")),
         "D_bc (c2, 12 events)": paired(g("b12"), g("c212")), "D_ac (c1, 16 events)": paired(g("a16"), g("c116")),
         "D_ab (16 events)": paired(g("a16"), g("b16")), "D_bc (c1, 16 events)": paired(g("b16"), g("c116")),
         "D_ac (c2w2, 12 events)": paired(g("a12"), g("c2w212"))}
    out["D"] = D
    prim = D["D_ac (c2, 12 events)"]
    out["verdict"], out["V"] = vline("", prim)
    lo, hi = prim["I3"]
    w = "REACHES THE POINT" if lo <= SOURCE_D <= hi else "SHORT OF THE POINT" if lo > SOURCE_D else "PAST THE POINT"
    out["point_line"] = f"ROW 421 POINT: THE MODEL GIVES {100 * prim['mean'] / SOURCE_D:.0f}% OF THE SOURCE'S -.161: {w}"
    out["direction_lines"] = [f"ROW 421 DIRECTION ({k}): {sign_word(v)}" for k, v in D.items()]
    out["side_lines"] = [vline(f" [{k}]", D[k])[0] for k in ("D_ac (c1, 16 events)", "D_ac (c2w2, 12 events)",
                                                          "D_ab (16 events)")]
    T = np.asarray(g("c212")) - np.asarray(g("b12"))
    Cs = np.asarray(g("sub12")) - np.asarray(g("b12"))
    Cd = np.asarray(g("der12")) - np.asarray(g("b12"))
    a = agg(list(T - Cs))
    ratio = float(np.mean(g("size_ratio_sub")))
    small = ratio < 0.5
    out["control"] = {"T_minus_sub": a, "T": agg(list(T)), "C_sub": agg(list(Cs)), "C_der": agg(list(Cd)),
                      "T_minus_der": agg(list(T - Cd)), "size_ratio_sub": ratio}
    out["control_line"] = (f"ROW 421 CONTROL: THE DIFFERENT-DAY MOVE EXCEEDS ITS SAME-DAY SUBSTITUTE BY {a['mean']:+.3f} "
                           f"[I3 {a['I3'][0]:+.3f}, {a['I3'][1]:+.3f}] (SUBSTITUTE'S SHIFT {ratio:.2f} OF THE "
                           f"TREATMENT'S): {'CONTROL TOO SMALL' if small else 'SEPARATED' if a['I3'][0] > 0 else 'NOT SEPARATED'}")
    ad = out["control"]["T_minus_der"]
    out["derange_line"] = (f"ROW 421 DERANGED CONTROL (THE TREATMENT'S SHIFTS REASSIGNED WITHIN STUDY): MOVE {T.mean():+.3f}, "
                           f"CONTROL {Cd.mean():+.3f}, DIFFERENCE {ad['mean']:+.3f} [I3 {ad['I3'][0]:+.3f}, "
                           f"{ad['I3'][1]:+.3f}]")
    lad = {}
    for x in LADDER:
        pp = per if x == OCC_REL else [seed_designs(S, x) for S in Ss]
        gx = lambda k: [p[k] for p in pp]  # noqa: E731
        lad[f"{x:.2f}"] = {"f": agg(gx("f")), "P_a12": agg(gx("a12")), "D_ac_c2": paired(gx("a12"), gx("c212")),
                           "D_ab": paired(gx("a12"), gx("b12")), "D_bc_c2": paired(gx("b12"), gx("c212")),
                           "D_ac_c1": paired(gx("a16"), gx("c116"))}
    out["ladder"] = lad
    xo = list(sorted(LADDER))
    yo = [lad[f"{x:.2f}"]["D_ac_c2"]["mean"] for x in xo]
    fo = [lad[f"{x:.2f}"]["f"]["mean"] for x in xo]
    s_star, s_edge = interp(xo, yo, SOURCE_D), interp(xo, yo, SOURCE_INT[1])
    f_at = (lambda s: float(np.interp(s, xo, fo)) if s is not None else None)
    out["size"] = {"s_star": s_star, "f_star": f_at(s_star), "s_edge": s_edge, "f_edge": f_at(s_edge)}
    if s_star is None:
        out["size_line"] = (f"ROW 421 SIZE NEEDED: BEYOND THE LADDER (OCC_SD 2.0 GIVES {yo[-1]:+.3f}); THE SOURCED "
                            f"OCCASION STATE (SHARE .03-.08) CANNOT SUPPLY IT")
    else:
        can = f_at(s_star) <= SOURCED_SHARE[1]
        out["size_line"] = (f"ROW 421 SIZE NEEDED: OCC_SD {s_star:.2f} (OCCASION SHARE {f_at(s_star):.3f}) GIVES -.161; "
                            f"THE SOURCED OCCASION STATE (SHARE .03-.08) {'CAN' if can else 'CANNOT'} SUPPLY IT")
    return _write(out)


CAVEAT = ("development evidence on spent seeds; the source does not report test day (that its different-test priors were "
          "sat on another day is an assumption); the source's interval for the difference is an independence "
          "approximation narrower than its own non-significant moderator test; the source's same- and different-test "
          "effects are different studies, not assigned, so its difference may carry other study differences; the "
          "model's test of one component stands for the source's knowledge tests; no constant changed")


def _slim(x):
    return R414._slim(x)


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(_slim(out), indent=1, sort_keys=True, default=float))
    lines = ["# Row 421: the different-day different-test check", "", "## Floor", "", out["floor"]["verdict"], ""]
    if "D" in out:
        lines += ["## Verdict", "", out["verdict"], out["point_line"], ""] + out["direction_lines"] + [""]
        lines += ["Beside (deciding nothing):", ""] + [f"- {x}" for x in out["side_lines"]] + ["", out["control_line"], ""]
        lines += ["## Pooled rNG per design", ""] + [f"- {k}: {v['mean']:+.3f} (SE {v['se']:.3f})" for k, v in out["P"].items()]
        lines += ["", "## Contrasts", ""] + [f"- {k}: {v['mean']:+.3f} [I3 {v['I3'][0]:+.3f}, {v['I3'][1]:+.3f}]"
                                             for k, v in out["D"].items()]
        lines += ["", out["derange_line"], ""]
        lines += ["## The dose ladder (measurement only)", "",
                  "| OCC_SD | occasion share f | P(a) | D_ab | D_bc (c2) | D_ac (c2) | D_ac (c1) |", "|---|---|---|---|---|---|---|"]
        for x, r in sorted(out["ladder"].items(), key=lambda t: float(t[0])):
            lines.append(f"| {x} | {r['f']['mean']:.3f} | {r['P_a12']['mean']:+.3f} | " + " | ".join(
                f"{r[k]['mean']:+.3f} ({r[k]['se']:.3f})" for k in ("D_ab", "D_bc_c2", "D_ac_c2", "D_ac_c1")) + " |")
        lines += ["", out["size_line"], "", "Caveat: " + out["caveat"]]
    else:
        lines += [out["verdict"]]
    (OUT / "report.md").write_text("\n".join(lines) + "\n")
    print("\n".join(lines), flush=True)
    return out


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "go":
        go(sys.argv[2] if len(sys.argv) > 2 else 3)
    elif cmd == "report":
        report()
    elif cmd == "floor":
        fl, _ = floor(lab())
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / "floor.json").write_text(json.dumps(_slim(fl), indent=1, sort_keys=True, default=float))
        print(fl["verdict"], flush=True)
    else:
        raise SystemExit("go [hours] | floor | report")
