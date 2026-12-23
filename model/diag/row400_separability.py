"""
Work queue row 400 (David, 22-24 Nov 2026): separability and advice relevance of the open rivals. Every open rival
in the rival records (rival_audit.yaml, RIVAL-AUDIT.md, mechanism_map.yaml, mechanisms.yaml) is sorted into one of
three classes: (a) it does not change the advice (row 195's advice test), (b) it is separable (separating power over 1
on some target), (c) it changes the advice and no target separates it (disclosed; the first candidates for designed
platform experiments once a consent route exists). DEVELOPMENT EVIDENCE ON SPENT SEEDS: a sorting, not a
calibration, a registration or a flight. No default changes; world.py, patterns.py, the simulator statistics,
flight2_*, score_flight2, mechanisms.yaml, targets.yaml, target_registry.py and release_base.py are untouched in both
repositories. This docstring is the pre-registration; the file is committed alone, before any run of it that computes
a statistic. Amendments are separate commits that say what had been seen before them.

BASE (David, 24 Nov: row 400 starts now, on the base as it stands): learning-simulator's release base, release_base.REL and HARNESS imported, never retyped
(at this file's parent commit: G9 1, G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, OCC_SD .32, FACT_FIX 1,
FACT_FIX_GROWTH 1, QUIT_CURVE 2, FACT_FIX_SHOWN 1, R56_POT .11248, G9_R102_AS .0625, G9_T1 1.74355, R188_RED 2,
R188_KNOWN 4, R188_TAU 0, R188_RED_C 32, WD_CLOCK 1, R401_CS 1, R401_T 13.649, R401_SIGMA 1, R401_RHO 0, R401_TS 1.896,
R401_IOTA 0, R401_TAU 0, R401_BRANCH 0; HARNESS evaluate.R58_DESIGN_FIX True). NOTICE_K, SKIP_PAV and Q_RUN stay at
world.py's defaults 8, .6, .5 (D0002; the three-constant re-score holds them); GAMMA_R .5 (row 409). The V1 freeze has not happened and the three-constant
re-score has not run; David waived both conditions for this row (24 Nov). PROVISIONAL (fixed here): a rival whose switch
sets Q_RUN, SKIP_PAV or NOTICE_K, or sets a constant that enters the same expression as one of them (world.py's
quit_chance logit: Q_AB, Q_RUN; the skip logit in school_day: BEL_SKIP; the noticing sigmoid: NOTICE_0), or, for a rival
with no switch, whose claim matches /quit|skip|notic/i, is marked PROVISIONAL: re-sorted after the three-constant re-score.
Every result is conditional on this base; the PROVISIONAL mark names the rivals the re-score reaches directly.

THE RIVAL LIST (catalogue(), deterministic from the four records; printed in full in the report). Sources:
  rival_audit.yaml: read from the programme's frozen copy of the old model files (not in this repository; 132
     rivals; never committed here, though rival_audit.py and RIVAL-AUDIT.md read it). Its path is given by the
     environment variable ROW400_AUDIT_YAML (required); its sha256 is recorded in the report.
  mechanisms.yaml `rivals` (29 mechanisms): an entry is merged with the audit rival whose `registers` list names it
     ("mechanisms.yaml <mech> rivals[<i>]"), or whose id ends with the entry's id; otherwise it is a rival of its own.
  mechanism_map.yaml: every constant whose reason names a rival switch; it adds no rival of its own unless its switch
     belongs to no listed rival (then a rival of its own, named by the constant).
  RIVAL-AUDIT.md: the generated tables of rival_audit.yaml plus the rival screen's states (diag/out/rival-screen/
     table.md); it adds no rival beyond the YAML, and the screen state is carried beside each audit rival.
OPEN (fixed here): every listed rival except (i) IS THE BASE in the rival screen (value/R0-status-quo,
attribution/mindset-mediator; effort/no-rate-drift is the screen's "switch inert at HEAD" and is RUN to re-check),
(ii) a rival whose record says the base absorbed it (mechanisms.yaml task-class-rich-tasks occasion-instability:
"ABSORBED INTO THE FORM 20 Nov"; peer-help-networks explain-goal-gate: "the current form, kept as a named rival"),
(iii) a rival whose switch values are all in release_base.REL. Nothing else is closed: TESTED: DISFAVOURED is open
(disfavoured, never deleted).

THE RUN SET (RUN below; a world switch existing at HEAD, set per job as a runtime override; values from the rival
screen's settings, diag/rival_screen.py, which follow the audit, and from mechanisms.yaml's `switch` entries):
  every cell = REL plus the rival's constants. A rival with no world switch at HEAD is NOT RUN, with its reason.
  TGT-ONLY: value/R1-slow-consolidation, value/R3-realism-rises and self-concept/general-factor-noise act through V8F or
  V8E2, which are off in the release base (world.py refuses V8F_AF != 0 without V8F); the targets readout runs them
  under C2 (emulator_v2.R5, V8F 1, V8E2 1), the battery and the advice readout cannot. Their advice class is (a) BY
  CONSTRUCTION (the mechanism they are forms of does not run in the release base's advice); their separating power is
  read on the targets.
  BY CONSTRUCTION, NOT RUN: a rival that changes only a reading of a simulator statistic (self-concept/suppression-
  artefact's reading part, value/R4-reliability, peers/nominations-not-help, summer/measurement-artefact) or only the
  state estimation model (estimation/*) leaves the world, hence E1-E9, unchanged: class (a) BY CONSTRUCTION; its
  separating power on these targets is 0 by construction (none of the 42 targets reads E3 or these readings), disclosed
  as such, not as a measurement. self-concept/suppression-artefact's world switch (all self-concept paths 0) acts
  through V8E2: TGT-ONLY as above (cell SUPPR).
  NOT RUN, UNSORTED: a rival with no switch (audit classes B with a missing piece, C and D; the mechanisms.yaml rivals
  with no switch; the v7a RIVAL environment selector, read at import and not settable per job). Each carries a RECORD
  LEAN, single-reader and not a finding: the audit's gap `changes_advice` (yes / no / unclear) for its ABSENT pieces and
  its `prediction.target_sees_it` (yes / partial / no). Lean "(c) candidate" when a gap says yes and no target sees it;
  "(a) lean" when every gap says no; otherwise "unsorted". These leans are reported beside the run classes, never
  counted with them.

READOUTS (row 408's, reused unchanged through its module; per job one spent seed):
  TGT  Readout.targets() (the 33 banded C2 rows of emulator/fit-config.json, N 1500), spec "T"+cell = {**REL, **set}.
  KA   Readout.ka(400), the full battery; contrasts B1, B2, B3, B4, B5, B9, B6_novice, B6_reversal (row 408's
       KA_SCORED) per seed by known_answers.contrast's rule (row55_release_base.per_seed_contrast).
  SA1  row 267's carry readout (design SA1, N 1000), g integrated - split at delayed_10 (row 408's SA1_RO).
  A400 the advice readout: row 403b's rb_readout part "e19" (designs a, a with no_quitting, b, c; E1, E2, E3, E6, E7,
       E8, E9), wrapped here (adv_readout) to record, at every design-world install, the value of each rival constant
       the spec sets (stats.rival_took), so a rival a design world overrides (no_quitting's quit settings) is seen as
       masked there, not as inert. E10 is held out of the advice (David, 22 Nov): not run (reproduction only, and not needed).
  Seeds: TGT 0-3 (TS); KA, SA1, A400 search seeds 0-7 (S8); confirmation seeds 8, 9, 10, 11, 13, 14, 15, 16 (C8);
  REL also on TGT 4-7 and on C8 for KA, SA1 and A400 (the deranged control and the confirmation base).
  HELD-OUT CHECK (from targets.yaml roles and the readouts' code; holdout.yaml and shared/holdout.py are not opened):
  the 33 TGT rows are role tuned (checked in floor FT); no readout computes IAFM_theta; E10 is not run; no sealed corpus
  (ASSISTments 2012, DataShop ds4845, CodeWorkout F19) and no corpus at all is read.

THE TARGETS AND THEIR NOISE (rival_score.Target; sigma = the target's noise: source sampling error, between-study
spread and our widening):
  KA: known_answers.PUBLISHED, sigma = sqrt(spread^2 + widening^2) (the battery's scale; row 408's targets()).
  SA1: Mwangi & Sweller 1998 pooled g .46, SE .24 (row 408).
  TGT: the band of fit-config.json `band_last_registration`, read as +-2 sigma (rival_score.band_target; the band is the
       registry's own allowance for source error, spread and widening; a convention, stated). 42 targets in all.
SEPARATING POWER (per rival r, target t): Delta_rt = mean over paired seeds of (r - REL); SE_rt its paired SE;
  SP_rt = |Delta_rt| / sigma_t. Reported signed (Delta's sign, and TOWARD or AWAY: whether |z| from the source falls or
  rises from REL to r). r MOVES t when |Delta_rt| >= 3 SE_rt (n 4 for TGT, 8 for KA and SA1); a target undefined on any
  seed for r or REL is UNDEFINED (positivity) and gets no SP. r is SEPARABLE AT t when it MOVES t and SP_rt > 1.
  CEILING: SP is |Delta| in units of the target's own noise, so a target with sigma s can never separate a rival whose
  effect is below s however many seeds are run; the seed SE is reported beside and is not in SP's denominator.
  Beside (rival_score.score, deciding nothing): families BASE {REL} and RIVAL {r}, equal priors, over the targets r
  MOVES or all defined targets, 2000 paired bootstrap replicates, rng seed 400; point posterior, P(top), ADEQUATE.
THE ADVICE TEST (row 195's rule, diag/row195_quit.py "SEARCH AND VERDICT", on E1, E2, E3, E6, E7, E8, E9):
  per comparison c, D = g(r) - g(REL) per seed (same seed, same learners), paired mean, SE, z = D / SE; classes by row
  108's rule (margin .05 SD, settled when g +- 3 SE lies inside a class) for REL and for r on the same seeds.
  CANDIDATE: |z| >= 4 and (|D| >= .05 or REL's and r's g settled in different classes). Every candidate is run on C8;
  CONFIRMED there when D has the same sign, |D| >= 3 SE, and (|D| >= .05 or the classes differ there).
  FR (resolution): 3 SE(D) <= .05. A cell failing FR at S8 is re-read on S8 + C8 (16 seeds; the C8 runs are made for
  every rival with a candidate or an FR failure). A rival's advice is
    CHANGES        some candidate CONFIRMED (the cell, D with its sign, both classes printed);
    NO CHANGE      no candidate confirmed and FR passes on all seven comparisons (at 8 or at 16 seeds);
    NOT SETTLED    otherwise.
THE CLASSES (fixed here; precedence top down):
  UNSORTED: THE SWITCH DOES NOT REACH THE BASE   every record of r equals REL's by digest on every readout and seed run.
  (a) DOES NOT CHANGE THE ADVICE                 advice NO CHANGE (separability reported beside; (a) costs nothing to
                                                 leave inseparable), or (a) BY CONSTRUCTION as above.
  (b) SEPARABLE                                  advice CHANGES or NOT SETTLED, and r is SEPARABLE AT some target.
  (c) CHANGES THE ADVICE, CANNOT BE SEPARATED    advice CHANGES and no target separates r.
  (c?) ADVICE NOT SETTLED, NOT SEPARABLE         advice NOT SETTLED and no target separates r; disclosed with (c).
POOLING (which weak targets could be pooled under a model of their correlated errors). Weak targets of r: those r
  moves at 2 paired SE with SP <= 1 (defined, not the near-duplicate P2-SC of P2_self_concept). Error model: targets
  sharing a primary source (GROUPS below) have correlated errors rho; others independent. Sigma_ij = rho_ij sigma_i
  sigma_j + [i = j] SE_i^2; pooled SP = sqrt(Delta' Sigma^-1 Delta) over the weak targets. POOLING CANDIDATE: r is not
  separable at any single target, has >= 2 weak targets, and pooled SP > 1 at rho .5 (central); reported at rho 0 and
  .9 beside. A pooling candidate is a proposal (the error model is ours), not a separation.

FLOOR (first; nothing real is read unless all pass; a failure is NOT READ, fixed by a dated amendment):
  FS  rival_score.selftest() passes.
  F0  NULL: spec DEFNULL (GAMMA_R set to its own default .5 through the same path) equals REL by digest on TGT, KA, SA1
      and A400 at seed 0.
  FT  TOOK: every A400 record of REL and every rival has base_kind "rel"; every rival's rival_took equals its spec at
      every install, except installs where the design world itself sets that key (counted and reported as MASKED);
      every TGT row read is role tuned in targets.yaml.
  FA  ADVICE PLANT: PL_ADV (R188_NOHALF 0: the halving of gain on assisted attempts kept, row 406: removing it moved E7
      by +.178 and E6 by +.075 at 31 seeds) must be CHANGES with a confirmed candidate at E7 or E6 whose D < 0.
  FD  DERANGED CONTROL (family-matched: REL against REL; deranged: REL on C8 paired in order with REL on S8, and REL on
      TGT 4-7 with 0-3, so no seed is paired with itself): no advice CANDIDATE on the seven comparisons, and at most one
      of the 42 targets SEPARABLE.
  FP  SEPARABILITY PLANT: PL_SEP (GAMMA_R 2.7: row 409 read H1_bottom up by 3.8 to 5.1 REL seed SD) MOVES H1_bottom
      with Delta > 0 (direction checked); and on synthetic rivals made of REL's per-seed values plus k sigma_t on one
      target (k .5 and 1.5, every target in turn) SP reads k to 1e-9, separable exactly when k = 1.5.
  FW  PLANT ON THE REAL TARGETS: rival_score.plant_family (the published values plus REL's per-seed noise) against
      REL has the top posterior, >= .5, P(top) >= .8.
VERDICT STRINGS (fixed here):
  "ROW 400: FLOOR PASS" | "ROW 400: FLOOR FAIL: NOT READ (<floors>)"
  per rival: "ROW 400 <rival>: (a) DOES NOT CHANGE THE ADVICE[ BY CONSTRUCTION: <why>]; max SP <x> at <t> (<moves|
    does not move>)" | "ROW 400 <rival>: (b) SEPARABLE AT <t> (SP <x>, Delta <d> SE <se>, <TOWARD|AWAY>)[; ...]; advice
    <CHANGES at <c>: D <d> (SE <se>), <class> -> <class> | NOT SETTLED at <cells>>" | "ROW 400 <rival>: (c) CHANGES THE
    ADVICE AT <c> (D <d>, SE <se>; <class> -> <class>); NO TARGET SEPARATES IT (max SP <x> at <t>)" | "ROW 400 <rival>:
    (c?) ADVICE NOT SETTLED AT <cells>; NO TARGET SEPARATES IT (max SP <x> at <t>)" | "ROW 400 <rival>: UNSORTED: THE
    SWITCH DOES NOT REACH THE BASE" | "ROW 400 <rival>: UNSORTED: NO SWITCH (<reason>); RECORD LEAN <lean>"
    with " [PROVISIONAL: THREE-CONSTANT RE-SCORE]" appended where it applies, and " POOLING CANDIDATE (pooled SP <x> over
    <targets>)" where it applies.
  CAVEATS on every result: development evidence on spent seeds; every class rests on the release base before the
  three-constant re-score; a switch as built may not produce its rival's own effect (the rival screen's NOT YET EXPRESSIBLE states are
  carried beside), so a class is about the switch as built; the targets' sigmas for the 33 rows are the band
  convention; the record leans are single-reader codes (rival_audit.yaml's coder), not findings.

COMPUTE AND PLACEMENT (the rented-compute lessons' section 11 table, a programme note not in this repository; local only; this container: 4 cores,
15 GB, cgroup memory limit unset, so the host's 15 GB binds; 3.4 GB free disk). Measured per job by row 408's re-read on
the same readouts (row 408's re-read timing.json, 23 Nov, kept with row 408's outputs outside this repository; peak
memory from row 408's timing smoke) on this machine type; no new smoke was run for this registration:
  | job                     | jobs (stage 1 + 2)            | s/job | peak    | device                    | limit |
  | TGT (N 1500)            | 44 cells x 4 + 4 (REL 4-7)    | 167   | 675 MB  | local, 4 workers, nice 10 | 15 GB |
  | KA (N 400)              | 39 x 8 + 8 + 1                | 22    | 148 MB  | same                      | same  |
  | SA1 (N 1000)            | 39 x 8 + 8 + 1                | 27    | 342 MB  | same                      | same  |
  | A400 (designs a, a, b, c)| 39 x 8 + 8 + 16 + 1 (+ <= 38 x 8)| 62 | 172 MB | same                      | same  |
  PROJECTION: stage 1 about 66,000 core-seconds, 4.6 h wall at 4 workers (x1.2: 5.5 h); stage 2 at most 20,300
  core-seconds (1.4 h). Peak 4 x 675 MB = 2.7 GB. Records about 30 MB. Launched detached (setsid nohup), with a tracked
  watcher (pgrep loop, sleep 120, timeout 7200000, restarted at its limit until the job ends); resumable from the
  per-job records (clone_lab). Per-seed records stay in LDA_SCRATCH_DIR/row400/ (the session's scratch); aggregates
  only in diag/out/row400/ (report.json, report.md).

    LDA_SCRATCH_DIR=<scratch> python3 diag/row400_separability.py catalogue | setup | go [hours] | report

AMENDMENT 1 (24 Nov 2026; plumbing, committed before any result is read). WHAT WAS SEEN FIRST: a plumbing probe ran the
seed-0 jobs of DEFNULL, REL and ERQ on KA, SA1 and A400 (9 jobs, records kept and reused by the run); only their ok
flags were looked at (all ok). The full run was then launched from a worktree at the registration commit. What
changes: report() also writes diag/out/row400/report.md (write_md: the classes, every rival's verdict line, the
separating-power table rival x target, the (c) disclosures, the pooled SP, the provisional list), formatting only; no
rule, threshold, verdict string, seed or readout changes.

AMENDMENT 2 (24 Nov 2026; plumbing, committed before any result is read). WHAT WAS SEEN FIRST: the run's job lines (ok
flags and seconds) up to the TGT jobs of PNF, SAV, INTF, V7F, which failed at once (0.1-0.3 s); no record or statistic
was opened. Causes, found by reading world.py and one import check, not by any readout: (i) world.py's _g9_init raises
"G9 is built on the one-store decay without the memory rivals" when MEM_FLOOR, MEM_INTF or MEM_SAV is set, and G9 1 is
in the release base, so memory/power-no-floor, memory/storage-retrieval and memory/interference cannot run on the base
on any readout. They read "UNSORTED: NOT EXPRESSIBLE ON THE BASE (world.py _g9_init refuses the memory rivals under G9,
which the release base sets)" in place of the generic failed-job line. (ii) The targets readout passes a spec's set
through OVERRIDE as repr(), so a string constant arrives quoted ("'v7f'") and the readout's took-assert fails:
spacing/v7f-deficient-processing and spacing/forgetting-only (SPACE_RULE "v7f", "none") get two new TGT specs, TV7Fo
and TFONLYo, carrying SPACE_RULE through the spec's `override` list (world.apply_overrides, the world's own path, which
keeps a str unquoted) and the other constants through `set`; their TGT values are read from these. Their KA, SA1 and
A400 jobs set SPACE_RULE by setattr and are unchanged. Nothing else changes.

AMENDMENT 3 (24 Nov 2026; plumbing, committed before any result is read). WHAT WAS SEEN FIRST: every job finished (job
lines: the three memory rivals refused on every readout as amendment 2 says; TV7F and TFONLY failed as before; TV7Fo and
TFONLYo ran; stage 2 ran on 32 cells, the list go printed). The first `report` stopped at an import (floor FT: no module
targets_files, which lives in model/ and was not on the path) before printing anything. What changes: floor() puts
model/ on the path for that import. Nothing else.

ADDENDUM 1 (24 Nov 2026; AFTER THE REGISTERED READ, committed before any of its runs; reported beside the registered
classes, never in place of them). WHAT HAD BEEN SEEN: the full registered report (report.json, report.md): FLOOR PASS;
22 run rivals read (c?) ADVICE NOT SETTLED, every one at E7 alone (E7's paired SE about .019-.021 at 16 seeds against
the .0167 that FR needs; the deranged control's E7 SE .032 at 8); 6 read (b), 1 (c), 3 (a) by run. The registered
classes stand as read. The addendum asks whether E7 resolves at all 31 spent seeds. For every cell whose advice was NOT
SETTLED, A400 also runs on the remaining spent seeds A15 = 17-31 (with REL), giving 31 paired seeds. At 31 seeds, per
comparison that failed FR: CANDIDATE31 when |z| >= 4 and (|D| >= .05 or the classes differ); FR31 when 3 SE <= .05.
Advice31: CHANGES31 if a CANDIDATE31 exists (no seeds remain to confirm it: disclosed as unconfirmed); NO CHANGE31 if
FR31 holds on every comparison that failed FR and no CANDIDATE31; else STILL NOT SETTLED. Class31 by the registered
precedence with Advice31 in place of the advice verdict. Printed as "ROW 400 ADDENDUM 1 <rival>: <class line>".
Compute: up to 22 cells + REL x 15 seeds x 62 s, about 1.6 h wall at 4 workers.

AMENDMENT 4 (24 Nov 2026; formatting of the committed output, after the registered read). In report.json's `origin`
lists, a register is named only when its file is in this repository (or is the audit itself); any other register reads
"a register outside this repository", so the committed aggregate names no file outside it. No number, class or verdict
changes; the report is re-run (deterministic: every bootstrap is seeded).
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import ast  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import re  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402,E702
REPO = layout.repo(WM)
sys.path.insert(0, str(WM))
import release_base as RB  # noqa: E402
sys.path.remove(str(WM))
sys.path.insert(0, str(HERE))
import rival_score as RS  # noqa: E402
sys.path.insert(0, str(WM / "lab"))
from clone_lab import Readout  # noqa: E402
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402

REL = dict(RB.REL)
ROOT = _paths.scratch_root() / "row400"
OUT = HERE / "out" / "row400"
AUDIT_YAML = Path(os.environ["ROW400_AUDIT_YAML"]) if os.environ.get("ROW400_AUDIT_YAML") else None
SCREEN_TABLE = HERE / "out" / "rival-screen" / "table.md"
TGT_FILES = [f"{layout.MODEL_REL}/{f}" for f in ("targets_files.py", "targets.yaml", "targets-2.yaml", "targets-3.yaml")]
SELF_FILE = [f"{layout.MODEL_REL}/diag/row400_separability.py"]

TS = (0, 1, 2, 3)
TS_CTRL = (4, 5, 6, 7)
S8 = tuple(range(8))
C8 = (8, 9, 10, 11, 13, 14, 15, 16)
ADV = ["E1", "E2", "E3", "E6", "E7", "E8", "E9"]
MARGIN, K_MOVE, K_CAND = 0.05, 3.0, 4.0
NBOOT, BOOT_SEED = 2000, 400
PROV_KEYS = {"Q_RUN", "SKIP_PAV", "NOTICE_K", "Q_AB", "BEL_SKIP", "NOTICE_0"}

# rival id -> (cell name, constants). Values: diag/rival_screen.py's settings (the audit's), mechanisms.yaml switches.
RUN = {
    "coupling/no-intrinsic-growth": ("NIG", {"R_INTRINSIC": 0.0}),
    "effort/no-rate-drift": ("NRD", {"DRIFT_SD": 0.0}),
    "effort/short-day-state": ("SDS", {"STATE_HL_SHORT": 0.3}),
    "load/extraneous-design": ("EXT", {"EXT_ALL_ROUTES": 1}),
    "memory/power-no-floor": ("PNF", {"MEM_FLOOR": 2, "MEM_C": 1.0}),
    "memory/storage-retrieval": ("SAV", {"MEM_SAV": 1, "SAV_K": 1.0}),
    "memory/interference": ("INTF", {"MEM_INTF": 1, "INTF_WG": 1.0}),
    "spacing/v7f-deficient-processing": ("V7F", {"SPACE_RULE": "v7f", "SP_G": 0.15, "SP_T": 10.0}),
    "spacing/m1f-failure-as-study": ("M1F", {"M1F": 1, "EPS_F": 0.15}),
    "spacing/forgetting-only": ("FONLY", {"SPACE_RULE": "none"}),
    "item-memory/none": ("NOIM", {"MEM_FAST": 0.0, "MEM_DUR": 0.0}),
    "item-memory/persistent-recall-state": ("RPER", {"RESP_PERSIST": 1}),
    "response/common-rate": ("RCOM", {"RATE_COMMON": 1}),
    "observation/2pl-items": ("O2PL", {"OBS_2PL": 1}),
    "lesson/curriculum-ceiling": ("CURR", {"CURRIC_LESSON": 1}),
    "chunking/none": ("NOCH", {"DISC_H0": 0.0}),
    "transfer/no-span": ("NSPAN", {"NOTICE_0": 50.0}),
    "discrimination/spacing-only": ("DSO", {"DISC_G": 0.0}),  # the 1.0 form (IL_D1 0) only; on the D0063 base see emulator/ensemble_switches.py SWITCHES_D1
    "discrimination/none": ("DNONE", {"SIM_MAX": 0.0}),
    "known-state/logistic-only": ("KLOG", {"USE_KNOWN": 0}),
    "familiarity/none": ("NOFAM", {"FAM_REC": 0.0}),
    "options/misconception-only": ("MISO", {"USE_ELIM": 0}),
    "goals/no-harvest-link": ("NHARV", {"HARV_WA": 0.0, "HARV_PAP": 0.0, "HARV_MAP": 0.0}),
    "gaming/hard-item": ("GHARD", {"GAME_HARD": 1.0}),
    "attribution/error-run-quitting": ("ERQ", {"Q_AB": 0.0, "Q_RUN": 0.161}),
    "belonging/standing-only": ("BSO", {"BS_TEACH": 0.0, "BS_PEER": 0.0, "BS_STEREO": 0.0}),
    "belonging/none": ("BNONE", {"BEL_SKIP": 0.0, "PROT_K": 0.0}),
    "peers/teacher-only": ("PTO", {"PEER_SHARE": 0.0}),
    "discussion/confidence-only": ("DCO", {"ARG": 0.0}),
    "parental/none": ("PNONE", {"PARENT_HELP": 0.0}),
    "summer/use": ("SUSE", {"SUMMER_USE": 1}),
    "belonging-identity/ae-goal-at-source-size": ("AESRC", {"AE_SRC": 1}),
    "belonging-identity/ae-goal-general": ("AEPAP", {"AE_PAP": 1}),
    "belonging-identity/ae-interest": ("AEINT", {"AE_INT": 1}),
    "belonging-identity/ae-efficacy": ("AEEFF", {"AE_EFF": 1}),
    "belonging-identity/ae-autonomy-support": ("AEAUT", {"AE_AUT": 1}),
    "peer-help-networks/explain-competence-rate": ("EXPR", {"EXPLAIN_PROB": 1}),
    "mechanism_map/R231": ("R231", {"R231": 1}),
    # TGT-ONLY (V8F / V8E2 are off in the release base)
    "value/R1-slow-consolidation": ("VR1", {"V8F_AF": 2, "V8F_HA": 36.0}),
    "value/R3-realism-rises": ("VR3", {"V8F_AF": 4, "V8F_SIG_NU": 0.036}),
    "self-concept/general-factor-noise": ("GFN", {"V8E2_A": 0.0, "V8E2_C": 0.0}),
    "self-concept/suppression-artefact": ("SUPPR", {"V8E2_A": 0.0, "V8E2_C": 0.0, "KAPPA_SELF": 0.0,
                                                    "KAPPA_NEAR": 0.0, "SC_A": 0.0, "SC_C": 0.0}),
}
TGT_ONLY = {"VR1", "VR3", "GFN", "SUPPR"}
TGT_STR = {"V7F": "V7Fo", "FONLY": "FONLYo"}  # Amendment 2: TGT specs carrying SPACE_RULE through `override`
G9_REFUSED = {"PNF", "SAV", "INTF"}  # Amendment 2
G9_WHY = "NOT EXPRESSIBLE ON THE BASE (world.py _g9_init refuses the memory rivals under G9, which the release base sets)"
TGT_ONLY_WHY = "the mechanism it is a form of (V8F / V8E2) is off in the release base's advice and battery"
PLANTS = {"DEFNULL": {"GAMMA_R": 0.5}, "PL_ADV": {"R188_NOHALF": 0}, "PL_SEP": {"GAMMA_R": 2.7}}
BY_CONSTRUCTION = {  # rival id -> why its advice class is (a) by construction (not run)
    "value/R4-reliability": "a reading of a simulator statistic; the world is unchanged",
    "peers/nominations-not-help": "a reading of a simulator statistic; the world is unchanged",
    "summer/measurement-artefact": "a reading of a simulator statistic; the world is unchanged",
    "estimation/low-dimensional-state": "a form of the state estimation model; the world is unchanged",
    "estimation/per-learner-dynamics": "a form of the state estimation model; the world is unchanged",
    "estimation/nonlinear-link": "a form of the state estimation model; the world is unchanged",
    "estimation/class-prior": "a form of the state estimation model; the world is unchanged",
    "estimation/within-task-observations": "a form of the state estimation model; the world is unchanged",
}
CLOSED = {
    "value/R0-status-quo": "IS THE BASE (rival screen)",
    "attribution/mindset-mediator": "IS THE BASE (rival screen; 'this is the current form')",
    "task-class-rich-tasks/occasion-instability": "ABSORBED INTO THE FORM 20 Nov (row 263; OCC_SD in REL)",
    "peer-help-networks/explain-goal-gate": "the current form, kept as a named rival (mechanisms.yaml)",
}
GROUPS = {  # targets sharing a primary source (the pooling model's correlated errors)
    "Fang2018": ["BF1_context", "BF2_ratio"], "Marsh2015": ["DC1_near", "DC4_near_minus_far"],
    "VanYperen2014": ["G1R_map", "G1R_pap", "G1R_pav"], "Wood1999": ["H1_bottom", "H1_top"],
    "Moller2009": ["P2_self_concept"], "Wu2021": ["RE1", "RE2"], "Marsh2024": ["RE4_coef", "RE4_r"],
    "Paschke2025": ["V8E6_VS6_within_ar", "V8E_r_value_beta", "V8E_stab_value", "V8F_EY4_within_r"],
    "Lazarides2019": ["V8E_C2_class_support", "V8E_r_P_value_within_a70"],
    "GaronCarrier2016": ["V8E_ach_to_value", "V8E_r_value_pre"], "Putwain2019": ["V8E2_r_sc_pre", "V8E4_PF2_value_direct"],
    "Eklof2008": ["V8F_TE1_r_effort_score", "V8F_TE3_effort_given_sc"], "Kalyuga2001": ["B6_novice", "B6_reversal"],
}
NO_POOL = {"P2-SC"}  # the same estimand as P2_self_concept ("as P2_self_concept")


# ------------------------------------------------------------------------------------------------ the rival list
def _yaml(p):
    import yaml
    return yaml.safe_load(Path(p).read_text())


def screen_states() -> dict:
    out = {}
    if SCREEN_TABLE.exists():
        for ln in SCREEN_TABLE.read_text().splitlines():
            m = re.match(r"\| \d+ \| `([^`]+)` \| ([^|]+) \|", ln)
            if m:
                out[m.group(1)] = m.group(2).strip()
    return out


def catalogue() -> list:
    """Every rival in the four records, merged, with its run cell or the reason it is not run."""
    assert AUDIT_YAML is not None and AUDIT_YAML.exists(), "set ROW400_AUDIT_YAML to the frozen rival_audit.yaml"
    aud = _yaml(AUDIT_YAML)
    gaps = aud["gaps"]
    pieces = aud["pieces"]
    mech = _yaml(WM / "mechanisms.yaml")["mechanisms"]
    mitems = mech.items() if isinstance(mech, dict) else [(x["id"], x) for x in mech]
    mmap = _yaml(WM / "mechanism_map.yaml")["constants"]
    states = screen_states()
    rows, by_reg = [], {}
    for r in aud["rivals"]:
        gl = sorted({pieces[n["piece"]].get("gap") for n in r.get("needs", []) if pieces.get(n["piece"], {}).get("status") == "ABSENT"} - {None})
        ca = [str(gaps[g].get("changes_advice")) for g in gl]
        row = {"id": r["id"], "origin": ["rival_audit.yaml"] + list(r.get("registers", [])), "mechanism": r.get("mechanism"),
               "audit_class": r.get("class"), "claim": r.get("claim", ""), "screen_state": states.get(r["id"]),
               "gaps": gl, "gap_changes_advice": ca, "target_sees_it": (r.get("prediction") or {}).get("target_sees_it"),
               "targets_named": (r.get("prediction") or {}).get("targets", [])}
        rows.append(row)
        for g in r.get("registers", []):
            by_reg[g] = row
    for mid, v in mitems:
        for i, r in enumerate(v.get("rivals") or []):
            key = f"mechanisms.yaml {mid} rivals[{i}]"
            nm = str(r.get("id") or r.get("name") or i)
            if key in by_reg:
                continue
            slug = re.sub(r"[^a-z0-9]+", "-", nm.lower()).strip("-")
            hit = [x for x in rows if x["id"].split("/")[-1].endswith(slug)]
            if hit:
                hit[0]["origin"].append(key)
                continue
            rows.append({"id": f"{mid}/{slug}", "origin": [key], "mechanism": mid, "audit_class": None,
                         "claim": str(r.get("mechanism", "")), "screen_state": None, "gaps": [], "gap_changes_advice": [],
                         "target_sees_it": None, "targets_named": [], "switch_text": r.get("switch")})
    known_consts = {k for rid, (_, st) in RUN.items() if not rid.startswith("mechanism_map/") for k in st}
    for k, v in mmap.items():
        s = f"{v.get('reason', '')} {v.get('note', '')}"
        if "rival" not in s.lower():
            continue
        if k in known_consts or k.endswith(("_W", "_SD_REF", "_SCALE")) or k in ("MEM_C", "SAV_K", "INTF_WG", "R231_G", "R231_C0"):
            continue
        rid = "mechanism_map/" + k
        if not any(x["id"] == rid for x in rows):
            rows.append({"id": rid, "origin": ["mechanism_map.yaml constants." + k], "mechanism": v.get("owner"),
                         "audit_class": None, "claim": s.strip(), "screen_state": None, "gaps": [],
                         "gap_changes_advice": [], "target_sees_it": None, "targets_named": []})
    for rid, (cell, st) in RUN.items():
        if not any(x["id"] == rid for x in rows):
            raise SystemExit(f"RUN names {rid}, which no record lists")
    for x in rows:
        rid = x["id"]
        if rid in CLOSED:
            x["status"], x["why"] = "CLOSED", CLOSED[rid]
        elif rid in RUN:
            cell, st = RUN[rid]
            if all(REL.get(k) == v for k, v in st.items()):
                x["status"], x["why"] = "CLOSED", "every switch value is in release_base.REL"
            else:
                x["status"], x["cell"], x["set"] = ("TGT-ONLY" if cell in TGT_ONLY else "RUN"), cell, st
        elif rid in BY_CONSTRUCTION:
            x["status"], x["why"] = "BY CONSTRUCTION", BY_CONSTRUCTION[rid]
        else:
            x["status"] = "NO SWITCH"
            x["why"] = ("an import-time environment selector (v7a), not settable per job" if rid == "mechanism_map/RIVAL"
                        else f"audit class {x['audit_class']}: an equation change world.py carries no switch for" if x["audit_class"] == "B"
                        else f"audit class {x['audit_class']}: needs a piece world.py lacks" if x["audit_class"] in ("C", "D")
                        else "no world switch at HEAD")
            ca = x["gap_changes_advice"]
            x["lean"] = ("(c) candidate" if "yes" in ca and x["target_sees_it"] == "no"
                         else "(a) lean" if ca and all(c == "no" for c in ca) else "unsorted")
        x["provisional"] = bool((set(x.get("set", {})) & PROV_KEYS) or
                                (x["status"] == "NO SWITCH" and re.search(r"quit|skip|notic", f"{rid} {x['claim']}", re.I)))
    return rows


# ------------------------------------------------------------------------------------------------ job side
def adv_readout(root, spec, seed, params):
    """row 403b's rb_readout (part e19), recording each rival constant's value at every design-world install."""
    import quit_curve as QC
    import row403b_open_cells as R403B
    keys = sorted(k for k in spec.get("set", {}) if k not in REL)
    took = []
    _sw = QC._set_world

    def set_world(W_, sets, defaults):
        _sw(W_, sets, defaults)
        took.append({"vals": {k: getattr(W_, k) for k in keys}, "design_sets": sorted(k for k in keys if k in sets
                                                                                       and sets[k] != spec["set"][k])})

    QC._set_world = set_world
    r = R403B.rb_readout(root, spec, seed, params)
    r["stats"]["rival_took"] = took
    return r


A400 = Readout.custom("row400_separability:adv_readout", {"part": "e19"}, name="r400-e19")


# ------------------------------------------------------------------------------------------------ parent side
def _r408():
    import row408_constant_rivals as R408
    R408.SCR, R408.KEEP = ROOT / "lab", ROOT / "records"
    R408.RO["A400"] = A400
    return R408


def cells() -> dict:
    out = {"REL": {}}
    out.update({c: dict(st) for _, (c, st) in RUN.items()})
    out.update({k: dict(v) for k, v in PLANTS.items()})
    return out


def specs() -> dict:
    R408 = _r408()
    on = R408.R403B.on_base_spec
    sp = {}
    for nm, st in cells().items():
        if nm not in TGT_ONLY:
            sp[nm] = on({"set": dict(st)})
        sp["T" + nm] = {"set": {**REL, **st}}
    for c, tc in TGT_STR.items():  # Amendment 2
        st = {k: v for k, v in cells()[c].items() if not isinstance(v, str)}
        sp["T" + tc] = {"set": {**REL, **st}, "override": [f"{k}={v}" for k, v in cells()[c].items() if isinstance(v, str)]}
    return sp


def lab():
    R408 = _r408()
    return R408.Lab(ROOT / "lab", keep=ROOT / "records")


def setup():
    R408 = _r408()
    L = lab()
    if not L.meta_path.exists():
        sha = L.freeze(extra_files=R408.SA1_FILES + TGT_FILES + SELF_FILE)
        print("clone at", sha, "in", L.dir, flush=True)
    for k, v in specs().items():
        L.add_spec(k, v)


def J(L, kind, cell, seeds):
    R408 = _r408()
    return R408.J(L, kind, cell, seeds)


def stage1_jobs(L):
    jobs = []
    run_cells = [c for _, (c, _st) in RUN.items()]
    for c in ["REL"] + run_cells + ["PL_SEP"]:
        jobs += J(L, "TGT", c, TS)
    jobs += J(L, "TGT", "REL", TS_CTRL)
    for tc in TGT_STR.values():  # Amendment 2
        jobs += J(L, "TGT", tc, TS)
    for c in ["REL"] + [c for c in run_cells if c not in TGT_ONLY]:
        jobs += J(L, "A400", c, S8) + J(L, "KA", c, S8) + J(L, "SA1", c, S8)
    jobs += J(L, "A400", "REL", C8) + J(L, "KA", "REL", C8) + J(L, "SA1", "REL", C8)
    jobs += J(L, "A400", "PL_ADV", S8 + C8)
    for kind in ("TGT", "KA", "SA1", "A400"):
        jobs += J(L, kind, "DEFNULL", (0,))
    return jobs


def _run(L, jobs, deadline):
    r = L.run(jobs, workers=int(os.environ.get("R400_WORKERS", "4")), deadline=deadline, nice=10)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    return r


def go(hours):
    deadline = time.time() + float(hours) * 3600
    setup()
    L = lab()
    r = _run(L, stage1_jobs(L), deadline)
    if r["left"]:
        return print("chunk ended; run go again", flush=True)
    st2 = stage2_cells(L)
    print("stage 2 cells:", st2, flush=True)
    jobs = []
    for c in st2:
        jobs += J(L, "A400", c, C8)
    r = _run(L, jobs, deadline)
    if r["left"]:
        return print("chunk ended; run go again", flush=True)
    print("all runs done; run report", flush=True)


def _load(L, kind, cell, seeds):
    R408 = _r408()
    x = L.load(R408.RO[kind], "edit", R408._sn(kind, cell), seeds, strict=True)
    return sorted(x, key=lambda r: r["seed"])


def _complete(recs, seeds):
    return [r["seed"] for r in recs] == list(seeds)


# ------------------------------------------------------------------------------------------------ advice
def _ms(v):
    import numpy as np
    v = np.asarray(v, float)
    return float(v.mean()), (float(v.std(ddof=1) / math.sqrt(len(v))) if len(v) > 1 else 0.0)


def _label(gs):
    import row108_advice as R108
    s = R108.summarise(list(gs), list(gs))
    return s["primary"]["label"], s["primary"]["settled"]


def _comp(recs, c):
    return [r["stats"]["comp"][c]["g"] for r in recs]


def adv_cells(base, riv):
    """Per comparison: paired D, SE, z, both labels; base and riv are record lists on the same seeds (or deranged)."""
    import numpy as np
    out = {}
    for c in ADV:
        gb, gr = np.asarray(_comp(base, c), float), np.asarray(_comp(riv, c), float)
        d = gr - gb
        m, se = _ms(d)
        lb, sb = _label(gb)
        lr, sr = _label(gr)
        cls_change = bool(sb and sr and lb != lr)
        z = m / se if se > 0 else (0.0 if m == 0 else math.copysign(math.inf, m))
        out[c] = {"D": m, "se": se, "z": z, "base": lb, "rival": lr, "class_change": cls_change,
                  "candidate": bool(abs(z) >= K_CAND and (abs(m) >= MARGIN or cls_change)), "FR": bool(3 * se <= MARGIN),
                  "identical": bool(np.array_equal(gb, gr))}
    return out


def stage2_cells(L) -> list:
    rel = _load(L, "A400", "REL", S8)
    out = []
    for _, (c, _st) in RUN.items():
        if c in TGT_ONLY:
            continue
        rv = _load(L, "A400", c, S8)
        if not (_complete(rel, S8) and _complete(rv, S8)):
            continue
        a = adv_cells(rel, rv)
        if any(v["candidate"] or not v["FR"] for v in a.values()):
            out.append(c)
    return out


def advice(L, cell):
    """Row 195's rule for one cell: CHANGES, NO CHANGE or NOT SETTLED, with the cells."""
    rel8, rv8 = _load(L, "A400", "REL", S8), _load(L, "A400", cell, S8)
    if not (_complete(rel8, S8) and _complete(rv8, S8)):
        return {"verdict": "NOT RUN", "why": "advice records missing (a job failed)"}
    s = adv_cells(rel8, rv8)
    relc, rvc = _load(L, "A400", "REL", C8), _load(L, "A400", cell, C8)
    have_c = _complete(relc, C8) and _complete(rvc, C8)
    conf, frs = {}, {}
    if have_c:
        cc = adv_cells(relc, rvc)
        s16 = adv_cells(rel8 + relc, rv8 + rvc)
    for c, v in s.items():
        if v["candidate"]:
            if have_c:
                w = cc[c]
                ok = (math.copysign(1, w["D"]) == math.copysign(1, v["D"]) and abs(w["D"]) >= 3 * w["se"]
                      and (abs(w["D"]) >= MARGIN or w["class_change"]))
                conf[c] = {"confirmed": bool(ok), "C8": w}
            else:
                conf[c] = {"confirmed": False, "C8": None, "why": "confirmation seeds not run"}
        frs[c] = v["FR"] or (have_c and s16[c]["FR"])
    confirmed = [c for c, v in conf.items() if v["confirmed"]]
    if confirmed:
        verdict = "CHANGES"
    elif all(frs.values()):
        verdict = "NO CHANGE"
    else:
        verdict = "NOT SETTLED"
    return {"verdict": verdict, "S8": s, "confirm": conf, "FR": frs, "confirmed": confirmed,
            "not_resolved": [c for c, v in frs.items() if not v], "S16": s16 if have_c else None}


# ------------------------------------------------------------------------------------------------ targets
def fit_bands() -> dict:
    fc = json.loads((WM / "emulator" / "fit-config.json").read_text())
    return {k: tuple(v["band_last_registration"]) for k, v in fc["rows"].items() if v.get("band_last_registration")}


def target_set() -> dict:
    R408 = _r408()
    T0 = R408.targets()
    T = {k: T0[k] for k in list(R408.KA_SCORED) + ["SA1"]}
    for k, (lo, hi) in fit_bands().items():
        T[k] = RS.band_target(lo, hi, f"{k} band [{lo}, {hi}] (fit-config band_last_registration), +-2 sigma")
    return T


def values(L, cell, ka_seeds=S8, t_seeds=TS, tcell=None):
    """Per-seed values of every target for one cell (None where a readout was not run or a value undefined)."""
    import row55_release_base as R55
    import row267_session_carry as R267C
    R408 = _r408()
    v = {}
    if cell not in TGT_ONLY:
        ka = _load(L, "KA", cell, ka_seeds)
        if _complete(ka, ka_seeds):
            for nm, (cid, d, x, y, key, grp) in R408.KA_SCORED.items():
                v[nm] = [rw["g"] for rw in R55.per_seed_contrast(ka, d, x, y, key, grp)]
        sa = _load(L, "SA1", cell, ka_seeds)
        if _complete(sa, ka_seeds):
            v["SA1"] = [r["g"] for r in R267C.per_seed(sa, "SA1rel")]
    tg = _load(L, "TGT", tcell or cell, t_seeds)
    if _complete(tg, t_seeds):
        for k in fit_bands():
            xs = [r["stats"].get(k) for r in tg]
            v[k] = xs if all(x is not None and math.isfinite(x) for x in xs) else None
    return v


def sep(vb, vr, T):
    """Per target: Delta, SE, SP, moves, separable, toward/away."""
    import numpy as np
    out = {}
    for t, tg in T.items():
        a, b = vb.get(t), vr.get(t)
        if a is None or b is None:
            out[t] = {"defined": False}
            continue
        a, b = np.asarray(a, float), np.asarray(b, float)
        d = b - a
        m, se = _ms(d)
        sp = abs(m) / tg.sigma
        zb, zr = (a.mean() - tg.mu) / tg.sigma, (b.mean() - tg.mu) / tg.sigma
        mv = abs(m) >= K_MOVE * se if se > 0 else m != 0
        out[t] = {"defined": True, "Delta": m, "se": se, "SP": sp, "moves": bool(mv), "moves2": bool(abs(m) >= 2 * se if se > 0 else m != 0),
                  "separable": bool(mv and sp > 1), "dir": ("TOWARD" if abs(zr) < abs(zb) else "AWAY" if abs(zr) > abs(zb) else "SAME"),
                  "z_base": float(zb), "z_rival": float(zr), "identical": bool(np.array_equal(a, b))}
    return out


def _group_of(t):
    for g, ks in GROUPS.items():
        if t in ks:
            return g
    return None


def pooled(sp_rows, T, rho):
    import numpy as np
    ks = [t for t, r in sp_rows.items() if r.get("defined") and r["moves2"] and r["SP"] <= 1 and t not in NO_POOL]
    if len(ks) < 2:
        return {"targets": ks, "SP": None}
    d = np.array([sp_rows[t]["Delta"] for t in ks])
    s = np.array([T[t].sigma for t in ks])
    S = np.diag(s ** 2 + np.array([sp_rows[t]["se"] ** 2 for t in ks]))
    for i, a in enumerate(ks):
        for j, b in enumerate(ks):
            if i != j and _group_of(a) and _group_of(a) == _group_of(b):
                S[i, j] = rho * s[i] * s[j]
    return {"targets": ks, "SP": float(math.sqrt(d @ np.linalg.solve(S, d)))}


def score_beside(vb, vr, T, keys):
    vals = {"REL": {t: vb[t] for t in keys}, "RIV": {t: vr[t] for t in keys}}
    r = RS.score({"BASE": ["REL"], "RIVAL": ["RIV"]}, vals, {t: T[t] for t in keys}, n_boot=NBOOT, seed=BOOT_SEED)
    return {"top": r["top"], "posterior_rival": r["families"]["RIVAL"]["posterior"], "p_top_rival": r["families"]["RIVAL"]["p_top"],
            "adequate_top": r["adequate"], "misses_top": r["families"][r["top"]]["best_cell_misses"]}


# ------------------------------------------------------------------------------------------------ floor
def digests(L, cell):
    out = {}
    for kind in ("TGT", "KA", "SA1", "A400"):
        x = _load(L, kind, cell, (0,))
        out[kind] = x[0]["digest"] if x else None
    return out


def floor(L, T):
    import numpy as np
    res, ok = {}, {}
    st = RS.selftest()
    res["FS"], ok["FS"] = st, bool(st["pass"])
    dn, dr = digests(L, "DEFNULL"), digests(L, "REL")
    res["F0"] = {k: dn[k] is not None and dn[k] == dr[k] for k in dn}
    ok["F0"] = all(res["F0"].values())
    bad, masked = [], {}
    sys.path.insert(0, str(WM))  # Amendment 3
    import targets_files as TF
    sys.path.remove(str(WM))
    roles = {e["key"]: e.get("role") for e in TF.load()["entries"]}
    for _, (c, stt) in list(RUN.items()) + [(None, ("REL", {}))]:
        if c in TGT_ONLY:
            continue
        for r in _load(L, "A400", c, S8 + C8):
            if r["stats"].get("base_kind") != "rel":
                bad.append(f"{c} s{r['seed']} base_kind {r['stats'].get('base_kind')}")
            for t in r["stats"].get("rival_took", []):
                for k, val in t["vals"].items():
                    if k in t["design_sets"]:
                        masked[f"{c}:{k}"] = masked.get(f"{c}:{k}", 0) + 1
                    elif val != type(val)(stt[k]):
                        bad.append(f"{c} s{r['seed']} {k}={val}")
    nonrole = [k for k in fit_bands() if roles.get(k) != "tuned"]
    res["FT"] = {"bad": bad[:20], "n_bad": len(bad), "masked_installs": masked, "non_tuned_targets": nonrole}
    ok["FT"] = not bad and not nonrole
    a = advice(L, "PL_ADV")
    hit = [c for c in a.get("confirmed", []) if c in ("E6", "E7") and a["S8"][c]["D"] < 0]
    res["FA"] = {"verdict": a["verdict"], "confirmed": a.get("confirmed"), "E6": a.get("S8", {}).get("E6"),
                 "E7": a.get("S8", {}).get("E7")}
    ok["FA"] = a["verdict"] == "CHANGES" and bool(hit)
    relS, relC = _load(L, "A400", "REL", S8), _load(L, "A400", "REL", C8)
    dc = adv_cells(relS, relC) if _complete(relS, S8) and _complete(relC, C8) else None
    vb = values(L, "REL")
    vc = values(L, "REL", ka_seeds=C8, t_seeds=TS_CTRL)
    sc = sep(vb, vc, T)
    nsep = [t for t, r in sc.items() if r.get("separable")]
    res["FD"] = {"advice": dc, "candidates": [c for c, v in (dc or {}).items() if v["candidate"]], "separable": nsep,
                 "max_SP": max((r["SP"] for r in sc.values() if r.get("defined")), default=None)}
    ok["FD"] = dc is not None and not res["FD"]["candidates"] and len(nsep) <= 1
    vp = values(L, "PL_SEP", tcell="PL_SEP")
    hb = sep({"H1_bottom": vb.get("H1_bottom")}, {"H1_bottom": vp.get("H1_bottom")}, {"H1_bottom": T["H1_bottom"]})["H1_bottom"]
    synth_ok = True
    for t, tg in T.items():
        if vb.get(t) is None:
            continue
        for k in (0.5, 1.5):
            r = sep({t: vb[t]}, {t: list(np.asarray(vb[t], float) + k * tg.sigma)}, {t: tg})[t]
            synth_ok &= abs(r["SP"] - k) < 1e-9 and r["separable"] == (k > 1)
    res["FP"] = {"H1_bottom": hb, "synthetic": synth_ok}
    ok["FP"] = bool(hb.get("defined") and hb["moves"] and hb["Delta"] > 0 and synth_ok)
    keys = [t for t in T if vb.get(t) is not None]
    vals = {"REL": {t: vb[t] for t in keys}}
    vals.update(RS.plant_family(vals, {t: T[t] for t in keys}, "REL"))
    pr = RS.score({"BASE": ["REL"], "PLANT": ["PLANT"]}, vals, {t: T[t] for t in keys}, n_boot=500, seed=BOOT_SEED)
    res["FW"] = {"top": pr["top"], "posterior": pr["families"]["PLANT"]["posterior"], "p_top": pr["families"]["PLANT"]["p_top"]}
    ok["FW"] = pr["top"] == "PLANT" and res["FW"]["posterior"] >= .5 and res["FW"]["p_top"] >= .8
    res["ok"] = ok
    res["verdict"] = ("ROW 400: FLOOR PASS" if all(ok.values()) else
                      "ROW 400: FLOOR FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")")
    return res


# ------------------------------------------------------------------------------------------------ report
def _fmt(x, p=3):
    return "NA" if x is None else f"{x:+.{p}f}"


def classify(L, row, T, vb):
    c = row["cell"]
    if c in G9_REFUSED:  # Amendment 2
        return {"class": "UNSORTED", "line": f"UNSORTED: {G9_WHY}", "sep": {}}
    vr = values(L, c, tcell=TGT_STR.get(c))
    sp = sep(vb, vr, T)
    defined = {t: r for t, r in sp.items() if r.get("defined")}
    if defined and all(r["identical"] for r in defined.values()):
        a_id = True
        if c not in TGT_ONLY:
            a8 = adv_cells(_load(L, "A400", "REL", S8), _load(L, "A400", c, S8))
            a_id = all(v["identical"] for v in a8.values())
        if a_id:
            return {"class": "UNSORTED", "line": "UNSORTED: THE SWITCH DOES NOT REACH THE BASE", "sep": sp}
    seps = sorted([t for t, r in defined.items() if r["separable"]], key=lambda t: -defined[t]["SP"])
    mx = max(defined, key=lambda t: defined[t]["SP"]) if defined else None
    mxs = (f"max SP {defined[mx]['SP']:.2f} at {mx} ({'moves' if defined[mx]['moves'] else 'does not move'})" if mx else "no target defined")
    adv = {"verdict": "BY CONSTRUCTION"} if c in TGT_ONLY else advice(L, c)
    pools = {str(rho): pooled(sp, T, rho) for rho in (0.0, 0.5, 0.9)}
    pool_cand = (not seps and pools["0.5"]["SP"] is not None and pools["0.5"]["SP"] > 1)
    keys = [t for t, r in defined.items() if r["moves"]] or list(defined)
    try:
        sb = score_beside(vb, vr, T, keys)
    except Exception as e:  # beside only
        sb = {"error": str(e)}
    if adv["verdict"] == "BY CONSTRUCTION":
        cls, line = "a", f"(a) DOES NOT CHANGE THE ADVICE BY CONSTRUCTION: {TGT_ONLY_WHY}; {mxs}"
    elif adv["verdict"] == "NO CHANGE":
        cls, line = "a", f"(a) DOES NOT CHANGE THE ADVICE; {mxs}"
    elif adv["verdict"] == "NOT RUN":
        cls, line = "UNSORTED", f"UNSORTED: {adv['why']}"
    else:
        if adv["verdict"] == "CHANGES":
            ad = "; ".join(f"{e}: D {_fmt(adv['S8'][e]['D'])} (SE {adv['S8'][e]['se']:.3f}), {adv['S8'][e]['base']} -> "
                           f"{adv['S8'][e]['rival']}" for e in adv["confirmed"])
        else:
            ad = "NOT SETTLED at " + ", ".join(adv["not_resolved"] or [e for e in adv["confirm"]])
        if seps:
            cls = "b"
            line = "(b) SEPARABLE AT " + "; ".join(
                f"{t} (SP {defined[t]['SP']:.2f}, Delta {_fmt(defined[t]['Delta'])} SE {defined[t]['se']:.3f}, {defined[t]['dir']})"
                for t in seps[:3]) + f"; advice {'CHANGES at ' + ad if adv['verdict'] == 'CHANGES' else ad}"
        elif adv["verdict"] == "CHANGES":
            cls, line = "c", f"(c) CHANGES THE ADVICE AT {ad}; NO TARGET SEPARATES IT ({mxs})"
        else:
            cls, line = "c?", f"(c?) ADVICE {ad}; NO TARGET SEPARATES IT ({mxs})"
    if pool_cand:
        line += f" POOLING CANDIDATE (pooled SP {pools['0.5']['SP']:.2f} over {', '.join(pools['0.5']['targets'])})"
    return {"class": cls, "line": line, "sep": sp, "advice": adv, "pooled": pools, "pool_candidate": pool_cand,
            "score_beside": sb}


A15 = tuple(range(17, 32))  # Addendum 1


def addendum_cells(rep_json) -> list:
    return [x["cell"] for x in rep_json["rivals"] if x.get("advice", {}).get("verdict") == "NOT SETTLED"]


def addendum_go(hours):
    deadline = time.time() + float(hours) * 3600
    rj = json.loads((OUT / "report.json").read_text())
    L = lab()
    jobs = J(L, "A400", "REL", A15)
    for c in addendum_cells(rj):
        jobs += J(L, "A400", c, A15)
    r = _run(L, jobs, deadline)
    print("addendum runs done" if not r["left"] else "chunk ended; run addendum again", flush=True)


def addendum_report():
    rj = json.loads((OUT / "report.json").read_text())
    L = lab()
    seeds = S8 + C8 + A15
    rel = _load(L, "A400", "REL", seeds)
    assert _complete(rel, seeds)
    out = {}
    for x in rj["rivals"]:
        if x.get("advice", {}).get("verdict") != "NOT SETTLED":
            continue
        c = x["cell"]
        rv = _load(L, "A400", c, seeds)
        assert _complete(rv, seeds), c
        a = adv_cells(rel, rv)
        bad = x["advice"]["not_resolved"]
        cand = [e for e in bad if a[e]["candidate"]]
        fr = {e: a[e]["FR"] for e in bad}
        adv = "CHANGES31" if cand else "NO CHANGE31" if all(fr.values()) else "STILL NOT SETTLED"
        seps = [t for t, r in x["sep"].items() if r.get("separable")]
        if adv == "NO CHANGE31":
            cls = "a"
        elif seps:
            cls = "b"
        elif adv == "CHANGES31":
            cls = "c"
        else:
            cls = "c?"
        cells = "; ".join(f"{e}: D {_fmt(a[e]['D'])} (SE {a[e]['se']:.3f}, z {a[e]['z']:+.1f}), {a[e]['base']} -> {a[e]['rival']}"
                          for e in bad)
        line = f"ROW 400 ADDENDUM 1 {x['id']}: ({cls}) {adv} at 31 seeds [{cells}]" + (
            " (candidate unconfirmed: no spent seeds remain)" if cand else "") + (
            " [PROVISIONAL: THREE-CONSTANT RE-SCORE]" if x.get("provisional") else "")
        out[x["id"]] = {"class31": cls, "advice31": adv, "cells": {e: a[e] for e in bad}, "line": line}
        print(line, flush=True)
    (OUT / "addendum1.json").write_text(json.dumps(out, indent=1, default=float) + "\n")


def _in_repo(o: str) -> bool:
    """Amendment 4: an origin is kept by name only when its file is in this repository."""
    f = o.split()[0]
    return f in ("rival_audit.yaml", "RIVAL-AUDIT.md") or (WM / f).exists() or (HERE / f).exists()


def report():
    L = lab()
    T = target_set()
    cat = catalogue()
    fl = floor(L, T)
    out = {"base": {"REL": REL}, "audit_yaml_sha256": hashlib.sha256(AUDIT_YAML.read_bytes()).hexdigest(),
           "targets": {t: {"mu": v.mu, "sigma": v.sigma, "basis": v.basis} for t, v in T.items()}, "floor": fl,
           "rivals": [], "verdict": fl["verdict"]}
    print(fl["verdict"], flush=True)
    read = fl["verdict"] == "ROW 400: FLOOR PASS"
    vb = values(L, "REL")
    for row in cat:
        x = dict(row)
        x["origin"] = sorted({o if _in_repo(o) else "a register outside this repository" for o in row["origin"]})  # Amendment 4
        if row["status"] in ("RUN", "TGT-ONLY"):
            if read:
                x.update(classify(L, row, T, vb))
            else:
                x["class"], x["line"] = "NOT READ", "NOT READ (floor)"
        elif row["status"] == "BY CONSTRUCTION":
            x["class"], x["line"] = "a", f"(a) DOES NOT CHANGE THE ADVICE BY CONSTRUCTION: {row['why']}; SP 0 by construction"
        elif row["status"] == "NO SWITCH":
            x["class"], x["line"] = "UNSORTED", f"UNSORTED: NO SWITCH ({row['why']}); RECORD LEAN {row['lean']}"
        else:
            x["class"], x["line"] = "CLOSED", f"NOT OPEN: {row['why']}"
        x["line"] = f"ROW 400 {row['id']}: {x['line']}" + (" [PROVISIONAL: THREE-CONSTANT RE-SCORE]" if row["provisional"] else "")
        out["rivals"].append(x)
        print(x["line"], flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    (OUT / "report.md").write_text(write_md(out))
    print("wrote", OUT / "report.json", "and report.md")


def write_md(out) -> str:
    """Amendment 1: the aggregate tables as Markdown (formatting only; every number is report.json's)."""
    from collections import Counter
    rv = out["rivals"]
    T = list(out["targets"])
    L_ = ["# Row 400: separability and advice relevance of the open rivals (generated by diag/row400_separability.py)", "",
          f"**{out['verdict']}**. Development evidence on spent seeds; the release base before the three-constant re-score.",
          "", "## Floor", ""]
    for k, v in out["floor"]["ok"].items():
        L_.append(f"- {k}: {'PASS' if v else 'FAIL'}")
    L_ += ["", "## Classes", "", "| class | n |", "|---|---:|"]
    for c, n in sorted(Counter(x["class"] for x in rv).items()):
        L_.append(f"| {c} | {n} |")
    L_ += ["", "## Every rival", "", "| rival | status | class | verdict |", "|---|---|---|---|"]
    for x in rv:
        L_.append(f"| `{x['id']}` | {x['status']} | {x['class']} | {x['line'].split(': ', 1)[1].replace('|', '/')} |")
    L_ += ["", "## Separating power (|Delta| / target sigma; * = moves at 3 paired SE; blank = undefined or not run)", ""]
    ran = [x for x in rv if x.get("sep")]
    L_.append("| target | sigma | " + " | ".join(x.get("cell", "") for x in ran) + " |")
    L_.append("|---|---:|" + "---:|" * len(ran))
    for t in T:
        cells = []
        for x in ran:
            r = x["sep"].get(t, {})
            cells.append("" if not r.get("defined") else f"{r['SP']:.2f}{'*' if r['moves'] else ''}")
        L_.append(f"| {t} | {out['targets'][t]['sigma']:.3f} | " + " | ".join(cells) + " |")
    L_ += ["", "Cells: " + "; ".join(f"{x.get('cell')} = `{x['id']}`" for x in ran), "",
           "## Class (c) and (c?) disclosures", ""]
    for x in rv:
        if x["class"] in ("c", "c?"):
            L_.append(f"- {x['line']}")
    L_ += ["", "## Pooling (pooled SP over weak targets; rho .5 central, 0 and .9 beside)", ""]
    for x in rv:
        p = x.get("pooled")
        if p and any(v["SP"] is not None for v in p.values()):
            L_.append(f"- `{x['id']}`{' POOLING CANDIDATE' if x.get('pool_candidate') else ''}: "
                      + ", ".join(f"rho {r}: {v['SP']:.2f}" for r, v in p.items() if v["SP"] is not None)
                      + f" over {', '.join(p['0.5']['targets'])}")
    L_ += ["", "## Provisional on the three-constant re-score", ""]
    L_ += [f"- `{x['id']}` ({x['class']})" for x in rv if x.get("provisional")]
    return "\n".join(L_) + "\n"


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "report"
    if cmd == "catalogue":
        rows = catalogue()
        from collections import Counter
        print(Counter(r["status"] for r in rows))
        for r in rows:
            print(r["status"], r["id"], r.get("cell", ""), r.get("why", ""), r.get("lean", ""), "PROV" if r["provisional"] else "")
    elif cmd == "setup":
        setup()
    elif cmd == "go":
        go(sys.argv[2] if len(sys.argv) > 2 else 24)
    elif cmd == "report":
        report()
    elif cmd == "addendum":
        addendum_go(sys.argv[2] if len(sys.argv) > 2 else 6)
    elif cmd == "addendum_report":
        addendum_report()
    else:
        raise SystemExit(__doc__)
