"""
Fix-queue row 266, part 4 (22 Nov 2026; decision): FACT_FIX_GROWTH, a second default-off switch that needs FACT_FIX,
setting the fact engine's stability growth so that the testing effect FACT_FIX reversed comes back with the source's sign.
DEVELOPMENT EVIDENCE ON SPENT SEEDS. No default changes; adoption is David's. This docstring is the pass rule; it
was committed alone (with its two scratch variables under not_data in data/data-sources.json), before the build and
before any run of this script.

THE DEFECT (diag/README.md, "Row 266, the fix"; out/row266-fact-fix/result.json). FACT_FIX 1 repairs single-study
retention, but P9_testing's d goes .225 -> -.091 (DV2 seeds 0-9; tested .637, restudied .652 at 7 days) and restudy (SS)
keeps .790 of its immediate level at a week, above ST's .747. At the first-study stability 11 days a success multiplies
stability by about 1.18 (growth ~ S^-0.17 x (exp(.8 (1 - p)) - 1) with p near .89 at an immediate test), P9's retrieval
arm has no feedback so a failure halves stability, and a restudy still multiplies it.

THE SOURCE (read in full in this repo: diag/SOURCE-CHECKS.md, "Roediger & Karpicke 2006"; numbers there checked against
the paper). Roediger & Karpicke 2006, Psychological Science 17(3) 249-255, doi:10.1111/j.1467-9280.2006.01693.x.
Retained ratio rr0(7 d) = one-week final recall / five-minute final recall of the same arm:
  Exp 1 (Fig. 1 p. 250, text p. 251): ST 56/75 = .747; SS 42/81 = .519.
  Exp 2 (pp. 251-253): SSST 56/78 = .718; STTT 61/71 = .859; SSSS 40/83 = .482.
MISMATCH, stated: undergraduates, prose passages scored in idea units, free recall, tests WITHOUT feedback, study and test
periods of minutes; the engine's learners are pupils of about 10, its facts are isolated items, all practice is at one
time point. The engine's five-minute (0-day) recall is the same in every arm: R is clipped at .95 and R(0) = 1 for any
stability above 0, and the fast term is MEM_FAST in every arm, so the engine cannot show restudy's five-minute advantage
(RK: SS 81 > ST 75; SSSS 83 > STTT 71). Its ratio contrasts are therefore contrasts of the one-week level alone. And with
difficulty mean 2.0 the ratio has a ceiling near .79 (R at its clip and the fast term gone after a week), below STTT's
.859.

THE BUILD (world.py; default FACT_FIX_GROWTH 0 = FACT_FIX as on main, bit-identical; FACT_FIX_GROWTH 1 with FACT_FIX 0
raises ValueError in fact_update_stability). FACT_FIX_GROWTH changes three numbers read only by fact_update_stability
(the fact engine's one copy of the stability rule, row 266): with the flag on it reads
  FACT_G_S_STUDY     in place of FACT_S_STUDY  (a first study's stability),
  FACT_G_STAB        in place of G_STAB        (the success growth scale, inside the same growth equation),
  FACT_G_STUDY_FRAC  in place of STUDY_FRAC    (a later study's share of the growth; also the "one study" of the
                                                feedback rule, row 266 part 2).
G_STAB, S_EXP, R_EFF, FAIL_FRAC, STUDY_FRAC, S0 and FACT_S_STUDY themselves are not changed, so update_stability,
attempt(), restudy() and evaluator/workarounds.py (the skill-item engine) are untouched: the change does NOT reach skill
items. Nothing shown here says it should; the skill engine's restudy and success rules are fitted to targets that the
fact readouts do not see. S_EXP (.17) and R_EFF (.8) are kept: over the stabilities these paradigms reach (6-25 days)
S^-0.17 varies only between .73 and .58, so S_EXP and G are nearly redundant here and one of them suffices; R_EFF's
desirable-difficulty term is what makes spaced retrieval gain more than immediate retrieval, which SP1f reads.

THE SETTINGS AND THEIR DERIVATION (a numpy replica of the engine's fact equations, as row 266 part 1: fact_recall_p
and fact_update_stability with world.py's constants, difficulty N(2.0, 0.7) from stream 7701, FACT_SD .46, N 10000-40000,
no world; the replica is `derive` below and is not a readout of this script. Its RK arms: S = a study (p 0, as every
fact-paradigm study), T = a retrieval WITHOUT feedback (RK's), all at one time; ratio = mean expected recall at +7 d /
at +0. At FACT_FIX 1 it gives SS .789 (row 266 fix's FACTS: .790), ST with feedback r(7 d) .745 (.747), P9 d -.054
(DV2 -.091, FACTS seeds 0-3 -.076: the replica runs .02-.04 above the engine).)
 (1) FACT_G_STUDY_FRAC = 0.0 (was STUDY_FRAC .2). In the engine every arm's 0-day recall is identical, so SSSS >= SS >= S
     at a week, with equality exactly when a later study adds nothing. RK's restudy ratios fall with more restudy (SS .519
     in Exp 1, SSSS .482 in Exp 2): no positive share is consistent with that order and the engine has no negative one,
     so the share is the boundary value 0. Consequence, stated: a later study of a fact, including the study that follows
     a failure with the answer shown (row 266's feedback rule), adds nothing to stability; that rule's outcome is its
     lower edge (S x FAIL_FRAC, "the answer adds nothing"), still never above the success. Kornell, Hays & Bjork 2009
     (FB_S's citation) remains unread.
 (2) FACT_G_S_STUDY: lowered from 11.0. With 11.0 a single study's ratio is .715, and by (1) SS = SSSS = S, so SS cannot
     come below .715 against RK's .519 (its band below tops at .669). (3) FACT_G_STAB: with G_STAB 3.0 the largest P9 d
     on a coarser grid (first-study stability 4 to 8) is .25 (at 7), at the band's lower edge.
     (2) and (3) were chosen together by grid search on the replica: FACT_G_S_STUDY 6.0 to 7.75 by .25, FACT_G_STAB 8 to 20
     by 1, minimising the summed squared deviation of the five arms' ratios from RK's, subject to the replica's P9 d in
     [.30, .80] (the registered P9 band [.20, .90] less .10 at each edge, for the replica's .02-.04 offset and the seed
     spread). Minimum: FACT_G_S_STUDY 6.75, FACT_G_STAB 15.0 (squared deviation .0297, replica d .793, at the
     constraint). Disclosed: an exploratory copy of the grid filtered d after rounding it to three places and so kept
     6.5 and 13.0 (deviation .0288, d .8003 unrounded, just outside); `derive` as committed filters the unrounded d and
     returns 6.75 and 15.0, which are the settings. The optimum lies on the d constraint: the closer to the source ratios,
     the larger d.
     The source alone would choose otherwise, and that is disclosed: SS at .519 needs a first-study stability near 4.9,
     and then every growth giving ST near .747 gives a P9 d of 1.05 to 1.3 (replica, S1 5, G 10-25), outside the
     registered band [.20, .90]. That band does not contain RK Exp 2's own one-week d (1.26; targets.yaml's P9_testing
     derivation says so). The settings trade the source ratios for the registered band; the band is not changed here.
     FACT_G_STAB 13.0 has no source of its own: it is set by this fit, and its p-dependence (R_EFF) and its decline with S
     (S_EXP) are the world's unsourced judgements, as before.
REPLICA AT THE SETTINGS (rounded once; these are the replica's, not readouts): rr0(7 d) S .597, SS .597, ST .715, SSST
.715, STTT .763, SSSS .597; P9 d .780 (N 40000, 5 difficulty draws), tested .678, restudied .542 (7 d); ST with feedback
(row 266's arm) training .869, r(1 d) .895, r(7 d) .715; at difficulty 3.0 r(1 d) .810, r(7 d) .549; latent SD at 1 day
.074. Plants (below): restudy share .2 gives SS .789 (+.192); FACT_G_STAB 3.0 gives STTT .658 (-.105); FACT_G_S_STUDY
11.0 gives S .715 (+.118).

THE BANDS (fixed here, before any run). Retained ratio rr0(7 d), mean over seeds, difficulty 2.0. Each band is RK's value
+-.15, intersected with row 266's committed 7-day band [.40, .95]; .15 is row 266's statement that the sources disagree
by about .14 at a week (diag/README.md, "Row 266", readout ceiling), rounded up. Wider for no reason given: none.
  ST [.597, .897]   SS [.400, .669]   SSST [.568, .868]   STTT [.709, .950]   SSSS [.400, .632]
  P9's own update sequence (P9T: study then three retrievals without feedback = STTT; P9S: study then three restudies
  passing the current recall p, as patterns.p9_testing does): P9T in STTT's band, P9S in SSSS's band.
  DIRECTION (RK's, every one by Exp 1 or Exp 2): ST > SS, STTT > SSSS, SSST > SSSS, STTT > SSST, P9T > P9S, each a seed
  mean difference above 0.

THE READOUTS (a clone lab, lab/clone_lab.py, Lab.freeze_applied: head/ = the commit before the build, edit/ = HEAD with it;
R266G_SCRATCH/lab; per-seed records kept in out/row266-fact-growth/records/). Specs: base {}; fix1 {FACT_FIX 1}; growth
{FACT_FIX 1, FACT_FIX_GROWTH 1}; rel (the release base, diag/row115_eval_defaults.py's REL: G9 1, G9_F1_SESS 4,
G9_F1_RTRACE True, G9_R102 1, OCC_SD .32); relg (rel + growth). Seeds spent only. The harness modules (this script,
row266_fact_fix, row250_elim_correct) are imported from edit/diag on both trees (row 266's Amendment 3); the simulator
modules come from each job's tree.
  P1 readouts, seed 0 (row 266's set): MAIN (row250_elim_correct.readout_main, C2, N 1500), TGT (the 33 C2 targets), KA
     (the known-answer battery, N 400), WORLD (row266_fact_fix.readout_world, 60 days), EVAL a, b, d, e (Readout.design)
     and c (row266_fact_fix.readout_evalc). Each also WRAPPED: the same readout with FACT_FIX 1 merged into the spec by
     readout_wrapped (head/ can run only the empty spec, but its FACT_FIX exists, so the wrapper runs FACT_FIX 1 on both
     trees with identical code).
  FACTS (readout_facts): row 266's C2 world warmed to school day 180, N 1500, 20 fresh TYPING facts, difficulty from stream
     7701: row 266's ST arm with feedback (row266_fact_fix._arm, diff 2.0 and 3.0) with its rule diagnostics; the RK arms
     S, SS, ST, SSST, STTT, SSSS, P9S above (one branch each, tests without feedback); the plants; a determinism null;
     patterns.p9_testing, sp1f_spacing and ldf_practice on the same warm world. Specs fix1 and growth (seeds 0-3), rel and
     relg (seeds 0-3).
  DV2 (readout_main_ov): patterns.main at discrimination_v2's BASE_OV (harness flags HARNESS_1101, HARNESS_1101B,
     HARNESS_IAFM) plus the spec's constants, N 1500, every stat; its TAG carries the spec's hash (two specs of one seed
     cannot share an output file). Specs base (seed 0, for P3.0), growth (0-9), rel and relg (0-9: the release base).
     The base for P3a is discrimination_v2 Amendment 3's base runs (R266G_BASE, seeds 0-9), whose code fingerprint matches
     world.py and patterns.py at an earlier commit^ (the commit before FACT_FIX; checked before writing this): HEAD's simulator
     files differ from those only by FACT_FIX, which row 266's P1 showed bit-identical when off. So the base is used if
     the fingerprint matches ^ AND DV2 base on edit/, seed 0, equals base-seed0's stats exactly (P3.0); else
     the base is run on edit/, seeds 0-9, and that is recorded.
  BEFORE (reported, not run): FACT_FIX 1's DV2 and FACTS records, out/row266-fact-fix/records/ (made on an earlier commit's
     simulator files, unchanged on HEAD; P1's wrapped readouts show fix1 on edit/ equals FACT_FIX 1 on head/).

PASS RULE (fixed here, before any run).
  P1 NULL, seed 0, every P1 readout: (a) base, edit/ against head/: digests identical (everything off = head); (b) the
     wrapped readouts (FACT_FIX 1, FACT_FIX_GROWTH at its default 0), edit/ against head/: identical (the new flag off =
     FACT_FIX 1 as on main). If not: "P1 FAIL", nothing else is run or read.
  P2 FIXES THE CONTRAST (edit/ growth).
     P2.0 preconditions, every one before P2 is read: R0 FACTS at fix1 on edit/ reproduces row 266 fix's committed
          per-seed ST d2.0 training and retention at 0, 1, 2, 7 days (out/row266-fact-fix/result.json, P2.fix) to 1e-12
          and its per-seed P9 numbers (its kept FACTS records) exactly, seeds 0-3; NULL the ST arm run twice on two
          branches is identical, every seed and spec; FLOOR each plant, set on the module with growth on and restored
          (asserted), moves its arm the predicted way by more than half the replica's move, every seed 0-3:
          F1 FACT_G_STUDY_FRAC .2: SS ratio up by > .10; F2 FACT_G_STAB 3.0: STTT ratio down by > .05; F3 FACT_G_S_STUDY
          11.0: S ratio up by > .06. If one fails: "P2 NOT READ" with the precondition.
     P2a TESTING EFFECT: P9_testing d (DV2 growth, seeds 0-9, mean) > 0 and in [.20, .90].
     P2b RATIOS: each of ST, SS, SSST, STTT, SSSS, P9T, P9S (FACTS growth, seeds 0-3, mean) inside its band above; and
         each DIRECTION above holds.
     P2c ROW 266 STILL HOLDS (row 266's rule, unchanged, FACTS growth seeds 0-3): ST-with-feedback d2.0 verdict "IN
         BAND" (training [.40, .97], r(1 d) [.70, 1.15], r(7 d) [.40, .95]); feedback not inverted on every seed (no
         failure with the answer shown above its success counterfactual, computed with the growth constants in force, by
         more than 1e-9 days; mean stability and mean 7-day recall after a failure <= after a success); latent SD at 1
         day in [.0428, .1044].
  P3 NO HARM (paired seeds).
     P3.0 as above.
     P3a TARGETS: every targets.yaml entry with role tuned or held-out and a band, base against growth, seeds 0-9, row 262's
         verdict code (row266_fact_fix._p3a, imported): IN->OUT or computable->NOT COMPUTABLE is a harm (EDGE reported,
         still a harm); OUT->IN reported.
     P3b KNOWN ANSWERS: head/ base against edit/ growth, known_answers.SEEDS (lab.ka_side_effects): any verdict change.
     P3c RELEASE BASE: P3a's rule on DV2 rel against relg, seeds 0-9 (both run here).
     P3 passes with no harm in P3a, P3b, P3c.
  REPORTED, NOT CRITERIA, each with its direction: P9_testing d and both levels, base / fix1 / growth (DV2 seeds 0-9) and
     fix1 / growth (FACTS seeds 0-3), and on the release base (rel / relg, DV2 and FACTS); every arm's ratio at fix1 and
     growth; SP1f_best_gap and SP1f_means, LDf_low and LDf_high (FACTS; Cepeda et al. and LD's sources are not re-read
     here, so no direction is called right or wrong); diff 3.0; the plants' moves; B1, B2 and B9 (g, sign, verdict, z);
     every DV2 stat that moves by 3 base SDs, on both bases; the release-base FACTS against P2's bands.
  DECISION: "VALID CANDIDATE (P1, P2, P3 pass)" or "NOT A CANDIDATE: " followed by each failed criterion.

QUIT_CURVE (another session tests it): every readout runs it at its world default. The fact engine reads no quitting state
and FACT_FIX_GROWTH changes only fact_update_stability, so P2 cannot depend on it.

AMENDMENT 1 (22 Nov 2026, during the run: P1 had passed and every FACTS record (fix1, growth, rel, relg) was written,
and their RK-arm ratios, P9, SP1f and LDf seed means had been printed and seen; the DV2 growth, KA and release-base DV2
runs had not finished and none of them had been read). A source for the feedback rule arrived from the main session:
Kornell, Hays & Bjork 2009, J Exp Psychol: Learning, Memory, and Cognition 35(4) 989-998, doi:10.1037/a0015729 (supplied
by David; read here pp. 991-996): final cued recall of initially unretrievable items, a failed attempt then the answer
("test") against reading the pair ("read-only"): Exp 1 (equal answer time, 5 min) .41 vs .31, d .58 (p. 991); Exp 2
(equal trial time) .32 vs .32 (p. 992); Exp 3 weak associates .71 vs .50, d 1.49 (p. 994); Exp 4 equal time .67 vs .55,
d .38 (p. 994); Exp 5 the same at 38 h .47 vs .35, d .94, "approximately 12 percentage points" at both delays (p. 995);
Exp 6 between participants .69 vs .60, d .44 (p. 995). Rough upper guide, confounded by item selection: items answered
correctly at study were recalled 100% of the time against 73% (Exp 1, p. 991) and 70% (Exp 2, p. 992) for the rest.
MISMATCH: UCLA undergraduates; fictional trivia and weak associates; final tests at 5 min and 38 h; items new to the
learner (no earlier study), where the engine's fact paradigms fail a fact that was studied first.
What this changes: the "unverified, band widened" marking of row 266's feedback rule is replaced by this source. Because
the FACTS records were written and partly seen before it arrived, NO CRITERION CHANGES: P2c keeps its committed rule, and
the source is applied as a REPORTED check (`khb` in result.json, from the constants in force and the FACTS records), per
spec: (a) a NEW fact, failure then the answer, against one study of it: with FACT_FIX the rule gives the first-study
stability to both (S x FAIL_FRAC = 0, then one study), so recall is equal: KHB Exp 2's equality holds and Exp 3-6's
advantage (about 8-21 points) is not reproduced; (b) a STUDIED fact (the engine's ST arm), failure then the answer,
against one more study of it: the mean stability after a failure, the study counterfactual S x (1 + share x
(grow(S, p 0) - 1)) and the success's. KHB's reading (at least one study's worth, below a success) is checked on that
order. A rule meeting it would be a further part, not this one.

Reads no corpus. Scratch: R266G_SCRATCH (the lab). Base runs: R266G_BASE. Aggregates: out/row266-fact-growth/.
    python3 diag/row266_fact_growth.py derive                                             # the replica (no world)
    R266G_SCRATCH=<dir> R266G_BASE=<runs dir> python3 diag/row266_fact_growth.py run      # P1, P2, P3, report
    R266G_SCRATCH=<dir> R266G_BASE=<runs dir> python3 diag/row266_fact_growth.py report
"""
from __future__ import annotations

import contextlib
import hashlib
import itertools
import json
import os
import subprocess
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
WM = HERE.parent
OUT = WM / "out" / "row266-fact-growth"
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL
FACT_SEEDS = (0, 1, 2, 3)
DV2_SEEDS = tuple(range(10))
BASE_OV = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_IAFM=1"  # discrimination_v2.BASE_OV
PRE_FACT_FIX = layout.history('the commit before an earlier commit')
SIM_MODULES = ("world.py", "patterns.py", "response.py", "open_tasks.py", "consolidate.py", "iafm.py", "targets.py")
DESIGNS = ("a-spaced-retrieval", "b-worked-examples-fading", "c-third-grade-leaderboard", "d-catalogue-adult-italian",
           "e-single-pack-retrieval")
COMP_Q, DIFF_SEED = 3, 7701  # row 266's
SETTINGS = {"FACT_G_S_STUDY": 6.75, "FACT_G_STAB": 15.0, "FACT_G_STUDY_FRAC": 0.0}
GROW = {"FACT_FIX": 1, "FACT_FIX_GROWTH": 1}
REL = {"G9": 1, "G9_F1_SESS": 4, "G9_F1_RTRACE": True, "G9_R102": 1, "OCC_SD": 0.32}  # row115_eval_defaults REL
RK = {"ST": 56 / 75, "SS": 42 / 81, "SSST": 56 / 78, "STTT": 61 / 71, "SSSS": 40 / 83}
HALF, OUTER = 0.15, (0.40, 0.95)
BANDS = {k: (max(OUTER[0], v - HALF), min(OUTER[1], v + HALF)) for k, v in RK.items()}
BANDS["P9T"], BANDS["P9S"] = BANDS["STTT"], BANDS["SSSS"]
ARMS = {"S": "S", "SS": "SS", "ST": "ST", "SSST": "SSST", "STTT": "STTT", "SSSS": "SSSS", "P9S": "SSSS"}
DIRECTIONS = (("ST", "SS"), ("STTT", "SSSS"), ("SSST", "SSSS"), ("STTT", "SSST"), ("P9T", "P9S"))
PLANTS = {"F1": ("FACT_G_STUDY_FRAC", 0.2, "SS", +0.10), "F2": ("FACT_G_STAB", 3.0, "STTT", -0.05),
          "F3": ("FACT_G_S_STUDY", 11.0, "S", +0.06)}


# ------------------------------------------------------------------------------------------------ replica (derive)
def derive():
    """The numpy replica of the fact equations and the grid behind the settings (docstring); no world, no readout."""
    FSRS_C, FSRS_F, G0, S_EXP, R_EFF, FAIL, SF0, S0 = 0.5, 19 / 81, 3.0, 0.17, 0.8, 0.5, 0.2, 1.0

    def setup(N, dm=2.0, seed=1, sd=0.46):
        r = np.random.default_rng(seed)
        D = np.tile(np.random.default_rng(DIFF_SEED).normal(dm, 0.7, 20), (N, 1))
        return D, np.repeat(sd * r.standard_normal(N)[:, None], 20, 1), r

    def rec(S, t, D, U):
        R = np.clip(np.where(S > 0, (1 + FSRS_F * t / np.maximum(S, 1e-6)) ** -FSRS_C, 0.), .02, .95)
        return 1 / (1 + np.exp(-(np.log(R / (1 - R)) + 1.2 * np.exp(-t / 1.2) - D + U)))

    def grow(S, p, G):
        return 1 + G * np.maximum(S, 1e-6) ** -S_EXP * (np.exp(R_EFF * (1 - p)) - 1)

    def study(S, p, s1, G, sf):
        return np.where(S > 0, S * (1 + sf * (grow(S, p, G) - 1)), s1)

    def arm(seq, s1, G, sf, N, dm=2.0):
        D, U, r = setup(N, dm)
        S = np.zeros_like(D)
        for c in seq:
            if c == "S":
                S = study(S, np.zeros_like(D), s1, G, sf)
            else:
                p = rec(S, 0, D, U)
                y = r.random(p.shape) < p
                S = np.where(y, np.where(S > 0, S * grow(S, p, G), S0), S * FAIL)
        return rec(S, 7, D, U).mean() / rec(S, 0, D, U).mean()

    def p9(s1, G, sf, N, reps=3):
        out = []
        for k in range(reps):
            r = np.random.default_rng([3, k])
            D = np.tile(r.normal(2.0, 0.7, 20), (N, 1))
            U = np.repeat(0.46 * r.standard_normal(N)[:, None], 20, 1)
            ret = np.arange(20)[None, :] % 2 == np.arange(N)[:, None] % 2
            S = study(np.zeros_like(D), np.zeros_like(D), s1, G, sf)
            for _ in range(3):
                p = rec(S, 0, D, U)
                y = r.random(p.shape) < p
                S = np.where(ret, np.where(y, S * grow(S, p, G), S * FAIL), S * (1 + sf * (grow(S, p, G) - 1)))
            y = r.random(D.shape) < rec(S, 7, D, U)
            t, s = y[ret].reshape(N, 10).mean(1), y[~ret].reshape(N, 10).mean(1)
            out.append((t.mean() - s.mean()) / np.sqrt((t.var(ddof=1) + s.var(ddof=1)) / 2))
        return float(np.mean(out))

    rows = []
    for s1, G in itertools.product(np.arange(6.0, 7.76, 0.25), np.arange(8.0, 20.1, 1.0)):
        a = {k: float(arm(k, float(s1), float(G), 0.0, 10000)) for k in RK}
        d = p9(float(s1), float(G), 0.0, 20000)
        rows.append({"S1": float(s1), "G": float(G), "d": d, "err": sum((a[k] - RK[k]) ** 2 for k in RK), **a})
    ok = sorted([r for r in rows if 0.30 <= r["d"] <= 0.80], key=lambda r: r["err"])
    print("best under d in [.30, .80]:", ok[0])
    print("FACT_FIX 1 (S1 11, G 3, share .2):", {k: round(float(arm(k, 11.0, G0, SF0, 20000)), 3) for k in RK},
          "P9 d", round(p9(11.0, G0, SF0, 20000), 3))
    return ok[0]


# ------------------------------------------------------------------------------------------------ readouts (job side)
def _eff(W):
    if W.FACT_FIX_GROWTH:
        return W.FACT_G_S_STUDY, W.FACT_G_STAB, W.FACT_G_STUDY_FRAC
    return W.FACT_S_STUDY, W.G_STAB, W.STUDY_FRAC


def _ov(spec, extra=()):
    return [f"{k}={v}" for k, v in spec.get("set", {}).items()] + list(extra)


def _set(W, spec):
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"


def readout_wrapped(root, spec, seed, params):
    """Another readout with params['set'] merged into the spec's constants (P1b: FACT_FIX 1 on head/ and edit/ alike)."""
    import __main__  # the job process runs lab/clone_lab.py as __main__ (its job_main)
    READOUTS = __main__.READOUTS
    merged = {**spec, "set": {**spec.get("set", {}), **params["set"]}}
    return READOUTS[params["inner_kind"]](root, merged, seed, params["inner"])


def _rk_arm(W, P, w, seq, p9_restudy=False, diff_mean=2.0):
    """RK's design on 20 fresh facts on one branch: S a study (p 0, or the current recall p for P9's restudy after the
    first), T a retrieval WITHOUT feedback; all at cal0. Returns per-learner mean expected recall at +0 and +7 days."""
    b = W.branch(w)
    n = W.N_LEARNERS
    every, items, diff, recall_p = P._facts(b, W.comp(W.TYPING, COMP_Q), diff_mean, DIFF_SEED)
    if not ((b.stab[every, items] == 0).all() and (b.last_seen[every, items] < 0).all()):
        raise SystemExit("NOT FRESH: NOT READ")
    cal0 = W.calendar(b.day)
    zeros = np.zeros(len(items))
    for i, c in enumerate(seq):
        if c == "S":
            p = recall_p(cal0) if (p9_restudy and i) else zeros
            W.fact_update_stability(b, every, items, None, p, cal0, study=True)
        else:
            p = recall_p(cal0)
            y = b.rng.random(len(p)) < p
            W.fact_update_stability(b, every, items, y, p, cal0)
        b.last_seen[every, items] = cal0
    r0, r7 = recall_p(cal0).reshape(n, -1).mean(1), recall_p(cal0 + 7).reshape(n, -1).mean(1)
    return {"ret0": float(r0.mean()), "ret7": float(r7.mean()), "ratio": float(r7.mean() / r0.mean()),
            "stab_geo": float(np.exp(np.log(b.stab[every, items].astype(float)).mean()))}


def _rk_all(W, P, w):
    return {k: _rk_arm(W, P, w, seq, p9_restudy=(k == "P9S")) for k, seq in ARMS.items()}


def _st_diag(W, r, s_succ):
    """Row 266's rule diagnostics on its ST arm, with the success counterfactual under the constants in force."""
    _, G, _ = _eff(W)
    y, s_pre, p, stab = r["y"], r["s_pre"], r["p"], r["stab"]
    grow = 1 + G * np.maximum(s_pre, 1e-6) ** -W.S_EXP * (np.exp(W.R_EFF * (1 - p)) - 1)
    succ_cf = np.where(s_pre > 0, s_pre * grow, W.S0)
    p7 = r["recall_p"](r["cal0"] + 7)
    return {"stab_after_success": float(stab[y].mean()), "stab_after_failure": float(stab[~y].mean()),
            "ret7_after_success": float(p7[y].mean()), "ret7_after_failure": float(p7[~y].mean()),
            "max_excess_over_success_cf": float((stab[~y] - succ_cf[~y]).max()), "n_fail": int((~y).sum()),
            "first_study_stab": float(s_pre.mean()), "first_study_expected": float(s_succ)}


def readout_facts(root, spec, seed, params):
    """FACTS (docstring): row 266's ST arm, the RK arms, the plants, the null, P9/SP1f/LDf on one warm world."""
    import row266_fact_fix as F  # from edit/diag (the job's pythonpath)
    os.environ["OVERRIDE"] = ",".join(F._c2() + _ov(spec))
    import world as W
    import patterns as P
    _set(W, spec)
    assert W.N_LEARNERS == int(params["n"]) and not hasattr(W, "WD_CLOCK")
    w = W.build(seed)
    while w.day < int(params["day"]):
        W.school_day(w)
    rec = {"seed": seed, "fact_fix": int(W.FACT_FIX), "growth": int(W.FACT_FIX_GROWTH), "eff": list(_eff(W)),
           "cal0": int(W.calendar(w.day)), "st": {}}
    a1, a2 = F._arm(W, P, w, 2.0, "ST"), F._arm(W, P, w, 2.0, "ST")
    rec["null_identical"] = bool(all(np.array_equal(a1["ret"][t], a2["ret"][t]) for t in F.TIMES)
                                 and np.array_equal(a1["train"], a2["train"]))
    del a2
    for dm in F.DIFFS:
        r = a1 if dm == 2.0 else F._arm(W, P, w, dm, "ST")
        s = F._summ(r)
        s["diag"] = _st_diag(W, r, _eff(W)[0])
        rec["st"][f"d{dm}"] = s
        del r
    del a1
    rec["rk"] = _rk_all(W, P, w)
    if W.FACT_FIX_GROWTH:
        rec["plants"] = {}
        for pid, (name, val, armk, _) in PLANTS.items():
            old = getattr(W, name)
            setattr(W, name, type(old)(val))
            try:
                rec["plants"][pid] = _rk_arm(W, P, w, ARMS[armk])
            finally:
                setattr(W, name, old)
            assert getattr(W, name) == SETTINGS[name], name
    rec["p9"] = {k: float(v) for k, v in P.p9_testing(w).items()}
    rec["sp1f"] = P.sp1f_spacing(w)
    rec["ldf"] = P.ldf_practice(w)
    return {"stats": rec, "digest": hashlib.sha256(json.dumps(rec, sort_keys=True, default=float).encode()).hexdigest()}


def readout_main_ov(root, spec, seed, params):
    """patterns.main at discrimination_v2's BASE_OV plus the spec's constants: every stat (row266_fact_fix.readout_dv2,
    with a TAG carrying the spec's hash)."""
    os.environ["OVERRIDE"] = ",".join([BASE_OV] + _ov(spec))
    h = hashlib.sha256(json.dumps(spec, sort_keys=True).encode()).hexdigest()[:8]
    os.environ["TAG"] = f"r266g-{h}-s{seed}"
    import world as W
    _set(W, spec)
    import patterns as P
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = Path(P.__file__).with_name("out") / f"patterns-{P.VERSION}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    stats = json.loads(json.dumps(d["stats"], default=float))
    return {"stats": stats, "digest": hashlib.sha256(json.dumps(stats, sort_keys=True).encode()).hexdigest()}


# ------------------------------------------------------------------------------------------------ lab (parent side)
def _first_build_commit():
    log = subprocess.check_output(["git", "log", "--format=%H", "-S", "FACT_FIX_GROWTH", "--", "world.py"], cwd=WM,
                                  text=True).split()
    assert log, "the build is not committed"
    return log[-1] + "^"


def _lab():
    sys.path.insert(0, str(WM))
    from lab.clone_lab import Lab, Readout
    scr = os.environ.get("R266G_SCRATCH")
    assert scr, "set R266G_SCRATCH"
    lab = Lab(Path(scr) / "lab", keep=OUT / "records")
    if not lab.meta_path.exists():
        lab.freeze_applied(base=_first_build_commit(), extra_files=[
            f"{WMREL}/diag/row266_fact_growth.py", f"{WMREL}/diag/row266_fact_fix.py",
            f"{WMREL}/diag/row250_elim_correct.py", f"{WMREL}/checks.py"])
    for name, spec in (("base", {}), ("fix1", {"set": {"FACT_FIX": 1}}), ("growth", {"set": dict(GROW)}),
                       ("rel", {"set": dict(REL)}), ("relg", {"set": {**REL, **GROW}})):
        lab.add_spec(name, spec)
    P1R = {"MAIN": Readout.custom("row250_elim_correct:readout_main", {"n": 1500}, name="main-c2-n1500"),
           "TGT": Readout.targets(1500), "KA": Readout.ka(),
           "WORLD": Readout.custom("row266_fact_fix:readout_world", {"days": 60}, name="world-c2-d60")}
    for d in DESIGNS:
        P1R[f"EVAL:{d}"] = Readout.design(d) if d != "c-third-grade-leaderboard" else Readout.custom(
            "row266_fact_fix:readout_evalc", {"design": d, "n": 400}, name=f"evalc-{d}-n400")
    WR = {k: Readout.custom("row266_fact_growth:readout_wrapped",
                            {"inner_kind": r.kind, "inner": r.params, "set": {"FACT_FIX": 1}}, name=f"fix1-{r.name}")
          for k, r in P1R.items()}
    R = {"FACTS": Readout.custom("row266_fact_growth:readout_facts", {"n": 1500, "day": 180}, name="facts-c2-d180"),
         "DV2": Readout.custom("row266_fact_growth:readout_main_ov", {}, name="main-ov")}
    return lab, P1R, WR, R


def _jobs(lab, rd, tree, spec, seeds):
    return [lab.job(rd, tree, spec, s, pythonpath=[lab.dir / "edit" / WMREL / "diag"]) for s in seeds]


def _p1(lab, P1R, WR):
    out = {}
    for tag, RR in (("a_base", P1R), ("b_fix1", WR)):
        for name, rd in RR.items():
            h, e = (lab.load(rd, t, "base", [0], strict=True) for t in ("head", "edit"))
            out[f"{tag}:{name}"] = {"head": h[0]["digest"] if h else None, "edit": e[0]["digest"] if e else None,
                                    "identical": bool(h and e and h[0]["digest"] == e[0]["digest"])}
    return out


def run():
    lab, P1R, WR, R = _lab()
    W2 = dict(workers=2, nice=15)
    print(lab.run([j for RR in (P1R, WR) for rd in RR.values() for t in ("head", "edit")
                   for j in _jobs(lab, rd, t, "base", [0])], **W2), flush=True)
    p1 = _p1(lab, P1R, WR)
    print("P1", {k: v["identical"] for k, v in p1.items()}, flush=True)
    if not all(v["identical"] for v in p1.values()):
        return report()
    print(lab.run([j for sp in ("fix1", "growth", "rel", "relg") for j in _jobs(lab, R["FACTS"], "edit", sp, FACT_SEEDS)]
                  + _jobs(lab, R["DV2"], "edit", "base", [0]) + _jobs(lab, R["DV2"], "edit", "growth", DV2_SEEDS), **W2),
          flush=True)
    if not _p30(lab, R)["ok"]:
        print(lab.run(_jobs(lab, R["DV2"], "edit", "base", DV2_SEEDS), **W2), flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    ka = lab.ka_side_effects("growth", preflight=False, **W2)
    (OUT / "ka.json").write_text(json.dumps(ka, indent=1, default=float) + "\n")
    print(lab.run(_jobs(lab, R["DV2"], "edit", "rel", DV2_SEEDS) + _jobs(lab, R["DV2"], "edit", "relg", DV2_SEEDS), **W2),
          flush=True)
    return report()


# ------------------------------------------------------------------------------------------------ report
def _ms(v):
    v = np.asarray(v, float)
    return {"mean": float(v.mean()), "se": float(v.std(ddof=1) / np.sqrt(len(v))), "per_seed": v.tolist()}


def _facts_table(recs):
    import row266_fact_fix as F
    out = {"st": {}, "rk": {}, "p9": {k: _ms([r["p9"][k] for r in recs]) for k in recs[0]["p9"]},
           "sp1f_best_gap": [r["sp1f"]["SP1f_best_gap"] for r in recs],
           "sp1f_means": {str(g): _ms([r["sp1f"]["SP1f_means"][i] for r in recs]) for i, g in enumerate((1, 3, 7, 14, 28))},
           "ldf": {k: _ms([r["ldf"][k] for r in recs]) for k in recs[0]["ldf"]}}
    for d in recs[0]["st"]:
        A = {f: {t: _ms([r["st"][d][f][t] for r in recs]) for t in recs[0]["st"][d][f]}
             for f in ("ret", "ratio0", "latent_sd", "ratio")}
        A["train"] = _ms([r["st"][d]["train"] for r in recs])
        A["verdict"] = F._verdict(A["train"]["mean"], A["ratio"]["1"]["mean"], A["ratio"]["7"]["mean"])
        A["diag"] = [r["st"][d]["diag"] for r in recs]
        out["st"][d] = A
    for k in recs[0]["rk"]:
        out["rk"][k] = {f: _ms([r["rk"][k][f] for r in recs]) for f in ("ret0", "ret7", "ratio", "stab_geo")}
    out["rk"]["P9T"] = out["rk"]["STTT"]
    return out


def _p2(lab, R):
    sys.path.insert(0, str(HERE))
    ld = {sp: [r["stats"] for r in lab.load(R["FACTS"], "edit", sp, FACT_SEEDS, strict=True)]
          for sp in ("fix1", "growth", "rel", "relg")}
    assert all(len(v) == len(FACT_SEEDS) for v in ld.values()), "FACTS records missing"
    r266 = json.loads((WM / "out" / "row266-fact-fix" / "result.json").read_text())["P2"]["fix"]["arms"]["ST_d2.0"]
    keptp9 = [json.loads((WM / "out" / "row266-fact-fix" / "records" / "facts-c2-d180" / "edit" / "fix" /
                          f"seed{s}.json").read_text())["stats"]["p9"] for s in FACT_SEEDS]
    r0 = []
    for i, r in enumerate(ld["fix1"]):
        st = r["st"]["d2.0"]
        r0.append(bool(abs(st["train"] - r266["train"]["per_seed"][i]) <= 1e-12 and all(
            abs(st["ret"][t] - r266["ret"][t]["per_seed"][i]) <= 1e-12 for t in ("0", "1", "2", "7"))
            and r["p9"] == keptp9[i]))
    nulls = [r["null_identical"] for v in ld.values() for r in v]
    floor = {}
    for pid, (name, val, armk, need) in PLANTS.items():
        moves = [r["plants"][pid]["ratio"] - r["rk"][armk]["ratio"] for r in ld["growth"]]
        floor[pid] = {"constant": name, "value": val, "arm": armk, "need": need, "moves": moves,
                      "pass": all((m > need) if need > 0 else (m < need) for m in moves)}
    pre = {"R0_reproduces_row266_fix": r0, "null_identical": nulls, "floor": floor,
           "ok": all(r0) and all(nulls) and all(f["pass"] for f in floor.values())}
    T = {sp: _facts_table(v) for sp, v in ld.items()}
    g = T["growth"]
    p2b = {"bands": {}, "directions": {}}
    for k, (lo, hi) in BANDS.items():
        m = g["rk"][k]["ratio"]["mean"]
        p2b["bands"][k] = {"ratio": m, "band": [lo, hi], "rk": RK.get(k), "in": lo <= m <= hi,
                           "fix1": T["fix1"]["rk"][k]["ratio"]["mean"]}
    for a, b in DIRECTIONS:
        dd = g["rk"][a]["ratio"]["mean"] - g["rk"][b]["ratio"]["mean"]
        p2b["directions"][f"{a}>{b}"] = {"diff": dd, "holds": dd > 0,
                                         "fix1_diff": T["fix1"]["rk"][a]["ratio"]["mean"] - T["fix1"]["rk"][b]["ratio"]["mean"]}
    p2b["pass"] = all(v["in"] for v in p2b["bands"].values()) and all(v["holds"] for v in p2b["directions"].values())
    st = g["st"]["d2.0"]
    rule = st["diag"]
    sd1 = st["latent_sd"]["1"]["mean"]
    p2c = {"verdict": st["verdict"], "train": st["train"]["mean"], "r1": st["ratio"]["1"]["mean"],
           "r7": st["ratio"]["7"]["mean"], "verdict_d3.0": g["st"]["d3.0"]["verdict"],
           "fb_i": all(x["max_excess_over_success_cf"] <= 1e-9 for x in rule),
           "fb_ii": all(x["stab_after_failure"] <= x["stab_after_success"] for x in rule),
           "fb_iii": all(x["ret7_after_failure"] <= x["ret7_after_success"] for x in rule),
           "latent_sd_1d": sd1, "sd_band": [0.042803037275408386, 0.1043690567170174]}
    p2c["pass"] = (p2c["verdict"] == "IN BAND" and p2c["fb_i"] and p2c["fb_ii"] and p2c["fb_iii"]
                   and p2c["sd_band"][0] <= sd1 <= p2c["sd_band"][1])
    rel = {"bands": {k: {"ratio": T["relg"]["rk"][k]["ratio"]["mean"], "in": lo <= T["relg"]["rk"][k]["ratio"]["mean"] <= hi,
                         "rel_ff0": T["rel"]["rk"][k]["ratio"]["mean"]} for k, (lo, hi) in BANDS.items()},
           "p9": {"rel": {k: v["mean"] for k, v in T["rel"]["p9"].items()},
                  "relg": {k: v["mean"] for k, v in T["relg"]["p9"].items()}},
           "st_verdict_relg": T["relg"]["st"]["d2.0"]["verdict"]}
    return {"pre": pre, "P2b": p2b, "P2c": p2c, "release_base_facts": rel, "khb": _khb(ld), "tables": T}


def _khb(ld):
    """Amendment 1: Kornell, Hays & Bjork 2009's order, reported, on the ST arm (a studied fact): stability after a
    failure with the answer against one more study of it (from the first study's stability) and against a success."""
    out = {}
    for sp, recs in ld.items():
        rows = []
        for r in recs:
            s1, G, sf = r["eff"]
            dg = r["st"]["d2.0"]["diag"]
            S = dg["first_study_stab"]
            study_cf = S * (1 + sf * (G * S ** -0.17 * (np.exp(0.8) - 1)))  # S_EXP .17, R_EFF .8, p 0
            rows.append({"S_first": S, "fail_fb": dg["stab_after_failure"], "study_cf": study_cf,
                         "success": dg["stab_after_success"], "fail_fb_ge_study": dg["stab_after_failure"] >= study_cf,
                         "fail_fb_le_success": dg["stab_after_failure"] <= dg["stab_after_success"]})
        out[sp] = {"fact_fix": recs[0]["fact_fix"], "studied_fact": rows,
                   "new_fact": "fail + answer = one study (both the first-study stability)" if recs[0]["fact_fix"]
                   else "FACT_FIX 0: fail + answer = FB_S x S0 = 1.0 day against a study's STUDY_FRAC x S0 = 0.2"}
    return out


def _sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def _p30(lab, R):
    bdir = os.environ.get("R266G_BASE")
    out = {"base_dir": bdir, "fingerprint_against": PRE_FACT_FIX}
    fp_ok = False
    if bdir and all((Path(bdir) / f"base-seed{s}.json").exists() for s in DV2_SEEDS):
        B = [json.loads((Path(bdir) / f"base-seed{s}.json").read_text()) for s in DV2_SEEDS]
        codes = {json.dumps(r["code"], sort_keys=True) for r in B}
        ovs = {r.get("override") for r in B}
        code = json.loads(codes.pop()) if len(codes) == 1 else {}
        sims = [m for m in SIM_MODULES if m in code]
        at = {m: hashlib.sha256(subprocess.check_output(["git", "show", f"{PRE_FACT_FIX}:{WMREL}/{m}"], cwd=WM)).hexdigest()
              for m in sims}
        fp_ok = (len(ovs) == 1 and ovs.pop() == BASE_OV and {"world.py", "patterns.py"} <= set(sims)
                 and all(code[m] == at[m] for m in sims))
        out["fingerprint_modules"] = sims
    out["fingerprint_matches"] = bool(fp_ok)
    e0 = lab.load(R["DV2"], "edit", "base", [0], strict=True)
    same = False
    if fp_ok and e0:
        b0 = json.loads((Path(bdir) / "base-seed0.json").read_text())["stats"]
        same = json.dumps(b0, sort_keys=True) == json.dumps(e0[0]["stats"], sort_keys=True)
    out["edit_base_seed0_equals_base_run"] = bool(same)
    out["ok"] = bool(fp_ok and same)
    return out


def _ka_rows(ka):
    rows = {}
    for cid in ("B1", "B2", "B9"):
        h, e = ka["head"]["contrasts"].get(cid, {}), ka["edit"]["contrasts"].get(cid, {})
        rows[cid] = {f"{side}_{f}": d.get(f) for side, d in (("base", h), ("growth", e))
                     for f in ("g", "sign", "verdict", "expected", "z_from_published")}
    return rows


def report():
    lab, P1R, WR, R = _lab()
    sys.path.insert(0, str(HERE))
    import row266_fact_fix as F
    res = {"design": "diag/row266_fact_growth.py docstring (pass rule committed alone before the build and any run)",
           "label": "development evidence on spent seeds; nothing adopted", "commit": lab.meta["commit"],
           "base_commit": lab.meta.get("base"), "settings": SETTINGS, "bands": BANDS, "rk": RK}
    fails = []
    res["P1"] = _p1(lab, P1R, WR)
    if not all(v["identical"] for v in res["P1"].values()):
        fails.append("P1 FAIL: " + ", ".join(k for k, v in res["P1"].items() if not v["identical"]))
    else:
        p2 = _p2(lab, R)
        res["P2"] = p2
        p30 = _p30(lab, R)
        if p30["ok"]:
            bdir = Path(os.environ["R266G_BASE"])
            B = {s: json.loads((bdir / f"base-seed{s}.json").read_text())["stats"] for s in DV2_SEEDS}
            src = "discrimination_v2 Amendment 3 base runs (R266G_BASE)"
        else:
            B = {r["seed"]: r["stats"] for r in lab.load(R["DV2"], "edit", "base", DV2_SEEDS, strict=True)}
            src = "edit/ base runs (the frozen base did not match)"
        A = {r["seed"]: r["stats"] for r in lab.load(R["DV2"], "edit", "growth", DV2_SEEDS, strict=True)}
        RB = {r["seed"]: r["stats"] for r in lab.load(R["DV2"], "edit", "rel", DV2_SEEDS, strict=True)}
        RG = {r["seed"]: r["stats"] for r in lab.load(R["DV2"], "edit", "relg", DV2_SEEDS, strict=True)}
        assert set(B) == set(A) == set(RB) == set(RG) == set(DV2_SEEDS), "DV2 runs missing"
        fx = {s: json.loads((WM / "out" / "row266-fact-fix" / "records" / "dv2-base-ov" / "edit" / "fix" /
                             f"seed{s}.json").read_text())["stats"] for s in DV2_SEEDS}
        keys = ("P9_testing", "P9_recall_tested", "P9_recall_restudied", "SP1f_best_gap", "LDf_low", "LDf_high")
        p9 = {k: {"base": _ms([B[s][k] for s in DV2_SEEDS]), "fix1": _ms([fx[s][k] for s in DV2_SEEDS]),
                  "growth": _ms([A[s][k] for s in DV2_SEEDS]), "rel": _ms([RB[s][k] for s in DV2_SEEDS]),
                  "relg": _ms([RG[s][k] for s in DV2_SEEDS])} for k in keys if k in A[0]}
        d = p9["P9_testing"]["growth"]["mean"]
        p2a = {"d": d, "band": [0.20, 0.90], "pass": d > 0 and 0.20 <= d <= 0.90}
        res["P2"]["P2a"] = p2a
        res["P2"]["dv2_fact_stats"] = p9
        if not p2["pre"]["ok"]:
            fails.append("P2 NOT READ (precondition)")
        else:
            for c, ok in (("P2a", p2a["pass"]), ("P2b", p2["P2b"]["pass"]), ("P2c", p2["P2c"]["pass"])):
                if not ok:
                    fails.append(f"{c} FAIL")
        res["P3"] = {"pre": p30, "base_source": src, "P3a": F._p3a(B, A), "P3c_release_base": F._p3a(RB, RG)}
        ka = json.loads((OUT / "ka.json").read_text())
        res["P3"]["P3b"] = {"verdicts_changed": ka["verdicts_changed"], "identical": ka["identical"], "rows": ka["rows"],
                            "B1_B2_B9": _ka_rows(ka), "pass": not ka["verdicts_changed"]}
        for c, key in (("P3a", "P3a"), ("P3c", "P3c_release_base")):
            if res["P3"][key]["harms"]:
                fails.append(f"{c} HARM: " + ", ".join(res["P3"][key]["harms"]))
        if ka["verdicts_changed"]:
            fails.append("P3b HARM: known-answer verdict changed: " + ", ".join(ka["verdicts_changed"]))
    res["decision"] = "VALID CANDIDATE (P1, P2, P3 pass)" if not fails else "NOT A CANDIDATE: " + "; ".join(fails)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print(res["decision"])
    return res


if __name__ == "__main__":
    {"run": run, "report": report, "derive": derive}[sys.argv[1]]()
