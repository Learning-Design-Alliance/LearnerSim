"""
Refitted-rival separability: COUPLING (mutualism, L = k_tilde + M theta) against its COMMON-CAUSE rival.
PRE-REGISTRATION (phase 1, written 10 Nov 2026 before any code or run). Nothing below has been computed. This file holds
the docstring only until an independent cross-family review (PROCESS 47) has passed it. Code is added after the review,
and the rules here are then frozen. Any change after the review is an amendment with its own review (PROCESS 46) when it
changes what a pass means.

Question. Can any statistic measurable in a realistic study of children aged 8-11 tell the simulator's coupling
mechanism from a properly refitted common cause? This is PROCESS 26 (show a prediction separates the rivals before
seeking data). It feeds one decision: whether any real-data test can tell coupling from a common cause. The experiment
asks only whether the two models differ. It never asks which one matches data. No corpus is read, and no model output
is compared with any target band except the one tuned row in the calibration set (P13_summer_loss, below).

Verdict strings (exactly one): SEPARABLE (<statistic>, <n>) | NOT-SEPARABLE-AT-REALISTIC-N | RIVAL-NOT-FITTABLE.
A further outcome, INSTRUMENT FAILED (<statistic>), is reported when the detection floor fails (section 7). It is not a
verdict. If every counted statistic fails its floor, no verdict is issued.


1. The two models
-----------------
COUPLING (the reference; world.py as it stands, base stack). world.py defaults with OVERRIDE
"patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1" (STATUS.md current base). M = C_COUPLING * A / rho(A) with
A = Omega Omega^T + M0 and a zero diagonal (world.build). Here C_COUPLING = .80 and M0 = .08. M enters the ceiling
L = k_tilde + M theta (World.limit). L sets intrinsic growth R_INTRINSIC theta (1 - theta/L) and the (1 - theta/L)
factor on every lesson and practice gain. It also sets lesson size through prep = L / mean L, and every theta/L
readout. The common cause is already present beside coupling:
k_tilde = exp(.25 b + .15 h + .2 eps) and rate = exp(RATE_B b + engage [+ value]).

COMMON CAUSE (the rival; mechanisms.yaml coupling, rival `common-cause`: "a learner factor raises growth on every
component; no influence between components"). Growth coupling is removed and the learner factor is refitted (section 2).

Removing growth coupling: C_COUPLING = 1e-6, NOT 0. Reason (a defect in the existing ablation, found while writing this
file): anchor_strength (world.py, lesson encoding) is (theta * act) @ Mk^T / max(L @ Mk^T, 1e-9). It is invariant to
the scale of M for every C_COUPLING > 0. At exactly 0 it returns 0/1e-9 = 0 for every learner. Lesson encoding then
falls to ENC_FLOOR + (1 - ENC_FLOOR) / (1 + e^{2.4}) = .358. Every component's forgetting half-life shrinks by
exp(-.3) = .74, and more misconception hybrids form (mu > A). The arms that set C_COUPLING = 0.0 exactly therefore remove
lesson encoding and shorten forgetting as well as coupling: traces/intervention_response.py common_cause_only,
traces/c2_ablations.py coup0 and a screening job's coup0 (not in this repository). consolidate.py's no_coupling uses .05 and is not
affected. traces/coupling_rig1 does not run lessons and is not affected. At 1e-6, M theta changes L by less than 1e-5
relative, and the encoding formula is unchanged.

Scope decision, flagged for the review: anchor encoding is treated as outside the coupling mechanism under test, because
C_COUPLING does not govern it for any value above 0. mechanisms.yaml's claim lists it among what coupling carries. A
descriptive arm R0 (C_COUPLING exactly 0, learner factor at base) sizes the old ablation's confound and is never counted.

How the rival is built, without editing any pinned file (world.py is pinned by flight 2's gates). The script patches
world.py's own source text in-process, as traces/coupling_rig1 does:
  (a) In world.build, two statements are replaced, after an assertion that each occurs exactly once:
      `general = 0.25 * b[:, None] + 0.15 * h[:, None]` becomes `general = GEN_B * b[:, None] + GEN_H * h[:, None]`, and
      `k_tilde = np.exp(general + 0.2 * rng.normal(size=(n, K)))` becomes
      `k_tilde = np.exp(K_LEVEL + general + K_EPS * rng.normal(size=(n, K)))`.
      The modified function is executed in world's namespace. The number and order of random draws are unchanged.
      theta0 = .12 k_tilde exp(.2 h), friend ties and parent type follow the new k_tilde, as in-world.
  (b) world.rate is wrapped to multiply by a learner rate factor exp(RATE_G_SD z - RATE_G_SD^2 / 2), z ~ N(0, 1), with
      one draw per learner at build from its own stream default_rng([seed, 7741]). This is mechanisms.yaml's RATE_G_SD
      switch. world.py does not yet have it.
Identity checks run before anything else; a failure stops the study. At defaults (GEN_B .25, GEN_H .15, K_EPS .2,
K_LEVEL 0, RATE_G_SD 0), the patched build and rate must give bit-identical World arrays (every ndarray field) and
bit-identical school_day trajectories for 20 days on spent seeds 20 and 21, at N 500. Every whitelisted calibration row
(section 3) from patterns.py run in-process with the patch must equal a reference patterns.py run at defaults (N 500,
seed 0) exactly. At C_COUPLING 1e-6, max |L - k_tilde| / k_tilde must be below 1e-5 at days 0, 179 and 359 (seed 20).


2. The rival's refitted constants and their ranges
--------------------------------------------------
These are the constants through which a shared learner factor can compensate for lost coupling. With C_COUPLING near 0,
L falls from k + M theta to k. That lowers the level, the spread and the cross-component correlation that coupling and
the shared term carried together. Only learner-level and level terms are freed; nothing component-pair-specific is.

  Tier 1 (always free):
    GEN_B      loading of capacity b in log k_tilde      base .25   range [.0833, .75]   (x/÷ 3, the pd box convention)
    GEN_H      loading of home h in log k_tilde          base .15   range [.05, .45]     (x/÷ 3)
    K_EPS      component-specific SD in log k_tilde      base .20   range [.0667, .60]   (x/÷ 3; sets the shared share)
    K_LEVEL    population log-multiplier on k_tilde      base 0     range [0, ln 5]
               Upper bound: 1/(1 - rho) = 5 at rho .8 is the most coupling can raise a ceiling at rest
               (EQUATION-AUDIT section 1). A rival needing more than that is a different model, not a compensation.
               Lower bound: coupling only raises L.
    RATE_B     loading of b in the learning rate         base .30   range [.10, .90]     (x/÷ 3)
    RATE_G_SD  lognormal learner rate factor, SD         base 0     range [0, .60]       (judgement: twice the rate SD
               that RATE_B b already gives)
  Tier 2 (freed only if tier 1 cannot reach a GO, section 3): KC_HALF, base 195, range [65, 585]. It is the only
  constant whose fit record (constants.yaml) names a calibration row coupling drives (P13_summer_loss). It was set with
  coupling present, so a rival that must match P13 may refit it under the same rule.
  Held fixed: everything else, including R_INTRINSIC, G_PRACTICE, G_LESSON, M0 (irrelevant at C ~ 0), the .12 start
  ratio and every switch.

The coupling model is NOT refitted. C_COUPLING is a judgement constant: constants.yaml has role judgement, no fit
record, no target rows and source NONE, and the same holds for M0. "The same calibration targets the coupling constants
were fitted to" is therefore an empty set in the record. This pre-registration defines the set in section 3 and states
that it does so.


3. Calibration targets and the fitting rule
-------------------------------------------
Calibration set (fit rows). These are the rows the coupling mechanism drives (constants.yaml `drives` for C_COUPLING and
M0) that are not held out, plus the marginal moments a shared factor must reproduce if the rival is to be
indistinguishable from the coupling model on cross-sectional data:
  F1  P13_summer_loss         the only coupling-driven row with role `tuned` (targets.yaml). It is matched to its own
                              band, (.05, .35) in patterns.py, with the GO margin of PROCESS 9.
  F2  P2_achievement          role diagnostic. Matched to the coupling base's own value, not to its band.
  F3  general-factor share    first eigenvalue / 4 of the correlation matrix of the four taught domains' end-of-year-2
                              test scores (40 items each, fixed forms). Matched to the base value.
  F4  pooled end-of-year-2 mean test score (four taught domains). Matched to the base value.
  F5  pooled SD of end-of-year-2 test scores. Matched to the base value.
  F6  pooled two-year gain (fixed-form test, day 359 minus day 0). Matched to the base value.
  "Matched to the base value" uses a band: the coupling base's 5-seed mean ± 2 x max(SD_b, SE_554). SD_b is the base's
  between-seed SD at full size (seeds 0-4). SE_554 is the sampling SE of the statistic in a random sample of 554
  learners from a base world, the smallest counted panel design (section 5). The GO margin (one SD inside every edge)
  then requires |rival - base| <= max(SD_b, SE_554). So no fit row can itself separate the models at the counted panel
  size: the rival is built as the best case for the common cause.
Guard rows (reported beside the fit, never used to choose it; the target-registry convention for harm screens):
  P5_item_repeat, P5_rich_pt, P7_item_ratio (coupling-driven, diagnostic), the per-domain versions of F4-F6, and
  score.py's credited patterns, all as rival minus base in base-SD units.
Excluded, never loaded: every row with role held-out in targets.yaml, and every row in out/history-split-pc.json's test
list. Coupling drives these held-out rows: NWa_r, LF_rt, P8_pre_post, P7_level_ratio, P8_pre_gain. KP-c rows are held
out in study pc. The script reads patterns.py output through a whitelist of the F and guard keys only. No held-out
value is printed, stored or compared.

Fitting rule. This is PROCESS 9 (history-matching protocol, GO and GO margin, rig 2 then full size).
  Round 1: a maximin Latin hypercube over the tier-1 box (history.py's design, HM_LHD_K 1000, fixed generator seed).
    100 points plus 20 held-out points to test the emulators, at N 500, seed 0. Emulators as history.py builds them
    (ridge, quadratic), gate R^2 >= .7 on held-out points. Implausibility cut 3. A fit row not on the wind tunnel's safe
    list (out/WINDTUNNEL.md) is left out of the emulators and checked only at full size.
  Round 2: 30 maximin points inside the not-implausible region, each on 3 seeds (0, 1, 2). Statistics are seed means.
  Choice: the best 3 points by seed mean (maximum implausibility over F1-F6, lowest first), never by one run. If round 2
    fails the emulator gate, the step is more seeds, not another refocus (protocol item 4).
  Confirmation: the 3 points at full size (N 1,500) on spent seeds 0-4, with the coupling base re-run beside them on
    the same seeds and code. The rival chosen is the confirmed point that passes GO on F1-F6 with the smallest maximum
    |rival - base| / max(SD_b, SE_554). It is chosen and recorded (constants, commit) BEFORE any separation statistic is
    computed on any model.
  Box bound: if the chosen point has an influential constant (top half by standardised emulator gradient) within 5% of
    a box bound, that bound is extended x/÷ 3 once (one more round 2). If it is still at the bound, the result is
    RIVAL-NOT-FITTABLE (bound: <constant>).
  Tier 2: if no tier-1 point reaches GO, KC_HALF is freed and rounds 1-2 and confirmation are repeated once.
  RIVAL-NOT-FITTABLE: no GO in tier 1 or tier 2, with the missed rows named.


4. Candidate separating statistics, and why each was chosen
-----------------------------------------------------------
Shared design. Two simulated school years (days 0-179, summer by decay_to, days 180-359), N 1,500 per world, every
model on identical schedules. Branches (world.branch) from one state are counterfactual copies of the same learners.
A design of size n assigns disjoint random learners or classes to arms, and each reads its outcome from its own arm's
branch. That reproduces a real trial's between-learner sampling variance. Outcome tests are world.test_score with
fixed forms (form=), so pre and post use parallel forms, the CR format, and the same schedule in every model. Test
length: the smallest of {10, 20, 40, 80} items whose parallel-form reliability on the coupling base at the pretest
(seed 20) is >= .80. This is set before any separation statistic and reported as the ceiling (CLAUDE.md: state the
ceiling). Every statistic is reported on observed scores (counted) and on latent theta (diagnostic, never counted).
The readout reads known(theta / L), so raising a neighbour's L lowers theta/L, and coupling's observed sign can differ
from its latent sign. That is why the direction is recorded separately (section 6).

S1 (COUNTED). Teach one component, measure an untaught neighbour: three-arm tutoring, d_BA. The design copies Fuchs
  et al. 2009: control, tutoring on B, tutoring on A. Tutoring is 6 attempts a session on 3 school days in 5 over
  school days 181-260 (48 sessions; dose as traces/coupling_rig1 and traces/k55_xfer.py), given by world.attempt
  within school_day's extra hook. B = maths q4 (introduced day 180). A = maths q2, introduced day 90 and taught in class
  in every arm, but never tutored. A shares no HYPER edge with B, so composite items give no shared-element route; the
  same-domain M entry is .0675. Pretest at the start of day 181, posttest at day 261.
  Statistic: the tutoring-B coefficient in an ANCOVA of A's posttest on arm and A's pretest, divided by the control
  arm's posttest SD.
  Why: it is the one test of coupling that a common cause cannot produce by randomisation (mechanisms.yaml common-cause
  rival vs overlap: "K55-a about 0"). Random assignment balances every learner factor, so the rival's d_BA comes only
  from routes both models share: motivation through domain value and effort, and the readout.
  Reported, not counted: the ratio d_BA / d_AA; A = maths q3 (shares HYPER (3,4) with B); a delayed outcome at day
  359; B's own persistence at day 359 (the rival's "persistence does not depend on C_COUPLING").

S2 (COUNTED). Within-learner cross-lagged growth: RI-CLPM, maths and verbal domain scores. Four waves at school days
  89, 179, 269 and 359, with the summer inside the 179-269 interval. 40-item fixed forms (or the length set above) on
  the components taught so far. Model: random-intercept cross-lagged panel model fitted by Gaussian maximum likelihood,
  hand-coded with scipy, since the environment has no semopy or statsmodels. Each interval gets its own autoregressive
  and cross-lagged paths. This follows CLAUDE.md's slope-per-stratum rule: the summer interval is a stratum in which
  growth falls for everyone, so no shared slope is allowed to absorb it. The model also has wave-specific means.
  Statistic: the mean over the three intervals of (maths -> verbal + verbal -> maths) / 2, standardised within-person
  cross-lags. M is symmetric, so both directions carry coupling.
  Why: it is the rival's own registered prediction (mechanisms.yaml: "RI-CLPM: the random intercepts correlate highly
  and the within-person cross-lags are about 0; mutualism leaves positive cross-lags after the intercepts are
  modelled"). It is longitudinal and within-person, and the random intercepts absorb exactly the stable learner factor
  the rival relies on. A marginal correlation cannot do this.
  Reported, not counted: each direction separately; the maths <-> science pair (Omega's .5 shared membership makes it
  the strongly coupled cross-domain pair, but no age-8-11 panel design measuring it is in the repo); constrained
  (time-invariant) paths.

S3 (descriptive, not counted). Selectivity of spill by shared membership. In S1's tutoring-B arm: the effect on science
  q0-2 (also members of maths, Omega .5) minus the effect on science q3-5 (not members). Coupling's M ratio for these is
  about 7:1. Domain-level motivation spill reaches all science components alike, so the contrast cancels the route both
  models share. No published design measures quantitative and non-quantitative science sub-scores at ages 8-11, so it is
  reported at the S1 cluster size only.

S4 (descriptive, not counted). Preparation for future learning. In S1's arms: the effect of tutoring B on maths q6,
  introduced day 270 after tutoring ends, measured at day 359, as an ANCOVA on the maths pretest composite. Under
  coupling, a raised L_q6 enlarges q6's lesson (prep = L / mean L) and practice gains (1 - theta/L). Under the rival this
  route is absent. No published age-8-11 design measures this outcome.

S5 (descriptive, not counted). Within-learner neighbour level -> new-component lesson gain, latent theta, with learner
  fixed effects, N 1,500 per world. It is an upper bound on what any observational design could see.

Not used: any marginal or cross-sectional correlation, including the growth of the positive manifold. A shared learner
factor can reproduce these by construction (F2 and F3 are matched), so they cannot separate.


5. Sample sizes (published designs in children aged 8-11: design and n only; no result is used)
-----------------------------------------------------------------------------------------------
Taken from a literature note (design lines only):
  S1-a  Fuchs, Powell, Seethaler, Cirino, Fletcher, Fuchs, Hamlett & Zumeta (2009), J. Educ. Psychol. 101(3), 561-576,
        doi 10.1037/a0014701. Third graders with mathematics difficulty. Individually randomised: control n 47,
        number-combination tutoring n 44, word-problem tutoring n 42 (N 133). 16 weeks, 3 sessions a week.
        -> COUNTED cell C1: 45 learners per arm (3 x 45), individually randomised, drawn from the bottom third of the
        maths pretest (judgement for "with mathematics difficulty": the screening cutoff was not in the parts read).
        Unselected samples are reported.
  S1-b  Fuchs, Fuchs, Prentice, Burch, Hamlett, Owen, Hosp & Jancek (2003), J. Educ. Psychol. 95(2), 293-305,
        doi 10.1037/0022-0663.95.2.293. 24 third-grade teachers with 375 students, classes randomised to three
        conditions, 16 weeks. This is the design only. That study's own outcome was taught-for-transfer problem
        solving.
        -> COUNTED cell C2: 24 of a world's 60 classes, 8 per arm, 16 learners sampled per class (384, about 375).
        Unselected. Randomisation and the SE are at class level: the unit permuted is the unit assigned.
  S2-a  Erbeli, Shi, Campbell, Hart & Woltering (2021), Developmental Science 24(1), e13004, doi 10.1111/desc.13004.
        554 academically at-risk children, mean age 6.57 at first assessment, tested in Grades 1-4 (four waves) in
        reading and maths. FLAG off-age-band: the first waves are below 8, and only the later waves are inside 8-11.
        -> COUNTED cell C3: N 554, four waves.
  S2-b  Bailey, Oh, Farkas, Morgan & Hillemeier (2020), Developmental Psychology 56(5), 912-921, doi
        10.1037/dev0000902. Nationally representative, kindergarten to Grade 3, N 9,612. FLAG off-age-band: only the
        last wave is near 8-9.
        -> COUNTED cell C4: N 9,612. This is the large-N bound: if S2 does not separate here, it does not separate in
        any panel of this kind.
  Not used for n: Fuchs et al. 2024 (doi 10.1037/edu0000911; second graders, about 7-8, n about 74 per arm), reported as
  a descriptive cell only. Kievit et al. 2019 (ages 6-8) was not used. No repo-held panel design lies wholly inside
  ages 8-11. The review may name one; if so, it replaces S2-a's n by amendment before any run.
  Disclosure: extracting these lines from K55 put some of that note's published results on screen (Kievit 2019
  coupling estimates, K55 band edges). None of them sets any number here.


6. Parameter ranges, the coincidence bound, direction and priors
----------------------------------------------------------------
The two models coincide as C_COUPLING -> 0 (with the learner factor at base). That region is excluded by a stated
bound: the coupling model is evaluated only at C_COUPLING >= .40 (spectral radius at least half the base's;
amplification 1/(1 - rho) >= 1.67), and the rival only at C_COUPLING = 1e-6. The verdict is computed at the base
C_COUPLING .80. Robustness points .40 and .95 (sensitivity.UPPER) are evaluated unrefitted and reported. A cell that
separates at .80 but not at .40 is reported as "SEPARABLE (..., not at C <= .40)".
Direction (CLAUDE.md: check the direction): for each cell the signs of mu_C - mu_R, mu_C and mu_R are reported, on
observed and latent scales. Predicted sign, written now: latent mu_C - mu_R > 0 for S1-S5. For the observed sign of S1
and S2 no prediction is made: the theta/L readout can reverse it (prior .4 that observed S1 is negative under
coupling). A later real-data registration must take its predicted sign from this experiment's observed-scale result.
Priors (written now): SEPARABLE .25, NOT-SEPARABLE-AT-REALISTIC-N .55, RIVAL-NOT-FITTABLE .20. Grounds:
coupling_rig1's isolated K55-a was about 0, the maths-verbal M entries sit at the M0 floor, and P2_achievement moves
little without coupling. That last point was read from a confounded C 0 arm, so it is weak.


7. Seeds, replicates, detection floor, separation criterion
-----------------------------------------------------------
Seeds (work queue section 2: spent 0-31; 41-61 treated as spent; calibration pool {0, 1, 2, 3, 4, 9}). All are spent, no
counted seed is touched, and no world constant is fitted outside section 3.
  identity and closed-form checks ................ 20, 21
  history matching rounds 1-2 ....................... 0 (round 1), 0, 1, 2 (round 2)
  full-size confirmation (rival points and base) .... 0-4
  detection floor ................................... 22-26
  separation, counted (coupling .80 and fitted rival) 10-19 (10 worlds per model)
  robustness (C .40, C .95, R0 exact-0 arm) ......... 27-31 (5 worlds each)

Replicate designs per world, drawn disjoint within a world from a fixed generator ([seed, 991]):
  C1: 3 designs (3 x 45 from the bottom third, 500 eligible), so 30 per model.
  C2: 2 designs (24 classes each, no class reused), so 20.
  C3: 2 designs (2 x 554 <= 1,500), so 20.
  C4: N 9,612 exceeds a world. SE_9612 = SE_554 x sqrt(554 / 9612), pre-stated. It is checked against the SD over the
      10 full worlds at N 1,500: the sqrt(n) scaling must hold within 20%. Otherwise C4 is reported as "SE not scalable"
      and not counted. mu for C4 is the mean over the 10 full worlds.

Instrument checks before any separation statistic is computed:
  (a) the identity checks of section 1;
  (b) estimator self-test: the hand-coded RI-CLPM recovers the parameters of data generated from an RI-CLPM (N 554,
      4 waves, 200 replicates, known cross-lags 0, .05, .10). Bias must be below .02 and 95% CI coverage in [.92, .98];
      the ANCOVA estimator likewise on planted normal data;
  (c) detection floor (CLAUDE.md; a null from an instrument that cannot see a planted effect is not a finding), in the
      fitted rival on seeds 22-26:
      S1: planted direct transfer, in which each tutoring-B attempt also adds tau x g x (1 - theta_A / L_A) to A
          (coupling_rig1's P_tau form), with tau in {0, .25}. .25 is the K55 band's lower edge, used as a size only.
      S2: a planted within-person path, in which each school day verbal theta gains
          gamma x R_INTRINSIC x theta_v (1 - theta_v / L_v) x (z of the learner's current mean maths theta/L), with
          gamma set (on seed 22, before reading S2) so the latent RI-CLPM cross-lag is .05 and .10.
      A floor passes at cell c if the observed reading rises strictly with the planted size (direction, not only
      magnitude), the tau 0 / gamma 0 reading lies within 2 SE of the rival's own reading, and the top planted size is
      separated from 0 at z >= 3.34 at that cell's n. A cell whose floor fails is "below floor" and cannot support any
      verdict. If every counted cell is below floor: INSTRUMENT FAILED (<statistics>), and no verdict.

Separation criterion (written now; PROCESS 26 with a multiplicity correction for 4 counted cells C1-C4).
  For cell c: mu_C and mu_R are the means of the statistic over the replicate designs in the coupling base (.80) and
  the fitted rival. SE_c is the SD of the statistic across replicate designs at the cell's n, taking the larger of the
  two models' values. This includes between-world spread, as a real study drawn from a new population would.
  D_c is the inner edge of the 95% CI of |mu_C - mu_R|, with world-clustered SEs (10 vs 10 worlds).
  Cell c separates when D_c / SE_c >= 3.34 = z(1 - .05 / (2 x 4)) + z(.80) = 2.498 + 0.842, and its floor passed.
  That is 80% power for a two-sided test at alpha .05/4 in one real study of that size.
  Verdict:
    RIVAL-NOT-FITTABLE                   section 3's rule fails (checked first; no separation is computed).
    SEPARABLE (<statistic>, <n>)         at least one counted cell separates. Name the smallest n that separates;
                                         ties go to the larger D/SE. Every separating cell is listed with its sign.
    NOT-SEPARABLE-AT-REALISTIC-N         the rival is fitted, at least one counted cell passed its floor, and no
                                         counted cell separates.
  The descriptive statistics (S3-S5, latent versions, unselected samples, Fuchs 2024's n, the robustness and R0 arms)
  are reported beside the verdict and never change it.


8. Compute budget (local CPU only: at most 3 cores at nice 19, OMP_NUM_THREADS=1, at most about 10 hours wall)
--------------------------------------------------------------------------------------------------------------
Unit costs from the brief: one full-size run about 4 min, one N 500 run about 2 min. A fit run is patterns.py plus
the panel at N 500, about 3 min. A separation world is three branches over about 180 days, budgeted at 12 core-min.
  identity, closed form and estimator self-test ............................ ~ 30 core-min
  HM round 1: 120 runs x 3 ................................................. 360
  HM round 2: 90 runs x 3 .................................................. 270
  confirmation: (3 points + base) x 5 seeds x 6 (full patterns.py + panel) . 120
  detection floor: 3 planted arms x 5 seeds x 12 ........................... 180
  separation counted: 2 models x 10 worlds x 12 ............................ 240
  robustness: 3 arms x 5 worlds x 12 ....................................... 180
  total about 1,400 core-min, about 7.8 h on 3 cores. Tier 2, if needed, adds about 220 core-min (about 1.2 h).
If the projected total passes 10 h, cuts are made in this order: the R0 arm, robustness to 3 worlds, floor to 3 seeds.
The counted cells' 10 worlds per model are never cut. Jobs are resume-safe (a skip-done helper not in this repository) and run as tracked
background tasks (PROCESS 9). Per-run logs are checked for tracebacks.


9. Outputs and record
---------------------
Aggregates only: out/rival-coupling-cc/{identity,selftest,fit-r1,fit-r2,confirm,floor,separation,RESULT}.json and
RESULT.md. No corpus is read: every input comes from the simulator. Nothing unpublished is read, and
the child-composition study is not touched. No pinned file is edited. No construct is coded by a model.
At completion: the programme board's history entry and scorecard (not in this repository), discovery ledger entry
(PROCESS 32), and mechanisms.yaml common-cause rival repo_evidence updated with the exact-0 confound and this result.
The confound affects mechanisms.yaml common-cause repo_evidence lines 2-3, which come from exact-0 arms. It is reported
to the main session now, before any run.
"""

AMENDMENT_1 = """
AMENDMENT 1 (10 Nov 2026, before any run). This takes the six fixes of the cross-family review
reviews/2026-11-10-adversary-rival-coupling-cc.md (openai/gpt-6-sol), as the coordinator listed them. Fixes taken from a
review need no further review (PROCESS 46 addendum). Every line below implements one of the six fixes and adds no new
choice beyond it. Where a fix needs a number to be operational, the number is given and marked "operational". Wherever
this amendment conflicts with the docstring above, the amendment wins.

A1. A factorial rig runs before any refit (fix 1). This replaces the 1e-6 device and the scope decision of section 1.
  Explicit switches, implemented in this script's in-process patch (no pinned file is edited):
    GROWTH_COUP 1/0:  World.limit returns k_tilde + theta M^T (1) or k_tilde exactly (0). M itself stays at
                      C_COUPLING .80, so anchors still see the coupling pattern.
    ANCHOR 1/0:       anchor_strength as world.py (1); or (0) its per-learner values replaced, at each lesson, by their
                      cross-learner mean for that lesson's components, computed by world.py's own formula on the same
                      state. Mean encoding is kept; its dependence on a learner's other components is removed.
                      (Operational: "anchor encoding off" without the exact-zero collapse.)
  Tests (a failure stops the study):
    t1  GROWTH_COUP 1 and ANCHOR 1 with the patch installed are bit-identical to unpatched world.py: every ndarray
        field after build and after 20 school days, spent seeds 20 and 21, N 405.
    t2  With GROWTH_COUP 0, limit() equals k_tilde exactly at days 0, 179 and 359.
    t3  With ANCHOR 0, anchor values have zero between-learner variance at each lesson, and their mean equals the
        ANCHOR 1 formula's mean on the same state (to 1e-12).
    t4  world.py's own C_COUPLING 0.0 gives anchor_strength identically 0 (documents the defect).
  Cells (learner factor at base, unrefitted): GC1-AE1 (the coupling base), GC0-AE1, GC1-AE0, GC0-AE0, plus the
  descriptive exact-zero arm X0 (world.py's own C_COUPLING 0.0).
  Worlds: spent seeds 10-19. Each world is built at a counted design's size (A5): N 405 for C1 and N 600 for C2.
  Reported per cell, latent and observed:
    - S1 d_BA at C1 and C2;
    - S2 cross-lags (descriptive) from the N 600 control branch;
    - F3-F6 from the runner;
    - F1, F2 and the guard rows from patterns.py at N 500 (seeds 10, 11, 12), read through the whitelist only.
  "Appreciably" (pre-stated, operational): the anchor-only effect is Delta_AE = cell(ANCHOR 1) - cell(ANCHOR 0), within
  GROWTH_COUP 0, paired by seed. It is appreciable if either holds:
    - for S1 at C1 or C2, |Delta_AE| >= 0.5 x SD_n (SD_n = the statistic's SD across worlds of that design's size) with
      paired z >= 2;
    - for any fit row F1-F6, |Delta_AE| >= that row's fit tolerance (section 3) with paired z >= 2.
  If appreciable: the rival is GC0-AE1, named "zero growth coupling with retained anchor encoding". If not: the rival is
  GC0-AE0, named "common cause (no component-to-component influence)", and the numbers showing anchor-only does not
  matter are reported. In either case the other GC0 cell, GC1-AE0 and X0 are descriptive.
  The study stops and reports before refitting (the material-change rule) if either holds:
    (i)  a switch test fails;
    (ii) on latent theta at N 600, all learners, the GC1-AE1 vs GC0-AE0 difference in S1's latent effect has paired
         |z| < 2 over the 10 worlds. That would mean growth coupling moves S1 not at all in this model.

A2. S1's detection floor plants the effect being tested (fix 2). This replaces section 7(c) S1.
  In the fitted rival world (spent seeds 22-31; one world per seed at each counted size), a ceiling-mediated transfer
  is planted for the single pair: L_A <- L_A + lambda theta_B. It acts through growth (1 - theta/L), lesson prep and the
  readout known(theta/L), as coupling does.
  Sizes: lambda in {0, m_AB, 4 m_AB, 16 m_AB}, where m_AB is the base's M[A, B] at C_COUPLING .80 (.0675; the script
  records the exact value).
  Reported per lambda: latent and observed d_BA, and a readout decomposition at the posttest. The readout-only part is
  A's observed score from the control arm's theta with the tutored arm's theta_B written in (so L_A is raised and
  theta_A is not), minus the control score.
  The readout "manufactures" an observed effect where |latent d| < .05 and observed |d| >= .05. It "reverses" one
  where the observed and latent signs differ (operational thresholds). Both are reported by lambda and cell.
  The floor passes at cell c if:
    - the observed reading is monotone in lambda (either sign; the direction is recorded), and
    - the 16 m_AB arm meets A5's power rule against lambda 0 at that cell's n.
  Otherwise the cell is below floor.

A3. S2 is validated on simulator data with known growth coupling (fix 3). This replaces 7(b) as validation; the
  RI-CLPM-on-RI-CLPM recovery stays as a code check only.
  In the GC0 rival world, a symmetric maths <-> verbal ceiling coupling is planted: every maths component's L gains
  lambda2 x the learner's mean verbal theta, and every verbal component's L gains lambda2 x the mean maths theta.
  Sizes: lambda2 in {0, m_MV, 4 m_MV, 16 m_MV}, where m_MV is the base's summed M entry from one domain's 8 components
  to a component of the other at C .80 (the script records it). World: N 600, seeds 22-31.
  Reported per lambda2, latent and observed: the RI-CLPM within-person cross-lags (each direction and the S2 mean),
  the bias at lambda2 = 0 (the misspecification false positive), and monotonicity.
  Misspecification risks, stated:
    - the taught content changes between waves (each wave's test covers the components taught so far);
    - the 179-269 interval contains the summer, where growth falls for everyone;
    - time-varying motivation: domain value and self-concept move with standing, with an internal/external negative
      path between maths and verbal;
    - measurement error from finite tests;
    - the mutualism form is a product with the receiver's own level, not the linear path the RI-CLPM assumes.
  S2 is descriptive under A4, so this validation decides no verdict. It reports how far an observed-score RI-CLPM can
  be trusted for a later real-data test.

A4. Counted evidence is ages 8-11 only (fix 4). Counted cells are C1 (Fuchs et al. 2009, grade 3, 45 per arm,
  individually randomised) and C2 (Fuchs et al. 2003, grade 3, 24 classes, about 375 pupils, randomised by class).
  C3 (Erbeli 2021, N 554) and C4 (Bailey 2020, N 9,612) become off-age sensitivity analyses outside the verdict. No
  repo-held panel design lies wholly inside 8-11: the design lines of K55 and F1 were searched, and they hold Erbeli
  (grades 1-4), Bailey (K-3) and Kievit 2019 (ages 6-8, N 227). S2 is therefore descriptive, and the verdict rests on
  S1. m = 2.

A5. Simulate at the actual n; the threshold is replaced (fix 5).
  Each replicate design is one independent world of the design's size, so no SE is extrapolated:
    C1: world N 405; the bottom third on the day-181 maths pretest is 135 learners, 45 per arm at random.
    C2: world N 600, which is 24 classes of 25; 8 classes per arm; 16 learners sampled per class (384).
    C3: world N 554 (sensitivity).
    C4: one world of N 9,612 per model if the budget allows, otherwise "not run (budget)" (sensitivity).
  Replicates: spent seeds 10-19 and 41-61 (31 worlds per model per counted cell), paired by seed across models.
  REPLACED RULE. The old rule was: "cell separates if D_c / SE_c >= 3.34, D_c = inner edge of the 95% CI of
  |mu_C - mu_R|". The new rule:
    The cell separates if |mu_C - mu_R| >= z(1 - .05 / (2m)) x SD_R + z(.80) x SD_C, with m = 2, i.e.
    2.241 SD_R + 0.842 SD_C. mu_X and SD_X are the mean and SD of the statistic over independent worlds of the
    design's size under model X. SD_X is a single study's SE. This is 80% power for one study's two-sided test, at
    alpha .05/m, of the rival's prediction.
  Simulation precision is a separate requirement, never subtracted: the between-world SE of mu_C - mu_R (paired by
  seed) must be <= 0.25 x max(SD_C, SD_R). Otherwise the cell reads UNDETERMINED (simulation precision) and is outside
  the verdict.
  The floors (A2) use the same rule.

A6. RIVAL-NOT-FITTABLE needs a direct-run check (fix 6). It requires all three of the following:
  (i)   direct full-size runs, not emulator predictions, at the 3 best points by emulator, on seeds 0-4, with each fit
        row's value and miss tabulated;
  (ii)  the bound-extension rule applied: any influential constant within 5% of a box bound gets that bound extended
        x/÷ 3 once, then round 2 and (i) are repeated;
  (iii) every directly run point, after (ii) and, if reached, tier 2, still misses at least one fit row.
  The table is part of the result.
  Fit runs use the GROWTH_COUP 0 switch (A1), not C_COUPLING 1e-6. Sections 2-3 are otherwise unchanged.

Updated prior (written before any run): SEPARABLE .15, NOT-SEPARABLE-AT-REALISTIC-N .60, RIVAL-NOT-FITTABLE .20, no
verdict (INSTRUMENT FAILED or UNDETERMINED) .05. S2 is no longer counted, and only small grade-3 trials remain.
The anchor-only effect is judged appreciable with prior .35.

Budget (unchanged cap: 3 cores at nice 19, about 10 h). If the projected total exceeds the cap, cuts are made in this
order: C4, robustness points, X0, then floor worlds 10 -> 5. The counted cells' worlds are never cut; precision then
decides UNDETERMINED.
"""


RESULT_FACTORIAL = """
FACTORIAL RESULT (10 Nov 2026; out/rival-coupling-cc/factorial.json). The study stopped before the refit under A1's
material-change rule (ii).
- Checks t1-t4, the patterns whitelist identity check and the RI-CLPM code check all pass. Test length: 10 items
  (parallel-form reliability .83).
- Rule (ii): on latent theta at N 600, all learners, GC1-AE1 minus GC0-AE0 in tutoring-B's effect on the untaught
  neighbour is -0.0034 SD (paired SE .0029, z -1.19, 10 worlds). The latent neighbour effect lies between -0.001 and
  +0.007 SD in every cell. Growth coupling moves S1 by nothing measurable.
- Observed neighbour effect: about -.025 SD in every cell, from a route all models share. The coupling readout's own
  part is -.0016. No cell is "manufactured" or "reversed" by the A2 thresholds.
- S2 observed RI-CLPM (maths-verbal): .378-.390 in every cell, with or without coupling. Latent: .14-.22.
- Anchor-only rule: appreciable (S1 C1 observed -.095, .70 SD_n, z -2.3; F5_sd +.0048 against a tolerance of .0040,
  z 5.1). The rival named by the rule is GC0-AE1.
- Descriptive differences, unrefitted, N 600, all learners: B's persistence at day 359 (latent) .385-.401 with growth
  coupling vs .317-.329 without; d_AA latent .96-.98 vs .78-.81, observed .644-.662 vs .676-.684 (the readout reverses
  the sign); P13_summer_loss .18-.19 vs .26-.27.
- Deviation: patterns.py fails at N 500 seed 12 in every cell, the unpatched base included (a pre-existing es1_answers
  fault). The patterns rows use spent seeds 10, 11 and 13 (PATT_SEEDS).
No refit, floor or separation has been run, and there is no verdict. The next step is the coordinator's decision.
"""

# ======================================================================================================================
# Implementation (after Amendment 1). Reads no corpus. Simulator seeds: spent only. Pinned files are not edited: the
# switches are installed in-process by patching world.py's own objects and source text (section 1, A1).
#
#   python3 rival_coupling_cc.py checks          # A1 t1-t4, test length, RI-CLPM code self-test
#   python3 rival_coupling_cc.py run <phase>     # factorial | fit1 | fit2 | confirm | floor | sep (resume-safe, 3 workers, nice 19)
#   python3 rival_coupling_cc.py report <phase>  # aggregate a phase into out/rival-coupling-cc/<phase>.json
#   python3 rival_coupling_cc.py job '<json>'    # one job (used by run)
# ======================================================================================================================
import os  # noqa: E402

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import contextlib  # noqa: E402
import inspect  # noqa: E402
import json  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE / "out" / "rival-coupling-cc"
RUNS = OUT / "runs"
sys.path.insert(0, str(HERE))
SPENT = set(range(0, 32)) | set(range(41, 62))
WHITELIST = ("P13_summer_loss", "P2_achievement", "P5_item_repeat", "P5_rich_pt", "P7_item_ratio")  # never anything else
PATTERNS_OV = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1"
# world.build's shared learner factor; its loadings are the module constants CEIL_B, CEIL_H (0.25, 0.15) since
# row 113. The rival replaces exactly this statement (work queue row 249), as section 1 (a) describes.
S_GEN = "general = CEIL_B * b[:, None] + CEIL_H * h[:, None]"
S_KT = "k_tilde = np.exp(general + 0.2 * rng.normal(size=(n, K)))"
BASE_LF = {"GEN_B": 0.25, "GEN_H": 0.15, "K_EPS": 0.2, "K_LEVEL": 0.0, "RATE_B": 0.3, "RATE_G_SD": 0.0, "KC_HALF": 195.0}
TUT_START, TUT_END, POST = 181, 260, 261  # tutoring on school days 181-260 inclusive; posttest at the start of day 261
WAVES = (89, 179, 269, 359)  # panel waves, measured after that school day


def W_import():
    import world as W
    return W


def install(cfg):
    """Install the model described by cfg into the freshly imported world module (one config per process)."""
    W = W_import()
    cfg = {**{"GC": 1, "AE": 1, "C": 0.80, **BASE_LF, "pair": None, "mv": 0.0, "N": 1500}, **cfg}
    W.N_LEARNERS = int(cfg["N"])
    W.C_COUPLING = float(cfg["C"])
    W.RATE_B = float(cfg["RATE_B"])
    W.KC_HALF = float(cfg["KC_HALF"])
    W.GEN_B, W.GEN_H, W.K_EPS, W.K_LEVEL = (float(cfg[k]) for k in ("GEN_B", "GEN_H", "K_EPS", "K_LEVEL"))
    src = inspect.getsource(W.build)
    assert src.count(S_GEN) == 1 and src.count(S_KT) == 1, "build statements not found exactly once"
    src = src.replace(S_GEN, "general = GEN_B * b[:, None] + GEN_H * h[:, None]")
    src = src.replace(S_KT, "k_tilde = np.exp(K_LEVEL + general + K_EPS * rng.normal(size=(n, K)))")
    ns = W.__dict__
    exec(compile(src, W.__file__, "exec"), ns)
    _build = ns["build"]
    sg = float(cfg["RATE_G_SD"])

    def build(seed=0):
        # world.build's APT_S branch rescales `general` with CEIL_B/CEIL_H, which the rival does not replace (it is not
        # in section 1 (a)); with APT_S on and refitted loadings the two would disagree, so refuse that combination.
        assert W.APT_S == 0 or (W.GEN_B, W.GEN_H) == (W.CEIL_B, W.CEIL_H), "rival loadings with APT_S > 0: not defined"
        w = _build(seed)
        z = np.random.default_rng([int(seed), 7741]).standard_normal(W.N_LEARNERS)
        w.rate_g = np.exp(sg * z - sg ** 2 / 2)
        return w
    W.build = build
    if sg > 0:
        _rate = W.rate

        def rate(w, idx=None):
            r = _rate(w) * w.rate_g
            return r if idx is None else r[idx]
        W.rate = rate
    gc, pair, mv = int(cfg["GC"]), cfg["pair"], float(cfg["mv"])
    mcomp = np.arange(W.comp(W.MATHS, 0), W.comp(W.MATHS, 0) + W.PER_DOMAIN)
    vcomp = np.arange(W.comp(W.VERBAL, 0), W.comp(W.VERBAL, 0) + W.PER_DOMAIN)
    if gc != 1 or pair or mv:
        def limit(self):
            L = self.k_tilde + self.theta @ self.M.T if gc else self.k_tilde.copy()
            if pair:
                a, b, lam = pair
                L[:, a] += lam * self.theta[:, b]
            if mv:
                L[:, mcomp] += mv * self.theta[:, vcomp].mean(1)[:, None]
                L[:, vcomp] += mv * self.theta[:, mcomp].mean(1)[:, None]
            return L
        W.World.limit = limit
    if int(cfg["AE"]) == 0:
        _anchor = W.anchor_strength

        def anchor_strength(w, ks, L, organiser=False):
            A = _anchor(w, ks, L, organiser)
            return np.broadcast_to(A.mean(0, keepdims=True), A.shape).copy()
        W.anchor_strength = anchor_strength
    return W, cfg


def score(W, w, d, n_items, form, stream, comps=None, upto=None):
    bw = W.branch(w)
    bw.rng = np.random.default_rng([int(w.seed), 8800, int(stream)])
    return W.test_score(bw, d, n_items=n_items, form=form, comps=comps, upto=upto)


def domain_tests(W, w, stream):
    return np.column_stack([score(W, w, d, 40, 8300 + d, stream * 10 + d, upto=7) for d in W.TAUGHT])


def taught_mean(W, w, d):
    q = min(W.PER_DOMAIN - 1, (w.day - 1) // W.DAYS_PER_COMP)
    k0 = W.comp(d, 0)
    return w.theta[:, k0:k0 + q + 1].mean(1)


def panel_wave(W, w, wave):
    obs = {d: score(W, w, dd, 40, 8400 + 10 * wave + dd, 500 + 10 * wave + dd)
           for d, dd in (("m", W.MATHS), ("v", W.VERBAL), ("s", W.SCIENCE))}
    lat = {d: taught_mean(W, w, dd) for d, dd in (("m", W.MATHS), ("v", W.VERBAL), ("s", W.SCIENCE))}
    return obs, lat


def advance(W, w, upto, extra=None, panel=None):
    """School days w.day .. upto-1 (summer at SUMMER_AT, as patterns.py and the intervention trace)."""
    while w.day < upto:
        if w.day == W.SUMMER_AT:
            W.decay_to(w, W.calendar(w.day))
        W.school_day(w, extra=extra)
        if panel is not None and (w.day - 1) in WAVES:
            panel[w.day - 1] = panel_wave(W, w, WAVES.index(w.day - 1))


def tutor(W, k):
    every = np.arange(W.N_LEARNERS)

    def hook(x):
        if TUT_START <= x.day <= TUT_END and (x.day - TUT_START) % 5 in (0, 2, 4):
            for _ in range(6):
                W.attempt(x, every, W.MATHS, np.full(W.N_LEARNERS, k), np.full(W.N_LEARNERS, -1), log=False)
    return hook


def ancova(y, arm, pre, which):
    """Coefficient of arm == which (vs arm == 0) in y ~ 1 + arm dummies + pre, divided by the control SD of y."""
    X = np.column_stack([np.ones(len(y)), arm == 1, arm == 2, pre]).astype(float)
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    return float(beta[which] / y[arm == 0].std(ddof=1))


def design_stats(W, w, seed, ys, pres, kind):
    """One design per world at its actual size (A5). ys/pres: {'obs': (ctrl, tB, tA) arrays, 'lat': ...}."""
    n = W.N_LEARNERS
    g = np.random.default_rng([int(seed), 991])
    out = {}
    if kind == "C1":
        elig = np.argsort(pres["mpre"], kind="stable")[: n // 3]
        pick = g.permutation(elig)[:135]
        arm = np.repeat([0, 1, 2], 45)
        for sc in ("obs", "lat"):
            y = np.array([ys[sc][a][i] for a, i in zip(arm, pick)])
            p = pres[sc][pick]
            out[f"d_BA_{sc}"] = ancova(y, arm, p, 1)
            out[f"d_AA_{sc}"] = ancova(y, arm, p, 2)
        pick_u = g.permutation(n)[:135]
        for sc in ("obs", "lat"):
            y = np.array([ys[sc][a][i] for a, i in zip(arm, pick_u)])
            out[f"d_BA_{sc}_unselected"] = ancova(y, arm, pres[sc][pick_u], 1)
    elif kind == "C2":
        classes = g.permutation(np.unique(w.cls))[:24]
        carm = np.repeat([0, 1, 2], 8)
        rows = []
        for c, a in zip(classes, carm):
            mem = np.flatnonzero(w.cls == c)
            rows.append((a, g.choice(mem, min(16, len(mem)), replace=False)))
        for sc in ("obs", "lat"):
            ym = np.array([ys[sc][a][m].mean() for a, m in rows])
            pm = np.array([pres[sc][m].mean() for a, m in rows])
            ctrl_sd = np.concatenate([ys[sc][0][m] for a, m in rows if a == 0]).std(ddof=1)
            X = np.column_stack([np.ones(24), carm == 1, carm == 2, pm]).astype(float)
            beta = np.linalg.lstsq(X, ym, rcond=None)[0]
            out[f"d_BA_{sc}"] = float(beta[1] / ctrl_sd)
            out[f"d_AA_{sc}"] = float(beta[2] / ctrl_sd)
    return out


# ---- RI-CLPM, Gaussian ML, 2 variables x T waves, each interval its own paths ----
def _chol2(p):
    return np.array([[np.exp(p[0]), 0.0], [p[1], np.exp(p[2])]])


def riclpm_sigma(p, T):
    Lri = _chol2(p[0:3])
    Lw1 = _chol2(p[3:6])
    V = Lw1 @ Lw1.T
    Bs, Ps = [], []
    for t in range(1, T):
        q = p[6 + 7 * (t - 1): 6 + 7 * t]
        Bs.append(q[:4].reshape(2, 2))
        Lp = _chol2(q[4:7])
        Ps.append(Lp @ Lp.T)
    covs = {(0, 0): V}
    for t in range(1, T):
        covs[(t, t)] = Bs[t - 1] @ covs[(t - 1, t - 1)] @ Bs[t - 1].T + Ps[t - 1]
        for s in range(t):
            covs[(t, s)] = Bs[t - 1] @ covs[(t - 1, s)]
    S = np.zeros((2 * T, 2 * T))
    for t in range(T):
        for s in range(t + 1):
            S[2 * t:2 * t + 2, 2 * s:2 * s + 2] = covs[(t, s)]
            S[2 * s:2 * s + 2, 2 * t:2 * t + 2] = covs[(t, s)].T
    J = np.tile(np.eye(2), (T, 1))
    return S + J @ (Lri @ Lri.T) @ J.T, Bs, covs


def riclpm_fit(X, Y):
    """X, Y: (n, T). Returns standardised within-person cross-lags per interval, x->y and y->x."""
    from scipy.optimize import minimize
    T = X.shape[1]
    sx, sy = X.std(), Y.std()
    D = np.empty((X.shape[0], 2 * T))
    D[:, 0::2], D[:, 1::2] = X / sx, Y / sy
    S = np.cov(D, rowvar=False, bias=True)
    p0 = np.zeros(6 + 7 * (T - 1))
    v = np.log(np.sqrt(0.3 * np.diag(S).mean()))
    p0[[0, 2, 3, 5]] = v
    for t in range(1, T):
        p0[6 + 7 * (t - 1): 6 + 7 * (t - 1) + 4] = [0.4, 0.0, 0.0, 0.4]
        p0[6 + 7 * (t - 1) + 4] = p0[6 + 7 * (t - 1) + 6] = v

    def f(p):
        Sig = riclpm_sigma(p, T)[0]
        s, ld = np.linalg.slogdet(Sig)
        if s <= 0:
            return 1e10
        return ld + np.trace(np.linalg.solve(Sig, S))
    r = min((minimize(f, p0 * m, method="L-BFGS-B", options={"maxiter": 5000}) for m in (1.0, 0.5)), key=lambda z: z.fun)
    _, Bs, covs = riclpm_sigma(r.x, T)
    xy = [float(Bs[t - 1][1, 0] * np.sqrt(covs[(t - 1, t - 1)][0, 0] / covs[(t, t)][1, 1])) for t in range(1, T)]
    yx = [float(Bs[t - 1][0, 1] * np.sqrt(covs[(t - 1, t - 1)][1, 1] / covs[(t, t)][0, 0])) for t in range(1, T)]
    return {"xy": xy, "yx": yx, "S2": float(np.mean([(a + b) / 2 for a, b in zip(xy, yx)])), "conv": bool(r.success)}


def panel_stats(panel):
    out = {}
    for sc in ("obs", "lat"):
        i = 0 if sc == "obs" else 1
        M = np.column_stack([panel[t][i]["m"] for t in WAVES])
        V = np.column_stack([panel[t][i]["v"] for t in WAVES])
        Sc = np.column_stack([panel[t][i]["s"] for t in WAVES])
        out[f"mv_{sc}"] = riclpm_fit(M, V)
        out[f"ms_{sc}"] = riclpm_fit(M, Sc)
    return out


def calib_rows(day0, day359):
    """F3-F6 from the four taught domains' fixed-form scores (40 items, all 8 components)."""
    R = np.corrcoef(day359, rowvar=False)
    return {"F3_gshare": float(np.linalg.eigvalsh(R)[-1] / 4), "F4_mean": float(day359.mean()),
            "F5_sd": float(day359.std(0, ddof=1).mean()), "F6_gain": float((day359 - day0).mean())}


def d_all(a, b):
    return float((b.mean() - a.mean()) / a.std(ddof=1))


def trial(spec):
    """One world at a design's size: panel waves, three tutoring branches, posttest, follow-up to day 359."""
    W, cfg = install(spec["cfg"])
    seed, kind, ni = int(spec["seed"]), spec["kind"], int(spec["ni"])
    assert seed in SPENT
    w = W.build(seed)
    A, B, A3, Q6 = (W.comp(W.MATHS, q) for q in (2, 4, 3, 6))
    res = {"m_AB": float(w.M[A, B]), "m_MV": float(w.M[W.comp(W.VERBAL, 0), W.comp(W.MATHS, 0):W.comp(W.MATHS, 0) + 8].sum())}
    day0 = domain_tests(W, w, 1)
    panel = {}
    advance(W, w, TUT_START, panel=panel)
    if kind == "P":  # panel only (S2 floor, C3 sensitivity)
        advance(W, w, W.SCHOOL_DAYS, panel=panel)
        res["panel"] = panel_stats(panel)
        res.update(calib_rows(day0, domain_tests(W, w, 2)))
        return res
    pre = {"obs": score(W, w, W.MATHS, ni, 8101, 11, comps=[A]), "lat": w.theta[:, A].copy(),
           "mpre": score(W, w, W.MATHS, 40, 8110, 12)}
    pre3 = {"obs": score(W, w, W.MATHS, ni, 8103, 14, comps=[A3]), "lat": w.theta[:, A3].copy()}
    br = [W.branch(w) for _ in range(3)]
    for a, hook in enumerate((None, tutor(W, B), tutor(W, A))):
        advance(W, br[a], POST, extra=hook)
    ys = {"obs": [score(W, b, W.MATHS, ni, 8102, 13, comps=[A]) for b in br], "lat": [b.theta[:, A].copy() for b in br]}
    ys3 = {"obs": [score(W, b, W.MATHS, ni, 8104, 15, comps=[A3]) for b in br], "lat": [b.theta[:, A3].copy() for b in br]}
    rb = W.branch(br[0])
    rb.theta[:, B] = br[1].theta[:, B]
    ro = score(W, rb, W.MATHS, ni, 8102, 13, comps=[A])
    res["all"] = {"d_BA_lat": d_all(ys["lat"][0], ys["lat"][1]), "d_BA_obs": d_all(ys["obs"][0], ys["obs"][1]),
                  "d_AA_lat": d_all(ys["lat"][0], ys["lat"][2]), "d_AA_obs": d_all(ys["obs"][0], ys["obs"][2]),
                  "readout_only_obs": d_all(ys["obs"][0], ro),
                  "d_BA3_lat": d_all(ys3["lat"][0], ys3["lat"][1]), "d_BA3_obs": d_all(ys3["obs"][0], ys3["obs"][1]),
                  "d_BB_lat_post": d_all(br[0].theta[:, B], br[1].theta[:, B])}
    s_lo, s_hi = [W.comp(W.SCIENCE, q) for q in (0, 1, 2)], [W.comp(W.SCIENCE, q) for q in (3, 4, 5)]
    for nm, cs, f in (("sci_shared", s_lo, 8120), ("sci_unshared", s_hi, 8121)):
        res["all"][f"{nm}_lat"] = d_all(br[0].theta[:, cs].mean(1), br[1].theta[:, cs].mean(1))
        res["all"][f"{nm}_obs"] = d_all(score(W, br[0], W.SCIENCE, 20, f, 16, comps=cs), score(W, br[1], W.SCIENCE, 20, f, 16, comps=cs))
    res["design"] = design_stats(W, br[0], seed, ys, {**pre, "mpre": pre["mpre"]}, kind)
    res["design_A3"] = {k: v for k, v in design_stats(W, br[0], seed, ys3, {**pre3, "mpre": pre["mpre"]}, kind).items()
                        if k.startswith("d_BA")}
    pc = dict(panel)
    advance(W, br[0], W.SCHOOL_DAYS, panel=pc)
    advance(W, br[1], W.SCHOOL_DAYS)
    res["all"]["pfl_q6_lat"] = d_all(br[0].theta[:, Q6], br[1].theta[:, Q6])
    res["all"]["pfl_q6_obs"] = d_all(score(W, br[0], W.MATHS, ni, 8130, 17, comps=[Q6]), score(W, br[1], W.MATHS, ni, 8130, 17, comps=[Q6]))
    res["all"]["d_BB_lat_359"] = d_all(br[0].theta[:, B], br[1].theta[:, B])
    res["all"]["d_BA_lat_359"] = d_all(br[0].theta[:, A], br[1].theta[:, A])
    res["panel"] = panel_stats(pc)
    res.update(calib_rows(day0, domain_tests(W, br[0], 2)))
    return res


def fitrun(spec):
    """Bare two-year run: F3-F6, and their sampling SEs at n 554 (200 subsamples)."""
    W, cfg = install(spec["cfg"])
    seed = int(spec["seed"])
    assert seed in SPENT
    w = W.build(seed)
    d0 = domain_tests(W, w, 1)
    advance(W, w, W.SCHOOL_DAYS)
    d1 = domain_tests(W, w, 2)
    res = calib_rows(d0, d1)
    g = np.random.default_rng([seed, 554])
    subs = [calib_rows(d0[i], d1[i]) for i in (g.choice(len(d0), min(554, len(d0)), replace=False) for _ in range(200))]
    res["se554"] = {k: float(np.std([s[k] for s in subs], ddof=1)) for k in res}
    return res


def patt(spec):
    """patterns.py in-process on the installed model; only WHITELIST keys are kept; its output file is deleted."""
    os.environ["OVERRIDE"] = PATTERNS_OV
    os.environ["TAG"] = "rcc-" + spec["name"]
    W, cfg = install(spec["cfg"])
    assert int(spec["seed"]) in SPENT
    import patterns as P
    sys.argv = ["patterns.py", "--seed", str(int(spec["seed"]))]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = HERE / "out" / f"patterns-{P.VERSION}-seed{int(spec['seed'])}.json"
    stats = json.loads(f.read_text())["stats"]
    f.unlink()
    return {k: float(stats[k]) for k in WHITELIST if k in stats}


def job(spec):
    t0 = time.time()
    res = {"trial": trial, "fitrun": fitrun, "patt": patt}[spec["type"]](spec)
    res["spec"], res["seconds"] = spec, round(time.time() - t0, 1)
    out = RUNS / spec["phase"] / f"{spec['name']}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=float) + "\n")


def run_jobs(specs, workers=3):
    todo = [s for s in specs if not (RUNS / s["phase"] / f"{s['name']}.json").exists()]
    print(f"{len(specs)} jobs, {len(todo)} to run", flush=True)
    live = []
    while todo or live:
        while todo and len(live) < workers:
            s = todo.pop(0)
            lg = RUNS / s["phase"] / f"{s['name']}.log"
            lg.parent.mkdir(parents=True, exist_ok=True)
            p = subprocess.Popen(["nice", "-n", "19", sys.executable, __file__, "job", json.dumps(s)],
                                 stdout=open(lg, "w"), stderr=subprocess.STDOUT, cwd=HERE)
            live.append((p, s))
        time.sleep(5)
        for p, s in list(live):
            if p.poll() is not None:
                live.remove((p, s))
                print(f"{'ok ' if p.returncode == 0 else 'ERR'} {s['phase']}/{s['name']}", flush=True)


def ni_items():
    return int(json.loads((OUT / "checks.json").read_text())["test_items"])


def _fields(w):
    return {k: v for k, v in vars(w).items() if isinstance(v, np.ndarray)}


def _same(a, b):
    fa, fb = _fields(a), _fields(b)
    bad = [k for k in fa if k != "rate_g" and not (k in fb and np.array_equal(fa[k], fb[k], equal_nan=True))]
    return bad


def check_t1():
    W = W_import()
    W.N_LEARNERS = 405
    ref = {}
    for s in (20, 21):
        w = W.build(s)
        ref[s] = [W.branch(w)]
        advance(W, w, 20)
        ref[s].append(w)
    W, _ = install({"N": 405})
    bad = {}
    for s in (20, 21):
        w = W.build(s)
        b0 = _same(ref[s][0], w)
        advance(W, w, 20)
        bad[s] = {"build": b0, "day20": _same(ref[s][1], w)}
    return {"pass": all(not v["build"] and not v["day20"] for v in bad.values()), "mismatch": bad}


def check_t2():
    W, _ = install({"N": 405, "GC": 0})
    w = W.build(20)
    ok = [bool(np.array_equal(w.limit(), w.k_tilde))]
    for d in (179, 359):
        advance(W, w, d)
        ok.append(bool(np.array_equal(w.limit(), w.k_tilde)))
    return {"pass": all(ok), "days_0_179_359": ok}


def check_t3():
    W0 = W_import()
    orig = W0.anchor_strength
    W, _ = install({"N": 405, "AE": 0})
    w = W.build(20)
    advance(W, w, 45)
    ks = [W.comp(d, 1) for d in W.TAUGHT]
    L = w.limit()
    a_on, a_off = orig(w, ks, L), W.anchor_strength(w, ks, L)
    return {"pass": bool(np.all(a_off == a_off[0]) and np.allclose(a_off[0], a_on.mean(0), atol=1e-12, rtol=0)),
            "between_learner_sd_on": a_on.std(0).tolist()}


def check_t4():
    W, _ = install({"N": 405, "C": 0.0})
    w = W.build(20)
    advance(W, w, 45)
    ks = [W.comp(d, 1) for d in W.TAUGHT]
    return {"pass": bool(np.all(W.anchor_strength(w, ks, w.limit()) == 0)), "note": "documents the exact-zero defect"}


def check_items():
    W, _ = install({"N": 405})
    w = W.build(20)
    advance(W, w, TUT_START)
    A = W.comp(W.MATHS, 2)
    rel = {}
    for n in (10, 20, 40, 80):
        rel[n] = float(np.corrcoef(score(W, w, W.MATHS, n, 8101, 11, comps=[A]), score(W, w, W.MATHS, n, 8102, 21, comps=[A]))[0, 1])
    pick = next((n for n in (10, 20, 40, 80) if rel[n] >= 0.80), 80)
    return {"reliability": rel, "test_items": pick}


def check_riclpm(reps=200):
    """Code check only (A3): recovery on data generated from an RI-CLPM, N 554, 4 waves."""
    out = {}
    for c in (0.0, 0.05, 0.10):
        g = np.random.default_rng([31, int(c * 100)])
        est = []
        for _ in range(reps):
            n, T = 554, 4
            ri = g.multivariate_normal([0, 0], [[0.5, 0.35], [0.35, 0.5]], n)
            wv = g.multivariate_normal([0, 0], [[0.5, 0.15], [0.15, 0.5]], n)
            Bm = np.array([[0.5, c], [c, 0.5]])
            X, Y = [wv[:, 0]], [wv[:, 1]]
            for t in range(1, T):
                wv = wv @ Bm.T + g.multivariate_normal([0, 0], [[0.37, 0.1], [0.1, 0.37]], n)
                X.append(wv[:, 0])
                Y.append(wv[:, 1])
            r = riclpm_fit(np.column_stack(X) + ri[:, :1], np.column_stack(Y) + ri[:, 1:])
            est.append(r["S2"])
        out[str(c)] = {"mean": float(np.mean(est)), "sd": float(np.std(est, ddof=1)), "bias_vs_raw_path": float(np.mean(est) - c)}
    out["note"] = ("generating within-person variances are ~.5 at every wave, so the standardised cross-lag is ~ the raw "
                   "path; bias is reported against it")
    out["pass"] = all(abs(out[k]["bias_vs_raw_path"]) < 0.02 for k in ("0.0", "0.05", "0.1"))
    return out


def check_patt():
    """Whitelisted patterns.py rows: patched (defaults) in-process equal a plain patterns.py run (N 500, seed 0)."""
    spec = {"type": "patt", "phase": "checks", "name": "ident-s0", "cfg": {"N": 500}, "seed": 0}
    subprocess.run([sys.executable, __file__, "job", json.dumps(spec)], cwd=HERE, check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    mine = json.loads((RUNS / "checks" / "ident-s0.json").read_text())
    env = {**os.environ, "OVERRIDE": "N_LEARNERS=500," + PATTERNS_OV, "TAG": "rcc-ref", "OMP_NUM_THREADS": "1"}
    subprocess.run([sys.executable, "patterns.py", "--seed", "0"], cwd=HERE, env=env, check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    f = HERE / "out" / "patterns-v7k-ee-rcc-ref-seed0.json"
    ref = json.loads(f.read_text())["stats"]
    f.unlink()
    eq = {k: mine.get(k) == float(ref[k]) for k in WHITELIST if k in ref}
    return {"pass": bool(eq) and all(eq.values()), "equal": eq}


CELLS = {"GC1AE1": {}, "GC0AE1": {"GC": 0}, "GC1AE0": {"AE": 0}, "GC0AE0": {"GC": 0, "AE": 0}, "X0": {"C": 0.0}}
SIZES = {"C1": 405, "C2": 600}
# patterns.py fails at N 500 seed 12 (es1_answers: np.stack of an empty list; a pre-existing harness fault, seen on the
# unpatched base GC1AE1), so the factorial's patterns rows use spent seeds 10, 11, 13 in every cell.
PATT_SEEDS = (10, 11, 13)


def specs_factorial():
    ni = ni_items()
    sp = []
    for cell, c in CELLS.items():
        for kind, N in SIZES.items():
            for s in range(10, 20):
                sp.append({"type": "trial", "phase": "factorial", "name": f"{cell}-{kind}-s{s}", "cfg": {**c, "N": N},
                           "seed": s, "kind": kind, "ni": ni})
        for s in PATT_SEEDS:
            sp.append({"type": "patt", "phase": "factorial", "name": f"{cell}-patt-s{s}", "cfg": {**c, "N": 500}, "seed": s})
    return sp


def load(phase):
    return {f.stem: json.loads(f.read_text()) for f in sorted((RUNS / phase).glob("*.json"))}


def _flat(r):
    """Scalars of one trial run: design and all-learner S1 statistics, S2 means, F rows."""
    o = {f"design.{k}": v for k, v in r.get("design", {}).items()}
    o.update({f"designA3.{k}": v for k, v in r.get("design_A3", {}).items()})
    o.update({f"all.{k}": v for k, v in r.get("all", {}).items()})
    for pk, pv in r.get("panel", {}).items():
        o[f"panel.{pk}.S2"] = pv["S2"]
        o[f"panel.{pk}.xy_mean"] = float(np.mean(pv["xy"]))
        o[f"panel.{pk}.yx_mean"] = float(np.mean(pv["yx"]))
    o.update({k: r[k] for k in ("F3_gshare", "F4_mean", "F5_sd", "F6_gain") if k in r})
    return o


def summarise(rows):
    keys = sorted(set().union(*[r.keys() for r in rows]))
    return {k: {"mean": float(np.mean([r[k] for r in rows if k in r])), "sd": float(np.std([r[k] for r in rows if k in r], ddof=1)),
                "n": sum(k in r for r in rows)} for k in keys}


def paired(a, b, key):
    """b - a, paired by seed; a, b: {seed: flat dict}."""
    ss = sorted(set(a) & set(b))
    d = np.array([b[s][key] - a[s][key] for s in ss])
    se = d.std(ddof=1) / np.sqrt(len(d))
    sdn = max(np.std([a[s][key] for s in ss], ddof=1), np.std([b[s][key] for s in ss], ddof=1))
    return {"diff": float(d.mean()), "se": float(se), "z": float(d.mean() / se) if se > 0 else float("inf"),
            "sd_n": float(sdn), "diff_over_sd_n": float(d.mean() / sdn) if sdn > 0 else float("nan"), "worlds": len(ss)}


def report_factorial():
    R = load("factorial")
    by = {}
    for name, r in R.items():
        cell, kind, s = name.split("-")
        if kind == "patt" and int(s[1:]) not in PATT_SEEDS:
            continue
        by.setdefault((cell, kind), {})[int(s[1:])] = _flat(r) if kind != "patt" else {k: r[k] for k in WHITELIST if k in r}
    out = {"summary": {f"{c}-{k}": summarise(list(v.values())) for (c, k), v in sorted(by.items())}}
    s1 = ["design.d_BA_obs", "design.d_BA_lat"]
    # anchor-only effect (A1): GC0AE1 - GC0AE0, and within GC1 for report
    ae = {}
    for gc in ("GC0", "GC1"):
        for kind in ("C1", "C2"):
            a, b = by[(f"{gc}AE0", kind)], by[(f"{gc}AE1", kind)]
            ae[f"{gc}-{kind}"] = {k: paired(a, b, k) for k in s1 + ["all.d_BA_lat", "all.d_BA_obs", "F3_gshare", "F4_mean", "F5_sd", "F6_gain"]}
        a, b = by[(f"{gc}AE0", "patt")], by[(f"{gc}AE1", "patt")]
        ae[f"{gc}-patt"] = {k: paired(a, b, k) for k in ("P13_summer_loss", "P2_achievement")}
    out["anchor_only"] = ae
    # fit tolerances available at the factorial (operational, disclosed): F3-F6 the base's SD over 10 worlds at N 600
    # scaled to n 554; F2 max(SD over 3 seeds, (1 - r^2)/sqrt(551)); F1 its between-seed SD (the GO margin)
    base6, basep = by[("GC1AE1", "C2")], by[("GC1AE1", "patt")]
    tol = {k: float(np.std([v[k] for v in base6.values()], ddof=1) * np.sqrt(600 / 554)) for k in ("F3_gshare", "F4_mean", "F5_sd", "F6_gain")}
    r2 = np.mean([v["P2_achievement"] for v in basep.values()])
    tol["P2_achievement"] = float(max(np.std([v["P2_achievement"] for v in basep.values()], ddof=1), (1 - r2 ** 2) / np.sqrt(551)))
    tol["P13_summer_loss"] = float(np.std([v["P13_summer_loss"] for v in basep.values()], ddof=1))
    out["fit_tolerance_factorial"] = tol
    hits = []
    for kind in ("C1", "C2"):
        p = ae[f"GC0-{kind}"]["design.d_BA_obs"]
        if abs(p["diff"]) >= 0.5 * p["sd_n"] and abs(p["z"]) >= 2:
            hits.append(f"S1 {kind}")
    for k in ("F3_gshare", "F4_mean", "F5_sd", "F6_gain"):
        p = ae["GC0-C2"][k]
        if abs(p["diff"]) >= tol[k] and abs(p["z"]) >= 2:
            hits.append(k)
    for k in ("P13_summer_loss", "P2_achievement"):
        p = ae["GC0-patt"][k]
        if abs(p["diff"]) >= tol[k] and abs(p["z"]) >= 2:
            hits.append(k)
    out["anchor_appreciable"] = hits
    out["rival"] = ("GC0AE1: zero growth coupling with retained anchor encoding" if hits
                    else "GC0AE0: common cause (no component-to-component influence)")
    mc = paired(by[("GC0AE0", "C2")], by[("GC1AE1", "C2")], "all.d_BA_lat")
    out["material_ii"] = {**mc, "stop": abs(mc["z"]) < 2}
    # readout: manufactured / reversed, by cell and kind (all-learner effects)
    ro = {}
    for (c, k), v in by.items():
        if k == "patt":
            continue
        lat = np.mean([x["all.d_BA_lat"] for x in v.values()])
        obs = np.mean([x["all.d_BA_obs"] for x in v.values()])
        ro[f"{c}-{k}"] = {"lat": float(lat), "obs": float(obs), "readout_only": float(np.mean([x["all.readout_only_obs"] for x in v.values()])),
                          "manufactured": bool(abs(lat) < 0.05 <= abs(obs)), "reversed": bool(np.sign(lat) != np.sign(obs) and abs(obs) >= 0.05)}
    out["readout"] = ro
    (OUT / "factorial.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps({"anchor_appreciable": hits, "rival": out["rival"], "material_ii": out["material_ii"]}, indent=1))


# ---- refit (section 3, A6) ----
BOX = {"GEN_B": (0.0833, 0.75), "GEN_H": (0.05, 0.45), "K_EPS": (0.0667, 0.6), "K_LEVEL": (0.0, float(np.log(5))),
       "RATE_B": (0.1, 0.9), "RATE_G_SD": (0.0, 0.6)}
NATURAL_FLOOR = {"K_LEVEL", "RATE_G_SD"}  # 0 is the mechanism's own floor (coupling only raises L; 0 = no rate factor)
FROWS = ("P13_summer_loss", "P2_achievement", "F3_gshare", "F4_mean", "F5_sd", "F6_gain")
P13_BAND = (0.05, 0.35)


def rival_cell():
    f = json.loads((OUT / "factorial.json").read_text())
    return {"GC": 0, "AE": 1} if f["rival"].startswith("GC0AE1") else {"GC": 0, "AE": 0}


TIER = int(os.environ.get("RCC_TIER", "1"))
PFX = "" if TIER == 1 else f"t{TIER}"


# Tier-2 box (section 2, A6 iii): the tier-1 box after the bound extension (GEN_B lower bound / 3, fit3) plus KC_HALF.
BOX_T2 = {**BOX, "GEN_B": (0.0833 / 3, 0.75), "KC_HALF": (65.0, 585.0)}


def box():
    if TIER == 2:
        return dict(BOX_T2)
    f = OUT / "box.json"
    return {k: tuple(v) for k, v in json.loads(f.read_text()).items()} if f.exists() else dict(BOX)


def to_cfg(u, bx):
    return {k: float(lo + ui * (hi - lo)) for ui, (k, (lo, hi)) in zip(u, bx.items())}


def maximin_lhd(n, d, seed, k=1000):
    g = np.random.default_rng(seed)
    best, bd = None, -1
    for _ in range(k):
        X = (np.column_stack([g.permutation(n) for _ in range(d)]) + g.random((n, d))) / n
        dist = np.sqrt(((X[:, None] - X[None]) ** 2).sum(-1))[np.triu_indices(n, 1)].min()
        if dist > bd:
            best, bd = X, dist
    return best


def fit_specs(phase, pts, seeds, N):
    cell, sp = rival_cell(), []
    for i, cfg in pts:
        for s in seeds:
            for t in ("fitrun", "patt"):
                sp.append({"type": t, "phase": phase, "name": f"{i}-{t}-s{s}", "cfg": {**cell, **cfg, "N": N}, "seed": s})
    return sp


def specs_fit1():
    bx = box()
    U = maximin_lhd(100, len(bx), 20261110)
    H = np.random.default_rng(20261111).random((20, len(bx)))
    pts = [(f"d{j:03d}", to_cfg(u, bx)) for j, u in enumerate(U)] + [(f"h{j:02d}", to_cfg(u, bx)) for j, u in enumerate(H)]
    (OUT / f"{PFX}fit1-design.json").write_text(json.dumps(dict(pts), indent=1) + "\n")
    base = [] if PFX else [{"type": t, "phase": "fit1", "name": f"base-{t}-s{s}", "cfg": {"N": 500}, "seed": s}
                           for s in (0, 1, 2) for t in ("fitrun", "patt")]
    return base + fit_specs(f"{PFX}fit1", pts, (0,), 500)


def point_stats(phase):
    R = load(phase)
    pts = {}
    for name, r in R.items():
        pid, t, s = name.rsplit("-", 2)
        d = pts.setdefault(pid, {}).setdefault(int(s[1:]), {})
        if t == "patt":
            d.update({k: r[k] for k in ("P13_summer_loss", "P2_achievement") if k in r})
        else:
            d.update({k: r[k] for k in ("F3_gshare", "F4_mean", "F5_sd", "F6_gain")})
            d["se554"] = r["se554"]
            d["cfg"] = {k: r["spec"]["cfg"].get(k, BASE_LF[k]) for k in box()}
    if "base" not in pts and phase.startswith("t"):
        pts["base"] = point_stats(phase[2:])["base"]
    return pts


def targets_from_base(base):
    """Centre, tolerance and seed SD of each fit row from base runs {seed: stats}."""
    tg = {}
    for k in FROWS:
        v = np.array([b[k] for b in base.values()])
        sd = float(v.std(ddof=1))
        if k == "P13_summer_loss":
            tg[k] = {"band": P13_BAND, "sd": sd}
            continue
        if k == "P2_achievement":
            se = float((1 - v.mean() ** 2) / np.sqrt(551))
        else:
            se = float(np.mean([b["se554"][k] for b in base.values()]))
        tg[k] = {"centre": float(v.mean()), "tol": max(sd, se), "sd": sd, "se554": se}
    return tg


def row_score(k, m, tg):
    """0 when the row passes GO (one SD / one tolerance inside), else how far it misses in those units."""
    t = tg[k]
    if k == "P13_summer_loss":
        sd = max(t["sd"], 1e-9)
        lo, hi = t["band"]
        return float(max(0.0, (lo + sd - m) / sd, (m - (hi - sd)) / sd))
    return float(max(0.0, abs(m - t["centre"]) / t["tol"] - 1.0))


def features(U):
    d = U.shape[1]
    cols = [U, U ** 2] + [U[:, [i]] * U[:, [j]] for i in range(d) for j in range(i + 1, d)]
    return np.column_stack([np.ones(len(U))] + cols)


def emulate(U, Y, Uh, Yh, alpha=1e-3):
    F, Fh = features(U), features(Uh)
    beta = np.linalg.solve(F.T @ F + alpha * np.eye(F.shape[1]), F.T @ Y)
    res = Yh - Fh @ beta
    r2 = 1 - (res ** 2).sum() / ((Yh - Yh.mean()) ** 2).sum()
    return beta, float(r2), float((res ** 2).mean())


def report_fit1(phase=None, extra_phases=()):
    phase = phase or f"{PFX}fit1"
    bx = box()
    pts = point_stats(phase)
    for ph in extra_phases:
        for pid, v in point_stats(ph).items():
            pts[f"{ph}:{pid}"] = v
    base = pts.pop("base")
    tg = targets_from_base(base)
    lo = np.array([v[0] for v in bx.values()])
    wd = np.array([v[1] - v[0] for v in bx.values()])

    def U_of(v):
        c = next(iter(v.values()))["cfg"]
        return (np.array([c[k] for k in bx]) - lo) / wd

    tr = {k: v for k, v in pts.items() if not k.split(":")[-1].startswith("h")}
    ho = {k: v for k, v in pts.items() if k.startswith("h")}
    mean = lambda v, k: float(np.mean([x[k] for x in v.values()]))  # noqa: E731
    U = np.array([U_of(v) for v in tr.values()])
    Uh = np.array([U_of(v) for v in ho.values()])
    em = {}
    for k in FROWS:
        Y = np.array([mean(v, k) for v in tr.values()])
        Yh = np.array([mean(v, k) for v in ho.values()])
        beta, r2, err = emulate(U, Y, Uh, Yh)
        em[k] = {"beta": beta, "r2": r2, "err": err, "trusted": r2 >= 0.7}
    C = np.random.default_rng(7).random((200_000, len(bx)))
    FC = features(C)
    imp = np.zeros((len(C), len(FROWS)))
    for j, k in enumerate(FROWS):
        pred = FC @ em[k]["beta"]
        t = tg[k]
        if k == "P13_summer_loss":
            dist = np.maximum(0, np.maximum(t["band"][0] - pred, pred - t["band"][1]))
        else:
            dist = np.maximum(0, np.abs(pred - t["centre"]) - 2 * t["tol"])
        imp[:, j] = dist / np.sqrt(em[k]["err"] + t["sd"] ** 2)
    trusted = [j for j, k in enumerate(FROWS) if em[k]["trusted"]]
    maxI = imp[:, trusted].max(1) if trusted else np.zeros(len(C))
    ni = np.flatnonzero(maxI <= 3.0)
    # direct (not emulated) scores of every run point so far
    direct = {pid: {"score": max(row_score(k, mean(v, k), tg) for k in FROWS), "rows": {k: mean(v, k) for k in FROWS},
                    "cfg": next(iter(v.values()))["cfg"], "seeds": len(v)} for pid, v in pts.items()}
    out = {"targets": tg, "emulators": {k: {"r2": v["r2"], "trusted": v["trusted"]} for k, v in em.items()},
           "ni_share": float(len(ni) / len(C)), "direct_best": sorted(direct.items(), key=lambda kv: kv[1]["score"])[:10]}
    pool = C[ni] if len(ni) >= 30 else C[np.argsort(maxI)[:500]]
    g = np.random.default_rng(20261112)
    sel = [pool[g.integers(len(pool))]]
    dmin = np.sqrt(((pool - sel[0]) ** 2).sum(1))
    while len(sel) < 30:
        j = int(np.argmax(dmin))
        sel.append(pool[j])
        dmin = np.minimum(dmin, np.sqrt(((pool - pool[j]) ** 2).sum(1)))
    out["round2"] = {f"r{j:02d}": to_cfg(u, bx) for j, u in enumerate(sel)}
    out["round2_from"] = "not-implausible region" if len(ni) >= 30 else "least implausible 500 (region < 30 points)"
    # emulator best points (for A6 direct check)
    best = np.argsort(maxI if trusted else imp.max(1))[:1]
    out["emulator_best"] = to_cfg(C[best[0]], bx)
    name = f"{PFX}fit1" if not extra_phases else "fit3-design"
    (OUT / f"{name}.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({"emulators": out["emulators"], "ni_share": out["ni_share"], "round2_from": out["round2_from"],
                      "direct_best_scores": [(p, round(v["score"], 2)) for p, v in out["direct_best"][:5]]}, indent=1))


def specs_fit2():
    r2 = json.loads((OUT / f"{PFX}fit1.json").read_text())["round2"]
    return fit_specs(f"{PFX}fit2", list(r2.items()), (0, 1, 2), 500) + \
        ([] if PFX else [{"type": t, "phase": "fit2", "name": f"base-{t}-s{s}", "cfg": {"N": 500}, "seed": s}
                         for s in (0, 1, 2) for t in ("fitrun", "patt")])


def report_fit2():
    pts = point_stats(f"{PFX}fit2")
    tg = targets_from_base(pts.pop("base"))
    mean = lambda v, k: float(np.mean([x[k] for x in v.values()]))  # noqa: E731
    sc = sorted(((max(row_score(k, mean(v, k), tg) for k in FROWS), pid, {k: mean(v, k) for k in FROWS},
                  next(iter(v.values()))["cfg"]) for pid, v in pts.items()), key=lambda z: z[0])
    out = {"targets": tg, "ranked": [{"id": p, "score": s, "rows": r, "cfg": c} for s, p, r, c in sc]}
    out["chosen3"] = {p: c for s, p, r, c in sc[:3]}
    bx = box()
    near = {}
    for p, c in out["chosen3"].items():
        near[p] = [k for k, (lo, hi) in bx.items() if (c[k] - lo) < 0.05 * (hi - lo) and k not in NATURAL_FLOOR
                   or (hi - c[k]) < 0.05 * (hi - lo)]
    out["near_bound"] = near
    (OUT / f"{PFX}fit2.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({"top": [(d["id"], round(d["score"], 2)) for d in out["ranked"][:6]], "near_bound": near}, indent=1))


def specs_confirm():
    ch = json.loads((OUT / f"{PFX}fit2.json").read_text())["chosen3"]
    sp = fit_specs(f"{PFX}confirm", list(ch.items()), range(5), 1500)
    return sp + ([] if PFX else [{"type": t, "phase": "confirm", "name": f"base-{t}-s{s}", "cfg": {"N": 1500}, "seed": s}
                                 for s in range(5) for t in ("fitrun", "patt")])


def report_confirm():
    pts = point_stats(f"{PFX}confirm")
    tg = targets_from_base(pts.pop("base"))
    mean = lambda v, k: float(np.mean([x[k] for x in v.values()]))  # noqa: E731
    tab = {}
    for pid, v in pts.items():
        rows = {}
        for k in FROWS:
            m = mean(v, k)
            if k == "P13_summer_loss":
                sd = float(np.std([x[k] for x in v.values()], ddof=1))
                go = P13_BAND[0] + sd <= m <= P13_BAND[1] - sd
                rows[k] = {"mean": m, "sd": sd, "go": bool(go)}
            else:
                rows[k] = {"mean": m, "miss_in_tol": (m - tg[k]["centre"]) / tg[k]["tol"], "go": bool(abs(m - tg[k]["centre"]) <= tg[k]["tol"])}
        tab[pid] = {"rows": rows, "go": all(r["go"] for r in rows.values()), "cfg": next(iter(v.values()))["cfg"],
                    "worst": max(abs(r.get("miss_in_tol", 0.0)) for r in rows.values())}
    gos = sorted((v["worst"], p) for p, v in tab.items() if v["go"])
    out = {"targets": tg, "direct_table": tab, "chosen": gos[0][1] if gos else None,
           "rival_cfg": {**rival_cell(), **tab[gos[0][1]]["cfg"]} if gos else None}
    (OUT / f"{PFX}confirm.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({p: {"go": v["go"], "rows_go": {k: r["go"] for k, r in v["rows"].items()}} for p, v in tab.items()}, indent=1),
          "\nchosen:", out["chosen"])


# ---- floors (A2, A3) and separation (A5) ----
Z_A, Z_P = 2.241, 0.842  # z(1 - .05 / (2 x 2)), z(.80)
SEP_SEEDS = list(range(10, 20)) + list(range(41, 62))


def rival_cfg():
    return json.loads((OUT / "confirm.json").read_text())["rival_cfg"]


def base_m():
    r = next(iter(load("factorial").values()))
    for v in load("factorial").values():
        if v["spec"]["name"].startswith("GC1AE1-C"):
            return v["m_AB"], v["m_MV"]
    return r["m_AB"], r["m_MV"]


def specs_floor():
    rc, ni = rival_cfg(), ni_items()
    mab, mmv = base_m()
    W = None  # noqa: F841
    A, B = 8 * 0 + 2, 8 * 0 + 4  # maths q2, q4 (maths is domain 0: comp(MATHS, q) = q)
    sp = []
    for f in (0, 1, 4, 16):
        for kind, N in SIZES.items():
            for s in range(22, 32):
                sp.append({"type": "trial", "phase": "floor", "name": f"s1x{f}-{kind}-s{s}",
                           "cfg": {**rc, "N": N, "pair": [A, B, f * mab]}, "seed": s, "kind": kind, "ni": ni})
        for s in range(22, 32):
            sp.append({"type": "trial", "phase": "floor", "name": f"s2x{f}-P-s{s}", "cfg": {**rc, "N": 600, "mv": f * mmv},
                       "seed": s, "kind": "P", "ni": ni})
    return sp


def power_rule(a, b):
    """a: null-side values, b: alternative-side values (independent worlds). Separates if |mb - ma| >= Z_A sd_a + Z_P sd_b."""
    ma, mb, sa, sb = np.mean(a), np.mean(b), np.std(a, ddof=1), np.std(b, ddof=1)
    need = Z_A * sa + Z_P * sb
    return {"mu_null": float(ma), "sd_null": float(sa), "mu_alt": float(mb), "sd_alt": float(sb), "diff": float(mb - ma),
            "needed": float(need), "ratio": float(abs(mb - ma) / need) if need > 0 else float("inf"), "separates": bool(abs(mb - ma) >= need)}


def report_floor():
    R = load("floor")
    by = {}
    for name, r in R.items():
        arm, kind, sd = name.split("-")
        by.setdefault((arm, kind), {})[int(sd[1:])] = _flat(r)
    out = {"S1": {}, "S2": {}}
    for kind in SIZES:
        tab = {}
        for sc in ("obs", "lat"):
            k = f"design.d_BA_{sc}"
            ms = [float(np.mean([v[k] for v in by[(f"s1x{f}", kind)].values()])) for f in (0, 1, 4, 16)]
            tab[sc] = {"means_by_lambda_x": dict(zip(("0", "1", "4", "16"), ms)),
                       "monotone": bool(all(np.diff(ms) > 0) or all(np.diff(ms) < 0))}
        tab["all_learner"] = {f"x{f}": {q: float(np.mean([v[f"all.{q}"] for v in by[(f"s1x{f}", kind)].values()]))
                                        for q in ("d_BA_lat", "d_BA_obs", "readout_only_obs")} for f in (0, 1, 4, 16)}
        for f, d in tab["all_learner"].items():
            d["manufactured"] = bool(abs(d["d_BA_lat"]) < 0.05 <= abs(d["d_BA_obs"]))
            d["reversed"] = bool(np.sign(d["d_BA_lat"]) != np.sign(d["d_BA_obs"]) and abs(d["d_BA_obs"]) >= 0.05)
        pr = power_rule([v["design.d_BA_obs"] for v in by[("s1x0", kind)].values()],
                        [v["design.d_BA_obs"] for v in by[("s1x16", kind)].values()])
        tab["power_x16_vs_0"] = pr
        tab["floor_pass"] = bool(tab["obs"]["monotone"] and pr["separates"])
        out["S1"][kind] = tab
    for pk in ("mv_obs", "mv_lat", "ms_obs", "ms_lat"):
        k = f"panel.{pk}.S2"
        vals = {f: [v[k] for v in by[(f"s2x{f}", "P")].values()] for f in (0, 1, 4, 16)}
        ms = [float(np.mean(vals[f])) for f in (0, 1, 4, 16)]
        out["S2"][pk] = {"means_by_lambda_x": dict(zip(("0", "1", "4", "16"), ms)), "sd_x0": float(np.std(vals[0], ddof=1)),
                         "bias_at_0": ms[0], "monotone": bool(all(np.diff(ms) > 0) or all(np.diff(ms) < 0))}
    (OUT / "floor.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({k: {"floor_pass": v["floor_pass"], "monotone_obs": v["obs"]["monotone"]} for k, v in out["S1"].items()}, indent=1))


def specs_sep():
    rc, ni = rival_cfg(), ni_items()
    sp = []
    for model, cfg in (("coupling", {}), ("rival", rc)):
        for kind, N in SIZES.items():
            for s in SEP_SEEDS:
                sp.append({"type": "trial", "phase": "sep", "name": f"{model}-{kind}-s{s}", "cfg": {**cfg, "N": N},
                           "seed": s, "kind": kind, "ni": ni})
        for s in range(10, 20):  # C3 sensitivity (off-age panel, N 554)
            sp.append({"type": "trial", "phase": "sep", "name": f"{model}-C3-s{s}", "cfg": {**cfg, "N": 554},
                       "seed": s, "kind": "P", "ni": ni})
    for c in (0.40, 0.95):  # robustness, unrefitted
        for kind, N in SIZES.items():
            for s in (5, 6, 7, 8):
                sp.append({"type": "trial", "phase": "sep", "name": f"c{int(c * 100):03d}-{kind}-s{s}", "cfg": {"C": c, "N": N},
                           "seed": s, "kind": kind, "ni": ni})
    return sp


def report_sep():
    R = load("sep")
    by = {}
    for name, r in R.items():
        m, kind, sd = name.split("-")
        by.setdefault((m, kind), {})[int(sd[1:])] = _flat(r)
    fl = json.loads((OUT / "floor.json").read_text())["S1"]
    out = {"cells": {}, "descriptive": {}}
    for kind in SIZES:
        C, Rv = by[("coupling", kind)], by[("rival", kind)]
        cell = {}
        for sc in ("obs", "lat"):
            k = f"design.d_BA_{sc}"
            pr = power_rule([v[k] for v in Rv.values()], [v[k] for v in C.values()])
            pp = paired(Rv, C, k)
            pr["sim_se_diff"] = pp["se"]
            pr["precise"] = bool(pp["se"] <= 0.25 * max(pr["sd_null"], pr["sd_alt"]))
            cell[sc] = pr
        cell["floor_pass"] = fl[kind]["floor_pass"]
        o = cell["obs"]
        cell["status"] = ("BELOW FLOOR" if not cell["floor_pass"] else "UNDETERMINED (simulation precision)" if not o["precise"]
                          else "SEPARATES" if o["separates"] else "DOES NOT SEPARATE")
        out["cells"][kind] = cell
        desc = {}
        for k in ("all.d_BA_lat", "all.d_BA_obs", "all.readout_only_obs", "all.sci_shared_lat", "all.sci_unshared_lat",
                  "all.sci_shared_obs", "all.sci_unshared_obs", "all.pfl_q6_lat", "all.pfl_q6_obs", "all.d_BB_lat_359",
                  "all.d_BA3_lat", "all.d_BA3_obs", "design.d_BA_obs_unselected", "designA3.d_BA_obs", "panel.mv_obs.S2",
                  "panel.mv_lat.S2", "panel.ms_obs.S2", "panel.ms_lat.S2"):
            if all(k in v for v in C.values()) and all(k in v for v in Rv.values()):
                desc[k] = {"coupling": float(np.mean([v[k] for v in C.values()])), "rival": float(np.mean([v[k] for v in Rv.values()])),
                           "power": power_rule([v[k] for v in Rv.values()], [v[k] for v in C.values()])["ratio"]}
        for c in ("c040", "c095"):
            if (c, kind) in by:
                desc[f"{c}.design.d_BA_obs"] = float(np.mean([v["design.d_BA_obs"] for v in by[(c, kind)].values()]))
                desc[f"{c}.design.d_BA_lat"] = float(np.mean([v["design.d_BA_lat"] for v in by[(c, kind)].values()]))
        out["descriptive"][kind] = desc
    if ("coupling", "C3") in by:
        out["descriptive"]["C3_offage_panel"] = {k: power_rule([v[k] for v in by[("rival", "C3")].values()],
                                                               [v[k] for v in by[("coupling", "C3")].values()])
                                                 for k in ("panel.mv_obs.S2", "panel.mv_lat.S2", "panel.ms_obs.S2")}
    sep = [k for k, c in out["cells"].items() if c["status"] == "SEPARATES"]
    usable = [k for k, c in out["cells"].items() if c["status"] in ("SEPARATES", "DOES NOT SEPARATE")]
    n_of = {"C1": "45 per arm (Fuchs et al. 2009 design)", "C2": "24 classes, ~375 pupils (Fuchs et al. 2003 design)"}
    if sep:
        k = "C1" if "C1" in sep else sep[0]
        out["verdict"] = f"SEPARABLE (S1 d_BA, {n_of[k]})"
    elif usable:
        out["verdict"] = "NOT-SEPARABLE-AT-REALISTIC-N"
    else:
        out["verdict"] = "NO VERDICT: " + "; ".join(f"{k} {c['status']}" for k, c in out["cells"].items())
    (OUT / "separation.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({k: {"status": c["status"], "obs": c["obs"], "lat_ratio": c["lat"]["ratio"]} for k, c in out["cells"].items()}, indent=1),
          "\nVERDICT:", out["verdict"])


def report_boundcheck():
    """Section 3 box-bound rule at the chosen point: influence = sum over fit rows of |d emulator / d u| / tol
    (u = position in the box, round-1 emulators); a constant is influential when in the top half."""
    conf = json.loads((OUT / "confirm.json").read_text())
    res = {}
    for ch in conf["direct_table"]:
        res[ch] = _boundcheck_point(conf, ch)
    hit = sorted({k for v in res.values() for k in v["extend"]})
    out = {"points": res, "extend": hit}
    (OUT / "boundcheck.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


def _boundcheck_point(conf, ch):
    bx = box()
    pts = point_stats("fit1")
    base = pts.pop("base")
    tg = targets_from_base(base)
    lo = np.array([v[0] for v in bx.values()])
    wd = np.array([v[1] - v[0] for v in bx.values()])
    U_of = lambda v: (np.array([next(iter(v.values()))["cfg"][k] for k in bx]) - lo) / wd  # noqa: E731
    tr = {k: v for k, v in pts.items() if not k.startswith("h")}
    ho = {k: v for k, v in pts.items() if k.startswith("h")}
    mean = lambda v, k: float(np.mean([x[k] for x in v.values()]))  # noqa: E731
    U, Uh = np.array([U_of(v) for v in tr.values()]), np.array([U_of(v) for v in ho.values()])
    c = conf["direct_table"][ch]["cfg"]
    u0 = (np.array([c[k] for k in bx]) - lo) / wd
    infl = np.zeros(len(bx))
    for k in FROWS:
        beta = emulate(U, np.array([mean(v, k) for v in tr.values()]), Uh, np.array([mean(v, k) for v in ho.values()]))[0]
        scale = tg[k]["sd"] if k == "P13_summer_loss" else tg[k]["tol"]
        for j in range(len(bx)):
            e = np.zeros(len(bx))
            e[j] = 1e-3
            g = (features((u0 + e)[None])[0] - features((u0 - e)[None])[0]) @ beta / 2e-3
            infl[j] += abs(g) / max(scale, 1e-9)
    names = list(bx)
    order = np.argsort(-infl)
    top = {names[j] for j in order[: len(names) // 2]}
    near = [k for k, (l, h) in bx.items() if ((c[k] - l) < 0.05 * (h - l) and k not in NATURAL_FLOOR) or (h - c[k]) < 0.05 * (h - l)]
    hit = [k for k in near if k in top]
    return {"influence": dict(zip(names, map(float, infl))), "top_half": sorted(top), "near_bound": near, "extend": hit}


def specs_fit3():
    """Bound extension (A6 ii): one more round 2 in the extended box, designed from rounds 1 and 2's emulators."""
    f = OUT / "fit3-design.json"
    if not f.exists():
        report_fit1("fit1", extra_phases=("fit2",))
    r2 = json.loads(f.read_text())["round2"]
    return fit_specs("fit3", [(f"e{k[1:]}", v) for k, v in r2.items()], (0, 1, 2), 500)


def report_fit3():
    pts = point_stats("fit3")
    tg = targets_from_base(point_stats("fit2")["base"])
    mean = lambda v, k: float(np.mean([x[k] for x in v.values()]))  # noqa: E731
    sc = sorted(((max(row_score(k, mean(v, k), tg) for k in FROWS), pid, {k: mean(v, k) for k in FROWS},
                  next(iter(v.values()))["cfg"]) for pid, v in pts.items()), key=lambda z: z[0])
    out = {"targets": tg, "ranked": [{"id": p, "score": s_, "rows": r, "cfg": c} for s_, p, r, c in sc],
           "chosen3": {p: c for s_, p, r, c in sc[:3]}, "box": box()}
    (OUT / "fit3.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({"top": [(d["id"], round(d["score"], 2)) for d in out["ranked"][:6]]}, indent=1))


def specs_confirm2():
    ch = json.loads((OUT / "fit3.json").read_text())["chosen3"]
    return fit_specs("confirm2", list(ch.items()), range(5), 1500)


def report_confirm2():
    """Direct full-size runs at fit3's best 3 points; base from the first confirmation (same seeds, same code)."""
    pts = point_stats("confirm2")
    tg = targets_from_base(point_stats("confirm")["base"])
    mean = lambda v, k: float(np.mean([x[k] for x in v.values()]))  # noqa: E731
    tab = {}
    for pid, v in pts.items():
        rows = {}
        for k in FROWS:
            m = mean(v, k)
            if k == "P13_summer_loss":
                sd = float(np.std([x[k] for x in v.values()], ddof=1))
                rows[k] = {"mean": m, "sd": sd, "go": bool(P13_BAND[0] + sd <= m <= P13_BAND[1] - sd)}
            else:
                rows[k] = {"mean": m, "miss_in_tol": (m - tg[k]["centre"]) / tg[k]["tol"], "go": bool(abs(m - tg[k]["centre"]) <= tg[k]["tol"])}
        tab[pid] = {"rows": rows, "go": all(r["go"] for r in rows.values()), "cfg": next(iter(v.values()))["cfg"],
                    "worst": max(abs(r.get("miss_in_tol", 0.0)) for r in rows.values())}
    gos = sorted((v["worst"], p) for p, v in tab.items() if v["go"])
    out = {"targets": tg, "direct_table": tab, "chosen": gos[0][1] if gos else None,
           "rival_cfg": {**rival_cell(), **tab[gos[0][1]]["cfg"]} if gos else None}
    (OUT / "confirm2.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    for p, v in tab.items():
        print(p, v["go"], {k: (round(r.get("miss_in_tol", r["mean"]), 2), r["go"]) for k, r in v["rows"].items()})
    print("chosen:", out["chosen"])


def main():
    cmd = sys.argv[1]
    if cmd == "job":
        job(json.loads(sys.argv[2]))
    elif cmd == "checks":
        OUT.mkdir(parents=True, exist_ok=True)
        which = sys.argv[2] if len(sys.argv) > 2 else "all"
        fn = {"t1": check_t1, "t2": check_t2, "t3": check_t3, "t4": check_t4, "items": check_items, "riclpm": check_riclpm, "patt": check_patt}
        f = OUT / "checks.json"
        cur = json.loads(f.read_text()) if f.exists() else {}
        for k in (fn if which == "all" else [which]):
            cur[k] = fn[k]()
            if k == "items":
                cur["test_items"] = cur[k]["test_items"]
            f.write_text(json.dumps(cur, indent=1) + "\n")
            print(k, json.dumps(cur[k])[:400], flush=True)
    elif cmd == "run":
        run_jobs(globals()[f"specs_{sys.argv[2]}"]())
    elif cmd == "report":
        globals()[f"report_{sys.argv[2]}"]()


if __name__ == "__main__":
    main()
