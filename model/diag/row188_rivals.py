"""
Rows 55 and 188 under (David, 22 Nov 2026): the rival explanations of worked examples and the expertise reversal,
each run with its ablations on the same base and seeds and scored for probability against every target it affects.
A PROPOSAL, NOT AN ADOPTION: no default changes; the most probable rival is named as the proposed default and the rest
are disclosed with their scores. DEVELOPMENT EVIDENCE ON SPENT SEEDS 0-9 (P13 on 0-3).
This docstring is the read rule. It is committed alone (with diag/rival_score.py, the scoring it names, and the two
scratch variables under not_data in data/data-sources.json) before any switch below is built and before any run of
this script. The run it extends is (diag/row188_redundancy_load.py, diag/README.md "Row 188 (redundancy load)").

THE QUESTION. M1 (a redundancy load on assisted attempts, sum over a composite's components of
clip(theta / L)) gives the expert route on B6 (B1, B2 and A8 pass B6 on the 7-day design), but every grid point that
brings P4_expert into [[sealed], [sealed]] takes P4_novice out of [[sealed], [sealed]]: P4's bottom third knows part of both components
(probe below), and the load is summed over both. On B6's source design (M3: half the attempts assisted, same-session
check) the novice effect is at most +.06 against the published +.79. David: "it feels like we're making a decision
without testing the merits of both."

THE RIVALS. Each family is a mechanism; its cells are a grid over its free setting (unsourced: judgement); its ablation
is the cell with the setting at 0, which for every M1-type family is M0 (the cost off, no halving).
  H0  the current forms, as reference rivals (records of reused, see REUSE):
      H0-HALF   rel_0: the release base (the 0.5 halving on every assisted short attempt).
      H0-L1     rel_1: R55_WE level 1 (halving only where automated).
      H0-NOCOST M0: R188_RED 1, RED_C 0 (no halving, no load). The ablation of every family below.
      H0-M1A    A4, A8, A16: M1 form A (load before capacity), sum.
      H0-M1B    B05, B1, B2: M1 form B (load after capacity), sum.
  H2  M1's weighting is wrong (new; all form B, R188_RED 2, which alone produced the expert route at small RED_C):
      H2-THR    count only what is known past a threshold: known_c = clip((theta/L - TAU) / (1 - TAU), 0, 1), summed.
                Cells TAU .25 and .40 x RED_C 1, 2, 4: T25_1, T25_2, T25_4, T40_1, T40_2, T40_4.
                Grounding (the step, not the numbers): Kalyuga et al. 2003 p. 27 put the cost where "a means-ends
                search is not needed due to partially, or even fully, constructed schemas", i.e. where the learner can
                execute the step; Kalyuga & Sweller 2004 (doi:10.1037/0022-0663.96.3.558) measure expertise by how far
                into a solution a learner can go unaided (rapid first-step assessment) — a step counts once it can be
                done. NOT READ for this note (listed as needed); no source gives TAU. TAU .25 sits above B6's bottom
                third's q90 frac (.27 in probe) and near P4's bottom third's median (.19, .23); .40 above
                P4's bottom third's q90 (.32, .40) and near P4's top third's median comp 3 (.40).
      H2-MAX    the largest known fraction over a composite's components, not the sum: known = max_c clip(theta/L).
                Cells RED_C 1, 2, 4: X1, X2, X4. On a short item it equals the sum (one component).
      H2-MEAN   the mean over a composite's components: known = mean_c clip(theta/L). Cells MN1, MN2, MN4. On a short
                item it equals the sum.
      Grounding for max and mean: none specific. Chen, Kalyuga & Sweller 2015 (doi:10.1037/edu0000018) and 2017
                (Educ Psychol Rev 29, 393-405, doi:10.1007/s10648-016-9359-1) treat the reversal as an element
                interactivity effect: what counts is how many interacting elements the learner must hold, which a
                schema covering the whole task reduces to one (supports a per-task, not per-component, count); NOT
                READ for this note (abstract-level knowledge only; listed as needed).
      H2-EI     (weight known steps by element interactivity) NOT BUILT: the model's element count already enters
                through n_un (1 + E_INNER (1 - frac) per unautomated component), so a weight by interactivity has no
                sourced form beyond theta / L; Tetzlaff et al. 2025 s8.1 offer interactivity as one reason the primary
                stratum is small, which is carried in H1 below. Disclosed, not scored.
  H3  a graded gain-side cost (the programme's own earlier rival, found by the prior-study search;       traces/cogload_rig1/cogload_forms.py: "F1, assisted composite gain x (1 - RHO x frac)", SUPPORTED at RHO 1 on the
      6 Nov base with P4_novice [sealed] and P4_expert [sealed], not staged): on an assisted attempt each component's gain
      is multiplied by max(0, 1 - RHO x clip(theta/L, 0, 1)), no load, and the 0.5 halving removed (short and composite
      branches; left the short branch undecided, it is applied here so B6 can see it). Cells RHO .5, .75, 1.0:
      G05, G075, G1. Grounding: Kalyuga et al. 2001 p. 587 (redundant processing costs learning) and 2003 p. 24;
      the gain-side placement is the form, judgement.
  H1  P4_novice's band is wrong for P4's learners (a TARGET reading, not a model; it changes the data, so it is NOT
      given a fit-based probability: choosing the reading that suits the model would be circular). Settled from the
      source and run as a sensitivity:
      Tetzlaff, Simonsmeier, Peters & Brod 2025, Learning and Instruction 98, 102142, doi:10.1016/j.learninstruc.2025.
      102142 (read in full 23 Nov from the copy David supplied earlier; the pooled values were already in
      targets.yaml). Its "low prior knowledge" learners are relative groups, "created by measuring prior knowledge and
      splitting along the median" or assumed from grade level, field of study, an intervention or self-evaluation
      (s1 p. 2; s6.4 p. 5; Table 3: 32 of 60 studies measured). So they are partial knowers relative to their sample,
      as P4's bottom third is. Three readings of P4 (estimate, sigma):
        POOLED    the bands as they stand (P4_novice [[sealed], [sealed]], P4_expert [[sealed], [sealed]]; read as +-2 sigma: [sealed], [sealed]
                  and [sealed], [sealed]). David kept the pooled band for P4_novice and marked it not age-supported (                  11 Nov). THE VERDICT IS READ HERE.
        AGE       Table 1, Primary Education (2 studies, 4 effects, the reference category): novices -0.29 [-0.84, 0.27],
                  experts -0.26 [-0.71, 0.20] (sigma = CI half width / 1.96). The reading declined.
        MEASURED  Table 3, Measurement (32 studies): the table prints the reference row (grade level: novices .19
                  [-.35, .73], experts -.95 [-1.32, -.58]) and, for the other rows, the difference from it (read so
                  because the p-values and CIs match differences: e.g. experts, Measurement .74 [.34, 1.14], p < .001);
                  so measured-split novices .19 + .22 = .41 and experts -.95 + .74 = -.21. Derived here, not printed;
                  sigma .175 (the pooled band's convention, judgement), since the cell's own CI is not printed.
      Verdict strings below name what changes between readings.
  M3 DOSE (a readout, not a rival): B6 on its source's dose and timing, beside B6SRC. Kalyuga et al. 2001 (pp. 581,
      583, 585): at each stage, 12 worked examples each followed by a problem against 24 problems, in one session,
      tested in that session (12-item test). "B6DOSE": the B6 spec (POP, 2 skills, 20 items a skill, procedures, low
      interactivity, constructed response), lesson day 0; on day 0, per skill, 24 one-attempt phases: the worked arm
      alternates Example (worked_example, assist share 1.0) and Problem (problem_solving) twelve times; the problem arm
      runs 24 Problem phases; check end_day 0 ("immediate", same session; scored), delayed 7 reported only. Contrasts
      B6DOSE_novice (t1, "+") and B6DOSE_reversal (t3 - t1, "-") at immediate, by known_answers.contrast's rule,
      sizes PUBLISHED B6_novice / B6_reversal. Each skill's example and problem are separated by one attempt on the
      other skill (as in B6SRC; a caveat). The design is defined in this script and passed to the battery readout;
      known_answers.py is not edited.

THE SWITCHES (built after this commit, world.py, default off, identical when off; no draw added or moved):
  R188_KNOWN (int, default 0): how M1's known steps are counted. 0 = sum of clip(theta/L) (M1, the code as it
    stands); 1 = sum of clip((theta/L - R188_TAU) / (1 - R188_TAU), 0, 1); 2 = max over components of clip(theta/L);
    3 = mean over components of clip(theta/L). R188_TAU (float, default 0.0). Read only when R188_RED is on.
  R188_GAIN (int, default 0), R188_RHO (float, default 0.0): H3. On, every assisted attempt's per-component gain is
    multiplied by max(0, 1 - R188_RHO x clip(theta/L, 0, 1)) and the 0.5 halving is removed in both branches (as
    R188_RED does). Used with R188_RED 0.
  Both registered in constants.yaml (structural / judgement, unsourced).

BASE AND READOUTS: release_base.REL + HARNESS (now with R56_POT .11248), imported, never retyped. One new clone lab at
the build commit. Readouts as (KA full battery N 400; SRC = B6SRC N 400; SA1 = row 267's carry readout N 1000,
which gives SA_C 6 and SA_C 0 (SA1rel); P4 = row188_redundancy_load.p4_readout N 1500; TGT = the 33 targets N 1500),
plus DOSE = Readout.ka(400, specs {"B6DOSE": ...}, name ka-b6dose-n400) and KB6 = Readout.ka(400, specs {"B6": B6 as
the battery runs it}, name ka-b6-n400).
  New cells (15): KB6, SRC, DOSE, SA1, P4 on seeds 0-9; the full KA battery and TGT on seed 0.
  GUARDS FOR NEW CELLS: B1, B2, B3, B7, B8 and P13 run no assisted attempt. For each new cell, the full battery's seed-0
    per-design summaries of B1, B2SRC_M, B2SRC_S, B7, B8 must equal rel_0's to 1e-12 and its TGT seed-0 digest must
    equal rel_0's; then its guard values for seeds 0-9 (0-3 for P13) are rel_0's (showed identity on all ten
    seeds in nine cells). A cell failing either check gets the full battery (and TGT seeds 1-3) run on every seed,
    and its own values are used.
  KB6 CONSISTENCY: a new cell's KB6 seed-0 B6 contrasts equal its full battery's seed-0 B6 contrasts (to 1e-9).
  Reused cells (rel_0, rel_1, M0, A4, A8, A16, B05, B1, B2, and the plant PLB): kept records
    (diag/out/row188-redundancy/records/, clone) for KA, SRC, SA1, P4 and TGT; DOSE run new on seeds 0-9 on
    the new clone (PLB and M0 too, for the floor). Their B6 values come from the full battery records.
  Floor-only specs: off (R188_RED 0, R188_KNOWN 2, R188_TAU .3, R188_GAIN 0, R188_RHO 1.0); G0 (R188_GAIN 1, RHO 0);
    T00_2 (R188_RED 2, R188_KNOWN 1, TAU 0, RED_C 2).

DETECTION FLOOR (nothing is read unless all pass: "ROW 55/188 RIVALS: FLOOR FAIL: NOT READ (<which>)"; fixed only by a
dated amendment committed before results are read):
  N0  IDENTICAL WHEN OFF: "off" seed 0 equals rel_0 by digest on KA, SRC, DOSE, SA1, P4 and TGT.
  NR  REUSE HOLDS: on the new clone, seed 0 of each reused cell (rel_0, rel_1, M0, A8, B2) on KA, SRC, SA1 and P4 equals
      kept record by digest (shows the build leaves cells unchanged, so its seeds 1-9 can be reused).
  N3  STRUCTURE: on seed 0, by digest: KA of X1 = B1, X2 = B2, MN1 = B1, MN2 = B2 (max and mean equal the sum on a
      short item); KA and P4 of T00_2 = B2 (TAU 0 is the sum); KA, SRC and P4 of G0 = M0 (RHO 0 is no cost).
  N2  EVERY NEW CELL TAKES: P4 seed-0 digest differs from M0's for each new cell; KB6 seed-0 digest differs from M0's
      for each THR and GAIN cell.
  FP  THE SCORING FINDS A PLANTED WINNER: rival_score.selftest passes; and on the real targets (POOLED reading, main
      set below), a planted family (rival_score.plant_family: published values plus rel_0's per-seed noise) added to
      the real families has the top posterior, a posterior >= .5 and P(top) >= .8.
  FPD THE DOSE READOUT SEES A PLANTED COST: PLB against M0 on DOSE, paired: the top third's g (worked - problem) at
      immediate changes "-" at 3 SE and by at least 2 x M0's seed SE of that g (clone_lab.plant_visible).
  RES rel_0's 3 x seed SE of g at most [sealed] for B6_novice, B6SRC_novice and B6DOSE_novice; P4_expert's seed SE at most [sealed].

THE SCORE (diag/rival_score.py, as committed with this docstring): families as listed (H0-HALF, H0-L1, H0-NOCOST,
H0-M1A, H0-M1B, H2-THR, H2-MAX, H2-MEAN, H3-GAIN), equal priors (1/9), a family's evidence the mean of its cells'
likelihoods, paired bootstrap over seeds (2000 replicates, rng seed 0).
  MAIN TARGET SET (the brief's list; the verdict is read on it, under POOLED):
    B6_novice, B6_reversal (the battery's 7-day design): Target(PUBLISHED g, sqrt(spread^2 + widening^2)) =
      (.789, sqrt(.42^2 + .50^2)) and (-1.726, sqrt(.594^2 + .75^2)), known_answers.PUBLISHED.
    B6SRC_novice, B6SRC_reversal (M3, same session): the same Targets (one published estimate scored on two designs:
      counted twice, disclosed; S1 and S2 remove one each).
    P4_novice, P4_expert: by reading.
    B1, B2, B3: known_answers.PUBLISHED as the battery scores them (B2 and B3 on the battery's design as it stands).
    B7, B8: sign-only guards with no published size: identical in every cell (asserted); Target(rel_0's mean, 1.0),
      a term that cancels.
    P13: band [.05, .35] as +-2 sigma. SA1: SA1rel (SA_C 0, the release base) against Target(.46, .24).
  SENSITIVITIES (reported, not the verdict): S1 drop B6SRC; S2 drop B6 (7-day); S3 B6DOSE in place of B6SRC; S4 SA1 at
    SA_C 6 in place of SA_C 0; S5 drop P4 (what the worked-example designs alone say); S6 drop B6, B6SRC (what P4 and
    SA1 alone say). Each under POOLED; the main set also under AGE and MEASURED.

THE VERDICTS (strings fixed here; p = point posterior, [lo, hi] = bootstrap 2.5-97.5%, q = P(top)):
  "ROW 55/188 RIVALS (POOLED): PROPOSED DEFAULT <family> (p <p> [<lo>, <hi>], P(top) <q>; <CLEAR | LEADING, NOT
    CLEAR>; <ADEQUATE | INADEQUATE AT <targets with |z| > 2 at its best cell>>); RUNNER-UP <family> (p ...); DRIVEN BY
    <the three targets with the largest |log L difference| between the two families' best cells, signed: + favours
    the default>; RIVALS: <every other family: p [lo, hi]>".
  "H1 (P4_NOVICE BAND): SOURCE: Tetzlaff 2025's low-prior learners are relative groups (median split or group
    membership); measured-split novices about +.41 (derived), primary-school novices -.29 [-.84, .27]; keeps the
    pooled band. UNDER AGE: top <family> (p ...); UNDER MEASURED: top <family> (p ...); THE PROPOSAL <HOLDS | CHANGES>
    ACROSS READINGS".
  "M3 DOSE (KALYUGA'S ONE-SESSION DOSE, SAME-SESSION CHECK): rel_0 <B6DOSE MET | NOT MET: parts>; ... per family's
    best cell ...; novices' 3-SE resolution <x>; <SCORABLE | NOT SCORABLE> (scorable if 3 x SE of B6DOSE_novice <= .15
    and some cell's B6DOSE_novice is '+' at 2 SE)".
  ADOPTION is not part of this run. What is proposed is the default family and, within it, its best cell reported as
  a setting to screen, not adopted.
CAVEAT on every string: development evidence on spent seeds 0-9 (targets 0-3); every grid (RED_C, TAU, RHO) and every
new weighting is judgement, not fitted or sourced; B6's sizes are adult apprentices tested in the same session
(Kalyuga et al. 2001), read here at ages 8-11; B6 and B6SRC are scored against one published estimate (counted twice);
the MEASURED reading is derived from Table 3, not printed; B6's problem arm shows the answer after every failure at the
component level but not in item memory, and lets a failure end the session (Kalyuga's did neither); P4's bands are
patterns.BANDS as they stand.

PRIORS (written before any run). H2-THR: the threshold spares P4's novices (their frac mostly under .25-.40) while
charging its experts; at RED_C 2-4 P4_expert reaches its band with P4_novice in band; but it also spares B6's top third
(median frac .30), so B6's reversal on the 7-day design weakens: THR's best cell is TAU .25 at RED_C 4. H2-MAX and
H2-MEAN: no help (the experts' and novices' known amounts keep the sum's ratio, about 2.2 in the probe): P4 split as
for H0-M1B. H3-GAIN: per component and multiplicative, so P4_novice is charged by its own components' small frac (gain
x ~.8 at RHO 1) and stays in band, as found; B6 7-day reversal from the top third; likely the leading family
with H2-THR. Default proposed: H2-THR or H3-GAIN, LEADING, NOT CLEAR, INADEQUATE AT B6 reversal (the published
reversal -1.73 is far beyond any cell). The M3 dose: one session of 24 attempts a skill gives novices a larger
same-session effect than B6SRC (+.06), still well under +.79; SCORABLE on resolution.

BASE-ONLY PROBE (run before this was written; no switch, nothing of the rivals run): REL + C2, seed 0, N 1500, P4's
unit at day 270 (components 3 and 4), by P4's own pre-probe terciles: bottom third frac comp 3 median .189 (q10 .111,
q90 .320), comp 4 .229 (.131, .395), sum .421, max .247; top third comp 3 .397 (.253, .634), comp 4 .547 (.332, .732),
sum .937, max .550; capacity medians 2.92 and 3.90; the automation threshold .75 (scratch script, not kept).

PLACEMENT (s11; this container: 4 cores, 15 GB; per-unit times from kept
records under its load: KA 70 s, SRC 24 s, SA1 36 s, P4 86 s, TGT 200 s; KB6 and DOSE estimated 20-30 s):
  15 new cells x (KB6, SRC, DOSE, SA1, P4) x 10 seeds = 750 jobs, about 6.5 core-hours; seed-0 KA and TGT for 15
  cells, about 1.1; DOSE for 10 reused specs x 10 seeds, about 0.7; floor seed-0 jobs, about 0.6. About 9 core-hours:
  R188R_WORKERS (default 4) at nice 15, about 2.5 hours wall, peak about 4 GB (4 workers x 1 GB, under the cgroup's
  limit). Launched detached with a tracked watcher restarted at its 2-hour limit until done; resumable (clone_lab
  keeps every record).

AMENDMENT 1 (23 Nov 2026, after the jobs started and before any result was read; no result has been computed): the
prior-study search had missed the programme's own on-age ladder record for P4_novice
(reviews/2026-11-10-ladder-search.yaml, key P4_novice, verdict ON-AGE-REPLICATION, blind, from the PDFs David supplied):
Leahy & Sweller 2005, J Exp Psychol Appl 11(4), 266-276, doi:10.1037/1076-898X.11.4.266, Grade 4 and Grade 5 pupils in
Sydney, Phase 1 (novices), study minus imagination, pooled g .724 (SE .268) [.20, 1.25]; not a Tetzlaff included study.
The same record shows the primary stratum's identifiable members are null or positive (Leslie et al. 2012 factual
outcomes [sealed] and [sealed]; Kalyuga et al. 2013 immediate [sealed]). So the on-age evidence on P4_novice is split, not low.
A fourth reading is added, as a sensitivity on the main set only (the verdict stays on POOLED):
  ONAGE-REP  P4_novice Target([sealed], [sealed]) (Leahy & Sweller 2005, the record's pooled value); P4_expert as AGE
             (Tetzlaff Table 1 primary, -.26 [-.71, .20]), since no on-age replication for experts is recorded.
The H1 string gains "; UNDER ONAGE-REP: top <family> (p ...)" before "THE PROPOSAL", and HOLDS requires the same top
family under AGE, MEASURED and ONAGE-REP. Nothing else changes.

Reads no corpus and nothing unpublished. Scratch: R188R_SCRATCH (the lab; deleted after the report). Workers:
R188R_WORKERS (default 4). Kept: diag/out/row188-rivals/ (result.json, floor.json, records of the new readouts).

    R188R_SCRATCH=<dir> python3 diag/row188_rivals.py run       # resumable
    R188R_SCRATCH=<dir> python3 diag/row188_rivals.py report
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
sys.path.insert(0, str(HERE))
from release_base import REL, HARNESS  # noqa: E402
import rival_score as RS  # noqa: E402
import row188_redundancy_load as R188  # noqa: E402

OUT = HERE / "out" / "row188-rivals"
OLD = HERE / "out" / "row188-redundancy" / "records"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
WMREL = layout.MODEL_REL
SEEDS = tuple(range(10))
TSEEDS = (0, 1, 2, 3)
REUSED = dict(R188.CELLS)  # rel_0, rel_1, M0, A4, A8, A16, B05, B1, B2
NEW = {}
for _tau, _tg in ((0.25, "T25"), (0.40, "T40")):
    for _c in (1.0, 2.0, 4.0):
        NEW[f"{_tg}_{int(_c)}"] = {"R188_RED": 2, "R188_KNOWN": 1, "R188_TAU": _tau, "R188_RED_C": _c}
for _c in (1.0, 2.0, 4.0):
    NEW[f"X{int(_c)}"] = {"R188_RED": 2, "R188_KNOWN": 2, "R188_RED_C": _c}
for _c in (1.0, 2.0, 4.0):
    NEW[f"MN{int(_c)}"] = {"R188_RED": 2, "R188_KNOWN": 3, "R188_RED_C": _c}
for _rho, _nm in ((0.5, "G05"), (0.75, "G075"), (1.0, "G1")):
    NEW[_nm] = {"R188_GAIN": 1, "R188_RHO": _rho}
FLOOR = {"off": {"R188_RED": 0, "R188_KNOWN": 2, "R188_TAU": 0.3, "R188_GAIN": 0, "R188_RHO": 1.0},
         "G0": {"R188_GAIN": 1, "R188_RHO": 0.0},
         "T00_2": {"R188_RED": 2, "R188_KNOWN": 1, "R188_TAU": 0.0, "R188_RED_C": 2.0},
         "PLB": dict(R188.FLOOR_SPECS["PLB"])}
FAMILIES = {"H0-HALF": ["rel_0"], "H0-L1": ["rel_1"], "H0-NOCOST": ["M0"], "H0-M1A": ["A4", "A8", "A16"],
            "H0-M1B": ["B05", "B1", "B2"], "H2-THR": ["T25_1", "T25_2", "T25_4", "T40_1", "T40_2", "T40_4"],
            "H2-MAX": ["X1", "X2", "X4"], "H2-MEAN": ["MN1", "MN2", "MN4"], "H3-GAIN": ["G05", "G075", "G1"]}
assert sorted(c for v in FAMILIES.values() for c in v) == sorted(list(REUSED) + list(NEW))
NR_CELLS = ("rel_0", "rel_1", "M0", "A8", "B2")
GUARD_DESIGNS = ("B1", "B2SRC_M", "B2SRC_S", "B7", "B8")
READINGS = {"POOLED": {"P4_novice": RS.band_target(_SB.lit("model/diag/row188_rivals.py@253-1"), _SB.lit("model/diag/row188_rivals.py@253-2"), "patterns.BANDS P4_novice, +-2 sigma"),
                       "P4_expert": RS.band_target(_SB.lit("model/diag/row188_rivals.py@254-12"), _SB.lit("model/diag/row188_rivals.py@254-13"), "patterns.BANDS P4_expert, +-2 sigma")},
            "AGE": {"P4_novice": RS.ci_target(_SB.lit("model/diag/row188_rivals.py@255-14"), _SB.lit("model/diag/row188_rivals.py@255-15"), _SB.lit("model/diag/row188_rivals.py@255-3"), "Tetzlaff 2025 Table 1, Primary, novices"),
                    "P4_expert": RS.ci_target(_SB.lit("model/diag/row188_rivals.py@256-16"), _SB.lit("model/diag/row188_rivals.py@256-17"), _SB.lit("model/diag/row188_rivals.py@256-4"), "Tetzlaff 2025 Table 1, Primary, experts")},
            "MEASURED": {"P4_novice": RS.Target(_SB.lit("model/diag/row188_rivals.py@257-18") + _SB.lit("model/diag/row188_rivals.py@257-19"), _SB.lit("model/diag/row188_rivals.py@257-5"), _SB.lit("model/diag/row188_rivals.py@257-6")),
                         "P4_expert": RS.Target(_SB.lit("model/diag/row188_rivals.py@258-23") + _SB.lit("model/diag/row188_rivals.py@258-20"), _SB.lit("model/diag/row188_rivals.py@258-7"), _SB.lit("model/diag/row188_rivals.py@258-8"))},
            "ONAGE-REP": {"P4_novice": RS.Target(_SB.lit("model/diag/row188_rivals.py@259-9"), _SB.lit("model/diag/row188_rivals.py@259-10"), "Leahy & Sweller 2005 Phase 1, pooled (amendment 1)"),
                          "P4_expert": RS.ci_target(_SB.lit("model/diag/row188_rivals.py@260-21"), _SB.lit("model/diag/row188_rivals.py@260-22"), _SB.lit("model/diag/row188_rivals.py@260-11"), "Tetzlaff 2025 Table 1, Primary, experts")}}
RES_B6, RES_P4 = 0.15, 0.03
CAVEAT = ("development evidence on spent seeds 0-9 (targets 0-3); every grid (RED_C, TAU, RHO) and every new weighting "
          "is judgement, not fitted or sourced; B6's sizes are adult apprentices tested in the same session (Kalyuga et "
          "al. 2001), read here at ages 8-11; B6 and B6SRC are scored against one published estimate (counted twice); "
          "the MEASURED reading is derived from Table 3, not printed; B6's problem arm shows the answer after every "
          "failure at the component level but not in item memory, and lets a failure end the session (Kalyuga's did "
          "neither); P4's bands are patterns.BANDS as they stand")
MAIN = ("B6_novice", "B6_reversal", "B6SRC_novice", "B6SRC_reversal", "P4_novice", "P4_expert", "B1", "B2", "B3",
        "B7", "B8", "P13", "SA1")
SENS = {"S1_drop_B6SRC": [t for t in MAIN if not t.startswith("B6SRC")],
        "S2_drop_B6_7day": [t for t in MAIN if t not in ("B6_novice", "B6_reversal")],
        "S3_DOSE_for_B6SRC": [t.replace("B6SRC", "B6DOSE") for t in MAIN],
        "S4_SA1_at_SA_C_6": [("SA1_6" if t == "SA1" else t) for t in MAIN],
        "S5_drop_P4": [t for t in MAIN if not t.startswith("P4")],
        "S6_drop_B6_B6SRC": [t for t in MAIN if not t.startswith("B6")]}


def _CL():
    return R188._lab_mod()


def _KA():
    return R188._ka()


def dose_spec():
    KA = _KA()
    w, p = [KA.L0], [KA.L0]
    for i in range(12):
        w += [KA._ph(f"Example {i}", "worked_example", [0], 1, assist_share=1.0),
              KA._ph(f"Problem {i}w", "problem_solving", [0], 1)]
        p += [KA._ph(f"Problem {i}a", "problem_solving", [0], 1), KA._ph(f"Problem {i}b", "problem_solving", [0], 1)]
    return KA._spec("B6DOSE-worked-examples-kalyuga-dose", [KA._arm("problem_solving", p, ref=True),
                                                           KA._arm("worked", w)], 0, [7])


def readouts():
    CL, KA = _CL(), _KA()
    r = R188.readouts()
    r["DOSE"] = CL.Readout.ka(400, specs={"B6DOSE": dose_spec()}, name="ka-b6dose-n400")
    r["KB6"] = CL.Readout.ka(400, specs={"B6": KA.SPECS["B6"]}, name="ka-b6-n400")
    return r


def labs():
    CL = _CL()
    scr = os.environ.get("R188R_SCRATCH")
    assert scr, "set R188R_SCRATCH"
    extra = [f"{WMREL}/diag/row188_redundancy_load.py", f"{WMREL}/diag/row267_session_carry.py",
             f"{WMREL}/diag/row245_split_attention.py", f"{WMREL}/diag/row266_fact_growth.py", f"{WMREL}/release_base.py"]
    lab = CL.Lab(Path(scr) / "lab", keep=OUT / "records")
    if not lab.meta_path.exists():
        lab.freeze(extra_files=extra)
        lab.apply_patch(R188.PATCH245, label="row 245: SA_C, SA_RIV_C, PRESENTATION_SPLIT_EXT (default off)")
    for nm, st in list(REUSED.items()) + list(NEW.items()) + list(FLOOR.items()):
        lab.add_spec(nm, {"set": {**REL, **st}, "harness": dict(HARNESS)})
        lab.add_spec("T" + nm, {"set": {**REL, **st}})
    return lab


def _sn(kind, name):
    return ("T" + name) if kind in ("TGT", "P4") else name


def J(lab, kind, name, seeds):
    pp = [lab.dir / "edit" / WMREL / "diag"] if kind in ("SA1", "P4") else []
    return [lab.job(readouts()[kind], "edit", _sn(kind, name), s, pythonpath=pp) for s in seeds]


def recs(lab, kind, name, seeds):
    x = lab.load(readouts()[kind], "edit", _sn(kind, name), seeds, strict=True)
    assert [y["seed"] for y in x] == list(seeds), f"missing {kind} {name}: {[y['seed'] for y in x]}"
    return x


def old(kind, name, seeds):
    x = _CL().load_kept(OLD, R188.readouts()[kind], "edit", _sn(kind, name), seeds)
    assert [y["seed"] for y in x] == list(seeds), f"missing kept {kind} {name}"
    return x


def _workers():
    return min(4, int(os.environ.get("R188R_WORKERS", "4")))


def run():
    lab = labs()
    jobs = []
    for nm in NEW:  # the rivals first
        for kind in ("KB6", "SRC", "DOSE", "SA1", "P4"):
            jobs += J(lab, kind, nm, SEEDS)
        jobs += J(lab, "KA", nm, (0,)) + J(lab, "TGT", nm, (0,))
    for nm in list(REUSED) + ["PLB"]:
        jobs += J(lab, "DOSE", nm, SEEDS)
    for nm in NR_CELLS:
        for kind in ("KA", "SRC", "SA1", "P4"):
            jobs += J(lab, kind, nm, (0,))
    for kind in ("KA", "SRC", "DOSE", "SA1", "P4", "TGT"):
        jobs += J(lab, kind, "off", (0,))
    jobs += J(lab, "KA", "G0", (0,)) + J(lab, "SRC", "G0", (0,)) + J(lab, "P4", "G0", (0,))
    jobs += J(lab, "KA", "T00_2", (0,)) + J(lab, "P4", "T00_2", (0,))
    jobs += J(lab, "KB6", "M0", (0,)) + J(lab, "TGT", "rel_0", (0,)) + J(lab, "KA", "B1", (0,))
    r = lab.run(jobs, workers=_workers(), nice=15)
    print(r, flush=True)
    assert not r["failed"], r["failed"]
    more = []
    for nm in NEW:
        if not guards_equal(lab, nm):
            more += J(lab, "KA", nm, SEEDS) + J(lab, "TGT", nm, TSEEDS)
    if more:
        r = lab.run(more, workers=_workers(), nice=15)
        assert not r["failed"], r["failed"]
    return report()


# ------------------------------------------------------------------------------------------------ values
def guards_equal(lab, nm):
    """The registered guard rule: seed-0 B1, B2SRC, B7, B8 summaries equal rel_0's to 1e-12 and the TGT digest equal."""
    a, b = recs(lab, "KA", nm, (0,))[0], old("KA", "rel_0", (0,))[0]
    same = R188._r55()._max_diff(a["stats"]["summary"], b["stats"]["summary"], GUARD_DESIGNS) <= 1e-12
    return same and recs(lab, "TGT", nm, (0,))[0]["digest"] == old("TGT", "rel_0", (0,))[0]["digest"]


def _g(rs, c):
    return [x["g"] for x in R188._r55().per_seed_contrast(rs, *c)]


def _B6(design, key, grp):
    return (design, "worked", "problem_solving", key, grp)


def values_of(lab, nm):
    """Per-seed values of every scored readout for one cell (seeds 0-9; P13 seeds 0-3)."""
    S, R55 = R188._r267s(), R188._r55()
    reused = nm in REUSED
    v = {}
    if reused:
        ka = b6 = old("KA", nm, SEEDS)
    else:
        b6 = recs(lab, "KB6", nm, SEEDS)
        ka = old("KA", "rel_0", SEEDS) if guards_equal(lab, nm) else recs(lab, "KA", nm, SEEDS)
    v["B6_novice"], v["B6_reversal"] = _g(b6, _B6("B6", "delayed_7", "t1")), _g(b6, _B6("B6", "delayed_7", "t3-t1"))
    v["B6_t3"] = _g(b6, _B6("B6", "delayed_7", "t3"))
    for c in ("B1", "B2", "B3", "B7", "B8"):
        v[c] = _g(ka, R55.KA_READ[c][1:])
    src = old("SRC", nm, SEEDS) if reused else recs(lab, "SRC", nm, SEEDS)
    v["B6SRC_novice"], v["B6SRC_reversal"] = (_g(src, _B6("B6SRC", "immediate", "t1")),
                                              _g(src, _B6("B6SRC", "immediate", "t3-t1")))
    v["B6SRC_t3"] = _g(src, _B6("B6SRC", "immediate", "t3"))
    dose = recs(lab, "DOSE", nm, SEEDS)
    for k, grp in (("novice", "t1"), ("reversal", "t3-t1"), ("t3", "t3")):
        v[f"B6DOSE_{k}"] = _g(dose, _B6("B6DOSE", "immediate", grp))
        v[f"B6DOSE_{k}_d7"] = _g(dose, _B6("B6DOSE", "delayed_7", grp))
    sa = S.sa_rows(old("SA1", nm, SEEDS) if reused else recs(lab, "SA1", nm, SEEDS))
    v["SA1"], v["SA1_6"] = [r["SA1rel"]["g"] for r in sa], [r["SA1"]["g"] for r in sa]
    p4 = old("P4", nm, SEEDS) if reused else recs(lab, "P4", nm, SEEDS)
    v["P4_novice"], v["P4_expert"] = [r["stats"]["P4_novice"] for r in p4], [r["stats"]["P4_expert"] for r in p4]
    if reused:
        same = old("TGT", nm, (0,))[0]["digest"] == old("TGT", "rel_0", (0,))[0]["digest"]
        tg = old("TGT", "rel_0" if same else nm, TSEEDS)
    else:
        tg = old("TGT", "rel_0", TSEEDS) if guards_equal(lab, nm) else recs(lab, "TGT", nm, TSEEDS)
    v["P13"] = S.p13_rows(tg)
    return v


def targets(reading, b7b8):
    KA = _KA()
    T = {}
    for c in ("B6_novice", "B6_reversal"):
        g0, sp, wd = KA.PUBLISHED[c][:3]
        tg = RS.Target(g0, math.sqrt(sp ** 2 + wd ** 2), f"known_answers.PUBLISHED {c}")
        T[c] = T[c.replace("B6", "B6SRC")] = T[c.replace("B6", "B6DOSE")] = tg
    for c in ("B1", "B2", "B3"):
        g0, sp, wd = KA.PUBLISHED[c][:3]
        T[c] = RS.Target(g0, math.sqrt(sp ** 2 + wd ** 2), f"known_answers.PUBLISHED {c}")
    for c in ("B7", "B8"):
        T[c] = RS.Target(b7b8[c], 1.0, "sign-only guard, identical in every cell (asserted): cancels")
    T.update(READINGS[reading])
    T["P13"] = RS.band_target(0.05, 0.35, "P13 band [.05, .35], +-2 sigma")
    T["SA1"] = T["SA1_6"] = RS.Target(0.46, 0.24, "Mwangi & Sweller 1998 pooled g .46, SE .24")
    return T


# ------------------------------------------------------------------------------------------------ floor
def _d(lab, kind, nm):
    return recs(lab, kind, nm, (0,))[0]["digest"]


def floor(lab, V):
    CL = _CL()
    res, ok = {}, {}
    n0 = {k: _d(lab, k, "off") == _d(lab, k, "rel_0") for k in ("KA", "SRC", "DOSE", "SA1", "P4", "TGT")}
    res["N0"], ok["N0"] = n0, all(n0.values())
    nr = {f"{nm}:{k}": _d(lab, k, nm) == old(k, nm, (0,))[0]["digest"] for nm in NR_CELLS
          for k in ("KA", "SRC", "SA1", "P4")}
    res["NR"], ok["NR"] = nr, all(nr.values())
    n3 = {"KA X1=B1": _d(lab, "KA", "X1") == _d(lab, "KA", "B1"), "KA X2=B2": _d(lab, "KA", "X2") == _d(lab, "KA", "B2"),
          "KA MN1=B1": _d(lab, "KA", "MN1") == _d(lab, "KA", "B1"),
          "KA MN2=B2": _d(lab, "KA", "MN2") == _d(lab, "KA", "B2"),
          "KA T00_2=B2": _d(lab, "KA", "T00_2") == _d(lab, "KA", "B2"),
          "P4 T00_2=B2": _d(lab, "P4", "T00_2") == _d(lab, "P4", "B2"),
          **{f"{k} G0=M0": _d(lab, k, "G0") == _d(lab, k, "M0") for k in ("KA", "SRC", "P4")}}
    res["N3"], ok["N3"] = n3, all(n3.values())
    n2 = {nm: {"P4": _d(lab, "P4", nm) != _d(lab, "P4", "M0")} for nm in NEW}
    for nm in NEW:
        if nm.startswith(("T", "G")):
            n2[nm]["KB6"] = _d(lab, "KB6", nm) != _d(lab, "KB6", "M0")
    res["N2"], ok["N2"] = n2, all(all(x.values()) for x in n2.values())
    kb = {}
    for nm in NEW:
        a, b = recs(lab, "KB6", nm, (0,)), recs(lab, "KA", nm, (0,))
        kb[nm] = all(abs(x - y) <= 1e-9 for c in ("t1", "t3-t1")
                     for x, y in zip(_g(a, _B6("B6", "delayed_7", c)), _g(b, _B6("B6", "delayed_7", c))))
    res["KB6_consistency"], ok["KB6_consistency"] = kb, all(kb.values())
    st = RS.selftest()
    T = targets("POOLED", {c: sum(V["rel_0"][c]) / 10 for c in ("B7", "B8")})
    T = {t: T[t] for t in MAIN}
    vals = {c: {t: V[c][t] for t in MAIN} for c in V}
    vals.update(RS.plant_family(vals, T, "rel_0"))
    r = RS.score(dict(FAMILIES, PLANT=["PLANT"]), vals, T, n_boot=500, seed=0)
    fp = {"selftest": st, "plant_top": r["top"], "plant_posterior": r["families"]["PLANT"]["posterior"],
          "plant_p_top": r["families"]["PLANT"]["p_top"]}
    fp["pass"] = (st["pass"] and r["top"] == "PLANT" and fp["plant_posterior"] >= .5 and fp["plant_p_top"] >= .8)
    res["FP"], ok["FP"] = fp, fp["pass"]
    dl = recs(lab, "DOSE", "PLB", SEEDS)
    m0 = recs(lab, "DOSE", "M0", SEEDS)
    a, b = _g(m0, _B6("B6DOSE", "immediate", "t3")), _g(dl, _B6("B6DOSE", "immediate", "t3"))
    ch = CL.paired_sign([y - x for x, y in zip(a, b)], k=3)
    se0 = CL.paired_sign(a)["se"]
    res["FPD"] = {"change": ch, "M0_seed_se": se0}
    ok["FPD"] = ch["sign"] == "-" and CL.plant_visible(ch["mean"], se0)
    rs = {k: 3 * CL.paired_sign(V["rel_0"][k])["se"] for k in ("B6_novice", "B6SRC_novice", "B6DOSE_novice")}
    rs["P4_expert_se"] = CL.paired_sign(V["rel_0"]["P4_expert"])["se"]
    res["RES"] = rs
    ok["RES"] = all(rs[k] <= RES_B6 for k in ("B6_novice", "B6SRC_novice", "B6DOSE_novice")) and \
        rs["P4_expert_se"] <= RES_P4
    res["ok"] = ok
    res["verdict"] = "FLOOR PASS" if all(ok.values()) else \
        "ROW 55/188 RIVALS: FLOOR FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    return res


# ------------------------------------------------------------------------------------------------ the read
def _p(x):
    return f"{x:.2f}"


def _fam_txt(r, f):
    q = r["families"][f]
    return f"{f} (p {_p(q['posterior'])} [{_p(q['boot_2.5'])}, {_p(q['boot_97.5'])}], P(top) {_p(q['p_top'])})"


def scored(V, tset, reading, b7b8, n_boot=2000):
    T = targets(reading, b7b8)
    T = {t: T[t] for t in tset}
    vals = {c: {t: V[c][t] for t in tset} for c in V}
    return RS.score(FAMILIES, vals, T, n_boot=n_boot, seed=0)


def verdict_main(r):
    f1, f2 = r["top"], r["runner_up"]
    q = r["families"][f1]
    adequacy = "ADEQUATE" if r["adequate"] else "INADEQUATE AT " + ", ".join(q["best_cell_misses"])
    drv = sorted(r["drivers_top_vs_runner_up"].items(), key=lambda kv: -abs(kv[1]))[:3]
    return (f"ROW 55/188 RIVALS (POOLED): PROPOSED DEFAULT {f1} (p {_p(q['posterior'])} [{_p(q['boot_2.5'])}, "
            f"{_p(q['boot_97.5'])}], P(top) {_p(q['p_top'])}; {'CLEAR' if r['clear'] else 'LEADING, NOT CLEAR'}; "
            f"{adequacy}); RUNNER-UP {_fam_txt(r, f2)}; DRIVEN BY "
            + ", ".join(f"{t} {v:+.2f}" for t, v in drv) + "; RIVALS: "
            + "; ".join(_fam_txt(r, f) for f in r["order"] if f not in (f1, f2)))


def read(lab, V, b7b8):
    out = {"scores": {}, "sensitivities": {}}
    for rd in READINGS:
        out["scores"][rd] = scored(V, MAIN, rd, b7b8)
    for s, ts in SENS.items():
        out["sensitivities"][s] = scored(V, ts, "POOLED", b7b8, n_boot=500)
    main = out["scores"]["POOLED"]
    out["verdict"] = verdict_main(main)
    age, mea, rep = out["scores"]["AGE"], out["scores"]["MEASURED"], out["scores"]["ONAGE-REP"]
    holds = age["top"] == main["top"] and mea["top"] == main["top"] and rep["top"] == main["top"]
    out["verdict_h1"] = ("H1 (P4_NOVICE BAND): SOURCE: Tetzlaff 2025's low-prior learners are relative groups (median "
                         "split or group membership); measured-split novices about +.41 (derived), primary-school "
                         "novices -.29 [-.84, .27]; keeps the pooled band. UNDER AGE: top "
                         f"{_fam_txt(age, age['top'])}; UNDER MEASURED: top {_fam_txt(mea, mea['top'])}; UNDER "
                         f"ONAGE-REP: top {_fam_txt(rep, rep['top'])}; THE PROPOSAL "
                         f"{'HOLDS' if holds else 'CHANGES'} ACROSS READINGS")
    CL, KA = _CL(), _KA()
    parts = []
    for f, cells in FAMILIES.items():
        c = main["families"][f]["best_cell"]
        kr = [{"summary": x["stats"]["summary"]} for x in recs(lab, "DOSE", c, SEEDS)]
        cv = {cc[0]: KA.contrast(kr, cc) for cc in [x[:7] + (None,) for x in
                                                   [("B6DOSE_novice", "B6DOSE", "worked", "problem_solving",
                                                     "immediate", "t1", "+"),
                                                    ("B6DOSE_reversal", "B6DOSE", "worked", "problem_solving",
                                                     "immediate", "t3-t1", "-")]]}
        met = all(v["verdict"] == "PASS" for v in cv.values())
        txt = "MET" if met else "NOT MET: " + ", ".join(f"{k} {v['verdict']}" for k, v in cv.items()
                                                       if v["verdict"] != "PASS")
        parts.append(f"{f} at {c} {txt} (novices g {sum(V[c]['B6DOSE_novice']) / 10:+.3f}, reversal g "
                     f"{sum(V[c]['B6DOSE_reversal']) / 10:+.3f})")
    res3 = 3 * CL.paired_sign(V["rel_0"]["B6DOSE_novice"])["se"]
    any_plus = any(CL.paired_sign(V[c]["B6DOSE_novice"], k=2)["sign"] == "+" for c in V)
    out["verdict_m3"] = ("M3 DOSE (KALYUGA'S ONE-SESSION DOSE, SAME-SESSION CHECK): " + "; ".join(parts)
                         + f"; novices' 3-SE resolution {res3:.3f}; "
                         + ("SCORABLE" if res3 <= RES_B6 and any_plus else "NOT SCORABLE"))
    out["caveat"] = CAVEAT
    return out


def table(V):
    CL = _CL()
    keys = ("B6_novice", "B6_reversal", "B6_t3", "B6SRC_novice", "B6SRC_reversal", "B6SRC_t3", "B6DOSE_novice",
            "B6DOSE_reversal", "B6DOSE_t3", "B6DOSE_novice_d7", "P4_novice", "P4_expert", "SA1", "SA1_6", "B1", "P13")
    return {c: {k: {"mean": CL.paired_sign(V[c][k])["mean"], "se": CL.paired_sign(V[c][k])["se"]} for k in keys}
            for c in V}


def report():
    lab = labs()
    V = {c: values_of(lab, c) for c in list(REUSED) + list(NEW)}
    for c in V:  # B7, B8 (and B1-B3, P13) identical in every cell, as registered
        for g in ("B1", "B2", "B3", "B7", "B8", "P13"):
            assert max(abs(x - y) for x, y in zip(V[c][g], V["rel_0"][g])) <= 1e-12, (c, g)
    b7b8 = {c: sum(V["rel_0"][c]) / 10 for c in ("B7", "B8")}
    f = floor(lab, V)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1, default=float) + "\n")
    print(f["verdict"], json.dumps(f["ok"]))
    res = {"design": "diag/row188_rivals.py docstring (read rule committed alone before the build and any run, "
                     "an earlier commit)",
           "label": "development evidence on spent seeds; a proposal under, nothing adopted",
           "commit": lab.meta["commit"], "release_base": {"REL": REL, "HARNESS": HARNESS}, "families": FAMILIES,
           "cells": {**REUSED, **NEW}, "floor_specs": FLOOR, "readings": {k: {t: vars(v) for t, v in d.items()}
                                                                       for k, d in READINGS.items()},
           "floor": f["verdict"]}
    if f["verdict"] == "FLOOR PASS":
        res.update(read(lab, V, b7b8))
        res["table"] = table(V)
        res["per_seed"] = V
        for k in ("verdict", "verdict_h1", "verdict_m3"):
            print(res[k])
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    return res


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]]()
