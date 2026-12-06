"""
Known answers (fix-queue rows 18, 29, 30): finish row 30's memory component, test row 18's fix, and run a battery of
designs with a published known answer, known null or known harm on a CLONE of the simulator. DEVELOPMENT EVIDENCE ON
SPENT SEEDS AND SPENT TARGETS: nothing here is a flight result, a registration or a calibration, and no constant
is adopted. This docstring is the pre-registration; it was committed before any run.

PINNED FILES ARE NOT EDITED. The machinery is row30_restudy.py's (imported, not copied): `setup` copies the files the
jobs load from `git show HEAD:<path>` into head/ (untouched) and edit/ (row 30's EDITS, then this script's KA_EDITS,
each an exact-anchor replacement asserted to match once); every job asserts its world, evaluate, workarounds and
patterns modules came from the tree it asked for. Every new flag defaults to off, and off is the HEAD code path.
`patch` writes diag/known_answers_fix.patch = diff head/ edit/ (row 30's edits included, so it applies to HEAD alone).
Scratch: $KA_SCRATCH (default shared/paths scratch_root()/kab), per-job JSON deleted after collation. One worker
process at nice 10, one thread. Seeds: spent only (0-31 less 12), asserted; N 400 for readouts, 1500 for targets.

NEW CLONE EDITS (KA_EDITS; off = HEAD):
  R30_KAPPA (world.py, default 0.0): with R30_LAB_DAYS > 0, a share R30_KAPPA of restudy's component gain is durable and
      1 - R30_KAPPA is labile (row 30's store: e-folding R30_LAB_DAYS, made durable by a later recalled success).
      R30_KAPPA 0 is row 30's S2; R30_KAPPA 1 is no labile store (checked bit for bit, floor F1b).
  R18_FB (world.py, default False): attempt() passes feedback=True to update_stability, so a failed retrieval followed
      by the answer is restudied (v7k's own rule: stability at least FB_S x S0, FB_S = 1, above a study's STUDY_FRAC
      x S0 = .2). World practice gives the answer after every attempt (correct_error and the fact paradigm's FEEDBACK
      already assume it), so this is the code doing what v7k's spec says (PLAYBOOK level 4).
  R30_RESTUDY_TIME (evaluate.py, default False): each restudy pass logs a time, attempt()'s RT_BASE x its rush factor
      0.6 + 0.4 sigmoid(1.5 + tau), with no random draw (time enters no learning in these designs: none has a budget).

PART 1a. RESTUDY KEEPS PART OF ITS GAIN. Row 30's S2 made all of restudy's gain labile (e-folding 1 day). Here a share
kappa is durable. THE RULE FOR KAPPA (written before any run; judgement in the mapping, published numbers in the
value): kappa = the restudy arm's one-week retention relative to the testing arm's in Roediger & Karpicke 2006
Experiment 1 (10.1111/j.1467-9280.2006.01693.x; restudy 81% at 5 min and 42% at 1 week, testing 75% and 56%; numbers as
the learning-wiki claim page `retrieval-practice-improves-retention` gives them, which a model wrote):
    kappa = (42 / 81) / (56 / 75) = 0.694.
  Read as: restudied material keeps 69% as much of itself over a week as tested material does. The model's retrieval
  gain is durable (KC_HALF 195 d), so this share is applied to restudy's gain. Applying it to the gain only, not to the
  lesson's part, is the judgement, and it is generous to restudy. Bracket: the same ratio at 2 days,
  (54 / 81) / (68 / 75) = 0.735, and row 30's kappa 0. Rowland 2014 (10.1037/a0037559, g .50; .69 at delays of a day
  or more) and Adesope et al. 2017 (10.3102/0034654316689306, g .51) give the size the result is judged against; they
  print no restudy-only retention, so they cannot set kappa.
  The design faults are fixed on the clone evaluator in the same variant: E1 (no quitting in the design's practice
  blocks: R&K's participants all completed), E2 (restudy pays retrieval's effort and fatigue weight) and
  R30_RESTUDY_TIME (restudy takes time).
READOUT: row 30's, unchanged (R.readout): RK = design (a)'s massed retrieval and massed restudy arms checked the same
day (end_day 0) and 2, 7 and 30 days later; A = design (a) unchanged (30-day difference). D = restudy minus retrieval;
seeds 0-5, N 400; sign at 2 seed SE; g = D / pooled within-seed learner SD.
VERDICTS (fixed here): row 30's sign-pattern strings (R.readout's "SIGN PATTERN MET" etc.); SIZE: "SIZE NEAR .5 AT 1
WEEK" if RK g at 7 days is in [-.8, -.25] (testing ahead by .25-.8 SD), else "SIZE NOT NEAR .5 AT 1 WEEK". Part 1a's
answer is the verdict of K69 (kappa .694 + E1 + E2 + time). K74, K0 and K69_world (kappa .694 with no design fix) are
brackets and are reported, not judged.

PART 1b. ROW 18 AND THE SIDE FINDING. R18 = R18_FB on and SP_FAIL 1.0 (a failed first-of-day retrieval no longer
shrinks the half-life: a failure followed by the answer acts at least as a study, which leaves the half-life alone;
Kornell, Hays & Bjork 2009, 10.1037/a0015729; Rowland 2014's feedback moderator, g .73 with against .39 without).
Parts: R18fb (R18_FB only), SPF1 (SP_FAIL 1 only). Rival form: R18m = R18_FB + the existing M1F switch (a failure with a
gain lengthens the half-life by EPS_F of a success's spacing gain; world.py default off). Combined: K69_R18.
Reported for each: the paired change in RK D(7), D(30) and A D(30) against its reference (base for R18, R18fb, SPF1,
R18m; K69 for K69_R18), per-seed, with 2 SE; and the retrieval arm's practice accuracy. VERDICTS: "HELPS" (D(7) more
negative by > 2 SE: testing further ahead), "HURTS" (less negative by > 2 SE), "NO CLEAR EFFECT". Combined: "R18
KEEPS THE SIGN PATTERN" if K69_R18 meets it whenever K69 does (or "R18 BREAKS THE SIGN PATTERN"); when K69 fails it,
the change is reported only.

FLOORS (no Part 1 number is read unless they pass):
  F0  null: with every flag off, edit/ reproduces head/ bit for bit (sha of the full per-learner record) on the Part 1
      readout job and on the battery job, seed 0.
  F1a planted crossover: kappa 0, R30_LAB_DAYS .05, + E1 + E2 + time: must read D(0) "+", D(7) "-", D(30) "-",
      A D(30) "-" (as row 30's plant, now with the design fixes; seeds 0-5, then 0-11 and 13 once if only power fails).
  F1b kappa 1 with R30_LAB_DAYS 1 reproduces flags-off bit for bit (seed 0): kappa's arithmetic is the identity at 1.
  F2  R18 plant: R18_FB on with FB_S 20 and SP_FAIL 2.0. It must move (i) RK's massed retrieval practice accuracy up
      by more than 2 SE (the item-memory channel inside one session) and (ii) design A's spaced-retrieval arm at 30
      days up by more than 2 SE (the half-life channel across days), each paired against base. If either fails:
      "R18 FLOOR FAIL: that channel not read" (Part 1b reports the other channel only).

TARGETS (any world-side candidate offered as a fix; row 30's step 4, reused: R.target_job / R.le_job). The 33 C2 rows
(23 patterns.py keys by emulator_v2.narrow, 10 explore_selfconcept keys), config C2 (R5 + H), N 1500, seeds 0-3, head/
against edit/ with the fix; per key the change and the head seed SD; keys moving by more than one seed SD listed with
their direction against their band (targets.yaml, read only). Run for R18 and for the combined world fix
(R30_LAB_DAYS 1, kappa .694, R18): kappa alone touches only restudy() (row 30: the 33 bit-identical under S2), so it
gets LE_d only. LE_d (report-only, Pan & Rickard 2018, 10.1037/bul0000151, d [sealed]) for each.

PART 2. THE KNOWN-ANSWER BATTERY (row 29). Each design is written as an evaluator spec (population as design (a):
ages 8-11, school maths, class-led; compile.py places it at year 2 school day 181 on components ahead of the
curriculum) and run arm by arm with evaluate.run_arm on branches of one warm world per seed. Seeds 0-5, N 400. Each
contrast is "arm X minus arm Y" on one check; sign at 2 seed SE; g as above. Expected signs and size bands below were
written from the sources before any run; every DOI was checked against Crossref (title, first author) on 16 Nov 2026.
Where a number is quoted from a learning-wiki claim page, that page is model-written (status review).

 B1 testing effect (R&K 2006; Rowland 2014; Adesope 2017). Lesson; 12 retrieval vs 12 restudy per skill, one session,
    2 skills; checks same day, 2 and 7 days. Contrast retrieval - restudy at 7 d: expected "+", size band g in
    [.25, .8]. Same day: "-" or "0" (reported).
 B2 spacing, equal dose (Rohrer & Taylor 2007, 10.1007/s11251-007-9015-8: 2 + 2 problems a week apart 74% vs 4
    massed 49% one week later; Cepeda et al. 2006, 10.1037/0033-2909.132.3.354). Lesson day 0 in every arm; spaced:
    2 per skill on day 0 and 2 on day 7; heavy massed: 4 per skill on day 7; checks at day 7 (end), 7 and 28 days
    after. Contrast spaced - heavy massed at delayed 7: expected "+", band g in [.4, 1.5] (judgement: R&T print
    percentages, not d).
 B3 extra massed practice, a known null (same study and design as B2: 4 vs 2 massed problems, 49% vs 46%, p .8).
    Light massed: 2 per skill on day 7. Contrast heavy massed - light massed at delayed 7: expected null, |g| <= .2
    (band judgement: n 60, so the study rules out only large effects; .2 is "small" and the battery's null rule).
 B4 expanding vs uniform retrieval schedule, a known null (Latimier et al. 2021, 10.1007/s10648-020-09572-8:
    g = .034). 3 retrieval per skill per session; expanding days [0, 1, 4, 14], uniform [0, 5, 9, 14]; checks day 14,
    7 and 30 days after. Contrast expanding - uniform at delayed 30: expected null, |g| <= .2.
 B5 interleaving with spacing held equal, in the model's own age band (Taylor & Rohrer 2010, 10.1002/acp.1598:
    fourth graders, 77% vs 38% next day, d 1.21). 3 skills, confusable; lesson day 0; 4 per skill on days 0 and 7,
    blocked vs interleaved; check on day 8 (the next day) and 7 days after. Contrast interleaved - blocked at the day-8
    check: expected "+", band g in [.4, 2.0].
 B6 worked examples for novices, expertise reversal (Sweller & Cooper 1985, 10.1207/s1532690xci0201_3; Kalyuga et
    al. 2003, 10.1207/S15326985EP3801_4). Lesson day 0; 4 per skill on days 0-3, problem solving vs worked examples
    (assist share 1.0); checks day 3, 7 days after. Contrasts worked - problem at delayed 7: in the bottom prior tercile
    expected "+"; the top tercile's difference minus the bottom's expected "-" (the reversal: guidance helps novices
    more). Both must hold to pass.
 B7 pretesting (Richland, Kornell & Kao 2009, 10.1037/a0016496: a pretest at floor before reading beats extra study
    time, i3 on the wiki page). Pretest arm: 3 retrieval per skill, then the lesson, day 0; extended-study arm: the
    lesson, then 3 restudy per skill, day 0; checks day 0 and 7 days after. Contrast pretest - extended study at delayed
    7: expected "+".
 B8 productive failure reverses at ages 8-11, a known harm (Sinha & Kapur 2021, 10.3102/00346543211019105: problem
    solving before instruction g .36 overall, reversed for second to fifth graders). PS-I: 3 retrieval per skill, the
    lesson, 3 more; I-PS: the lesson, 6 per skill; day 0; checks day 0 and 7 days after. Contrast PS-I - I-PS at delayed
    7: expected "-" or "0" (a "+" fails).
 B9 interleaving for word lists, a known harm (Brunmair & Richter 2019, 10.1037/bul0000209: words g -.39, blocking
    better). The fact engine (content_type word_lists), blocked vs interleaved, 3 sessions [0, 1, 2] of 3 rounds;
    checks day 2 and 7 days after. Contrast interleaved - blocked at delayed 7: expected "-".
 Not run (not expressible: holes): feedback timing and no-feedback (#5, #18; `no-feedback-off`, `no-feedback-timing`),
 the same-item vs new-item check (#29), planning prompts (#8).
VERDICT PER CONTRAST (fixed here): directional "+": PASS if sign "+", else "FAIL (sign -)" or "FAIL (no effect)". "-"
or "0": PASS unless sign "+". Null: PASS if |g| <= .2; "FAIL (effect |g| > .2)" otherwise; a null PASS whose 2 seed SE in
g units exceeds .2 is "UNDECIDABLE" (the floor cannot see a .2 effect). B6 passes only if both its parts pass. Size
bands are secondary: "in band" / "out of band".
CONFIGURATIONS: C0 = HEAD code at default constants (the evaluator as it is); C0q = C0 with E1 (no quitting: the
published dose delivered); C1 = the Part 1 fixes (R30_LAB_DAYS 1, kappa .694, R18_FB, SP_FAIL 1; harness E2 and
restudy time); C1q = C1 with E1. A design's verdict is read on C0 ("at default constants") and C1 ("with the fixes");
C0q and C1q are the harness test for quitting, the first triage step below. B9 runs once (the fact engine touches none
of the fixes: run_facts calls neither attempt() nor restudy()).
BATTERY FLOOR: F0's battery identity, plus F3: with the F1a plant (kappa 0, R30_LAB_DAYS .05) on C0q, B1's contrast at 7
days must read "+". If not: "BATTERY FLOOR FAIL: NOT READ".
TRIAGE OF EACH FAIL (PLAYBOOK section 1, cheapest first, stopping at the first level that explains it): (1) target:
re-read the source's design against the spec (was the published contrast the one run?); (2) harness: C0q vs C0
(quitting carries the result), whether the check reads what the source measured (cued or not, item or component),
whether the lever reaches attempt() at all; (3) arithmetic: recompute from the per-seed records; (4) code: does the
lever reach the world as levers.yaml says; (5-6) parameter or form: on the clone, the mechanism's own switch from
levers.yaml `worlds` (no_discrimination, space_off, no_load, no_known, no_retrieval_bonus, sp_g2_low/high,
kc_half_short/long), one at a time on C0, seeds 0-5; a switch that moves the contrast by more than 2 SE of the paired
change is the carrier; a fail no setting of the mechanism's constants can reverse is a form miss; (7) theory where the
source names a mechanism the model lacks (e.g. pretest potentiation). Ablations are exploratory and labelled so.

    python3 diag/known_answers.py setup              # head/ and edit/ trees
    python3 diag/known_answers.py floor              # F0, F1a, F1b, F2, F3 -> out/known-answers/floor.json
    python3 diag/known_answers.py part1              # Part 1 readout jobs -> out/known-answers/part1.json
    python3 diag/known_answers.py battery [configs]  # battery jobs -> out/known-answers/battery.json
    python3 diag/known_answers.py ablate <cfg> <world>...  # exploratory switch ablations on the battery
    python3 diag/known_answers.py targets <fix>      # 33 C2 keys + LE_d -> out/known-answers/targets-<fix>.json
    python3 diag/known_answers.py patch              # diag/known_answers_fix.patch
    python3 diag/known_answers.py report             # out/known-answers/uncertainty.json (amendment below)
    python3 diag/known_answers.py reread             # out/known-answers/source-amendment.json (source amendment)
    python3 diag/known_answers.py b9                 # row 57: B9 at HEAD -> out/known-answers/b9.json (after setup)
    python3 diag/known_answers.py reread175          # source amendment 2's re-read -> out/known-answers/source-amendment-2.json
    python3 diag/known_answers.py jfsens             # its (6): joint_fit sensitivity -> out/known-answers/row175-joint-fit-sensitivity.json

REPORTING AMENDMENT (16 Nov, added after the floors passed and while Part 1 ran, before any Part 1 or battery number
was read; PLAYBOOK section 12.5). The verdict strings above stay; they are reported beside, not instead of, an
uncertainty for each result. Per contrast (and for Part 1, RK at 7 days): the observed D and g with a 95% interval
(t with n_seeds - 1 df over the per-seed values); P(expected sign) = the t probability that the mean has the expected
sign (for a null, P(|g| <= .2) from the same t); and the distance from the published size,
z = (g_obs - g_pub) / sqrt(spread_pub^2 + widen^2 + se_g^2), where spread_pub is the published estimate's spread and
widen a judgement widening for the age and context mismatch (PUBLISHED below, every value labelled). A contrast whose
source prints no size gets the sign probability only. A judgement fix (kappa, the 1-day fade, R18) is a candidate with
a wide prior, not adopted or refused: for it the report gives how far it moves |z| (the gap) and its side effects.

SOURCE AMENDMENT (16 Nov 2026, fix-queue rows 82, 85 and 83 as one amendment; brief: the advice-impact ranking's week-1
clone queue, out/audit/advice-impact-ranking-2026-11-16.md, approved by David 16 Nov). Written and committed BEFORE any
committed result was re-read against the new values and before row 56's arm was rerun. The sizes below were read from the
primary papers (diag/SOURCE-CHECKS.md, which gives each page); the learning-wiki numbers they replace were leads, not
sources (CLAUDE.md). The verdict strings, the bands, the sign rules, P(expected) and W are unchanged; only the published
size and spread that z is measured against change, so z, Z = sum |z| over B1-B5, and every rule built on them move.
  B2 (row 82). Rohrer & Taylor 2007 (10.1007/s11251-007-9015-8) Exp 1, p. 489, Fig. 2: spacers 74% (SE 8%), massers 49%
     (SE 10%) one week later; F(2, 57) = 3.59, so 60 analysed in three groups whose sizes are not printed. With 20 a group
     SD = SE x sqrt(20); d = .25 / pooled SD, computed in the code from those printed values (_rt2007_d: d .617, SE .324;
     .59-.65 for group sizes 18-22, SOURCE-CHECKS). PUBLISHED B2 = (d, SE of d, widening .25 kept). The .80 it replaces
     assumed a percentage SD near .3. Amendment 3a's "wiki-sourced, unverified" doubling of B2's spread in the rival
     screen's size check (diag/missing_switches.py) is dropped there in the same commit, for any later run; amend3.json
     keeps what was recorded (no Amendment 3 verdict depends on it: v7f's B2 floor failed on sign, fix-queue row 82).
     B2's band (0.4, 1.5) is not changed here: it contains .62, but its upper end came from other designs (Cepeda et al.
     2008's pooled d 1.1, R&T Exp 2), so its review is left open (SOURCE-CHECKS "The B2 band").
  B1 (row 85). Rowland 2014 (10.1037/a0037559), Table 1, p. 13 (online-first PDF): g .69 [.56, .81], k 56, at retention
     intervals of at least one day. B1 reads its contrast at 7 days, so this delay-matched estimate replaces the pooled .50
     (p. 12). Spread = the CI's half-width / 1.96 (computed: .064). The widening .25 for adults and prose against ages 8-11
     maths is kept (judgement). The pooled .50 (spread .15, widening .25, as before) is carried in PUBLISHED_SENS and
     reported beside B1 as a sensitivity: it decides nothing.
  B5 (row 84 closed with no change; basis text only). Taylor & Rohrer 2010 (10.1002/acp.1598): d 1.21 verified (p. 842,
     Fig. 2A); 24 fourth graders aged 10-11 (p. 840); test one day later. SE of d about .44; the spread .45 is kept. The
     dissertation's "fifth graders" and d 1.11 are not the published record.
  B3, B4, B9 unchanged (B4 and B9 verified, SOURCE-CHECKS).
  PUBLISHED_A0 keeps the values as registered before this amendment. diag/joint_fit.py's Amendment 2 registered
     .50 and .80 as its primary and the corrected values as its sensitivity (its SENS_PUB); so that a joint-fit run keeps
     its own registration, a process whose entry script is joint_fit.py reads PUBLISHED_A0 (A0_READERS below; a notice is
     printed to stderr). Every other reader gets the amended values.
  ROW 83 (the potentiation constant) is diag/vbc_55_57.py's: its amendment and rerun are in that file's docstring.
ROW 57 (16 Nov 2026, diag/vbc_57.patch applied to evaluator/compile.py, on by default): the fact engine never reads a
  phase's order, so B9's arms were one run and read "exactly 0, FAIL" with no hole. The B9 plan now carries the hole
  `order-not-read-by-fact-engine`, and the battery reads B9 as NOT EXPRESSIBLE (no sign, P or z; it leaves the totals),
  with its next action, fix-queue row 100's order mechanism. B9's verdict string list gains "NOT EXPRESSIBLE".
RE-READ (`python3 diag/known_answers.py reread`, fixed here, no simulation): from the committed records only:
  out/known-answers/{battery,uncertainty}.json, out/g9/report.json, out/g9-f1/report.json, out/vbc-55-57/report.json,
  out/rival-screen/{screen,amend3}.json. FLOOR: for each file, every stored z_from_published (and z_base/z_rival) is
  first recomputed with PUBLISHED_A0 from the stored g and se_g (se_g recovered from g_95 with t at n - 1 df where it is
  not stored) and must match to 1e-6; a file that fails is NOT READ. Then, with PUBLISHED: z for B1 and B2 (and row 30's
  RK at 7 days, oriented from B1); Z per configuration; each file's own Z rules re-applied with W as committed: the gap
  verdicts (g9, g9-f1, vbc-55-57: "NARROWS"/"WIDENS"/"MIXED" against the same reference), b1_verdict (g9-f1, vbc-55-57),
  g9-f1's recommended variant (lowest Z among variants with no held-out check moving away, W as tie-break); the rival
  screen's KA-TOWARD / KA-AWAY flags for B1 and B2 (rival_screen.ka_compare's rule: change clear at 3 SE and |z| moving
  by >= .5); missing_switches' B2 size verdict for v7f (its judge_from_summary rule, spread sqrt(spread^2 + widen^2), no
  doubling). B1 is also re-read at the pooled .50 (PUBLISHED_SENS) beside it. Output out/known-answers/
  source-amendment.json: every changed z with g, se_g and the sign of the change, and every verdict that changes, old
  and new. joint_fit's outputs are not re-read (its registration keeps A0; another session runs it).

SOURCE AMENDMENT 2 (17 Nov 2026, fix-queue row 175, approved by David; with the 17 Nov source checks of rows 176, 193,
194, 196 and Kalyuga et al. 2003 and 2001, diag/SOURCE-CHECKS.md). Written and committed ALONE, before any committed
result was re-read against the values below. No simulation is run for it: published sizes enter only scoring. The
verdict strings, the sign rules, the bands, P(expected), W, REPORTED_ONLY and SPECS are unchanged; Z stays sum |z| over
B1-B5 exactly as registered.
  ONE SOURCE OF TRUTH. PUBLISHED and PUBLISHED_SENS are built at import from ontology/claims.yaml: each entry is a
     claim's `used_by` known-answer entry (table PUBLISHED or PUBLISHED_SENS) giving size, spread, widening and basis,
     oriented as the contrast. Where the entry says `size_source: claim` or `spread_source: claim` the code takes the
     claim's own value recomputed UNROUNDED from its printed inputs (ontology/check.py's `computed_from` rules), so a
     printed, rounded value is never carried into arithmetic; the entry's printed `size`/`spread` must agree with it
     to the precision printed. The in-memory structure is unchanged (contrast -> (size, spread, widening, basis)), so
     every caller works as before. B1 and B2 are bit-identical to the 16 Nov values (_B1_SE, _B2_D, _B2_SE are the
     same computations; the code asserts the equality). PUBLISHED_A0 stays a literal here, untouched: it is
     joint_fit.py's registered record (A0_READERS unchanged). `python3 ontology/check.py --strict` guards the link and
     must pass with 0 differences, except entries naming PUBLISHED_A0, which it exempts by name.
  B3 (row 175; Rohrer & Taylor 2007 Exp 1, p. 489, Fig. 2: massers 49% (SE 10%), light massers 46% (SE 7%), p .8):
     d and its SE computed from the printed SEs by the B2 rule (_rt2007_d's: 20 a group): d .078, spread .316 (the SE
     of d), widening .25 kept. Replaces .10 and .26, which predated the check.
  B4 (Latimier et al. 2021, Table 3, p. 974): spread .06, the paper's printed SE, replacing the judgement .10. Size
     .034 and widening .25 unchanged.
  B9 (Brunmair & Richter 2019, Table 2, p. 1043): spread = the 95% CI's half-width / 1.96 (unrounded, .128), replacing
     the judgement .15. Size -.39 and widening .30 unchanged. B9 stays NOT EXPRESSIBLE (row 100), so no B9 z is read.
  B1 SENSITIVITY (PUBLISHED_SENS; Rowland 2014, p. 12): the pooled g .50 with spread = its CI's half-width / 1.96
     (unrounded, .041), replacing the judgement .15. The .15 pooled R&K's paired d .83 with between-groups g (row 175
     (b): mixed scales). Widening .25 unchanged. It is reported beside B1 and decides nothing, as before.
  B1_0d (reported only, as before). Its expectation '-or0' now rests on Roediger & Karpicke 2006 Exp 1 (doi
     10.1111/j.1467-9280.2006.01693.x, p. 251; checked 17 Nov): at 5 minutes restudy beat ONE free-recall test WITHOUT
     FEEDBACK, 81% vs 75%, paired d .52. The pooled same-day estimates (Rowland 2014 g .41, Table 1; Adesope et al. 2017
     g .56, Table 4) include designs with feedback and point the other way, so they are not its basis. The expectation
     applies to retrieval without feedback. The simulator's B1 retrieval arm is not that condition: at HEAD defaults the
     item-memory path gives no feedback (update_stability without feedback), but a failed attempt still teaches the
     component (FAIL_LEARN, "feedback still teaches") and the shown answer raises familiarity; with R18_FB on (C1, C1q)
     the item path gets feedback too. So '-or0' is kept, B1_0d stays reported only, and its PASS or FAIL is read as
     evidence on no configuration until the evaluator has a no-feedback retrieval arm (a new fix-queue row).
  B8 (wording; Sinha & Kapur 2021, Table 4, p. 777; checked 17 Nov). '-or0' stands as a SIGN. B8 is not "a known
     harm": at grades 2-5 the paper gives g -.09 (k 25; its printed bracket [-.92, -.16] excludes the point, so it is
     not a CI), small, from low-fidelity designs (mean fidelity 56.9%, p. 786), on conceptual and transfer outcomes,
     while B8 checks all items at 7 days. Read: "no benefit, or a small cost, at grades 2-5". No size is given to B8.
  B6 SIZED (Kalyuga, Chandler, Tuovinen & Sweller 2001, J Educ Psychol 93(3), 579-588, doi 10.1037/0022-0663.93.3.579,
     Tables 1-2, pp. 583-586; checked 17 Nov from page images). ds from the printed means and SDs (pooled SD), 12 a
     group: Exp 1 (novices) stage 1 +.609, stage 2 +.970, stage 3 +.239; Exp 2 (the same apprentices, experienced)
     stage 1 -.293, stage 2 -.937. SE of one stage's d about .42.
     B6_novice (worked - problem, bottom prior tercile): size = the mean of Exp 1 stages 1 and 2 (the two novice
       stages before the advantage fades), unrounded .789; spread .42 (one stage's SE: the stages share learners, so
       averaging is not credited); widening .50 (judgement, wide: adult apprentices on technical procedures, n 12,
       tests in the same session as instruction, against ages 8-11 maths checked at 7 days).
     B6_reversal (the top tercile's difference minus the bottom's): size = Exp 2 stage 2 minus the B6_novice size,
       unrounded -1.726; spread = sqrt(.42^2 + .42^2) = .594 (the two treated as independent, a judgement); widening
       .75 (judgement, wider still: the simulator's prior terciles within one class span far less expertise than a
       training programme's stages, so its reversal is expected smaller than the published one on that ground alone).
     B6 checks at 7 days (delayed_7); Kalyuga et al. 2001 and Sweller & Cooper 1985 tested in the same session, and
     Sweller & Cooper only on similar problems. Kalyuga et al. 2003 (narrative review, p. 27) supports the reversal's
     sign and gives no size. With a size, unc() reports z for B6_novice and B6_reversal beside their verdicts; they do
     NOT enter Z (Z stays B1-B5), and the B6 PASS/FAIL rule is unchanged. A consequence for any later run of
     rival_screen.ka_compare (and readers that reuse it): B6's KA-TOWARD/KA-AWAY flags use the z rule (|z| moves by
     >= .5 with the change clear at 3 SE) in place of the P(expected) rule, as for every sized contrast.
  KAPPA verified (Roediger & Karpicke 2006 Exp 1, p. 251: 56/42% at 1 week, 75/81% at 5 min): .694 stands, and
     KAPPA_2D .735. No change.
  ROW 56's constant: already applied by row 83 (diag/vbc_55_57.py R56_POT .317 = Richland, Kornell & Kao 2009's mean of
     five equal-time ratios, x1.317; range x1.00-1.43); H1's R56 used .317. Nothing changes here.
  PUBLISHED_A0: untouched (joint_fit's registered record).
RE-READ 2 (`python3 diag/known_answers.py reread175`, fixed here, no simulation; committed records only). PRE175 below
  is PUBLISHED and PUBLISHED_SENS as they stood before this amendment (the 16 Nov values), kept in the code only for
  this re-read's floor. FLOOR: for every file, each stored z (z_from_published, z_base/z_rival, z, Z) is recomputed from
  the stored g and se_g (se_g from g_95 with t at n - 1 df where not stored) with the table the file was written with
  (PRE175, or PUBLISHED_A0 for files written before 16 Nov's amendment; the one that reproduces is named) and must match
  to 1e-6; a file that fails is NOT READ. Then each is re-scored with the amended PUBLISHED. Reported per file: every
  z that changes (B3, B4, B1 sensitivity) and the new B6 z, with g, se_g and the sign of the |z| change; Z and Z_sens
  per configuration; and every verdict or flag that changes, old (as recomputed with PRE175) and new:
  (1) out/known-answers/{battery,uncertainty}.json, C0, C0q, C1, C1q: z and Z (no verdict string depends on a size;
      the size bands are unchanged, so "in band"/"out of band" cannot change);
  (2) out/g9, out/g9-f1, out/vbc-55-57 report.json: the gap verdicts (NARROWS/WIDENS/MIXED, W as committed), g9-f1's
      recommended variant (lowest Z in the clean pool, W as tie-break), b1_verdict (B1's size is unchanged, so only its
      sensitivity can move);
  (3) H1 (out/h1-memory/report.json): the Vbc table (Vbc against head base) and each flag's block (against Vbc),
      re-scored from the kept records (out/h1-memory/records/ka-n400) by clone_lab.ka_table with PRE175 (floor: equals
      the stored z, Z and gap) and with PUBLISHED: z per contrast, Z new and ref, the gap verdict;
  (4) the rival screen (out/rival-screen/screen.json) and row 81's screen (out/rate-drift-81/report.json): KA flags by
      ka_compare's rule from the stored g, se_g and change_sign_k3 (B3 and B4 by the z rule; B6_novice and B6_reversal by
      the P rule under PRE175 and by the z rule now), and each rival's class re-derived by rival_screen.classify with
      its other stored flags and the screen's floor_use;
  (5) H2's quit-curve KA tables (out/quit-curve/report.json, ka-QC2.json): z changes only (no verdict there reads z);
  (6) joint_fit's Amendment 5 run (out/joint-fit/result-16seed-a5.json): NOT re-labelled. As a SENSITIVITY that
      decides nothing, run5's scoring is repeated from the kept records with (S0) the registered sizes (floor: every
      rival's joint label, state and primary L equal the committed file's exactly, else NOT READ), (S1) B3 and B4 at
      the amended values, B1 and B2 as registered, and (S2) S1 plus B6_novice and B6_reversal as sized terms (their
      sign-only half-line terms replaced). Reported: each rival's joint label and primary L under S1 and S2 beside the
      registered one. Output out/known-answers/row175-joint-fit-sensitivity.json.
  Output out/known-answers/source-amendment-2.json. A headline number of a release that changes follows
  CLAUDE.md (that release's readiness.yaml cooling_off.last_headline_correction in the same commit).
SOURCE AMENDMENT 3 (18 Nov 2026, fix-queue row 230, David's decision of 18 Nov; diag/row230_il_b5_decomp.py, whose
pre-registration was committed before this amendment and before any run). B5's DESIGN is re-specified to
its source's dose: Taylor & Rohrer 2010 (pp. 839-842) ran ONE practice session (a tutorial, then 8 partial and 3 full
problems of each of four kinds, feedback after each, spacing equated inside the session by fillers) and tested the next
day. B5 was registered with two sessions a week apart and 4 per skill each (row 227: not the source's dose).
  SPECS["B5"] (from this amendment): lesson day 0; ONE practice session on day 0, 11 attempts per skill, blocked vs
     interleaved; check on day 1 (the next day) and 7 days after. Three skills, confusable: the source had four kinds,
     and four do not fit ahead of the curriculum at B5's start (compile.py's skills check). The model has no partial
     problems (11 full attempts stand for 8 + 3) and no sub-day time axis (spacing inside one session is equal by
     construction, which is what the source's fillers did). The contrast is unchanged (interleaved - blocked on
     `immediate`, which is now the day-1 check, expected "+", band [.4, 2.0]); PUBLISHED["B5"] (1.21, spread .45,
     widening .15) is unchanged: that size was always this design's.
  B5_A0 is the design as registered; SPECS_A0 the battery with it. Every entry script that made or reads records under
     the registered design is listed in SPECS_A0_READERS and reads SPECS_A0 (a notice is printed to stderr), as
     A0_READERS does for PUBLISHED_A0, so no committed record changes meaning and every committed reproduction (lab/
     ka_repro.py, the floors that compare against kept KA records) still holds. A script written after this amendment
     gets the new B5. Row 227's V2 is this design (its numbers, on row 101's base, are in diag/README "Row 227").
SOURCE AMENDMENT 4 (19 Nov 2026,: row 230 (c), David's decision of 19 Nov; diag/model_flags.py, whose
pre-registration was committed before this amendment and before any run). B5 is one mathematics study inside a
heterogeneous distribution: Brunmair & Richter 2019 give the mathematics subgroup tau^2 .23 (p. 1041; ontology/claims.yaml
interleaved-vs-blocked-overall-brunmair-richter-2019). Its between-study spread is added in quadrature to B5's spread:
the B5 entry in claims.yaml gains tau2 .23, and ontology/check.py's ka_entry returns spread = sqrt(.45^2 + .23) = .65758
(unrounded), so PUBLISHED["B5"] is (1.21, .65758, .15). Size, widening, band [.4, 2.0], the sign rule, SPECS and every
verdict string are unchanged; only B5's z (and so Z) changes. No committed record is re-scored by this amendment: a z
stored before it was computed with spread .45 (row 230's report computed tau separately and is unchanged in meaning).
SOURCE AMENDMENT 5 (20 Nov 2026,: row 241, David's decision of 20 Nov; diag/row241_b2_source_design.py, whose
pre-registration and staged patch were committed before any run). B2 and B3 are read on Rohrer & Taylor 2007
Exp 1's own design (B2SRC_M and B2SRC_S, merged as B2SRC; see the block after SA1 below). Contrasts, expectations, bands,
PUBLISHED and every verdict string are unchanged. Entry scripts that made or read records under the battery's B2 design
are listed in SPECS_PRE_B2SRC_READERS and keep it (SPECS_A0_READERS keep it through SPECS_A0); a script written after
this amendment gets the source design. The release base reads B2 there as g +.027 (SE .006, z -1.44), SIGN, SIZE SHORT:
a disclosed size miss, as on the battery design.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))
SCR = Path(os.environ.get("KA_SCRATCH") or (_paths.scratch_root() / "kab"))
os.environ["ROW30_SCRATCH"] = str(SCR)
sys.path.insert(0, str(HERE))
import row30_restudy as R  # noqa: E402  (its SCR is ours: ROW30_SCRATCH set above)
sys.path.remove(str(HERE))
assert R.SCR == SCR
OUT = HERE / "out" / "known-answers"
WMREL = R.WMREL
SEEDS = R.SEEDS
WORKERS = 1
KAPPA = (42 / 81) / (56 / 75)  # 0.694: the rule above (R&K 2006 Exp 1, 1 week)
KAPPA_2D = (54 / 81) / (68 / 75)  # 0.735: the bracket (2 days)

KA_EDITS = [
    ("world.py",
     "R30_FLOOR_GAIN, R30_LAB_DAYS, R30_RET_HALF = 0, 0.0, 0.0\n",
     "R30_FLOOR_GAIN, R30_LAB_DAYS, R30_RET_HALF = 0, 0.0, 0.0\n"
     "# Known-answer candidates (diag/known_answers.py; 0 / False = off = HEAD behaviour):\n"
     "# R30_KAPPA: with R30_LAB_DAYS > 0, the share of restudy's component gain that is durable; the rest is labile.\n"
     "# R18_FB: attempt() passes feedback=True to update_stability (a failed retrieval followed by the answer is\n"
     "#   restudied, v7k's rule: stability at least FB_S x S0).\n"
     "R30_KAPPA, R18_FB = 0.0, False\n"),
    ("world.py",
     "        w.r30_lab[idx, k] += gain\n",
     "        w.r30_lab[idx, k] += (1 - R30_KAPPA) * gain\n"),
    ("world.py",
     "        update_stability(w, idx[keep], item[keep], y[keep], p[keep], cal)\n",
     "        update_stability(w, idx[keep], item[keep], y[keep], p[keep], cal, feedback=bool(R18_FB))\n"),
    ("evaluator/evaluate.py",
     "R30_RESTUDY_EFFORT = False  # row 30 candidate E2 (off = HEAD)\n",
     "R30_RESTUDY_EFFORT = False  # row 30 candidate E2 (off = HEAD)\n"
     "R30_RESTUDY_TIME = False  # known-answers: a restudy pass takes attempt()'s base time (off = HEAD)\n"),
    ("evaluator/evaluate.py",
     "                else:\n"
     "                    WA.restudy(W, b, every, k)  # W.restudy plus one item's study stability (approximation)\n"
     "        return quit_\n",
     "                else:\n"
     "                    WA.restudy(W, b, every, k)  # W.restudy plus one item's study stability (approximation)\n"
     "                if R30_RESTUDY_TIME:  # attempt()'s RT_BASE and rush factor, no draw (no budget reads it here)\n"
     "                    acc[\"rt\"] += W.RT_BASE * (0.6 + 0.4 / (1 + np.exp(-(1.5 + tau))))\n"
     "        return quit_\n"),
]
EDITS = R.EDITS + KA_EDITS

FIXH = {"evaluate.R30_NO_QUIT": True, "evaluate.R30_RESTUDY_EFFORT": True, "evaluate.R30_RESTUDY_TIME": True}
R18 = {"R18_FB": True, "SP_FAIL": 1.0}
P1 = {  # Part 1 readout variants: world constants (set) and harness flags
    "base": {},
    "FIXH": {"harness": FIXH},
    "K0": {"set": {"R30_LAB_DAYS": 1.0, "R30_KAPPA": 0.0}, "harness": FIXH},
    "K69": {"set": {"R30_LAB_DAYS": 1.0, "R30_KAPPA": KAPPA}, "harness": FIXH},
    "K74": {"set": {"R30_LAB_DAYS": 1.0, "R30_KAPPA": KAPPA_2D}, "harness": FIXH},
    "K69_world": {"set": {"R30_LAB_DAYS": 1.0, "R30_KAPPA": KAPPA}},
    "R18": {"set": dict(R18)},
    "R18fb": {"set": {"R18_FB": True}},
    "SPF1": {"set": {"SP_FAIL": 1.0}},
    "R18m": {"set": {"R18_FB": True, "M1F": 1}},
    "K69_R18": {"set": {"R30_LAB_DAYS": 1.0, "R30_KAPPA": KAPPA, **R18}, "harness": FIXH},
    "PLANT_K": {"set": {"R30_LAB_DAYS": 0.05, "R30_KAPPA": 0.0}, "harness": FIXH},
    "PLANT_R18": {"set": {"R18_FB": True, "FB_S": 20.0, "SP_FAIL": 2.0}},
    "K1_identity": {"set": {"R30_LAB_DAYS": 1.0, "R30_KAPPA": 1.0}},
}
CONFIGS = {  # battery configurations
    "C0": {},
    "C0q": {"harness": {"evaluate.R30_NO_QUIT": True}},
    "C1": {"set": {"R30_LAB_DAYS": 1.0, "R30_KAPPA": KAPPA, **R18},
           "harness": {"evaluate.R30_RESTUDY_EFFORT": True, "evaluate.R30_RESTUDY_TIME": True}},
    "C1q": {"set": {"R30_LAB_DAYS": 1.0, "R30_KAPPA": KAPPA, **R18}, "harness": FIXH},
    # exploratory, added after the battery was read (triage level 2: the check reads item memory, row 30's S1)
    "C0m": {"harness": {"workarounds.R30_CHECK_MEM": True}},
    "PLANT_B": {"set": {"R30_LAB_DAYS": 0.05, "R30_KAPPA": 0.0}, "harness": {"evaluate.R30_NO_QUIT": True}},
}
WORLD_FIX = {"R30_LAB_DAYS": 1.0, "R30_KAPPA": KAPPA, **R18}

# ------------------------------------------------------------------------------------------------ the battery specs
POP = {"age_years": [8, 11], "subject": "mathematics", "setting": "class_led", "language_of_instruction": "English",
       "prior_attainment": "mixed", "content_vs_grade": "at", "prior_spread": "unknown", "cohort_size": "large",
       "ell_share": "unknown", "delayed_checks_planned": "yes", "sequencing_control": "system",
       "feedback_available": "immediate", "motivation_orientation": "unknown", "stakes": "low",
       "goal_horizon": "months", "anxiety": "unknown", "self_efficacy": "unknown", "reading_level": "unknown"}


def _spec(name, arms, end_day, delayed, skills=2, confusable="no", content_type="procedures"):
    return {"name": f"ka-{name}", "title": name, "population": dict(POP),
            "content": {"skills": skills, "items_per_skill": 20, "content_type": content_type,
                        "content_confusable": confusable, "element_interactivity": "low", "format": "cr"},
            "arms": arms, "checks": {"end_day": end_day, "delayed_days": delayed},
            "outputs": ["immediate", "delayed_7", "practice_accuracy", "time_on_task_min", "completion"],
            "run": {"n_learners": R.N_EVAL, "seeds": [0]}}


def _arm(name, phases, ref=False):
    return {"name": name, **({"reference": True} if ref else {}), "phases": phases}


L0 = {"name": "Teach", "activity": "lesson", "sessions": [0]}


def _ph(name, act, days, n, **kw):
    return {"name": name, "activity": act, "sessions": days, "attempts_per_skill": n, **kw}


SPECS = {
    "B1": _spec("B1-testing", [
        _arm("retrieval", [L0, _ph("Retrieve", "retrieval", [0], 12)], ref=True),
        _arm("restudy", [L0, _ph("Restudy", "restudy", [0], 12)])], 0, [2, 7]),
    "B2": _spec("B2-spacing-dose", [
        _arm("heavy_massed", [L0, _ph("Massed 4", "retrieval", [7], 4)], ref=True),
        _arm("light_massed", [L0, _ph("Massed 2", "retrieval", [7], 2)]),
        _arm("spaced", [L0, _ph("Spaced 2+2", "retrieval", [0, 7], 2)])], 7, [7, 28]),
    "B4": _spec("B4-expanding", [
        _arm("uniform", [L0, _ph("Uniform", "retrieval", [0, 5, 9, 14], 3)], ref=True),
        _arm("expanding", [L0, _ph("Expanding", "retrieval", [0, 1, 4, 14], 3)])], 14, [7, 30]),
    "B5": _spec("B5-interleaving", [
        _arm("blocked", [L0, _ph("Blocked", "retrieval", [0, 7], 4, order="blocked")], ref=True),
        _arm("interleaved", [L0, _ph("Interleaved", "retrieval", [0, 7], 4, order="interleaved")])], 8, [7],
        skills=3, confusable="yes"),
    "B6": _spec("B6-worked-examples", [
        _arm("problem_solving", [L0, _ph("Problems", "problem_solving", [0, 1, 2, 3], 4)], ref=True),
        _arm("worked", [L0, _ph("Worked", "worked_example", [0, 1, 2, 3], 4, assist_share=1.0)])], 3, [7]),
    "B7": _spec("B7-pretesting", [
        _arm("extended_study", [L0, _ph("Restudy", "restudy", [0], 3)], ref=True),
        _arm("pretest", [_ph("Pretest", "retrieval", [0], 3), L0])], 0, [7]),
    "B8": _spec("B8-productive-failure", [
        _arm("I_PS", [L0, _ph("Practice", "retrieval", [0], 6)], ref=True),
        _arm("PS_I", [_ph("Explore", "problem_solving", [0], 3), L0, _ph("Practice", "retrieval", [0], 3)])], 0, [7]),
    "B9": _spec("B9-words-interleaving", [
        _arm("blocked", [L0, _ph("Blocked", "retrieval", [0, 1, 2], 3, order="blocked")], ref=True),
        _arm("interleaved", [L0, _ph("Interleaved", "retrieval", [0, 1, 2], 3, order="interleaved")])], 2, [7],
        skills=1, content_type="word_lists"),
}
# (contrast id, design, arm X, arm Y, check, group, expectation, size band)
CONTRASTS = [
    ("B1", "B1", "retrieval", "restudy", "delayed_7", "all", "+", (0.25, 0.8)),
    ("B1_0d", "B1", "retrieval", "restudy", "immediate", "all", "-or0", None),
    ("B2", "B2", "spaced", "heavy_massed", "delayed_7", "all", "+", (0.4, 1.5)),
    ("B3", "B2", "heavy_massed", "light_massed", "delayed_7", "all", "null", None),
    ("B4", "B4", "expanding", "uniform", "delayed_30", "all", "null", None),
    ("B5", "B5", "interleaved", "blocked", "immediate", "all", "+", (0.4, 2.0)),
    ("B6_novice", "B6", "worked", "problem_solving", "delayed_7", "t1", "+", None),
    ("B6_reversal", "B6", "worked", "problem_solving", "delayed_7", "t3-t1", "-", None),
    ("B7", "B7", "pretest", "extended_study", "delayed_7", "all", "+", None),
    ("B8", "B8", "PS_I", "I_PS", "delayed_7", "all", "-or0", None),
    ("B9", "B9", "interleaved", "blocked", "delayed_7", "all", "-", None),
]
REPORTED_ONLY = {"B1_0d"}

# STAGED, NOT APPLIED (row 188 M3, 22 Nov 2026; diag/row188_redundancy_load.py): B6 on its source's design.
# Kalyuga et al. 2001 (pp. 581, 585) alternated worked examples with problems and tested in the same session. Each arm is
# four one-attempt phases a day (both arms in the same order); the worked arm's 1st and 3rd are examples (assist share
# .5). Scored at "immediate" (day 3, same session); delayed_7 is an extrapolation, reported only. B6_SOURCE_DESIGN False
# (the default) leaves SPECS and CONTRASTS as they stand; replacing B6 is David's decision (row 213 b).
B6_SOURCE_DESIGN = False
SPEC_B6_SOURCE = _spec("B6SRC-worked-examples-source-design", [
    _arm("problem_solving", [L0] + [_ph(f"Problem {c}", "problem_solving", [0, 1, 2, 3], 1) for c in "abcd"], ref=True),
    _arm("worked", [L0, _ph("Example a", "worked_example", [0, 1, 2, 3], 1, assist_share=1.0),
                    _ph("Problem b", "problem_solving", [0, 1, 2, 3], 1),
                    _ph("Example c", "worked_example", [0, 1, 2, 3], 1, assist_share=1.0),
                    _ph("Problem d", "problem_solving", [0, 1, 2, 3], 1)])], 3, [7])
CONTRASTS_B6_SOURCE = [
    ("B6SRC_novice", "B6SRC", "worked", "problem_solving", "immediate", "t1", "+", None),
    ("B6SRC_reversal", "B6SRC", "worked", "problem_solving", "immediate", "t3-t1", "-", None),
    ("B6SRC_novice_d7", "B6SRC", "worked", "problem_solving", "delayed_7", "t1", "+", None),
    ("B6SRC_reversal_d7", "B6SRC", "worked", "problem_solving", "delayed_7", "t3-t1", "-", None),
]
if B6_SOURCE_DESIGN:
    SPECS["B6"] = SPEC_B6_SOURCE
    CONTRASTS = [c for c in CONTRASTS if c[1] != "B6"] + [
        (c[0].replace("B6SRC", "B6"), "B6") + c[2:] for c in CONTRASTS_B6_SOURCE[:2]]

# SOURCE AMENDMENT 3 (row 230, 18 Nov 2026; docstring): B5 at Taylor & Rohrer 2010's dose. B5_A0 and SPECS_A0 keep the
# design as registered, for the entry scripts that made or read records under it.
B5_A0 = copy.deepcopy(SPECS["B5"])
SPECS_A0 = {k: copy.deepcopy(v) for k, v in SPECS.items()}
SPECS["B5"] = _spec("B5-interleaving", [
    _arm("blocked", [L0, _ph("Blocked", "retrieval", [0], 11, order="blocked")], ref=True),
    _arm("interleaved", [L0, _ph("Interleaved", "retrieval", [0], 11, order="interleaved")])], 1, [7],
    skills=3, confusable="yes")
SPECS_A0_READERS = ("known_answers.py", "row30_restudy.py", "g9_f1_timescale.py", "g9_memory.py", "g9_states_105.py",
                    "h1_memory.py", "h3_plumbing.py", "h4_ablation_arms.py", "joint_fit.py", "kt_mechanisms.py",
                    "main_reads_103_104.py", "missing_switches.py", "quit_curve.py", "rate_drift_81.py",
                    "rival_screen.py", "row101_disc_fit.py", "row102_g9_fit.py", "row108_advice.py", "row227_il_b5.py",
                    "vbc_55_57.py", "ka_repro.py")
if Path(sys.argv[0] if sys.argv and sys.argv[0] else "").name in SPECS_A0_READERS:
    print("known_answers: entry script registered before source amendment 3; SPECS = SPECS_A0 (B5 as registered)",
          file=sys.stderr)
    SPECS = SPECS_A0

# Fix-queue rows 196/206 (diag/row196_split_attention.py; staged, default off = the battery as it stands): SA1,
# integrated minus split-source presentation of the same worked material (Ginns 2006, high element interactivity, d .78,
# Table 2 p. 32; claims.yaml split-attention-high-interactivity-ginns-2006, used_by SA1). Needs the evaluator's
# presentation lever (diag/row196_presentation.patch, compile.PRESENTATION_LEVER on). Adopting it also needs SA1's
# used_by entry made kind known-answer, table PUBLISHED, and the PUBLISHED key assertion widened.
SA1_IN_BATTERY = False
# (David, 20 Nov): SA1 judges size by B1's rule, |z| <= 1 (SIZE SHORT below -1, SIZE OVER above +1), not the
# widened band, under which g 0 passes (z -2.0). The release base reads SIZE SHORT (g +.012, SE .005, row 196).
SA1_Z_MAX = 1.0
SA1_SPEC = _spec("SA1-split-attention", [
    _arm(nm, [L0, _ph("Worked", "worked_example", [0], 6, assist_share=1.0, presentation=nm)], ref=nm == "integrated")
    for nm in ("integrated", "split", "split-1")], 0, [7, 10])
SA1_SPEC["content"]["element_interactivity"] = "high"
SA1_CONTRASTS = [("SA1", "SA1", "integrated", "split", "delayed_10", "all", "+", None)]
if SA1_IN_BATTERY:
    SPECS["SA1"] = SA1_SPEC
    CONTRASTS += SA1_CONTRASTS


# Fix-queue row 241 (diag/row241_b2_source_design.py; staged, default off = the battery as it stands): B2
# and B3 on Rohrer & Taylor 2007 Exp 1's own design (pp. 486-487, Fig. 2a; diag/SOURCE-CHECKS.md "Row 72"). Every arm has
# the lesson and its first practice set on day 0; heavy massed does both sets on day 0, light massed the first only, and
# both are checked a week later (day 7); spaced does its second set on day 7 and is checked a week after that (day 14).
# The arms end on different days, so they are two designs (B2SRC_M, B2SRC_S), read as one design "B2SRC" through
# MERGED_DESIGNS. Contrasts, expectations, bands and PUBLISHED are unchanged. Adopting it: set B2_SOURCE_DESIGN True and,
# as Source Amendment 3 did for B5, give every entry script that made or reads records under the battery's B2 design a
# readers list that keeps SPECS_PRE_B2SRC (scripts reading SPECS_A0 already keep the old B2).
# (David, 20 Nov): adopted. B2_SOURCE_DESIGN True; the entry scripts below made or read records under the battery's
# B2 design after source amendment 3 and keep SPECS_PRE_B2SRC (SPECS_A0_READERS already keep it through SPECS_A0).
B2_SOURCE_DESIGN = True
SPECS_PRE_B2SRC_READERS = ("model_flags.py", "row222.py", "row72_73_switches.py", "row92_93_joint.py",
                           "row189_g9_levels.py", "row196_split_attention.py", "row219_r102_reads.py",
                           "row230_il_b5_decomp.py", "row240_similarity_gradient.py", "row241_b2_source_design.py",
                           "row242_spacing_refit.py", "row243_summer_spread.py")
B2SRC_SPECS = {
    "B2SRC_M": _spec("B2RT-massed", [_arm("heavy_massed", [L0, _ph("Massed 4", "retrieval", [0], 4)], ref=True),
                                     _arm("light_massed", [L0, _ph("Massed 2", "retrieval", [0], 2)])], 0, [7, 28]),
    "B2SRC_S": _spec("B2RT-spaced", [_arm("spaced", [L0, _ph("Spaced 2+2", "retrieval", [0, 7], 2)], ref=True)], 7,
                     [7, 28])}
MERGED_DESIGNS = {"B2SRC": ("B2SRC_M", "B2SRC_S")}
SPECS_PRE_B2SRC = copy.deepcopy(SPECS)
_B2SRC_ENTRY = Path(sys.argv[0] if sys.argv and sys.argv[0] else "").name
if B2_SOURCE_DESIGN and SPECS is not SPECS_A0 and _B2SRC_ENTRY in SPECS_PRE_B2SRC_READERS:
    print("known_answers: entry script registered before; SPECS = SPECS_PRE_B2SRC (B2 on the battery design)",
          file=sys.stderr)
elif B2_SOURCE_DESIGN and SPECS is not SPECS_A0:
    SPECS = {k: v for k, v in SPECS.items() if k != "B2"}
    SPECS.update(copy.deepcopy(B2SRC_SPECS))
    CONTRASTS = [(c[0], "B2SRC") + tuple(c[2:]) if c[0] in ("B2", "B3") else c for c in CONTRASTS]


# Fix-queue row 248 (diag/row248_similarity_ka.py; staged, default off = the battery as it stands): SIM1, the SIGN
# of the category-similarity moderator of interleaving (Brunmair & Richter 2019, Psychological Bulletin 145(11),
# 1029-1052, doi:10.1037/bul0000209, Table 3, p. 1043: the interleaving benefit rises with rated between-category
# similarity; diag/SOURCE-CHECKS.md "Row 93"). Sign only and reported only for V1: the coefficients are g per unit
# of a standardised material rating with no SEs printed, so there is no size to score. SIM1 is not a contrast but a
# slope: B5's design run on J triples whose two pair similarities are redrawn at the design's start
# (diag/row240_similarity_gradient.py grad_readout, mode redraw), scored by sim_sign. It is never in SPECS, CONTRASTS or
# PUBLISHED (asserted after PUBLISHED is built), so it cannot enter Z, a size band or any verdict that gates.
SIM_SIGN_IN_BATTERY = True  # (David, 20 Nov): applied and on; report-only, sign only
SIM1 = {"id": "SIM1", "design": "B5", "x": "interleaved", "y": "blocked", "check": "immediate", "group": "all",
        "expected": "+", "size": None, "role": "reported only, sign only", "J": 12, "k": 3.0,
        "readout": "diag/row240_similarity_gradient.py:grad_readout, mode redraw",
        "source": "Brunmair & Richter 2019, doi:10.1037/bul0000209, Table 3, p. 1043 (between-category similarity: +)"}
SIGN_ONLY = {}


def sim_sign(stats, k=None):
    """SIM1 on grad_readout records (one stats dict per seed, each with reps [{x, g}]): per seed (the stratum) the OLS
    slope of g_j on the triple's similarity x_j; b = mean over seeds, SE = seed SD / sqrt(S), sign at k SE (SIM1["k"]).
    Where every x_j is equal (SIM_MAX 0) the slope is undefined: NO VARIATION, sign not reproduced."""
    import numpy as np
    k = SIM1["k"] if k is None else k
    S = len(stats)
    if all(len({r["x"] for r in s["reps"]}) == 1 for s in stats):
        g = np.array([s["reps"][0]["g"] for s in stats], float)
        out = {"label": "NO VARIATION", "g_mean": float(g.mean()), "g_se": float(g.std(ddof=1) / np.sqrt(S)), "n": S}
        out["verdict"] = (f"SIM1 (REPORTED ONLY, SIGN ONLY): NO SIMILARITY VARIATION: SIGN NOT REPRODUCED (g "
                          f"{out['g_mean']:+.3f}, SE {out['g_se']:.3f}, the same for every triple)")
        return out
    per = []
    for s in stats:
        x = np.array([r["x"] for r in s["reps"]], float)
        y = np.array([r["g"] for r in s["reps"]], float)
        xc = x - x.mean()
        per.append(float((xc * (y - y.mean())).sum() / float((xc ** 2).sum())))
    v = np.asarray(per)
    b, se = float(v.mean()), float(v.std(ddof=1) / np.sqrt(S))
    sign = "+" if b > k * se else ("-" if b < -k * se else "0")
    label = {"+": "RISES", "-": "FALLS", "0": "FLAT"}[sign]
    core = f"(slope {b:+.3f} g per unit similarity, SE {se:.3f}, {S} seeds x {len(stats[0]['reps'])} triples)"
    tail = {"RISES": "SIGN REPRODUCED (Brunmair & Richter 2019: +)", "FLAT": "SIGN NOT REPRODUCED",
            "FALLS": "SIGN NOT REPRODUCED (WRONG DIRECTION)"}[label]
    return {"label": label, "b": b, "se": se, "sign": sign, "k": k, "per_seed": per, "n": S,
            "verdict": f"SIM1 (REPORTED ONLY, SIGN ONLY): {label} {core}: {tail}"}


if SIM_SIGN_IN_BATTERY:
    SIGN_ONLY = {"SIM1": SIM1}
    REPORTED_ONLY = REPORTED_ONLY | {"SIM1"}


# ------------------------------------------------------------------------------------------------ setup / patch


def setup():
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO, text=True).strip()
    for tree in ("head", "edit"):
        for f in R.FILES:
            data = subprocess.check_output(["git", "show", f"{commit}:{f}"], cwd=REPO)
            p = SCR / tree / f
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
    for rel, old, new in EDITS:
        p = SCR / "edit" / WMREL / rel
        s = p.read_text()
        assert s.count(old) == 1, f"anchor not unique in {rel}: {old[:60]!r} ({s.count(old)})"
        p.write_text(s.replace(old, new))
    (SCR / "freeze.json").write_text(json.dumps({"commit": commit, "edits": len(EDITS)}, indent=1) + "\n")
    print(f"head/ and edit/ at {commit} in {SCR}")


def patch():
    chunks = []
    for rel in sorted({rel for rel, _, _ in EDITS}):
        r = subprocess.run(["diff", "-u", f"head/{WMREL}/{rel}", f"edit/{WMREL}/{rel}"], cwd=SCR, capture_output=True,
                           text=True)
        chunks.append(r.stdout.replace(f"head/{WMREL}/", f"a/{WMREL}/").replace(f"edit/{WMREL}/", f"b/{WMREL}/"))
    (HERE / "known_answers_fix.patch").write_text("".join(chunks))
    print("wrote diag/known_answers_fix.patch")


# ------------------------------------------------------------------------------------------------ jobs


def _configure(W, E, WA, spec, levers=None):
    import clean_switches as CS
    for k, v in spec.get("set", {}).items():
        assert hasattr(W, k), k
        setattr(W, k, type(getattr(W, k))(v))
        assert getattr(W, k) == type(getattr(W, k))(v), k
    if spec.get("world"):  # a levers.yaml world (set / clean switch), for ablations
        ws = levers["worlds"][spec["world"]]
        assert not ws.get("coupling_switch"), "coupling worlds need a fresh install"
        for k, v in (ws.get("set") or {}).items():
            setattr(W, k, type(getattr(W, k))(v))
            assert getattr(W, k) == type(getattr(W, k))(v), k
        if ws.get("switch"):
            CS.install(ws["switch"], W)
    for k, v in spec.get("harness", {}).items():
        mod, att = k.split(".")
        m = {"evaluate": E, "workarounds": WA}[mod]
        assert hasattr(m, att), k
        setattr(m, att, v)
    W.N_LEARNERS = R.N_EVAL
    WA.install_hints_switch(W)


def battery_job(tree, cfg_name, seed, spec):
    """One warm world per seed (year 2, school day 181); every component design's arms on branches of it."""
    import numpy as np
    assert seed in R.SPENT
    root = R._use(tree)
    import world as W
    import compile as C
    import evaluate as E
    import workarounds as WA
    R._assert_tree(root)
    levers = C.load_levers()
    _configure(W, E, WA, spec, levers)
    plans = {k: C.compile_design(v, levers) for k, v in SPECS.items() if k != "B9"}
    starts = {p["start"]["day"] for p in plans.values()}
    assert len(starts) == 1, starts
    t0 = time.time()
    start = starts.pop()
    w = W.build(seed)
    while w.day < start:
        W.school_day(w)
    masks = E.group_masks(W, w, "all")
    res = {}
    for key, plan in plans.items():
        assert plan["engine"] == "component"
        targets = [W.comp(W.MATHS, q) for q in plan["start"]["targets"]]
        res[key] = {a["name"]: E.run_arm(W, W.branch(w), a, plan, targets, seed) for a in plan["arms"]}
    R._assert_tree(root)
    return {"masks": {k: np.asarray(v).tolist() for k, v in masks.items()}, "res": res,
            "seconds": round(time.time() - t0, 1)}


def facts_job(tree, seed):
    root = R._use(tree)
    import compile as C
    import evaluate as E
    levers = C.load_levers()
    plan = C.compile_design(SPECS["B9"], levers)
    assert plan["engine"] == "facts", plan["engine"]
    r = E.run_facts(plan, "base", seed, levers)
    R._assert_tree(root)
    return {"masks": {"all": r["masks"]["subset"]}, "res": {"B9": r["arms"]},
            "holes": sorted(h["id"] for h in plan["holes"])}


# Row 57 (16 Nov): a contrast whose plan records its only differing lever as unread is not expressible: no sign, no P,
# no z, and it leaves the totals. Its next action is the build in fix-queue row 100.
UNREAD_LEVER_HOLES = {"B9": "order-not-read-by-fact-engine"}
NOT_EXPRESSIBLE_NEXT = {"B9": "fix-queue row 100: an order mechanism in the fact paradigm (categories on word lists, "
                              "time within a day, a sourced form: Brunmair & Richter 2019; Kang & Pashler 2012)"}


def summarise_battery(rec):
    import numpy as np
    m = {("all" if g == "subset" else g): np.asarray(v, bool) for g, v in rec["masks"].items()}  # subset is "all" here
    out = {}
    for d, arms in rec["res"].items():
        out[d] = {}
        for a, o in arms.items():
            out[d][a] = {}
            for k, v in o.items():
                v = np.asarray(v, float)
                for g in ("all", "t1", "t3"):
                    if g not in m:
                        continue
                    x = v[m[g]]
                    out[d][a][f"{k}|{g}"] = [float(np.nanmean(x)) if np.isfinite(x).any() else float("nan"),
                                             float(np.nanvar(x)) if np.isfinite(x).any() else float("nan")]
    return out


def run_one(kind, tree, name, seed, sha=False):
    """Runs one job in this process, writes its summary (and a sha of the full record) under SCR/runs."""
    spec = (P1 if kind == "p1" else CONFIGS).get(name)
    if spec is None:  # ablation: "<cfg>@<world>"
        cfg, world = name.split("@")
        spec = {**copy.deepcopy(CONFIGS[cfg]), "world": world}
    if kind == "p1":
        rec = R.readout_job(tree, name, seed, spec)
        summ = R.summarise(rec)
        full = rec["res"]
    elif kind == "facts":
        rec = facts_job(tree, seed)
        summ = summarise_battery(rec)
        full = rec["res"]
    else:
        rec = battery_job(tree, name, seed, spec)
        summ = summarise_battery(rec)
        full = rec["res"]
    h = hashlib.sha256(json.dumps(full, sort_keys=True).encode()).hexdigest()
    p = SCR / "runs" / kind / tree / name / f"seed{seed}.json"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps({"tree": tree, "variant": name, "seed": seed, "spec": spec, "sha": h, "summary": summ,
                             **({"holes": rec["holes"]} if "holes" in rec else {})}) + "\n")
    print(f"{kind} {tree} {name} seed {seed} done", flush=True)


def run_jobs(todo):
    """todo: (kind, tree, name, seed). Subprocesses at nice 10, WORKERS at a time; finished records skipped."""
    todo = [t for t in todo if not (SCR / "runs" / t[0] / t[1] / t[2] / f"seed{t[3]}.json").exists()]
    procs = []
    while todo or procs:
        while todo and len(procs) < WORKERS:
            kind, tree, name, seed = todo.pop(0)
            procs.append(subprocess.Popen(["nice", "-n", "10", sys.executable, str(Path(__file__).resolve()), "job",
                                           kind, tree, name, str(seed)]))
        time.sleep(1)
        for p in list(procs):
            if p.poll() is not None:
                procs.remove(p)
                if p.returncode:
                    print("FAILED:", p.args, flush=True)


def load(kind, tree, name, seeds):
    recs = []
    for s in seeds:
        p = SCR / "runs" / kind / tree / name / f"seed{s}.json"
        if p.exists():
            recs.append(json.loads(p.read_text()))
    return recs


# ------------------------------------------------------------------------------------------------ Part 1


def paired(recs_v, recs_b, label, arm_k, key):
    """Paired change (variant minus reference, per seed) of an arm-difference or of one arm's mean."""
    import numpy as np
    bs = {r["seed"]: r for r in recs_b}

    def val(r):
        s = r["summary"][label]
        if arm_k == "D":
            return s["massed_restudy"][key][0] - s["massed_practice"][key][0]
        return s[arm_k][key][0]
    d = np.array([val(r) - val(bs[r["seed"]]) for r in recs_v])
    return {"change": float(d.mean()), "se": float(d.std(ddof=1) / np.sqrt(len(d))), "per_seed": d.tolist()}


def size_verdict(rd):
    g7 = rd["RK"]["delayed_7"]["g"]
    return "SIZE NEAR .5 AT 1 WEEK" if -0.8 <= g7 <= -0.25 else "SIZE NOT NEAR .5 AT 1 WEEK"


def floor():
    OUT.mkdir(parents=True, exist_ok=True)
    rec = {}
    # F0: null identity, Part 1 readout and battery, seed 0
    run_jobs([("p1", t, "base", 0) for t in ("head", "edit")] + [("bat", t, "C0", 0) for t in ("head", "edit")])
    f0 = {}
    for kind, nm in (("p1", "base"), ("bat", "C0")):
        h = [load(kind, t, nm, [0])[0]["sha"] for t in ("head", "edit")]
        f0[kind] = {"head": h[0], "edit": h[1], "identical": h[0] == h[1]}
    rec["F0"] = f0
    # F1b: kappa 1 is the identity
    run_jobs([("p1", "edit", "K1_identity", 0)])
    rec["F1b"] = {"identical": load("p1", "edit", "K1_identity", [0])[0]["sha"] == f0["p1"]["edit"]}
    # F1a: planted crossover
    run_jobs([("p1", "edit", v, s) for v in ("base", "PLANT_K", "PLANT_R18") for s in SEEDS])
    want = lambda r: (r["RK"]["immediate"]["sign"] == "+" and r["RK"]["delayed_7"]["sign"] == "-"  # noqa: E731
                      and r["RK"]["delayed_30"]["sign"] == "-" and r["A"]["delayed_30"]["sign"] == "-")
    seeds = SEEDS
    rd = R.readout(load("p1", "edit", "PLANT_K", seeds))
    if not want(rd):
        seeds = R.SEEDS_WIDE
        run_jobs([("p1", "edit", "PLANT_K", s) for s in seeds])
        rd = R.readout(load("p1", "edit", "PLANT_K", seeds))
    rec["F1a"] = {"seeds": seeds, "verdict": rd["verdict"], "pass": want(rd), "readout": rd}
    # F2: R18 plant, two channels
    base = load("p1", "edit", "base", SEEDS)
    pl = load("p1", "edit", "PLANT_R18", SEEDS)
    ch_acc = paired(pl, base, "RK", "massed_practice", "practice_accuracy")
    ch_sp = paired(pl, base, "A", "spaced_retrieval", "delayed_30")
    rec["F2"] = {"item_memory_channel": {**ch_acc, "pass": ch_acc["change"] > 2 * ch_acc["se"]},
                 "half_life_channel": {**ch_sp, "pass": ch_sp["change"] > 2 * ch_sp["se"]}}
    # F3: battery plant
    run_jobs([("bat", "edit", "PLANT_B", s) for s in SEEDS])
    b = contrast(load("bat", "edit", "PLANT_B", SEEDS), CONTRASTS[0])
    rec["F3"] = {"B1": b, "pass": b["sign"] == "+"}
    rec["verdict"] = {
        "part1": "FLOOR PASS" if (f0["p1"]["identical"] and rec["F1b"]["identical"] and rec["F1a"]["pass"])
        else "FLOOR FAIL: NOT READ",
        "R18_item_memory_channel": "read" if rec["F2"]["item_memory_channel"]["pass"] else "R18 FLOOR FAIL: that channel not read",
        "R18_half_life_channel": "read" if rec["F2"]["half_life_channel"]["pass"] else "R18 FLOOR FAIL: that channel not read",
        "battery": "FLOOR PASS" if (f0["bat"]["identical"] and rec["F3"]["pass"]) else "BATTERY FLOOR FAIL: NOT READ"}
    (OUT / "floor.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(json.dumps(rec["verdict"], indent=1), json.dumps({k: v["identical"] for k, v in f0.items()}))


def part1():
    fl = json.loads((OUT / "floor.json").read_text())
    assert fl["verdict"]["part1"] == "FLOOR PASS", "Part 1 floor did not pass: nothing is read"
    names = ["base", "FIXH", "K0", "K69", "K74", "K69_world", "R18", "R18fb", "SPF1", "R18m", "K69_R18"]
    run_jobs([("p1", "edit", v, s) for v in names for s in SEEDS])
    recs = {v: load("p1", "edit", v, SEEDS) for v in names}
    out = {"floor": fl["verdict"], "kappa": KAPPA, "kappa_2d": KAPPA_2D, "seeds": SEEDS, "variants": {}}
    for v in names:
        rd = R.readout(recs[v])
        e = {"readout": rd, "verdict": rd["verdict"], "size": size_verdict(rd)}
        ref = "K69" if v == "K69_R18" else "base"
        if v != "base":
            e["vs"] = ref
            e["change"] = {f"{lab}_{k}": paired(recs[v], recs[ref], lab, "D", k)
                           for lab, k in (("RK", "delayed_7"), ("RK", "delayed_30"), ("A", "delayed_30"))}
            e["change"]["RK_retrieval_accuracy"] = paired(recs[v], recs[ref], "RK", "massed_practice", "practice_accuracy")
            e["change"]["A_spaced_30"] = paired(recs[v], recs[ref], "A", "spaced_retrieval", "delayed_30")
        if v in ("R18", "R18fb", "SPF1", "R18m", "K69_R18"):
            c = e["change"]["RK_delayed_7"]
            e["r18_verdict"] = ("HELPS" if c["change"] < -2 * c["se"] else "HURTS" if c["change"] > 2 * c["se"]
                                else "NO CLEAR EFFECT")
        out["variants"][v] = e
    k69, k69r = out["variants"]["K69"], out["variants"]["K69_R18"]
    if k69["verdict"] == "SIGN PATTERN MET":
        out["combined"] = ("R18 KEEPS THE SIGN PATTERN" if k69r["verdict"] == "SIGN PATTERN MET"
                           else "R18 BREAKS THE SIGN PATTERN")
    else:
        out["combined"] = "K69 does not meet the sign pattern: change reported only"
    out["part1a_answer"] = {"verdict": k69["verdict"], "size": k69["size"]}
    (OUT / "part1.json").write_text(json.dumps(out, indent=1) + "\n")
    print(f"{'variant':12s} {'D0':>8s} {'D2':>8s} {'D7':>8s} {'D30':>8s} {'A30':>8s} {'g7':>6s} {'g30':>6s} {'acc':>5s}")
    for v, e in out["variants"].items():
        rk, a = e["readout"]["RK"], e["readout"]["A"]
        print(f"{v:12s} " + " ".join(f"{rk[c]['D']:+.3f}{rk[c]['sign']}" for c in ("immediate", "delayed_2", "delayed_7", "delayed_30"))
              + f" {a['delayed_30']['D']:+.3f}{a['delayed_30']['sign']} {rk['delayed_7']['g']:+.2f} {rk['delayed_30']['g']:+.2f}"
              f" {rk['practice_accuracy']:.2f}  {e['verdict']} / {e['size']}" + (f" / {e.get('r18_verdict')}" if 'r18_verdict' in e else ""))
    print(out["combined"])


# ------------------------------------------------------------------------------------------------ Part 2


def contrast(recs, c):
    import numpy as np
    cid, d, x, y, key, grp, exp, band = c
    vals, gs = [], []
    for r in recs:
        s = r["summary"][d] if d in r["summary"] else {a: v for dd_ in MERGED_DESIGNS[d] for a, v in r["summary"][dd_].items()}

        def dd(g):
            return s[x][f"{key}|{g}"][0] - s[y][f"{key}|{g}"][0]

        def sd(g):
            return np.sqrt((s[x][f"{key}|{g}"][1] + s[y][f"{key}|{g}"][1]) / 2)
        if grp == "t3-t1":
            v, sdv = dd("t3") - dd("t1"), (sd("t3") + sd("t1")) / 2
        else:
            v, sdv = dd(grp), sd(grp)
        vals.append(v)
        gs.append(v / sdv if sdv > 0 else 0.0)
    vals, gs = np.array(vals), np.array(gs)
    m, se = float(vals.mean()), float(vals.std(ddof=1) / np.sqrt(len(vals)))
    g, se_g = float(gs.mean()), float(gs.std(ddof=1) / np.sqrt(len(gs)))
    sign = "+" if m > 2 * se else ("-" if m < -2 * se else "0")
    if exp == "+":
        v = "PASS" if sign == "+" else ("FAIL (sign -)" if sign == "-" else "FAIL (no effect)")
    elif exp == "-":
        v = "PASS" if sign == "-" else ("FAIL (sign +)" if sign == "+" else "FAIL (no effect)")
    elif exp == "-or0":
        v = "PASS" if sign != "+" else "FAIL (sign +)"
    else:
        v = ("UNDECIDABLE" if 2 * se_g > 0.2 else "PASS") if abs(g) <= 0.2 else "FAIL (effect |g| > .2)"
    out = {"D": m, "se": se, "g": g, "se_g": se_g, "sign": sign, "expected": exp, "verdict": v, "per_seed": vals.tolist(),
           "n_seeds": len(recs)}
    if band:
        out["size"] = "in band" if band[0] <= g <= band[1] else "out of band"
        out["band"] = list(band)
    return out


def battery_table(cfgs, extra=()):
    tab = {}
    for cfg in cfgs:
        recs = load("bat", "edit", cfg, SEEDS)
        frecs = load("facts", "edit", "C0", SEEDS)
        tab[cfg] = {}
        for c in CONTRASTS:
            rr = frecs if c[1] == "B9" else recs
            if len(rr) < len(SEEDS):
                continue
            hid = UNREAD_LEVER_HOLES.get(c[0])
            if hid and any(hid in (r.get("holes") or []) for r in rr):
                tab[cfg][c[0]] = {"verdict": "NOT EXPRESSIBLE", "hole": hid, "next_action": NOT_EXPRESSIBLE_NEXT[c[0]],
                                  "per_seed": contrast(rr, c)["per_seed"]}
                continue
            tab[cfg][c[0]] = contrast(rr, c)
        # B6 passes only if both parts pass
        if "B6_novice" in tab[cfg] and "B6_reversal" in tab[cfg]:
            ok = tab[cfg]["B6_novice"]["verdict"] == "PASS" and tab[cfg]["B6_reversal"]["verdict"] == "PASS"
            tab[cfg]["B6"] = {"verdict": "PASS" if ok else "FAIL"}
        # arm-level means for the record
        if recs:
            tab[cfg]["_arms"] = {d: {a: {k: sum(r["summary"][d][a][k][0] for r in recs) / len(recs)
                                         for k in r0 if k.endswith("|all")}
                                     for a, r0 in recs[0]["summary"][d].items()} for d in recs[0]["summary"]}
    return tab


def battery(cfgs):
    fl = json.loads((OUT / "floor.json").read_text())
    assert fl["verdict"]["battery"] == "FLOOR PASS", "battery floor did not pass: nothing is read"
    run_jobs([("bat", "edit", c, s) for c in cfgs for s in SEEDS] + [("facts", "edit", "C0", s) for s in SEEDS])
    tab = battery_table(cfgs)
    prev = json.loads((OUT / "battery.json").read_text()) if (OUT / "battery.json").exists() else {}
    prev.update({"floor": fl["verdict"]["battery"], "seeds": SEEDS, "n_learners": R.N_EVAL, "kappa": KAPPA})
    prev.setdefault("configs", {}).update(tab)
    (OUT / "battery.json").write_text(json.dumps(prev, indent=1) + "\n")
    print_table(tab)


def print_table(tab):
    for cfg, t in tab.items():
        print(f"--- {cfg}")
        for c in CONTRASTS:
            if c[0] in t and t[c[0]]["verdict"] == "NOT EXPRESSIBLE":
                print(f"{c[0]:12s} NOT EXPRESSIBLE ({t[c[0]]['hole']}; next: {t[c[0]]['next_action']})")
            elif c[0] in t:
                r = t[c[0]]
                print(f"{c[0]:12s} {c[2]}-{c[3]} {c[4]} {c[5]}: D {r['D']:+.4f} se {r['se']:.4f} g {r['g']:+.2f} "
                      f"[{r['sign']}] exp {r['expected']}: {r['verdict']}" + (f" ({r['size']})" if 'size' in r else ""))


def ablate(cfg, worlds):
    run_jobs([("bat", "edit", f"{cfg}@{w}", s) for w in worlds for s in SEEDS])
    out = {}
    base = load("bat", "edit", cfg, SEEDS)
    for w in worlds:
        recs = load("bat", "edit", f"{cfg}@{w}", SEEDS)
        out[w] = {}
        for c in CONTRASTS:
            if c[1] == "B9" or len(recs) < len(SEEDS):
                continue
            a, b = contrast(recs, c), contrast(base, c)
            import numpy as np
            d = np.array(a["per_seed"]) - np.array(b["per_seed"])
            se = float(d.std(ddof=1) / np.sqrt(len(d)))
            out[w][c[0]] = {"D": a["D"], "g": a["g"], "sign": a["sign"], "verdict": a["verdict"], "change": float(d.mean()),
                            "change_se": se, "moves": bool(abs(d.mean()) > 2 * se)}
    p = OUT / "ablations.json"
    prev = json.loads(p.read_text()) if p.exists() else {}
    prev.setdefault(cfg, {}).update(out)
    prev["label"] = "exploratory switch ablations (triage levels 5-6), seeds 0-5, development evidence"
    p.write_text(json.dumps(prev, indent=1) + "\n")
    for w, t in out.items():
        print(f"--- {cfg}@{w}")
        for cid, r in t.items():
            print(f"{cid:12s} D {r['D']:+.4f} g {r['g']:+.2f} [{r['sign']}] {r['verdict']:24s} change {r['change']:+.4f} "
                  f"(se {r['change_se']:.4f}){' MOVES' if r['moves'] else ''}")


# ------------------------------------------------------------------------------------------------ targets


def targets(fix):
    """33 C2 keys and LE_d: head/ against edit/ with the fix (R.target_job, R.le_job; one worker)."""
    import numpy as np
    sets = {"R18": dict(R18), "WORLD_FIX": dict(WORLD_FIX), "KAPPA": {"R30_LAB_DAYS": 1.0, "R30_KAPPA": KAPPA}}
    names = [fix]
    R.VARIANTS[fix] = {"set": sets[fix]}
    todo = [("head", s) for s in (0, 1, 2, 3)] + [("edit", s) for s in (0, 1, 2, 3)]
    rdir = SCR / "tgt"
    rdir.mkdir(parents=True, exist_ok=True)
    keys33 = fix != "KAPPA"
    for tree, s in todo:
        tag = "base" if tree == "head" else fix
        for kind in (["t33"] if keys33 else []) + ["le"]:
            p = rdir / f"{kind}-{tag}-s{s}.json"
            if p.exists():
                continue
            r = subprocess.run(["nice", "-n", "10", sys.executable, str(Path(__file__).resolve()), "tjob", kind, tree, fix,
                                str(s)], capture_output=True, text=True)
            if r.returncode:
                print("FAILED", kind, tree, s, r.stderr[-2000:], flush=True)
                continue
            p.write_text(r.stdout.strip().splitlines()[-1] + "\n")
            print(kind, tree, s, "done", flush=True)
    rows = {}
    if keys33:
        h = [json.loads((rdir / f"t33-base-s{s}.json").read_text()) for s in (0, 1, 2, 3)]
        e = [json.loads((rdir / f"t33-{fix}-s{s}.json").read_text()) for s in (0, 1, 2, 3)]
        for k in h[0]:
            hv = np.array([r[k] for r in h], float)
            ev = np.array([r[k] for r in e], float)
            sd = float(np.nanstd(hv, ddof=1))
            dl = float(np.nanmean(ev) - np.nanmean(hv))
            rows[k] = {"head": float(np.nanmean(hv)), "fix": float(np.nanmean(ev)), "change": dl, "head_seed_sd": sd,
                       "change_over_sd": dl / sd if sd > 0 else (0.0 if dl == 0 else float("inf")),
                       "identical": bool(np.array_equal(hv, ev, equal_nan=True))}
    lh = np.array([json.loads((rdir / f"le-base-s{s}.json").read_text()) for s in (0, 1, 2, 3)], float)
    le = np.array([json.loads((rdir / f"le-{fix}-s{s}.json").read_text()) for s in (0, 1, 2, 3)], float)
    dle = le - lh
    rec = {"fix": fix, "set": sets[fix], "config": "C2 (R5 + H)", "n_learners": R.N_TGT, "seeds": [0, 1, 2, 3],
           "rows": rows, "moved_beyond_seed_sd": [k for k, r in rows.items() if abs(r["change"]) > r["head_seed_sd"]],
           "identical_keys": sum(r["identical"] for r in rows.values()), "n_keys": len(rows),
           "LE_d": {"head": lh.tolist(), "fix": le.tolist(), "change": float(dle.mean()),
                    "change_se": float(dle.std(ddof=1) / 2), "head_seed_sd": float(lh.std(ddof=1))},
           "label": "development evidence on spent targets"}
    (OUT / f"targets-{fix}.json").write_text(json.dumps(rec, indent=1) + "\n")
    print(f"{fix}: {len(rec['moved_beyond_seed_sd'])} of {len(rows)} keys move > 1 seed SD: {rec['moved_beyond_seed_sd']}; "
          f"identical {rec['identical_keys']}; LE_d {lh.mean():+.3f} -> {le.mean():+.3f}")


def tjob(kind, tree, fix, seed):
    sets = {"R18": dict(R18), "WORLD_FIX": dict(WORLD_FIX), "KAPPA": {"R30_LAB_DAYS": 1.0, "R30_KAPPA": KAPPA}}
    R.VARIANTS[fix] = {"set": sets[fix]}
    names = [fix] if tree == "edit" else []
    if kind == "t33":
        print(json.dumps(R.target_job(tree, names, seed)))
    else:
        print(json.dumps(R.le_job(tree, names, seed)))


# contrast -> (published g, oriented as the contrast; spread; widening for age/context; basis). Judgement where stated.
# PUBLISHED_A0: as registered before the source amendment of 16 Nov (docstring). Kept for readers whose registration
# names these values (A0_READERS) and for the re-read's floor.
PUBLISHED_A0 = {
    "B1": (0.50, 0.15, 0.25, "Rowland 2014 g .50 (CI .42-.58; .69 at >= 1 day), Adesope .51, R&K d .83: spread .15 is the "
                             "SD of these estimates (judgement); widening .25: adults and prose vs ages 8-11 maths (judgement)"),
    "B2": (0.80, 0.30, 0.25, "R&T 2007 74% vs 49% prints no d; .8 assumes a percentage SD near .3 (judgement); Cepeda 2008 "
                             "d 1.1; spread .3, widening .25 (undergraduates; judgement)"),
    "B3": (0.10, 0.26, 0.25, "R&T 2007 49% vs 46%, p .8, n 60: g about .1, SE about .26; widening .25 (judgement)"),
    "B4": (0.034, 0.10, 0.25, "Latimier et al. 2021 g .034; spread .10 (judgement from the meta-analysis' interval); widening .25"),
    "B5": (1.21, 0.45, 0.15, "Taylor & Rohrer 2010 d 1.21, n 24 (SE about .45); fourth graders, in band: widening .15"),
    "B9": (-0.39, 0.15, 0.30, "Brunmair & Richter 2019 words g -.39; spread .15 (judgement); widening .30 (adults, fact engine)"),
}


def _rt2007_d(n_per_group=20):
    """Rohrer & Taylor 2007 Exp 1 (p. 489, Fig. 2): spacers 74% (SE 8%) vs massers 49% (SE 10%) a week later; 60
    analysed in 3 groups of unprinted size. SD = SE x sqrt(n); d over the pooled SD; SE of d for two groups of n."""
    import math
    (m1, se1), (m2, se2) = (0.74, 0.08), (0.49, 0.10)
    sd = math.sqrt(((se1 ** 2) * n_per_group + (se2 ** 2) * n_per_group) / 2)
    d = (m1 - m2) / sd
    return d, math.sqrt(2 / n_per_group + d ** 2 / (4 * n_per_group))


_B2_D, _B2_SE = _rt2007_d()
_B1_SE = (0.81 - 0.56) / (2 * 1.959963984540054)  # Rowland 2014 Table 1, p. 13: >= 1 day, 95% CI [.56, .81]

# PRE175: PUBLISHED and PUBLISHED_SENS as they stood from the 16 Nov amendment (rows 82, 85, 84) until source amendment 2
# (row 175). Kept only for reread175's floor; nothing else reads it.
PUBLISHED_PRE175 = {
    "B1": (0.69, _B1_SE, 0.25, "Rowland 2014 Table 1 p. 13 (16 Nov amendment)"),
    "B2": (_B2_D, _B2_SE, 0.25, "Rohrer & Taylor 2007 Exp 1 p. 489 (16 Nov amendment)"),
    "B3": PUBLISHED_A0["B3"],
    "B4": PUBLISHED_A0["B4"],
    "B5": (1.21, 0.45, 0.15, "Taylor & Rohrer 2010 p. 842 (16 Nov amendment)"),
    "B9": PUBLISHED_A0["B9"],
}
PUBLISHED_SENS_PRE175 = {"B1": PUBLISHED_A0["B1"]}


def _published_from_claims():
    """SOURCE AMENDMENT 2 (row 175): PUBLISHED and PUBLISHED_SENS from ontology/claims.yaml (ontology/check.py's
    published_tables: size, spread, widening, basis; full precision where an entry takes the claim's own value)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location("ontology_check", WM / "ontology" / "check.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.published_tables()


_TABLES = _published_from_claims()
PUBLISHED = _TABLES["PUBLISHED"]
PUBLISHED_SENS = _TABLES["PUBLISHED_SENS"]
assert set(PUBLISHED) == {"B1", "B2", "B3", "B4", "B5", "B6_novice", "B6_reversal", "B9"}, sorted(PUBLISHED)
assert set(PUBLISHED_SENS) == {"B1"}, sorted(PUBLISHED_SENS)
# B1 and B2 are the 16 Nov values exactly (the same computations; joint_fit.py's Amendment 3 reads _B1_SE, _B2_D, _B2_SE)
assert PUBLISHED["B1"][:3] == (0.69, _B1_SE, 0.25) and PUBLISHED["B2"][:3] == (_B2_D, _B2_SE, 0.25), (PUBLISHED["B1"], PUBLISHED["B2"])
# Row 248: a sign-only known answer never carries a size, a contrast or a design of its own.
assert not set(SIGN_ONLY) & (set(PUBLISHED) | set(PUBLISHED_SENS) | {c[0] for c in CONTRASTS} | set(SPECS)), SIGN_ONLY
# Entry scripts whose own pre-registration names the A0 values (docstring): they read PUBLISHED_A0.
A0_READERS = ("joint_fit.py",)
if Path(sys.argv[0] if sys.argv and sys.argv[0] else "").name in A0_READERS:
    print("known_answers: entry script registered the pre-amendment sizes; PUBLISHED = PUBLISHED_A0 (B1 .50, B2 .80)",
          file=sys.stderr)
    PUBLISHED = PUBLISHED_A0


def _tprob(m, se, n, lo=None, hi=None):
    from scipy import stats
    if se <= 0:
        return float("nan")
    t = stats.t(df=n - 1, loc=m, scale=se)
    return float(t.cdf(hi if hi is not None else float("inf")) - t.cdf(lo if lo is not None else float("-inf")))


def unc(D, se, g, se_g, n, exp, pub=None):
    from scipy import stats
    q = float(stats.t.ppf(0.975, n - 1))
    out = {"D": D, "D_95": [D - q * se, D + q * se], "g": g, "g_95": [g - q * se_g, g + q * se_g]}
    if exp == "+":
        out["p_expected"] = _tprob(D, se, n, lo=0)
    elif exp == "-":
        out["p_expected"] = _tprob(D, se, n, hi=0)
    elif exp == "-or0":
        out["p_expected"] = _tprob(D, se, n, hi=0)
        out["p_expected_note"] = "probability of the sign the source reports (not +)"
    else:
        out["p_expected"] = _tprob(g, se_g, n, lo=-0.2, hi=0.2)
        out["p_expected_note"] = "P(|g| <= .2)"
    if pub:
        g0, sp, wd, basis = pub
        out.update({"g_published": g0, "spread": sp, "widen": wd,
                    "z_from_published": (g - g0) / (sp ** 2 + wd ** 2 + se_g ** 2) ** 0.5, "basis": basis})
    return out


def report():
    out = {"label": "reporting amendment (PLAYBOOK 12.5): uncertainties beside the pre-registered verdicts"}
    p1 = json.loads((OUT / "part1.json").read_text())
    pub = PUBLISHED["B1"]
    pubrk = (-pub[0], pub[1], pub[2], pub[3] + "; oriented restudy - retrieval")
    out["part1"] = {}
    for v, e in p1["variants"].items():
        r = e["readout"]["RK"]["delayed_7"]
        ps = r["per_seed"]
        n = len(ps)
        import numpy as np
        # g per seed is not stored by R.readout; se_g from se scaled by g / D
        se_g = abs(r["se"] * r["g"] / r["D"]) if r["D"] else float("nan")
        u = unc(r["D"], r["se"], r["g"], se_g, n, "-", pubrk)
        u["verdict"], u["size"] = e["verdict"], e["size"]
        out["part1"][v] = u
    b = out["part1"]["base"]["z_from_published"]
    for v, u in out["part1"].items():
        u["gap_narrowed"] = abs(b) - abs(u["z_from_published"])
    bat = json.loads((OUT / "battery.json").read_text())
    out["battery"] = {}
    for cfg, t in bat["configs"].items():
        out["battery"][cfg] = {}
        for c in CONTRASTS:
            if c[0] not in t:
                continue
            r = t[c[0]]
            if r["verdict"] == "NOT EXPRESSIBLE":
                out["battery"][cfg][c[0]] = {k: r[k] for k in ("verdict", "hole", "next_action")}
                continue
            u = unc(r["D"], r["se"], r["g"], r["se_g"], r["n_seeds"], c[6], PUBLISHED.get(c[0]))
            u["verdict"] = r["verdict"]
            out["battery"][cfg][c[0]] = u
    (OUT / "uncertainty.json").write_text(json.dumps(out, indent=1) + "\n")
    for v, u in out["part1"].items():
        print(f"P1 {v:10s} D7 {u['D']:+.3f} [{u['D_95'][0]:+.3f},{u['D_95'][1]:+.3f}] g {u['g']:+.2f} P(-) {u['p_expected']:.3f} "
              f"z {u['z_from_published']:+.2f} gap narrowed {u['gap_narrowed']:+.2f}")
    for cfg, t in out["battery"].items():
        for cid, u in t.items():
            if u["verdict"] == "NOT EXPRESSIBLE":
                print(f"{cfg:4s} {cid:12s} NOT EXPRESSIBLE ({u['hole']})")
                continue
            print(f"{cfg:4s} {cid:12s} g {u['g']:+.2f} [{u['g_95'][0]:+.2f},{u['g_95'][1]:+.2f}] P(exp) {u['p_expected']:.3f}"
                  + (f" z {u['z_from_published']:+.2f}" if 'z_from_published' in u else "") + f"  {u['verdict']}")


# ------------------------------------------------------------------------------------------------ row 57: B9 at HEAD
def b9():
    """Row 57: B9 on the fact engine at HEAD (setup's clone), seeds 0-5; the hole, the arms, the verdict."""
    run_jobs([("facts", "edit", "C0", s) for s in SEEDS])
    rr = load("facts", "edit", "C0", SEEDS)
    assert len(rr) == len(SEEDS), len(rr)
    c = next(c for c in CONTRASTS if c[0] == "B9")
    hid = UNREAD_LEVER_HOLES["B9"]
    per_seed = contrast(rr, c)["per_seed"]
    out = {"label": "row 57 at HEAD (development evidence on spent seeds)", "seeds": SEEDS,
           "hole_logged_every_seed": all(hid in (r.get("holes") or []) for r in rr),
           "arm_difference_per_seed": per_seed, "arms_identical": all(v == 0 for v in per_seed),
           "verdict": ("NOT EXPRESSIBLE" if all(hid in (r.get("holes") or []) for r in rr) else contrast(rr, c)["verdict"]),
           "next_action": NOT_EXPRESSIBLE_NEXT["B9"]}
    (OUT / "b9.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out))


# ------------------------------------------------------------------------------------------------ source amendment re-read
def reread():
    """The source amendment's re-read (docstring): committed records only, no simulation."""
    import math
    from scipy import stats
    D = HERE / "out"
    res = {"label": "source amendment re-read (rows 82, 85; docstring): committed records only, no simulation",
           "published": {k: list(PUBLISHED[k][:3]) for k in ("B1", "B2")},
           "published_A0": {k: list(PUBLISHED_A0[k][:3]) for k in ("B1", "B2")},
           "sensitivity": {k: list(v[:3]) for k, v in PUBLISHED_SENS.items()}, "floor": {}, "files": {}, "changed": []}
    SIZED_ = ["B1", "B2", "B3", "B4", "B5"]

    def seg(u, n):
        if "se_g" in u:
            return u["se_g"]
        q = float(stats.t.ppf(0.975, n - 1))
        return (u["g_95"][1] - u["g_95"][0]) / (2 * q)

    def zz(g, se_g, pub):
        return (g - pub[0]) / math.sqrt(pub[1] ** 2 + pub[2] ** 2 + se_g ** 2)

    def orient(pub):
        return (-pub[0],) + tuple(pub[1:3])

    def b1v(u, z):
        if u["g_95"][0] <= 0:
            return "B1 SIGN NOT REACHED"
        return "B1 SIGN AND SIZE" if abs(z) <= 1 else ("B1 SIGN, SIZE SHORT" if z < -1 else "B1 SIGN, SIZE OVER")

    def gapv(Zc, Zr, Wc, Wr):
        return ("NARROWS THE GAP" if Zc < Zr and Wc < Wr else "WIDENS THE GAP" if Zc > Zr and Wc > Wr else "MIXED")

    def battery_file(name, bat, n_default):
        """bat: {cfg: {cid: u}}; returns floor ok, per cfg new z (B1, B2), Z old/new, B1 sensitivity z."""
        ok, out = True, {}
        for cfg, t in bat.items():
            o = {}
            for cid in SIZED_:
                if cid not in t:
                    continue
                u = t[cid]
                n = len(u["per_seed"]) if u.get("per_seed") else n_default
                s = seg(u, n)
                if "z_from_published" in u and abs(zz(u["g"], s, PUBLISHED_A0[cid]) - u["z_from_published"]) > 1e-6:
                    ok = False
                o[cid] = {"g": u["g"], "se_g": s, "z_A0": zz(u["g"], s, PUBLISHED_A0[cid]), "z": zz(u["g"], s, PUBLISHED[cid])}
                if cid in PUBLISHED_SENS:
                    o[cid]["z_sens"] = zz(u["g"], s, PUBLISHED_SENS[cid])
            if all(c in o for c in SIZED_):
                o["Z_A0"] = sum(abs(o[c]["z_A0"]) for c in SIZED_)
                o["Z"] = sum(abs(o[c]["z"]) for c in SIZED_)
                o["Z_sens"] = o["Z"] - abs(o["B1"]["z"]) + abs(o["B1"]["z_sens"])
            out[cfg] = o
        res["floor"][name] = "FLOOR PASS" if ok else "FLOOR FAIL: NOT READ"
        return ok, out

    def change(file, what, old, new, detail=None):
        if old != new:
            res["changed"].append({"file": file, "what": what, "old": old, "new": new, **({"detail": detail} if detail else {})})

    # known answers (battery.json holds se_g; uncertainty.json holds the z it was reported with)
    unc_ = json.loads((D / "known-answers" / "uncertainty.json").read_text())
    batj = json.loads((D / "known-answers" / "battery.json").read_text())
    bat = {cfg: {cid: {**unc_["battery"][cfg][cid], "se_g": batj["configs"][cfg][cid]["se_g"]}
                 for cid in unc_["battery"][cfg] if cid in batj["configs"][cfg]} for cfg in unc_["battery"]}
    ok, kab = battery_file("known-answers", bat, 6)
    p1 = {}
    for v, u in unc_["part1"].items():
        s = seg(u, 6)
        za0, zn = zz(u["g"], s, orient(PUBLISHED_A0["B1"])), zz(u["g"], s, orient(PUBLISHED["B1"]))
        if abs(za0 - u["z_from_published"]) > 1e-6:
            ok = False
            res["floor"]["known-answers"] = "FLOOR FAIL: NOT READ"
        p1[v] = {"g": u["g"], "se_g": s, "z_A0": za0, "z": zn, "z_sens": zz(u["g"], s, orient(PUBLISHED_SENS["B1"]))}
    res["files"]["known-answers"] = {"battery": kab, "part1_RK7": p1} if ok else "NOT READ"

    # g9, g9-f1, vbc-55-57: battery, gap, b1_verdict, recommendation
    for name in ("g9", "g9-f1", "vbc-55-57"):
        rep = json.loads((D / name / "report.json").read_text())
        ok, tab = battery_file(name, rep["battery"], 6)
        if not ok:
            res["files"][name] = "NOT READ"
            continue
        f = {"battery": tab, "gap": {}, "b1_verdict": {}}
        for cfg, gp in rep.get("gap", {}).items():
            ref = gp.get("ref")
            if not ref or cfg not in tab or ref not in tab:
                continue
            old_v = (rep.get("verdicts", {}).get(cfg, {}) or {}).get("gap") if name != "vbc-55-57" else gp.get("verdict")
            new_v = gapv(tab[cfg]["Z"], tab[ref]["Z"], gp["W"], gp["W_ref"])
            chk = gapv(tab[cfg]["Z_A0"], tab[ref]["Z_A0"], gp["W"], gp["W_ref"])
            f["gap"][cfg] = {"ref": ref, "Z_A0": tab[cfg]["Z_A0"], "Z_ref_A0": tab[ref]["Z_A0"], "Z": tab[cfg]["Z"],
                             "Z_ref": tab[ref]["Z"], "W": gp["W"], "W_ref": gp["W_ref"], "verdict_A0": old_v,
                             "verdict_A0_recomputed": chk, "verdict": new_v,
                             "verdict_sens": gapv(tab[cfg]["Z_sens"], tab[ref]["Z_sens"], gp["W"], gp["W_ref"])}
            if chk != old_v:
                res["floor"][name] = f"FLOOR FAIL: gap verdict {cfg} not reproduced"
            change(name, f"gap verdict {cfg} vs {ref}", old_v, new_v)
        for cfg, t in rep["battery"].items():
            if "b1_verdict" in t.get("B1", {}) or name == "g9-f1":
                u = t["B1"]
                old = u.get("b1_verdict") or rep.get("verdicts", {}).get(cfg, {}).get("B1")
                if old is None:
                    continue
                new = b1v(u, tab[cfg]["B1"]["z"])
                f["b1_verdict"][cfg] = {"A0": old, "new": new, "sens": b1v(u, tab[cfg]["B1"]["z_sens"]),
                                        "g": u["g"], "g_95": u["g_95"], "z": tab[cfg]["B1"]["z"]}
                change(name, f"b1_verdict {cfg}", old, new, {"g": u["g"], "se_g": tab[cfg]["B1"]["se_g"],
                                                             "z": tab[cfg]["B1"]["z"]})
        if name == "g9-f1":
            vars_ = list(rep["held_out"])
            clean = [v for v in vars_ if rep["held_out"][v]["n_away"] == 0]
            pool = clean or vars_
            Ws = {v: rep["gap"][v]["W"] for v in vars_}
            best_a0 = min(pool, key=lambda v: (tab[v]["Z_A0"], Ws[v]))
            best = min(pool, key=lambda v: (tab[v]["Z"], Ws[v]))
            best_s = min(pool, key=lambda v: (tab[v]["Z_sens"], Ws[v]))
            f["recommended"] = {"A0": rep["recommended"]["variant"], "A0_recomputed": best_a0, "new": best,
                                "sens": best_s, "pool": pool, "Z": {v: tab[v]["Z"] for v in pool},
                                "Z_A0": {v: tab[v]["Z_A0"] for v in pool}}
            if best_a0 != rep["recommended"]["variant"]:
                res["floor"][name] = "FLOOR FAIL: recommendation not reproduced"
            change(name, "recommended variant (lowest Z, clean pool)", rep["recommended"]["variant"], best)
        if name == "vbc-55-57":
            f["recommended"] = {"config": rep["recommended"]["config"], "rule": "lowest W (unchanged by sizes)",
                                "Z": {c: tab[c]["Z"] for c in rep.get("recommended_pool", {}) if c in tab},
                                "Z_A0": {c: tab[c]["Z_A0"] for c in rep.get("recommended_pool", {}) if c in tab}}
        r30 = {}
        for cfg, e in (rep.get("row30") or {}).items():
            for lab_ in ("RK7", "RK30"):
                u = e.get(lab_) if isinstance(e, dict) else None
                if not u or "g_95" not in u:
                    continue
                s = seg(u, 6)
                if "z_from_published" in u and abs(zz(u["g"], s, orient(PUBLISHED_A0["B1"])) - u["z_from_published"]) > 1e-6:
                    res["floor"][name] = f"FLOOR FAIL: row30 {cfg} {lab_} z not reproduced"
                r30.setdefault(cfg, {})[lab_] = {"g": u["g"], "se_g": s, "z_A0": u.get("z_from_published"),
                                                 "z": zz(u["g"], s, orient(PUBLISHED["B1"]))}
        f["row30"] = r30
        res["files"][name] = f

    # rival screen: KA-TOWARD / KA-AWAY for B1 and B2 (rival_screen.ka_compare's rule)
    scr = json.loads((D / "rival-screen" / "screen.json").read_text())
    ok, fl = True, {}
    for rid, r in scr["rivals"].items():
        for cid in ("B1", "B2"):
            row = (r.get("ka") or {}).get(cid)
            if not row or row.get("reported_only") or "z_base" not in row:
                continue
            b, v = row["base"], row["rival"]
            zb0, zr0 = zz(b["g"], b["se_g"], PUBLISHED_A0[cid]), zz(v["g"], v["se_g"], PUBLISHED_A0[cid])
            if abs(zb0 - row["z_base"]) > 1e-6 or abs(zr0 - row["z_rival"]) > 1e-6:
                ok = False
            zb, zr = zz(b["g"], b["se_g"], PUBLISHED[cid]), zz(v["g"], v["se_g"], PUBLISHED[cid])

            def flag(zb_, zr_):
                dz = abs(zr_) - abs(zb_)
                if row["change_sign_k3"] != "0" and abs(dz) >= .5:
                    return f"KA-{'TOWARD' if dz < 0 else 'AWAY'} {cid}"
                return None
            old, new = flag(zb0, zr0), flag(zb, zr)
            fl[f"{rid}|{cid}"] = {"z_base_A0": zb0, "z_rival_A0": zr0, "z_base": zb, "z_rival": zr,
                                  "change_g": row["change_g"], "change_sign_k3": row["change_sign_k3"],
                                  "flag_A0": old, "flag": new}
            change("rival-screen", f"{rid} KA flag {cid}", old, new,
                   {"change_g": row["change_g"], "z_base": zb, "z_rival": zr})
    res["floor"]["rival-screen"] = "FLOOR PASS" if ok else "FLOOR FAIL: NOT READ"
    res["files"]["rival-screen"] = fl if ok else "NOT READ"

    # missing_switches: v7f's B2 size verdict, no doubling
    am = json.loads((D / "rival-screen" / "amend3.json").read_text())
    rec = am["expressibility"]["spacing/v7f-deficient-processing"]
    rse = scr["rivals"]["spacing/v7f-deficient-processing"]["ka"]["B2"]["rival"]["se_g"]
    p = PUBLISHED["B2"]
    size = (p[0], math.sqrt(p[1] ** 2 + p[2] ** 2))
    if rec.get("sign_k3") == rec.get("want"):
        z = (rec["rival_mean"] - size[0]) / math.sqrt(size[1] ** 2 + rse ** 2)
        new = "EXPRESSIBLE (sign and size)" if abs(z) <= 3.0 else "EXPRESSIBLE (sign; size short)"
    else:
        z, new = None, rec["verdict"]
    old = rec["verdict"].replace(" [size wiki-sourced, unverified; spread doubled]", "")
    res["files"]["amend3-v7f"] = {"verdict_recorded": rec["verdict"], "sign_k3": rec.get("sign_k3"),
                                  "want": rec.get("want"), "z_new": z, "verdict_new": new}
    change("amend3", "v7f B2 floor verdict", old, new)

    # the z moves themselves (every sized z of B1 and B2 changes by construction): listed, signed
    res["note"] = ("Every B1 and B2 z changes by construction (new size and spread); `changed` lists verdicts and flags "
                   "that change. Signs, P(expected), W and every PASS/FAIL string are unchanged by a size.")
    (OUT / "source-amendment.json").write_text(json.dumps(res, indent=1) + "\n")
    print("floors:", json.dumps(res["floor"]))
    for c in res["changed"]:
        print("CHANGED", c["file"], c["what"], ":", c["old"], "->", c["new"], json.dumps(c.get("detail", {})))
    print(len(res["changed"]), "verdicts or flags changed")



# ------------------------------------------------------------------------------------------------ source amendment 2 re-read
def reread175():
    """Source amendment 2's re-read (docstring, RE-READ 2): committed records only, no simulation."""
    import math
    from scipy import stats
    D = HERE / "out"
    SIZED_ = ["B1", "B2", "B3", "B4", "B5"]
    NEWZ = ["B6_novice", "B6_reversal"]
    tabs = {"PRE175": PUBLISHED_PRE175, "A0": PUBLISHED_A0}
    res = {"label": "source amendment 2 re-read (row 175; docstring RE-READ 2): committed records only, no simulation",
           "published": {k: list(v[:3]) for k, v in PUBLISHED.items()},
           "published_pre175": {k: list(v[:3]) for k, v in PUBLISHED_PRE175.items()},
           "sensitivity": {k: list(v[:3]) for k, v in PUBLISHED_SENS.items()},
           "sensitivity_pre175": {k: list(v[:3]) for k, v in PUBLISHED_SENS_PRE175.items()},
           "floor": {}, "files": {}, "changed": [], "z_changes": []}

    def seg(u, n):
        if u.get("se_g") is not None:
            return u["se_g"]
        q = float(stats.t.ppf(0.975, n - 1))
        return (u["g_95"][1] - u["g_95"][0]) / (2 * q)

    def zz(g, se_g, pub):
        return (g - pub[0]) / math.sqrt(pub[1] ** 2 + pub[2] ** 2 + se_g ** 2)

    def which(pairs):
        """pairs: [(cid, g, se_g, stored z)]: the table whose z reproduces every stored z to 1e-6, else None."""
        for name, t in tabs.items():
            if all(abs(zz(g, s, t[c]) - z) <= 1e-6 for c, g, s, z in pairs):
                return name
        return None

    def change(file, what, old, new, detail=None):
        if old != new:
            res["changed"].append({"file": file, "what": what, "old": old, "new": new, **({"detail": detail} if detail else {})})

    def zrow(file, where, cid, g, s):
        """z before (PRE175) and after (PUBLISHED) for one contrast; the sign of the |z| change."""
        old = zz(g, s, PUBLISHED_PRE175[cid]) if cid in PUBLISHED_PRE175 else None
        new = zz(g, s, PUBLISHED[cid])
        r = {"g": g, "se_g": s, "z_pre175": old, "z": new,
             "abs_z_change": (abs(new) - abs(old)) if old is not None else None}
        if old is None or abs(new - old) > 1e-12:
            res["z_changes"].append({"file": file, "where": where, "contrast": cid, **r})
        return r

    def gapv(Zc, Zr, Wc, Wr):
        return "NARROWS THE GAP" if Zc < Zr and Wc < Wr else "WIDENS THE GAP" if Zc > Zr and Wc > Wr else "MIXED"

    def battery_file(name, bat, n_default):
        """bat {cfg: {cid: u with g and (se_g or g_95) and z_from_published}}: floor, then per cfg z, Z, Z_sens."""
        pairs, out = [], {}
        for cfg, t in bat.items():
            for cid in SIZED_:
                u = t.get(cid)
                if u and "z_from_published" in u:
                    n = len(u["per_seed"]) if u.get("per_seed") else n_default
                    pairs.append((cid, u["g"], seg(u, n), u["z_from_published"]))
        tab = which(pairs)
        res["floor"][name] = f"FLOOR PASS (stored z reproduce with {tab})" if tab else "FLOOR FAIL: NOT READ"
        if not tab:
            return None
        for cfg, t in bat.items():
            o = {}
            for cid in SIZED_ + NEWZ:
                u = t.get(cid)
                if not u or "g" not in u or ("g_95" not in u and u.get("se_g") is None):
                    continue
                n = len(u["per_seed"]) if u.get("per_seed") else n_default
                o[cid] = zrow(name, cfg, cid, u["g"], seg(u, n))
            if "B1" in o:
                o["B1"]["z_sens_pre175"] = zz(o["B1"]["g"], o["B1"]["se_g"], PUBLISHED_SENS_PRE175["B1"])
                o["B1"]["z_sens"] = zz(o["B1"]["g"], o["B1"]["se_g"], PUBLISHED_SENS["B1"])
            if all(c in o for c in SIZED_):
                o["Z_pre175"] = sum(abs(o[c]["z_pre175"]) for c in SIZED_)
                o["Z"] = sum(abs(o[c]["z"]) for c in SIZED_)
                o["Z_sens_pre175"] = o["Z_pre175"] - abs(o["B1"]["z_pre175"]) + abs(o["B1"]["z_sens_pre175"])
                o["Z_sens"] = o["Z"] - abs(o["B1"]["z"]) + abs(o["B1"]["z_sens"])
            out[cfg] = o
        return out

    # (1) the battery
    unc_ = json.loads((D / "known-answers" / "uncertainty.json").read_text())
    batj = json.loads((D / "known-answers" / "battery.json").read_text())
    bat = {cfg: {cid: {**unc_["battery"][cfg][cid], "se_g": batj["configs"][cfg][cid].get("se_g")}
                 for cid in unc_["battery"][cfg] if cid in batj["configs"][cfg]} for cfg in unc_["battery"]}
    res["files"]["known-answers"] = battery_file("known-answers", bat, 6) or "NOT READ"

    # (2) g9, g9-f1, vbc-55-57
    for name in ("g9", "g9-f1", "vbc-55-57"):
        rep = json.loads((D / name / "report.json").read_text())
        tab = battery_file(name, rep["battery"], 6)
        if tab is None:
            res["files"][name] = "NOT READ"
            continue
        f = {"battery": tab, "gap": {}, "b1_verdict_sens": {}}
        for cfg, gp in rep.get("gap", {}).items():
            ref = gp.get("ref")
            if not ref or cfg not in tab or ref not in tab or "Z" not in tab[cfg] or "Z" not in tab[ref]:
                continue
            old = gapv(tab[cfg]["Z_pre175"], tab[ref]["Z_pre175"], gp["W"], gp["W_ref"])
            new = gapv(tab[cfg]["Z"], tab[ref]["Z"], gp["W"], gp["W_ref"])
            f["gap"][cfg] = {"ref": ref, "W": gp["W"], "W_ref": gp["W_ref"], "Z_pre175": tab[cfg]["Z_pre175"],
                             "Z_ref_pre175": tab[ref]["Z_pre175"], "Z": tab[cfg]["Z"], "Z_ref": tab[ref]["Z"],
                             "verdict_pre175": old, "verdict": new,
                             "verdict_sens_pre175": gapv(tab[cfg]["Z_sens_pre175"], tab[ref]["Z_sens_pre175"], gp["W"], gp["W_ref"]),
                             "verdict_sens": gapv(tab[cfg]["Z_sens"], tab[ref]["Z_sens"], gp["W"], gp["W_ref"])}
            change(name, f"gap verdict {cfg} vs {ref}", old, new,
                   {"Z": [tab[cfg]["Z_pre175"], tab[cfg]["Z"]], "Z_ref": [tab[ref]["Z_pre175"], tab[ref]["Z"]],
                    "W": gp["W"], "W_ref": gp["W_ref"]})
            change(name, f"gap verdict (B1 sensitivity) {cfg} vs {ref}", f["gap"][cfg]["verdict_sens_pre175"],
                   f["gap"][cfg]["verdict_sens"])

        def b1v(u, z):
            if u["g_95"][0] <= 0:
                return "B1 SIGN NOT REACHED"
            return "B1 SIGN AND SIZE" if abs(z) <= 1 else ("B1 SIGN, SIZE SHORT" if z < -1 else "B1 SIGN, SIZE OVER")
        for cfg, t in rep["battery"].items():
            if "B1" in t and "g_95" in t["B1"] and cfg in tab and "B1" in tab[cfg]:
                o, n = b1v(t["B1"], tab[cfg]["B1"]["z_sens_pre175"]), b1v(t["B1"], tab[cfg]["B1"]["z_sens"])
                f["b1_verdict_sens"][cfg] = {"pre175": o, "new": n}
                change(name, f"b1_verdict at the pooled .50 (sensitivity) {cfg}", o, n)
        if name == "g9-f1":
            vars_ = list(rep["held_out"])
            clean = [v for v in vars_ if rep["held_out"][v]["n_away"] == 0]
            pool = clean or vars_
            Ws = {v: rep["gap"][v]["W"] for v in vars_}
            old = min(pool, key=lambda v: (tab[v]["Z_pre175"], Ws[v]))
            new = min(pool, key=lambda v: (tab[v]["Z"], Ws[v]))
            f["recommended"] = {"pre175": old, "new": new, "pool": pool, "Z": {v: tab[v]["Z"] for v in pool},
                                "Z_pre175": {v: tab[v]["Z_pre175"] for v in pool}}
            change(name, "recommended variant (lowest Z, clean pool)", old, new)
        res["files"][name] = f

    # (3) H1: the Vbc table and each flag's block, re-scored from the kept records
    sys.path.insert(0, str(WM / "lab"))
    import clone_lab as CL
    sys.path.remove(str(WM / "lab"))
    keep = D / "h1-memory" / "records"
    h1 = json.loads((D / "h1-memory" / "report.json").read_text())
    JUD = ["B1", "B2", "B3", "B4", "B5", "B6_novice", "B6_reversal", "B7", "B8"]
    me = CL.known_answers_module()  # the module clone_lab.ka_table scores with (this file, imported by name)

    def ka_tab(tree, spec, pub):
        recs = CL.load_kept(keep, "ka-n400", tree, spec, SEEDS)
        assert len(recs) == len(SEEDS), (tree, spec, len(recs))
        old = me.PUBLISHED
        me.PUBLISHED = pub
        try:
            return CL.ka_table(recs)
        finally:
            me.PUBLISHED = old
    blocks = {"Vbc": ("Vbc", "head", "base", h1["Vbc"]["KA"])}
    blocks.update({f"flag {k}": (f"Vbc{k}", "edit", "Vbc", v["KA"]) for k, v in h1["flags"].items()})
    hf, ok = {}, True
    for lab, (spec, rtree, rspec, stored) in blocks.items():
        o = {}
        for tag, pub in (("pre175", PUBLISHED_PRE175), ("new", PUBLISHED)):
            t, tr = ka_tab("edit", spec, pub), ka_tab(rtree, rspec, pub)
            Z = {x: sum(abs(tb["contrasts"][c]["z_from_published"]) for c in SIZED_) for x, tb in (("new", t), ("ref", tr))}
            W = {x: sum(1 - tb["contrasts"][c]["p_expected"] for c in JUD) for x, tb in (("new", t), ("ref", tr))}
            o[tag] = {"Z": Z, "W": W, "gap": gapv(Z["new"], Z["ref"], W["new"], W["ref"]),
                      "z": {c: t["contrasts"][c].get("z_from_published") for c in SIZED_ + NEWZ},
                      "z_ref": {c: tr["contrasts"][c].get("z_from_published") for c in SIZED_ + NEWZ},
                      "g": {c: t["contrasts"][c]["g"] for c in SIZED_ + NEWZ},
                      "se_g": {c: t["contrasts"][c]["se_g"] for c in SIZED_ + NEWZ},
                      "g_ref": {c: tr["contrasts"][c]["g"] for c in SIZED_ + NEWZ},
                      "se_g_ref": {c: tr["contrasts"][c]["se_g"] for c in SIZED_ + NEWZ}}
        p = o["pre175"]
        rep_ok = (abs(p["Z"]["new"] - stored["Z"]["new"]) <= 1e-6 and abs(p["Z"]["ref"] - stored["Z"]["ref"]) <= 1e-6
                  and p["gap"] == stored["gap"]
                  and all(abs(p["z"][c] - stored["contrasts"][c]["z"]) <= 1e-6 for c in SIZED_))
        ok &= rep_ok
        o["floor"] = "reproduced" if rep_ok else "NOT REPRODUCED"
        for c in SIZED_ + NEWZ:
            for side, key in (("edit", "z"), ("ref", "z_ref")):
                zo, zn = o["pre175"][key][c], o["new"][key][c]
                gg = o["new"]["g" if side == "edit" else "g_ref"][c]
                sg = o["new"]["se_g" if side == "edit" else "se_g_ref"][c]
                if zo is None or abs(zn - zo) > 1e-12:
                    res["z_changes"].append({"file": "h1-memory", "where": f"{lab} {side}", "contrast": c, "g": gg,
                                             "se_g": sg, "z_pre175": zo, "z": zn,
                                             "abs_z_change": abs(zn) - abs(zo) if zo is not None else None})
        change("h1-memory", f"{lab} gap", p["gap"], o["new"]["gap"],
               {"Z": [p["Z"], o["new"]["Z"]], "W": o["new"]["W"]})
        hf[lab] = o
    res["floor"]["h1-memory"] = "FLOOR PASS (PRE175 reproduces z, Z and gap)" if ok else "FLOOR FAIL: NOT READ"
    res["files"]["h1-memory"] = hf if ok else "NOT READ"

    # (4) rival screens: KA flags and class (rival_screen.ka_compare's rule, rival_screen.classify)
    sys.path.insert(0, str(HERE))
    import rival_screen as RS
    sys.path.remove(str(HERE))

    def flags_of(ka, pub):
        tw, aw = [], []
        for cid, row in ka.items():
            if row.get("reported_only"):
                continue
            sg = row["change_sign_k3"]
            if cid in pub:
                zb = zz(row["base"]["g"], row["base"]["se_g"], pub[cid])
                zr = zz(row["rival"]["g"], row["rival"]["se_g"], pub[cid])
                dz = abs(zr) - abs(zb)
                if sg != "0" and abs(dz) >= .5:
                    (tw if dz < 0 else aw).append(f"KA-{'TOWARD' if dz < 0 else 'AWAY'} {cid}")
            else:
                pb, pr = row.get("p_expected_base"), row.get("p_expected_rival")
                if sg != "0" and pb is not None and pr is not None and abs(pr - pb) >= .5:
                    (tw if pr > pb else aw).append(f"KA-{'TOWARD' if pr > pb else 'AWAY'} {cid}")
        return sorted(tw), sorted(aw)

    def screen(name, rows, use):
        fl, ok_ = {}, True
        for rid, r in rows.items():
            if r.get("missing") or not r.get("ka"):
                continue
            st = r["flags"]
            pre_reg = None
            for tname, t in tabs.items():
                tw, aw = flags_of(r["ka"], t)
                if tw == sorted(x.split(" (")[0] for x in st["ka_toward"]) and aw == sorted(x.split(" (")[0] for x in st["ka_away"]):
                    pre_reg = tname
                    break
            if pre_reg is None:
                ok_ = False
            o_tw, o_aw = flags_of(r["ka"], PUBLISHED_PRE175)
            n_tw, n_aw = flags_of(r["ka"], PUBLISHED)
            kf = lambda tw: tw if use["KA"] else []  # noqa: E731
            ef_c = st["advice"] if use["ADVICE"] else []
            in_c = st["tgt_in"] if use["IN"] else []
            cl_o = RS.classify(ef_c, kf(o_tw), in_c, st["tgt_moved"], o_aw, st["size"])
            cl_n = RS.classify(ef_c, kf(n_tw), in_c, st["tgt_moved"], n_aw, st["size"])
            zs = {}
            for cid in [c for c in r["ka"] if c in PUBLISHED and c in r["ka"] and not r["ka"][c].get("reported_only")]:
                row = r["ka"][cid]
                zs[cid] = {"base": zrow(name, f"{rid} base", cid, row["base"]["g"], row["base"]["se_g"]),
                           "rival": zrow(name, f"{rid} rival", cid, row["rival"]["g"], row["rival"]["se_g"]),
                           "change_g": row["change_g"], "change_sign_k3": row["change_sign_k3"]}
            fl[rid] = {"stored_flags_reproduce_with": pre_reg, "flags_pre175": [o_tw, o_aw], "flags": [n_tw, n_aw],
                       "class_recorded": r.get("class"), "class_pre175": cl_o, "class": cl_n, "z": zs}
            change(name, f"{rid} KA flags", [o_tw, o_aw], [n_tw, n_aw],
                   {c: {"change_g": v["change_g"], "z_base": v["base"]["z"], "z_rival": v["rival"]["z"],
                        "z_base_pre175": v["base"]["z_pre175"], "z_rival_pre175": v["rival"]["z_pre175"]}
                    for c, v in zs.items()})
            change(name, f"{rid} class", cl_o, cl_n)
        res["floor"][name] = "FLOOR PASS (stored flags reproduce)" if ok_ else "FLOOR FAIL: NOT READ"
        res["files"][name] = fl if ok_ else "NOT READ"
    scr = json.loads((D / "rival-screen" / "screen.json").read_text())
    screen("rival-screen", scr["rivals"], scr["floor_use"])
    rd = json.loads((D / "rate-drift-81" / "report.json").read_text())
    screen("rate-drift-81", {"rate/drift": rd["screen"]}, {"ADVICE": True, "KA": True, "IN": True})

    # (5) H2's quit-curve KA tables: z only
    for fn in ("report.json", "ka-QC2.json"):
        q = json.loads((D / "quit-curve" / fn).read_text())
        kq = q["ka"] if "ka" in q else q
        bat_ = {side: kq[side]["contrasts"] for side in ("head", "edit") if side in kq}
        res["files"][f"quit-curve/{fn}"] = battery_file(f"quit-curve/{fn}", bat_, 6) or "NOT READ"

    res["note"] = ("B1 and B2 are unchanged, so every B1/B2 z, b1_verdict and the row 30 RK z are unchanged; B3, B4 and the "
                   "B1 sensitivity z move by construction; B6 gains a z (reported, outside Z). `changed` lists every "
                   "verdict, flag or class that changes; `z_changes` every z.")
    (OUT / "source-amendment-2.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    print("floors:", json.dumps(res["floor"], indent=1))
    for c in res["changed"]:
        print("CHANGED", c["file"], c["what"], ":", c["old"], "->", c["new"])
    print(len(res["changed"]), "verdicts, flags or classes changed;", len(res["z_changes"]), "z values changed or added")


def jfsens():
    """RE-READ 2 (6): joint_fit's Amendment 5 scoring as a sensitivity (S0 floor, S1, S2); registered labels untouched."""
    import importlib
    sys.path.insert(0, str(HERE))
    JF = importlib.import_module("joint_fit")
    reg = json.loads((JF.OUT / "result-16seed-a5.json").read_text())
    orig_pub, orig_run16 = JF.pub_amend3, JF.run16
    orig_sized, orig_sign = list(JF.SIZED), dict(JF.SIGN_ONLY)
    out = {"label": "row 175 sensitivity of joint_fit Amendment 5 (decides nothing; registered labels unchanged)",
           "sets": {}, "registered_file": "out/joint-fit/result-16seed-a5.json"}

    import known_answers as me  # the module joint_fit and rival_screen score with (imported by name)

    def run(tag, extra_pub, sized):

        def pub_amend3(KA):
            pub, sens = orig_pub(KA)
            return {**pub, **extra_pub}, sens
        JF.pub_amend3 = pub_amend3
        JF.SIZED[:] = sized
        JF.SIGN_ONLY.clear()
        JF.SIGN_ONLY.update({k: v for k, v in orig_sign.items() if k not in sized})
        name = f"row175-jf-{tag}.json"
        JF.run16 = lambda **kw: orig_run16(**{**kw, "outname": f"../known-answers/{name}"})
        old_pub = me.PUBLISHED
        me.PUBLISHED = PUBLISHED_A0  # what a process run from joint_fit.py sees (A0_READERS)
        try:
            JF.run5()
        finally:
            me.PUBLISHED = old_pub
            JF.pub_amend3, JF.run16 = orig_pub, orig_run16
            JF.SIZED[:] = orig_sized
            JF.SIGN_ONLY.clear()
            JF.SIGN_ONLY.update(orig_sign)
        p = OUT / name
        r = json.loads(p.read_text())
        p.unlink()
        return r
    sets = {"S0": ({}, orig_sized),
            "S1": ({"B3": PUBLISHED["B3"], "B4": PUBLISHED["B4"]}, orig_sized),
            "S2": ({"B3": PUBLISHED["B3"], "B4": PUBLISHED["B4"], "B6_novice": PUBLISHED["B6_novice"],
                    "B6_reversal": PUBLISHED["B6_reversal"]}, orig_sized + ["B6_novice", "B6_reversal"])}
    for tag, (extra, sized) in sets.items():
        r = run(tag, extra, sized)
        rows = {}
        for rid, v in r["rivals"].items():
            g = reg["rivals"][rid]
            rows[rid] = {"joint": v.get("joint"), "state": v.get("state"),
                         "L": v["scores"]["primary"]["L"], "ci95": v["scores"]["primary"]["ci95"],
                         "registered_joint": g.get("joint"), "registered_state": g.get("state"),
                         "registered_L": g["scores"]["primary"]["L"]}
        out["sets"][tag] = {"published": {k: list(v[:3]) for k, v in extra.items()}, "sized": sized,
                            "floor_ok": r.get("floor_ok"), "rivals": rows}
        if tag == "S0":
            same = all(x["joint"] == x["registered_joint"] and x["state"] == x["registered_state"]
                       and x["L"] == x["registered_L"] for x in rows.values())
            out["floor"] = "FLOOR PASS (S0 reproduces every joint label, state and primary L)" if same else "FLOOR FAIL: NOT READ"
            if not same:
                break
        print(tag, json.dumps({k: [v["joint"], round(v["L"], 3)] for k, v in rows.items()}), flush=True)
    (OUT / "row175-joint-fit-sensitivity.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(out.get("floor"))

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd")
    ap.add_argument("args", nargs="*")
    a = ap.parse_args(argv)
    if a.cmd == "setup":
        setup()
    elif a.cmd == "job":
        run_one(a.args[0], a.args[1], a.args[2], int(a.args[3]))
    elif a.cmd == "floor":
        floor()
    elif a.cmd == "part1":
        part1()
    elif a.cmd == "battery":
        battery(a.args or ["C0", "C0q", "C1", "C1q"])
    elif a.cmd == "ablate":
        ablate(a.args[0], a.args[1:])
    elif a.cmd == "targets":
        targets(a.args[0])
    elif a.cmd == "tjob":
        tjob(a.args[0], a.args[1], a.args[2], int(a.args[3]))
    elif a.cmd == "patch":
        patch()
    elif a.cmd == "report":
        report()
    elif a.cmd == "reread":
        reread()
    elif a.cmd == "b9":
        b9()
    elif a.cmd == "reread175":
        reread175()
    elif a.cmd == "jfsens":
        jfsens()
    else:
        raise SystemExit(a.cmd)


if __name__ == "__main__":
    main()
