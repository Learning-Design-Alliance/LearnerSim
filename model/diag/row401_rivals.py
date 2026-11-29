"""
Fix-queue row 401, the clock-and-sleep RIVALS (23 Nov 2026): the five sleep mechanisms of
diag/CLOCK-SLEEP-JOINT.md section 4 (C1 the default, C2-C5 its rivals), each with its ablations, plus the interference
rivals (I1 none, I2 protection), built as switches (default off), run on the same base and the same spent seeds, and
scored by their probability against every target they affect (David's rule). It PROPOSES a default and lists the
rivals with their scores; it ADOPTS NOTHING and changes no default. DEVELOPMENT EVIDENCE ON SPENT SEEDS. This
docstring is the pre-registration (arms, readouts, targets, scoring, floor, verdict strings and thresholds); it is
committed alone, with its two scratch variables under not_data in data/data-sources.json, before any build or run.

BASE: the release base, imported from release_base.py (REL and HARNESS, never retyped). At this commit REL = G9 1,
G9_F1_SESS 4, G9_F1_RTRACE True, G9_R102 1, OCC_SD .32, FACT_FIX 1, FACT_FIX_GROWTH 1, QUIT_CURVE 2, FACT_FIX_SHOWN 1,
R56_POT .11248, G9_R102_AS .0625, G9_T1 1.7435547991921907 (the row 267 storage refit adopted as); HARNESS =
evaluate.R58_DESIGN_FIX True. Every arm is REL plus its own keys. MEM_FAST and MEM_FAST_DAYS are not changed by any arm:
the C term's amplitude IS MEM_FAST (1.2), read live, so clean_switches' no_item_memory also turns it off.

DAVID'S DECISIONS THIS RESTS ON (the earlier decision log (not in this repository)):
  the waking band is -27 to -7 points over 12 h awake, counted from the 30-minute level; (2) Wilhelm 2008 is
        coded as a feedback protocol, a judgement inferred from Backhaus et al. 2008 p. 77 (pp. 78-80 not available:
        UNVERIFIED, disclosed here and in every result); (3) prior weights C1 .40, C2 .25, C3 .10, C4 .15, C5 .10 and
        interference none .75 / protection .25, held as proposals: the verdict uses equal priors (V1's ensemble stays
        unweighted) and the -prior probabilities are reported beside it.
  literature per rival, every rival run with ablations on one base and one seed set, scored for probability with
        uncertainty (a seed bootstrap) against every affected target; the most probable is proposed as default and the
        rivals are disclosed with their scores. Nobody chooses by argument.

THE MECHANISM (the joint fit's family, diag/row401_joint_fit.py, put into the fact engine; clone-only edits R401_EDITS on
top of row 401's rebased clock edit set, row401_rerun.EDITS; world.py on main is not edited). With R401_CS 1 (needs
WD_CLOCK 1; refused with WD_SLEEP, which re-times the same term another way) world.fact_recall_p's fast term
MEM_FAST e^(-lag / MEM_FAST_DAYS) is replaced by lab + st, from the item's last-seen stamp s to now:
  - lab starts at A = MEM_FAST at s and decays with e-folding T_w = R401_T / (1 + R401_IOTA R401_U) WAKING hours, and at
    R401_RHO times that rate in sleeping hours (each learner's sleep window: row 401's init_sleep and _sleep_window,
    stream [seed, 7930], called for R401_CS as for WD_SLEEP; every other stream unchanged);
  - at the first bedtime after s a share R401_SIGMA of lab moves to st, which then decays with a clock e-folding of
    R401_TS days (calendar time, awake or asleep);
  - R401_TAU > 0 (hours) replaces the constant rate by Wixted's gradient: the rate at clock age x hours since s is
    e^(-x / R401_TAU) / T_w (sleep still at R401_RHO times it);
  - R401_BRANCH 1: an item whose last event was a successful retrieval without feedback (an unaided success; flagged in
    fact_update_stability) uses R401_SIGMA_R, R401_RHO_R and R401_TS_R in place of the three above;
  - an item never seen has no fast term (as off). Skill attempts (world.attempt) and the evaluator's workarounds keep
    MEM_FAST on the clock unchanged (design note section 4: every rival is a fact-engine form).
  The testing covariate theta of the fit is not a term here: an unaided success already grows stability in the fact
  engine (its testing effect). Roediger & Karpicke 2006 (SOURCE-CHECKS 23 Nov) put that ratio at .27-.51 in logits.
  Novelty u is fixed at R401_U .5 (the model's facts are neither related nor unrelated pairs; the doc's table).
  Defaults: R401_CS 0 (off, byte-identical), and the constants at C1's values (C1 is the default form).

THE ARMS (each REL + C2 config for the world readouts + the keys named; A = MEM_FAST 1.2 everywhere; values from
diag/out/row401-joint/result.json at its printed precision; the doc's table, section 4):
  REL    the release base (no clock). Read on KA, TGT, R30 only (the sleep readouts need the clock): the comparator for
         admissibility and the base the floor reproduces.
  CLK    WD_CLOCK 1 only: MEM_FAST e^(-lag / 1.2) with lag in clock days, sleep-blind. The null arm for every sleep readout.
  C1     slow-and-stabilise (J1P): R401_T 15.823, SIGMA .73, RHO .926, TS 1.896, IOTA .361, TAU 0, BRANCH 0.
  C2     testing-conditioned (J3P): T 18.041, SIGMA .936, RHO .903, TS 1.421, IOTA .34, BRANCH 1 with SIGMA_R .904,
         RHO_R .017, TS_R 55.253.
  C3     pause-and-freeze (Gais alone, B0 refit): T 13.649, SIGMA 1, RHO 0, TS 14, IOTA 0.
  C4     temporal gradient (W1's shape, T refitted to the model's day curve): T 5.51, SIGMA 0, RHO .496, IOTA .102,
         TAU 8.607.
  C5     pause only (A0's shape, T refitted to the day curve): T 17.34, SIGMA 0, RHO 0, IOTA 0.
  Ablations (one component of a rival removed):
  C1-NS  C1 without the step (SIGMA 0): does C1 need the sleep step?
  C1-NI  C1 without novelty (IOTA 0).
  C2-NB  C2 without the branch (BRANCH 0): does the testing branch earn its place?
  C3-ND  C3 with a non-durable step (TS 1.896, C1's): does C3 need durability?
  C4-NG  C4 without the gradient (TAU 0).
  Plant (floor only, never scored as a rival):
  PL     a strong durable step: T 8, SIGMA 1, RHO 0, TS 60, IOTA 0. A plant, not a size.
  The SCORED arms are the eleven CLK, C1-C5 and the five ablations. Interference rivals (orthogonal; no new run):
  I1     none: A-C learning costs the same logit drop after sleep as after wake.
  I2     protection: the drop is c (1 + pi u) with u the unstabilised share lab / (lab + st) of the fast term at the
         test, pi = 1 (the stabilised share escapes the extra cost entirely; the joint fit's interference_check form);
         after wake u = 1. So the logit-drop ratio sleep / wake is 1 under I1 and (1 + u_sleep) / 2 under I2; under an
         arm with no stabilised share (CLK, C4, C5, C1-NS, C4-NG) I1 and I2 coincide.

THE READOUTS (N 1500, C2 config + REL + spec; a warm world at school day 180, then branches of it; 20 fresh facts per
learner on comp(TYPING, 2), difficulty mean 4.3, stream 4014, as row 401's NIGHT; sleep windows from init_sleep on the
branch when the arm itself has none (CLK), so every arm reads the same windows):
  SLP    seeds 0-9, one job per arm and seed holding five designs:
    NIGHT  eligible learners (waking span >= 13.5 h), split by default_rng([seed, 4012]). WAKE practises at wake + 30
           min, SLEEP at bedtime - 1 h: one study, then 10 s later one retrieval with the answer shown (patterns.FEEDBACK).
           Probes (expected recall, no event): 30 min after the retrieval and 12 h after it. WAKE12 = WAKE's 12-h probe
           minus its 30-min probe (points); NIGHT12 = SLEEP minus WAKE at the 12-h probe (equal delays). Also the
           components at SLEEP's 12-h probe (mean lab, mean st, u = lab / (lab + st)), training accuracy, and an A/A
           branch (everyone on the WAKE schedule, the split only labels).
    GAP24  split by default_rng([seed, 4016]) among eligible learners: SLEEP-FIRST learns at bedtime - 3 h, WAKE-FIRST
           at wake + 1 h. One study, 10 s later one retrieval with feedback, then 10 min later an UNAIDED TEST (feedback
           off: the reference p0 = expected recall just before it; y ~ Bernoulli). Probe 24 h after the test. GAP24 =
           (p24 - p0) SLEEP-FIRST minus WAKE-FIRST (points): the design of Gais 2006 III v IV, Talamini 2008 and Abel
           2019 Exp 2b.
    PERS7  the same learners and events as GAP24, probed 7 days (7 x 86400 s) after the test: PERS7 = (p7 - p0)
           SLEEP-FIRST minus WAKE-FIRST (Abel 2019 Exps 2a, 2b).
    TXS    split by default_rng([seed, 4017]) among eligible learners: SLEEP practises at bedtime - 1 h, WAKE at wake + 30
           min. One study of all 20, then two cycles 60 s apart: the first 10 facts retrieved without feedback
           (retrieval practice, RP), the other 10 restudied (RS). Probe 12 h after the last cycle. TXS = (SLEEP - WAKE)
           on RP minus (SLEEP - WAKE) on RS (points): Bäuml 2014 Exp 1, Abel 2019 Exp 2a.
    DAY    every learner, practice time uniform on 08:30-15:30 (default_rng([seed, 4018])): one study; the fast term
           (lab + st, or MEM_FAST e^(-lag / 1.2) for CLK) averaged over items at 15 min, 1, 3 and 7 days after it.
           DAY1 = term(1 d) / term(15 min), DAY3 = term(3 d) / term(15 min) (ratio of means, as the joint fit's
           platform_ratios); DAY7 reported.
  KA     clone_lab Readout.ka(400, specs {B1, B2SRC_M, B2SRC_S, B7}, name ka-b1b2srcb7-n400), HARNESS, seeds 0-9: g of B1,
         B2 and B7 by known_answers.contrast's rule (row 267's ka_rows).
  TGT    clone_lab Readout.targets() (33 C2 targets, N 1500), seeds 0-3.
  R30    row 30's readout (Readout.design a-spaced-retrieval, N 400, row30_schedules(), name row30-n400), seeds 0-5.

THE TARGETS (fixed here; sources in diag/SOURCE-CHECKS.md, 22 and 23 Nov; "IV" = inverse-variance pooled):
  WAKE12   band [-27, -7] points (it codes Wilhelm 2008 as feedback, unverified). Scored as row 102's band
           implausibility I = |m - c| / sqrt(se^2 + (hw / 2)^2 + (.25 hw)^2), c -17, hw 10.
  NIGHT12  band [+2, +13] points (Payne 2012 p. 3, Potkin & Bunney 2012 Table 1, Wilhelm 2008 Fig. 1), the same
           rule, c 7.5, hw 5.5.
  GAP24    IV of Gais 2006 III - IV +7.0 (SE 4.61 = hypot(3.0, 3.5), Table 1 p. 260), Talamini 2008 +9 (SE 3.28,
           Table 1 p. 234), Abel 2019 Exp 2b +3.5 (SE 5.67, Fig. 5 p. 282 read-off): +7.45, SE 2.42.
           z = (m - 7.45) / sqrt(2.42^2 + se^2).
  PERS7    IV of Abel 2019 Exp 2a -2.9 (SE 3.28, p. 281) and Exp 2b -4 (SE 5.67, Fig. 5): -3.18, SE 2.84.
  TXS      IV of Bäuml 2014 Exp 1 -10.85 (SE 3.91, p. 1572) and Abel 2019 Exp 2a -10.3 (SE 4.46, p. 281): -10.61, SE 2.94.
  DAY1     exp(-1 / 1.2) = .4346 (the model's own day curve, fitted to XES3G5M: H1-repo-forgetting.md line 37), SE .08.
  DAY3     exp(-3 / 1.2) = .0821, SE .05 (both SEs the joint fit's judgement from XES3G5M's spread).
  B1, B2   row 267's: known_answers.PUBLISHED["B1"] (Rowland 2014 Table 1, .69) and ["B2"] (Rohrer & Taylor 2007 Exp 1),
           z = (g - d) / sqrt(se_d^2 + .25^2 + se^2).
  INTF     (set I only) the logit-drop ratio sleep / wake after A-C learning, log scale, DerSimonian-Laird random effects
           over Bailes 2020 (ratio 1.26, p. 8), Ellenbogen 2009 (.65, pp. 2-3), Ellenbogen 2006 (.70, Table 1 p. 1291)
           and Pöhlchen 2021 Exp 2 (1.02, pp. 3-4), each log-ratio SE by Monte Carlo (200,000 draws, default_rng(401))
           from the printed SEs (Pöhlchen's per-drop SE split equally from the interaction F: judgement): pooled log
           ratio -.081 (ratio .92), SE .169, tau^2 .003 (computed by intf_target() and asserted to 1e-3).

THE SCORE (fixed here). Per scored arm, from seed means (se = seed SD / sqrt(n)): log L = -(I_WAKE^2 + I_NIGHT^2 +
z_GAP24^2 + z_PERS7^2 + z_TXS^2 + z_DAY1^2 + z_DAY3^2 + z_B1^2 + z_B2^2) / 2. Equal priors over the eleven scored arms:
P = L / sum over ADMISSIBLE arms. ADMISSIBLE (fixed on the full seed sets, before the bootstrap):
  A1  row 30's verdict "SIGN PATTERN MET";
  A2  B7's P(expected "+") >= .95 (known_answers.unc);
  A3  no TGT target moves away from its band beyond one REL seed SD (clone_lab.side_effects against REL, targets.bands()).
      If CLK itself fails A3, every arm's A3 is judged against CLK instead and the verdict says "THE CLOCK ITSELF MOVES
      <keys>" (the clock's own side effects then go to the main session as a separate item).
  An inadmissible arm keeps its unconstrained P in the table, marked, and is never proposed.
UNCERTAINTY: a seed bootstrap, 2,000 resamples, numpy default_rng(401): SLP and KA seeds resampled jointly (one index
vector over 0-9 per draw); each draw recomputes every arm's means, SEs and P. Reported per arm: P (full sample), its 95%
percentile interval, the share of draws in which it is the most probable (best-in), and every target's z (I for bands).
Also reported, deciding nothing: P with the priors over C1-C5 (P proportional to prior x L, normalised over the
five), the same over C1-C5 with equal priors, and four sensitivity scorings: without B1 and B2; GAP24 against Gais alone
(+7.0, SE 4.61); without TXS; the day-curve SEs doubled.
SET I: for each scored arm, L_I = exp(-z^2 / 2), z = (log ratio_pred - (-.081)) / sqrt(.169^2 + tau^2), log ratio_pred 0
(I1) or log((1 + u) / 2) (I2), u the arm's mean unstabilised share at NIGHT's SLEEP probe. Reported: P(I2 | arm) with
equal and with priors (.25 / .75), and P(I2) marginal over the admissible arms weighted by their P.

THE DETECTION FLOOR (nothing is read unless all pass; "ROW 401 RIVALS: FLOOR FAIL: NOT READ (<which>)"; fixed only by a
dated amendment committed before results are read):
  N0  IDENTICAL WHEN OFF: a second lab of the same commit with row 401's clock edits alone (no R401_EDITS) equals this lab,
      seed 0: REL on KA, TGT and R30, and CLK on SLP, by record digest.
  N1  THE BASE: REL here reproduces row 267's kept records of spec S16T2 (= today's REL; diag/out/row267-refit/records/):
      KA seeds 0-9 (every summary entry of the four designs, both [mean, var] members, to 1e-12), TGT seeds 0-3 (every
      value to 1e-12) and R30 seeds 0-5 (record digests).
  N2  EACH ARM TAKES: every C arm's, ablation's and PL's SLP seed-0 digest differs from CLK's.
  N3  NULL: the A/A NIGHT12 (points, learner-level Welch SE combined over seeds) has |z| < 2 on CLK and on C1.
  FP  PLANT: PL against CLK, paired by seed (clone_lab.paired_sign, k 3): NIGHT12 changes "+" and GAP24 changes "+", each
      by at least 2 x CLK's seed SE (clone_lab.plant_visible).
  SR  THE SCORER RECOVERS A KNOWN ARM: (a) with PL's own seed means as pseudo-targets for every SLP target (each keeping
      its real target's uncertainty; bands recentred on PL's value with their half-width), PL added to the eleven, the
      score over the SLP targets gives PL the highest P; (b) the same with C1's readings: C1 highest among the eleven.
      Reported beside it, deciding nothing: the confusion table (each scored arm's readings as pseudo-targets: which arm
      the score picks, with what P).
  RES 3 x CLK's seed SE is at most 1.5 points for NIGHT12, GAP24 and TXS.

THE VERDICT (strings fixed here; the arms above, none added after a result is read):
  "ROW 401 RIVALS: NO ADMISSIBLE ARM (<arm: reasons; ...>)" if none is admissible; otherwise, T the most probable
  admissible arm (equal priors):
  "ROW 401 RIVALS: PROPOSED DEFAULT <T> (P <p> [<lo>, <hi>], best in <b>% of seed resamples); <CLEAR|NOT SEPARATED FROM
    <arms>>; C1 P <p> [<lo>, <hi>]; INADMISSIBLE: <arm (reason), ...|none>"
    with "ROW 401 RIVALS: C1 CONFIRMED AS DEFAULT" in place of "PROPOSED DEFAULT C1" when T is C1. CLEAR when T's P >= .5
    and T is best in >= 80% of resamples; else NOT SEPARATED FROM every other admissible arm best in >= 10% of resamples
    or with P >= P_T / 3. Then "; AT <T>: WAKE12 <m> (<IN BAND|BELOW BAND|ABOVE BAND>), NIGHT12 <m> (<...>), GAP24 <m>
    (z <z>), PERS7 <m> (z <z>), TXS <m> (z <z>), DAY1 <r> (z <z>), DAY3 <r> (z <z>), B1 z <z>, B2 z <z>" and the same for
    C1 when T is not C1. If A3 fell back to CLK: "; THE CLOCK ITSELF MOVES <keys>".
  Per question (each decides only itself; unconstrained P over the eleven):
  "FIVE RIVALS: <Ck> MOST PROBABLE (equal priors: C1 <p>, C2 <p>, C3 <p>, C4 <p>, C5 <p>; priors: <Ck> MOST
    PROBABLE, C1 <p>, ..., C5 <p>)";
  "C1'S STEP: <NEEDED|NOT NEEDED> (P C1 <p> v C1-NS <p>)"; "C1'S NOVELTY TERM: <NEEDED|NOT NEEDED> (C1 v C1-NI)";
  "C2'S TESTING BRANCH: <NEEDED|NOT NEEDED> (C2 v C2-NB)"; "C3'S DURABILITY: <NEEDED|NOT NEEDED> (C3 v C3-ND)";
  "C4'S GRADIENT: <NEEDED|NOT NEEDED> (C4 v C4-NG)" (NEEDED when the full rival's P exceeds its ablation's);
  "SLEEP AT ALL: <a sleep form|THE SLEEP-BLIND CLOCK> MORE PROBABLE (P CLK <p> v the best other arm <p>)";
  "INTERFERENCE: <NONE (I1)|PROTECTION (I2)> MORE PROBABLE (P(I2) <p> with equal priors, <p> with; at T <p>)".
CAVEAT on every result: development evidence on spent seeds; the forms' settings were fitted to Gais, Payne, Bailes,
Ellenbogen 2009 and Wilhelm and are read again here, so those are not held out; GAP24, PERS7, TXS and INTF use the 23 Nov
sources, three of whose values are figure read-offs (+-1.5) and some of whose SEs are derived (marked in SOURCE-CHECKS);
the WAKE band codes Wilhelm 2008 as a feedback protocol on an inference from Backhaus 2008 (pp. 78-80 unread:
UNVERIFIED); the DAY targets are the model's own curve with judged SEs; adults supply every lab value except Wilhelm's
children and Potkin; a proposal is not an adoption: a default changes only by David's decision.

PRIORS (written before any run). C1 or C5 most probable, not CLEAR: both meet the day curve (the doc's table: C1 .32 /
.095, C5 .44 / .080) and both bands; C1 should beat C5 on GAP24 (+4.9 against 0, target +7.45). C2's branch should cost
it on TXS (it predicts a positive sign; the sources -10.6) and help it on GAP24. C3 and C4 low: their day curves keep
.43 and .25 of the term at 3 days (target .08). CLK low (no sleep effect: NIGHT12 near 0, below the band). C1-NS near
C1 on the bands, below it on GAP24. Interference: I1 more probable (the pooled ratio .92 sits near 1). Sensitivity: GAP24
against Gais alone changes little; without TXS C2 gains.

PLACEMENT (section 11; local; this container: 4 cores, bash cgroup memory unlimited
at the cgroup (memory.max "max"), 15 GB host; sibling sessions share the cores):
  | job | per unit (source) | peak memory | count | core-min |
  | SLP, N 1500 | about 60 s: row 401's NIGHT readout 42.5 s (out/row401-rerun/records/rel-night-n1500/edit/night/  |
  |   seed4.json "seconds"), five designs on one warm world | about 1 GB | 12 arms x 10 + lab0 1 = 121 | about 120 |
  | TGT, N 1500 | 209 s (.../rel-targets-n1500/.../seed4.json) | about 1 GB | 12 x 4 + lab0 1 = 49 | about 170 |
  | KA {B1, B2SRC, B7}, N 400 | about 15 s (row 267 placement) | about .4 GB | 12 x 10 + 1 = 121 | about 30 |
  | R30, N 400 | 14.6-16.8 s (row 267 placement) | about .4 GB | 12 x 6 + 1 = 73 | about 20 |
  About 5.7 core-hours; R401V_WORKERS (default 3) at nice 15: about 2-2.5 hours wall, peak about 3 GB. Launched detached,
  a tracked watcher beside it (restarted at its 2-hour limit); resumable (clone_lab keeps every record; a rerun skips
  fresh ones).

Reads no corpus and nothing unpublished. Scratch: R401V_SCRATCH (the labs; deleted after the report). Workers:
R401V_WORKERS (default 3), nice 15. Kept aggregates: diag/out/row401-rivals/ (result.json, floor.json and the per-seed
records, which are aggregates). Printed numbers are rounded once, from unrounded values.

    R401V_SCRATCH=<dir> python3 diag/row401_rivals.py run      # resumable: floor inputs, arms, report
    R401V_SCRATCH=<dir> python3 diag/row401_rivals.py report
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
for _p in (str(WM), str(HERE)):
    if _p not in sys.path:
        sys.path.insert(0, _p)
from release_base import REL, HARNESS  # noqa: E402

OUT = HERE / "out" / "row401-rivals"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL
R267K = HERE / "out" / "row267-refit" / "records"  # row 267's kept records; its spec S16T2 is today's REL
SEEDS = tuple(range(10))
TSEEDS = (0, 1, 2, 3)
RSEEDS = tuple(range(6))
KA_DESIGNS = ("B1", "B2SRC_M", "B2SRC_S", "B7")
NBOOT = 2000

# ------------------------------------------------------------------------------------------------ the arms
WD = {"WD_CLOCK": 1}
_C1 = {"R401_T": 15.823, "R401_SIGMA": 0.73, "R401_RHO": 0.926, "R401_TS": 1.896, "R401_IOTA": 0.361, "R401_TAU": 0.0,
       "R401_BRANCH": 0}
_C2 = {"R401_T": 18.041, "R401_SIGMA": 0.936, "R401_RHO": 0.903, "R401_TS": 1.421, "R401_IOTA": 0.34, "R401_TAU": 0.0,
       "R401_BRANCH": 1, "R401_SIGMA_R": 0.904, "R401_RHO_R": 0.017, "R401_TS_R": 55.253}
_C3 = {"R401_T": 13.649, "R401_SIGMA": 1.0, "R401_RHO": 0.0, "R401_TS": 14.0, "R401_IOTA": 0.0, "R401_TAU": 0.0,
       "R401_BRANCH": 0}
_C4 = {"R401_T": 5.51, "R401_SIGMA": 0.0, "R401_RHO": 0.496, "R401_TS": 1.896, "R401_IOTA": 0.102, "R401_TAU": 8.607,
       "R401_BRANCH": 0}
_C5 = {"R401_T": 17.34, "R401_SIGMA": 0.0, "R401_RHO": 0.0, "R401_TS": 1.896, "R401_IOTA": 0.0, "R401_TAU": 0.0,
       "R401_BRANCH": 0}
_PL = {"R401_T": 8.0, "R401_SIGMA": 1.0, "R401_RHO": 0.0, "R401_TS": 60.0, "R401_IOTA": 0.0, "R401_TAU": 0.0,
       "R401_BRANCH": 0}
_ON = {**WD, "R401_CS": 1}
ARMS = {
    "REL": {},
    "CLK": dict(WD),
    "C1": {**_ON, **_C1}, "C2": {**_ON, **_C2}, "C3": {**_ON, **_C3}, "C4": {**_ON, **_C4}, "C5": {**_ON, **_C5},
    "C1-NS": {**_ON, **_C1, "R401_SIGMA": 0.0}, "C1-NI": {**_ON, **_C1, "R401_IOTA": 0.0},
    "C2-NB": {**_ON, **_C2, "R401_BRANCH": 0}, "C3-ND": {**_ON, **_C3, "R401_TS": 1.896},
    "C4-NG": {**_ON, **_C4, "R401_TAU": 0.0},
    "PL": {**_ON, **_PL}}
SCORED = ("CLK", "C1", "C2", "C3", "C4", "C5", "C1-NS", "C1-NI", "C2-NB", "C3-ND", "C4-NG")
FIVE = ("C1", "C2", "C3", "C4", "C5")
PRIORS = {"C1": 0.40, "C2": 0.25, "C3": 0.10, "C4": 0.15, "C5": 0.10}  # proposals, reported only
ABLATIONS = (("C1", "C1-NS", "C1'S STEP"), ("C1", "C1-NI", "C1'S NOVELTY TERM"), ("C2", "C2-NB", "C2'S TESTING BRANCH"),
             ("C3", "C3-ND", "C3'S DURABILITY"), ("C4", "C4-NG", "C4'S GRADIENT"))
SLP_ARMS = tuple(a for a in ARMS if a != "REL")
SLP_P = {"n": 1500, "day": 180, "comp_q": 2, "diff": 4.3, "diff_seed": 4014, "min_span": 48600.0, "d_trial": 10.0,
         "night_split": 4012, "gap_split": 4016, "txs_split": 4017, "day_seed": 4018, "obs_seed": 4015}

# ------------------------------------------------------------------------------------------------ the targets
SE_GAIS = math.hypot(3.0, 3.5)                        # Gais 2006 Table 1, III and IV SEMs (words x 5)
SE_TAL = math.sqrt(12 ** 2 / 20 + 8 ** 2 / 18)        # Talamini 2008 Table 1
SE_ABEL2B = math.sqrt(1027.84 / 32)                   # Abel 2019 Exp 2b, between-subjects MSE
SE_ABEL2A7 = math.sqrt(344.44 / 32)                   # Abel 2019 Exp 2a, the largest printed MSE (an upper bound)
SE_BAUML1 = math.sqrt(4 * 275.67 / (2 * 36))          # Bäuml 2014 Exp 1
SE_ABEL2A12 = 10.3 / math.sqrt(5.33)                  # Abel 2019 Exp 2a, from its interaction F


def _iv(vals):
    w = [1 / s ** 2 for _, s in vals]
    return sum(x * wi for (x, _), wi in zip(vals, w)) / sum(w), 1 / math.sqrt(sum(w))


GAP24_SRC = ((7.0, SE_GAIS), (9.0, SE_TAL), (3.5, SE_ABEL2B))
PERS7_SRC = ((-2.9, SE_ABEL2A7), (-4.0, SE_ABEL2B))
TXS_SRC = ((-10.85, SE_BAUML1), (-10.3, SE_ABEL2A12))
TARGETS = {"WAKE12": ("band", (-27.0, -7.0)), "NIGHT12": ("band", (2.0, 13.0)),
           "GAP24": ("z", _iv(GAP24_SRC)), "PERS7": ("z", _iv(PERS7_SRC)), "TXS": ("z", _iv(TXS_SRC)),
           "DAY1": ("z", (math.exp(-1 / 1.2), 0.08)), "DAY3": ("z", (math.exp(-3 / 1.2), 0.05))}
for _k, _v in (("GAP24", 7.45), ("PERS7", -3.18), ("TXS", -10.61)):
    assert abs(TARGETS[_k][1][0] - _v) < 0.006, (_k, TARGETS[_k])
SLP_KEYS = tuple(TARGETS)
KA_KEYS = ("B1", "B2")


def intf_target():
    """Set I's target: the logit-drop ratio sleep / wake after A-C learning, DerSimonian-Laird random effects on the log
    scale over four studies; each log ratio's SE by Monte Carlo from the printed SEs (SOURCE-CHECKS, 22-23 Nov)."""
    import numpy as np
    rng = np.random.default_rng(401)
    N = 200000

    def lg(p):
        return np.log(p / (1 - p))

    def one(pre_s, se_ps, drop_s, se_ds, pre_w, se_pw, drop_w, se_dw):
        ps, ds = pre_s + rng.normal(0, se_ps, N), drop_s + rng.normal(0, se_ds, N)
        pw, dw = pre_w + rng.normal(0, se_pw, N), drop_w + rng.normal(0, se_dw, N)
        ok = (ps - ds > .005) & (ps < .995) & (pw - dw > .005) & (pw < .995) & (ds > 0) & (dw > 0)
        with np.errstate(invalid="ignore", divide="ignore"):
            r = (lg(ps) - lg(ps - ds)) / (lg(pw) - lg(pw - dw))
        pt = (lg(pre_s) - lg(pre_s - drop_s)) / (lg(pre_w) - lg(pre_w - drop_w))
        return float(math.log(pt)), float(np.log(r[ok & (r > 0)]).std()), float(pt)
    studies = {
        "Bailes 2020 (p. 8)": one(.727, .028, .169, .023, .623, .035, .146, .030),
        "Ellenbogen 2009 (pp. 2-3)": one(.81, .18 / math.sqrt(23), .10, .132 / math.sqrt(23),
                                         .65, .22 / math.sqrt(22), .208, .189 / math.sqrt(22)),
        "Ellenbogen 2006 (Table 1 p. 1291)": one(.94, .07 / math.sqrt(12), .18, math.sqrt(.07 ** 2 / 12 + .17 ** 2 / 12),
                                                 .82, .17 / math.sqrt(12), .50, math.sqrt(.17 ** 2 / 12 + .19 ** 2 / 12)),
        "Pöhlchen 2021 Exp 2 (pp. 3-4)": one(.766, .048, .137, .0407, .784, .0305, .1285, .0407)}
    y = np.array([v[0] for v in studies.values()])
    s = np.array([v[1] for v in studies.values()])
    w = 1 / s ** 2
    m = (w * y).sum() / w.sum()
    Q = float((w * (y - m) ** 2).sum())
    C = w.sum() - (w ** 2).sum() / w.sum()
    t2 = max(0.0, (Q - (len(y) - 1)) / C)
    ws = 1 / (s ** 2 + t2)
    mr, ser = float((ws * y).sum() / ws.sum()), float(1 / math.sqrt(ws.sum()))
    assert abs(mr + 0.081) < 1e-3 and abs(ser - 0.169) < 1e-3 and abs(t2 - 0.003) < 1e-3, (mr, ser, t2)
    return {"studies": {k: {"log_ratio": v[0], "se": v[1], "ratio": v[2]} for k, v in studies.items()},
            "mean_log_ratio": mr, "se": ser, "tau2": float(t2), "Q": Q, "ratio": math.exp(mr)}


# ------------------------------------------------------------------------------------------------ the edits
_A = "  # row 401 rivals (diag/row401_rivals.py); default C1\n"
R401_EDITS = [
    ("world.py",
     "WD_SL_WAKE_CLIP = (14400.0, 32400.0)  # 04:00-09:00 (school starts at WD_DAY_START); judgement\n",
     "WD_SL_WAKE_CLIP = (14400.0, 32400.0)  # 04:00-09:00 (school starts at WD_DAY_START); judgement\n"
     "# Row 401 rivals (diag/row401_rivals.py; diag/CLOCK-SLEEP-JOINT.md section 4), default 0 = off. R401_CS 1\n"
     "# (needs WD_CLOCK; refused with WD_SLEEP): the fact engine's fast term is lab + st (r401_parts). lab starts at\n"
     "# MEM_FAST when the item is seen and decays with e-folding R401_T / (1 + R401_IOTA R401_U) waking hours, R401_RHO\n"
     "# times as fast asleep; at the first bedtime a share R401_SIGMA moves to st, which decays over R401_TS clock days.\n"
     "# R401_TAU > 0: Wixted's gradient (rate x e^(-hours since seen / R401_TAU)). R401_BRANCH 1: after an unaided\n"
     "# success the three sleep settings are R401_SIGMA_R, R401_RHO_R, R401_TS_R. Constants: C1, the joint fit's J1P.\n"
     "R401_CS = 0\n"
     "R401_T = 15.823" + _A +
     "R401_SIGMA = 0.73" + _A +
     "R401_RHO = 0.926" + _A +
     "R401_TS = 1.896" + _A +
     "R401_IOTA = 0.361" + _A +
     "R401_U = 0.5  # associative novelty of the model's facts: neither related nor unrelated pairs (judgement)\n"
     "R401_TAU = 0.0\n"
     "R401_BRANCH = 0\n"
     "R401_SIGMA_R, R401_RHO_R, R401_TS_R = 0.904, 0.017, 55.253  # C2's unaided-test branch (J3P)\n"),
    ("world.py",
     "        if WD_SLEEP:  # row 401: each learner's sleep window, own stream\n"
     "            init_sleep(w, seed)\n"
     "    elif WD_SHORT or WD_SLEEP:\n"
     "        raise NotImplementedError(\"WD_SHORT and WD_SLEEP need WD_CLOCK: row 401\")\n",
     "        if WD_SLEEP or R401_CS:  # row 401: each learner's sleep window, own stream\n"
     "            if WD_SLEEP and R401_CS:\n"
     "                raise NotImplementedError(\"R401_CS is refused with WD_SLEEP (both re-time the fast term): row 401\")\n"
     "            init_sleep(w, seed)\n"
     "        if R401_CS and R401_BRANCH:  # row 401 rivals (C2): was an item's last event an unaided success?\n"
     "            w.r401_un = np.zeros(w.last_seen.shape, bool)\n"
     "    elif WD_SHORT or WD_SLEEP or R401_CS:\n"
     "        raise NotImplementedError(\"WD_SHORT, WD_SLEEP and R401_CS need WD_CLOCK: row 401\")\n"),
    ("world.py",
     "    if WD_SLEEP:  # row 401: the new year's age sets the bedtime\n        _sleep_window(w)\n",
     "    if WD_SLEEP or R401_CS:  # row 401: the new year's age sets the bedtime\n        _sleep_window(w)\n"),
    ("world.py",
     "    return WD_S_AMP * np.exp(-(_wd_now(w, idx, cal, s) - s) * 86400.0 / WD_S_TAU)\n",
     "    return WD_S_AMP * np.exp(-(_wd_now(w, idx, cal, s) - s) * 86400.0 / WD_S_TAU)\n"
     "\n\n"
     "def _r401_E(w: World, idx, a, b, s, tw, rho):\n"
     "    \"\"\"Row 401 rivals: lab's decay exponent from a to b (calendar days, a <= b) for stamps s: waking hours count 1,\n"
     "    sleeping hours rho, over tw waking hours. With R401_TAU > 0 the rate at clock age x hours since s carries\n"
     "    e^(-x / R401_TAU), integrated day by day over 13 days from a (beyond, the gradient leaves under 1e-12).\"\"\"\n"
     "    bd, wk = _wd_per(w.wd_bd, idx, s) / 86400.0, _wd_per(w.wd_wk, idx, s) / 86400.0\n"
     "    b = np.maximum(b, a)\n"
     "    if not R401_TAU:\n"
     "        def omega(T):\n"
     "            c = np.floor(T)\n"
     "            return c + np.clip((T - c - wk) / (bd - wk), 0.0, 1.0)\n"
     "        wake_h = (omega(b) - omega(a)) * (bd - wk) * 24.0\n"
     "        return (wake_h + rho * ((b - a) * 24.0 - wake_h)) / tw\n"
     "    k = 24.0 / R401_TAU\n"
     "\n"
     "    def F(x):\n"
     "        return -np.exp(-k * (x - s)) / k * 24.0 / tw\n"
     "    tot = F(b) - F(a)\n"
     "    wake = np.zeros(np.broadcast(a, b, s, bd).shape)\n"
     "    c0 = np.floor(a)\n"
     "    for j in range(-1, 13):\n"
     "        lo, hi = np.maximum(a, c0 + j + wk), np.minimum(b, c0 + j + bd)\n"
     "        wake = wake + np.where(hi > lo, F(np.maximum(hi, lo)) - F(lo), 0.0)\n"
     "    return wake + rho * (tot - wake)\n"
     "\n\n"
     "def r401_parts(w: World, idx, item, cal):\n"
     "    \"\"\"Row 401 rivals (R401_CS): the fact engine's fast term for learners idx on item at calendar day cal and the\n"
     "    clock's time now, as (lab, st): the labile and the stabilised part (diag/row401_rivals.py). Never seen: 0.\"\"\"\n"
     "    s = w.wd_seen[idx, item]\n"
     "    now = np.maximum(_wd_now(w, idx, cal, s), s)\n"
     "    bd = _wd_per(w.wd_bd, idx, s) / 86400.0\n"
     "    c_s = np.floor(s)\n"
     "    fb = c_s + np.where(s - c_s < bd, bd, bd + 1.0)  # the first bedtime after the stamp\n"
     "    sig, rho, ts = R401_SIGMA, R401_RHO, R401_TS\n"
     "    if R401_BRANCH:\n"
     "        un = w.r401_un[idx, item]\n"
     "        sig, rho, ts = (np.where(un, R401_SIGMA_R, R401_SIGMA), np.where(un, R401_RHO_R, R401_RHO),\n"
     "                        np.where(un, R401_TS_R, R401_TS))\n"
     "    tw = R401_T / (1.0 + R401_IOTA * R401_U)\n"
     "    slept = now >= fb\n"
     "    pre = np.where(s > -100.0, MEM_FAST * np.exp(-_r401_E(w, idx, s, np.where(slept, fb, now), s, tw, rho)), 0.0)\n"
     "    lab = np.where(slept, (1.0 - sig) * pre * np.exp(-_r401_E(w, idx, fb, np.maximum(now, fb), s, tw, rho)), pre)\n"
     "    st = np.where(slept, sig * pre * np.exp(-np.maximum(now - fb, 0.0) / ts), 0.0)\n"
     "    return lab, st\n"),
    ("world.py",
     "    boost = MEM_FAST * np.exp(-item_lag(w, every[m], items[m], cal) / MEM_FAST_DAYS)  # row 401: accessors\n",
     "    boost = MEM_FAST * np.exp(-item_lag(w, every[m], items[m], cal) / MEM_FAST_DAYS)  # row 401: accessors\n"
     "    if R401_CS:  # row 401 rivals: lab + st in place of the fast term\n"
     "        boost = sum(r401_parts(w, every[m], items[m], cal))\n"),
    ("world.py",
     "            new = np.where(success, win, np.minimum(shown, win))\n    w.stab[idx, item] = new\n"
     "    w.rev_day[idx, item] = cal\n"
     "    if WD_CLOCK:  # row 401: the review's time on the clock\n"
     "        w.wd_rev[idx, item] = _wd_now(w, idx, cal, w.wd_rev[idx, item])\n",
     "            new = np.where(success, win, np.minimum(shown, win))\n    w.stab[idx, item] = new\n"
     "    w.rev_day[idx, item] = cal\n"
     "    if WD_CLOCK:  # row 401: the review's time on the clock\n"
     "        w.wd_rev[idx, item] = _wd_now(w, idx, cal, w.wd_rev[idx, item])\n"
     "    if R401_CS and R401_BRANCH:  # row 401 rivals (C2): this event an unaided success, or not\n"
     "        w.r401_un[idx, item] = False if study else (np.asarray(success, bool) & (not feedback))\n"),
]


# ------------------------------------------------------------------------------------------------ job side: SLP
def _groups(T, m):
    """(calendar-day offset, learner mask) for learners m at their own times T (days from cal0's midnight)."""
    import numpy as np
    d = np.floor(T).astype(int)
    for dd in np.unique(d[m]):
        yield int(dd), m & (d == dd)


def _clock(b, T, m):
    import numpy as np
    b.wd_t[m] = (T[m] - np.floor(T[m])) * 86400.0


class _Facts:
    """One branch's 20 fresh facts per learner, and the events and probes the designs use, each at a learner's own time."""

    def __init__(self, W, P, w, p, imask=None):
        import numpy as np
        self.W, self.P = W, P
        self.b = W.branch(w)
        self.every, self.items, _, self.recall_p = P._facts(self.b, W.comp(W.TYPING, int(p["comp_q"])), float(p["diff"]),
                                                            int(p["diff_seed"]))
        assert (self.b.stab[self.every, self.items] == 0).all() and (self.b.last_seen[self.every, self.items] < 0).all(), \
            "NOT FRESH"
        self.cal0 = W.calendar(self.b.day)
        self.n, self.ipc = W.N_LEARNERS, W.ITEMS_PER_COMP
        self.all = np.ones(self.n, bool)

    def _im(self, mm, imask):
        return mm[self.every] if imask is None else (mm[self.every] & imask)

    def study(self, T, m=None, imask=None):
        import numpy as np
        for d, mm in _groups(T, self.all if m is None else m):
            _clock(self.b, T, mm)
            im = self._im(mm, imask)
            self.W.fact_update_stability(self.b, self.every[im], self.items[im], None, np.zeros(int(im.sum())),
                                         self.cal0 + d, study=True)
            self.W.stamp_seen(self.b, self.every[im], self.items[im], self.cal0 + d)

    def retrieve(self, T, feedback, m=None, imask=None):
        import numpy as np
        ps, ys = np.full(len(self.every), np.nan), np.full(len(self.every), np.nan)
        for d, mm in _groups(T, self.all if m is None else m):
            _clock(self.b, T, mm)
            im = self._im(mm, imask)
            p = self.recall_p(self.cal0 + d, im)
            y = self.b.rng.random(len(p)) < p
            self.W.fact_update_stability(self.b, self.every[im], self.items[im], y, p, self.cal0 + d, feedback=feedback)
            self.W.stamp_seen(self.b, self.every[im], self.items[im], self.cal0 + d)
            ps[im], ys[im] = p, y
        return ps, ys

    def probe(self, T, m=None):
        """Expected recall per item at each learner's time T (no event)."""
        import numpy as np
        out = np.full(len(self.every), np.nan)
        for d, mm in _groups(T, self.all if m is None else m):
            _clock(self.b, T, mm)
            im = mm[self.every]
            out[im] = self.recall_p(self.cal0 + d, im)
        return out

    def parts(self, T, m=None):
        """The fast term per item at each learner's time T, as (lab, st); with R401_CS off, MEM_FAST e^(-lag / days)."""
        import numpy as np
        W = self.W
        lab, st = np.full(len(self.every), np.nan), np.full(len(self.every), np.nan)
        for d, mm in _groups(T, self.all if m is None else m):
            _clock(self.b, T, mm)
            im = mm[self.every]
            e, i = self.every[im], self.items[im]
            if getattr(W, "R401_CS", 0):  # the null lab (lab0) has no rival edits
                lab[im], st[im] = W.r401_parts(self.b, e, i, self.cal0 + d)
            else:
                lab[im], st[im] = W.MEM_FAST * np.exp(-W.item_lag(self.b, e, i, self.cal0 + d) / W.MEM_FAST_DAYS), 0.0
        return lab, st

    def per_learner(self, v):
        return v.reshape(self.n, self.ipc).mean(1)


def _welch_pts(a, b):
    import numpy as np
    a, b = np.asarray(a, float), np.asarray(b, float)
    return float(100 * (a.mean() - b.mean())), float(100 * math.sqrt(a.var(ddof=1) / len(a) + b.var(ddof=1) / len(b)))


def readout_slp(root, spec, seed, params):
    """The five sleep designs (docstring, SLP) on branches of one warm world at C2 + REL + spec."""
    import numpy as np
    import row401_rerun as RR
    import hashlib
    W, P, w, s = RR._warm(spec, seed, params)
    if not hasattr(w, "wd_bd"):  # CLK: the same windows from their own stream, read only by the schedules
        W.init_sleep(w, seed)
    n = W.N_LEARNERS
    bd, wk = np.asarray(w.wd_bd, float) / 86400.0, np.asarray(w.wd_wk, float) / 86400.0
    el = (bd - wk) * 86400.0 >= float(params["min_span"])
    H, M, S10 = 1 / 24, 1 / 1440, float(params["d_trial"]) / 86400.0
    out = {"eligible_share": float(el.mean()), "n_eligible": int(el.sum())}
    dig = hashlib.sha256()

    # NIGHT (and its A/A)
    def night(sleep):
        f = _Facts(W, P, w, params)
        Tp = np.where(sleep, bd - H, wk + 30 * M)
        Tr = Tp + S10
        e_w, e_s = el & ~sleep, el & sleep
        assert (Tr[e_w] + 12 * H < bd[e_w]).all() and (Tp[e_w] >= wk[e_w]).all(), "NIGHT: WAKE design (awake throughout)"
        assert (Tr[e_s] + 12 * H - 1 >= wk[e_s] + 30 * M - 1e-9).all() and (Tr[e_s] + 30 * M < bd[e_s]).all(), \
            "NIGHT: SLEEP design"
        f.study(Tp)
        _, y = f.retrieve(Tr, feedback=f.P.FEEDBACK)
        p30, p12 = f.probe(Tr + 30 * M), f.probe(Tr + 12 * H)
        lab, st = f.parts(Tr + 12 * H)
        return f, f.per_learner(y), f.per_learner(p30), f.per_learner(p12), lab, st
    sl = np.random.default_rng([seed, int(params["night_split"])]).random(n) < 0.5
    f, tr, p30, p12, lab, st = night(sl)
    a, z = sl & el, ~sl & el
    pts, se = _welch_pts(p12[a], p12[z])
    ia = a[f.every]
    u = float(lab[ia].mean() / (lab[ia] + st[ia]).mean()) if (lab[ia] + st[ia]).mean() > 0 else 1.0
    out["NIGHT"] = {"NIGHT12": pts, "se_l": se, "WAKE12": float(100 * (p12[z] - p30[z]).mean()),
                    "WAKE12_se_l": float(100 * (p12[z] - p30[z]).std(ddof=1) / math.sqrt(z.sum())),
                    "SLEEP12": float(100 * (p12[a] - p30[a]).mean()), "wake_p30": float(p30[z].mean()),
                    "sleep_p30": float(p30[a].mean()), "train_wake": float(tr[z].mean()), "train_sleep": float(tr[a].mean()),
                    "sleep_lab": float(lab[ia].mean()), "sleep_st": float(st[ia].mean()), "u_sleep": u,
                    "wake_fast": float((lab + st)[(~sl & el)[f.every]].mean())}
    dig.update(np.concatenate([p30, p12]).tobytes())
    _, _, _, q12, _, _ = night(np.zeros(n, bool))
    pa, sa = _welch_pts(q12[a], q12[z])
    out["NIGHT"]["aa"] = {"points": pa, "se_l": sa}
    dig.update(q12.tobytes())

    # GAP24 and PERS7
    g = np.random.default_rng([seed, int(params["gap_split"])]).random(n) < 0.5
    f = _Facts(W, P, w, params)
    Tp = np.where(g, bd - 3 * H, wk + H)
    Tt = Tp + S10 + 10 * M
    assert (Tt[el & g] < bd[el & g]).all() and (Tp[el & ~g] >= wk[el & ~g]).all(), "GAP24 design"
    f.study(Tp)
    f.retrieve(Tp + S10, feedback=f.P.FEEDBACK)
    p0, y0 = f.retrieve(Tt, feedback=False)
    p24, p7 = f.probe(Tt + 1.0), f.probe(Tt + 7.0)
    lp0, l24, l7 = f.per_learner(p0), f.per_learner(p24), f.per_learner(p7)
    a, z = g & el, ~g & el
    gp, gs = _welch_pts((l24 - lp0)[a], (l24 - lp0)[z])
    pp, ps = _welch_pts((l7 - lp0)[a], (l7 - lp0)[z])
    out["GAP"] = {"GAP24": gp, "GAP24_se_l": gs, "PERS7": pp, "PERS7_se_l": ps, "p0_sf": float(lp0[a].mean()),
                  "p0_wf": float(lp0[z].mean()), "test_acc": float(f.per_learner(y0)[el].mean()),
                  "ch24_sf": float(100 * (l24 - lp0)[a].mean()), "ch24_wf": float(100 * (l24 - lp0)[z].mean())}
    dig.update(np.concatenate([p0, p24, p7]).tobytes())

    # TXS
    x = np.random.default_rng([seed, int(params["txs_split"])]).random(n) < 0.5
    f = _Facts(W, P, w, params)
    rp = np.tile(np.arange(f.ipc), n) < f.ipc // 2
    Tp = np.where(x, bd - H, wk + 30 * M)
    f.study(Tp)
    acc = []
    for c in (1, 2):
        _, yy = f.retrieve(Tp + c * 60 / 86400.0, feedback=False, imask=rp)
        f.study(Tp + c * 60 / 86400.0, imask=~rp)
        acc.append(float(np.nanmean(yy[rp])))
    pt = f.probe(Tp + 120 / 86400.0 + 12 * H)
    PR = pt.copy()
    PR[~rp] = np.nan
    PS = pt.copy()
    PS[rp] = np.nan
    lr, ls = np.nanmean(PR.reshape(n, f.ipc), 1), np.nanmean(PS.reshape(n, f.ipc), 1)
    a, z = x & el, ~x & el
    d_l = lr - ls
    tp, tse = _welch_pts(d_l[a], d_l[z])
    out["TXS"] = {"TXS": tp, "se_l": tse, "rp_sleep": float(lr[a].mean()), "rp_wake": float(lr[z].mean()),
                  "rs_sleep": float(ls[a].mean()), "rs_wake": float(ls[z].mean()), "rp_acc_cycles": acc}
    dig.update(pt.tobytes())

    # DAY
    f = _Facts(W, P, w, params)
    T0 = np.random.default_rng([seed, int(params["day_seed"])]).uniform(8.5, 15.5, n) * H
    f.study(T0)
    terms = {}
    for k, lag in (("15min", 15 * M), ("1d", 1.0), ("3d", 3.0), ("7d", 7.0)):
        lb, sb = f.parts(T0 + lag)
        terms[k] = float((lb + sb).mean())
    out["DAY"] = {"terms": terms, "DAY1": terms["1d"] / terms["15min"], "DAY3": terms["3d"] / terms["15min"],
                  "DAY7": terms["7d"] / terms["15min"]}
    dig.update(np.array(list(terms.values())).tobytes())
    RR._check(W, s)
    return {"stats": out, "digest": dig.hexdigest()}


# ------------------------------------------------------------------------------------------------ the lab (parent side)
def _CL():
    p = str(WM / "lab")
    if p not in sys.path:
        sys.path.insert(0, p)
    import clone_lab as CL
    return CL


def readouts():
    CL = _CL()
    KA = CL.known_answers_module()
    return {"SLP": CL.Readout.custom("row401_rivals:readout_slp", SLP_P, name="slp-n1500"),
            "KA": CL.Readout.ka(400, specs={k: KA.SPECS[k] for k in KA_DESIGNS}, name="ka-b1b2srcb7-n400"),
            "TGT": CL.Readout.targets(),
            "R30": CL.Readout.design("a-spaced-retrieval", n=400, schedules=CL.row30_schedules(), name="row30-n400")}


def _specs():
    out = {}
    for nm, st in ARMS.items():
        out[nm] = {"set": {**REL, **st}, "harness": dict(HARNESS)}
        out["T" + nm] = {"set": {**REL, **st}}
    return out


EXTRA = [f"{WMREL}/diag/{f}" for f in ("row401_clock.py", "row401_short_sleep.py", "row401_rerun.py", "row401_rivals.py",
                                        "row30_restudy.py")] + [f"{WMREL}/release_base.py"]


def labs():
    CL = _CL()
    import row401_rerun as RR
    scr = os.environ.get("R401V_SCRATCH")
    assert scr, "set R401V_SCRATCH"
    lab = CL.Lab(Path(scr) / "lab", keep=OUT / "records")
    if not lab.meta_path.exists():
        lab.freeze(extra_files=EXTRA)
        lab.apply_edits(RR.EDITS, label="row 401 clock + short + sleep, rebased (row401_rerun.EDITS; all default off)")
        lab.apply_edits(R401_EDITS, label="row 401 rivals: R401_CS and its constants (default off)")
    lab0 = CL.Lab(Path(scr) / "lab0", keep=OUT / "records-null")
    if not lab0.meta_path.exists():
        lab0.freeze(commit=lab.meta["commit"], extra_files=EXTRA)
        lab0.apply_edits(RR.EDITS, label="row 401 clock + short + sleep, rebased (row401_rerun.EDITS; all default off)")
    sp = _specs()
    for nm, s in sp.items():
        lab.add_spec(nm, s)
    for nm in ("REL", "TREL", "CLK"):
        lab0.add_spec(nm, sp[nm])
    return lab, lab0


def _pp(lab):
    return [lab.dir / "edit" / WMREL / "diag", lab.dir / "edit" / WMREL]


def _sn(kind, name):
    return ("T" + name) if kind == "TGT" else name


def _J(lab, kind, name, seeds):
    return [lab.job(readouts()[kind], "edit", _sn(kind, name), s, pythonpath=_pp(lab)) for s in seeds]


def _recs(lab, kind, name, seeds):
    x = lab.load(readouts()[kind], "edit", _sn(kind, name), seeds, strict=True)
    assert [y["seed"] for y in x] == list(seeds), f"missing {kind} {name}: {[y['seed'] for y in x]}"
    return x


def _run(lab, jobs):
    r = lab.run(jobs, workers=int(os.environ.get("R401V_WORKERS", "3")), nice=15)
    print(r, flush=True)
    assert not r["failed"], r["failed"]


def smoke():
    """Build check only (no record kept for reading): one SLP job of C1 and C2 at N 200 on seed 0, in a scratch lab."""
    CL = _CL()
    import row401_rerun as RR
    scr = os.environ.get("R401V_SCRATCH")
    lab = CL.Lab(Path(scr) / "smoke")
    if not lab.meta_path.exists():
        lab.freeze(extra_files=EXTRA)
        lab.apply_edits(RR.EDITS, label="clock edits")
        lab.apply_edits(R401_EDITS, label="rivals")
    rd = CL.Readout.custom("row401_rivals:readout_slp", {**SLP_P, "n": 200, "day": 20}, name="smoke-slp")
    for nm in ("CLK", "C1", "C2", "C4", "PL"):
        lab.add_spec(nm, {"set": {**REL, **ARMS[nm]}})
    jobs = [lab.job(rd, "edit", nm, 0, pythonpath=_pp(lab)) for nm in ("CLK", "C1", "C2", "C4", "PL")]
    r = lab.run(jobs, workers=3, nice=15)
    print(r)
    for nm in ("CLK", "C1", "C2", "C4", "PL"):  # a build check: finiteness and keys only, no value is read
        x = lab.load(rd, "edit", nm, [0])
        flat = []

        def walk(o):
            if isinstance(o, dict):
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
            elif isinstance(o, (int, float)):
                flat.append(float(o))
        if x:
            walk(x[0]["stats"])
        print(nm, "ok" if x else "MISSING", sorted(x[0]["stats"]) if x else None,
              "all finite" if x and all(math.isfinite(v) for v in flat) else "NOT FINITE")


def run():
    lab, lab0 = labs()
    _run(lab0, _J(lab0, "KA", "REL", (0,)) + _J(lab0, "TGT", "REL", (0,)) + _J(lab0, "R30", "REL", (0,))
         + _J(lab0, "SLP", "CLK", (0,)))
    first = []
    for nm in ("CLK", "C1", "PL"):
        first += _J(lab, "SLP", nm, SEEDS)
    first += _J(lab, "KA", "REL", SEEDS) + _J(lab, "R30", "REL", RSEEDS) + _J(lab, "TGT", "REL", TSEEDS)
    _run(lab, first)
    jobs = []
    for nm in SLP_ARMS:
        if nm not in ("CLK", "C1", "PL"):
            jobs += _J(lab, "SLP", nm, SEEDS)
    for nm in SCORED:
        jobs += _J(lab, "KA", nm, SEEDS) + _J(lab, "R30", nm, RSEEDS)
    for nm in SCORED:
        jobs += _J(lab, "TGT", nm, TSEEDS)
    _run(lab, jobs)
    return report()


# ------------------------------------------------------------------------------------------------ readings
def _mse(v):
    import numpy as np
    v = np.asarray(v, float)
    return float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v)))


SLP_GET = {"WAKE12": ("NIGHT", "WAKE12"), "NIGHT12": ("NIGHT", "NIGHT12"), "GAP24": ("GAP", "GAP24"),
           "PERS7": ("GAP", "PERS7"), "TXS": ("TXS", "TXS"), "DAY1": ("DAY", "DAY1"), "DAY3": ("DAY", "DAY3"),
           "DAY7": ("DAY", "DAY7"), "u_sleep": ("NIGHT", "u_sleep")}


def reading(lab, name, slp=True):
    import row267_storage_refit as R267
    KA = R267._ka()
    out = {}
    if slp:
        recs = _recs(lab, "SLP", name, SEEDS)
        out["slp"] = {k: [r["stats"][a][b] for r in recs] for k, (a, b) in SLP_GET.items()}
        out["slp_aa"] = [(r["stats"]["NIGHT"]["aa"]["points"], r["stats"]["NIGHT"]["aa"]["se_l"]) for r in recs]
        out["slp_detail"] = {k: [r["stats"][k] for r in recs] for k in ("NIGHT", "GAP", "TXS", "DAY")}
    if name in ARMS and name != "PL":
        ka = R267.ka_rows(_recs(lab, "KA", name, SEEDS))
        out["g"] = {c: [r[c]["g"] for r in ka] for c in ("B1", "B2", "B7")}
        d7 = [r["B7"]["D"] for r in ka]
        m, se = _mse(d7)
        gm, gse = _mse(out["g"]["B7"])
        out["B7"] = {"D": m, "se": se, "g": gm, "p_expected": KA.unc(m, se, gm, gse, len(d7), "+")["p_expected"]}
        tr = _recs(lab, "TGT", name, TSEEDS)
        out["tgt"] = {r["seed"]: r["stats"] for r in tr}
        import row30_restudy as R30
        rr = _recs(lab, "R30", name, RSEEDS)
        rd = R30.readout([{"seed": r["seed"], "summary": r["stats"]} for r in rr])
        out["R30"] = {"verdict": rd["verdict"]}
    return out


# ------------------------------------------------------------------------------------------------ the score
def _pub():
    import row267_storage_refit as R267
    p = R267._pub()
    return {**{k: v for k, v in TARGETS.items()}, "B1": ("ka", p["B1"]), "B2": ("ka", p["B2"])}


def _term(kind, val, m, se):
    if kind == "band":
        lo, hi = val
        c, hw = (lo + hi) / 2, (hi - lo) / 2
        return abs(m - c) / math.sqrt(se ** 2 + (hw / 2) ** 2 + (0.25 * hw) ** 2)
    if kind == "z":
        return (m - val[0]) / math.sqrt(val[1] ** 2 + se ** 2)
    return (m - val[0]) / math.sqrt(val[1] ** 2 + val[2] ** 2 + se ** 2)  # ka: (d, se_d, widening)


def terms(rd, pub, use, ia=None):
    import numpy as np
    out = {}
    for k in use:
        kind, val = pub[k]
        v = np.asarray(rd["g"][k] if kind == "ka" else rd["slp"][k], float)
        v = v if ia is None else v[ia]
        m, se = float(v.mean()), float(v.std(ddof=1) / math.sqrt(len(v)))
        out[k] = _term(kind, val, m, se)
    return out


USE = SLP_KEYS + KA_KEYS


def probs(rds, pub, names, use=USE, ia=None, prior=None):
    import numpy as np
    ll = np.array([-0.5 * sum(t ** 2 for t in terms(rds[n], pub, use, ia).values()) for n in names])
    lp = ll + (np.log([prior[n] for n in names]) if prior else 0.0)
    p = np.exp(lp - lp.max())
    return dict(zip(names, (p / p.sum()).tolist())), dict(zip(names, ll.tolist()))


def bootstrap(rds, pub, names, use=USE):
    import numpy as np
    rng = np.random.default_rng(401)
    P = {n: [] for n in names}
    best = {n: 0 for n in names}
    for _ in range(NBOOT):
        ia = rng.integers(0, len(SEEDS), len(SEEDS))
        p, _ = probs(rds, pub, names, use, ia)
        for n in names:
            P[n].append(p[n])
        best[max(p, key=p.get)] += 1
    return {n: {"ci95": [float(np.percentile(P[n], 2.5)), float(np.percentile(P[n], 97.5))],
                "p_best": best[n] / NBOOT} for n in names}


def admissibility(rds, ref="REL"):
    CL = _CL()
    import targets as T
    bands = T.bands()
    out = {}
    for n in SCORED:
        r = rds[n]
        c1 = r["R30"]["verdict"] == "SIGN PATTERN MET"
        c2 = r["B7"]["p_expected"] >= 0.95
        se = CL.side_effects(rds[ref]["tgt"], r["tgt"], bands=bands)
        away = [] if n == ref else list(se["moved_away_from_band"])
        reasons = ([f"A1 ({r['R30']['verdict']})"] if not c1 else []) + \
                  ([f"A2 (B7 P {r['B7']['p_expected']:.2f})"] if not c2 else []) + \
                  ([f"A3 ({', '.join(away)})"] if away else [])
        out[n] = {"A1": c1, "A2": c2, "A3_away": away, "admissible": not reasons, "reasons": reasons}
    return out


def set_i(rds, it):
    """Set I per arm: L_I1, L_I2 and P(I2) (equal and priors) from the arm's unstabilised share u at NIGHT."""
    import numpy as np
    out = {}
    sd = math.sqrt(it["se"] ** 2 + it["tau2"])
    for n in SCORED:
        u = float(np.mean(rds[n]["slp"]["u_sleep"]))
        lr2 = math.log((1 + u) / 2)
        L1 = math.exp(-0.5 * ((0.0 - it["mean_log_ratio"]) / sd) ** 2)
        L2 = math.exp(-0.5 * ((lr2 - it["mean_log_ratio"]) / sd) ** 2)
        out[n] = {"u": u, "ratio_I2": (1 + u) / 2, "L_I1": L1, "L_I2": L2, "P_I2_equal": L2 / (L1 + L2),
                  "P_I2_prior_weighted": 0.25 * L2 / (0.25 * L2 + 0.75 * L1)}
    return out


def _cls_band(m, band):
    return "IN BAND" if band[0] <= m <= band[1] else ("ABOVE BAND" if m > band[1] else "BELOW BAND")


def summary_row(rd, pub):
    s = {}
    for k in USE:
        kind, val = pub[k]
        m, se = _mse(rd["g"][k] if kind == "ka" else rd["slp"][k])
        s[k] = {"mean": m, "se": se, "z_or_I": _term(kind, val, m, se)}
        if kind == "band":
            s[k]["class"] = _cls_band(m, val)
    for k in ("DAY7", "u_sleep"):
        s[k] = dict(zip(("mean", "se"), _mse(rd["slp"][k])))
    s["B7"] = rd["B7"]
    s["R30"] = rd["R30"]
    return s


# ------------------------------------------------------------------------------------------------ floor
def floor(lab, lab0, rds):
    CL = _CL()
    import numpy as np
    res, ok = {}, {}
    n0 = {f"{k}:REL": _recs(lab, k, "REL", (0,))[0]["digest"] == _recs(lab0, k, "REL", (0,))[0]["digest"]
          for k in ("KA", "TGT", "R30")}
    n0["SLP:CLK"] = _recs(lab, "SLP", "CLK", (0,))[0]["digest"] == _recs(lab0, "SLP", "CLK", (0,))[0]["digest"]
    res["N0"], ok["N0"] = n0, all(n0.values())
    n1 = {"KA_max_abs_diff": {}, "TGT_max_abs_diff": {}, "R30_digests_equal": {}}
    for s in SEEDS:
        mine = _recs(lab, "KA", "REL", (s,))[0]["stats"]["summary"]
        ref = json.loads((R267K / "ka-b1b2srcb7-n400" / "edit" / "S16T2" / f"seed{s}.json").read_text())["stats"]["summary"]
        worst = 0.0
        for d in KA_DESIGNS:
            assert set(mine[d]) == set(ref[d]), d
            for arm in mine[d]:
                assert set(mine[d][arm]) == set(ref[d][arm]), (d, arm)
                for key in mine[d][arm]:
                    for j in (0, 1):
                        worst = max(worst, abs(mine[d][arm][key][j] - ref[d][arm][key][j]))
        n1["KA_max_abs_diff"][s] = worst
    for s in TSEEDS:
        mine = _recs(lab, "TGT", "REL", (s,))[0]["stats"]
        ref = json.loads((R267K / "targets-n1500" / "edit" / "TS16T2" / f"seed{s}.json").read_text())["stats"]
        assert set(mine) == set(ref)
        n1["TGT_max_abs_diff"][s] = max((0.0 if mine[k] == ref[k] else (abs(mine[k] - ref[k]) if None not in
                                         (mine[k], ref[k]) else float("inf"))) for k in mine)
    for s in RSEEDS:
        ref = json.loads((R267K / "row30-n400" / "edit" / "S16T2" / f"seed{s}.json").read_text())
        n1["R30_digests_equal"][s] = _recs(lab, "R30", "REL", (s,))[0]["digest"] == ref["digest"]
    res["N1"] = n1
    ok["N1"] = (max(n1["KA_max_abs_diff"].values()) <= 1e-12 and max(n1["TGT_max_abs_diff"].values()) <= 1e-12
                and all(n1["R30_digests_equal"].values()))
    d0 = _recs(lab, "SLP", "CLK", (0,))[0]["digest"]
    n2 = {nm: _recs(lab, "SLP", nm, (0,))[0]["digest"] != d0 for nm in SLP_ARMS if nm != "CLK"}
    res["N2"], ok["N2"] = n2, all(n2.values())
    n3 = {}
    for nm in ("CLK", "C1"):
        aa = rds[nm]["slp_aa"]
        m = float(np.mean([x[0] for x in aa]))
        se = math.sqrt(sum(x[1] ** 2 for x in aa)) / len(aa)
        n3[nm] = {"points": m, "se_l": se, "z": m / se, "pass": abs(m / se) < 2}
    res["N3"], ok["N3"] = n3, all(v["pass"] for v in n3.values())
    fp = {}
    for k in ("NIGHT12", "GAP24"):
        ch = CL.paired_sign([y - x for x, y in zip(rds["CLK"]["slp"][k], rds["PL"]["slp"][k])], k=3.0)
        se_c = _mse(rds["CLK"]["slp"][k])[1]
        fp[k] = {"change": ch, "clk_seed_se": se_c, "pass": ch["sign"] == "+" and CL.plant_visible(ch["mean"], se_c)}
    res["FP"], ok["FP"] = fp, all(v["pass"] for v in fp.values())
    pub = _pub()

    def pseudo(rd):
        ps = dict(pub)
        for k in SLP_KEYS:
            kind, val = pub[k]
            m = _mse(rd["slp"][k])[0]
            if kind == "band":
                hw = (val[1] - val[0]) / 2
                ps[k] = ("band", (m - hw, m + hw))
            else:
                ps[k] = ("z", (m, val[1]))
        return ps
    pa, _ = probs({**rds, "PL": rds["PL"]}, pseudo(rds["PL"]), SCORED + ("PL",), use=SLP_KEYS)
    pb, _ = probs(rds, pseudo(rds["C1"]), SCORED, use=SLP_KEYS)
    res["SR"] = {"a_PL": {"P": pa, "top": max(pa, key=pa.get)}, "b_C1": {"P": pb, "top": max(pb, key=pb.get)}}
    ok["SR"] = res["SR"]["a_PL"]["top"] == "PL" and res["SR"]["b_C1"]["top"] == "C1"
    conf = {}
    for t in SCORED:
        p, _ = probs(rds, pseudo(rds[t]), SCORED, use=SLP_KEYS)
        top = max(p, key=p.get)
        conf[t] = {"picked": top, "P_picked": p[top], "P_true": p[t]}
    res["confusion"] = conf
    rs = {k: 3 * _mse(rds["CLK"]["slp"][k])[1] for k in ("NIGHT12", "GAP24", "TXS")}
    res["RES"], ok["RES"] = rs, all(v <= 1.5 for v in rs.values())
    res["ok"] = ok
    res["verdict"] = "FLOOR PASS" if all(ok.values()) else \
        "ROW 401 RIVALS: FLOOR FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    return res


# ------------------------------------------------------------------------------------------------ the read
CAVEAT = ("development evidence on spent seeds; the forms' settings were fitted to Gais, Payne, Bailes, Ellenbogen 2009 "
          "and Wilhelm and are read again here, so those are not held out; GAP24, PERS7, TXS and INTF use the 23 Nov "
          "sources, three of whose values are figure read-offs (+-1.5) and some of whose SEs are derived; the WAKE band "
          "codes Wilhelm 2008 as a feedback protocol on an inference from Backhaus 2008 (pp. 78-80 unread: UNVERIFIED); "
          "the DAY targets are the model's own curve with judged SEs; adults supply every lab value except Wilhelm's "
          "children and Potkin; a proposal is not an adoption: a default changes only by David's decision")


def read(rds):
    pub = _pub()
    it = intf_target()
    adm = admissibility(rds)
    fallback = None
    if not adm["CLK"]["admissible"] and adm["CLK"]["A3_away"]:
        fallback = list(adm["CLK"]["A3_away"])
        adm = admissibility(rds, ref="CLK")
    p_all, ll = probs(rds, pub, SCORED)
    ok = [n for n in SCORED if adm[n]["admissible"]]
    rows = {n: {"summary": summary_row(rds[n], pub), "terms": terms(rds[n], pub, USE), "logL": ll[n],
                "P_unconstrained": p_all[n], "admissibility": adm[n]} for n in SCORED}
    si = set_i(rds, it)
    out = {"rivals": rows, "intf_target": it, "set_I": si, "caveat": CAVEAT, "a3_fallback_clock_moves": fallback}
    if not ok:
        out["verdict"] = "ROW 401 RIVALS: NO ADMISSIBLE ARM (" + "; ".join(
            f"{n}: {', '.join(adm[n]['reasons'])}" for n in SCORED) + ")"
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
    head = "ROW 401 RIVALS: C1 CONFIRMED AS DEFAULT" if T == "C1" else f"ROW 401 RIVALS: PROPOSED DEFAULT {T}"
    v = (f"{head} ({pci(T)}, best in {100 * bs[T]['p_best']:.0f}% of seed resamples); "
         + ("CLEAR" if clear else "NOT SEPARATED FROM " + (", ".join(near) or "none"))
         + (f"; C1 {pci('C1')}" if "C1" in ok else "; C1 INADMISSIBLE")
         + "; INADMISSIBLE: " + (", ".join(f"{n} ({', '.join(adm[n]['reasons'])})" for n in SCORED
                                         if not adm[n]["admissible"]) or "none"))

    def at(n):
        s = rows[n]["summary"]
        return (f"AT {n}: WAKE12 {s['WAKE12']['mean']:+.1f} ({s['WAKE12']['class']}), NIGHT12 {s['NIGHT12']['mean']:+.1f} "
                f"({s['NIGHT12']['class']}), GAP24 {s['GAP24']['mean']:+.1f} (z {s['GAP24']['z_or_I']:+.2f}), PERS7 "
                f"{s['PERS7']['mean']:+.1f} (z {s['PERS7']['z_or_I']:+.2f}), TXS {s['TXS']['mean']:+.1f} (z "
                f"{s['TXS']['z_or_I']:+.2f}), DAY1 {s['DAY1']['mean']:.3f} (z {s['DAY1']['z_or_I']:+.2f}), DAY3 "
                f"{s['DAY3']['mean']:.3f} (z {s['DAY3']['z_or_I']:+.2f}), B1 z {s['B1']['z_or_I']:+.2f}, B2 z "
                f"{s['B2']['z_or_I']:+.2f}")
    v += "; " + at(T) + ("; " + at("C1") if T != "C1" else "")
    if fallback:
        v += "; THE CLOCK ITSELF MOVES " + ", ".join(fallback)
    out["verdict"] = v
    pu = p_all
    pe5, _ = probs(rds, pub, FIVE)
    pw5, _ = probs(rds, pub, FIVE, prior=PRIORS)
    b5e, b5w = max(pe5, key=pe5.get), max(pw5, key=pw5.get)
    qs = {"five": (f"FIVE RIVALS: {b5e} MOST PROBABLE (equal priors: " + ", ".join(f"{n} {pe5[n]:.3f}" for n in FIVE)
                   + f"; priors: {b5w} MOST PROBABLE, " + ", ".join(f"{n} {pw5[n]:.3f}" for n in FIVE) + ")")}
    for full, abl, label in ABLATIONS:
        qs[abl] = (f"{label}: {'NEEDED' if pu[full] > pu[abl] else 'NOT NEEDED'} (P {full} {pu[full]:.3f} v {abl} "
                   f"{pu[abl]:.3f})")
    other = max((n for n in SCORED if n != "CLK"), key=pu.get)
    qs["sleep"] = (f"SLEEP AT ALL: {'THE SLEEP-BLIND CLOCK' if pu['CLK'] > pu[other] else 'A SLEEP FORM (' + other + ')'}"
                   f" MORE PROBABLE (P CLK {pu['CLK']:.3f} v the best other arm {pu[other]:.3f})")
    wsum = sum(p.values())
    pi2_e = sum(p[n] * si[n]["P_I2_equal"] for n in ok) / wsum
    pi2_w = sum(p[n] * si[n]["P_I2_prior_weighted"] for n in ok) / wsum
    qs["interference"] = (f"INTERFERENCE: {'PROTECTION (I2)' if pi2_e > 0.5 else 'NONE (I1)'} MORE PROBABLE (P(I2) "
                          f"{pi2_e:.3f} with equal priors, {pi2_w:.3f} with; at {T} {si[T]['P_I2_equal']:.3f})")
    out["questions"] = qs
    out["questions_note"] = "per-question P is the unconstrained P over the eleven scored arms (FIVE: over C1-C5 only)"
    out["five"] = {"equal": pe5, "prior_weighted": pw5}
    sens = {}
    for lab_, use, pb in (("without_B1_B2", SLP_KEYS, pub),
                          ("GAP24_Gais_alone", USE, {**pub, "GAP24": ("z", (7.0, SE_GAIS))}),
                          ("without_TXS", tuple(k for k in USE if k != "TXS"), pub),
                          ("day_SEs_doubled", USE, {**pub, "DAY1": ("z", (TARGETS["DAY1"][1][0], 0.16)),
                                                    "DAY3": ("z", (TARGETS["DAY3"][1][0], 0.10))})):
        ps, _ = probs(rds, pb, ok, use=use)
        sens[lab_] = {"P": ps, "top": max(ps, key=ps.get)}
    out["sensitivity"] = sens
    return out


def report():
    lab, lab0 = labs()
    rds = {n: reading(lab, n, slp=(n != "REL")) for n in ARMS}
    f = floor(lab, lab0, rds)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "floor.json").write_text(json.dumps(f, indent=1, default=float) + "\n")
    print(f["verdict"], json.dumps(f["ok"]))
    res = {"design": "diag/row401_rivals.py docstring (pre-registration committed alone before any build or run)",
           "label": "development evidence on spent seeds; a proposal, nothing adopted, no default changed",
           "commit": lab.meta["commit"], "release_base": {"REL": REL, "HARNESS": HARNESS}, "seeds": list(SEEDS),
           "target_seeds": list(TSEEDS), "r30_seeds": list(RSEEDS), "arms": ARMS, "targets": TARGETS,
           "floor": f["verdict"],
           "readings": {n: {k: v for k, v in rds[n].items() if k in ("slp", "slp_aa", "B7", "R30")} for n in ARMS}}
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
    {"run": run, "report": report, "smoke": smoke}[sys.argv[1]]()
