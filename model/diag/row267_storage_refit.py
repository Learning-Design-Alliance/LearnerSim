"""
Fix-queue row 267, third study (23 Nov 2026): a REFIT of G9 F1's storage calibration (row 102's AS/T1
calibration, reopened by) against sourced targets, with every storage form the sources support run as a RIVAL on
the same base and seeds and scored by its probability against every affected target (David's rule). It PROPOSES a
default and lists the rivals; it ADOPTS NOTHING and changes no default. DEVELOPMENT EVIDENCE ON SPENT SEEDS.
This docstring is the pre-registration (rivals, readouts, scoring, floor, verdict strings); it is committed alone, with
its two scratch variables under not_data in data/data-sources.json, before any build and before any run.

BASE: the release base, imported from release_base.py (REL and HARNESS, never retyped; at this commit REL = G9 1,
G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, OCC_SD .32, FACT_FIX 1, FACT_FIX_GROWTH 1, QUIT_CURVE 2, FACT_FIX_SHOWN 1,
R56_POT .11248; HARNESS = evaluate.R58_DESIGN_FIX True). Every rival is REL plus its own keys, set in the spec (from the
world's build, as row 102's fit and row 267's screen set them). MEM_FAST and MEM_FAST_DAYS (the fast-trace clock that
row 401 builds on) are not touched by any rival.

WHAT IS ALREADY KNOWN (not redone). (diag/row267_storage_shape.py, on REL before R56_POT joined it): lowering
G9_R102_AS or G9_T1 moves B1 and SA1 (SA_C 6) toward their sizes, P13 stays in band and B2 is not moved; lowering
G9_R102_AR moves both away and P13 above its band; no tested point reaches B1. Row 102 (diag/row102_g9_fit.py) fitted
G9_R102_AR 159.6 (x8 the rule's) and G9_R102_AS .5 (x.5) on J = zB1^2 + zB2^2 + I13^2, with row 30's sign pattern, B7's
sign and "no other target away from its band" as constraints.

THE SOURCES (diag/SOURCE-CHECKS.md, 22 Nov entries; no PDF reopened here):
  - Pyc & Rawson 2009 (doi:10.1016/j.jml.2009.01.004), Exp 1 Fig. 1, long ISI, read off the figure (+-.02): recall at
    25 min .61, .75, .80, .86 and at 1 week .13, .21, .33, .36 after 1, 3, 5, 10 correct recalls in one session.
  - Rawson & Dunlosky 2011 (doi:10.1037/a0023956), Exp 1: within one session recall at day 3 grows from one success to
    three (d .90) and not from three to four (n.s.).
  - Rowland 2014 (doi:10.1037/a0037559): B1 at >= 1 day .69 [.56, .81] (Table 1, the registered size); split by
    feedback at >= 1 day (Table B1, p. 31) .85 [.67, 1.03] with feedback, .53 [.36, .70] without; no growth of the
    testing effect with the number of tests (slope .010, SE .034).
  - Adesope et al. 2017 (doi:10.3102/0034654316689306): no feedback effect (.60 v .63); 7-42 days .69; primary .64.
  - SA1: the child-matched pooled size g .46, SE .24 (Mwangi & Sweller 1998 Exps 2 and 3), not Ginns's .78.
What they support, and so the rivals: (1) the SCALE of F1's constants is set either by row 102's calibration, by the
rule applied to Roediger & Karpicke 2006 (its own source), or by the same rule applied to Pyc & Rawson 2009; (2) within a
session storage either saturates at about three or four successes (Rawson & Dunlosky; the release's G9_F1_SESS 4) or
keeps growing to about 5-7 (Pyc & Rawson); (3) a failed retrieval either stores like a study (it is followed by the
answer: a feedback protocol, F1's current form) or stores nothing (no feedback); (4) within the current form, how much
a study or failed retrieval stores (AS) and the labile time scale (T1): the calibration this refit reopens, set by the
targets, not by any source (none of the four reports a restudy arm's forgetting rate by arm).
Pyc & Rawson's saturating recall curve is not a different storage form under F1: under the rule's own mapping (below)
it is fitted by storage LINEAR in the count of successes (tau_n = T1 (2 + n (1 - rbar) A_R)), the recall curve's
saturation coming from exp(-t / tau). Its rival is therefore its scale (rival PR), and its in-session growth (CAP8).

THE PR RULE (g9_memory.f1_rule's mapping, applied to Pyc & Rawson; judgement in the mapping, as there): retention over
the week f = recall(1 week) / recall(25 min), read as exp(-7 / tau_n) (the 25-minute test read as the rule's 5-minute
level); the first study at R = 0 stores A_S = 1 (the unit); each correct recall at R = rbar .75 stores (1 - rbar) A_R;
failed trials before a success are not counted (unreported per criterion). Least squares on ln f over n = 1, 3, 5, 10
(scipy least_squares, start (2, 1)): T1 = 2.0405 days, A_R = 1.0229 (computed by pr_rule() below, asserted to 1e-3 of
these). The fit says storage per success about equals the first study's: Pyc & Rawson's materials (Swahili-English
pairs, adults) forget faster than R&K's prose and show almost no retrieval-specific storage at this scale.

THE RIVALS (13; equal prior; each REL plus the keys named; AR0 = 159.62183336038407, AS0 = .5, T0 = 3.4871095983843814):
  Scale (where F1's constants come from):
    REL     nothing more: row 102's calibration (AR0, AS0, T0, G9_F1_SESS 4). THE CURRENT DEFAULT.
    RK      the rule from Roediger & Karpicke 2006 Exp 2 (world.py G9_AR 19.95272917004801, G9_AS 1.0, T0), set as
            G9_R102_AR 19.95272917004801, G9_R102_AS 1.0.
    PR      the same rule applied to Pyc & Rawson 2009: G9_T1 2.0405, G9_R102_AR 1.0229, G9_R102_AS 1.0 (full
            precision from pr_rule()).
  In-session growth:
    CAP8    REL + G9_F1_SESS 8 (Pyc & Rawson: storage keeps growing past four successes in one session; REL's 4 is
            Rawson & Dunlosky's saturation at three to four).
  Feedback:
    NF      REL + R267R_FAIL 0.0 (new clone-only switch, below): a failed retrieval stores nothing (no feedback);
            study and restudy keep AS. REL is the feedback form (a failure stores like a study).
  The AS/T1 refit (the calibration reopened; the current form, scale set by the targets; levels as lead 2):
    S16     G9_R102_AS AS0/8 (.0625)
    S0      G9_R102_AS 0
    T2      G9_T1 T0/2
    T4      G9_T1 T0/4
    S16T2   AS0/8, T0/2
    S16T4   AS0/8, T0/4
    K2      AS 0, T0/2
    K4      AS 0, T0/4
  Not run, by design: NF at a refit cell (at AS 0 a failure and a study both store nothing, so NF and the feedback form
  coincide there); raising AS or T1 (the mirror moves away); lowering AR alone (away, P13 above band).

THE SWITCH (clone-only patch diag/row267_storage_refit.patch; world.py's _g9_f1_event only; default R267R_FAIL 1.0 =
off = HEAD, never a default): on (any value other than 1.0), a failed retrieval's storage (kind 0) is multiplied by
R267R_FAIL. The default path takes the unchanged statement (the branch is not entered), so it is byte-identical when off
(floor N0 shows it by record digest). It does not touch MEM_FAST, R56_POT or any other event kind.

THE READOUTS (one lab, HEAD + row 245's patch as rebased by row 188 (diag/row188_row245_split_cost.patch; SA_C, default
  off; for the SA1 readout's @6 arms) + this patch):
  KA    clone_lab Readout.ka(n 400, specs {B1, B2SRC_M, B2SRC_S, B7}) (known_answers.SPECS' entries), seeds 0-9: per
        seed g of B1 (retrieval - restudy at delayed_7), B2 (spaced - heavy massed, Rohrer & Taylor's design) and
        B7 (pretest - extended study), by known_answers.contrast's rule.
  SA1   row 267's readout (row267_session_carry:readout_carry, design SA1, lever none, plant none, N 1000), called
        through readout_sa1 below, which for CAP8 alone exempts G9_F1_SESS (the rival's own key, a REL key) from the
        readout's REL assertion and is otherwise the readout unchanged; seeds 0-9: g of integrated - split at delayed_10
        at SA_C 0 (the release base: the SCORED reading) and at SA_C 6 (row 245's grid point, reported, decides nothing).
  TGT   clone_lab Readout.targets() (the 33 C2 targets, N 1500), seeds 0-3: P13_summer_loss and the other targets.
  R30   row 30's readout (Readout.design a-spaced-retrieval, N 400, clone_lab.row30_schedules()), seeds 0-5: its verdict
        (row30_restudy.readout).

THE SCORE (fixed here). Per rival r, from seed means:
  zB1  = (g_B1 - .69) / sqrt(.0638^2 + .25^2 + se^2)    known_answers.PUBLISHED["B1"] (Rowland Table 1, >= 1 day)
  zB2  = (g_B2 - d) / sqrt(se_d^2 + .25^2 + se^2)       known_answers.PUBLISHED["B2"] (Rohrer & Taylor 2007 Exp 1)
  I13  = |P13 - .20| / sqrt(sd^2 / 4 + (.15 / 2)^2 + (.25 x .15)^2)   row 102's implausibility, band [.05, .35]
  zSA1 = (g_SA1 - .46) / sqrt(.24^2 + se^2)              (no widening: states the pooled SE)
  log L_r = -(zB1^2 + zB2^2 + I13^2 + zSA1^2) / 2 (row 102's J plus SA1: a Gaussian likelihood per target, each in its
  own registered uncertainty; se is the seed SE of g at that rival). Equal priors. P_r = L_r / sum over ADMISSIBLE
  rivals. ADMISSIBLE (row 102's constraints, read on the full seed set and fixed before the bootstrap):
    C1  row 30's verdict "SIGN PATTERN MET";
    C2  B7's P(expected "+") >= .95 (known_answers.unc's t probability over seeds);
    C3  no target other than P13_summer_loss moves away from its band beyond one REL seed SD (clone_lab.side_effects
        against REL, bands targets.bands(); REL passes by definition).
  An inadmissible rival keeps its unconstrained probability in the table, marked, and is never proposed.
  UNCERTAINTY: a seed bootstrap (2000 resamples, numpy default_rng(267)): KA and SA1 seeds resampled jointly (one index
  vector over 0-9 per draw), TGT seeds over 0-3; each draw recomputes every rival's g, se, P13, sd and P_r. Reported per
  rival: P (full sample), its 95% percentile interval, and the share of draws in which it is the most probable (P_best).
  Also reported, deciding nothing: the family sums (scale: REL, RK, PR; growth: CAP8; feedback: NF; refit: the eight
  cells) and three sensitivity scorings: B1 against Rowland's no-feedback .53 [.36, .70] (se .0867) and feedback
  .85 [.67, 1.03] (se .0918) (both widening .25); SA1 against Ginns's .78 (.30, .25); the score without SA1.

THE DETECTION FLOOR (nothing is read unless all pass: "ROW 267 REFIT: FLOOR FAIL: NOT READ (<which>)"; fixed only by a
dated amendment committed before results are read):
  N0  IDENTICAL WHEN OFF: a second lab of the same commit with row 245's patch alone equals this lab at REL, seed 0, on
      KA, SA1 and TGT, by record digest.
  N1  THE BASE: REL seeds 0-9 reproduces row 188's kept REL records (diag/out/row188-redundancy/records/, spec rel_0):
      the KA summary entries of B1, B2SRC_M, B2SRC_S and B7 to 1e-12 on every key and both [mean, var] members; every SA1
      arm digest (carry-SA1-none); and TGT seeds 0-3, every target value to 1e-12. R30 has no kept REL record: reported.
  N2  EACH RIVAL TAKES: its KA seed-0 digest differs from REL's (SA1's is reported).
  FP1 STORAGE PLANT (row 102's PLANT_B1 at the release rates): G9_T1 .05, G9_R102_AS 0, G9_R102_AR 1e4; B1 changes "+"
      at 3 SE paired by seed and by at least 2 x REL's seed SE of g (clone_lab.plant_visible).
  FP2 P13 PLANT (row 102's TPLANT_P13): G9_T1 1e6; P13 changes "-" at 3 SE, seeds 0-3, by at least 2 x REL's seed SE.
  SR  THE SCORER RECOVERS A PLANT: (a) with FP1's own B1, B2 and SA1 seed means as pseudo-published sizes (each with its
      real target's uncertainty), and FP1 added to the 13 rivals, the score over B1, B2 and SA1 gives FP1 the highest
      P; (b) with REL's own B1, B2, SA1 and P13 as the pseudo-sizes (P13's band centred on REL's P13), REL gets the
      highest P. Beside it, deciding nothing: the confusion table (each rival's readings as pseudo-sizes: which rival
      the score picks and with what P), the instrument's power to separate the rivals.
  RES 3 x REL's seed SE of g is at most .10 for B1 and SA1; REL's seed SE of P13 at most .03.

THE VERDICT (strings fixed here; the 13 rivals above, none added after a result is read):
  "ROW 267 REFIT: NO ADMISSIBLE RIVAL (<R: C1|C2|C3 <keys>, ...>)"                      if none is admissible;
  otherwise, with T the most probable admissible rival:
  "ROW 267 REFIT: PROPOSED DEFAULT <T> (P <p> [<lo>, <hi>], best in <b>% of seed resamples); <CLEAR|NOT SEPARATED FROM
    <R, ...>>; CURRENT REL P <p> [<lo>, <hi>]; INADMISSIBLE: <R (reason), ...|none>"
    CLEAR when T's P >= .5 and T is best in >= 80% of resamples; else NOT SEPARATED FROM every other admissible rival
    best in >= 10% of resamples or with P >= P_T / 3. When T is REL the first words are "ROW 267 REFIT: CURRENT
    CALIBRATION KEPT" in place of "PROPOSED DEFAULT REL".
  Followed by "; AT <T>: B1 g <g> (z <z>, <REACHED|SHORT|OVER>), B2 z <z>, P13 <m> (<IN BAND|ABOVE BAND|BELOW BAND>),
    SA1 g <g> (z <z> against .46)" and the same line for REL.
  Per question (from the same table; each decides only itself):
  "SCALE: <REL|RK|PR> MOST PROBABLE (P REL <p>, RK <p>, PR <p>)";
  "IN-SESSION GROWTH: CAP 4 (REL) <MORE|LESS> PROBABLE THAN CAP 8 (P <p> v <p>)";
  "FEEDBACK: FAILURE STORES LIKE STUDY (REL) <MORE|LESS> PROBABLE THAN NOTHING (NF) (P <p> v <p>)";
  "AS/T1 REFIT: <cell> MOST PROBABLE OF THE NINE CELLS (REL included) (P within the cells <p>)".
CAVEAT on every string: development evidence on spent seeds; B1, B2 and P13 were row 102's fitted readouts and are
fitted again here, so none is held out; the refit cells are unsourced levels chosen by the targets; the PR and RK rules
carry the rule's mapping judgement (one test = one event, rbar .75, 25 min read as 5 min); Pyc & Rawson's values are
read off a figure (+-.02); a proposal is not an adoption: a default changes only by David's decision.

PRIORS (written before any run). REL beaten by the AS/T1 cells that lower weak storage: K2, K4 or T4 most probable (B1
z near -.6 in), not CLEAR among them (B1's target uncertainty is about .26 in g). RK and PR low or inadmissible (P13
above band: their AR is far below row 102's). CAP8 below REL (row 102: SESS 8 worse on B1 and P13). NF below REL (a test
arm whose failures store nothing keeps less: B1 down). SA1 at SA_C 0 moves by under .02 everywhere, so it scales every
rival's L about equally and decides little. Sensitivity: against .53 REL gains; against .85 the T1/4 cells gain.

PLACEMENT (section 11; local; this container: 4 cores, 15 GB, bash cgroup memory
limit 14.3 GB (memory.limit_in_bytes 14338744320); sibling sessions share the cores):
  | job | per unit (source) | peak memory | count | core-min |
  | KA {B1, B2SRC, B7}, N 400 | about 15 s: row 188's full 9-design battery 31.6 s (diag/out/row188-redundancy/
  |   records/ka-n400/edit/rel_0/seed0.json) | about .4 GB | 13 x 10 + FP1 10 + null 1 = 141 | about 35 |
  | SA1, N 1000 | 36.0 s (.../carry-SA1-none/edit/rel_0/seed0.json) | about .8 GB | 141 | about 85 |
  | TGT, N 1500 | 232 s (.../targets-n1500/edit/Trel_0/seed0.json; 157 s in row 243's record) | about 1 GB |
  |   13 x 4 + FP2 4 + null 1 = 57 | about 220 |
  | R30, N 400 | 14.6-16.8 s (diag/out/h1-memory/records/row30-n400/edit/Vbc/seed0.json) | about .4 GB | 13 x 6 = 78 |
  |   about 21 |
  About 6 core-hours; R267R_WORKERS (default 3) at nice 15: about 2-3 hours wall. Device: this container (peak about
  3 GB with 3 workers, under the 14.3 GB limit). Launched detached, a tracked watcher beside it (restarted at its
  2-hour limit); resumable (clone_lab keeps every record; a rerun skips fresh ones).

Reads no corpus and nothing unpublished. Scratch: R267R_SCRATCH (the labs; deleted after the report). Workers:
R267R_WORKERS (default 3), nice 15. Kept aggregates: diag/out/row267-refit/ (result.json, floor.json, and the per-seed
records of the readouts, which are aggregates). Printed numbers rounded once, from unrounded values.

AMENDMENT 1 (23 Nov, 01:55 UTC, during the rivals phase, before any rival's result was read; only the floor's REL and FP1
records had been looked at): CAP8's SA1 jobs failed, all of them, at row 267's readout's end-of-run check, which compares
the world with its own module-level copy of REL and so refused CAP8's G9_F1_SESS 8 after the run. readout_sa1 now also
gives that copy the rival's exempt key. Changing the script changes the frozen tree, so CAP8's SA1 runs on a second lab
(labcap) frozen at this amendment's commit with the same two patches; a floor check N0c is added: labcap's REL SA1 seed-0
arms equal the main lab's. Every other job, rival and rule is unchanged.

    R267R_SCRATCH=<dir> python3 diag/row267_storage_refit.py run      # resumable: floor inputs, rivals, report
    R267R_SCRATCH=<dir> python3 diag/row267_storage_refit.py report
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
from release_base import REL, HARNESS  # noqa: E402

OUT = HERE / "out" / "row267-refit"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL
PATCHES = (HERE / "row188_row245_split_cost.patch", HERE / "row267_storage_refit.patch")  # row 245 rebased (row 188)
R188 = HERE / "out" / "row188-redundancy" / "records"
SEEDS = tuple(range(10))
TSEEDS = (0, 1, 2, 3)
RSEEDS = tuple(range(6))
AR0, AS0, T0 = 159.62183336038407, 0.5, 3.4871095983843814
KA_DESIGNS = ("B1", "B2SRC_M", "B2SRC_S", "B7")
# Pyc & Rawson 2009 Exp 1 Fig. 1, long ISI (diag/SOURCE-CHECKS.md, 22 Nov): (criterion, 25 min, 1 week), read off the figure
PR09 = ((1, 0.61, 0.13), (3, 0.75, 0.21), (5, 0.80, 0.33), (10, 0.86, 0.36))
RBAR = 0.75


def pr_rule():
    """g9_memory.f1_rule's mapping applied to Pyc & Rawson 2009: tau_n = T1 (2 + n (1 - rbar) A_R), A_S 1."""
    from scipy.optimize import least_squares
    y = [math.log(w / m) for _, m, w in PR09]

    def res(p):
        t1, a = p
        return [-7.0 / (t1 * (2 + n * (1 - RBAR) * a)) - yy for (n, _, _), yy in zip(PR09, y)]
    r = least_squares(res, [2.0, 1.0], bounds=([1e-3, 0.0], [50.0, 1e4]))
    t1, a = (float(x) for x in r.x)
    assert abs(t1 - 2.0405) < 1e-3 and abs(a - 1.0229) < 1e-3, (t1, a)
    return {"T1": t1, "A_R": a, "A_S": 1.0, "resid_ln_f": [float(x) for x in r.fun]}


PR = pr_rule()
RIVALS = {
    "REL": {},
    "RK": {"G9_R102_AR": 19.95272917004801, "G9_R102_AS": 1.0},
    "PR": {"G9_T1": PR["T1"], "G9_R102_AR": PR["A_R"], "G9_R102_AS": 1.0},
    "CAP8": {"G9_F1_SESS": 8},
    "NF": {"R267R_FAIL": 0.0},
    "S16": {"G9_R102_AS": AS0 / 8}, "S0": {"G9_R102_AS": 0.0},
    "T2": {"G9_T1": T0 / 2}, "T4": {"G9_T1": T0 / 4},
    "S16T2": {"G9_R102_AS": AS0 / 8, "G9_T1": T0 / 2}, "S16T4": {"G9_R102_AS": AS0 / 8, "G9_T1": T0 / 4},
    "K2": {"G9_R102_AS": 0.0, "G9_T1": T0 / 2}, "K4": {"G9_R102_AS": 0.0, "G9_T1": T0 / 4}}
NAMES = tuple(RIVALS)
CELLS = ("REL", "S16", "S0", "T2", "T4", "S16T2", "S16T4", "K2", "K4")
FAMILIES = {"scale": ("REL", "RK", "PR"), "growth": ("CAP8",), "feedback": ("NF",),
            "refit": ("S16", "S0", "T2", "T4", "S16T2", "S16T4", "K2", "K4")}
PLANTS = {"FP1": {"G9_T1": 0.05, "G9_R102_AS": 0.0, "G9_R102_AR": 1e4}, "FP2": {"G9_T1": 1e6}}
BAND13 = (0.05, 0.35)
HW13 = (BAND13[1] - BAND13[0]) / 2
C13 = (BAND13[0] + BAND13[1]) / 2
SA1_SIZE = (0.46, 0.24, 0.0)  # 
SENS_B1 = {"nofb": (0.53, (0.70 - 0.36) / (2 * 1.959963984540054), 0.25),
           "fb": (0.85, (1.03 - 0.67) / (2 * 1.959963984540054), 0.25)}
SENS_SA1 = (0.78, 0.30, 0.25)
NBOOT = 2000
RES_MAX, RES13_MAX = 0.10, 0.03
CAVEAT = ("development evidence on spent seeds; B1, B2 and P13 were row 102's fitted readouts and are fitted again here, "
          "so none is held out; the refit cells are unsourced levels chosen by the targets; the PR and RK rules carry the "
          "rule's mapping judgement (one test = one event, rbar .75, 25 min read as 5 min); Pyc & Rawson's values are "
          "read off a figure (+-.02); a proposal is not an adoption: a default changes only by David's decision")


def _lab_mod():
    p = str(WM / "lab")
    if p not in sys.path:
        sys.path.insert(0, p)
    import clone_lab as CL
    return CL


def _ka():
    return _lab_mod().known_answers_module()


# ------------------------------------------------------------------------------------------------ the SA1 readout
def readout_sa1(root, spec, seed, params):
    """Row 267's carry readout, unchanged, except that a rival's own REL key (CAP8's G9_F1_SESS, and only that) is
    exempt from its release-base assertion; every other REL key is still asserted."""
    import release_base as RB
    import row267_session_carry as R
    ex = [k for k in RB.REL if k in spec.get("set", {}) and spec["set"][k] != RB.REL[k]]
    assert set(ex) <= {"G9_F1_SESS"}, ex
    if ex:
        def _am(W):
            RB.assert_settings({k: (RB.REL[k] if k in ex else getattr(W, k)) for k in RB.REL}, "readout_sa1")
            for k in ex:
                assert getattr(W, k) == type(getattr(W, k))(spec["set"][k]), k
        RB.assert_module = _am
        R.REL = {**R.REL, **{k: spec["set"][k] for k in ex}}  # amendment 1: the readout's end-of-run check reads its own REL
    return R.readout_carry(root, spec, seed, params)


# ------------------------------------------------------------------------------------------------ the lab
def readouts():
    CL = _lab_mod()
    KA = _ka()
    specs = {k: KA.SPECS[k] for k in KA_DESIGNS}
    return {"KA": CL.Readout.ka(400, specs=specs, name="ka-b1b2srcb7-n400"),
            "SA1": CL.Readout.custom("row267_storage_refit:readout_sa1",
                                     {"design": "SA1", "n": 1000, "lever": "none", "plant": None},
                                     name="refit-SA1-n1000"),
            "TGT": CL.Readout.targets(),
            "R30": CL.Readout.design("a-spaced-retrieval", n=400, schedules=CL.row30_schedules(), name="row30-n400")}


def _specs():
    out = {}
    for nm, st in list(RIVALS.items()) + list(PLANTS.items()):
        out[nm] = {"set": {**REL, **st}, "harness": dict(HARNESS)}
        out["T" + nm] = {"set": {**REL, **st}}  # the targets readout takes world-side variants only
    return out


def labs():
    CL = _lab_mod()
    scr = os.environ.get("R267R_SCRATCH")
    assert scr, "set R267R_SCRATCH"
    extra = [f"{WMREL}/diag/row267_storage_refit.py", f"{WMREL}/diag/row267_session_carry.py",
             f"{WMREL}/diag/row245_split_attention.py", f"{WMREL}/diag/row266_fact_growth.py",
             f"{WMREL}/diag/row30_restudy.py", f"{WMREL}/release_base.py"]
    lab = CL.Lab(Path(scr) / "lab", keep=OUT / "records")
    if not lab.meta_path.exists():
        lab.freeze(extra_files=extra)
        lab.apply_patch(PATCHES[0], label="row 245: SA_C, SA_RIV_C, PRESENTATION_SPLIT_EXT (default off)")
        lab.apply_patch(PATCHES[1], label="row 267 refit: R267R_FAIL (default 1.0)")
    lab0 = CL.Lab(Path(scr) / "lab0", keep=OUT / "records-null")
    if not lab0.meta_path.exists():
        lab0.freeze(commit=lab.meta["commit"], extra_files=extra)
        lab0.apply_patch(PATCHES[0], label="row 245: SA_C, SA_RIV_C, PRESENTATION_SPLIT_EXT (default off)")
    sp = _specs()
    for nm, s in sp.items():
        lab.add_spec(nm, s)
    for nm in ("REL", "TREL"):
        lab0.add_spec(nm, sp[nm])
    return lab, lab0


def labcap():
    """Amendment 1: CAP8's SA1 jobs on a lab frozen at the amendment's commit (the readout wrapper fixed), same patches."""
    CL = _lab_mod()
    lab = labs()[0]
    extra = [f"{WMREL}/diag/row267_storage_refit.py", f"{WMREL}/diag/row267_session_carry.py",
             f"{WMREL}/diag/row245_split_attention.py", f"{WMREL}/diag/row266_fact_growth.py",
             f"{WMREL}/diag/row30_restudy.py", f"{WMREL}/release_base.py"]
    lc = CL.Lab(Path(os.environ["R267R_SCRATCH"]) / "labcap", keep=OUT / "records-cap8")
    if not lc.meta_path.exists():
        lc.freeze(extra_files=extra)
        lc.apply_patch(PATCHES[0], label="row 245: SA_C, SA_RIV_C, PRESENTATION_SPLIT_EXT (default off)")
        lc.apply_patch(PATCHES[1], label="row 267 refit: R267R_FAIL (default 1.0)")
    sp = _specs()
    for nm in ("REL", "CAP8"):
        lc.add_spec(nm, sp[nm])
    assert lc.meta["commit"] != lab.meta["commit"]
    return lc


_LC = {}


def _sa_lab(lab, name):
    if name != "CAP8":
        return lab
    if "lc" not in _LC:
        _LC["lc"] = labcap()
    return _LC["lc"]


def _spec_name(kind, name):
    return ("T" + name) if kind == "TGT" else name


def _J(lab, kind, name, seeds):
    pp = [lab.dir / "edit" / WMREL / "diag"] if kind == "SA1" else []
    return [lab.job(readouts()[kind], "edit", _spec_name(kind, name), s, pythonpath=pp) for s in seeds]


def _recs(lab, kind, name, seeds):
    x = lab.load(readouts()[kind], "edit", _spec_name(kind, name), seeds, strict=True)
    assert [y["seed"] for y in x] == list(seeds), f"missing {kind} {name}: {[y['seed'] for y in x]}"
    return x


def _run(lab, jobs):
    r = lab.run(jobs, workers=int(os.environ.get("R267R_WORKERS", "3")), nice=15)
    print(r, flush=True)
    assert not r["failed"], r["failed"]


# ------------------------------------------------------------------------------------------------ per-seed readings
def _mse(v):
    import numpy as np
    v = np.asarray(v, float)
    return float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v)))


def ka_rows(recs):
    """Per seed: g and D of B1, B2 and B7 by known_answers' contrast rule (checked against known_answers.contrast)."""
    KA = _ka()
    cs = {c[0]: c for c in KA.CONTRASTS if c[0] in ("B1", "B2", "B7")}
    rows = [{} for _ in recs]
    for cid, c in cs.items():
        _, d, x, y, key, grp, exp, band = c
        assert grp == "all", c
        for row, r in zip(rows, recs):
            s = r["stats"]["summary"]
            ss = s[d] if d in s else {a: v for dd in KA.MERGED_DESIGNS[d] for a, v in s[dd].items()}
            (mx, vx), (my, vy) = ss[x][f"{key}|{grp}"], ss[y][f"{key}|{grp}"]
            sd = math.sqrt((vx + vy) / 2)
            row[cid] = {"D": mx - my, "g": (mx - my) / sd if sd > 0 else 0.0}
        ref = KA.contrast([{"summary": r["stats"]["summary"]} for r in recs], c)
        assert abs(ref["g"] - sum(rw[cid]["g"] for rw in rows) / len(rows)) < 1e-12, cid
    return rows


def sa_rows(recs):
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import row267_session_carry as R
    a, b = R.per_seed(recs, "SA1"), R.per_seed(recs, "SA1rel")
    return [{"SA1at6": x["g"], "SA1": y["g"]} for x, y in zip(a, b)]


def reading(lab, name, tgt=True, r30=True):
    """One rival's per-seed values: g of B1, B2, B7 (KA), SA1 at SA_C 0 and 6, P13 and the targets, row 30's verdict."""
    KA = _ka()
    ka = ka_rows(_recs(lab, "KA", name, SEEDS))
    sa = sa_rows(_recs(_sa_lab(lab, name), "SA1", name, SEEDS))
    out = {"g": {c: [r[c]["g"] for r in ka] for c in ("B1", "B2", "B7")},
           "D": {c: [r[c]["D"] for r in ka] for c in ("B1", "B2", "B7")}}
    out["g"].update({c: [r[c] for r in sa] for c in ("SA1", "SA1at6")})
    d7 = out["D"]["B7"]
    m, se = _mse(d7)
    gm, gse = _mse(out["g"]["B7"])
    out["B7"] = {"D": m, "se": se, "g": gm, "p_expected": KA.unc(m, se, gm, gse, len(d7), "+")["p_expected"]}
    if tgt:
        tr = _recs(lab, "TGT", name, TSEEDS)
        out["tgt"] = {r["seed"]: r["stats"] for r in tr}
        out["P13"] = [r["stats"]["P13_summer_loss"] for r in tr]
    if r30:
        if str(HERE) not in sys.path:
            sys.path.insert(0, str(HERE))
        import row30_restudy as R30
        rr = _recs(lab, "R30", name, RSEEDS)
        rd = R30.readout([{"seed": r["seed"], "summary": r["stats"]} for r in rr])
        out["R30"] = {"verdict": rd["verdict"],
                      "D": {k: rd["RK"][k]["D"] for k in ("immediate", "delayed_7", "delayed_30")}}
    return out


# ------------------------------------------------------------------------------------------------ the score
def _pub():
    KA = _ka()
    return {"B1": tuple(float(x) for x in KA.PUBLISHED["B1"][:3]), "B2": tuple(float(x) for x in KA.PUBLISHED["B2"][:3]),
            "SA1": SA1_SIZE, "P13": C13}


def _z(m, se, sz):
    return (m - sz[0]) / math.sqrt(sz[1] ** 2 + sz[2] ** 2 + se ** 2)


def _i13(v, centre=C13):
    import numpy as np
    v = np.asarray(v, float)
    sd = float(v.std(ddof=1)) if len(v) > 1 else 0.0
    return abs(float(v.mean()) - centre) / math.sqrt(sd ** 2 / len(v) + (HW13 / 2) ** 2 + (0.25 * HW13) ** 2)


def terms(rd, pub, use=("B1", "B2", "P13", "SA1"), ia=None, it=None):
    """The z terms of one rival's reading (optionally on resampled seed indices ia (KA, SA1) and it (TGT))."""
    import numpy as np
    out = {}
    for c in ("B1", "B2", "SA1"):
        if c in use:
            v = np.asarray(rd["g"][c], float)
            v = v if ia is None else v[ia]
            m, se = float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v)))
            out[c] = _z(m, se, pub[c])
    if "P13" in use:
        v = np.asarray(rd["P13"], float)
        out["P13"] = _i13(v if it is None else v[it], pub["P13"])
    return out


def probs(rds, pub, names, use=("B1", "B2", "P13", "SA1"), ia=None, it=None):
    import numpy as np
    ll = np.array([-0.5 * sum(t ** 2 for t in terms(rds[n], pub, use, ia, it).values()) for n in names])
    p = np.exp(ll - ll.max())
    return dict(zip(names, (p / p.sum()).tolist())), dict(zip(names, ll.tolist()))


def bootstrap(rds, pub, names, use=("B1", "B2", "P13", "SA1")):
    import numpy as np
    rng = np.random.default_rng(267)
    P = {n: [] for n in names}
    best = {n: 0 for n in names}
    for _ in range(NBOOT):
        ia = rng.integers(0, len(SEEDS), len(SEEDS))
        it = rng.integers(0, len(TSEEDS), len(TSEEDS))
        p, _ = probs(rds, pub, names, use, ia, it)
        for n in names:
            P[n].append(p[n])
        best[max(p, key=p.get)] += 1
    return {n: {"ci95": [float(np.percentile(P[n], 2.5)), float(np.percentile(P[n], 97.5))],
                "p_best": best[n] / NBOOT} for n in names}


def admissibility(rds):
    CL = _lab_mod()
    import targets as T
    bands = T.bands()
    out = {}
    for n in NAMES:
        r = rds[n]
        c1 = r["R30"]["verdict"] == "SIGN PATTERN MET"
        c2 = r["B7"]["p_expected"] >= 0.95
        if n == "REL":
            away = []
        else:
            se = CL.side_effects(rds["REL"]["tgt"], r["tgt"], bands=bands)
            away = [k for k in se["moved_away_from_band"] if k != "P13_summer_loss"]
        reasons = ([f"C1 ({r['R30']['verdict']})"] if not c1 else []) + \
                  ([f"C2 (B7 P {r['B7']['p_expected']:.2f})"] if not c2 else []) + \
                  ([f"C3 ({', '.join(away)})"] if away else [])
        out[n] = {"C1": c1, "C2": c2, "C3_away": away, "admissible": not reasons, "reasons": reasons}
    return out


def _cls_b(z):
    return "REACHED" if abs(z) <= 1 else ("SHORT" if z < -1 else "OVER")


def _cls13(m):
    return "IN BAND" if BAND13[0] <= m <= BAND13[1] else ("ABOVE BAND" if m > BAND13[1] else "BELOW BAND")


def summary_row(rd, pub):
    s = {}
    for c in ("B1", "B2", "B7", "SA1", "SA1at6"):
        m, se = _mse(rd["g"][c])
        s[c] = {"g": m, "se": se}
        if c in ("B1", "B2", "SA1"):
            s[c]["z"] = _z(m, se, pub[c])
    s["SA1at6"]["z_vs_.46"] = _z(s["SA1at6"]["g"], s["SA1at6"]["se"], SA1_SIZE)
    m13, se13 = _mse(rd["P13"])
    s["P13"] = {"mean": m13, "se": se13, "I13": _i13(rd["P13"]), "class": _cls13(m13)}
    s["B7"]["p_expected"] = rd["B7"]["p_expected"]
    s["R30"] = rd["R30"]
    return s


# ------------------------------------------------------------------------------------------------ floor
def _change(a, b):
    return _lab_mod().paired_sign([y - x for x, y in zip(a, b)], k=3.0)


def _pseudo(pub, rd, with13=True):
    ps = {**pub, **{c: (_mse(rd["g"][c])[0],) + tuple(pub[c][1:]) for c in ("B1", "B2", "SA1")}}
    if with13:
        ps["P13"] = _mse(rd["P13"])[0]
    return ps


def floor(lab, lab0, rds):
    CL = _lab_mod()
    res, ok = {}, {}
    n0 = {kind: _recs(lab, kind, "REL", (0,))[0]["digest"] == _recs(lab0, kind, "REL", (0,))[0]["digest"]
          for kind in ("KA", "SA1", "TGT")}
    res["N0"], ok["N0"] = n0, all(n0.values())
    lc = _sa_lab(lab, "CAP8")  # amendment 1: the CAP8 lab runs REL identically (SA1, seed 0)
    res["N0c"] = _recs(lc, "SA1", "REL", (0,))[0]["stats"]["arms"] == _recs(lab, "SA1", "REL", (0,))[0]["stats"]["arms"]
    ok["N0c"] = res["N0c"]
    n1 = {"KA_max_abs_diff": {}, "SA1_digests_equal": {}, "TGT_max_abs_diff": {}}
    for s in SEEDS:
        mine = _recs(lab, "KA", "REL", (s,))[0]["stats"]["summary"]
        r188 = json.loads((R188 / "ka-n400" / "edit" / "rel_0" / f"seed{s}.json").read_text())["stats"]["summary"]
        worst = 0.0
        for d in KA_DESIGNS:
            assert set(mine[d]) == set(r188[d]), d
            for arm in mine[d]:
                assert set(mine[d][arm]) == set(r188[d][arm]), (d, arm)
                for key in mine[d][arm]:
                    for j in (0, 1):
                        worst = max(worst, abs(mine[d][arm][key][j] - r188[d][arm][key][j]))
        n1["KA_max_abs_diff"][s] = worst
        sa = _recs(lab, "SA1", "REL", (s,))[0]["stats"]["arms"]
        r = json.loads((R188 / "carry-SA1-none" / "edit" / "rel_0" / f"seed{s}.json").read_text())["stats"]["arms"]
        n1["SA1_digests_equal"][s] = set(sa) == set(r) and all(sa[k]["digest"] == r[k]["digest"] for k in sa)
    for s in TSEEDS:
        mine = _recs(lab, "TGT", "REL", (s,))[0]["stats"]
        r = json.loads((R188 / "targets-n1500" / "edit" / "Trel_0" / f"seed{s}.json").read_text())["stats"]
        assert set(mine) == set(r)
        n1["TGT_max_abs_diff"][s] = max(
            (0.0 if mine[k] == r[k] else (abs(mine[k] - r[k]) if None not in (mine[k], r[k]) else float("inf")))
            for k in mine)
    res["N1"] = n1
    ok["N1"] = (max(n1["KA_max_abs_diff"].values()) <= 1e-12 and all(n1["SA1_digests_equal"].values())
                and max(n1["TGT_max_abs_diff"].values()) <= 1e-12)
    n2 = {nm: _recs(lab, "KA", nm, (0,))[0]["digest"] != _recs(lab, "KA", "REL", (0,))[0]["digest"]
          for nm in NAMES if nm != "REL"}
    res["N2"], ok["N2"] = n2, all(n2.values())
    res["N2_SA1_differs"] = {nm: _recs(_sa_lab(lab, nm), "SA1", nm, (0,))[0]["digest"] != _recs(lab, "SA1", "REL", (0,))[0]["digest"]
                             for nm in NAMES if nm != "REL"}
    base = rds["REL"]
    fp1 = reading(lab, "FP1", tgt=False, r30=False)
    ch = _change(base["g"]["B1"], fp1["g"]["B1"])
    se_rel = _mse(base["g"]["B1"])[1]
    fp = {"FP1:B1": {"change_g": ch, "rel_se_g": se_rel,
                     "pass": ch["sign"] == "+" and CL.plant_visible(ch["mean"], se_rel)},
          "FP1:SA1 (reported)": _change(base["g"]["SA1"], fp1["g"]["SA1"])}
    f13 = [r["stats"]["P13_summer_loss"] for r in _recs(lab, "TGT", "FP2", TSEEDS)]
    ch = _change(base["P13"], f13)
    se13 = _mse(base["P13"])[1]
    fp["FP2:P13"] = {"change": ch, "rel_se": se13, "pass": ch["sign"] == "-" and CL.plant_visible(ch["mean"], se13)}
    res["FP"], ok["FP"] = fp, fp["FP1:B1"]["pass"] and fp["FP2:P13"]["pass"]
    pub = _pub()
    pa, _ = probs({**rds, "FP1": fp1}, _pseudo(pub, fp1, with13=False), NAMES + ("FP1",), use=("B1", "B2", "SA1"))
    pb, _ = probs(rds, _pseudo(pub, base), NAMES)
    res["SR"] = {"a_FP1": {"P": pa, "top": max(pa, key=pa.get)}, "b_REL": {"P": pb, "top": max(pb, key=pb.get)}}
    ok["SR"] = res["SR"]["a_FP1"]["top"] == "FP1" and res["SR"]["b_REL"]["top"] == "REL"
    conf = {}
    for t in NAMES:
        p, _ = probs(rds, _pseudo(pub, rds[t]), NAMES)
        top = max(p, key=p.get)
        conf[t] = {"picked": top, "P_picked": p[top], "P_true": p[t]}
    res["confusion"] = conf
    rs = {"B1_3se": 3 * se_rel, "SA1_3se": 3 * _mse(base["g"]["SA1"])[1], "P13_se": se13}
    res["RES"] = rs
    ok["RES"] = rs["B1_3se"] <= RES_MAX and rs["SA1_3se"] <= RES_MAX and rs["P13_se"] <= RES13_MAX
    res["ok"] = ok
    res["verdict"] = "FLOOR PASS" if all(ok.values()) else \
        "ROW 267 REFIT: FLOOR FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    return res


# ------------------------------------------------------------------------------------------------ the read
def read(rds):
    pub = _pub()
    adm = admissibility(rds)
    p_all, ll = probs(rds, pub, NAMES)
    ok = [n for n in NAMES if adm[n]["admissible"]]
    rows = {n: {"summary": summary_row(rds[n], pub), "terms": terms(rds[n], pub), "logL": ll[n],
                "P_unconstrained": p_all[n], "admissibility": adm[n]} for n in NAMES}
    out = {"rivals": rows, "pr_rule": PR, "caveat": CAVEAT}
    if not ok:
        out["verdict"] = "ROW 267 REFIT: NO ADMISSIBLE RIVAL (" + ", ".join(
            f"{n}: {'; '.join(adm[n]['reasons'])}" for n in NAMES) + ")"
        return out
    p, _ = probs(rds, pub, ok)
    bs = bootstrap(rds, pub, ok)
    for n in ok:
        rows[n].update({"P": p[n], "ci95": bs[n]["ci95"], "p_best": bs[n]["p_best"]})
    T = max(p, key=p.get)
    clear = p[T] >= 0.5 and bs[T]["p_best"] >= 0.8
    near = [n for n in ok if n != T and (bs[n]["p_best"] >= 0.1 or p[n] >= p[T] / 3)]

    def pci(n):
        return f"P {p[n]:.3f} [{bs[n]['ci95'][0]:.3f}, {bs[n]['ci95'][1]:.3f}]"
    head = "ROW 267 REFIT: CURRENT CALIBRATION KEPT" if T == "REL" else f"ROW 267 REFIT: PROPOSED DEFAULT {T}"
    v = (f"{head} ({pci(T)}, best in {100 * bs[T]['p_best']:.0f}% of seed resamples); "
         + ("CLEAR" if clear else "NOT SEPARATED FROM " + (", ".join(near) or "none"))
         + (f"; CURRENT REL {pci('REL')}" if "REL" in ok else "; CURRENT REL INADMISSIBLE")
         + "; INADMISSIBLE: " + (", ".join(f"{n} ({'; '.join(adm[n]['reasons'])})" for n in NAMES
                                         if not adm[n]["admissible"]) or "none"))

    def at(n):
        s = rows[n]["summary"]
        return (f"AT {n}: B1 g {s['B1']['g']:+.3f} (z {s['B1']['z']:+.2f}, {_cls_b(s['B1']['z'])}), B2 z "
                f"{s['B2']['z']:+.2f}, P13 {s['P13']['mean']:.3f} ({s['P13']['class']}), SA1 g {s['SA1']['g']:+.3f} "
                f"(z {s['SA1']['z']:+.2f} against .46)")
    v += "; " + at(T) + ("; " + at("REL") if T != "REL" else "")
    out["verdict"] = v
    pu = p_all  # each question compares rivals on the unconstrained P over all 13

    def q(a, b):
        return "MORE" if pu[a] > pu[b] else "LESS"
    sc = max(FAMILIES["scale"], key=pu.get)
    cell = max(CELLS, key=pu.get)
    pc = sum(pu[c] for c in CELLS)
    out["questions"] = {
        "scale": f"SCALE: {sc} MOST PROBABLE (P REL {pu['REL']:.3f}, RK {pu['RK']:.3f}, PR {pu['PR']:.3f})",
        "growth": (f"IN-SESSION GROWTH: CAP 4 (REL) {q('REL', 'CAP8')} PROBABLE THAN CAP 8 "
                   f"(P {pu['REL']:.3f} v {pu['CAP8']:.3f})"),
        "feedback": (f"FEEDBACK: FAILURE STORES LIKE STUDY (REL) {q('REL', 'NF')} PROBABLE THAN NOTHING (NF) "
                     f"(P {pu['REL']:.3f} v {pu['NF']:.3f})"),
        "refit": (f"AS/T1 REFIT: {cell} MOST PROBABLE OF THE NINE CELLS (REL included) (P within the cells "
                  f"{pu[cell] / pc:.3f})")}
    out["questions_note"] = "per-question P is the unconstrained P over all 13 rivals"
    out["families"] = {f: sum(p.get(n, 0.0) for n in m) for f, m in FAMILIES.items()}
    sens = {}
    for lab_, use, pb in (("B1_nofeedback_.53", None, {**pub, "B1": SENS_B1["nofb"]}),
                          ("B1_feedback_.85", None, {**pub, "B1": SENS_B1["fb"]}),
                          ("SA1_ginns_.78", None, {**pub, "SA1": SENS_SA1}),
                          ("without_SA1", ("B1", "B2", "P13"), pub)):
        ps, _ = probs(rds, pb, ok, **({"use": use} if use else {}))
        sens[lab_] = {"P": ps, "top": max(ps, key=ps.get)}
    out["sensitivity"] = sens
    return out


def run():
    lab, lab0 = labs()
    _run(lab0, _J(lab0, "KA", "REL", (0,)) + _J(lab0, "SA1", "REL", (0,)) + _J(lab0, "TGT", "REL", (0,)))
    _run(lab, _J(lab, "KA", "REL", SEEDS) + _J(lab, "SA1", "REL", SEEDS) + _J(lab, "TGT", "REL", TSEEDS)
         + _J(lab, "R30", "REL", RSEEDS) + _J(lab, "KA", "FP1", SEEDS) + _J(lab, "SA1", "FP1", SEEDS)
         + _J(lab, "TGT", "FP2", TSEEDS))
    jobs = []
    for nm in NAMES:
        if nm != "REL":
            jobs += (_J(lab, "TGT", nm, TSEEDS) + _J(lab, "SA1", nm, SEEDS) + _J(lab, "KA", nm, SEEDS)
                     + _J(lab, "R30", nm, RSEEDS))
    lc = labcap()
    _run(lc, _J(lc, "SA1", "REL", (0,)) + _J(lc, "SA1", "CAP8", SEEDS))
    jobs = [j for j in jobs if not (j["readout"]["name"] == readouts()["SA1"].name and j["spec_name"] == "CAP8")]
    _run(lab, jobs)
    return report()


def report():
    lab, lab0 = labs()
    rds = {n: reading(lab, n) for n in NAMES}
    f = floor(lab, lab0, rds)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1, default=float) + "\n")
    print(f["verdict"], json.dumps(f["ok"]))
    res = {"design": "diag/row267_storage_refit.py docstring (pre-registration committed alone before any build or run)",
           "label": "development evidence on spent seeds; a proposal, nothing adopted, no default changed",
           "commit": lab.meta["commit"], "release_base": {"REL": REL, "HARNESS": HARNESS}, "seeds": list(SEEDS),
           "target_seeds": list(TSEEDS), "r30_seeds": list(RSEEDS), "rivals": RIVALS, "plants": PLANTS,
           "floor": f["verdict"]}
    if f["verdict"] == "FLOOR PASS":
        r = read(rds)
        res.update({k: v for k, v in r.items() if k != "rivals"})
        res["table"] = r["rivals"]
        print(res["verdict"])
        for v in res.get("questions", {}).values():
            print(v)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    return res


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]]()
