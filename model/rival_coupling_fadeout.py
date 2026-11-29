"""
Fade-out separability: COUPLING (growth coupling, L = k_tilde + M theta) against the refitted rival GC0-AE1 (zero growth
coupling, anchor encoding retained), on the PERSISTENCE of a tutoring gain.
PRE-REGISTRATION (written 10 Nov 2026, before any code or run; approved as a study by David on 10 Nov). This file holds
the docstring only until a cross-family review (PROCESS 48) has passed it. Code is added after the review and reuses
rival_coupling_cc.py by import (install, the switches, advance, tutor, score, the refit phases, power_rule, paired,
run_jobs). Every rule there that is not restated here applies unchanged.

Why this statistic. rival_coupling_cc.py's factorial (out/rival-coupling-cc/factorial.json; spent seeds 10-19, learner
factor unrefitted) showed that the teach-one-measure-a-neighbour statistic does not separate growth coupling from a
common cause: growth coupling moved it by -0.003 SD (paired z -1.19). The unrefitted cells did differ, descriptively, in
how much of the tutored component's own gain remained at day 359 (latent d_BB .385-.401 with growth coupling against
.317-.329 without, N 600). The mechanism behind this: tutoring B raises L of B's coupled neighbours, they grow, and
their growth raises L_B, which slows B's return toward the control arm.

Disclosure. The statistic was chosen after its values were seen, unrefitted, on seeds 10-19, so those seeds never
count here (section 6). While searching for designs I also saw published results in the literature notes: K56's
Chetty 2014 and Bailey 2020 fade-out sizes, and a K55 fragment (Rittle-Johnson & Alibali 1999 proportions). None of
them sets any number below.

Verdict strings (exactly one): SEPARABLE (<statistic>, <n>) | NOT-SEPARABLE-AT-REALISTIC-N | RIVAL-NOT-FITTABLE |
INSTRUMENT FAILED (<what>). When no qualifying design exists (section 4), the verdict is prefixed "DESCRIPTIVE:" and is
never cited as a counted result.


1. The two models
-----------------
COUPLING: world.py's base stack (defaults plus patterns.HARNESS_1101=1, patterns.HARNESS_1101B=1), C_COUPLING .80,
GROWTH_COUP 1, ANCHOR 1.
RIVAL: GC0-AE1, with GROWTH_COUP 0 (World.limit returns k_tilde exactly) and ANCHOR 1. This is the rival rival_coupling_cc's
pre-stated anchor rule named. It is refitted exactly as that file's Amendment 1 sets out:
  - tier-1 constants GEN_B [.0833, .75], GEN_H [.05, .45], K_EPS [.0667, .60], K_LEVEL [0, ln 5], RATE_B [.10, .90],
    RATE_G_SD [0, .60];
  - tier 2 KC_HALF [65, 585], freed only if tier 1 cannot reach a GO;
  - calibration set: F1 P13_summer_loss to its band with the GO margin; F2 P2_achievement, F3 general-factor share,
    F4 pooled mean, F5 pooled SD and F6 pooled two-year gain matched to the coupling base within
    max(SD_b, SE_554);
  - guard rows P5_item_repeat, P5_rich_pt, P7_item_ratio; nothing held out is loaded (WHITELIST);
  - history matching (round 1: maximin 100 + 20 points at N 500, seed 0; round 2: 30 points x seeds 0, 1, 2; ridge
    quadratic emulators gated at R^2 >= .7; cut 3);
  - full-size confirmation on spent seeds 0-4;
  - the not-fittable rule with direct-run checks: direct full-size runs at the 3 best points, the bound-extension rule
    applied once, and every directly run point still missing a fit row.
The refit is run once, through rival_coupling_cc.py's phases fit1, fit2 and confirm, and serves both experiments. Its
rival configuration is recorded in out/rival-coupling-cc/confirm.json before any persistence statistic is computed on a
refitted model.
Known before the run: P13_summer_loss is .18-.19 for coupling and .26-.27 without, unrefitted. KC_HALF (forgetting) is
the rival's most direct route to matching both P13 and persistence. If tier 2 is reached, that is reported beside the
verdict.


2. The statistic: persistence of a tutoring gain
------------------------------------------------
Design, identical in both models and on the same schedules:
  - two arms, control and tutoring on B = maths q4;
  - tutoring is 6 attempts a session on 3 school days in 5, over school days 181-260 (48 sessions; rival_coupling_cc's
    dose);
  - pretest at the start of day 181;
  - immediate post-test at day 261;
  - delayed test T1 at day 359 (98 school days after the post-test, about five months of school);
  - delayed test T2 after the second summer (decay_to on a branch at day 359 + SUMMER_DAYS: no growth runs, only
    forgetting), reported only.
Observed scores: world.test_score on fixed parallel forms, CR format, 10 items on B (rival_coupling_cc's pre-stated
length rule, which gave parallel-form reliability .83; re-checked on B, and lengthened to the smallest of {10, 20, 40, 80}
items with reliability >= .80 if 10 falls short).
Latent scores: theta_B.
For a design sample:
  Delta_t = the tutoring coefficient in an ANCOVA of the score at time t on arm and B's pretest, in raw score units.
  PERSISTENCE P = Delta_T1 / Delta_post, on observed and on latent scores.
The counted form is observed P. Latent P is diagnostic. Also reported: Delta_T1 alone, P at T2, and the share of design
draws whose Delta_post has z < 2. A ratio with a weak denominator is unstable, and this share says how unstable P is at
each n.

How the theta/L readout can distort P (as for d_AA, where it reversed coupling's latent advantage). A response reads
ability(theta) = 1.6 log(theta / .6) and known(theta / L).
  (a) Under coupling, tutoring B raises the neighbours' theta, which raises L_B. That lowers theta_B / L_B, and with it
      known() and B's observed score, while theta_B itself is held up. So the readout can shrink, or reverse, an observed
      persistence advantage that is present in latent theta.
  (b) The log in ability() compresses differences as theta grows, so a level difference between the refitted models
      changes the observed size of Delta_post and Delta_T1, though not obviously their ratio.
  (c) Forgetting acts on the durable level while the readout reads theta / L. A rival with a refitted KC_HALF can
      therefore move observed P without any between-component influence.
Reported, pre-stated: a readout decomposition at T1. The readout-only part is B's observed score from the tutored arm's
theta_B with every other component's theta copied from the control arm (L_B then holds no tutoring-induced rise), minus
the tutored arm's own score.
Pre-stated classes. The readout "reverses" P's model difference when the signs of observed and latent P_C - P_R differ.
It "masks" it when |observed P_C - P_R| < 0.5 |latent P_C - P_R|. Each class is reported by design.


3. Detection floor (the change is planted through the mechanism)
----------------------------------------------------------------
In the fitted rival (GC0-AE1, refitted constants), growth coupling is planted back into the tutored domain only:
  L_j <- L_j + lambda x sum over k in maths, k != j of theta_k, for every maths component j.
This is a within-maths block of M, acting through growth (1 - theta/L), lesson prep and the readout exactly as coupling
does, and producing persistence by the same feedback.
Sizes: lambda in {0, 1, 1.5, 2} x m_w, where m_w is the base's within-maths M entry at C .80 (.0675; the script records
it). The block's spectral radius is then 7 lambda: 0, .47, .71 and .95. The bound is spectral radius < 1, since above it
L has no rest point.
Truth per plant: latent P on all learners, pooled over spent seeds 22-26 at N 1,500.
Reading per plant: observed P at each design size (section 4), over spent seeds 27-31 plus 22-26 (10 worlds; the truth
pools all learners, the readings are design draws).
The floor passes at a design if all of the following hold:
  (i)   latent truth P rises strictly with lambda. If it does not, the plant changed no persistence, and the outcome is
        INSTRUMENT FAILED (plant);
  (ii)  the observed reading is monotone in lambda (either direction; the direction is recorded);
  (iii) the lambda = 2 m_w plant separates from lambda = 0 by section 5's rule at that design's n.
A design whose floor fails cannot support a verdict. If every design fails: INSTRUMENT FAILED (floor).


4. Sample sizes: published intervention designs with a delayed follow-up, ages about 8-11
------------------------------------------------------------------------------------------
Searched: the design lines of every strand under a literature note/ (keywords follow-up, delayed post-test,
delayed test, maintenance, "a year later", together with a grade or age). learning-wiki is not cloned in this
environment, so it could not be searched first (PROCESS 25), and that gap is stated.
NO QUALIFYING DESIGN WAS FOUND. The candidates seen and why each fails:
  - Fuchs et al. 2009 (grade 3; doi 10.1037/a0014701): no follow-up interval in the design lines read.
  - Fuchs et al. 2003 (grade 3; doi 10.1037/0022-0663.95.2.293): none in the lines read.
  - Fuchs et al. 2013 (at-risk fourth graders, n 259; doi 10.1037/a0032446): none in the lines read.
  - Rittle-Johnson & Alibali 1999 (86 grade 4-5 pupils, mean age 10.2; doi 10.1037/0022-0663.91.1.175): none in the
    lines read.
  - J2's argumentation experiments mention a delayed post-test, but the lines read give no age, n or interval.
  - Bailey et al. 2017 and 2020 (K56) are reviews, not designs.
No design, n or interval is taken from memory.
The verdict is therefore DESCRIPTIVE. It is computed at stand-in sizes, which are the counted S1 designs of
rival_coupling_cc given a hypothetical delayed test at T1 (about five school months):
  D1: 45 per arm, individually randomised, drawn from the bottom third on the maths pretest (Fuchs 2009's size,
      grade 3), in worlds of N 405.
  D2: 24 classes, 12 per arm, 16 pupils sampled per class (about Fuchs 2003's 375, grade 3), randomised by class, in
      worlds of N 600.
  D3: 750 per arm (all learners of a N 1,500 world), individually randomised. This shows whether separation exists at
      any size the simulator can draw. It is not a realistic design.
If the review, or David, supplies a qualifying design before any run (full reference with DOI; design, age band,
follow-up interval and n only, never results), it replaces D1/D2 by amendment. That amendment changes what a pass
means, so it gets its own review (PROCESS 46). The verdict then becomes counted, with T1 moved to that design's
interval.


5. Ranges, coincidence bound, replicates, separation criterion
-------------------------------------------------------------
Coincidence bound. The models coincide as growth coupling goes to 0, and the planted floor as lambda goes to 0.
  - Coupling is evaluated only at C_COUPLING >= .40 (spectral radius at least half the base's). The verdict is taken at
    .80. Unrefitted robustness points are .40 and .95.
  - The rival has GROWTH_COUP 0 exactly. Nothing between the two is evaluated.
  - The floor's lambda is bounded above at spectral radius .95 (section 3).
Replicates and seeds (all spent; work queue section 2):
  - refit: as rival_coupling_cc Amendment 1 (round 1 on seed 0; round 2 on seeds 0-2; confirmation on 0-4);
  - floor: 22-31;
  - separation: 41-61 (21 independent worlds per model per design size, paired by seed across models);
  - robustness: 5-8;
  - seeds 10-19 are reported apart, as the discovery seeds, and never enter the criterion.
Separation criterion. Each design draw is one independent world at the design's actual size, so no SE is
extrapolated. This is rival_coupling_cc's replaced rule, with no subtraction of simulation uncertainty:
  The cell separates if |mu_C - mu_R| >= z(1 - .05 / (2m)) x SD_R + z(.80) x SD_C, with m = 2 cells (D1, D2), i.e.
  2.241 SD_R + 0.842 SD_C. Here mu and SD are the mean and SD of observed P over that model's worlds; SD is one study's
  SE.
  Simulation precision is a separate requirement: the paired between-world SE of mu_C - mu_R must be <= 0.25 x
  max(SD_C, SD_R). Otherwise the cell is UNDETERMINED (simulation precision) and lies outside the verdict.
  Ratio robustness: if more than 10% of either model's draws at a design have Delta_post z < 2, the cell is reported
  "P unstable at n". The rule is still applied, and the empirical overlap of the two models' P distributions is shown
  beside it.
Verdict:
  RIVAL-NOT-FITTABLE           the refit's not-fittable rule fires (checked first).
  INSTRUMENT FAILED (<what>)   the plant fails (3.i), or every design fails its floor.
  SEPARABLE (P, <n>)           observed P separates at D1 or D2 (the smaller n is named), and that design's floor
                               passed.
  NOT-SEPARABLE-AT-REALISTIC-N the rival is fitted, at least one of D1/D2 passed its floor, and neither separates.
  Every string is prefixed "DESCRIPTIVE:" while section 4 has no qualifying design. D3, latent P, Delta_T1, T2, the
  readout classes and the robustness points are reported beside the verdict and never change it.
Direction (written now): latent P_C - P_R > 0, the feedback described above. No sign is predicted for observed P; see
(a)-(c) in section 2.
Priors (written now): DESCRIPTIVE SEPARABLE at D2 or D1 .20; NOT-SEPARABLE .45; RIVAL-NOT-FITTABLE .20; INSTRUMENT
FAILED .15. Separation at D3 alone, latent: .55.


6. Budget (local CPU, at most 3 cores at nice 19, OMP_NUM_THREADS=1, about 10 h wall at most)
----------------------------------------------------------------------------------------------
Unit costs measured in rival_coupling_cc on this machine, which other studies' jobs share: a trial world about 1 min at
N 405-600 and about 2.5 min at N 1,500; patterns.py about 2.5 min at N 500; a full-size fit run about 6 min.
  refit, shared (fit1 120 x 3, fit2 90 x 3, confirm 20 x 6) ......................... about 750 core-min
  B reliability check and switch re-checks ........................................... about 10
  floor: 4 plants x 10 worlds x (D1, D2) x 1 min, plus truth 4 x 5 x 2.5 ............. about 130
  separation: 2 models x 21 worlds x (1 + 1 + 2.5) min ................................ about 190
  robustness: 2 C values x 4 worlds x 2 sizes x 1 min ................................. about 16
  total about 1,100 core-min, about 6.1 h on 3 free cores. At the observed sharing slowdown (about 1.4x) it is about
  8.5 h.
Cuts, in this order, if the projection passes 10 h: robustness, T2, D3 to 10 worlds, floor worlds to 5. The 21
separation worlds at D1 and D2 are never cut; precision then decides UNDETERMINED. If the refit alone passes 6 h, the
run stops and reports before the floor.
Jobs are resume-safe (out/rival-coupling-fadeout/runs/, skipped when done) and run as tracked background tasks. Only
aggregates are committed: out/rival-coupling-fadeout/{floor,separation,RESULT}.json and a README section. At the end:
a entry, scorecard --markdown then --check, and the discovery ledger (PROCESS 32). No corpus is read,
nothing unpublished is read, no pinned file is edited, and no construct is coded by a model.
"""

AMENDMENT_1 = """
AMENDMENT 1 (10 Nov 2026, before any run). This takes the five fixes of reviews/2026-11-10-adversary-rival-coupling-fadeout.md
(openai/gpt-6-sol), as the coordinator listed them. Fixes taken from a review need no further review (PROCESS 46
addendum). Two numbers that fix 1 needs to be operational are marked "operational". Wherever this amendment conflicts
with the docstring above, the amendment wins.

F1. A stable immediate gain is a prerequisite, in BOTH models, at each design (D1, D2; D3 reported the same way).
    - Minimum (operational): the mean over worlds of the standardised observed Delta_post (Delta_post / the control
      arm's post-test SD) is >= .20 in each model.
    - Precision (operational): the between-world SE of mean Delta_post is <= .10 x mean Delta_post in each model.
    - Weak denominator: if more than 10% of either model's draws have Delta_post z < 2, the cell is UNDETERMINED (weak
      denominator). It is no longer only flagged.
    A cell where either model fails the minimum or the precision requirement is UNDETERMINED (no stable immediate
    gain). The same prerequisite applies to the floor's readings.
F2. P alone does not decide. The delayed gain Delta_T1 (raw units; its standardised form reported too) is analysed
    beside P with the same criterion (section 5's power rule, the precision requirement and paired seeds). A cell
    SEPARATES only if the criterion holds for Delta_T1 AND for P. Each is reported separately.
F3. The floor's observed check is directional. Observed P must move in the same direction as latent truth P as lambda
    rises, i.e. strictly rising, since 3(i) requires latent truth P to rise. "Monotone in either direction" no longer
    passes. The same holds for Delta_T1.
F4. The neighbour is measured too. The untaught neighbour A = maths q2 (ANCOVA on its own pretest, raw and standardised)
    is reported at the post-test and at T1, latent and observed, under each model and each floor plant. This is
    coupling's own signature, descriptive, beside the verdict.
F5. Limitations, stated:
    - The statistic was chosen after its unrefitted values were seen on seeds 10-19. The fresh seeds 41-61 protect the
      comparison, not the choice.
    - A RIVAL-NOT-FITTABLE verdict means the bounded search (box, emulators and direct-run checks) failed. It does not
      mean that no rival exists.
    - The verdict stays DESCRIPTIVE, because no age-matched follow-up design exists in the repo's records.
Updated prior (before any run):
    DESCRIPTIVE SEPARABLE at D1 or D2 .10;
    NOT-SEPARABLE .35;
    UNDETERMINED at both D1 and D2 (no stable gain, or weak denominator) .15;
    RIVAL-NOT-FITTABLE .20;
    INSTRUMENT FAILED .20.
The conjunctive Delta_T1-and-P rule and the directional floor make separation harder to show.
"""


AMENDMENT_2 = """
AMENDMENT 2 (10 Nov 2026; drafted while the shared refit's round 1 ran; before the floor and before any separation run;
for cross-family review before any separation run). Source of designs: reviews/2026-11-10-followup-designs.yaml
(literature-search agent; verdict QUALIFYING-DESIGNS-FOUND; design fields only). Only that file was read, not the
studies it lists. It overrides section 4 and the D1/D2 cells of sections 2, 3 and 5. Everything not named here stands.

Disclosure. The selection rule below was written after the file's list of ten QUALIFIES designs had been read (the
coordinator's instruction delivered the file and the rule together), so it is not blind to which designs exist. It is
blind to every result: the file carries none, and no study it lists was opened.

S1. Selection rule (written before ranking; required criteria first, then the ranking keys, and nothing else):
    Required:
      R1 mathematics content. The simulator's tutored component is maths, and its maths and verbal domains are not a
         model of reading programmes.
      R2 individual randomisation. Blocked or matched within class is allowed. School or class assignment is not,
         because the simulator's worlds hold classes and no schools, and a class-cluster design at these n is
         rival_coupling_cc's C2 shape.
      R3 the immediate test inside ages 8-11 (US grades 3-5 or equivalent).
      R4 the follow-up n per arm stated in the file.
    Ranking keys, in order:
      K1 an untaught or transfer skill measured at both the immediate and the delayed test (yes first);
      K2 the follow-up n of the smaller compared arm (larger first);
      K3 file order.
    The two top-ranked designs become the counted cells.
    Ranking of the ten QUALIFIES entries:
      - fuchs2023-supersolvers-interleaved: R1-R4 yes; K1 yes (transfer measures at both times, "not strictly
        untaught"); K2 21.
      - powell2022-pirate-math-followup: R1-R4 yes; K1 yes (equal sign and open equations, untaught in the PM-alone
        arm); K2 67.
      - okordi2022-edia-maths: R1-R3 yes; R4 unclear (analytic pairs, not follow-up n per arm); K1 no.
      - pilli2013-frizbi: R2 no (intact classes).
      - kim2024-more-time-to-transfer: R1 no (literacy intervention) and R2 no (school RCT).
      - torgesen2007, jamesburdumy2010, wolff2011-2016, bouwer2018, vankeer2004: R1 no (reading or writing); several
        also fail R2.
    Ranked: 1 Powell 2022 (K1 yes, K2 67), 2 Fuchs 2023 (K1 yes, K2 21). Chosen: E1 = Powell 2022 and E2 = Fuchs 2023.

S2. The chosen designs, mapped to the simulator. Where the simulator cannot match a design, that is stated.
    The tutoring moves into year 1 so that a one-year follow-up fits inside the simulator's two school years (days
    0-179, a summer, days 180-359). The discovery seeds' schedule (days 181-260) is therefore not the counted schedule.
    E1, Powell et al. 2022 (doi 10.1080/19345747.2021.1961332; original trial doi 10.1037/edu0000513). Grade 3 with
      mathematics difficulty (<= 25th percentile); grade 4 at follow-up.
      Compared arms: Pirate Math alone (n 67 at follow-up) vs business-as-usual (n 90 at follow-up). The equal sign
      is untaught in PM-alone, so this is the pair with an untaught neighbour. The PMEQ arm is not simulated.
      Sample: per world, the bottom quarter on the day-45 maths pretest; 67 + 90 drawn at random within it,
      assigned within class (blocked by class, as the design blocks by teacher). World N 640, so the bottom quarter is
      160.
      Tutoring: B = maths q1 (introduced day 45). 6 attempts a session on 3 school days in 5, over school days 46-125
        (80 days, 48 sessions; the design has 45-51 sessions over 16 weeks).
      Post-test at day 130 (the design tests 4-6 days after the last session).
      Delayed test T1 at day 260: 50 school days, the summer, then 80 school days, about 9 calendar months. This is
        the midpoint of the design's 6-12 months. Day 200 (about 6 months) and day 310 (about 12 months) are reported.
      Neighbour: A = maths q0. It was taught before the tutoring and shares HYPER (0,1) with B, so composite items
        give both models a shared-element route, as equal-sign work shares content with word problems. Mismatch: the
        simulator's "equal sign" is a component taught in class, not a distinct untaught concept.
      Two cohorts in the design; one cohort per world here.
    E2, Fuchs et al. 2023 (doi 10.1177/00144029221135565). Grades 4-5, intensive intervention needs in fractions.
      Compared: the two Super Solvers arms pooled (22 + 22 at follow-up) vs control (21). The simulator has no
      blocked/interleaved distinction, so the arms' own contrast is not simulated.
      Sample: per world, the bottom quarter on the day-45 maths pretest (judgement: the design fields give no cutoff),
      44 + 21 drawn at random. World N 405, so the bottom quarter is 101.
      Tutoring: B = maths q1, school days 46-110 (65 days, 39 sessions = 13 weeks x 3).
      Post-test at day 111.
      Delayed test T1 at day 291, one calendar year after the end (the same point of the next school year).
      Neighbour: A = maths q2 (shares HYPER (1,2,3) with B; introduced day 90 during tutoring, so "not strictly
        untaught", as the design's transfer measures are).
      Mismatch: the design's follow-up n is truncated by school closures. The simulator draws the follow-up n at
      random and models no closures.
    Both designs: P and Delta use the follow-up sample at both times (the real analysis's sample). Tests are 20 items
    on B and on A (the B reliability rule gave 20). Pretests at the start of day 46.
    D3 (750 per arm, all learners, N 1,500) is kept, on the E1 schedule, DESCRIPTIVE.

S3. Counted statistics, per design E1 and E2:
      (a) persistence, i.e. observed P and observed Delta_T1, conjunctive (Amendment 1 F2);
      (b) the neighbour's observed Delta at the post-test;
      (c) the neighbour's observed Delta at T1.
    These are 3 counted tests x 2 designs, m = 6, so the rule becomes
    |mu_C - mu_R| >= z(1 - .05 / 12) SD_R + z(.80) SD_C = 2.638 SD_R + 0.842 SD_C.
    Every counted test needs:
      - Amendment 1 F1's stable immediate gain on B, in both models at that design;
      - the weak-denominator rule (for (a));
      - the simulation precision requirement (paired SE of the difference <= .25 x max SD) on its own statistic.
    A test that fails any of these is UNDETERMINED.
    Latent versions and the 6- and 12-month readings (E1) are diagnostic.

S4. Verdict. Cells built on E1 and E2 carry NO "DESCRIPTIVE" prefix; D3 keeps it.
      SEPARABLE (<statistic>, <design>, <n>)  at least one counted test separates. The smaller design that
                                              separates is named; ties go to the larger ratio.
      NOT-SEPARABLE-AT-REALISTIC-N            the rival is fitted, at least one counted test was determinable, and
                                              none separates.
      RIVAL-NOT-FITTABLE and INSTRUMENT FAILED  as before.
    Amendment 1 F5's limitations stand, except "the verdict stays DESCRIPTIVE", which now applies to D3 only.

S5. Floor at the new sizes. The pre-registered floor (section 3; Amendment 1 F3) is still run as registered, at the
    stand-in D1/D2 sizes, and reported. After this amendment's review it is re-run at E1 and E2 (sizes, schedules,
    neighbours; same plants lambda in {0, 1, 1.5, 2} x m_w; seeds 22-31; truth at N 1,500 on seeds 22-26, E1
    schedule). The E1/E2 floors decide which cells may support the verdict.
    About 80 trials, about 30 min wall on 3 cores. The separation is 2 models x 21 worlds x (E1, E2, D3), about
    1.3 h. Both fit the remaining budget.

S6. Seeds unchanged: refit 0-4, floor 22-31, separation 41-61, robustness 5-8, discovery 10-19 never counted.
    Updated prior (before any separation run):
      SEPARABLE .15 (E1's larger n helps; the neighbour tests add chances);
      NOT-SEPARABLE .40;
      UNDETERMINED at every counted test .10;
      RIVAL-NOT-FITTABLE .20;
      INSTRUMENT FAILED .15.
"""


AMENDMENT_3 = """
AMENDMENT 3 (10 Nov 2026; before any counted separation run). This takes the fixes of
reviews/2026-11-10-adversary-rival-coupling-fadeout-amendment-2.md (openai/gpt-6-sol; committed), as the
coordinator listed them (1)-(5). Fixes taken from a review need no further review. Wherever this amendment conflicts with
Amendment 2, it wins.

Disclosure (source contamination). E2's table was built from the open full text of Fuchs et al. 2023 (ERIC ED623746,
the accepted manuscript), read in the Method section only: Participants, Screening and Outcome Measures, the
intervention description and Procedure. A text search for "follow-up" across the file also printed lines of the
ABSTRACT that carry follow-up effect sizes. The Participants section also carries an attrition test by condition. Both
were seen by this agent. No number from either enters the model, the simulator mapping, the criterion or the verdict,
and none is recorded here. The reviewer should weigh this.

(1) Source-to-simulator tables. No counted E1/E2 separation runs until each design's table exists and is built from
    the source.
  E2, Fuchs, Malone, Preacher, Cho, Fuchs & Changas (2023), Exceptional Children 89(3), 332-352, doi
  10.1177/00144029221135565. Table from ED623746, pp. 11-13 (Participants), 13-15 (Outcome Measures), 15-19
  (intervention) and the Procedure. Each row gives the source, then the simulator mapping.
    - Eligibility.
      Source: grades 4-5; at or below the 20th percentile on WRAT-4 math at the start of the school year. From a
        random pool of 207 meeting this, students scoring below the 9th percentile on both WASI subtests were excluded
        (33), plus 10 for teacher reasons, moves or assent.
      Simulator: per world, the bottom 20% on the day-0 maths test, excluding learners whose capacity b is below the
        world's 9th percentile. Mismatches: b is working memory and speed, not WASI IQ; the simulator has no grade.
    - Assignment and blocking.
      Source: 158 randomised individually to three arms, SSINT_I 51, SSINT_B 54 and control 53; no blocking reported
        in the parts read. Control is standard school practice, with classroom fraction instruction and supplemental
        intervention for some students.
      Simulator: 158 drawn at random from the eligible pool and assigned individually, 51 / 54 / 53. The two SSINT
        arms receive the same tutoring, since the simulator has no blocked/interleaved distinction. The control gets
        the base curriculum, with no supplemental intervention. World N 1,035, so the bottom 20% is 207, the
        source's pool size, before the b exclusion. If fewer than 158 remain, all who remain are randomised in the
        same proportions, and the shortfall is reported.
    - Intervention.
      Source: Super Solvers, delivered in pairs, 3 x 40-min sessions a week for 13 weeks, late October to mid
        February. Activities: Brain Boost (mindset), Multi-Minute (multiplication facts), Fraction Action (comparing,
        ordering, placing fractions on 0-1 and 0-2 number lines, equivalencies) and Calculations Quest (four
        operations).
      Simulator: B = maths q1, 6 attempts a session on 3 school days in 5, school days 46-110 (39 sessions; Amendment
        2). Mismatches: one generic component stands for a multi-activity programme; the mindset and multiplication
        parts are not modelled; tutoring in pairs is not modelled; the start is shifted from about day 40 to day 46 so
        that B has had its lesson.
    - Immediate test.
      Source: February-March, after the intervention ends (posttest sample 142: 44 / 48 / 50).
      Simulator: day 111.
    - Delayed test and follow-up population.
      Source: follow-up began one year after the intervention ended (late February 2020). The 121 not moved
        (37 / 41 / 43) were followed until the district closed on 12 March 2020, by which point 65 had been tested
        (22 / 22 / 21). The 18 tested in spring 2021 were excluded from follow-up analysis. The source treats the
        loss as an act of nature (WWC standard).
      Simulator: day 291, one calendar year after the end; 22 / 22 / 21 drawn at random from the arms; the analysis
        compares the SSINT arms pooled (44) with control (21). Both P and Delta use this follow-up sample at both
        times. Mismatches: the source's follow-up subsample depends on testing order before a closure, the
        simulator's is random; grades 5-6 at follow-up are not modelled.
    - Immediate and delayed measures.
      Source: five outcome measures, Ordering Fractions (12 items), Equivalencies (12), Fraction Number Line
        (Siegler et al. 2011; computer), Fraction Calculations (12, timed) and NAEP-revised general fraction
        knowledge (17). Number Line and General Fraction Knowledge are described as "a transfer task across
        conditions", but Fraction Action teaches placing fractions on 0-1 and 0-2 number lines, so Number Line is
        partly taught in SSINT. Equivalencies has greater emphasis in control. Which measures were given at
        follow-up is not stated in the Method or Procedure read; this table takes all five (flagged).
      Simulator: B's test (20 items) stands for the proximal measures; the neighbour stands for the transfer
        measures (see (2)).
  E1, Powell et al. 2022 (doi 10.1080/19345747.2021.1961332). There is no open copy, and David has been asked for it.
    E1 stays UNCOUNTED (no table) until the article arrives and its table is built from it by amendment. E1 runs only
    as a secondary, descriptive cell.

(2) Neighbour endpoints are non-counted.
    - E1: the simulator analogue q0 was taught before the tutoring, while the source's equal-sign endpoint was
      untaught in the PM-alone arm.
    - E2: the analogue q2 is taught during the tutoring. The source's transfer measures are themselves partly taught
      (Number Line in Fraction Action), so they are not clean untaught endpoints either.
    Every neighbour contrast is therefore NON-COUNTED (secondary, descriptive), and the verdict rests on B persistence
    alone. Also reported, descriptive: an analogue untaught at both tests, maths q7 (introduced day 315, after T1 in
    both designs; it shares HYPER (5,6,7), not an edge with B).

(3) R2 is a simulator limitation. Amendment 2's R2 (individual randomisation required) is not a scientific criterion.
    The simulator's worlds hold classes and no schools, and a class- or school-cluster design is not built here. R2
    excludes, of the ten QUALIFIES designs: Kim 2024 (school RCT), James-Burdumy 2010 (school), Bouwer 2018
    (school/region switching replication), Van Keer 2004 and Pilli 2013 (quasi-experimental, class level). It also
    leaves untested every classroom-level spillover route, for example a teacher using an intervention's methods with
    untreated pupils, or peer spread inside a class.

(4) Pairwise rig. At each design's size (E2 counted, E1 secondary), the coupling model and the refitted rival each
    generate the same 21 worlds (spent seeds 41-61, paired). The joint observed distribution of the 3-vector (observed
    P of B, the neighbour's observed Delta at post, the neighbour's observed Delta at T1) is compared between the
    models by:
      - the energy distance, with a sign-flip permutation test of the model labels within seed pairs (the unit
        assigned is the world; 10,000 flips; p < .05);
      - Hotelling's T^2 on the paired differences.
    Both are reported beside the verdict. They do not change it, but a primary SEPARATES with a joint p >= .05 (or the
    reverse) is flagged as an inconsistency.

(5) One pre-stated primary test. This replaces Amendment 2 S3/S4's "any one of six".
    PRIMARY: E2, B persistence. It separates when observed P AND observed Delta_T1 BOTH meet the criterion
      |mu_C - mu_R| >= z(.975) SD_R + z(.80) SD_C = 1.960 SD_R + 0.842 SD_C (one test, so m = 1), with:
        - Amendment 1 F1's stable-immediate-gain, precision and weak-denominator prerequisites in both models;
        - the simulation precision rule;
        - E2's floor passed (Amendment 2 S5, at E2's sizes and schedule).
    SECONDARY (reported, never decisive): E2's neighbour contrasts, E1's persistence and neighbours, the q7 analogue,
      the pairwise rig, D3, latent versions, and the 6- and 12-month readings.
    Verdict (no DESCRIPTIVE prefix for the primary; Amendment 2 S4):
      SEPARABLE (B persistence, Fuchs 2023 design, 44 vs 21 at follow-up)
      NOT-SEPARABLE-AT-REALISTIC-N
      RIVAL-NOT-FITTABLE
      INSTRUMENT FAILED
      UNDETERMINED (<prerequisite>)   when the primary fails a prerequisite.
    E2's simulator world becomes N 1,035 with the eligibility above. The E2 floor (Amendment 2 S5) uses this mapping.
    Updated prior (before any counted run):
      SEPARABLE .10 (21 control pupils at follow-up is small);
      NOT-SEPARABLE .40;
      UNDETERMINED .15;
      RIVAL-NOT-FITTABLE .20;
      INSTRUMENT FAILED .15.
"""


AMENDMENT_4 = """
AMENDMENT 4 (10 Nov 2026; before any counted run). This takes the fixes of
reviews/2026-11-10-adversary-rival-coupling-fadeout-amendment-3.md (openai/gpt-6-sol), (1)-(4) as the
coordinator listed them. Fixes taken from a review need no further review. Wherever this amendment conflicts with
Amendment 3, it wins. Before the counted run, a separate agent with no part in the work verifies and freezes the
mapping, the rule and the code (the coordinator's condition, because this agent saw the source's follow-up effect
sizes). The counted run waits for that confirmation.

(1) One primary statistic: Delta_T1, the observed delayed contrast of B (the SSINT pooled minus control ANCOVA
    coefficient at T1, on the follow-up sample, adjusted for B's pretest, in raw score units).
    Reason. P = Delta_T1 / Delta_post reuses the same B contrasts, so a conjunction of P and Delta_T1 is not two
    confirmations. P's denominator is unstable at 44 vs 21. Delta_T1 is the quantity the design's follow-up measures
    directly.
    P (and Delta_post) are SECONDARY. Both are reported, with the joint pass probability under each model: the share
    of that model's simulated corpora in which BOTH Delta_T1 and P fall outside the rival's central 95% prediction
    interval in coupling's direction.
    Amendment 3 (5)'s rule now applies to Delta_T1 alone: |mu_C - mu_R| >= 1.960 SD_R + 0.842 SD_C, with the same
    prerequisites (stable immediate gain on B in both models, precision, simulation precision, E2's floor).

(2) The pairwise rig is decisive, not advisory. This replaces Amendment 3 (4) for the verdict; the 3-vector test stays
    as a secondary report.
    Rig: the coupling model and the refitted rival each generate 21 simulated E2 corpora at the mapped E2 size
    (Amendment 3's table: N 1,035 worlds, eligibility, 51 / 54 / 53 assigned, 22 / 22 / 21 followed up, SSINT pooled
    44 vs control 21; spent seeds 41-61, one corpus per world).
    The rival is the tier-2 refit, in which B retention is free: KC_HALF is in the fitted box. KC_HALF is the
    retention route for B in world.py. It sets every component's forgetting half-life before lesson-anchoring
    adjusts it, B's included. It is not B-specific: no B-only retention constant exists, and adding one would go
    beyond this fix. If tier 2 does not produce a GO rival, the verdict is RIVAL-NOT-FITTABLE (Amendment 1 A6), and
    the rig is not run.
    Reported for Delta_T1, and likewise for Delta_post:
      - both predicted distributions (mean, SD, 5/25/50/75/95% quantiles);
      - the error rates over the repeated corpora, for a single study testing "the rival's prediction" two-sided at
        .05 against the rival's distribution (rejecting when its estimate lies outside mu_R +/- 1.960 SD_R):
          type I = the share of rival corpora rejected;
          power  = the share of coupling corpora rejected in coupling's direction;
        each with a Wilson 95% interval.
    Decisive clause. If the rival matches B at the post-test AND at T1, the verdict is NOT-SEPARABLE-AT-REALISTIC-N
    (B persistence non-identifying), whatever the threshold rule says. "Matches" means that neither Delta_post nor
    Delta_T1 meets the rule |mu_C - mu_R| >= 1.960 SD_R + 0.842 SD_C. Otherwise the verdict follows (1).

(3) Eligibility shortfall invalidates. If, in any E2 world, fewer than 158 learners remain after the b exclusion,
    that corpus is invalid. If any of the 21 corpora of either model is invalid, the counted cell is INVALID
    (eligibility shortfall) and the verdict reads UNDETERMINED (eligibility shortfall). The cell is never quietly
    resized. Amendment 3's fallback sentence is withdrawn.

(4) "Not shown", never equivalence. A p-value above .05 at 21 worlds, from the pairwise rig's secondary tests or any
    other test here, is reported as "difference not shown at 21 worlds", never as equivalence. The decisive clause in
    (2) is a pre-stated decision rule about single-study power, not a claim that the models are equivalent.

Updated prior (before any counted run):
    SEPARABLE .08;
    NOT-SEPARABLE (including non-identifying) .45;
    UNDETERMINED or INVALID .12;
    RIVAL-NOT-FITTABLE .25 (tier 1 found no GO);
    INSTRUMENT FAILED .10.
"""


AMENDMENT_5 = """
AMENDMENT 5 (10 Nov 2026; before any counted run; for review). E1's source-to-simulator table, built from the source as
Amendment 3 (1) requires, on Amendment 3's E2 table as template. Wherever this amendment conflicts with Amendment 2's
S2 block E1, it wins. It does not change Amendment 4's primary (E2, Delta_T1) or its rule; E1's counted status is set
out at the end and needs review before it takes effect (it changes what a pass means; PROCESS 46).

Disclosure (what was read and seen). Source: Powell, Berry, Fall, Roberts, Barnes, Fuchs, Martinez-Lincoln, Forsyth,
Vinsonhaler, Benz, Zaparolli & Lin (2022), "Does word-problem performance maintain? Follow-up one year after
implementation of a word-problem intervention", Journal of Research on Educational Effectiveness 15(1), 52-77, doi
10.1080/19345747.2021.1961332; the ERIC author manuscript ED628154 (47 pages), read as page images, never
text-searched. Pages read: 1 (title page and author note); 9 (a probe page while locating the Method; it is the
literature review); 13-22 (the end of the Introduction on p. 13, then the whole Method: overview, Context and Setting,
Participants, Word-Problem Intervention, Business-as-Usual Comparison, Examiners/Interventionists, Measures, Scoring,
Procedure, Research Design and Nesting), stopping at the "Results" heading at the foot of p. 22. Not opened: the
abstract (p. 2), pp. 3-8 and 10-12, Results, Discussion, and every table, Table 2 (demographics) included.
Seen anyway:
  - p. 9: other studies' effect sizes and persistence rates from the literature review (Dyson et al. 2013 and 2020,
    Barbieri et al. 2020, and a summary that 11 of 13 significant posttest effects faded at same-year follow-up, with
    persistence 61%-74% among those still significant). None is this study's result.
  - p. 13: the Introduction states that the original trial found a PMEQ word-problem advantage in a sequential
    mediation analysis, and the study hypothesised that PMEQ keeps an advantage over PM-alone at grade 4. This is an
    original-trial result (PMEQ vs PM-alone, grade 3), not a follow-up result for the E1 contrast.
  - pp. 15-16: the attrition rates by condition at follow-up (PMEQ 31%, PM-alone 20%, BaU 22% missing; overall 25%;
    differential attrition 1.5% PM-alone vs BaU and 9.7% PMEQ vs BaU, judged a tolerable threat under the WWC's
    optimistic boundary). This is an attrition outcome. It is used below only to derive the per-arm randomised n.
  - No effect size, group difference or test outcome for the follow-up (or the posttest) of this study was seen.
No number from the items above sets the model, the criterion or the verdict, except the attrition shares' use for
randomised n, stated where it is used.

Table. Each row gives the source (page), then the simulator mapping, then the deviation from Amendment 2's E1 and
any mismatch. The simulator's school year is 180 school days (two years, days 0-359; component q of a domain is
introduced on day 45 q). The source gives calendar months; this table maps them to school days taking the school
year to start in late August (the start date is not stated in the source).

  - Eligibility and screening.
    Source (pp. 14, 18-19, 21): two cohorts of grade 3 (2016-17: 37 teachers, 13 schools, 52 maths classes, 916
      screened; 2017-18: 44 teachers, 13 schools, 51 classes, 818 screened; 1,734 screened in all). Whole-class
      screening in the first week of September, one 55-min session, on Single-Digit Word Problems (Jordan & Hanich
      2000; 14 one-step problems, sums or minuends <= 9, Total, Difference and Change schemas), used only for
      screening and never given again. Eligible: at or below the 25th percentile (the reference, sample or norm, is
      not stated). After the pretest battery, 304 students with MD were identified (17.5% of those screened). No
      other exclusion is stated in the Method.
    Simulator: one world of N 1,734 (both cohorts' screened total, as one cohort; see the cohort row). Screen: the
      304 lowest on a maths screening test at the start of day 46 (CR, a fixed form distinct from every form used
      for B's pretest, post-test or T1, so screening error is not the pretest's error); ties at the cut broken at
      random. The pool is therefore exactly 304, the source's identified n.
    Deviation from Amendment 2: N 640 and "the bottom quarter (160)" become N 1,734 and the lowest 304 (17.5%), the
      source's realised share and pool size. Amendment 2's draw of 157 from 160 left almost no room for a random
      draw; this does not.
    Mismatch: the source screens on the trained domain (word problems) about five weeks before the intervention;
      the simulator's B (maths q1) does not exist before its lesson on day 45, so the screen is taken on day 46,
      on q0-q1, the same morning as the pretest. The source's 25th-percentile cut and its 17.5% yield cannot both
      be matched; the yield is matched.
    Eligibility shortfall (Amendment 4 (3)), applied: a corpus whose eligible pool is below 304 is invalid, and any
      invalid corpus of either model makes the E1 cell INVALID (eligibility shortfall). With a rank cut on N 1,734
      and no exclusion the rule cannot fire by construction; it is carried over so that any later exclusion added
      to the mapping is governed by it.

  - Assignment and blocking.
    Source (pp. 14-15, 22): the 304 randomised at the student level to three conditions, blocked by classroom
      teacher: Pirate Math Equation Quest (PMEQ), Pirate Math without Equation Quest (PM-alone) and business-as-usual
      (BaU). Conditions were fixed at the start of grade 3. Per-arm randomised n is not printed in the Method pages
      read. Derived (not printed): 105 / 84 / 115 (PMEQ / PM-alone / BaU) is the only split of 304 that, with
      Amendment 2's follow-up n (72 / 67 / 90; 229 in all, as printed on p. 15), reproduces every printed attrition
      share (31.4%, 20.2%, 21.7%; differentials 1.5 and 9.7 points; overall 24.7%).
    Simulator: the 304 assigned individually, blocked by class, 105 / 84 / 115 within each class as near as the
      class's eligible count allows (remainders allocated at random in those proportions). The PMEQ learners receive
      the PM-alone tutoring (the simulator has no Equation Quest) and enter no contrast; they are kept so that every
      class holds the source's share of tutored pupils (189 of 304) for any classroom-level route the model has.
      The E1 contrast is PM-alone vs BaU.
    Deviation from Amendment 2: the arms were drawn at their follow-up sizes (67 + 90) with no PMEQ arm; now the
      randomised sizes are drawn (84 + 115, plus 105 PMEQ) and the follow-up is drawn from them (next row).
    Mismatch: the derived randomised n rests on Amendment 2's follow-up n, which came from a design summary, not
      from the pages read (the Method prints the 229 total, not the split); Table 2 was not opened to confirm it.

  - Per-arm n at each test, and the follow-up population.
    Source (pp. 13, 15-16, 21-22): pretest and posttest of all students with MD in grade 3; follow-up targeted the
      students who completed posttesting. 196 were found and tested in their original schools, 32 who had moved to
      25 other schools, and 1 home-schooled: 229 tested at follow-up. Not tested: could not locate 27, moved out of
      Texas 15, principal refused 15, moved out of district 10, moved out of country 2, no principal response 2,
      consent revoked 2, home-schooled and unreachable 1, moved after the first follow-up session 1 (75 in all).
      Per-arm posttest n is not stated in the pages read. Follow-up per arm (Amendment 2; consistent with the
      printed total and shares): PMEQ 72, PM-alone 67, BaU 90.
    Simulator: randomised 105 / 84 / 115; every learner is post-tested (the simulator has no posttest attrition);
      the follow-up sample is 67 of the 84 PM-alone and 90 of the 115 BaU, drawn at random within arm; PMEQ's 72 are
      not needed. P, Delta_post and Delta_T1 use the follow-up sample at both times (Amendment 2, unchanged).
    Deviation from Amendment 2: none in the follow-up n; the follow-up is now a subsample of a larger randomised
      arm, as in the source, rather than the whole arm.
    Mismatch: the source's loss is by moves, school refusals and location, which may relate to achievement; the
      simulator's is random. Posttest attrition, if any, is not modelled. The analysis sample of the source's
      follow-up analysis is not stated in the Method.

  - Test timings.
    Source (pp. 13, 18, 21-22): screening the first week of September; individual pretesting over four weeks (last
      two weeks of September, first two of October); intervention from the third week of October, 4-6 days after
      pretesting, 3 times a week for 16 weeks, to the third week of March; posttest 4-6 days after the last session,
      in five 45-min small-group sessions (four students or fewer), over three weeks (last week of March to second
      week of April). Summer. No further intervention to anyone after the grade 3 posttest. Follow-up in grade 4, in
      two 45-min individual sessions, early October to late March, over a 6-month span; testing was scheduled by
      school, so that all students in one school, of every condition, were tested in the same time frame. Examiners
      were blind to condition at every test.
    Simulator: pretest at the start of day 46 (unchanged); tutoring days 46-125; post-test day 130 (5 school days
      after the last session; within the source's 4-6). T1: each class (the simulator's stand-in for a school, as it
      holds no schools) gets one follow-up day drawn uniformly from school days 205-314 (year 2, early October to
      late March), the same for every learner and arm in that class; Delta_T1 is the ANCOVA coefficient on the
      scores so taken. Post-test to T1 is then 75-184 school days plus the summer, about 6-12 calendar months.
      Reported beside it: Amendment 2's fixed T1 at day 260 (the window's midpoint), and days 200 and 310.
    Deviation from Amendment 2: T1 is a window, not one day; the window ends at day 314 so that q7 (introduced day
      315) stays untaught at every T1 reading (Amendment 3 (2)'s descriptive analogue).
    Mismatch: the source's 16 weeks run from about school day 40 to about day 135, the simulator's 80 days from 46
      to 125, so the simulator's post-test is about 10-20 school days earlier in the year than the source's (the
      source's posttest spans three weeks; the simulator's is one day). Grade 4 classes, schools and teachers change
      at follow-up in the source (and 33 had moved school); the simulator keeps each learner's class.

  - Measures, immediate and delayed, and whether each was taught in PM-alone.
    Source (pp. 16-21): given at pretest, posttest and follow-up (the Method's heading names all three times; alphas
      for Open Equations and Equal-Sign Tasks are printed for pretest and follow-up only):
      (a) word problems, a composite of Texas Word Problems-Brief (8 problems read aloud, about 1 min each, max 16;
          alpha .83 grade 3, .80 follow-up), Part 1 (9 problems incl. two multi-schema and two graph problems, max
          18; .84, .81) and Part 2 (9 problems incl. one multi-schema, one multiplicative Equal Groups, three graph,
          one with irrelevant information, max 18; .85, .81). Composite alpha .94 in grade 3 and .92 at follow-up.
          TAUGHT in PM-alone: the schema instruction (RUN strategy; Total, Difference, Change; an equation with "X"
          for the missing information) is the shared core of both Pirate Math arms. The Part 2 Equal Groups problem
          is a schema not taught.
      (b) Open Equations: 30 items in 6 min (10 standard, e.g. 3 + __ = 8; 2 identity, e.g. __ = 4; 10 nonstandard
          with the operator on the right, e.g. 5 = 9 - __; 8 with operators on both sides, e.g. 9 - 6 = 7 - __); max
          30; alpha .86 pretest, .88 follow-up. PARTLY taught in PM-alone: standard equations with a missing value
          are written and solved in the schema work; nonstandard formats and balancing are Equation Quest's content
          (PMEQ only).
      (c) Equal-Sign Tasks: written definition of the equal sign, correct use in nonstandard closed equations,
          always / sometimes / never true statements of equivalence, and decomposing a closed equation with addends
          on both sides; max 14; alpha .64 pretest, .75 follow-up. UNTAUGHT in PM-alone: the relational equal sign
          is taught only in Equation Quest, and the core classroom practice (teacher self-report, p. 17-18) included
          no schema instruction and no explicit discussion of the equal sign as a relational symbol.
      Follow-up session 1: TWP-Brief and Part 2; session 2: Open Equations, TWP-Part 1 and Equal-Sign Tasks. All
      scoring double-entered (agreement 99.9% pretest, 99.8% posttest, 97.8% follow-up).
    Simulator: (a) B's observed score, maths q1, 20 CR items on fixed parallel forms (Amendment 2's reliability
      rule), at pretest, post-test and T1; (b) and (c) the neighbour A = maths q0 (Amendment 2); q7 as the
      untaught-at-both-tests analogue (Amendment 3 (2)).
    Deviation from Amendment 2: none in the components. Flagged for review: the source composite's alpha (.92-.94)
      is above the simulator's 20-item target (>= .80); a 40-item B test may be the closer ceiling. Not changed here.
    Mismatch: q0 cannot stand for the equal sign. It was taught before tutoring (day 0), while (c) was untaught in
      PM-alone; and the PM-alone sessions open with addition and subtraction fact flashcards, for which an earlier
      component such as q0 is the nearer analogue, so q0 is closer to a TUTORED skill in PM-alone than to an
      untaught one. (b) is partly taught in the source and its analogue is taught.
    Amendment 3 (2)'s rule, applied: (c) Equal-Sign Tasks is untaught in PM-alone and its analogue q0 was taught
      before tutoring, so the equal-sign neighbour is NON-COUNTED. (b) Open Equations is partly taught, and its
      analogue taught, so it is NON-COUNTED too, as E2's Number Line was. No simulator component that shares an
      edge with B is untaught at both tests, so E1 has no countable neighbour endpoint.

  - Session schedule and the intervention.
    Source (pp. 16-17, 21-22): 45 to 51 individual (one-to-one) sessions, 3 a week, 30 min each, for 16 weeks, by
      research-staff interventionists, on top of general-education maths from the classroom teacher. Five
      activities a session: Math Fact Flashcards (addition and subtraction, two 1-min timings, graphed);
      Pirate Crunch (PM-alone only: paper-and-pencil work on telling time, money, geometry, perimeter, area, place
      value and fractions) or Equation Quest (PMEQ only); Buccaneer Problems (schema instruction); Shipshape Sorting
      (sorting problems by schema, 1 min); Jolly Roger Review (1 min facts, computation or schema equations, then
      2 min on one word problem). BaU: no research-team intervention; regular classroom maths with general
      mnemonics (e.g. RICE), keyword clues and problem-solution rules (teacher self-report). Interventionists were
      crossed with teachers (a partially nested, cross-classified design).
    Simulator: B tutored 6 attempts a session on 3 school days in 5, days 46-125 (48 sessions; within 45-51),
      on top of the base curriculum; BaU gets the base curriculum.
    Deviation from Amendment 2: none.
    Mismatch: one component stands for a five-activity programme; Pirate Crunch tutors PM-alone pupils on other
      maths content (place value, fractions, measurement), which the simulator does not tutor, so PM-alone is not a
      pure B treatment in the source; the fact flashcards are not modelled (see measures); the simulator has no
      interventionist effect, so the source's interventionist variance is absent from SD_C and SD_R.

  - Cohorts.
    Source (p. 14): two cohorts a year apart, combined.
    Simulator: one world holds both cohorts' 1,734. Mismatch: cohort differences are not modelled.

E1's counted status. Amendment 3 kept E1 uncounted for want of this table; the table now exists, the eligibility
shortfall rule cannot fire, and no E1 follow-up result was seen in building it. E1 CAN be a counted cell for B
persistence only (its neighbour endpoints are non-counted above). Under Amendment 4 as written, E2 is the one primary,
so E1 stays secondary until a reviewed amendment promotes it and the independent agent that freezes the mapping
(Amendment 4's condition) has frozen this table too. If promoted, its primary statistic, per Amendment 4 (1), is:
  Delta_T1 (E1) = the PM-alone minus BaU ANCOVA coefficient on B's observed score at T1 (the class-level follow-up
    window above), on the follow-up sample (67 vs 90), adjusted for B's pretest, in raw score units,
with P and Delta_post secondary; the rule |mu_C - mu_R| >= z SD_R + 0.842 SD_C, where z = 1.960 if E1 is the only
counted cell and z(1 - .05 / 4) = 2.241 if E1 and E2 are both counted (m = 2); the prerequisites of Amendment 4 (1)
(a stable immediate gain on B in both models, precision, simulation precision, and an E1 floor at E1's mapped size and
schedule, Amendment 2 S5); Amendment 4 (2)'s decisive clause (a rival that matches B at the post-test and at T1 gives
NOT-SEPARABLE-AT-REALISTIC-N); and Amendment 4 (3)'s shortfall rule. The rig is 21 E1 corpora per model at N 1,734,
spent seeds 41-61, paired, one corpus per world. A world of N 1,734 costs about 3 core-min (rival_coupling_cc's
2.5 min at N 1,500, scaled), about 2 x 21 x 3 = 130 core-min for the separation and the same order for the floor.
"""


AMENDMENT_6 = """
AMENDMENT 6 (10 Nov 2026; before the freeze and before any counted run). This takes the fixes of
reviews/2026-11-10-adversary-rival-coupling-fadeout-amendment-5.md (openai/gpt-6-sol), plus one coordinator
decision, as the coordinator listed them (1)-(4). Fixes taken from a review need no further review. Wherever this
amendment conflicts with Amendments 4 or 5, it wins. The code implements Amendment 5's E1 table (N 1,734; the lowest
304 on a day-46 screen; 105 / 84 / 115 blocked by class; follow-up 67 of 84 and 90 of 115 at random within arm; a
per-class T1 day drawn uniformly from school days 205-314; fixed days 200, 260 and 310 reported).

(1) Decision (coordinator). E1 stays SECONDARY (non-counted), and E2 is the only counted cell, so the primary threshold
    stays z = 1.960: |mu_C - mu_R| >= 1.960 SD_R + 0.842 SD_C on E2's Delta_T1. If E1 is ever promoted, by a later
    reviewed amendment, the threshold becomes z(1 - .05 / 4) = 2.241 for BOTH cells.

(2) Matched immediate effect, applied to E2 (decisive) and E1 (secondary). This replaces Amendment 4 (2)'s decisive
    clause ("if neither Delta_post nor Delta_T1 separates").
    Before a Delta_T1 difference can count as a separation of persistence, C and R must agree on the post-test B
    contrast: |mu_C(Delta_post) - mu_R(Delta_post)| <= 0.25 x SD_R(Delta_post), with mu and SD over the 21 corpora
    at the mapped size.
    Reason for the tolerance. Delta_T1 is about P x Delta_post, so a post-test mismatch of 0.25 SD_R can move Delta_T1
    by at most about P x 0.25 SD. That is under a tenth of the about 2.8 SD a separation needs, so a Delta_T1
    separation under the match cannot be produced by the immediate effect alone.
    The paired 95% CI of the Delta_post difference is reported beside the gate. A point estimate inside the tolerance
    is a pre-stated gate, not a claim of equivalence (Amendment 4 (4)).
    If the post-test contrasts differ beyond the tolerance, the cell reads "immediate effects unmatched: persistence
    not isolated", never SEPARABLE.
    Also reported: the full distribution of the T1 difference, i.e. the paired per-seed differences
    Delta_T1(C) - Delta_T1(R) (mean, SD, 5/25/50/75/95% quantiles) and each model's own distribution, not only whether
    the threshold is crossed.
    Decisive order for a cell:
      validity -> stable-gain prerequisites -> simulation precision -> floor -> matched immediate effect ->
      the Delta_T1 rule -> attrition sensitivity (3).

(3) Attrition sensitivity. Alongside random-within-arm follow-up loss, each world also yields an outcome-dependent
    corpus. In it, lower-scoring pupils are more likely lost at the same per-arm follow-up counts: within each arm the
    retained pupils are drawn without replacement with weight exp(+1.0 x z), z being the pupil's standardised
    observed post-test B score among the arm's randomised pupils (one SD lower post-test score, e^-1 = .37 times the
    weight). The value 1.0 is pre-stated.
    The full decisive order (2) is applied to the outcome-dependent corpora too. A cell is SEPARABLE only if it
    separates under both loss scenarios. If it separates under random loss only, it reads "sensitive to attrition"
    and the verdict is UNDETERMINED (sensitive to attrition).

(4) Statements.
    - The simulator gives PMEQ and PM-alone the SAME tutoring. PMEQ is not simulated as a distinct arm (no Equation
      Quest exists in the simulator), so the simulator predicts no PMEQ-versus-PM-alone difference by construction.
      PMEQ learners are kept only for the class composition (Amendment 5).
    - E1's eligibility-shortfall check cannot fire by construction: a rank cut of 304 on N 1,734 with no exclusion
      always yields 304.
"""


AMENDMENT_7 = """
AMENDMENT 7 (10 Nov 2026; before the re-check of the freeze and before any counted run). This takes the blockers of
reviews/2026-11-10-fadeout-freeze.md (independent freeze, NOT FROZEN at an earlier commit), as the coordinator
listed them. (1)-(4) are code bugs against the registered text and (5) is a factual correction, so none needs a
cross-family re-review (coordinator).

(1) Dispatch. The __main__ block now sits at the end of the module, so job, run and report reach trial_design,
    specs_rig, specs_floorE, report_rig and report_floorE. Test: `python3 rival_coupling_fadeout.py selftest` asserts
    that trial is the dispatcher, that a design spec reaches trial_design, and that every phase entry point exists.
    A CLI job on spent seed 22 (E1, mechanics only) reached trial_design: post-test completers 282 of 304, follow-up
    67 vs 90.

(2) The rival is the tier-2 refit, wired explicitly. rival_status() / rival_cfg() read out/rival-coupling-cc/
    t2confirm.json (RCC_TIER=2; KC_HALF free).
    - If the file is missing, they raise: the refit is incomplete, so no rig is run and no verdict is written.
    - A chosen rival must carry GC 0, AE 1 and KC_HALF.
    - The tier-2 box is committed code: rival_coupling_cc.BOX_T2 is the tier-1 box after the bound extension
      (GEN_B lower bound .0833 / 3), plus KC_HALF [65, 585]. It is identical, key order included, to the
      box-t2.json the tier-2 run used.

(3) Verdict reachability. These are the only strings a verdict can take (VERDICTS, asserted):
      SEPARABLE (B persistence Delta_T1, Fuchs 2023 design, 44 vs 21 at follow-up)
      NOT-SEPARABLE-AT-REALISTIC-N
      NOT-SEPARABLE-AT-REALISTIC-N (immediate effects unmatched: persistence not isolated)
      RIVAL-NOT-FITTABLE                     t2confirm.json chooses no point (A6 iii), checked first
      INSTRUMENT FAILED (plant)              E2's floor: latent truth P does not rise with lambda
      INSTRUMENT FAILED (floor)              E2's floor fails otherwise
      UNDETERMINED (eligibility shortfall)
      UNDETERMINED (weak denominator)        kept separate from the next
      UNDETERMINED (no stable immediate gain)
      UNDETERMINED (simulation precision)
      UNDETERMINED (sensitive to attrition)
    BELOW FLOOR, INVALID and INCOMPLETE are cell states, not verdicts. A floor failure maps to INSTRUMENT FAILED, and
    INVALID maps to UNDETERMINED (eligibility shortfall). With an INCOMPLETE E2 cell, report_rig refuses to write a
    verdict and exits non-zero.

(4) Attrition in both directions. If the random-loss and the outcome-dependent-loss scenarios disagree on SEPARATES,
    in either direction, the cell reads "sensitive to attrition" and the verdict is UNDETERMINED (sensitive to
    attrition). The floor gate is read from the random-loss corpora (Amendment 2 S5, unchanged).
    Also implemented: Amendment 3 (4)'s secondary 3-vector test (energy distance with a sign-flip permutation within
    seed pairs, 10,000 flips; Hotelling T^2 on paired differences), worded "difference shown" or "difference not shown
    at 21 worlds" (Amendment 4 (4)).

(5) Factual corrections to the tables.
    E2 (Fuchs et al. 2023, ED623746):
      - The non-WASI exclusions are 16, not 10: 2 English proficiency, 2 scheduling, 5 non-specific teacher reasons,
        6 moved, 1 revoked assent (207 - 33 - 16 = 158).
      - The 207 were a random selection from the pupils who met the 20th-percentile criterion. The simulator takes the
        whole bottom 20% of a world sized so that it is 207 (mismatch, stated).
      - About 60% of SSINT pupils received the intervention in place of 45 minutes of core maths (or another block),
        so control pupils had more weekly maths time. The simulator's tutoring is purely additive (mismatch, stated,
        not modelled: removing base practice on session days is not a clean change to the base curriculum).
      - The source drew its follow-up from the 121 post-tested pupils who had not moved, in testing order. The
        simulator draws it from the 158 randomised (mismatch, stated already, restated).
    E1 (Powell et al. 2022; the original trial, Powell et al. 2021):
      - 105 / 84 / 115 are printed in the original trial's Table 1, which confirms Amendment 5's derived counts.
      - The attrition shares Amendment 5 quotes as 31.4 / 20.2 / 21.7 / 24.7% are derived. The paper prints 31 / 20 /
        22 / 25% and the 1.5 and 9.7 point differentials.
      - Post-test attrition (original trial: 20 of 304, 6.7%; missing at posttest PMEQ 15%, PM-alone 6%, BaU 1%) is
        now MODELLED, because it is cheap: 16 / 5 / 1 pupils (the printed shares of 105 / 84 / 115, rounded; 22 rather
        than 20 because of rounding) are removed at random before the follow-up, which is drawn from the completers
        (67 of 79, 90 of 114).
      - The cap of four MD pupils per classroom (35 excluded) is NOT modelled. With the simulator's classes of 25, a
        world of 1,734 holds about 70 classes, and 70 x 4 = 280 < 304, so the cap cannot be met (the source's 103
        maths classes could). Mismatch, stated.
    Recorded deviation (raised by the freeze, not a new choice). The floor's truth is taken from each design's own
    worlds (all randomised contrast pupils, seeds 22-31), not from N 1,500 on seeds 22-26 as Amendment 2 S5 wrote.
    The mapped schedule and in-world assignment exist only in those worlds. This is the code as reviewed at the
    freeze.
    Seeds. rival_coupling_cc's own separation and floor phases never ran (out/rival-coupling-cc/runs holds checks,
    factorial, fit1-3, confirm, confirm2 and the tier-2 phases only), so seeds 41-61 are unspent by it.
"""


AMENDMENT_8 = """
AMENDMENT 8 (10 Nov 2026; after the freeze re-check, before any counted run). This is a code fix against the
registered text, so no cross-family re-review (coordinator).
- floor_cell():
  - INCOMPLETE unless every plant has all 10 FLOOR_SEEDS (22-31);
  - INVALID (eligibility shortfall) if any floor world is invalid;
  - otherwise COMPLETE, with floor_pass True or False under Amendment 2 S5 and Amendment 1 F3.
  report_floorE writes these states.
- floor_gate(), used by report_rig:
  - a missing or INCOMPLETE floor REFUSES: the cell reads FLOOR INCOMPLETE, no verdict is written, and the exit is
    non-zero, as for INCOMPLETE;
  - an INVALID floor gives UNDETERMINED (eligibility shortfall);
  - INSTRUMENT FAILED (plant or floor) only follows from a COMPLETE floor that fails its criterion.
- Synthetic tests in selftest (no world is built):
  - a 9-seed plant gives INCOMPLETE, and the gate REFUSES; an absent record also REFUSES;
  - an invalid world gives INVALID, and the gate returns INVALID;
  - a complete floor gives a boolean;
  - a complete floor with flat latent truth gives truth_rises False and a failing gate.
- Mismatch, stated (raised by the checker): E2 has no post-test loss in the simulator. The source post-tested 142 of
  the 158 randomised (44 / 48 / 50; ED623746 p. 11). The simulator post-tests all 158, and draws the follow-up
  22 / 22 / 21 from the randomised arms, not from the post-tested and unmoved pupils (D-E2-4).
"""

# ======================================================================================================================
# Implementation (after Amendment 1). Reuses rival_coupling_cc.py by import. Spent seeds only; reads no corpus; no
# pinned file is edited. The refit is rival_coupling_cc's fit1 / fit2 / confirm (shared).
#   python3 rival_coupling_fadeout.py run floor|sep        resume-safe, 3 workers at nice 19
#   python3 rival_coupling_fadeout.py report floor|sep
#   python3 rival_coupling_fadeout.py job '<json>'
# ======================================================================================================================
import json  # noqa: E402
import os  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import rival_coupling_cc as RC  # noqa: E402

OUT = HERE / "out" / "rival-coupling-fadeout"
RUNS = OUT / "runs"
SIZES = {"D1": 405, "D2": 600, "D3": 1500}
LAMS = (0, 1, 1.5, 2)
SEP_SEEDS = list(range(41, 62))
FLOOR_SEEDS = list(range(22, 32))
TRUTH_SEEDS = list(range(22, 27))
MIN_STD_GAIN, PREC_REL, WEAK_SHARE = 0.20, 0.10, 0.10  # Amendment 1 F1 (operational)


def install(cfg):
    W, cfg = RC.install({k: v for k, v in cfg.items() if k != "block"})
    lam = float(cfg.get("block", 0.0)) if "block" in cfg else 0.0
    lam = float(cfg.get("block", 0.0))
    if lam:
        _limit = W.World.limit
        mc = np.arange(W.comp(W.MATHS, 0), W.comp(W.MATHS, 0) + W.PER_DOMAIN)

        def limit(self):
            L = _limit(self)
            th = self.theta[:, mc]
            L[:, mc] += lam * (th.sum(1, keepdims=True) - th)
            return L
        W.World.limit = limit
    return W


def ols(y, X):
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    res = y - X @ beta
    dof = max(len(y) - X.shape[1], 1)
    cov = (res @ res / dof) * np.linalg.pinv(X.T @ X)
    return beta, np.sqrt(np.diag(cov))


def effects(y, arm, pre, unit=None):
    """Tutoring coefficient (raw units), its SE, and the standardised value (control SD); class-level if unit given."""
    if unit is not None:
        us = np.unique(unit)
        ym = np.array([y[unit == u].mean() for u in us])
        am = np.array([arm[unit == u][0] for u in us])
        pm = np.array([pre[unit == u].mean() for u in us])
        b, se = ols(ym, np.column_stack([np.ones(len(us)), am, pm]))
    else:
        b, se = ols(y, np.column_stack([np.ones(len(y)), arm, pre]))
    return float(b[1]), float(se[1]), float(b[1] / y[arm == 0].std(ddof=1))


def trial(spec):
    W = install(spec["cfg"])
    seed, kind, ni = int(spec["seed"]), spec["kind"], int(spec["ni"])
    assert seed in RC.SPENT
    w = W.build(seed)
    n = W.N_LEARNERS
    A, B = W.comp(W.MATHS, 2), W.comp(W.MATHS, 4)
    RC.advance(W, w, RC.TUT_START)
    sc = lambda x, k, f, s: RC.score(W, x, W.MATHS, ni, f, s, comps=[k])  # noqa: E731
    pre = {"B_obs": sc(w, B, 9101, 31), "B_lat": w.theta[:, B].copy(), "A_obs": sc(w, A, 9111, 32), "A_lat": w.theta[:, A].copy(),
           "mpre": RC.score(W, w, W.MATHS, 40, 8110, 12)}
    br = [W.branch(w), W.branch(w)]
    for a, hook in enumerate((None, RC.tutor(W, B))):
        RC.advance(W, br[a], RC.POST, extra=hook)
    t = {"post": {}, "T1": {}, "T2": {}}
    for a in (0, 1):
        t["post"][a] = {"B_obs": sc(br[a], B, 9102, 33), "B_lat": br[a].theta[:, B].copy(), "A_obs": sc(br[a], A, 9112, 34),
                        "A_lat": br[a].theta[:, A].copy()}
    for a in (0, 1):
        RC.advance(W, br[a], W.SCHOOL_DAYS)
        t["T1"][a] = {"B_obs": sc(br[a], B, 9103, 35), "B_lat": br[a].theta[:, B].copy(), "A_obs": sc(br[a], A, 9113, 36),
                      "A_lat": br[a].theta[:, A].copy()}
    rb = W.branch(br[1])
    others = np.array([k for k in range(W.K) if k != B])
    rb.theta[:, others] = br[0].theta[:, others]
    ro_score = sc(rb, B, 9103, 35)
    for a in (0, 1):
        s2 = W.branch(br[a])
        W.decay_to(s2, W.calendar(W.SCHOOL_DAYS - 1) + W.SUMMER_DAYS)
        t["T2"][a] = {"B_obs": sc(s2, B, 9104, 37), "B_lat": s2.theta[:, B].copy()}
    res = {"m_w": float(w.M[W.comp(W.MATHS, 0), W.comp(W.MATHS, 1)])}
    # all-learner counterfactual effects (truth for the floor; descriptive)
    d = lambda tt, k: float(t[tt][1][k].mean() - t[tt][0][k].mean())  # noqa: E731
    res["all"] = {"P_lat": d("T1", "B_lat") / d("post", "B_lat"), "P_obs": d("T1", "B_obs") / d("post", "B_obs"),
                  "dpost_B_lat": d("post", "B_lat"), "dT1_B_lat": d("T1", "B_lat"), "dpost_B_obs": d("post", "B_obs"),
                  "dT1_B_obs": d("T1", "B_obs"), "dpost_A_lat": d("post", "A_lat"), "dT1_A_lat": d("T1", "A_lat"),
                  "dpost_A_obs": d("post", "A_obs"), "dT1_A_obs": d("T1", "A_obs"),
                  "readout_only_T1_B_obs": float((t["T1"][1]["B_obs"] - ro_score).mean()),
                  "P2_lat": d("T2", "B_lat") / d("post", "B_lat"), "P2_obs": d("T2", "B_obs") / d("post", "B_obs")}
    # one design draw at the world's size
    g = np.random.default_rng([seed, 992])
    unit = None
    if kind == "D1":
        elig = np.argsort(pre["mpre"], kind="stable")[: n // 3]
        pick = g.permutation(elig)[:90]
        arm = np.repeat([0, 1], 45)
    elif kind == "D2":
        cls = g.permutation(np.unique(w.cls))[:24]
        pick, arm, unit = [], [], []
        for j, c in enumerate(cls):
            mem = g.choice(np.flatnonzero(w.cls == c), 16, replace=False)
            pick += list(mem)
            arm += [int(j >= 12)] * 16
            unit += [j] * 16
        pick, arm, unit = np.array(pick), np.array(arm), np.array(unit)
    else:
        pick = g.permutation(n)
        arm = (np.arange(n) >= n // 2).astype(int)
    des = {}
    for s in ("obs", "lat"):
        for comp in ("B", "A"):
            key = f"{comp}_{s}"
            p = pre[key][pick]
            for tt in ("post", "T1") + (("T2",) if comp == "B" else ()):
                y = np.where(arm == 1, t[tt][1][key][pick], t[tt][0][key][pick])
                b, se, std = effects(y, arm, p, unit)
                des[f"{comp}_{s}_{tt}"], des[f"{comp}_{s}_{tt}_se"], des[f"{comp}_{s}_{tt}_std"] = b, se, std
        des[f"P_{s}"] = des[f"B_{s}_T1"] / des[f"B_{s}_post"]
        des[f"P2_{s}"] = des[f"B_{s}_T2"] / des[f"B_{s}_post"]
        des[f"zpost_{s}"] = des[f"B_{s}_post"] / des[f"B_{s}_post_se"]
    res["design"] = des
    return res


def job(spec):
    t0 = time.time()
    res = trial(spec)
    res["spec"], res["seconds"] = spec, round(time.time() - t0, 1)
    out = RUNS / spec["phase"] / f"{spec['name']}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(res, indent=1, default=float) + "\n")


def run_jobs(specs, workers=3):
    import subprocess
    todo = [s for s in specs if not (RUNS / s["phase"] / f"{s['name']}.json").exists()]
    print(f"{len(specs)} jobs, {len(todo)} to run", flush=True)
    live = []
    while todo or live:
        while todo and len(live) < workers:
            s = todo.pop(0)
            lg = RUNS / s["phase"] / f"{s['name']}.log"
            lg.parent.mkdir(parents=True, exist_ok=True)
            live.append((subprocess.Popen(["nice", "-n", "19", sys.executable, __file__, "job", json.dumps(s)],
                                          stdout=open(lg, "w"), stderr=subprocess.STDOUT, cwd=HERE), s))
        time.sleep(5)
        for p, s in list(live):
            if p.poll() is not None:
                live.remove((p, s))
                print(f"{'ok ' if p.returncode == 0 else 'ERR'} {s['phase']}/{s['name']}", flush=True)


def ni_B():
    return int(json.loads((OUT / "checks.json").read_text())["test_items"])


def rival_status():
    """Amendment 4 (2) / 7 (2): the rival is the tier-2 refit (KC_HALF free; rival_coupling_cc RCC_TIER=2, out t2confirm.json).
    Returns ("FITTED", cfg), ("NOT-FITTABLE", None) when every directly run point after tier 2 misses (A6 iii), or
    raises when the tier-2 confirmation does not exist (the refit is incomplete; no verdict can be written)."""
    f = RC.OUT / "t2confirm.json"
    if not f.exists():
        raise FileNotFoundError(f"tier-2 rival missing: {f} (refit incomplete; no rig run, no verdict)")
    c = json.loads(f.read_text())
    if c.get("chosen") is None:
        return "NOT-FITTABLE", None
    cfg = c["rival_cfg"]
    assert cfg.get("GC") == 0 and cfg.get("AE") == 1 and "KC_HALF" in cfg, f"tier-2 rival malformed: {cfg}"
    return "FITTED", cfg


def rival_cfg():
    st, cfg = rival_status()
    if st != "FITTED":
        raise RuntimeError("RIVAL-NOT-FITTABLE: no tier-2 rival to simulate")
    return cfg


def specs_floor():
    rc, ni = rival_cfg(), ni_B()
    m_w = json.loads((OUT / "checks.json").read_text())["m_w"]
    sp = []
    for f in LAMS:
        for kind in ("D1", "D2"):
            for s in FLOOR_SEEDS:
                sp.append({"phase": "floor", "name": f"x{f}-{kind}-s{s}", "cfg": {**rc, "N": SIZES[kind], "block": f * m_w},
                           "seed": s, "kind": kind, "ni": ni})
        for s in TRUTH_SEEDS:
            sp.append({"phase": "floor", "name": f"x{f}-D3-s{s}", "cfg": {**rc, "N": 1500, "block": f * m_w},
                       "seed": s, "kind": "D3", "ni": ni})
    return sp


def specs_sep():
    rc, ni = rival_cfg(), ni_B()
    sp = []
    for model, cfg in (("coupling", {}), ("rival", rc)):
        for kind in ("D1", "D2", "D3"):
            for s in SEP_SEEDS:
                sp.append({"phase": "sep", "name": f"{model}-{kind}-s{s}", "cfg": {**cfg, "N": SIZES[kind]}, "seed": s,
                           "kind": kind, "ni": ni})
    for c in (0.40, 0.95):
        for kind in ("D1", "D2"):
            for s in (5, 6, 7, 8):
                sp.append({"phase": "sep", "name": f"c{int(c * 100):03d}-{kind}-s{s}", "cfg": {"C": c, "N": SIZES[kind]},
                           "seed": s, "kind": kind, "ni": ni})
    return sp


def load(phase):
    by = {}
    for f in sorted((RUNS / phase).glob("*.json")):
        r = json.loads(f.read_text())
        m, kind, s = f.stem.split("-")
        by.setdefault((m, kind), {})[int(s[1:])] = r
    return by


def prerequisite(vals):
    """F1 for one model at one design: list of world dicts ('design')."""
    std = np.array([v["design"]["B_obs_post_std"] for v in vals])
    raw = np.array([v["design"]["B_obs_post"] for v in vals])
    z = np.array([v["design"]["zpost_obs"] for v in vals])
    se = raw.std(ddof=1) / np.sqrt(len(raw))
    return {"mean_std_gain": float(std.mean()), "min_ok": bool(std.mean() >= MIN_STD_GAIN),
            "rel_se": float(se / raw.mean()) if raw.mean() else float("inf"), "prec_ok": bool(raw.mean() > 0 and se <= PREC_REL * raw.mean()),
            "weak_share": float((z < 2).mean()), "weak_ok": bool((z < 2).mean() <= WEAK_SHARE)}


def cell(C, R, key):
    a = [v["design"][key] for v in R.values()]
    b = [v["design"][key] for v in C.values()]
    pr = RC.power_rule(a, b)
    ss = sorted(set(C) & set(R))
    dd = np.array([C[s]["design"][key] - R[s]["design"][key] for s in ss])
    pr["sim_se_diff"] = float(dd.std(ddof=1) / np.sqrt(len(dd)))
    pr["precise"] = bool(pr["sim_se_diff"] <= 0.25 * max(pr["sd_null"], pr["sd_alt"]))
    return pr


def report_floor():
    by = load("floor")
    out = {"truth": {}, "designs": {}}
    truth = [float(np.mean([v["all"]["P_lat"] for v in by[(f"x{f}", "D3")].values()])) for f in LAMS]
    out["truth"] = {"P_lat_all_learners_N1500": dict(zip(map(str, LAMS), truth)), "rises": bool(all(np.diff(truth) > 0))}
    out["truth"]["neighbour"] = {f"x{f}": {k: float(np.mean([v["all"][k] for v in by[(f"x{f}", "D3")].values()]))
                                           for k in ("dpost_A_lat", "dT1_A_lat", "dpost_A_obs", "dT1_A_obs", "P_obs",
                                                     "readout_only_T1_B_obs")} for f in LAMS}
    for kind in ("D1", "D2"):
        d = {}
        for key in ("P_obs", "B_obs_T1", "P_lat", "B_lat_T1"):
            ms = [float(np.mean([v["design"][key] for v in by[(f"x{f}", kind)].values()])) for f in LAMS]
            d[key] = {"means": dict(zip(map(str, LAMS), ms)), "rises": bool(all(np.diff(ms) > 0))}
        pre = {f"x{f}": prerequisite(list(by[(f"x{f}", kind)].values())) for f in (0, 2)}
        d["prerequisite"] = pre
        top = {k: cell(by[("x2", kind)], by[("x0", kind)], k) for k in ("P_obs", "B_obs_T1")}
        d["power_x2_vs_x0"] = top
        pre_ok = all(p["min_ok"] and p["prec_ok"] and p["weak_ok"] for p in pre.values())
        d["floor_pass"] = bool(out["truth"]["rises"] and pre_ok and d["P_obs"]["rises"] and d["B_obs_T1"]["rises"]
                               and top["P_obs"]["separates"] and top["B_obs_T1"]["separates"])
        d["neighbour"] = {f"x{f}": {k: float(np.mean([v["design"][k] for v in by[(f"x{f}", kind)].values()]))
                                    for k in ("A_obs_post", "A_obs_T1", "A_lat_post", "A_lat_T1")} for f in LAMS}
        out["designs"][kind] = d
    (OUT / "floor.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({"truth": out["truth"]["P_lat_all_learners_N1500"], "truth_rises": out["truth"]["rises"],
                      **{k: {"floor_pass": v["floor_pass"], "P_obs": v["P_obs"], "B_obs_T1": v["B_obs_T1"]["means"],
                             "prereq": v["prerequisite"], "power": {q: round(x["ratio"], 2) for q, x in v["power_x2_vs_x0"].items()}}
                         for k, v in out["designs"].items()}}, indent=1))


def report_sep():
    by = load("sep")
    fl = json.loads((OUT / "floor.json").read_text())
    out = {"cells": {}, "descriptive": {}}
    for kind in ("D1", "D2", "D3"):
        C, R = by[("coupling", kind)], by[("rival", kind)]
        pre = {"coupling": prerequisite(list(C.values())), "rival": prerequisite(list(R.values()))}
        c = {"prerequisite": pre}
        for key in ("P_obs", "B_obs_T1", "P_lat", "B_lat_T1", "P2_obs", "P2_lat", "A_obs_post", "A_obs_T1", "A_lat_post", "A_lat_T1"):
            c[key] = cell(C, R, key)
            c[key]["coupling_mean"], c[key]["rival_mean"] = c[key]["mu_alt"], c[key]["mu_null"]
        c["all_learner"] = {m: {k: float(np.mean([v["all"][k] for v in X.values()])) for k in next(iter(X.values()))["all"]}
                            for m, X in (("coupling", C), ("rival", R))}
        stable = all(p["min_ok"] and p["prec_ok"] for p in pre.values())
        weak = all(p["weak_ok"] for p in pre.values())
        precise = c["P_obs"]["precise"] and c["B_obs_T1"]["precise"]
        floor_ok = fl["designs"].get(kind, {}).get("floor_pass", None)
        if not weak:
            st = "UNDETERMINED (weak denominator)"
        elif not stable:
            st = "UNDETERMINED (no stable immediate gain)"
        elif not precise:
            st = "UNDETERMINED (simulation precision)"
        elif kind != "D3" and not floor_ok:
            st = "BELOW FLOOR"
        elif c["P_obs"]["separates"] and c["B_obs_T1"]["separates"]:
            st = "SEPARATES"
        else:
            st = "DOES NOT SEPARATE"
        c["status"] = st
        # readout classes (latent vs observed P difference)
        dl, do = c["P_lat"]["diff"], c["P_obs"]["diff"]
        c["readout"] = {"reverses": bool(np.sign(dl) != np.sign(do)), "masks": bool(abs(do) < 0.5 * abs(dl))}
        out["cells"][kind] = c
    for cc in ("c040", "c095"):
        for kind in ("D1", "D2"):
            if (cc, kind) in by:
                out["descriptive"][f"{cc}-{kind}"] = {k: float(np.mean([v["design"][k] for v in by[(cc, kind)].values()]))
                                                      for k in ("P_obs", "P_lat", "B_obs_T1", "B_lat_T1")}
    sep = [k for k in ("D1", "D2") if out["cells"][k]["status"] == "SEPARATES"]
    usable = [k for k in ("D1", "D2") if out["cells"][k]["status"] in ("SEPARATES", "DOES NOT SEPARATE")]
    names = {"D1": "45 per arm (Fuchs 2009-sized stand-in)", "D2": "24 classes, 384 pupils (Fuchs 2003-sized stand-in)"}
    if not any(fl["designs"][k]["floor_pass"] for k in ("D1", "D2")) or not fl["truth"]["rises"]:
        v = "INSTRUMENT FAILED (" + ("plant" if not fl["truth"]["rises"] else "floor") + ")"
    elif sep:
        v = f"SEPARABLE (P and Delta_T1, {names[sep[0]]})"
    elif usable:
        v = "NOT-SEPARABLE-AT-REALISTIC-N"
    else:
        v = "NO VERDICT: " + "; ".join(f"{k} {out['cells'][k]['status']}" for k in ("D1", "D2"))
    out["verdict"] = "DESCRIPTIVE: " + v
    (OUT / "separation.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({k: {"status": c["status"], "P_obs": {q: round(x, 3) for q, x in c["P_obs"].items() if isinstance(x, float)},
                          "B_obs_T1_ratio": round(c["B_obs_T1"]["ratio"], 2), "P_lat_ratio": round(c["P_lat"]["ratio"], 2),
                          "prereq": c["prerequisite"], "readout": c["readout"]} for k, c in out["cells"].items()}, indent=1),
          "\nVERDICT:", out["verdict"])


def checks():
    """B's test length (the pre-stated rule) and the base's within-maths M entry, on the coupling base, seed 20."""
    OUT.mkdir(parents=True, exist_ok=True)
    W = install({"N": 405})
    w = W.build(20)
    RC.advance(W, w, RC.TUT_START)
    B = W.comp(W.MATHS, 4)
    rel = {n: float(np.corrcoef(RC.score(W, w, W.MATHS, n, 9101, 31, comps=[B]), RC.score(W, w, W.MATHS, n, 9102, 41, comps=[B]))[0, 1])
           for n in (10, 20, 40, 80)}
    pick = next((n for n in (10, 20, 40, 80) if rel[n] >= 0.80), 80)
    m = W.comp(W.MATHS, 0)
    res = {"reliability_B": rel, "test_items": pick, "m_w": float(w.M[m, m + 1]),
           "within_maths_offdiag_equal": bool(np.allclose(w.M[m:m + 8, m:m + 8][~np.eye(8, dtype=bool)], w.M[m, m + 1]))}
    (OUT / "checks.json").write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps(res))




# ---- Amendments 2-4: source-mapped designs (E2 primary, E1 secondary), E2 floor, decisive pairwise rig ----
DESIGNS = {
    # E2, Fuchs et al. 2023 (Amendment 3 table, Amendment 4 (3)): the only counted cell
    "E2": {"N": 1035, "B": 1, "A": 2, "tut": (46, 110), "post": 111, "T1": 291, "T1_window": None, "extra_T": (),
           "screen_day": 0, "elig": ("frac", 0.20), "b_excl_pct": 9, "need": 158, "block_cls": False,
           "assign": {"SSINT_I": 51, "SSINT_B": 54, "control": 53}, "tutored": ("SSINT_I", "SSINT_B"),
           "contrast": (("SSINT_I", "SSINT_B"), ("control",)), "follow": {"SSINT_I": 22, "SSINT_B": 22, "control": 21}},
    # E1, Powell et al. 2022 (Amendment 5 table): secondary. PMEQ gets the PM-alone tutoring (Amendment 6 (4))
    "E1": {"N": 1734, "B": 1, "A": 0, "tut": (46, 125), "post": 130, "T1": None, "T1_window": (205, 314),
           "extra_T": (200, 260, 310), "screen_day": 46, "elig": ("n", 304), "b_excl_pct": None, "need": 304,
           "block_cls": True, "assign": {"PMEQ": 105, "PM": 84, "BaU": 115}, "tutored": ("PMEQ", "PM"),
           "contrast": (("PM",), ("BaU",)), "follow": {"PM": 67, "BaU": 90},
           # Amendment 7 (5): post-test attrition, original trial (Powell et al. 2021): missing at posttest PMEQ 15%,
           # PM-alone 6%, BaU 1% of 105 / 84 / 115, rounded: 16 / 5 / 1; the follow-up is drawn from completers
           "post_loss": {"PMEQ": 16, "PM": 5, "BaU": 1}},
}
Z_975, Z_80 = 1.960, 0.842
ATTR_BETA = 1.0      # Amendment 6 (3): retention weight exp(+1.0 z(post-test B score))
MATCH_TOL = 0.25     # Amendment 6 (2): |mu_C - mu_R| of Delta_post <= 0.25 SD_R


def scores3(W, w, comps, forms, stream, ni):
    """Observed scores on several single-component tests from one copy of the world (test_score neither learns nor
    remembers; each test has its own noise stream)."""
    bw = W.branch(w)
    out = []
    for j, (k, f) in enumerate(zip(comps, forms)):
        bw.rng = np.random.default_rng([int(w.seed), 8800, int(stream), j])
        out.append(W.test_score(bw, W.MATHS, n_items=ni, form=f, comps=[k]))
    return out


def assign_arms(D, w, elig, g):
    """Arm labels for the randomised pupils: E2 plain random; E1 blocked by class (sequential balancing inside a random
    within-class order, so each class splits near 105:84:115 and the totals are exact)."""
    names = list(D["assign"])
    target = np.array([D["assign"][a] for a in names], float)
    pick = g.permutation(elig)[: int(target.sum())]
    if not D["block_cls"]:
        lab = np.repeat(np.arange(len(names)), target.astype(int))
        return pick, lab, names
    cls, key = w.cls[pick], g.random(len(pick))
    frac = np.empty(len(pick))
    for c in np.unique(cls):
        ix = np.flatnonzero(cls == c)
        frac[ix[np.argsort(key[ix])]] = (np.arange(len(ix)) + 0.5) / len(ix)
    order = np.lexsort((key, frac))
    lab = np.empty(len(pick), int)
    cnt = np.zeros(len(names))
    for i in order:
        open_ = np.flatnonzero(cnt < target)
        j = open_[np.argmin(cnt[open_] / target[open_] + 1e-9 * g.random(len(open_)))]
        lab[i], cnt[j] = j, cnt[j] + 1
    return pick, lab, names


def follow_sample(D, pick, lab, names, postB, g, beta, avail=None):
    """Follow-up sample per arm at the design's counts: random (beta 0) or outcome-dependent (beta > 0), drawn among the
    post-test completers (avail) where the design has post-test loss."""
    keep = []
    avail = np.ones(len(pick), bool) if avail is None else avail
    for a, k in D["follow"].items():
        ix = np.flatnonzero((lab == names.index(a)) & avail)
        if beta:
            z = (postB[pick[ix]] - postB[pick[ix]].mean()) / postB[pick[ix]].std(ddof=1)
            wgt = np.exp(beta * z)
            keep.append(ix[g.choice(len(ix), k, replace=False, p=wgt / wgt.sum())])
        else:
            keep.append(ix[g.permutation(len(ix))[:k]])
    return np.concatenate(keep)


def trial_design(spec):
    """One world mapped to a source design. The trial runs inside the world: only the assigned pupils are tutored."""
    D = DESIGNS[spec["design"]]
    W = install({**spec["cfg"], "N": D["N"]})
    seed, ni = int(spec["seed"]), int(spec["ni"])
    assert seed in RC.SPENT
    w = W.build(seed)
    n = D["N"]
    B, A, Q7 = (W.comp(W.MATHS, q) for q in (D["B"], D["A"], 7))
    comps, g = (B, A, Q7), np.random.default_rng([seed, 993])
    RC.advance(W, w, D["screen_day"])
    screen = RC.score(W, w, W.MATHS, 40, 9200, 51)
    if D["elig"][0] == "frac":
        elig = np.argsort(screen + 1e-9 * g.random(n), kind="stable")[: int(round(D["elig"][1] * n))]
    else:
        elig = np.lexsort((g.random(n), screen))[: D["elig"][1]]
    if D["b_excl_pct"] is not None:
        elig = elig[w.b[elig] >= np.percentile(w.b, D["b_excl_pct"])]
    res = {"design": spec["design"], "eligible": int(len(elig)), "valid": bool(len(elig) >= D["need"])}
    if not res["valid"]:
        return res
    RC.advance(W, w, D["tut"][0])
    pre_obs = scores3(W, w, comps, (9210, 9211, 9212), 52, ni)
    pre_lat = [w.theta[:, k].copy() for k in comps]
    pick, lab, names = assign_arms(D, w, elig, g)
    tut_idx = pick[np.isin(lab, [names.index(a) for a in D["tutored"]])]
    t0, t1 = D["tut"]
    B_k = B

    def hook(x):
        if t0 <= x.day <= t1 and (x.day - t0) % 5 in (0, 2, 4):
            for _ in range(6):
                W.attempt(x, tut_idx, W.MATHS, np.full(len(tut_idx), B_k), np.full(len(tut_idx), -1), log=False)
    RC.advance(W, w, D["post"], extra=hook)
    post_obs = scores3(W, w, comps, (9220, 9221, 9222), 53, ni)
    post_lat = [w.theta[:, k].copy() for k in comps]
    fixed = sorted(set(D["extra_T"]) | ({D["T1"]} if D["T1"] else set()))
    fixed_obs, fixed_lat = {}, {}
    if D["T1_window"]:
        lo, hi = D["T1_window"]
        cls_day = {int(c): int(g.integers(lo, hi + 1)) for c in np.unique(w.cls)}
        day_of = np.array([cls_day[int(c)] for c in w.cls])
        t1_obs = [np.full(n, np.nan) for _ in comps]
        t1_lat = [np.full(n, np.nan) for _ in comps]
        last = max(hi + 1, max(fixed) + 1 if fixed else 0)
    else:
        last = D["T1"] + 1
    while w.day < last:
        RC.advance(W, w, w.day + 1)
        d = w.day - 1
        if d in fixed:
            fixed_obs[d] = scores3(W, w, comps, (9230, 9231, 9232), 54 + d, ni)
            fixed_lat[d] = [w.theta[:, k].copy() for k in comps]
        if D["T1_window"] and d in set(day_of[pick].tolist()):
            sc_ = scores3(W, w, comps, (9240, 9241, 9242), 600 + d, ni)
            m = day_of == d
            for j, k in enumerate(comps):
                t1_obs[j][m], t1_lat[j][m] = sc_[j][m], w.theta[m, k]
    if not D["T1_window"]:
        t1_obs, t1_lat = fixed_obs[D["T1"]], fixed_lat[D["T1"]]
    tr_lab = [names.index(a) for a in D["contrast"][0]]
    co_lab = [names.index(a) for a in D["contrast"][1]]

    def corpus(fol):
        sel = fol[np.isin(lab[fol], tr_lab + co_lab)]
        arm = np.isin(lab[sel], tr_lab).astype(int)
        ids = pick[sel]
        out = {}
        for sname, pre, post, t1x, fx in (("obs", pre_obs, post_obs, t1_obs, fixed_obs), ("lat", pre_lat, post_lat, t1_lat, fixed_lat)):
            for j, nm in enumerate(("B", "A", "Q7")):
                p = pre[j][ids]
                for tag, y in (("post", post[j]), ("T1", t1x[j]), *[(f"d{d}", fx[d][j]) for d in sorted(fx) if d != D["T1"]]):
                    b_, se, std = effects(y[ids], arm, p)
                    out[f"{nm}_{sname}_{tag}"], out[f"{nm}_{sname}_{tag}_se"], out[f"{nm}_{sname}_{tag}_std"] = b_, se, std
            out[f"P_{sname}"] = out[f"B_{sname}_T1"] / out[f"B_{sname}_post"]
            out[f"zpost_{sname}"] = out[f"B_{sname}_post"] / out[f"B_{sname}_post_se"]
        out["n"] = [int((arm == 1).sum()), int((arm == 0).sum())]
        return out
    g_r, g_a, g_p = (np.random.default_rng([seed, k]) for k in (994, 995, 996))
    avail = np.ones(len(pick), bool)
    for a, k in (D.get("post_loss") or {}).items():
        ix = np.flatnonzero(lab == names.index(a))
        avail[g_p.choice(ix, k, replace=False)] = False
    res["corpus"] = corpus(follow_sample(D, pick, lab, names, post_obs[0], g_r, 0.0, avail))
    res["corpus_attr"] = corpus(follow_sample(D, pick, lab, names, post_obs[0], g_a, ATTR_BETA, avail))
    res["post_completers"] = int(avail.sum())
    allix = np.flatnonzero(np.isin(lab, tr_lab + co_lab))
    res["all"] = corpus(allix)  # every randomised pupil of the contrast arms (the floor's truth reads latent P here)
    res["arm_sizes"] = {a: int((lab == i).sum()) for i, a in enumerate(names)}
    return res


_trial_basic = trial


def trial(spec):  # noqa: F811
    return trial_design(spec) if "design" in spec else _trial_basic(spec)


def specs_floorE():
    """Amendment 2 S5 at E2 (primary) and E1 (secondary): plants within-maths growth coupling in the fitted rival."""
    rc, ni = rival_cfg(), ni_B()
    m_w = json.loads((OUT / "checks.json").read_text())["m_w"]
    return [{"phase": "floorE", "name": f"x{f}-{d}-s{s}", "cfg": {**rc, "block": f * m_w}, "design": d, "kind": d,
             "seed": s, "ni": ni} for f in LAMS for d in ("E2", "E1") for s in FLOOR_SEEDS]


def specs_rig():
    """The decisive pairwise rig (Amendment 4 (2)) and E1's secondary cells: coupling vs the tier-2 rival, seeds 41-61."""
    rc, ni = rival_cfg(), ni_B()
    return [{"phase": "rig", "name": f"{m}-{d}-s{s}", "cfg": cfg, "design": d, "kind": d, "seed": s, "ni": ni}
            for m, cfg in (("coupling", {}), ("rival", rc)) for d in ("E2", "E1") for s in SEP_SEEDS]


def _dist(v):
    v = np.asarray(v, float)
    return {"mean": float(v.mean()), "sd": float(v.std(ddof=1)), "q": [float(x) for x in np.percentile(v, [5, 25, 50, 75, 95])]}


def _wilson(k, n):
    if n == 0:
        return [float("nan")] * 2
    p, z = k / n, 1.96
    c = (p + z * z / (2 * n)) / (1 + z * z / n)
    h = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return [float(c - h), float(c + h)]


def rig_stat(C, R, key):
    c, r = np.array([v[key] for v in C]), np.array([v[key] for v in R])
    mr, sr, mc, sdc = r.mean(), r.std(ddof=1), c.mean(), c.std(ddof=1)
    sign = np.sign(mc - mr) or 1.0
    lo, hi = mr - Z_975 * sr, mr + Z_975 * sr
    rej_r = int(np.sum((r < lo) | (r > hi)))
    rej_c = int(np.sum(sign * (c - mr) > Z_975 * sr))
    need = Z_975 * sr + Z_80 * sdc
    return {"coupling": _dist(c), "rival": _dist(r), "diff": float(mc - mr), "needed": float(need),
            "meets_rule": bool(abs(mc - mr) >= need), "type1": rej_r / len(r), "type1_ci": _wilson(rej_r, len(r)),
            "power": rej_c / len(c), "power_ci": _wilson(rej_c, len(c)), "interval": [float(lo), float(hi)]}


def _cell_status(Cc, Rc, floor_ok):
    """Amendment 6 (2) decisive order for one loss scenario; Cc, Rc: {seed: corpus}."""
    C, R = list(Cc.values()), list(Rc.values())
    cell = {k: rig_stat(C, R, k) for k in ("B_obs_T1", "B_obs_post", "P_obs", "B_lat_T1", "B_lat_post", "P_lat",
                                          "A_obs_post", "A_obs_T1", "Q7_obs_post", "Q7_obs_T1")}
    pre = {m: prerequisite([{"design": {k: v[k] for k in ("B_obs_post_std", "B_obs_post", "zpost_obs")}} for v in X])
           for m, X in (("coupling", C), ("rival", R))}
    cell["prerequisite"] = pre
    ss = sorted(set(Cc) & set(Rc))
    dT1 = np.array([Cc[s]["B_obs_T1"] - Rc[s]["B_obs_T1"] for s in ss])
    dpo = np.array([Cc[s]["B_obs_post"] - Rc[s]["B_obs_post"] for s in ss])
    cell["T1_difference_paired"] = _dist(dT1)
    cell["sim_se_diff_T1"] = float(dT1.std(ddof=1) / np.sqrt(len(dT1)))
    cell["sim_precise"] = bool(cell["sim_se_diff_T1"] <= 0.25 * max(cell["B_obs_T1"]["coupling"]["sd"], cell["B_obs_T1"]["rival"]["sd"]))
    sdr = cell["B_obs_post"]["rival"]["sd"]
    se_po = dpo.std(ddof=1) / np.sqrt(len(dpo))
    cell["post_match"] = {"diff": cell["B_obs_post"]["diff"], "tol": MATCH_TOL * sdr,
                          "paired_ci95": [float(dpo.mean() - Z_975 * se_po), float(dpo.mean() + Z_975 * se_po)],
                          "matched": bool(abs(cell["B_obs_post"]["diff"]) <= MATCH_TOL * sdr)}
    for m, X in (("coupling", C), ("rival", R)):  # Amendment 4 (1): joint pass of Delta_T1 and P
        ok = sum(all(np.sign(cell[k]["diff"] or 1) * (v[k] - cell[k]["rival"]["mean"]) > Z_975 * cell[k]["rival"]["sd"]
                     for k in ("B_obs_T1", "P_obs")) for v in X)
        cell[f"joint_pass_{m}"] = ok / len(X)
    if not all(p["weak_ok"] for p in pre.values()):
        st = "UNDETERMINED (weak denominator)"
    elif not all(p["min_ok"] and p["prec_ok"] for p in pre.values()):
        st = "UNDETERMINED (no stable immediate gain)"
    elif not cell["sim_precise"]:
        st = "UNDETERMINED (simulation precision)"
    elif not floor_ok:
        st = "BELOW FLOOR"
    elif not cell["post_match"]["matched"]:
        st = "immediate effects unmatched: persistence not isolated"
    elif cell["B_obs_T1"]["meets_rule"]:
        st = "SEPARATES"
    else:
        st = "DOES NOT SEPARATE"
    cell["status"] = st
    return cell


def energy_signflip(Cc, Rc, keys, flips=10000, seed=20261110):
    """Amendment 3 (4), secondary: energy distance between the models' joint distributions of keys, with a sign-flip
    permutation of the model labels within seed pairs; and Hotelling's T^2 on the paired differences."""
    ss = sorted(set(Cc) & set(Rc))
    X = np.array([[Cc[s][k] for k in keys] for s in ss])
    Y = np.array([[Rc[s][k] for k in keys] for s in ss])
    sd = np.vstack([X, Y]).std(0, ddof=1)
    sd[sd == 0] = 1.0
    X, Y = X / sd, Y / sd

    def ed(a, b):
        d = lambda u, v: np.sqrt(((u[:, None] - v[None]) ** 2).sum(-1)).mean()  # noqa: E731
        return 2 * d(a, b) - d(a, a) - d(b, b)
    obs = ed(X, Y)
    g = np.random.default_rng(seed)
    cnt = 0
    for _ in range(flips):
        f = g.random(len(ss)) < 0.5
        A, B_ = np.where(f[:, None], Y, X), np.where(f[:, None], X, Y)
        cnt += ed(A, B_) >= obs
    D = X - Y
    n, k = D.shape
    S = np.cov(D, rowvar=False)
    t2 = float(n * D.mean(0) @ np.linalg.pinv(S) @ D.mean(0))
    from scipy.stats import f as fdist
    fstat = (n - k) / (k * (n - 1)) * t2
    pt = float(1 - fdist.cdf(fstat, k, n - k)) if n > k else float("nan")
    pe = (cnt + 1) / (flips + 1)
    word = lambda p: "difference shown (p < .05)" if p < 0.05 else "difference not shown at 21 worlds"  # noqa: E731
    return {"energy": float(obs), "energy_p": float(pe), "energy_reading": word(pe), "hotelling_T2": t2,
            "hotelling_p": pt, "hotelling_reading": word(pt) if pt == pt else "n/a"}


VERDICTS = ("SEPARABLE (B persistence Delta_T1, Fuchs 2023 design, 44 vs 21 at follow-up)",
            "NOT-SEPARABLE-AT-REALISTIC-N",
            "NOT-SEPARABLE-AT-REALISTIC-N (immediate effects unmatched: persistence not isolated)",
            "RIVAL-NOT-FITTABLE", "INSTRUMENT FAILED (plant)", "INSTRUMENT FAILED (floor)",
            "UNDETERMINED (eligibility shortfall)", "UNDETERMINED (weak denominator)",
            "UNDETERMINED (no stable immediate gain)", "UNDETERMINED (simulation precision)",
            "UNDETERMINED (sensitive to attrition)")  # Amendment 7 (3): the only strings a verdict can take


def report_rig():
    st_r, _ = rival_status()  # raises if the tier-2 refit is incomplete: no verdict
    out = {"rival": st_r}
    if st_r == "NOT-FITTABLE":
        out["verdict"] = "RIVAL-NOT-FITTABLE"
        (OUT / "rig.json").write_text(json.dumps(out, indent=1) + "\n")
        print("VERDICT:", out["verdict"])
        return
    by = {}
    for f in sorted((RUNS / "rig").glob("*.json")):
        r = json.loads(f.read_text())
        m, d, s_ = f.stem.split("-")
        by.setdefault((m, d), {})[int(s_[1:])] = r
    fl = json.loads((OUT / "floorE.json").read_text()) if (OUT / "floorE.json").exists() else {}
    for d in ("E2", "E1"):
        C, R = by.get(("coupling", d), {}), by.get(("rival", d), {})
        if len(C) < 21 or len(R) < 21:
            out[d] = {"status": "INCOMPLETE", "worlds": [len(C), len(R)]}
            continue
        if any(not v["valid"] for v in list(C.values()) + list(R.values())):
            out[d] = {"status": "INVALID (eligibility shortfall)"}
            continue
        fd = fl.get(d, {})
        gate = floor_gate(fd)
        if gate == "REFUSE":
            out[d] = {"status": "FLOOR INCOMPLETE"}
            continue
        if gate == "INVALID":
            out[d] = {"status": "INVALID (eligibility shortfall)"}
            continue
        floor_ok = gate
        rnd = _cell_status({k: v["corpus"] for k, v in C.items()}, {k: v["corpus"] for k, v in R.items()}, floor_ok)
        att = _cell_status({k: v["corpus_attr"] for k, v in C.items()}, {k: v["corpus_attr"] for k, v in R.items()}, floor_ok)
        st = rnd["status"]
        if (rnd["status"] == "SEPARATES") != (att["status"] == "SEPARATES"):  # Amendment 7 (4): either direction
            st = "sensitive to attrition"
        sec = energy_signflip({k: v["corpus"] for k, v in C.items()}, {k: v["corpus"] for k, v in R.items()},
                              ("P_obs", "A_obs_post", "A_obs_T1"))
        out[d] = {"random_loss": rnd, "outcome_dependent_loss": att, "status": st, "counted": d == "E2",
                  "floor_truth_rises": fd.get("truth_rises"), "secondary_joint_3vector": sec}
    e2 = out.get("E2", {}).get("status", "INCOMPLETE")
    if e2 in ("INCOMPLETE", "FLOOR INCOMPLETE"):
        (OUT / "rig.json").write_text(json.dumps({**out, "verdict": None}, indent=1, default=float) + "\n")
        raise SystemExit(f"E2 cell {e2}: no verdict written")
    vmap = {"SEPARATES": VERDICTS[0], "DOES NOT SEPARATE": VERDICTS[1],
            "immediate effects unmatched: persistence not isolated": VERDICTS[2],
            "INVALID (eligibility shortfall)": "UNDETERMINED (eligibility shortfall)",
            "sensitive to attrition": "UNDETERMINED (sensitive to attrition)",
            "BELOW FLOOR": "INSTRUMENT FAILED (plant)" if out["E2"].get("floor_truth_rises") is False else "INSTRUMENT FAILED (floor)"}
    v = vmap.get(e2, e2)
    assert v in VERDICTS, f"unregistered verdict string: {v}"
    out["verdict"] = v
    (OUT / "rig.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({d: {"status": c.get("status"), **({sc: {"status": c[sc]["status"], "post_match": c[sc]["post_match"],
                                                             **{k: {q: c[sc][k][q] for q in ("diff", "needed", "meets_rule", "type1", "power")}
                                                                for k in ("B_obs_T1", "B_obs_post")}}
                                                        for sc in ("random_loss", "outcome_dependent_loss")} if "random_loss" in c else {})}
                      for d, c in out.items() if d not in ("verdict", "rival")}, indent=1), "\nVERDICT:", out["verdict"])


def floor_cell(by, d):
    """Amendment 8: one design's floor from {(plant, design): {seed: run}}. States: INCOMPLETE (any plant lacks one of
    the 10 FLOOR_SEEDS), INVALID (eligibility shortfall in any world), else complete with floor_pass True/False."""
    have = {f: set(by.get((f"x{f}", d), {})) for f in LAMS}
    missing = {str(f): sorted(set(FLOOR_SEEDS) - have[f]) for f in LAMS if set(FLOOR_SEEDS) - have[f]}
    if missing:
        return {"status": "INCOMPLETE", "floor_pass": None, "missing_seeds": missing}
    X = {f: {s_: by[(f"x{f}", d)][s_] for s_ in FLOOR_SEEDS} for f in LAMS}
    if any(not v["valid"] for f in LAMS for v in X[f].values()):
        return {"status": "INVALID (eligibility shortfall)", "floor_pass": None}
    truth = [float(np.mean([v["all"]["P_lat"] for v in X[f].values()])) for f in LAMS]
    cell = {"status": "COMPLETE", "truth_P_lat_all": dict(zip(map(str, LAMS), truth)), "truth_rises": bool(all(np.diff(truth) > 0))}
    for key in ("B_obs_T1", "P_obs"):
        ms = [float(np.mean([v["corpus"][key] for v in X[f].values()])) for f in LAMS]
        cell[key] = {"means": dict(zip(map(str, LAMS), ms)), "rises": bool(all(np.diff(ms) > 0))}
    top = rig_stat([v["corpus"] for v in X[2].values()], [v["corpus"] for v in X[0].values()], "B_obs_T1")
    cell["x2_vs_x0_B_obs_T1"] = top
    pre = {f"x{f}": prerequisite([{"design": {k: v["corpus"][k] for k in ("B_obs_post_std", "B_obs_post", "zpost_obs")}}
                                  for v in X[f].values()]) for f in (0, 2)}
    cell["prerequisite"] = pre
    cell["floor_pass"] = bool(cell["truth_rises"] and cell["B_obs_T1"]["rises"] and cell["P_obs"]["rises"] and top["meets_rule"]
                              and all(p["min_ok"] and p["prec_ok"] and p["weak_ok"] for p in pre.values()))
    return cell


def floor_gate(fd):
    """Amendment 8: what the rig does with a design's floor record. 'REFUSE' (missing, or not all 10 seeds per plant:
    no verdict, non-zero exit), 'INVALID' (eligibility shortfall), True (complete, passes), False (complete, fails)."""
    if not fd or fd.get("status") == "INCOMPLETE" or fd.get("status") is None:
        return "REFUSE"
    if fd["status"].startswith("INVALID"):
        return "INVALID"
    return bool(fd["floor_pass"])


def report_floorE():
    by = {}
    for f in sorted((RUNS / "floorE").glob("*.json")):
        r = json.loads(f.read_text())
        x, d, s_ = f.stem.split("-")
        by.setdefault((x, d), {})[int(s_[1:])] = r
    out = {d: floor_cell(by, d) for d in ("E2", "E1")}
    (OUT / "floorE.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({d: {k: c[k] for k in c if k in ("floor_pass", "truth_P_lat_all", "truth_rises", "status", "missing_seeds")}
                      for d, c in out.items()}, indent=1))


def selftest():
    """Amendment 7 (1): each entry point dispatches to the amendment code path (no world is built)."""
    import types
    mod = sys.modules[__name__]
    assert mod.trial is trial and trial.__code__ is not _trial_basic.__code__, "trial is not the dispatcher"
    seen = []
    orig = mod.trial_design
    mod.trial_design = lambda spec: seen.append(spec["design"]) or {"design": spec["design"]}
    try:
        assert trial({"design": "E2"}) == {"design": "E2"} and seen == ["E2"], "design spec did not reach trial_design"
    finally:
        mod.trial_design = orig
    for name in ("specs_rig", "specs_floorE", "report_rig", "report_floorE", "specs_floor", "specs_sep"):
        assert isinstance(globals().get(name), types.FunctionType), name
    import inspect as _i
    assert "trial_design" in _i.getsource(trial), "dispatcher does not call trial_design"
    assert all(v in VERDICTS for v in VERDICTS) and len(set(VERDICTS)) == len(VERDICTS)
    # Amendment 8: synthetic floors in each state
    g = np.random.default_rng(0)

    def fake(f, s_, valid=True):
        c = {k: float(g.normal(0.05 * f + 0.1, 0.01)) for k in ("B_obs_T1", "P_obs")}
        c.update({"B_obs_post": float(g.normal(1.0, 0.05)), "B_obs_post_std": 0.5, "zpost_obs": 5.0})
        return {"valid": valid, "all": {"P_lat": 0.1 * f}, "corpus": c}
    full = {(f"x{f}", "E2"): {s_: fake(f, s_) for s_ in FLOOR_SEEDS} for f in LAMS}
    short = {k: dict(list(v.items())[:9]) if k[0] == "x2" else v for k, v in full.items()}
    bad = {k: {s_: {**r, "valid": s_ != 22} for s_, r in v.items()} for k, v in full.items()}
    flat = {k: {s_: {**r, "all": {"P_lat": 0.3}} for s_, r in v.items()} for k, v in full.items()}
    c_full, c_short, c_bad, c_flat = (floor_cell(x, "E2") for x in (full, short, bad, flat))
    assert c_short["status"] == "INCOMPLETE" and floor_gate(c_short) == "REFUSE"
    assert floor_gate({}) == "REFUSE"
    assert c_bad["status"].startswith("INVALID") and floor_gate(c_bad) == "INVALID"
    assert c_full["status"] == "COMPLETE" and floor_gate(c_full) is c_full["floor_pass"]
    assert c_flat["status"] == "COMPLETE" and c_flat["truth_rises"] is False and floor_gate(c_flat) is False
    print("selftest PASS: job/run/report reach the amendment code; trial routes design specs to trial_design; "
          "floor states INCOMPLETE->REFUSE, INVALID->INVALID, complete pass/fail -> bool")


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "job":
        job(json.loads(sys.argv[2]))
    elif cmd == "checks":
        checks()
    elif cmd == "selftest":
        selftest()
    elif cmd == "run":
        run_jobs(globals()[f"specs_{sys.argv[2]}"]())
    elif cmd == "report":
        globals()[f"report_{sys.argv[2]}"]()
    else:
        raise SystemExit(f"unknown command {cmd}")
