"""
Fix-queue rows 188 and 55 (22 Nov 2026): M1, a graded redundancy load on assisted attempts, built behind a
default-off switch and screened on the release base, with B6 read beside it on its source's design (M3). A SCREEN, NOT
A FIX: no default changes, nothing is adopted, RED_C is a grid, not a fit. DEVELOPMENT EVIDENCE ON SPENT SEEDS.
This docstring is the read rule. It is committed alone (with its two scratch variables under not_data in
data/data-sources.json) before the switch is built in world.py and before any run of this script. The design is
diag/WORKED-EXAMPLE-MECHANISM.md (M1 ranked first, M3 beside it; level 2 stays dropped; storage constants are not
part of this run).

BASE: the release base, imported from release_base.py (REL and HARNESS, never retyped). At this commit REL = G9 1,
G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, OCC_SD .32, FACT_FIX 1, FACT_FIX_GROWTH 1, QUIT_CURVE 2, FACT_FIX_SHOWN 1,
R56_POT .11248; HARNESS = evaluate.R58_DESIGN_FIX True. Every cell is REL plus its own keys, set from the world's build.
Note: row 55's release-base screen (diag/row55_release_base.py, 22 Nov) ran before R56_POT joined REL, so its
records are REL without R56_POT; the floor's N1 reproduces them on that older base, and every reading is on REL as it
stands now.

WHY. Row 55 (release base): with R55_WE level 1 (the 0.5 halving only on automated components) novices gain from worked
examples (B6_novice g +.186, P 1.00) but the top third gains as much (t3 +.135), so B6_reversal fails with sign "+"; on
the base (halving every assisted short attempt) B6 passes only because the halving harms the top third (EXPERTS
HARMED). Row 188: P4_expert reads [sealed] (seed SE [sealed]) against its band [[sealed], [sealed]]: the world has no expertise
reversal, because assistance only ever removes load. Kalyuga, Chandler, Tuovinen & Sweller 2001 (J Educ Psychol 93,
579-588, doi:10.1037/0022-0663.93.3.579; Tables 1-2, pp. 583, 586) and Kalyuga, Ayres, Chandler & Sweller 2003 (Educ
Psychol 38, 23-31, doi:10.1207/S15326985EP3801_4; pp. 24, 27) put the expert's cost in processing: worked steps the
learner's schemas already supply must be cross-referenced and integrated, which adds working-memory load, and it grows
with partial schemas before automation (read 22 Nov; diag/SOURCE-CHECKS.md). David: build M1, replacing level 1's
halving and applying to composites as well; read B6 on its source's design (M3).

CHECKED FIRST: DOES B6'S PROBLEM-SOLVING ARM SHOW THE ANSWER AFTER FAILURES, AS KALYUGA'S DID? (Kalyuga 2001 p. 581:
three attempts of up to 3 min, then the correct program shown.) Read from the code at this commit:
  - Component level: YES, after every failure, not after three. B6's "problem_solving" compiles to a retrieval attempt
    (evaluator/compile.py: kind "retrieval"), feedback type immediate_correct by default; world.attempt gives a failed
    short attempt FAIL_LEARN (.5) of a recalled success's gain ("feedback still teaches", world.py docstring v6a) and
    raises familiarity (FAM_G; "including being shown the answer"). The failure also earns spacing credit.
  - Item memory: NO. R18_FB is False on REL (world.py:394), so a failed attempt halves the item's stability (FAIL_FRAC)
    with no feedback floor (v7k's FB_S rule is off); under G9 the failure is a kind-0 event.
  - Structure: one attempt per slot, not three tries per problem, and a failed attempt can end the learner's session
    through the quit rule (QUIT_CURVE 2); Kalyuga's apprentices did not quit.
  So B6's problem arm is "failure followed by the answer" at the component level and "unaided failure" at the item level.
  This run does NOT change it: R18_FB is a world default (not ours to change) and the quit rule is the harness's. It is
  a caveat on both designs, named in every string.

THE SWITCH (built after this commit, in world.py, default off; byte-identical when off):
  R188_RED (int, default 0 = off), R188_RED_C (float, default 0.0). On an assisted attempt (assist True), the steps the
  learner already knows add load: red = R188_RED_C x known, where known = sum over the item's components of
  clip(theta / L, 0, 1) (a short item: its one component; a composite: each component of its hyperedge, whichever route
  the learner takes). The two-element relief for steps the learner does not know (max(0, un - 2)) is kept. Two forms of
  where the load enters, both pre-registered here:
    R188_RED 1 (form A, the note's form): red enters the load before capacity:
        overload = max(0, relieved_un + 0.3 n_auto + red - capacity).
      Spare working-memory capacity absorbs it.
    R188_RED 2 (form B): red is added after capacity:
        overload = max(0, relieved_un + 0.3 n_auto - capacity) + red.
      Not absorbed (Kalyuga 2003 p. 24: redundant information "is frequently difficult to ignore", and the load arises
      "even if a learner recognizes the instructional materials to be redundant").
  In both, overload is the one value p_of returns, so the load lowers the assisted attempt's success logit by
  GAMMA_R x red (offsetting part of the +0.5 support) and its gain by exp(-GAMMA_L x overload): the cost reaches 7 days
  only through gain and success, by construction (no storage constant is touched).
  With R188_RED on, the 0.5 halving is removed everywhere (the short branch's, in place of R55_WE's rule, and the
  composite branch's on automated components), so the expert cost is not counted twice. R55_WE stays 0 in every M1 cell
  (level 2 stays dropped). A worked example stays a retrieval (+0.5 support, effort bonus, spacing credit), as at level 1.
  No draw is added or moved.

WHY TWO FORMS: A BASE-ONLY PROBE, RUN BEFORE THIS WAS WRITTEN (no switch, nothing of M1 run). On REL + HARNESS, seed 0,
N 400, B6's own arms, every attempt on the two target components (wrapping world.elements; the script was a scratch
file, not kept): in the bottom prior third, frac = theta / L has median .175 (q10 .13, q90 .27), capacity median 2.5,
and the spare capacity on an assisted attempt, capacity - (max(0, un - 2) + 0.3 n_auto), median 1.04 (q10 .45, q90 1.9);
92% of their unassisted attempts are overloaded. In the top third, frac median .30 (q10 .17, q90 .62), capacity median
3.9, assisted spare capacity median 2.9 (q10 1.9, q90 4.1); 14% of unassisted attempts overloaded. Capacity rises with
the general level (b) and B6's skill is introduced on day 0, so the top third knows little more of it than the novices
and has three times the spare capacity. Prediction for form A, written here: whatever RED_C, the load overflows the
novices' spare capacity first (RED_C x .175 > 1.04 at RED_C about 6; the top third needs about 10), so form A harms
novices before experts on B6 and cannot produce the reversal by the expert route. Form B charges in proportion to frac
(top third about 1.7 times the novices), whatever the spare capacity. Form A is the decided form and is read as such;
form B is the one change of placement, pre-registered here rather than tried after a failure.

THE GRID (RED_C is unsourced: judgement, set from the probe's scale before any M1 run; no source gives a load per known
step). Form A: RED_C 4, 8, 16 (at 4 the load reaches the novices' tenth-percentile spare capacity, at 16 the top third's
median). Form B: RED_C .5, 1, 2 (at 2 a top-third assisted attempt at frac .30 carries .6 elements, gain x .70; a
novice's .35, x .81). Cells:
  rel_0  REL (the base: the 0.5 halving on every assisted short attempt)
  rel_1  REL + {R55_WE 1} (level 1, reported: halving only where automated)
  M0     REL + {R188_RED 1, R188_RED_C 0} (no halving anywhere, no load: the M1 reference every M1 cell is paired with)
  A4, A8, A16   REL + {R188_RED 1, R188_RED_C 4 / 8 / 16}
  B05, B1, B2   REL + {R188_RED 2, R188_RED_C .5 / 1 / 2}
Floor-only specs: off REL + {R188_RED 0, R188_RED_C 4}; PLB REL + {R188_RED 2, R188_RED_C 12} (the plant);
r55_0 REL - R56_POT (R56_POT 0, row 55's REL) and r55_1 the same + {R55_WE 1}. No cell is added after a result is read.

M3, B6 ON ITS SOURCE'S DESIGN (a STAGED KNOWN-ANSWER CHANGE, default off = the battery as it stands). Built in
diag/known_answers.py after this commit as SPEC_B6_SOURCE and CONTRASTS_B6_SOURCE under B6_SOURCE_DESIGN = False: when
False (the default, and in this run) SPECS and CONTRASTS are unchanged, so B6 as it stands is read and scored as before;
the source design is read beside it through its own readout (its spec passed in the readout's params). Whether it
replaces B6 is David's call (row 213 b): changing a known answer is a decision. The design, fixed here:
  "B6SRC": the B6 spec (POP, 2 skills, 20 items a skill, procedures, low interactivity, constructed response; lesson day
  0; sessions days 0, 1, 2, 3; checks end_day 3 and delayed 7), each arm four phases of one attempt per skill per day,
  so each day runs skill 1, skill 2, four times over (order "blocked" within each one-attempt phase; both arms the same
  order, so the arms differ only in assistance):
    problem_solving (reference): Problem a, Problem b, Problem c, Problem d, all "problem_solving".
    worked: Example a ("worked_example", assist share 1.0), Problem b, Example c, Problem d: examples alternating with
      problems, assist share .5 overall (Kalyuga 2001 pp. 581, 585: 12 examples each followed by a problem against 24
      problems; Barbieri et al. 2023 Table 1: 29 of 43 articles pair examples with problems).
  Each example is followed by a problem on the same skill after one attempt on the other skill; in Kalyuga the paired
  problem came at once (a caveat).
  Scored contrast (the source's timing, Kalyuga 2001 pp. 581-586): the same-session check, "immediate" (day 3, after
  that day's practice). B6SRC_novice = worked - problem_solving at immediate in the bottom prior tercile, expected "+";
  B6SRC_reversal = the top tercile's difference minus the bottom's, expected "-"; B6SRC passes only if both pass, by
  known_answers.contrast's rule (sign at 2 SE of seed means), z against PUBLISHED B6_novice and B6_reversal (the same
  sizes; their widenings .50 and .75 were set partly for the 7-day gap, so this z is conservative). The 7-day check on
  the source design (delayed_7) is reported as an EXTRAPOLATION (no source gives a delayed, on-age worked-example
  estimate; row 213 a), never scored.
  The current battery's B6 (all examples, 7 days) is read and reported as it stands, with its own verdict.

THE READOUTS (one clone lab, frozen at the build commit; HARNESS on every KA, B6SRC and SA1 job):
  KA     clone_lab Readout.ka(400) (the full battery as known_answers.SPECS stands; record name ka-n400), seeds 0-9,
         scored by clone_lab.ka_table. Read: B6_novice (g, P, verdict, z), B6_reversal (g, verdict, z), B6 verdict, and
         per seed the g of worked - problem in t1 and t3 at delayed_7 (row 55's per_seed_contrast); B1, B2, B3, B7, B8
         (guards). B4, B5, B9 reported only.
  B6SRC  Readout.ka(400, specs {"B6SRC": SPEC_B6_SOURCE}, name ka-b6src-n400), seeds 0-9: per seed g of worked -
         problem_solving in t1, t3 and t3-t1 at immediate (scored) and delayed_7 (reported), scored by
         known_answers.contrast and unc with CONTRASTS_B6_SOURCE.
  SA1    row 267's readout, imported unchanged (row267_session_carry:readout_carry, design SA1, lever none, plant none,
         N 1000, record name carry-SA1-none), seeds 0-9: g at SA_C 6 (row 245's grid point; the guard) and SA_C 0
         (reported), z against row245_split_attention.sizes()["SA1"]. The clone carries diag/row245_split_cost.patch
         (default off), as rows 267 and 55 did.
  P4     patterns.p4_assistance at day 270 on the main trajectory, config C2 (emulator_v2 R5 + H), N 1500 (the body of
         vbc_55_57.p4_readout, written here so the clone needs none of that script's imports), seeds 0-9: P4_novice
         (band [[sealed], [sealed]]) and P4_expert (band [[sealed], [sealed]]; patterns.BANDS).
  TGT    clone_lab Readout.targets() (the 33 C2 targets, N 1500), seed 0 for every cell, seeds 0-3 for rel_0: P13 mean,
         seed SE and band [.05, .35]. RULE (row 55's): a cell whose seed-0 digest equals rel_0's has rel_0's targets
         (the school world never assists a short item); otherwise its seeds 1-3 are run too and P13 is read from them.
  Guards: B1, B2, B3, B7, B8 (KA), P13 (TGT), SA1 at SA_C 6 (SA1), P4_novice (P4). B1, B2, B3, B7, B8 and P13 run no
  assisted attempt, so each should equal rel_0 exactly: per design summary to 1e-12 (KA) and by digest (TGT).

PAIRED CHANGES: per seed (the same seed's value in two cells), mean and seed SE, sign at 3 SE (clone_lab.paired_sign
k 3). Every M1 cell is read against M0 for the route and against rel_0 for the guards.

DETECTION FLOOR (nothing is read unless all pass: "ROW 188: FLOOR FAIL: NOT READ (<which>)"; fixed only by a dated
amendment committed before results are read):
  N0  IDENTICAL WHEN OFF: "off" (R188_RED 0 with R188_RED_C 4 set): its KA, B6SRC, SA1, P4 and TGT seed-0 digests equal
      rel_0's.
  N1  THE BASE REPRODUCES ROW 55: r55_0 and r55_1 (row 55's REL, R56_POT 0) on this build: KA seeds 0-9, every arm
      each record's digest equal to row 55's kept record (diag/out/row55-release/records/ka-n400/edit/rel_0 and
      rel_1), SA1 seeds 0-9 likewise (carry-SA1-none), TGT seed 0 likewise (targets-n1500,
      Trel_0 and Trel_1). This shows the edit, off, leaves the old code's output unchanged, level 1 included.
  N2  EVERY GRID POINT TAKES: for each of A4, A8, A16, B05, B1, B2 (and PLB), its KA seed-0 digest, its B6SRC seed-0
      digest and its P4 seed-0 record each differ from M0's; and M0's KA seed-0 digest differs from rel_0's.
  FP  A PLANTED COST IS DETECTED: PLB (form B, RED_C 12) against M0, paired: the top third's g (worked - problem) on the
      source design at immediate changes "-" at 3 SE and by at least 2 x M0's seed SE of that g
      (clone_lab.plant_visible); and P4_expert changes "-" at 3 SE and by at least 2 x M0's seed SE of P4_expert.
  RES 3 x rel_0's seed SE of g is at most .15 for B6_novice (7-day design) and for B6SRC_novice (source design), and at
      most [sealed] for B1 and SA1 (SA_C 6); rel_0's seed SE of P4_expert at most [sealed]; of P13 at most [sealed].

THE CLASSES (per cell, from seed means, fixed here):
  SOURCE (row 55's, per design): from the per-seed g of worked - problem in t1 and t3, each signed at 3 SE:
    "NOVICES GAIN" if t1 "+" and t3 not "-"; "BOTH" if t1 "+" and t3 "-"; "EXPERTS HARMED" if t3 "-" and t1 not "+";
    "NEITHER" otherwise.
  ROUTE (M1 cells, against M0, paired, 3 SE, on the source design at immediate): dt1, dt3 = the change in t1's and
    t3's g; drev = the change in the reversal's g.
    "EXPERT COST" if dt3 "-" and drev "-" (the top third loses more than the novices); "NOVICE COST" if dt1 "-" and
    drev not "-"; "NO COST" if dt1 and dt3 are both "0"; "OTHER (dt1 s, dt3 s, drev s)" otherwise.
  GUARDS (against rel_0):
    B1, B2, B3, B7, B8: "=" if the design's summary equals rel_0's to 1e-12; otherwise AWAY by row 55's rules (B1, B2:
      change signed at 3 SE and |z| rises; B3: verdict leaves PASS; B7: change "-" or PASS -> FAIL; B8: change "+" or
      PASS -> FAIL).
    P13: "=" if the TGT seed-0 digest equals rel_0's; otherwise AWAY if its class (IN BAND / ABOVE / BELOW) changes.
    SA1 (SA_C 6): AWAY if the change is signed at 3 SE and |z| rises.
    P4_novice: AWAY if it leaves its band, or (out of band at rel_0) its change is signed at 3 SE away from the band.
  P4_EXPERT class (against rel_0): "IN BAND" if the mean is within [-.80, -.10]; "TOWARD" if not, and the change is
    signed at 3 SE toward the band without passing below -.80; "AWAY" if signed at 3 SE away (or it passes below the
    band); "NOT MOVED" otherwise.
  CELL VERDICT (M1 cells; on the source design, the scored one):
    "VALID CANDIDATE" if B6SRC MET, its t1 "+" at 3 SE, ROUTE EXPERT COST, no guard AWAY, and P4_expert IN BAND or
      TOWARD;
    "B6 MET, P4_EXPERT <class>" if all of that holds but P4_expert is NOT MOVED or AWAY;
    "B6 MET WITH HARM: <guards AWAY>" if B6SRC MET with t1 "+" and EXPERT COST but some guard is AWAY;
    "B6 MET BY THE WRONG ROUTE (<SOURCE>; <ROUTE>)" if B6SRC MET but t1 is not "+" or the ROUTE is not EXPERT COST;
    "B6 NOT MET: <part verdicts>" otherwise.
    Each followed by " (source design: novices g <g>, P <P>; reversal g <g>; t3 g <g>; <SOURCE>; <ROUTE>; 7-day design:
    B6 <verdict>, novices g <g>, reversal g <g>, t3 g <g>; P4_expert <mean> <class>; SA1 <change>)".
    rel_0, rel_1 and M0 get the B6 readings only (no route, no verdict).

THE VERDICTS (strings fixed here):
  "ROW 188 M1: VALID CANDIDATE AT <cells>" if any M1 cell is a VALID CANDIDATE; otherwise
  "ROW 188 M1: NO VALID CANDIDATE (form A: <cell: short class>, ...; form B: <cell: short class>, ...)", where the short
    class is the cell verdict without its parenthesis.
  "M3 (B6 ON ITS SOURCE DESIGN, SAME SESSION): base <B6SRC MET | NOT MET: parts> (<SOURCE>); level 1 <...>; M0 <...>;
    7-DAY DESIGN AS IT STANDS: base <B6 verdict>, level 1 <...>, M0 <...>".
  "P4_EXPERT: base <mean>; IN BAND at <cells>; TOWARD at <cells>; NOT MOVED at <cells>; AWAY at <cells>" (empty lists
    named "none").
CAVEAT on every string: development evidence on spent seeds 0-9 (targets 0-3); RED_C and form B's placement are
judgement, not fitted or sourced; B6's sizes are adult apprentices tested in the same session (Kalyuga et al. 2001),
read here at ages 8-11; the source design's example-problem pairing is separated by one attempt; B6's problem arm shows
the answer after every failure at the component level but not in item memory, and lets a failure end the session
(Kalyuga's did neither); SA1 at SA_C 6 is row 245's grid point, not an adopted constant; P4's bands are patterns.BANDS
as they stand (row 188 asks whether the band or the model is wrong; not settled here).

UNSOURCED VALUES (named): R188_RED_C's grid (A 4, 8, 16; B .5, 1, 2) and the plant 12; form B's placement after
capacity; known = theta / L clipped at 1 and summed over a composite's components (the note leaves frac against a
known-fraction readout open); RES's .15 and .03 (judgement); GAMMA_L .6 and GAMMA_R .5 (world constants, judgement).

PRIORS (written before any run). Form A: little or no change at RED_C 4 (absorbed), and at 8-16 novices lose first
(ROUTE NOVICE COST; source design reversal "0" or "+"): B6 NOT MET or BY THE WRONG ROUTE. Form B: ROUTE EXPERT COST at
RED_C 1-2 (top third frac about 1.7 times the novices'), novices still "+" at .5-1 and shrinking at 2; on the source
design the novice gain is about half the all-examples design's (half the attempts assisted), so B6SRC_novice may be
"0" at 2 SE. P4_expert falls at every form-B point (its experts know both components well: known up to 2) and toward its
band; whether it reaches [sealed] is open. P4_novice falls too (its novices also know part of each component). SA1 moves (it
runs assisted attempts; row 55's level 1 moved it toward by +.07); its direction under M1 is open. B1, B2, B3, B7, B8
and P13: "=" everywhere. M3 at the base: the halving still harms the top third, so EXPERTS HARMED as in row 55.

PLACEMENT (section 11; this container: 4 cores; per-unit times from row 55's kept
records, diag/out/row55-release/records/ and main-103-104's P4 record):
  | job | per unit | count | core-min |
  | KA full battery, N 400 | 28-46 s (ka-n400/edit/rel_0/seed0.json 28.2 s) | 9 cells x 10 + PLB 10 + off 1 + r55 20 = 121 | about 60-90 |
  | B6SRC, N 400 | about 10 s (estimate: one design of the battery's eight) | 10 x 10 + off 1 = 101 | about 17 |
  | SA1, N 1000 | 33-59 s (carry-SA1-none/edit/rel_0/seed0.json 33.2 s) | 9 x 10 + off 1 + r55 20 = 111 | about 60-110 |
  | P4, N 1500 | 29.8 s (diag/out/main-103-104/records/p4-n1500/head/base/seed0.json) | 10 x 10 + off 1 = 101 | about 50 |
  | TGT, N 1500 | 198 s (targets-n1500/edit/Trel_0/seed0.json) | 4 + 8 + off 1 + r55 2 = 15 (more if a cell moves) | about 50 |
  About 4-5 core-hours; R188_WORKERS (default 4, the cap) at nice 15: about 1-1.5 hours wall, peak about 4 GB. Launched
  detached with a tracked watcher (restarted at its 2-hour limit until done); resumable (clone_lab keeps every record).

AMENDMENT 1 (22 Nov 2026, after the build in an earlier commit and before any job ran): diag/row245_split_cost.patch does
not apply to the build (its p_of hunk's context is the overload line the switch rewrote). The clone carries
diag/row188_row245_split_cost.patch instead: the same three world.py hunks and the same evaluate.py hunks, with the
p_of hunk placed after the switch's lines (row 245's capacity-free cost is added after R188_RED 2's). With R188_RED off
it is row 245's patch exactly; N1's SA1 comparison against row 55's records (made with row 245's patch on the older
world.py) is the check. Nothing else changes.

AMENDMENT 2 (22 Nov 2026, after the jobs ran and before any result was read: the run stopped on 20 failed jobs, and no
reading, floor or result was computed): the SA1 readout (row267_session_carry.readout_carry) asserts the release base
as it stands and refuses r55_0 and r55_1 (R56_POT 0), so N1's SA1 part cannot be run. N1 is now KA seeds 0-9 and TGT
seed 0 against row 55's kept records. What the SA1 part was for (the rebased row 245 patch is row 245's patch when the
switch is off) is covered only by N0's SA1 seed-0 digest (off against rel_0, both carrying the rebased patch), which
shows the switch is off but not that the rebase left SA1 unchanged against row 55; that is a caveat. The r55 SA1 jobs
are dropped from the run. Nothing else changes.

Reads no corpus and nothing unpublished. Scratch: R188_SCRATCH (the lab; deleted after the report). Workers:
R188_WORKERS (default 4), nice 15. Kept aggregates: diag/out/row188-redundancy/ (result.json, floor.json, and the
per-seed records of the readouts, which are aggregates). Printed numbers are rounded once, from unrounded values.

    R188_SCRATCH=<dir> python3 diag/row188_redundancy_load.py run      # resumable: floor inputs, cells, report
    R188_SCRATCH=<dir> python3 diag/row188_redundancy_load.py report
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import json  # noqa: E402
import sys  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(WM))
from release_base import REL, HARNESS  # noqa: E402

OUT = HERE / "out" / "row188-redundancy"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL
PATCH245 = HERE / "row188_row245_split_cost.patch"  # amendment 1: row 245's patch rebased onto the build
R55_REC = HERE / "out" / "row55-release" / "records"
SEEDS = tuple(range(10))
TSEEDS = (0, 1, 2, 3)
REL55 = {k: v for k, v in REL.items() if k != "R56_POT"}  # row 55's REL (before)
FORM_A = {"A4": 4.0, "A8": 8.0, "A16": 16.0}
FORM_B = {"B05": 0.5, "B1": 1.0, "B2": 2.0}
CELLS = {"rel_0": {}, "rel_1": {"R55_WE": 1}, "M0": {"R188_RED": 1, "R188_RED_C": 0.0},
         **{k: {"R188_RED": 1, "R188_RED_C": c} for k, c in FORM_A.items()},
         **{k: {"R188_RED": 2, "R188_RED_C": c} for k, c in FORM_B.items()}}
M1_CELLS = tuple(FORM_A) + tuple(FORM_B)
FLOOR_SPECS = {"off": {"R188_RED": 0, "R188_RED_C": 4.0}, "PLB": {"R188_RED": 2, "R188_RED_C": 12.0}}
R55_SPECS = {"r55_0": {}, "r55_1": {"R55_WE": 1}}
import pathlib as _pl, sys as _sys  # model/ on the path for sealed_bands, wherever this runs from
_sys.path.append(str(next(p / "model" for p in _pl.Path(__file__).resolve().parents if (p / "model" / "sealed_bands.py").exists())))
import sealed_bands as _SB  # held-out bands are read from a private file (D0068)
P4_BANDS = _SB.restore("model/diag/row188_redundancy_load.py:P4_BANDS", {})  # patterns.BANDS (read only)
GUARD_DESIGNS = {"B1": ("B1",), "B2": ("B2SRC_M", "B2SRC_S"), "B3": ("B2SRC_M", "B2SRC_S"), "B7": ("B7",),
                 "B8": ("B8",)}
RES_B6, RES_MAX, RES_P4, RES13 = 0.15, 0.10, 0.03, 0.03
CAVEAT = ("development evidence on spent seeds 0-9 (targets 0-3); RED_C and form B's placement are judgement, not "
          "fitted or sourced; B6's sizes are adult apprentices tested in the same session (Kalyuga et al. 2001), read "
          "here at ages 8-11; the source design's example-problem pairing is separated by one attempt; B6's problem arm "
          "shows the answer after every failure at the component level but not in item memory, and lets a failure end "
          "the session (Kalyuga's did neither); SA1 at SA_C 6 is row 245's grid point, not an adopted constant; P4's "
          "bands are patterns.BANDS as they stand")


# ------------------------------------------------------------------------------------------------ the P4 readout
def p4_readout(root, spec, seed, params):
    """patterns.p4_assistance at day 270 on the main trajectory (emulator_v2.narrow's calls up to then), config C2: the
    body of vbc_55_57.p4_readout (16 Nov), written here so the clone needs none of that script's imports."""
    import __main__ as CL  # the job process runs lab/clone_lab.py as __main__ (row267_session_carry's way)
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    n = int(params.get("n", 1500))
    ov = ([f"N_LEARNERS={n}"] if n != 1500 else []) + [V2.R5, V2.H] + [f"{k}={v}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    import world as W
    import patterns as P
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    CL._assert_tree(root)
    w = W.build(seed)
    out = None
    for day in range(271):
        if day == W.SUMMER_AT:
            W.test_score(w, W.MATHS, form=1301)
            W.decay_to(w, W.calendar(day))
            W.test_score(w, W.MATHS, form=1301)
            W.test_score(w, W.MATHS)
        if day == 270:
            out = {k: float(v) for k, v in P.p4_assistance(w).items()}
            break
        W.school_day(w)
    CL._assert_tree(root)
    return {"stats": out, "digest": CL.digest(out)}


# ------------------------------------------------------------------------------------------------ the lab
def _lab_mod():
    p = str(WM / "lab")
    if p not in sys.path:
        sys.path.insert(0, p)
    import clone_lab as CL
    return CL


def _ka():
    return _lab_mod().known_answers_module()


def _r55():
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import row55_release_base as R55
    return R55


def _r267s():
    if str(HERE) not in sys.path:
        sys.path.insert(0, str(HERE))
    import row267_storage_shape as S
    return S


def readouts():
    CL, KA = _lab_mod(), _ka()
    return {"KA": CL.Readout.ka(400),
            "SRC": CL.Readout.ka(400, specs={"B6SRC": KA.SPEC_B6_SOURCE}, name="ka-b6src-n400"),
            "SA1": CL.Readout.custom("row267_session_carry:readout_carry",
                                     {"design": "SA1", "n": 1000, "lever": "none", "plant": None},
                                     name="carry-SA1-none"),
            "P4": CL.Readout.custom("row188_redundancy_load:p4_readout", {"n": 1500}, name="p4-n1500"),
            "TGT": CL.Readout.targets()}


def _specs():
    out = {}
    for nm, st in list(CELLS.items()) + list(FLOOR_SPECS.items()):
        out[nm] = {"set": {**REL, **st}, "harness": dict(HARNESS)}
        out["T" + nm] = {"set": {**REL, **st}}  # world-side variants only (targets, P4)
    for nm, st in R55_SPECS.items():
        out[nm] = {"set": {**REL55, **st}, "harness": dict(HARNESS)}
        out["T" + nm] = {"set": {**REL55, **st}}
    return out


def labs():
    CL = _lab_mod()
    scr = os.environ.get("R188_SCRATCH")
    assert scr, "set R188_SCRATCH"
    extra = [f"{WMREL}/diag/row188_redundancy_load.py", f"{WMREL}/diag/row267_session_carry.py",
             f"{WMREL}/diag/row245_split_attention.py", f"{WMREL}/diag/row266_fact_growth.py", f"{WMREL}/release_base.py"]
    lab = CL.Lab(Path(scr) / "lab", keep=OUT / "records")
    if not lab.meta_path.exists():
        lab.freeze(extra_files=extra)
        lab.apply_patch(PATCH245, label="row 245: SA_C, SA_RIV_C, PRESENTATION_SPLIT_EXT (default off)")
    for nm, s in _specs().items():
        lab.add_spec(nm, s)
    return lab


def _spec_name(kind, name):
    return ("T" + name) if kind in ("TGT", "P4") else name


def _J(lab, kind, name, seeds):
    pp = [lab.dir / "edit" / WMREL / "diag"] if kind in ("SA1", "P4") else []
    return [lab.job(readouts()[kind], "edit", _spec_name(kind, name), s, pythonpath=pp) for s in seeds]


def _recs(lab, kind, name, seeds):
    x = lab.load(readouts()[kind], "edit", _spec_name(kind, name), seeds, strict=True)
    assert [y["seed"] for y in x] == list(seeds), f"missing {kind} {name}: {[y['seed'] for y in x]}"
    return x


def _run(lab, jobs):
    r = lab.run(jobs, workers=min(4, int(os.environ.get("R188_WORKERS", "4"))), nice=15)
    print(r, flush=True)
    assert not r["failed"], r["failed"]


def tgt_from(lab, cell):
    """The registered TGT rule: a cell's targets are rel_0's when its seed-0 digest equals rel_0's."""
    if cell == "rel_0":
        return cell
    a, b = _recs(lab, "TGT", cell, (0,))[0], _recs(lab, "TGT", "rel_0", (0,))[0]
    return "rel_0" if a["digest"] == b["digest"] else cell


# ------------------------------------------------------------------------------------------------ readings
def _ps(v, k=3.0):
    return _lab_mod().paired_sign(v, k=k)


def _src_contrasts(recs):
    """B6SRC by known_answers.contrast and unc (sizes PUBLISHED B6_novice / B6_reversal), plus per-seed g."""
    KA, R55 = _ka(), _r55()
    kr = [{"summary": r["stats"]["summary"]} for r in recs]
    out = {}
    for c in KA.CONTRASTS_B6_SOURCE:
        r = KA.contrast(kr, c)
        pub = KA.PUBLISHED.get("B6_novice" if "novice" in c[0] else "B6_reversal")
        u = KA.unc(r["D"], r["se"], r["g"], r["se_g"], r["n_seeds"], c[6], pub)
        out[c[0]] = {**{k: r[k] for k in ("D", "se", "g", "se_g", "sign", "verdict")}, "P": u["p_expected"],
                     "z": u.get("z_from_published")}
    per = {}
    for key, tag in (("immediate", ""), ("delayed_7", "_d7")):
        for grp in ("t1", "t3", "t3-t1"):
            rows = R55.per_seed_contrast(recs, "B6SRC", "worked", "problem_solving", key, grp)
            per[{"t1": "n", "t3": "t3", "t3-t1": "r"}[grp] + tag] = [rw["g"] for rw in rows]
    for c, nm in (("B6SRC_novice", "n"), ("B6SRC_reversal", "r"), ("B6SRC_novice_d7", "n_d7"),
                  ("B6SRC_reversal_d7", "r_d7")):
        assert abs(out[c]["g"] - sum(per[nm]) / len(per[nm])) < 1e-12, c
    met = out["B6SRC_novice"]["verdict"] == "PASS" and out["B6SRC_reversal"]["verdict"] == "PASS"
    met7 = out["B6SRC_novice_d7"]["verdict"] == "PASS" and out["B6SRC_reversal_d7"]["verdict"] == "PASS"
    return out, per, met, met7


def source_of(t1, t3):
    if t1 == "+":
        return "BOTH" if t3 == "-" else "NOVICES GAIN"
    return "EXPERTS HARMED" if t3 == "-" else "NEITHER"


def p4_class(m):
    lo, hi = P4_BANDS["P4_expert"]
    return "IN BAND" if lo <= m <= hi else ("ABOVE BAND" if m > hi else "BELOW BAND")


def reading(lab, name, tgt=True, sa=True):
    CL, KA, R55, S = _lab_mod(), _ka(), _r55(), _r267s()
    recs = _recs(lab, "KA", name, SEEDS)
    tab = CL.ka_table(recs)["contrasts"]
    per = {}
    cs = {c[0]: c for c in KA.CONTRASTS}
    for nm, (cid, d, x, y, key, grp) in R55.KA_READ.items():
        rows = R55.per_seed_contrast(recs, d, x, y, key, grp)
        if cid is not None:
            assert cs[cid][1:6] == (d, x, y, key, grp), cid
            assert abs(tab[cid]["g"] - sum(rw["g"] for rw in rows) / len(rows)) < 1e-12, nm
        per[nm] = [rw["g"] for rw in rows]
    src, sper, met, met7 = _src_contrasts(_recs(lab, "SRC", name, SEEDS))
    per.update({"S_" + k: v for k, v in sper.items()})
    if sa:  # the plant runs no SA1
        sr = S.sa_rows(_recs(lab, "SA1", name, SEEDS))
        per["SA1"] = [r["SA1"]["g"] for r in sr]
        per["SA1rel"] = [r["SA1rel"]["g"] for r in sr]
    p4 = _recs(lab, "P4", name, SEEDS)
    per["P4_novice"] = [r["stats"]["P4_novice"] for r in p4]
    per["P4_expert"] = [r["stats"]["P4_expert"] for r in p4]
    pub = S._pub()
    summ = {}
    for c, v in per.items():
        p = _ps(v)
        summ[c] = {"g": p["mean"], "se": p["se"], "sign3": p["sign"]}
        if c in pub:
            summ[c]["z"] = S._z(p["mean"], p["se"], pub[c])
    for c, cid in (("B6n", "B6_novice"), ("B6r", "B6_reversal"), ("B1", "B1"), ("B2", "B2"), ("B3", "B3"),
                   ("B7", "B7"), ("B8", "B8")):
        summ[c].update({"verdict": tab[cid]["verdict"], "P": tab[cid].get("p_expected"),
                        "z_battery": tab[cid].get("z_from_published"), "g_battery": tab[cid]["g"]})
    out = {"summary": summ, "per_seed": per, "B6": tab["B6"]["verdict"], "src": src, "src_met": met,
           "src_met_d7_reported": met7,
           "source_7day": source_of(summ["B6n"]["sign3"], summ["B6t3"]["sign3"]),
           "source_src": source_of(summ["S_n"]["sign3"], summ["S_t3"]["sign3"]),
           "source_src_d7": source_of(summ["S_n_d7"]["sign3"], summ["S_t3_d7"]["sign3"]),
           "p4_expert_class": p4_class(summ["P4_expert"]["g"]),
           "reported": {c: {k: tab[c].get(k) for k in ("g", "verdict", "p_expected", "z_from_published")}
                        for c in ("B4", "B5", "B9") if c in tab},
           "ka_summary_seeds": [r["stats"]["summary"] for r in recs]}
    if tgt:
        frm = tgt_from(lab, name)
        out["tgt_from"] = frm
        tr = _recs(lab, "TGT", frm, TSEEDS)
        v = S.p13_rows(tr)
        p = _ps(v)
        out["P13"] = {"mean": p["mean"], "se": p["se"], "class": S.p13_class(p["mean"]), "per_seed": v}
        out["targets_out_of_band"] = S._out_of_band(tr)
        out["tgt_digest0"] = _recs(lab, "TGT", name, (0,))[0]["digest"]
    return out


def change(a, b, key):
    return _ps([y - x for x, y in zip(a["per_seed"][key], b["per_seed"][key])])


# ------------------------------------------------------------------------------------------------ floor
def _kept(path, s):
    return json.loads((path / f"seed{s}.json").read_text())


def floor(lab):
    CL = _lab_mod()
    res, ok = {}, {}
    n0 = {kind: _recs(lab, kind, "off", (0,))[0]["digest"] == _recs(lab, kind, "rel_0", (0,))[0]["digest"]
          for kind in ("KA", "SRC", "SA1", "P4", "TGT")}
    res["N0"], ok["N0"] = n0, all(n0.values())
    n1 = {}
    for mine, theirs in (("r55_0", "rel_0"), ("r55_1", "rel_1")):
        ka = [_recs(lab, "KA", mine, (s,))[0]["digest"] == _kept(R55_REC / "ka-n400" / "edit" / theirs, s)["digest"]
              for s in SEEDS]
        tg = _recs(lab, "TGT", mine, (0,))[0]["digest"] == _kept(R55_REC / "targets-n1500" / "edit" / f"T{theirs}",
                                                                 0)["digest"]
        n1[mine] = {"KA_digests_equal": ka, "TGT_seed0_digest_equal": tg}
    res["N1"] = n1
    ok["N1"] = all(all(v["KA_digests_equal"]) and v["TGT_seed0_digest_equal"]
                   for v in n1.values())
    n2 = {}
    for c in M1_CELLS + ("PLB",):
        n2[c] = {kind: _recs(lab, kind, c, (0,))[0]["digest"] != _recs(lab, kind, "M0", (0,))[0]["digest"]
                 for kind in ("KA", "SRC", "P4")}
    n2["M0_vs_rel_0_KA"] = _recs(lab, "KA", "M0", (0,))[0]["digest"] != _recs(lab, "KA", "rel_0", (0,))[0]["digest"]
    res["N2"] = n2
    ok["N2"] = all(all(v.values()) for k, v in n2.items() if isinstance(v, dict)) and n2["M0_vs_rel_0_KA"]
    m0, pl = reading(lab, "M0", tgt=False, sa=False), reading(lab, "PLB", tgt=False, sa=False)
    fp = {}
    for key in ("S_t3", "P4_expert"):
        ch = change(m0, pl, key)
        se0 = m0["summary"][key]["se"]
        fp[key] = {"change": ch, "M0_seed_se": se0, "pass": ch["sign"] == "-" and CL.plant_visible(ch["mean"], se0)}
    fp["B6t3_7day_reported"] = change(m0, pl, "B6t3")
    res["FP"], ok["FP"] = fp, fp["S_t3"]["pass"] and fp["P4_expert"]["pass"]
    base = reading(lab, "rel_0")
    rs = {"B6n_3se": 3 * base["summary"]["B6n"]["se"], "S_n_3se": 3 * base["summary"]["S_n"]["se"],
          "B1_3se": 3 * base["summary"]["B1"]["se"], "SA1_3se": 3 * base["summary"]["SA1"]["se"],
          "P4_expert_se": base["summary"]["P4_expert"]["se"], "P13_se": base["P13"]["se"]}
    res["RES"] = rs
    ok["RES"] = (rs["B6n_3se"] <= RES_B6 and rs["S_n_3se"] <= RES_B6 and rs["B1_3se"] <= RES_MAX
                 and rs["SA1_3se"] <= RES_MAX and rs["P4_expert_se"] <= RES_P4 and rs["P13_se"] <= RES13)
    res["ok"] = ok
    res["verdict"] = "FLOOR PASS" if all(ok.values()) else \
        "ROW 188: FLOOR FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    return res


# ------------------------------------------------------------------------------------------------ the read
def _f(x, nd=3):
    return f"{x:+.{nd}f}"


def _designs_equal(a, b, designs):
    R55 = _r55()
    return max(R55._max_diff(x, y, designs) for x, y in zip(a["ka_summary_seeds"], b["ka_summary_seeds"])) <= 1e-12


def guards(b, c):
    away, detail = [], {}
    for g_, ds in GUARD_DESIGNS.items():
        if _designs_equal(b, c, ds):
            detail[g_] = "="
            continue
        ch = change(b, c, g_)
        vb, vc = b["summary"][g_]["verdict"], c["summary"][g_]["verdict"]
        detail[g_] = {"change": ch, "verdict": [vb, vc]}
        if g_ in ("B1", "B2"):
            if ch["sign"] != "0" and abs(c["summary"][g_]["z"]) > abs(b["summary"][g_]["z"]):
                away.append(g_)
        elif g_ == "B3":
            if vb == "PASS" and vc != "PASS":
                away.append(g_)
        elif ch["sign"] == {"B7": "-", "B8": "+"}[g_] or (vb == "PASS" and vc.startswith("FAIL")):
            away.append(g_)
    if c["tgt_digest0"] == b["tgt_digest0"]:
        detail["P13"] = "="
    else:
        detail["P13"] = {"class": [b["P13"]["class"], c["P13"]["class"]]}
        if b["P13"]["class"] != c["P13"]["class"]:
            away.append("P13")
    ch = change(b, c, "SA1")
    detail["SA1"] = {"change": ch, "abs_z": [abs(b["summary"]["SA1"]["z"]), abs(c["summary"]["SA1"]["z"])]}
    if ch["sign"] != "0" and abs(c["summary"]["SA1"]["z"]) > abs(b["summary"]["SA1"]["z"]):
        away.append("SA1")
    lo, hi = P4_BANDS["P4_novice"]
    mb, mc = b["summary"]["P4_novice"]["g"], c["summary"]["P4_novice"]["g"]
    ch = change(b, c, "P4_novice")
    detail["P4_novice"] = {"change": ch, "mean": [mb, mc]}
    inb, inc = lo <= mb <= hi, lo <= mc <= hi
    if (inb and not inc) or (not inb and ch["sign"] != "0" and
                             (abs(mc - min(max(mc, lo), hi)) > abs(mb - min(max(mb, lo), hi)))):
        away.append("P4_novice")
    return away, detail


def p4_expert_move(b, c):
    lo, hi = P4_BANDS["P4_expert"]
    ch = change(b, c, "P4_expert")
    m = c["summary"]["P4_expert"]["g"]
    if lo <= m <= hi:
        return "IN BAND", ch
    mb = b["summary"]["P4_expert"]["g"]
    if m < lo:
        return "AWAY", ch
    toward = (mb > hi and ch["sign"] == "-") or (mb < lo and ch["sign"] == "+")
    away_ = (mb > hi and ch["sign"] == "+") or (mb < lo and ch["sign"] == "-")
    return ("TOWARD" if toward else "AWAY" if away_ else "NOT MOVED"), ch


def route(m0, c):
    dt1, dt3, drev = change(m0, c, "S_n"), change(m0, c, "S_t3"), change(m0, c, "S_r")
    if dt3["sign"] == "-" and drev["sign"] == "-":
        r = "EXPERT COST"
    elif dt1["sign"] == "-" and drev["sign"] != "-":
        r = "NOVICE COST"
    elif dt1["sign"] == "0" and dt3["sign"] == "0":
        r = "NO COST"
    else:
        r = f"OTHER (dt1 {dt1['sign']}, dt3 {dt3['sign']}, drev {drev['sign']})"
    return r, {"dt1": dt1, "dt3": dt3, "drev": drev}


def b6_text(r):
    s, src = r["summary"], r["src"]
    return (f"source design: novices g {_f(src['B6SRC_novice']['g'])}, P {src['B6SRC_novice']['P']:.2f}; reversal g "
            f"{_f(src['B6SRC_reversal']['g'])}; t3 g {_f(s['S_t3']['g'])}; {r['source_src']}")


def b6_7day_text(r):
    s = r["summary"]
    return (f"7-day design: B6 {r['B6']}, novices g {_f(s['B6n']['g_battery'])}, reversal g {_f(s['B6r']['g_battery'])}, "
            f"t3 g {_f(s['B6t3']['g'])}")


def src_parts(r):
    if r["src_met"]:
        return "B6SRC MET"
    return "NOT MET: " + ", ".join(f"{p} {r['src'][p]['verdict']}" for p in ("B6SRC_novice", "B6SRC_reversal")
                                   if r["src"][p]["verdict"] != "PASS")


def cell_verdict(rel0, m0, c):
    away, gd = guards(rel0, c)
    rt, rtd = route(m0, c)
    p4c, p4ch = p4_expert_move(rel0, c)
    t1 = c["summary"]["S_n"]["sign3"] == "+"
    met = c["src_met"]
    if met and t1 and rt == "EXPERT COST" and not away and p4c in ("IN BAND", "TOWARD"):
        v = "VALID CANDIDATE"
    elif met and t1 and rt == "EXPERT COST" and not away:
        v = f"B6 MET, P4_EXPERT {p4c}"
    elif met and t1 and rt == "EXPERT COST":
        v = "B6 MET WITH HARM: " + ", ".join(away)
    elif met:
        v = f"B6 MET BY THE WRONG ROUTE ({c['source_src']}; {rt})"
    else:
        v = "B6 " + src_parts(c).replace("B6SRC MET", "MET")
    sa = change(rel0, c, "SA1")
    full = (v + f" ({b6_text(c)}; {rt}; {b6_7day_text(c)}; P4_expert {_f(c['summary']['P4_expert']['g'])} {p4c}; "
            f"SA1 {_f(sa['mean'])} ({sa['sign']}))")
    return v, full, {"away": away, "guards": gd, "route": rt, "route_detail": rtd, "p4_expert": p4c,
                     "p4_expert_change": p4ch, "P4_novice_change": change(rel0, c, "P4_novice"), "SA1_change": sa}


def read(lab):
    R = {nm: reading(lab, nm) for nm in CELLS}
    cells = {}
    for nm, r in R.items():
        row = {k: r[k] for k in ("summary", "B6", "src", "src_met", "src_met_d7_reported", "source_7day", "source_src",
                                 "source_src_d7", "p4_expert_class", "reported", "per_seed", "P13", "tgt_from",
                                 "targets_out_of_band")}
        if nm in M1_CELLS:
            row["verdict_short"], row["verdict"], row["detail"] = cell_verdict(R["rel_0"], R["M0"], r)
        else:
            row["reading"] = f"{b6_text(r)}; {b6_7day_text(r)}; P4_expert {_f(r['summary']['P4_expert']['g'])}"
            if nm != "rel_0":
                row["guards_vs_rel_0"] = guards(R["rel_0"], r)
        cells[nm] = row
    valid = [c for c in M1_CELLS if cells[c]["verdict_short"] == "VALID CANDIDATE"]
    if valid:
        v1 = "ROW 188 M1: VALID CANDIDATE AT " + ", ".join(valid)
    else:
        v1 = ("ROW 188 M1: NO VALID CANDIDATE (form A: " + ", ".join(f"{c}: {cells[c]['verdict_short']}" for c in FORM_A)
              + "; form B: " + ", ".join(f"{c}: {cells[c]['verdict_short']}" for c in FORM_B) + ")")

    def m3(nm):
        return f"{src_parts(R[nm]).replace('B6SRC ', '')} ({R[nm]['source_src']})"
    v3 = (f"M3 (B6 ON ITS SOURCE DESIGN, SAME SESSION): base {m3('rel_0')}; level 1 {m3('rel_1')}; M0 {m3('M0')}; "
          f"7-DAY DESIGN AS IT STANDS: base {R['rel_0']['B6']}, level 1 {R['rel_1']['B6']}, M0 {R['M0']['B6']}")
    cls = {k: [] for k in ("IN BAND", "TOWARD", "NOT MOVED", "AWAY")}
    for c in M1_CELLS:
        cls[cells[c]["detail"]["p4_expert"]].append(c)
    v4 = (f"P4_EXPERT: base {_f(R['rel_0']['summary']['P4_expert']['g'])}; "
          + "; ".join(f"{k} at {', '.join(v) if v else 'none'}" for k, v in cls.items()))
    return {"cells": cells, "verdict": v1, "verdict_m3": v3, "verdict_p4": v4, "caveat": CAVEAT}


def run():
    lab = labs()
    jobs = []
    for nm in CELLS:
        jobs += _J(lab, "KA", nm, SEEDS) + _J(lab, "SRC", nm, SEEDS) + _J(lab, "SA1", nm, SEEDS) + _J(lab, "P4", nm, SEEDS)
        jobs += _J(lab, "TGT", nm, TSEEDS if nm == "rel_0" else (0,))
    jobs += _J(lab, "KA", "PLB", SEEDS) + _J(lab, "SRC", "PLB", SEEDS) + _J(lab, "P4", "PLB", SEEDS)
    for kind in ("KA", "SRC", "SA1", "P4", "TGT"):
        jobs += _J(lab, kind, "off", (0,))
    for nm in R55_SPECS:  # amendment 2: no SA1 (its readout refuses a base other than REL)
        jobs += _J(lab, "KA", nm, SEEDS) + _J(lab, "TGT", nm, (0,))
    _run(lab, jobs)
    more = []
    for nm in CELLS:
        if tgt_from(lab, nm) != "rel_0":
            more += _J(lab, "TGT", nm, TSEEDS[1:])
    if more:
        _run(lab, more)
    return report()


def report():
    lab = labs()
    f = floor(lab)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1, default=float) + "\n")
    print(f["verdict"], json.dumps(f["ok"]))
    res = {"design": "diag/row188_redundancy_load.py docstring (read rule committed alone before the build and any run, "
                     "an earlier commit)",
           "label": "development evidence on spent seeds; nothing adopted, no default changed",
           "commit": lab.meta["commit"], "release_base": {"REL": REL, "HARNESS": HARNESS}, "seeds": list(SEEDS),
           "target_seeds": list(TSEEDS), "cells": CELLS, "floor_specs": FLOOR_SPECS, "r55_specs": R55_SPECS,
           "floor": f["verdict"]}
    if f["verdict"] == "FLOOR PASS":
        res.update(read(lab))
        for k in ("verdict", "verdict_m3", "verdict_p4"):
            print(res[k])
        for c in M1_CELLS:
            print(c, res["cells"][c]["verdict"])
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    return res


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]]()
