"""
Single-mechanism test of SPACING (mechanisms.yaml, id spacing) against its held-out target P8_pre_post. PRE-REGISTRATION
(written 11 Nov 2026). Only the detection floor (section 10) may run before the freeze, and only on spent seeds. The
refit and the counted run wait for the main session's registration to adopt the staged evidence (section 13).

House template: rival_coupling_widebox.py, rival_coupling_fadeout.py and rival_coupling_cc.py (frozen; read, not
imported, not edited). This file imports nothing from them: the three helpers it shares (maximin_lhd, features,
emulate) are re-written below with the same definitions.


0. What is tested, in one paragraph
-----------------------------------
The spacing mechanism says: a new day's first SUCCESSFUL retrieval of a component multiplies its forgetting half-life by
1 + SP_G2 (1 - R), R = 1 / (1 + gap / half-life) being how much was still retained (study-phase retrieval: the harder
the successful retrieval, the larger the gain); a failed one multiplies it by SP_FAIL (world.space, SPACE_RULE "v7h").
The target is P8_pre_post, the correlation between a learner's maths score at the start and at the end of year 2
(NWEA MAP Growth fall-spring maths r, grades 3-8, .85-.89). Three questions, each with its verdict fixed below:
  Q1 Reproduction: is the full model inside P8_pre_post's band, under the approved uncertainty design?
  Q2 Necessity: does switching spacing off move P8_pre_post out of the band, downward (the predicted direction)?
  Q3 Rival: does a plausible rival, refitted on TUNED targets only, reproduce P8_pre_post as well?
A specificity check rides with Q2 (Q2s): two non-spacing arms that come close to moving P8_pre_post must not also move
it out of the band, or the target is shared rather than spacing's own.


1. Why this target, and the staged evidence it rests on
-------------------------------------------------------
- P8_pre_post is held-out (targets.yaml role held-out; in no fit record), age ON (MAP grades 3-8; grade 4 .87), and a
  validation-core candidate (target_uncertainty.CORE_CANDIDATES; UNCERTAINTY-DESIGN 7.1.1). Its size clause is graded
  firm by two blind graders.
- Staged, not adopted: discrimination_v2.py (11 Nov; out/discrimination-v2/result.json) finds P8_pre_post moved
  (|z| >= 3) by exactly two of 20 ablations, both of spacing: space_v7f and space_off. That makes it the test-capable
  target for this mechanism (a working note not in this repository section 7). The staged slot replaces `discriminating` only
  when a registration adopts it; this test therefore runs only after that adoption (section 13).
- Moving under an ablation is sensitivity, not separation (reviews/2026-11-10-adversary-core-candidates.md): a lesion
  may lose only because it is denied the chance to compensate. Q3 answers that objection by refitting the rival.


2. Disclosures (what the author had seen before writing this)
-------------------------------------------------------------
- The staged z of P8_pre_post under the two spacing ablations, printed in targets.yaml: space_v7f [sealed], space_off -5.6
  (base between-seed SDs; sign: spacing off LOWERS r). So the direction in Q2 is not a blind prediction: it is the
  mechanism's prediction (section 5) and it agrees with a published exploration on spent seeds.
- The registry's Monte Carlo SD of P8_pre_post, [sealed] per seed (targets.yaml uncertainty.mc_se).
- From those two numbers one can infer a lesion shift of roughly -.033, about 3.2 target SDs. Whether that leaves the
  band depends on where the full model sits, which no one in this study has seen.
- The z of the TUNED rows under the spacing ablations, from out/discrimination-v2/result.json (read to choose which
  rival constants are free): space_off moves P13_summer_loss +11.6, G1R_map +4.4, H1_bottom -3.8; space_v7f moves
  P13_summer_loss -15.8. No tuned-row level was read.
- From out/audit/mechanism-dossier-2026-11-11.md (via the coordinator): no_growth_coupling and no_attribution
  each move P8_pre_post by about [sealed] base SDs (hence the specificity arms, section 5), and memory-forgetting and
  spacing share 8 held-out targets with P8_pre_post the only one separating them (hence rival A is primary).
- Not seen: any model value of P8_pre_post, of P8_pre_post_dis or of P8_pre_gain, on any seed, in any arm. The floor
  (section 10) reads per-seed P8 values inside code and writes only dispersions and rates; its output was checked to
  hold no mean or level before it was opened.


3. The statistic and the harness
--------------------------------
Statistic: P8_pre_post = Pearson r of proportion correct on a 40-item constructed-response maths test drawn fresh per
learner (form None) at the start of year 2 (day 180, after the summer) and at the end of year 2 (patterns.main:
`r["P8_pre_post"] = corr(pre_maths, post_maths)`; world.test_score). Full size (N_LEARNERS 1,500), one value per seed.
Harness switches: OVERRIDE "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_IAFM=1" (STATUS's deciding
harnesses plus IAFM, as discrimination_v2), the same in every arm. HARNESS_P8REL stays 0: P8_pre_post_dis is a staged
mapping decision a blind agent has not confirmed, so it is not computed. Per arm, the statistic is the mean over the
counted seeds; its Monte Carlo variance is s^2 / n (s the between-seed SD of that arm, ddof 1).
Function: patterns.main, run in-process per job (as discrimination_v2.job and rival_coupling_cc.patt). A counted job
keeps ONLY P8_pre_post; a refit job keeps ONLY the tuned rows of section 7 (P8_pre_post is computed inside patterns.main
and discarded, with the output file deleted, as the cc study's whitelist did).


4. The band, its grade and the cut
----------------------------------
Band [.85, .89], size clause firm (blind graders A and B), source NWEA MAP Growth Technical Report 2024-25,
Table 7.10. Under the approved uncertainty design (UNCERTAINTY-DESIGN 7; target_uncertainty.py) it is an INTERVAL
target, live and staged alike: centre .87, sd .010204 (the band read as a 95% interval; no reliability widening; no
age transport: age ON). Implausibility I = |m - .87| / sqrt(.010204^2 + s^2/n) (target_uncertainty.implausibility with
model_var s^2/n). Cut 3 (target_uncertainty.CUT): inside the band means I <= 3, i.e. m within about [.839, .901].
Declared mismatches stay declared (targets.yaml harness.mismatches): adaptive RIT vs 40 random items; the source's
marginal reliability .95-.98 vs an uncomputed harness reliability; same blueprint vs a content pool that grows. The
test asks whether the model reproduces the band under these declared mismatches; it does not remove them.
The frozen record is P8_REC below. If, at the adopting registration, target_uncertainty.build(staged=True) gives a
different centre, sd or form for P8_pre_post, the test is VOID (section 12).


5. Arms, and the predicted direction
------------------------------------
  full       world.py defaults at the adopting commit (SPACE_RULE "v7h").
  space_off  SPACE_RULE "none": half-lives fixed at teaching (consolidate.ABLATIONS space_off; mechanisms.yaml null
             model). Nothing else changes; no constant is refitted (the lesion).
  rival A    and rival B at their confirmed GO points (section 6-7).
  Specificity arms (Q2s; added at the coordinator's request, 11 Nov, from out/audit/mechanism-dossier-2026-11-11.md,
): P8_pre_post is moved at |z| >= 3 only by the spacing ablations, but two other arms move it by about
  -2.73 base SDs each, below the 4-SD shift the discrimination floor detects reliably, so "only spacing moves it" is
  borderline:
  no_growth_coupling  growth coupling off, anchor encoding kept (rival_coupling_cc.install({"GC": 0}) at base
                      learner-factor constants, exactly as discrimination_v2's arm; the frozen file is imported, not
                      edited, and its sha256 is checked before every phase that uses it).
  no_attribution      consolidate.ABLATIONS no_attribution's overrides (AB_BETA, AB_PAV, HELP_TAU, EFF_TAU, EXT_VAL,
                      Q_RUN, Q_AB all 0). Not a clean single-mechanism switch (the dossier says so); it is the arm that
                      moved P8, so it is the one tested.
  Neither is refitted: they ask whether the lesion of another mechanism moves the statistic as far as the spacing lesion.
Prediction (Q2), signed: spacing off LOWERS P8_pre_post. Reason in the model: without spacing, half-lives stay at their
teaching values, so more of each learner's learned gain decays between the two sittings (over the summer before day
180 and through year 2), and decay is uneven across learners (it depends on encoding, practice timing and floors), which
adds occasion-specific variance to both scores and lowers their correlation. A rise would contradict the mechanism's
account and is a distinct verdict (Q2 below), never folded into "moved".


6. The rivals: which, why, and how they are installed
-----------------------------------------------------
The mechanism's claim has two parts: (i) spacing lengthens retention at all, and (ii) it does so through successful,
effortful retrieval (study-phase retrieval). The spacing literature's main alternatives map onto these:
  Rival A, FORGETTING ONLY ("massed and spaced decay identically"). No schedule effect on retention: half-lives are
    fixed at teaching (SPACE_RULE "none"), and the forgetting constants are REFITTED so that the tuned rows are met.
    This is the null every spacing meta-analysis tests against (Cepeda et al. 2006, Psychological Bulletin 132,
    354-380, doi 10.1037/0033-2909.132.3.354): retention depends on time since last study, not on how study was spread.
    It is the refitted version of Q2's lesion, so it answers the "denied compensation" objection directly. It is also
    the programme's own neighbour: memory-forgetting and spacing share 8 held-out targets, and P8_pre_post is the only
    one that separates them (mechanism dossier, 11 Nov), so a forgetting-only model refitted to the tuned rows is the
    rival this target must beat. This is the NON-SPACING rival Q3 is about.
    Free constants (forgetting only): KC_HALF (base half-life, calendar days), FLOOR_FRAC (retained floor as a share of
    the peak), BETA_LAMBDA (how much anchored encoding lengthens the half-life).
  Rival B, DEFICIENT PROCESSING (a spacing account without study-phase retrieval). A repetition's benefit grows with the
    gap since the last study, whether or not the retrieval succeeds, because a repetition soon after the last one is
    processed less (Hintzman 1974, in Solso (ed.), Theories in Cognitive Psychology, 77-99; Cepeda et al. 2008,
    Psychological Science 19, 1095-1102, doi 10.1111/j.1467-9280.2008.02209.x). The model already carries this form
    as the registered rival v7f (mechanisms.yaml spacing rivals): a new day's first practice multiplies the half-life
    by 1 + SP_G (1 - exp(-gap / SP_T)), success or not (SPACE_RULE "v7f"). It is REFITTED here on the tuned rows.
    Rival B is not a non-spacing rival: it tests part (ii) of the claim. Its verdict is reported beside A's, under its
    own string, and does not decide Q3.
    Free constants: SP_G, SP_T, KC_HALF.
  Considered, not chosen: (a) a schedule-independent consolidation rival (half-life grows with a trace's age, Jost's
    second law): it needs a new form and a new unsourced rate constant with no tuned row bearing on it, so its refit
    would be unidentified; (b) encoding variability (contextual drift): the model has no context state to vary, so it
    could only be added as new structure, beyond a single-mechanism test.
Boxes, by the widebox rule (rival_coupling_widebox section 1: (a) a sourced limit; (b) a definitional limit; (c)
otherwise the programme convention, x3 / divided by 3 around the current value or tier box):
  A: KC_HALF [65, 1755]   (the coupling refit's tier box [65, 585] widened x3 at the top, as BOX_W; (a) none usable:
                           the registry's Tatel & Ackerman source is flagged wrong-quantity)
     FLOOR_FRAC [0, .95]  ((b) a share in [0, 1); at 1 nothing above the floor of the peak is ever lost, which is a
                           different model; .5 x 3 is truncated there, with .05 kept short of it)
     BETA_LAMBDA [0, 3]   ((b) >= 0: anchored knowledge forgets no faster than unanchored (world docstring v5a);
                           (c) 1.0 x 3)
  B: SP_G [.05, .45]      ((c) .15 / 3 and x 3; (b) > 0)
     SP_T [10/3, 30]      ((c) 10 days / 3 and x 3)
     KC_HALF [65, 1755]   (as A)
Install (never by editing world.py or a pinned file): install(cfg) below writes the rival's constants into the OVERRIDE
string that world.apply_overrides reads at import (the mechanism consolidate.py's ablations use), in the job's own
process, and then asserts on the imported module that every constant has the value asked for. No new code path inside
the simulator is needed for either rival: both are existing switches (SPACE_RULE "none" and "v7f") at refitted
constants. The selftest checks that install sets them, that a short world under "none" keeps every half-life fixed
after practice, and that under "v7f" a failed first-of-day practice still lengthens the half-life while under "v7h" it
does not.


7. The refit protocol (rivals A and B separately; TUNED rows only)
-----------------------------------------------------------------
Rows. The tuned targets (targets.yaml role tuned) that patterns.main computes and target_uncertainty scores (interval
or direction form, staged view), 19 rows: TUNED_ROWS below. The 14 tuned rows computed only by explore_selfconcept.py
(BF*, DC*, DV1, P2-SC, RE*) are not used: that harness is exploratory, seed 0 only, and is not part of patterns.main;
this is a declared limit of the refit. No held-out row is loaded in any refit job (the whitelist is TUNED_ROWS; an
assertion refuses P8_pre_post or any held-out key).
Implausibility of row k at a point with seed values v: I_k = target_uncertainty.implausibility(rec_k, mean(v),
s_k^2 / n), rec_k from the staged build, s_k the point's between-seed SD (with fewer than 3 seeds, the full model's SD
on the same seeds is used instead).
Reference. The full model's I_ref,k on the same seeds as the point (seeds 0-2 for ranking, 128-132 for GO).
GO (tuned-non-inferior): for every row, I_k <= max(3, I_ref,k + TAU), TAU = 0.5. In words: the rival passes every tuned
row the full model passes, and on a row the full model already fails it is at most half an implausibility unit worse.
GO distance D = sum_k max(0, I_k - max(3, I_ref,k + TAU))^2 (0 at GO); tie-break by sum_k min(I_k, 10)^2.
Search:
  (1) Design. Maximin Latin hypercube, 24 points over the rival's box (unit coordinates, 1,000 tries; generator seeds
      20261121 for A, 20261131 for B), plus 6 uniform hold-out points (generators 20261122 and 20261132). Full size,
      spent seed 0, one run each (30 runs per rival). The full model on seeds 0, 1, 2 is the reference.
  (2) Emulator screen. Per row, a ridge quadratic in the unit coordinates (10 terms; alpha 1e-3) fitted on the 24
      design points, trusted if its R^2 on the 6 hold-out points is >= .70 (gate). Rows below the gate are not
      used by the screen. On 20,000 uniform candidates (generator 20261123 / 20261133) the screen computes each trusted
      row's predicted I with denominator sqrt(sd_k^2 + emulator MSE_k + s_ref,k^2) and the predicted D. Proposal P1: the
      candidate with the smallest predicted D (tie: smallest predicted sum of I^2). Proposal P2: among the 500 lowest
      predicted D, the one farthest (maximin) from P1 and from the four best design points. If no row passes the gate,
      no proposal is made and the search is the direct design only.
  (3) Round 2. Candidates: the 4 design points with the smallest direct D on seed 0 (direct values, never emulated),
      plus P1 and P2. Each is run on spent seeds 1 and 2 (proposals on 0, 1, 2): up to 14 runs per rival. Ranked by D on
      the 3-seed means against the reference on seeds 0-2.
  (4) Confirmation (decisive for GO). The 3 best round-2 points, on seeds 128-132 (5 seeds, full size), with the full
      model on the same seeds as reference (5 runs, shared). GO is judged here, on all 5 seeds or not at all (phase
      completeness, widebox Amendment 3 (3)). Every confirmed GO point (up to 3) goes to the counted run; the CHOSEN
      point is the GO point with the smallest D, then the smallest sum of I^2.
  (5) Screen coverage (no extra runs; widebox Amendment 1 (2) in miniature). Plant: the design point nearest the box
      centre (smallest max_j |u_j - .5|; ties to the lower index). Its seed-0 values become planted centres (each row's
      sd unchanged; reference I_ref = 0, so the cut is 3). The screen is re-run with emulators refitted without the
      plant. COVERED if (a) the plant's own predicted D is 0 and (b) P1, P2 or one of the four best design points by
      direct D against the planted centres (plant excluded) lies within d* of it, d* the median nearest-neighbour
      distance of the 24-point design. Not covered turns a no-GO into the coverage-failed string (section 8).
  (6) Edge. A chosen GO point within 5% of the box width of an edge on any free constant carries "(edge-fitted:
      <constants>)", except at the definitional floors FLOOR_FRAC 0 and BETA_LAMBDA 0 (natural floors, as
      rival_coupling_cc.NATURAL_FLOOR). No widening follows under this registration.
No P8_pre_post value is computed for any rival point before step (4) is complete and GO decided; selection uses tuned
rows only. The refit and the counted run use the code at the adopting commit; world.py, patterns.py and this file are
hashed when the refit starts and re-checked before every phase (a change voids the test).


8. Verdict strings (fixed now)
-----------------------------
Q1 Reproduction (full arm, counted seeds):
  "REPRODUCED (I <= 3)"
  "NOT REPRODUCED (above band)"          I > 3 and m > .87
  "NOT REPRODUCED (below band)"          I > 3 and m < .87
Q2 Necessity (space_off paired with full by seed; d_s = off_s - full_s; paired 95% CI mean(d) +- t(.975, n-1) sd(d)/sqrt(n)):
  only if Q1 is REPRODUCED:
  "NECESSARY (spacing off leaves the band downward, as predicted)"   I_off > 3, m_off < .87, CI upper < 0
  "LOWERS BUT STAYS IN BAND"                                         CI upper < 0, I_off <= 3
  "NO DETECTABLE EFFECT"                                             CI includes 0
  "OPPOSITE DIRECTION (spacing off raises P8)"                       CI lower > 0; with " and leaves the band upward"
                                                                     appended when I_off > 3
  if Q1 is not REPRODUCED:
  "NOT ASSESSED (full model not reproduced)"     (mean(d) and its CI are still reported, deciding nothing)
Q2s Specificity (each specificity arm paired with full by seed; only if Q2 is NECESSARY, else "NOT ASSESSED"):
  "SPECIFIC TO SPACING (no specificity arm leaves the band)"     I <= 3 for no_growth_coupling and no_attribution
  "SHARED (also leaves the band: <arms>)"                         I > 3 for one or both, in either direction
  Reported beside it, deciding nothing: each arm's paired difference arm - full with its 95% CI and its sign.
Q3 Rival A (the non-spacing rival; decides Q3) and Q3b Rival B (the form rival; reported beside it), per rival R:
  "RIVAL R REPRODUCES P8 (k of m GO points inside the cut)"   k >= 1 of the m confirmed GO points has I <= 3
  "RIVAL R FAILS P8 (0 of m GO points inside the cut; <below|above|below and above> band)"
  "RIVAL R: GO NOT FOUND UNDER THIS SEARCH"                   no GO at confirmation, screen covered
  "RIVAL R: GO NOT FOUND (screen coverage failed)"            no GO, coverage check failed
  Suffix "(edge-fitted: <constants>)" when the chosen point is edge-fitted. A GO-NOT-FOUND verdict is a bounded-search
  result: it does not show that no rival setting exists.
  Reported beside each GO point, deciding nothing: I, the paired difference rival - full with its CI, and the tuned I's.
  "k of m" counts every GO point, not only the chosen one: Q3 asks whether ANY tuned-acceptable setting of the rival
  reproduces P8, which is the harder test for the spacing claim.
Combined reading (pre-stated):
  - "P8 SUPPORTS SPACING OVER RIVAL A" only with Q1 REPRODUCED, Q2 NECESSARY, Q2s SPECIFIC TO SPACING and Q3
    "RIVAL A FAILS P8". With Q2s SHARED the target is not spacing's alone: P8 is then evidence for a set of mechanisms
    (spacing and the named arm), not a single-mechanism test.
  - Q3 "RIVAL A REPRODUCES P8": P8_pre_post does not separate spacing from plain forgetting once forgetting is refitted
    on the tuned rows; Q2's lesion result is then sensitivity, not separation, and P8 cannot carry spacing into the
    validation core (UNCERTAINTY-DESIGN 7.1.1 condition 3).
  - Q3 GO NOT FOUND: separation from rival A is not shown either way; P8's evidence stays sensitivity.
  - Rival B's verdict bears only on part (ii) of the claim (retrieval-dependence), the same way.
  - Any verdict carries " (floor not shown to transfer)" when section 10's transfer check fails.
This is evidence on the simulator's own held-out target, against named rivals; it does not validate the mechanism on
data (only the validation core validates, and admission is the main session's and David's).


9. Seeds
--------
Reserved for this study's counted runs: 118-147 (none named by any file under out/ at writing; a working note not in this repository's seed line
ends at 92+, the targets work queue at 97-117 unspent and "prefer 118+"). Never used here: 92-117.
  - Counted P8 runs: 118-127 (n 10 per arm, paired across arms by seed).
  - GO confirmation (tuned rows only, P8 discarded): 128-132.
  - Replacement pool 133-147, in order. A seed whose job fails with a recorded exception in ANY arm of a phase is dropped
    from EVERY arm of that phase and replaced by the next pool seed in every arm (pairing kept). At most 3 replacements
    per phase; a fourth failure leaves the phase INCOMPLETE (no verdict). Unused pool seeds stay reserved until the
    result is committed, then are released by a line in the work queue.
  - Refit design and round 2: spent calibration seeds 0, 1, 2 only.
  - Floor: spent development seeds 0-9 only (seed 12 never; 32-36 never).


10. Detection floor (pre-stated; run before the review on spent seeds; results in FLOOR_RESULT below)
-----------------------------------------------------------------------------------------------------
Inputs: P8_pre_post per seed of the base (seeds 0-9) and space_off (seeds 0-4) from out/discrimination-v2/runs (same
world.py and patterns.py as today: no commit touches either since an earlier commit), plus space_off on seeds 5-9 run here (same
OVERRIDE as discrimination_v2's space_off). The code reads these values and writes ONLY between-seed SDs, the SD of
paired differences, and rates; never a mean, a level, a difference of means, or an I.
  F1 Seeded worlds, spacing on. All 126 splits of base seeds 0-9 into two arms of 5 (unordered; A takes the lowest seed),
     with a planted shift delta x sd_t (sd_t = .010204) added to arm B, delta in {-5, -3, -2, 0, +2, +3, +5}.
     Detector: Welch 95% CI of mean(B) - mean(A) with t(.975, 8); "seen" = CI excludes 0 with the planted sign.
     Unpaired arms of 5 are noisier than the counted design's 10 paired seeds, so the rates are lower bounds on power.
     PASS: false positives at delta 0 <= .05 AND seen >= .80 at |delta| = 3 in both signs (a shift the size of the
     distance from the band's centre to its cut).
  F2 Seeded worlds, spacing off ("does it not see one when spacing is off"). The same on space_off seeds 0-9: at delta 0
     every split compares spacing-off worlds with spacing-off worlds, so a "seen" there is a false spacing effect.
     PASS: as F1.
  F3 Pairing. SD of d_s = space_off_s - base_s over seeds 0-4 (ddof 1) and its one-sided 95% upper bound
     sd sqrt(4 / chi2(.05, 4)); recorded for F4 and for power. Not a pass rule.
  F4 Synthetic verdict machinery at the counted design (n 10, paired). Seed values drawn as full_s = mu_f + s_b z_s,
     off_s = full_s + Delta + s_p e_s, rival_s = mu_r + s_b u_s, with s_b the larger of the two arms' 95% upper SD
     bounds (F1, F2) and s_p F3's upper bound; 4,000 replicates per cell; the frozen verdict functions below decide.
     Cells (in sd_t units from the centre .87): mu_f in {0, +-2, +-4}; Delta in {0, -2, -3, -5, +3}; mu_r in {0, -5}.
     PASS: (a) Q1 correct with probability >= .90 when |mu_f| <= 2 or >= 4 (on the right side); (b) with mu_f = 0:
     NECESSARY >= .90 at Delta -5, <= .01 at Delta 0, NO DETECTABLE EFFECT >= .90 at Delta 0, LOWERS BUT STAYS IN
     BAND >= .80 at Delta -2, OPPOSITE DIRECTION >= .90 at Delta +3, and OPPOSITE DIRECTION <= .01 at every Delta < 0
     (sign errors); (c) Q3 REPRODUCES >= .90 at mu_r 0 and FAILS >= .90 at mu_r -5 (one GO point); (d) specificity
     (full at 0, spacing off at -5, one specificity arm paired like space_off with shift Delta_s): SPECIFIC >= .90 at
     Delta_s 0 and at Delta_s = -2.73 s_b / sd_t (the dossier's near miss in raw units, about -1.6 sd_t), >= .80 at
     Delta_s -2, and SHARED >= .90 at Delta_s -5.
  F6 Power at the near-miss size (report, and part of F1's table): the F1 detector's seen-rate in base splits at
     delta = -2.73 s_base / sd_t, i.e. whether the counted design would SEE a shift the size of those arms' moves
     (it should be seen as a move while staying in band; F4 (d) checks the verdict).
  F5 GO rule, A/A. All 126 splits of base seeds 0-9 into a "reference" and a "rival" arm of 5, tuned rows only: the GO
     rule of section 7 with TAU .5. PASS: GO in >= .90 of splits (a model must be judged non-inferior to itself).
     If F5 fails at TAU .5, TAU becomes 1.0 by this rule, F5 is re-computed and must pass; the amendment is recorded
     before the freeze. If it fails at 1.0, the design is not frozen.
Transfer check at the counted run (the floor is on today's base; the counted run is on the adopting commit's): if the
full arm's between-seed SD on the counted seeds exceeds 2 x F1's base SD, every verdict carries " (floor not shown to
transfer)".
If any of F1, F2, F4, F5 fails, the design is amended (more counted seeds, or the rule) before the freeze, and the floor
re-run on spent seeds; the counted run never starts on a failed floor.


11. Compute budget and stop rule
--------------------------------
Unit cost measured on this machine (discrimination_v2 runs, same code): about 5.5 core-min per full-size run.
  refit: full reference 3 + 5 runs; per rival 30 design + up to 14 round-2 + 15 confirmation = up to 59; two rivals
         up to 126 runs                                                            about 690 core-min
  counted: full, space_off, the two specificity arms and up to 3 GO points per rival = up to 10 arms x 10 seeds = up
           to 100 runs                                                             about 550 core-min
  total up to 226 full-size runs, about 1,240 core-min (about 21 core-hours): about 10.5 h on 2 local cores at nice 15,
  or about 1.5 h on one 32-core rented machine (standing approval for batches of about 40+ runs, work queue section 2;
  rent.py, with a scheduled reap).
HARD STOPS (cumulative across resumes, from start markers written once, as widebox Amendment 3 (2)): refit 9 h of wall
time from its first job; counted run 7 h from its first job. When a stop fires, live jobs are killed, the study reports
what is complete and gives NO verdict; a further extension needs a recorded decision by David.
Floor cost (run now): 5 runs, about 30 core-min.


12. What voids the test (VOID: no verdict is reported as a result; the record says why)
--------------------------------------------------------------------------------------
  - Any model value of P8_pre_post (or P8_pre_post_dis, P8_pre_gain) read by a person or agent in this study before
    the counted run's report, including from out/discrimination-v2/runs.
  - The adopting registration changes P8_pre_post's band, sd, form, role or statistic (for example, scoring
    P8_pre_post_dis), or does not adopt the staged discrimination evidence.
  - world.py, patterns.py, consolidate.py, rival_coupling_cc.py or this file changes between the refit's start and the counted report (hash checks).
  - Any counted seed (118-147) used by another study before this one's report.
  - A refit job keeps a held-out row, or a counted job keeps anything but P8_pre_post (assertions; a breach voids).
  - The selftest fails at the adopting commit.
  - More than 3 replacements in a phase (INCOMPLETE, which is a stop, not a verdict).


13. The counted run waits for registration
------------------------------------------
Nothing past the floor runs until the main session's registration adopts the staged evidence (targets.yaml
`discriminating_staged`, and the other staged slots it chooses), and records the adoption in
out/spacing-p8/ADOPTION.json: {"registration": <decision id>, "commit": <sha>, "p8_record": <target_uncertainty staged
record of P8_pre_post>}. `run` refuses without that file, and refuses if its p8_record differs from P8_REC.


14. Priors (written now)
------------------------
Q1 REPRODUCED .45 (NOT REPRODUCED below .35, above .20). Given REPRODUCED, Q2: NECESSARY .45, LOWERS BUT STAYS IN BAND
.45, NO DETECTABLE EFFECT .05, OPPOSITE .05. Rival A: GO found .75; given GO, REPRODUCES .60. Rival B: GO found .70;
given GO, REPRODUCES .55. Hard stop .10.


15. Outputs
-----------
Aggregates only: out/spacing-p8/floor.json (now), and later refit.json, counted.json, RESULT.json; raw run files in
out/spacing-p8/runs/ (gitignored). A entry. No corpus is read, nothing unpublished is read, and
no construct is coded by a model.

    python3 rival_spacing_p8.py selftest     install checks, seed guards, whitelist, every verdict string (writes nothing)
    python3 rival_spacing_p8.py floor        F1-F5 on spent seeds (runs space_off seeds 5-9 if missing)
    python3 rival_spacing_p8.py run          refit then counted run (refuses without ADOPTION.json)
    python3 rival_spacing_p8.py job '<json>' one job (used by floor and run)
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import contextlib  # noqa: E402
import hashlib  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import subprocess  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from itertools import combinations  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402

AMENDMENT_1 = """
AMENDMENT 1 (11 Nov 2026; before the freeze; no counted run, no P8 value read). Takes the cross-family review
(reviews/2026-11-11-adversary-rival-spacing-p8.md). Where it conflicts with the docstring, it wins.
(1) Q2 verdict gap (review 3). A significant fall with I_off > 3 ABOVE the centre fell through to "LOWERS BUT STAYS IN
    BAND". New string: "LOWERS BUT LEAVES THE BAND UPWARD (full model near the upper cut)". It can occur only when the
    full arm sits near the upper cut and the arms' Monte Carlo variances differ. Fixed in q2, with a selftest case.
(2) "Band" wording (review 3). Every verdict and report says "inside the cut" (I <= 3, about [.839, .901] with the
    approved uncertainty), never "inside [.85, .89]". RESULT also records, deciding nothing, whether the full arm's mean
    lies inside the printed interval [.85, .89].
(3) Specificity string (review 3). "SPECIFIC TO SPACING" overclaimed: Q2s tests two unrefitted near-miss lesions,
    one not a clean switch. The string is now "SPECIFIC AMONG THE TESTED ARMS (neither no_growth_coupling nor
    no_attribution leaves the band)". It does not say that no other mechanism could produce P8.
(4) What a rival GO is worth (review 2, 3). The 19 tuned rows constrain forgetting weakly: P13_summer_loss is the only
    memory row, and its sd is .077. So a GO for rival A or B is easy to find, and "RIVAL R REPRODUCES P8" is the
    likely and the weaker result; "RIVAL R FAILS P8" is the informative one, because it holds for every tuned-acceptable
    point the search confirmed. Added, report-only: per rival, the identification table from the design emulators (for
    each free constant, the spread of each trusted row's predicted value along that constant with the others at the
    chosen point), so a reader sees which constants the tuned rows pinned and which they left free. It decides nothing.
(5) Scope of P8 (review 1, 5). P8_pre_post is a rank-stability statistic: a spacing benefit that raises every learner's
    score equally leaves it unchanged, and stable learner differences keep it high with or without spacing. Rival B
    differs from the full model only on failed first-of-day retrievals; if those are rare, P8 cannot separate them, and
    a B REPRODUCES verdict is then expected and says nothing about part (ii) of the claim. These limits are stated
    in RESULT beside the verdicts. Q3 is the separability check on P8 at the simulator level: it is not empirical
    separability, and a SUPPORTS reading is limited to "P8 separates spacing from refitted rival A in this simulator"
    (UNCERTAINTY-DESIGN 7.1.4).
(6) Not taken: the review's main change (a randomised massed-versus-spaced delayed-recall dataset with recorded
    retrieval success) is the right empirical test of part (ii) but is a different study and corpus; it is recorded
    as the next step for the spacing mechanism in the work queue, not folded in here. F4 tests the decision code under the
    measured noise, as the review says; it is labelled a verdict-machinery check, and F1, F2 and F6 are the seeded-world
    floor.
"""

AMENDMENT_2 = """
AMENDMENT 2 (11 Nov 2026; before the freeze; floor only, spent seeds; no level read). The floor failed its pre-stated
rule on its first run (out/spacing-p8/floor-attempt1.json, kept):
  F1 (base, 5 v 5 unpaired splits of seeds 0-9): false positives at delta 0 were 9 of 126 (.071 > .05); seen 1.00 at
     every |delta| >= 2. F2 (space_off, same) passed (.048; seen 1.00).
  F4 (d): SPECIFIC at the near-miss shift was .89 (< .90). The shift had been scaled by the UPPER 95% bound of the base
     SD (.0102), which put the planted arm at -2.72 sd_t, a true I of 2.72 next to the cut: a misses-by-construction
     cell, not the dossier's near miss. Every other F4 cell passed.
  F5 failed at TAU .5 and passed at TAU 1.0 (.96 of 126 splits), so by section 10's own rule TAU is 1.0 from here.
  F3: paired SD .0033 (upper 95% .0079), .38 of the unpaired sqrt(2) SD: pairing removes most seed noise.
Changes, by section 10's rule ("more counted seeds, or the rule"), chosen before the re-run:
  (1) F1 is re-run at the counted design's size: base on 20 spent seeds (0-9 from discrimination_v2, plus 10, 11 and
      13-20 run here; seed 12 excluded as before), all 92,378 splits into two arms of 10 (A holds seed 0), Welch CI
      with t(.975, 18). The pass rule is unchanged. The 5 v 5 table is kept in the attempt-1 file. F2 stays 5 v 5 (it
      passed).
  (2) F4 (d)'s near-miss cell is planted at -2.73 x the POINT estimate of the base SD (the unit the dossier's z is
      in), with the seed noise still drawn at the upper bounds. The pass rule is unchanged.
  (3) TAU = 1.0 (section 10's pre-stated fallback). GO: I_k <= max(3, I_ref,k + 1.0).
Cost: 10 further full-size runs on spent seeds (about 55 core-min).
"""

AMENDMENT_3 = """
AMENDMENT 3 (11 Nov 2026; before the freeze; prompted by out/audit/ablation-specs-2026-11-11.md, via the
coordinator). Checked what each arm and the rival actually change.
(1) Rival A is not built on `no_forgetting` (KC_HALF 1e6), which the audit shows does not stop forgetting (spacing caps
    half-lives at HALF_MAX and SP_FAIL shrinks them). Rival A is SPACE_RULE "none" with refitted forgetting
    constants: half-lives are set at teaching and never changed by practice, so the schedule cannot matter, which is
    the claim the rival needs. BETA_LAMBDA is now credited to lesson-attachment in the mechanism map (it sets the
    teaching half-life from anchor strength), so refitting it would let the rival change a second mechanism. It is
    DROPPED from rival A's free constants: rival A refits KC_HALF and FLOOR_FRAC only (2-D box; 24 design points
    and the quadratic emulator, now 6 terms, are unchanged in rule). BETA_LAMBDA stays at the adopting commit's value.
    install() refuses BETA_LAMBDA in any cfg.
(2) no_growth_coupling goes through rival_coupling_cc.install, which re-asserts N_LEARNERS, C_COUPLING, RATE_B and
    KC_HALF at its own defaults and rewrites two build() statements by exec. At today's defaults this is inert (the
    audit found the world bit-identical apart from the added rate_g). If the adopting commit changes any of those
    four, the cc install would silently overwrite them: the job now records them before the install and refuses
    (VOID for that arm) if any changed; a changed build() literal already fails the cc install's own assertion.
    The arm changes lesson encoding only through the ceiling L in anchor_strength's denominator (anchor encoding
    itself is kept, AE 1); the audit calls GC 0 clean. Label kept: "growth coupling off".
(3) no_attribution bundles five paths and Q_RUN (error-run quitting, not attribution). It stays as registered, because
    it is the arm the dossier measured at -2.73; a SHARED verdict naming it reads "the attribution bundle
    (attribution consequences plus error-run quitting)", never "attribution-persistence".
(4) No arm or rival uses no_forgetting, no_goals, no_peers, no_coupling (C .05) or no_anchor_encoding.
"""

AMENDMENT_4 = """
AMENDMENT 4 (11 Nov 2026; before the freeze; floor only, no new run). Floor attempt 2 (out/spacing-p8/floor-attempt2.json,
kept): F1 at 10 v 10 over 92,378 splits of 20 base seeds gave false positives .0507 at delta 0 against the rule's .05,
with seen 1.00 at every |delta| >= 2; F2, F4 (all four parts, the near-miss cell now SPECIFIC 1.00) and F5 passed.
Reading: a nominal 5% test sits at .05 by construction, so a rule of "<= .05" fails it about half the time; the rule
asked for a bound the 95% detector cannot promise. Change (a rule change made after seeing a failing rate, disclosed
as such): every paired CI that decides a verdict (Q2's, Q2s's reported CIs, and the floor's F1, F2 and F4 detectors)
is a 99% CI, t(.995, df), in place of 95%. The floor's pass rule is unchanged (false positives <= .05, seen >= .80 at
|delta| 3). Power cost: none visible at the floor's sizes (seen 1.00 at |delta| >= 2 at 95%); the floor is re-computed
on the same runs. Section 8's "paired 95% CI" reads "paired 99% CI" throughout.
"""

AMENDMENT_5 = """
AMENDMENT 5 (11 Nov 2026; before the freeze; text only). Answers the second cross-family review
(reviews/2026-11-11-adversary-rival-spacing-p8-amendments.md).
(1) Rival A's scope, reworded. SPACE_RULE "none" removes the schedule's effect on COMPONENT HALF-LIVES, which is the
    mechanism under test. Other schedule effects stay in both the full model and rival A (item-memory stability, the
    fast item trace, recency of last practice restarting decay). So rival A is "no spacing benefit through component
    half-lives, forgetting refitted", not "the schedule cannot matter" (Amendment 3 (1)'s phrase is withdrawn).
(2) Power for NECESSARY. NECESSARY needs the space_off arm OUTSIDE the cut (I_off > 3), so with the full arm at the
    centre a shift of -3 sd_t sits on the cut and is called NECESSARY about half the time by construction (.29 in F4
    at the inflated noise); at -5 sd_t it is called .9998. This is the cut's meaning, not the detector's power; the 99%
    CI of Amendment 4 decides only between "moved" and "no detectable effect", and at |delta| >= 2 sd_t the 99%
    detector still sees every planted move (F1 and F2 re-computed at 99%: 1.00). Amendment 4 is a rule change made
    after a failing rate and is reported as such in RESULT.
(3) The near-miss plant in sd_t units: -2.73 x .00618 (base SD, seeds 0-9) / .010204 = -1.65 sd_t, as floor.json's
    F6 records; F4 (d) planted it there.
(4) Rival B. Q3b is REPORT-ONLY (it never decided Q3). If first-of-day failures are rare, P8 cannot tell B from the
    full model, and a B REPRODUCES verdict says nothing on part (ii) of the claim; RESULT carries that sentence beside
    Q3b whatever it reads.
(5) Searched points. "RIVAL A FAILS P8" means: every tuned-acceptable point this search confirmed fails. It is not a
    proof that no acceptable setting reproduces P8; RESULT carries "(among the confirmed points of this search)".
(6) The 92,378 splits reuse 20 seeds; they estimate the detector's error rates on those seeds, not independent
    validations. Noted in floor.json's reading.
(7) Not taken, again: the randomised massed-versus-spaced delayed-recall test (review point 4) is the empirical test
    of part (ii); it is a different study and is named in the work queue as the next step for the spacing mechanism.
"""

AMENDMENT_6 = """
AMENDMENT 6 (11 Nov 2026; before the freeze; fixes from reviews/2026-11-11-spacing-p8-freeze.md, NOT FROZEN at
code and record only, no run).
(1) Non-finite and missing values never pass. A counted or floor job refuses (no run file) unless P8_pre_post is present
    and finite, so the seed goes to the replacement rule. A refit job writes a missing or non-finite tuned value as NaN;
    row_I scores a row with any non-finite seed value as I = inf, go_distance reads any non-finite excess as a failure,
    the emulator fits each row on its finite points only (fewer than 12 design points or 3 hold-out points: not
    trusted), and a non-finite P8 that somehow reaches a verdict function VOIDs the report. Selftest cases added.
(2) Q3's two-sided FAILS string emits "below and above band", as section 8 registers; the selftest asserts that order.
(3) FLOOR_RESULT corrected: F6 (reported, deciding nothing, 5 v 5 base splits) sees the -1.65 sd_t near-miss shift in
    .78 of splits at 99%, against 1.00 at 95% in both earlier attempts. Amendment 4's "power cost: none visible" is
    withdrawn: the 99% CI costs power at the near-miss size on 5 v 5 splits; at the counted design (10 paired seeds,
    F3's paired SD) F4 (d) shows the verdict unaffected. F5 at TAU .5 was .70 (126 splits), the failure that triggered
    the fallback.
Advisories taken: hash checks also run before each rival's fit2 and confirmation phases. Stated, not changed: the
confirmation phase has no seed replacement, so a failed confirmation job stops the refit INCOMPLETE (stricter than
section 9); the replacement count is per invocation; the identification table is anchored at the best design point
(report-only); coverage with no trusted row is recorded as failed (a no-GO then reads "screen coverage failed");
"LOWERS BUT LEAVES THE BAND UPWARD" is unreachable at n 10 under the 99% CI (the checker's proof), so it stays defensive.
"""

AMENDMENT_7 = """
AMENDMENT 7 (11 Nov 2026; before the freeze; the re-check's fix, reviews/2026-11-11-spacing-p8-freeze.md, NOT FROZEN at
). (1) Coverage: if any value of the plant's own design run is non-finite, the plant is NOT covered (no
screen is run against non-finite planted centres). The synthetic pipeline selftest plants a NaN at rival A's plant and
asserts coverage fails. (2) Optional fix taken: if the full model's tuned reference (seeds 0-2, or 128-132) holds a
non-finite value, the refit stops VOID with no verdict, in place of reading every rival as GO NOT FOUND.
"""

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
OUT = HERE / "out" / "spacing-p8"
RUNS = OUT / "runs"
MARK = OUT / "markers"
DV2_RUNS = HERE / "out" / "discrimination-v2" / "runs"

BASE_OV = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_IAFM=1"
P8 = "P8_pre_post"
P8_REC = {"form": "interval", "centre": 0.87, "sd": 0.010204269058003115}
CI_LEVEL = 0.99  # Amendment 4: the paired CI of Q2 / Q2s and the floor's detector (95% as first registered)
CUT, TAU = 3.0, 1.0  # TAU 1.0 by Amendment 2 (3); 0.5 as first registered
TUNED_ROWS = ("G1R_map", "G1R_pap", "G1R_pav", "G2_share", "H1_bottom", "H1_top", "P13_summer_loss", "P2_self_concept",
              "S1_harvesters", "V8E4_PF2_value_direct", "V8E5_effort_on_value_given_sc", "V8E_C2_class_support",
              "V8E_ach_to_value", "V8E_r_P_value_within_a70", "V8E_r_effort_pre", "V8E_r_value_beta", "V8E_r_value_pre",
              "V8E_stab_value", "V8F_EY4_within_r")
ARMS = {"full": {}, "space_off": {"SPACE_RULE": "none"}}
NO_ATTR = {"AB_BETA": 0.0, "AB_PAV": 0.0, "HELP_TAU": 0.0, "EFF_TAU": 0.0, "EXT_VAL": 0.0, "Q_RUN": 0.0, "Q_AB": 0.0}
SPEC_ARMS = {"no_growth_coupling": {"_GC": 0}, "no_attribution": dict(NO_ATTR)}
RCC_SHA = "6e7e5f3515966334b32118c786ca46c63e5e2294ce15f4999be6223263a34aab"  # rival_coupling_cc.py, frozen at an earlier commit
NEAR_MISS_Z = -2.73  # dossier: no_growth_coupling and no_attribution on P8_pre_post, base SDs
RIVALS = {
    "A": {"name": "forgetting only (spacing off, forgetting refitted)", "fixed": {"SPACE_RULE": "none"},
          "box": {"KC_HALF": (65.0, 1755.0), "FLOOR_FRAC": (0.0, 0.95)},  # BETA_LAMBDA dropped: Amendment 3 (1)
          "natural_floor": {"FLOOR_FRAC"}, "gen": (20261121, 20261122, 20261123)},
    "B": {"name": "deficient processing (gap-only lengthening, v7f form, refitted)", "fixed": {"SPACE_RULE": "v7f"},
          "box": {"SP_G": (0.05, 0.45), "SP_T": (10.0 / 3, 30.0), "KC_HALF": (65.0, 1755.0)},
          "natural_floor": set(), "gen": (20261131, 20261132, 20261133)},
}
N_DESIGN, N_HOLD, N_CAND = 24, 6, 20000
FIT_SEEDS = (0, 1, 2)
COUNTED_SEEDS = tuple(range(118, 128))
CONF_SEEDS = tuple(range(128, 133))
POOL = tuple(range(133, 148))
FORBIDDEN_SEEDS = set(range(92, 118))
SPENT_DEV = set(range(0, 32)) - {12}
FLOOR_BASE_SEEDS, FLOOR_OFF_SEEDS = tuple(range(10)), tuple(range(10))
DELTAS = (-5.0, -3.0, -2.0, 0.0, 2.0, 3.0, 5.0)
REFIT_STOP_H, COUNTED_STOP_H, MAX_REPL = 9.0, 7.0, 3
HASHED = ("world.py", "patterns.py", "consolidate.py", "rival_coupling_cc.py", "rival_spacing_p8.py")
FLOOR_RESULT = """
Floor (out/spacing-p8/floor.json; attempts 1 and 2 kept beside it), spent seeds only, no level read. PASS on attempt 3
(Amendments 2 and 4). F1 base, 10 v 10 over 92,378 splits of 20 seeds, 99% CI: false positives .010; seen 1.00 at every
|delta| >= 2 sd_t. F2 space_off, 5 v 5 over 126 splits: false positives .016; seen 1.00 at |delta| >= 2. F3 paired SD
.0033 (upper 95% .0079), .38 of the unpaired sqrt(2) SD. F4 verdict machinery at n 10, paired, noise at upper bounds:
all four parts pass. F5 GO A/A: .96 at TAU 1.0 (.70 at TAU .5, a failure; fallback taken). F6 (reported, deciding
nothing; 5 v 5 base splits, unlike the counted design): the near-miss shift (-1.65 sd_t) is seen in .78 of splits at
99% (1.00 at 95% in both earlier attempts). Base between-seed SD .0062 (seeds 0-9), .0058 (20 seeds); space_off .0057.
"""


# ------------------------------------------------------------------------------------------------ install and jobs
def override(cfg: dict) -> str:
    return ",".join([BASE_OV] + [f"{k}={v}" for k, v in cfg.items() if not k.startswith("_")])


def install(cfg: dict):
    """In the job's own process, before world/patterns are imported: put cfg into OVERRIDE (world.apply_overrides reads it
    at import), import, and assert every constant took the value asked for. Returns (world module, patterns module)."""
    assert "world" not in sys.modules and "patterns" not in sys.modules, "install must run before world is imported"
    assert "BETA_LAMBDA" not in cfg, "BETA_LAMBDA is lesson-attachment's, never a rival constant (Amendment 3)"
    os.environ["OVERRIDE"] = override(cfg)
    if cfg.get("_GC", 1) == 0:  # specificity arm: growth coupling off via the frozen cc switch (imported, not edited)
        assert hashlib.sha256((HERE / "rival_coupling_cc.py").read_bytes()).hexdigest() == RCC_SHA, "cc file changed"
        import world as W0  # Amendment 3 (2): the cc install re-asserts these at its own defaults; they must equal ours
        before = {k: getattr(W0, k) for k in ("N_LEARNERS", "C_COUPLING", "RATE_B", "KC_HALF")}
        import rival_coupling_cc as RC
        RC.install({"GC": 0})
        after = {k: getattr(W0, k) for k in before}
        assert after == before, f"VOID: the cc install changed {before} -> {after}"
    import patterns as P
    import world as W
    if cfg.get("_GC", 1) == 0:
        w = W.build(0)
        assert np.array_equal(w.limit(), w.k_tilde), "GC 0: limit() != k_tilde"
    for k, v in cfg.items():
        if k.startswith("_"):
            continue
        got = getattr(W, k)
        assert got == type(got)(v), f"install: {k} is {got}, asked {v}"
    return W, P


def allowed(phase: str, seed: int) -> bool:
    if seed in FORBIDDEN_SEEDS:
        return False
    if phase == "floor":
        return seed in SPENT_DEV
    if phase in ("ref02", "design", "fit2"):
        return seed in FIT_SEEDS
    if phase in ("refconf", "conf"):
        return seed in CONF_SEEDS or seed in POOL
    if phase == "counted":
        return (seed in COUNTED_SEEDS or seed in POOL) and (OUT / "ADOPTION.json").exists()
    return False


def keep_for(phase: str) -> tuple:
    return (P8,) if phase in ("counted", "floor") else TUNED_ROWS


def job(spec: dict):
    seed, phase = int(spec["seed"]), spec["phase"]
    assert allowed(phase, seed), f"seed {seed} not allowed in phase {phase}"
    keep = keep_for(phase)
    if keep is TUNED_ROWS:
        assert P8 not in keep and all(k in TUNED_ROWS for k in keep)
    t0 = time.time()
    os.environ["TAG"] = f"sp8-{phase}-{spec['name']}"
    W, P = install(dict(spec["cfg"]))
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = HERE / "out" / f"patterns-{P.VERSION}-seed{seed}.json"
    stats = json.loads(f.read_text())["stats"]
    f.unlink()
    kept = {}
    for k in keep:  # Amendment 6 (1): a missing or non-finite value never passes
        v = stats.get(k)
        v = float(v) if isinstance(v, (int, float)) and v is not None else float("nan")
        kept[k] = v if math.isfinite(v) else float("nan")
    if phase in ("counted", "floor") and not math.isfinite(kept[P8]):
        raise SystemExit(f"refused: {P8} missing or non-finite (no run file; the seed goes to the replacement rule)")
    out = RUNS / phase / f"{spec['name']}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    tmp = out.with_suffix(".tmp")
    tmp.write_text(json.dumps({"spec": spec, "seconds": round(time.time() - t0, 1), "stats": kept}) + "\n")
    tmp.replace(out)


def run_jobs(specs, workers=2, deadline=None):
    todo = [s for s in specs if not (RUNS / s["phase"] / f"{s['name']}.json").exists()]
    print(f"{len(specs)} jobs, {len(todo)} to run", flush=True)
    live = []
    while todo or live:
        if deadline and time.time() >= deadline:
            for p, _ in live:
                p.kill()
            raise SystemExit("STOP: hard stop reached (no verdict)")
        while todo and len(live) < workers:
            s = todo.pop(0)
            lg = RUNS / s["phase"] / f"{s['name']}.log"
            lg.parent.mkdir(parents=True, exist_ok=True)
            live.append((subprocess.Popen(["nice", "-n", "15", sys.executable, __file__, "job", json.dumps(s)],
                                          stdout=open(lg, "w"), stderr=subprocess.STDOUT, cwd=HERE), s))
        time.sleep(5)
        for p, s in list(live):
            if p.poll() is not None:
                live.remove((p, s))
                print(f"{'ok ' if p.returncode == 0 else 'ERR'} {s['phase']}/{s['name']}", flush=True)


def spec(phase, name, cfg, seed):
    return {"phase": phase, "name": f"{name}-s{seed}", "cfg": cfg, "seed": int(seed)}


def load(phase, name, seed):
    f = RUNS / phase / f"{name}-s{seed}.json"
    return json.loads(f.read_text())["stats"] if f.exists() else None


def deadline_from(marker: Path, hours: float) -> float:
    MARK.mkdir(parents=True, exist_ok=True)
    if not marker.exists():
        marker.write_text(str(time.time()))
    return float(marker.read_text()) + hours * 3600


# ------------------------------------------------------------------------------------------- shared helpers (cc's)
def maximin_lhd(n, d, seed, k=1000):
    """As rival_coupling_cc.maximin_lhd."""
    g = np.random.default_rng(seed)
    best, bd = None, -1
    for _ in range(k):
        X = (np.column_stack([g.permutation(n) for _ in range(d)]) + g.random((n, d))) / n
        dist = np.sqrt(((X[:, None] - X[None]) ** 2).sum(-1))[np.triu_indices(n, 1)].min()
        if dist > bd:
            best, bd = X, dist
    return best


def features(U):
    """As rival_coupling_cc.features: intercept, linear, squares, pairwise products."""
    d = U.shape[1]
    cols = [U, U ** 2] + [U[:, [i]] * U[:, [j]] for i in range(d) for j in range(i + 1, d)]
    return np.column_stack([np.ones(len(U))] + cols)


def emulate(U, Y, Uh, Yh, alpha=1e-3):
    """As rival_coupling_cc.emulate: ridge quadratic; R^2 and MSE on the hold-out points."""
    F, Fh = features(U), features(Uh)
    beta = np.linalg.solve(F.T @ F + alpha * np.eye(F.shape[1]), F.T @ Y)
    res = Yh - Fh @ beta
    r2 = 1 - (res ** 2).sum() / ((Yh - Yh.mean()) ** 2).sum()
    return beta, float(r2), float((res ** 2).mean())


# --------------------------------------------------------------------------------------------- implausibility, GO
_RECS = None


def tuned_recs():
    global _RECS
    if _RECS is None:
        import target_uncertainty as TU
        b = TU.build(staged=True)
        _RECS = {k: b[k] for k in TUNED_ROWS}
        assert all(r["form"] in ("interval", "direction") for r in _RECS.values()), "a tuned row is not scored"
        assert all(r["role"] == "tuned" for r in _RECS.values()), "a refit row is not tuned"
    return _RECS


def implaus(rec, m, var):
    if rec["form"] == "interval":
        return abs(m - rec["centre"]) / math.sqrt(rec["sd"] ** 2 + var)
    ok = (m > rec["edge"]) if rec["sign"] > 0 else (m < rec["edge"])
    return 0.0 if ok else math.inf


def row_I(vals: dict, recs: dict, sd_fallback: dict | None = None) -> dict:
    """vals: {row: [seed values]} -> {row: I} with model variance s^2/n (fallback SD when fewer than 3 seeds)."""
    out = {}
    for k, rec in recs.items():
        v = np.asarray(vals[k], float)
        if not np.isfinite(v).all():
            out[k] = math.inf  # Amendment 6 (1): a non-finite value fails the row
            continue
        s = float(v.std(ddof=1)) if len(v) >= 3 else float((sd_fallback or {}).get(k, 0.0))
        out[k] = implaus(rec, float(v.mean()), s ** 2 / len(v))
    return out


def _pos(x):
    """max(0, x), with any non-finite x read as a failure (inf): Amendment 6 (1)."""
    return max(0.0, x) if math.isfinite(x) else math.inf


def go_distance(I: dict, Iref: dict, tau=TAU):
    D = sum(_pos(I[k] - max(CUT, Iref[k] + tau)) ** 2 for k in I)
    return D, sum(min(I[k], 10.0) ** 2 for k in I)


# ---------------------------------------------------------------------------------------------- verdict functions
def tcrit(df):
    from scipy.stats import t
    return float(t.ppf(1 - (1 - CI_LEVEL) / 2, df))


def p8_I(v):
    v = np.asarray(v, float)
    if not np.isfinite(v).all():
        raise SystemExit("VOID: a non-finite P8_pre_post reached a verdict (Amendment 6 (1))")
    return implaus(P8_REC, float(v.mean()), float(v.var(ddof=1)) / len(v))


def q1(full):
    I = p8_I(full)
    if I <= CUT:
        return "REPRODUCED (I <= 3)", I
    return ("NOT REPRODUCED (above band)" if np.mean(full) > P8_REC["centre"] else "NOT REPRODUCED (below band)"), I


def paired_ci(a, b):
    d = np.asarray(b, float) - np.asarray(a, float)
    h = tcrit(len(d) - 1) * float(d.std(ddof=1)) / math.sqrt(len(d))
    return float(d.mean()) - h, float(d.mean()) + h


def q2(full, off):
    lo, hi = paired_ci(full, off)
    if not q1(full)[0].startswith("REPRODUCED"):
        return "NOT ASSESSED (full model not reproduced)", (lo, hi)
    I_off = p8_I(off)
    m_off = float(np.mean(off))
    if lo > 0:
        return "OPPOSITE DIRECTION (spacing off raises P8)" + (" and leaves the band upward" if I_off > CUT else ""), (lo, hi)
    if hi < 0:
        if I_off > CUT and m_off < P8_REC["centre"]:
            return "NECESSARY (spacing off leaves the band downward, as predicted)", (lo, hi)
        if I_off > CUT:
            return "LOWERS BUT LEAVES THE BAND UPWARD (full model near the upper cut)", (lo, hi)
        return "LOWERS BUT STAYS IN BAND", (lo, hi)
    return "NO DETECTABLE EFFECT", (lo, hi)


def q2s(full, off, specs: dict):
    """specs: {arm: per-seed P8 array, paired with full}."""
    if not q2(full, off)[0].startswith("NECESSARY"):
        return "NOT ASSESSED", {}
    out = [a for a, v in specs.items() if p8_I(v) > CUT]
    cis = {a: paired_ci(full, v) for a, v in specs.items()}
    if out:
        lab = {"no_attribution": "no_attribution, the attribution bundle (attribution consequences plus error-run quitting)"}
        return f"SHARED (also leaves the band: {', '.join(lab.get(x, x) for x in sorted(out))})", cis
    return "SPECIFIC AMONG THE TESTED ARMS (neither no_growth_coupling nor no_attribution leaves the band)", cis


def q3(rid, go_points, coverage_ok=True, edge=None):
    """go_points: list of per-seed P8 arrays, one per confirmed GO point (may be empty)."""
    if not go_points:
        return f"RIVAL {rid}: GO NOT FOUND " + ("UNDER THIS SEARCH" if coverage_ok else "(screen coverage failed)")
    Is = [p8_I(v) for v in go_points]
    k, m = sum(I <= CUT for I in Is), len(Is)
    suf = f" (edge-fitted: {', '.join(edge)})" if edge else ""
    if k:
        return f"RIVAL {rid} REPRODUCES P8 ({k} of {m} GO points inside the cut)" + suf
    sides = sorted({"below" if np.mean(v) < P8_REC["centre"] else "above" for v in go_points}, reverse=True)  # registered order
    return f"RIVAL {rid} FAILS P8 (0 of {m} GO points inside the cut; {' and '.join(sides)} band)" + suf


# ------------------------------------------------------------------------------------------------------- the floor
def _p8_series(paths):
    v = []
    for p in paths:
        d = json.loads(Path(p).read_text())["stats"]
        v.append(float(d[P8]))
    return np.array(v)


def _split_rates(x, sd_t, tq):
    n = len(x)
    res = {}
    splits = [c for c in combinations(range(n), n // 2) if 0 in c]
    for delta in DELTAS:
        seen = 0
        for a in splits:
            b = [i for i in range(n) if i not in a]
            A, B = x[list(a)], x[b] + delta * sd_t
            diff = B.mean() - A.mean()
            h = tq * math.sqrt(A.var(ddof=1) / len(A) + B.var(ddof=1) / len(B))
            lo, hi = diff - h, diff + h
            if delta > 0:
                seen += lo > 0
            elif delta < 0:
                seen += hi < 0
            else:
                seen += (lo > 0) or (hi < 0)
        res[str(delta)] = seen / len(splits)
    return res, len(splits)


def _split_rates_at(x, delta, tq):
    n = len(x)
    splits = [c for c in combinations(range(n), n // 2) if 0 in c]
    seen = 0
    for a in splits:
        b = [i for i in range(n) if i not in a]
        A, B = x[list(a)], x[b] + delta * P8_REC["sd"]
        h = tq * math.sqrt(A.var(ddof=1) / len(A) + B.var(ddof=1) / len(B))
        seen += (B.mean() - A.mean() + h) < 0
    return seen / len(splits)


def _sd_upper(s, df):
    from scipy.stats import chi2
    return float(s * math.sqrt(df / chi2.ppf(0.05, df)))


FLOOR_BASE_EXTRA = (10, 11, 13, 14, 15, 16, 17, 18, 19, 20)  # Amendment 2: F1 at the counted n (10 per arm)


def floor_specs():
    return ([spec("floor", "space_off", ARMS["space_off"], s) for s in range(5, 10)]
            + [spec("floor", "full", ARMS["full"], s) for s in FLOOR_BASE_EXTRA])


def _verdict_mc(s_b, s_p, reps=4000, n=10, seed=20261141, sb_point=None):
    g = np.random.default_rng(seed)
    c, st = P8_REC["centre"], P8_REC["sd"]
    out = {"q1": {}, "q2": {}, "q3": {}, "q2s": {}}
    for mf in (-4, -2, 0, 2, 4):
        cnt = {}
        for _ in range(reps):
            v = q1(c + mf * st + s_b * g.standard_normal(n))[0]
            cnt[v] = cnt.get(v, 0) + 1
        out["q1"][str(mf)] = {k: v / reps for k, v in cnt.items()}
    for D in (0, -2, -3, -5, 3):
        cnt = {}
        for _ in range(reps):
            f = c + s_b * g.standard_normal(n)
            o = f + D * st + s_p * g.standard_normal(n)
            v = q2(f, o)[0]
            cnt[v] = cnt.get(v, 0) + 1
        out["q2"][str(D)] = {k: v / reps for k, v in cnt.items()}
    nm = NEAR_MISS_Z * (sb_point if sb_point is not None else s_b) / st  # Amendment 2: point SD scales the shift
    for Ds in (0.0, nm, -2.0, -5.0):
        cnt = {}
        for _ in range(reps):
            f = c + s_b * g.standard_normal(n)
            o = f - 5 * st + s_p * g.standard_normal(n)
            a = f + Ds * st + s_p * g.standard_normal(n)
            v = q2s(f, o, {"arm": a})[0][:8]  # "SPECIFIC" or "SHARED ("
            cnt[v] = cnt.get(v, 0) + 1
        out["q2s"][("near" if Ds == nm else str(Ds))] = {k: v / reps for k, v in cnt.items()}
    out["q2s_near_miss_sd_t"] = nm
    for mr in (0, -5):
        cnt = {}
        for _ in range(reps):
            v = q3("A", [c + mr * st + s_b * g.standard_normal(n)])[0:22]
            cnt[v] = cnt.get(v, 0) + 1
        out["q3"][str(mr)] = {k: v / reps for k, v in cnt.items()}
    return out


def _floor_f4_pass(mc):
    q1r, q2r, q3r = mc["q1"], mc["q2"], mc["q3"]
    ok_a = (q1r["0"].get("REPRODUCED (I <= 3)", 0) >= .9 and q1r["2"].get("REPRODUCED (I <= 3)", 0) >= .9
            and q1r["-2"].get("REPRODUCED (I <= 3)", 0) >= .9
            and q1r["4"].get("NOT REPRODUCED (above band)", 0) >= .9 and q1r["-4"].get("NOT REPRODUCED (below band)", 0) >= .9)
    nec = "NECESSARY (spacing off leaves the band downward, as predicted)"
    opp = [k for d in q2r.values() for k in d if k.startswith("OPPOSITE")]
    ok_b = (q2r["-5"].get(nec, 0) >= .9 and q2r["0"].get(nec, 0) <= .01 and q2r["0"].get("NO DETECTABLE EFFECT", 0) >= .9
            and q2r["-2"].get("LOWERS BUT STAYS IN BAND", 0) >= .8
            and sum(v for k, v in q2r["3"].items() if k.startswith("OPPOSITE")) >= .9
            and all(sum(v for k, v in q2r[d].items() if k.startswith("OPPOSITE")) <= .01 for d in ("-2", "-3", "-5")))
    ok_c = (sum(v for k, v in q3r["0"].items() if "REPRODUCES" in k) >= .9
            and sum(v for k, v in q3r["-5"].items() if "FAILS" in k) >= .9)
    del opp
    sr = mc["q2s"]
    ok_d = (sr["0.0"].get("SPECIFIC", 0) >= .9 and sr["near"].get("SPECIFIC", 0) >= .9
            and sr["-2.0"].get("SPECIFIC", 0) >= .8 and sr["-5.0"].get("SHARED (", 0) >= .9)
    return {"a_q1": bool(ok_a), "b_q2": bool(ok_b), "c_q3": bool(ok_c), "d_q2s": bool(ok_d),
            "pass": bool(ok_a and ok_b and ok_c and ok_d)}


def _f5(tau):
    recs = tuned_recs()
    rows = {s: json.loads((DV2_RUNS / f"base-seed{s}.json").read_text())["stats"] for s in FLOOR_BASE_SEEDS}
    splits = [c for c in combinations(FLOOR_BASE_SEEDS, 5) if 0 in c]
    go = 0
    for a in splits:
        b = [s for s in FLOOR_BASE_SEEDS if s not in a]
        Iref = row_I({k: [rows[s][k] for s in a] for k in TUNED_ROWS}, recs)
        I = row_I({k: [rows[s][k] for s in b] for k in TUNED_ROWS}, recs)
        go += go_distance(I, Iref, tau)[0] == 0.0
    return go / len(splits), len(splits)


def floor(workers=2):
    run_jobs(floor_specs(), workers=workers)
    missing = [s for s in floor_specs() if not (RUNS / "floor" / f"{s['name']}.json").exists()]
    if missing:
        raise SystemExit(f"FLOOR INCOMPLETE: {[s['name'] for s in missing]}")
    sd_t = P8_REC["sd"]
    tq = tcrit(8)
    base = _p8_series([DV2_RUNS / f"base-seed{s}.json" for s in FLOOR_BASE_SEEDS])
    off = _p8_series([DV2_RUNS / f"space_off-seed{s}.json" for s in range(5)]
                     + [RUNS / "floor" / f"space_off-s{s}.json" for s in range(5, 10)])
    assert np.isfinite(base).all() and np.isfinite(off).all()
    base20 = np.concatenate([base, _p8_series([RUNS / "floor" / f"full-s{s}.json" for s in FLOOR_BASE_EXTRA])])
    assert np.isfinite(base20).all()
    f1, n1 = _split_rates(base20, sd_t, tcrit(18))  # Amendment 2: 10 v 10, as the counted n
    f2, n2 = _split_rates(off, sd_t, tq)
    sb, so = float(base.std(ddof=1)), float(off.std(ddof=1))
    d = off[:5] - base[:5]
    sp = float(d.std(ddof=1))
    rule = lambda f: f["0.0"] <= .05 and f["3.0"] >= .8 and f["-3.0"] >= .8  # noqa: E731
    s_b = max(_sd_upper(sb, 9), _sd_upper(so, 9))
    s_p = _sd_upper(sp, 4)
    mc = _verdict_mc(s_b, s_p, sb_point=sb)
    f4 = _floor_f4_pass(mc)
    f6 = _split_rates_at(base, NEAR_MISS_Z * sb / sd_t, tq)
    f5, n5 = _f5(TAU)
    f5_tau = TAU
    if f5 < .9:
        f5, n5 = _f5(1.0)
        f5_tau = 1.0
    res = {"design": "rival_spacing_p8.py section 10 (pre-stated)", "sd_t": sd_t,
           "inputs": {"base": "out/discrimination-v2/runs base seeds 0-9 + out/spacing-p8/runs/floor full seeds 10, 11, 13-20 (F1)", "space_off": "discrimination-v2 seeds 0-4 + "
                      "out/spacing-p8/runs/floor seeds 5-9"},
           "blinding": "only SDs and rates are written; no mean, level, difference of means or implausibility",
           "F1_base": {"seen_rate_by_delta_sd_t": f1, "splits": n1, "arms_of": 10, "between_seed_sd": sb,
                       "between_seed_sd_20": float(base20.std(ddof=1)),
                       "sd_upper95": _sd_upper(sb, 9), "pass": bool(rule(f1))},
           "F2_space_off": {"seen_rate_by_delta_sd_t": f2, "splits": n2, "between_seed_sd": so,
                            "sd_upper95": _sd_upper(so, 9), "pass": bool(rule(f2))},
           "F3_pairing": {"sd_paired_diff_seeds0_4": sp, "sd_upper95": s_p,
                          "ratio_to_unpaired_sqrt2_sd_b": sp / (math.sqrt(2) * sb)},
           "F4_verdict_mc": {"s_b_used": s_b, "s_p_used": s_p, "reps": 4000, "n": 10, "rates": mc, **f4},
"F6_near_miss": {"delta_sd_t": NEAR_MISS_Z * sb / sd_t, "seen_rate_base_splits": f6},
           "F5_go_aa": {"go_rate": f5, "splits": n5, "tau": f5_tau, "pass": bool(f5 >= .9)}}
    res["pass"] = bool(res["F1_base"]["pass"] and res["F2_space_off"]["pass"] and f4["pass"] and res["F5_go_aa"]["pass"])
    txt = json.dumps(res, indent=1, default=float)
    for bad in ('"mean', '"level', '"I"'):
        assert bad not in txt, f"floor output would print {bad}"
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "floor.json").write_text(txt + "\n")
    print(f"floor: F1 {res['F1_base']['pass']} F2 {res['F2_space_off']['pass']} F4 {f4['pass']} "
          f"F5 {res['F5_go_aa']['pass']} (tau {f5_tau}) -> {'PASS' if res['pass'] else 'FAIL'}")
    return res


# ---------------------------------------------------------------------------------------------- refit and counted
def hashes():
    return {f: hashlib.sha256((HERE / f).read_bytes()).hexdigest() for f in HASHED}


def hashcheck(label):
    MARK.mkdir(parents=True, exist_ok=True)
    ref = MARK / "hashes.json"
    now = hashes()
    if not ref.exists():
        ref.write_text(json.dumps(now, indent=1) + "\n")
    rec = json.loads(ref.read_text())
    (OUT / f"hashcheck-{label}.json").write_text(json.dumps({"check": label, "at_start": rec, "now": now,
                                                             "match": rec == now}, indent=1) + "\n")
    if rec != now:
        raise SystemExit(f"VOID: a hashed file changed ({label})")


def adoption():
    f = OUT / "ADOPTION.json"
    if not f.exists():
        raise SystemExit("refused: the counted pipeline waits for the main session's registration (section 13): "
                         "out/spacing-p8/ADOPTION.json is missing")
    a = json.loads(f.read_text())
    import target_uncertainty as TU
    live = TU.build(staged=True)[P8]
    for k in ("form", "centre", "sd"):
        if a["p8_record"].get(k) != P8_REC[k] or live.get(k) != P8_REC[k]:
            raise SystemExit(f"VOID: P8_pre_post's record changed ({k})")
    return a


def require_complete(specs, label):
    miss = [s["name"] for s in specs if not (RUNS / s["phase"] / f"{s['name']}.json").exists()]
    if miss:
        (OUT / f"INCOMPLETE-{label}.json").write_text(json.dumps(miss, indent=1) + "\n")
        raise SystemExit(f"INCOMPLETE {label}: {len(miss)} missing (no verdict)")


def to_cfg(rid, u):
    r = RIVALS[rid]
    return {**r["fixed"], **{k: float(lo + ui * (hi - lo)) for ui, (k, (lo, hi)) in zip(u, r["box"].items())}}


def design(rid):
    g1, g2, _ = RIVALS[rid]["gen"]
    d = len(RIVALS[rid]["box"])
    return maximin_lhd(N_DESIGN, d, g1), np.random.default_rng(g2).random((N_HOLD, d))


def stack(phase, names_seeds):
    """{row: [values]} over (name, seed) pairs; None if any is missing."""
    rows = {k: [] for k in TUNED_ROWS}
    for nm, s in names_seeds:
        st = load(phase, nm, s)
        if st is None:
            return None
        for k in TUNED_ROWS:
            rows[k].append(st[k])
    return rows


def screen(rid, U, Y, Uh, Yh, centres, Iref, sd_ref, exclude=None):
    """Emulator screen (section 7 (2)). Returns proposals (unit coords) and the gate table."""
    recs = tuned_recs()
    keep = [i for i in range(len(U)) if i != exclude]
    em = {}
    for j, k in enumerate(TUNED_ROWS):
        kk = [i for i in keep if np.isfinite(Y[i, j])]
        hh = np.isfinite(Yh[:, j])
        if len(kk) < 12 or hh.sum() < 3:  # Amendment 6 (1): too few finite points: not trusted
            em[k] = {"beta": np.zeros(features(U[:1]).shape[1]), "r2": float("nan"), "mse": float("nan"), "trusted": False}
            continue
        beta, r2, mse = emulate(U[kk], Y[kk, j], Uh[hh], Yh[hh, j])
        em[k] = {"beta": beta, "r2": r2, "mse": mse, "trusted": bool(r2 >= 0.7)}
    trusted = [k for k in TUNED_ROWS if em[k]["trusted"]]
    if not trusted:
        return [], em, None
    C = np.random.default_rng(RIVALS[rid]["gen"][2]).random((N_CAND, U.shape[1]))
    F = features(C)
    D = np.zeros(N_CAND)
    S = np.zeros(N_CAND)
    for k in trusted:
        rec = dict(recs[k])
        if centres is not None:
            rec = {"form": "interval", "centre": centres[k], "sd": recs[k].get("sd", 0.0) or 0.0}
        pred = F @ em[k]["beta"]
        den = math.sqrt((rec.get("sd") or 0.0) ** 2 + em[k]["mse"] + sd_ref[k] ** 2)
        if rec["form"] == "interval":
            I = np.abs(pred - rec["centre"]) / den
        else:
            ok = (pred > rec["edge"]) if rec["sign"] > 0 else (pred < rec["edge"])
            I = np.where(ok, 0.0, 1e6)
        D += np.maximum(0.0, I - max(CUT, Iref[k] + TAU)) ** 2
        S += np.minimum(I, 10.0) ** 2
    order = np.lexsort((S, D))
    p1 = C[order[0]]
    return [p1, C, D, order], em, (D, S)


def _p2(p1, best4, C, order):
    """Proposal P2: among the 500 lowest predicted D, the candidate farthest from P1 and the four best design points."""
    ref_pts = np.vstack([p1] + list(best4))
    far, bestd = None, -1.0
    for i in order[:500]:
        dd = float(np.sqrt(((ref_pts - C[i]) ** 2).sum(1)).min())
        if dd > bestd:
            bestd, far = dd, C[i]
    return far


def refit(workers=2):
    adoption()
    hashcheck("refit-start")
    dl = deadline_from(MARK / "refit_start", REFIT_STOP_H)
    recs = tuned_recs()
    ref02 = [spec("ref02", "full", ARMS["full"], s) for s in FIT_SEEDS]
    refc = [spec("refconf", "full", ARMS["full"], s) for s in CONF_SEEDS]
    run_jobs(ref02, workers, dl)
    require_complete(ref02, "ref02")
    R02 = stack("ref02", [("full", s) for s in FIT_SEEDS])
    Iref02 = row_I(R02, recs)
    if not all(math.isfinite(v) for v in Iref02.values()) or not all(np.isfinite(R02[k]).all() for k in TUNED_ROWS):
        raise SystemExit("VOID: the full model's tuned reference (seeds 0-2) holds a non-finite value (Amendment 7)")
    sd_ref = {k: float(np.std(R02[k], ddof=1)) for k in TUNED_ROWS}
    out = {"tau": TAU, "rivals": {}}
    for rid in RIVALS:
        hashcheck(f"design-{rid}")
        U, H = design(rid)
        ds = [spec("design", f"{rid}d{j:02d}", to_cfg(rid, u), 0) for j, u in enumerate(U)]
        hs = [spec("design", f"{rid}h{j:02d}", to_cfg(rid, u), 0) for j, u in enumerate(H)]
        run_jobs(ds + hs, workers, dl)
        require_complete(ds + hs, f"design-{rid}")
        Y = np.array([[load("design", f"{rid}d{j:02d}", 0)[k] for k in TUNED_ROWS] for j in range(N_DESIGN)])
        Yh = np.array([[load("design", f"{rid}h{j:02d}", 0)[k] for k in TUNED_ROWS] for j in range(N_HOLD)])
        Dd = []
        for j in range(N_DESIGN):
            I = row_I({k: [Y[j, i]] for i, k in enumerate(TUNED_ROWS)}, recs, sd_ref)
            Dd.append(go_distance(I, {k: Iref02[k] for k in TUNED_ROWS}))
        best4 = sorted(range(N_DESIGN), key=lambda j: Dd[j])[:4]
        sc, em, _ = screen(rid, U, Y, H, Yh, None, Iref02, sd_ref)
        ident = {}  # Amendment 1 (4), report-only: what the tuned rows pin, per free constant
        at = U[best4[0]]
        for j, cst in enumerate(RIVALS[rid]["box"]):
            G = np.repeat(at[None], 11, 0)
            G[:, j] = np.linspace(0, 1, 11)
            ident[cst] = {k: float(np.ptp(features(G) @ em[k]["beta"]) / (recs[k].get("sd") or 1.0))
                          for k in TUNED_ROWS if em[k]["trusted"]}
        props = []
        if sc:
            p1, C, D, order = sc
            props.append(p1)
            props.append(_p2(p1, [U[j] for j in best4], C, order))
        # coverage (section 7 (5))
        plant = int(np.lexsort((np.arange(N_DESIGN), np.abs(U - 0.5).max(1)))[0])
        nn = np.sqrt(((U[:, None] - U[None]) ** 2).sum(-1)) + np.eye(N_DESIGN) * 9
        dstar = float(np.median(nn.min(1)))
        cent = {k: float(Y[plant, i]) for i, k in enumerate(TUNED_ROWS)}
        zero = {k: 0.0 for k in TUNED_ROWS}
        scp, _, pd = screen(rid, U, Y, H, Yh, cent, zero, sd_ref, exclude=plant)
        covered = False
        plant_finite = bool(np.isfinite(Y[plant]).all())  # Amendment 7: a non-finite plant value means not covered
        if scp and plant_finite:
            Fp = features(U[[plant]])
            pD = 0.0
            # (a) plant's own predicted D under the plant-excluded emulators
            emp = {k: (emulate(np.delete(U, plant, 0), np.delete(Y[:, i], plant), H, Yh[:, i])
                       if np.isfinite(Y[:, i]).all() and np.isfinite(Yh[:, i]).all() else (None, -1.0, None))
                   for i, k in enumerate(TUNED_ROWS)}
            for i, k in enumerate(TUNED_ROWS):
                b, r2, mse = emp[k]
                if r2 < 0.7:
                    continue
                den = math.sqrt((recs[k].get("sd") or 0.0) ** 2 + mse + sd_ref[k] ** 2)
                pD += _pos(abs(float((Fp @ b)[0]) - cent[k]) / den - CUT) ** 2
            others = [j for j in range(N_DESIGN) if j != plant]
            dd = []
            for j in others:
                I = {k: abs(Y[j, i] - cent[k]) / math.sqrt((recs[k].get("sd") or 0.0) ** 2 + sd_ref[k] ** 2)
                     for i, k in enumerate(TUNED_ROWS)}
                dd.append((go_distance(I, zero)[0], j))
            b4p = [U[j] for _, j in sorted(dd)[:4]]
            near = [scp[0], _p2(scp[0], b4p, scp[1], scp[3])] + b4p
            covered = bool(pD == 0.0 and min(float(np.sqrt(((p - U[plant]) ** 2).sum())) for p in near) <= dstar)
        cands = [(f"{rid}d{j:02d}", to_cfg(rid, U[j]), (1, 2)) for j in best4]
        cands += [(f"{rid}p{i + 1}", to_cfg(rid, p), FIT_SEEDS) for i, p in enumerate(props)]
        r2s = [spec("fit2" if n[1] == "d" else "fit2", n, c, s) for n, c, ss in cands for s in ss]
        hashcheck(f"fit2-{rid}")
        run_jobs(r2s, workers, dl)
        require_complete(r2s, f"fit2-{rid}")
        rank = []
        for n, c, ss in cands:
            vals = {k: [] for k in TUNED_ROWS}
            for s in FIT_SEEDS:
                st = load("design", n, s) if (s == 0 and n[1] == "d") else load("fit2", n, s)
                for k in TUNED_ROWS:
                    vals[k].append(st[k])
            rank.append((go_distance(row_I(vals, recs), Iref02), n, c))
        rank.sort(key=lambda r: r[0])
        top3 = rank[:3]
        cs = [spec("conf", n, c, s) for _, n, c in top3 for s in CONF_SEEDS]
        hashcheck(f"conf-{rid}")
        run_jobs(refc + cs, workers, dl)
        require_complete(refc + cs, f"conf-{rid}")
        Rc = stack("refconf", [("full", s) for s in CONF_SEEDS])
        if not all(np.isfinite(Rc[k]).all() for k in TUNED_ROWS):
            raise SystemExit("VOID: the full model's tuned reference (128-132) holds a non-finite value (Amendment 7)")
        Iref_c = row_I(Rc, recs)
        conf = []
        for _, n, c in top3:
            I = row_I(stack("conf", [(n, s) for s in CONF_SEEDS]), recs)
            D, S = go_distance(I, Iref_c)
            conf.append({"name": n, "cfg": c, "D": D, "S": S, "go": D == 0.0, "I": I})
        gos = sorted([x for x in conf if x["go"]], key=lambda x: (x["D"], x["S"]))
        edge = []
        if gos:
            box, nf = RIVALS[rid]["box"], RIVALS[rid]["natural_floor"]
            for k, (lo, hi) in box.items():
                v, w = gos[0]["cfg"][k], hi - lo
                if (v - lo) <= 0.05 * w and not (k in nf and lo == 0.0):
                    edge.append(k)
                if (hi - v) <= 0.05 * w:
                    edge.append(k)
        out["rivals"][rid] = {"name": RIVALS[rid]["name"], "gate": {k: {"r2": em[k]["r2"], "trusted": em[k]["trusted"]}
                                                                    for k in TUNED_ROWS},
                              "proposals": [list(map(float, p)) for p in props], "plant": plant, "d_star": dstar,
                              "covered": covered, "identification_sd_units": ident, "round2": [{"name": n, "D": r[0], "S": r[1]} for r, n, _ in rank],
                              "confirmation": conf, "go_points": [x["name"] for x in gos],
                              "chosen": gos[0]["name"] if gos else None, "edge": edge}
    (OUT / "refit.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    return out


def counted(rf, workers=2):
    adoption()
    hashcheck("counted-start")
    dl = deadline_from(MARK / "counted_start", COUNTED_STOP_H)
    arms = {**ARMS, **SPEC_ARMS}
    for rid, r in rf["rivals"].items():
        for x in r["confirmation"]:
            if x["go"]:
                arms[f"{rid}:{x['name']}"] = x["cfg"]
    seeds, pool = list(COUNTED_SEEDS), list(POOL)
    repl = 0
    while True:
        sp = [spec("counted", a.replace(":", "_"), c, s) for a, c in arms.items() for s in seeds]
        run_jobs(sp, workers, dl)
        bad = sorted({s["seed"] for s in sp if not (RUNS / "counted" / f"{s['name']}.json").exists()})
        if not bad:
            break
        for b in bad:
            if repl >= MAX_REPL or not pool:
                require_complete(sp, "counted")
            seeds[seeds.index(b)] = pool.pop(0)
            repl += 1
    hashcheck("counted-report")
    val = {a: np.array([load("counted", a.replace(":", "_"), s)[P8] for s in seeds]) for a in arms}
    v1, I1 = q1(val["full"])
    v2, ci2 = q2(val["full"], val["space_off"])
    res = {"seeds": seeds, "replacements": repl, "Q1": v1, "I_full": I1,
           "inside_printed_interval_85_89": bool(0.85 <= float(val["full"].mean()) <= 0.89), "Q2": v2, "Q2_ci": ci2,
           "mean_full": float(val["full"].mean()), "sd_full": float(val["full"].std(ddof=1)),
           "mean_space_off": float(val["space_off"].mean()), "I_space_off": p8_I(val["space_off"])}
    v2s, cis = q2s(val["full"], val["space_off"], {a: val[a] for a in SPEC_ARMS})
    res.update({"Q2s": v2s, "Q2s_paired_ci": cis, "I_spec": {a: p8_I(val[a]) for a in SPEC_ARMS}})
    fl = json.loads((OUT / "floor.json").read_text())
    transfer = res["sd_full"] <= 2 * fl["F1_base"]["between_seed_sd"]
    for rid, r in rf["rivals"].items():
        pts = [val[f"{rid}:{n}"] for n in r["go_points"]]
        res[f"Q3_{rid}"] = q3(rid, pts, r["covered"], r["edge"])
        if "FAILS" in res[f"Q3_{rid}"]:
            res[f"Q3_{rid}"] += " (among the confirmed points of this search)"
        res[f"Q3_{rid}_points"] = {n: {"mean": float(val[f"{rid}:{n}"].mean()), "I": p8_I(val[f"{rid}:{n}"]),
                                       "paired_ci_vs_full": paired_ci(val["full"], val[f"{rid}:{n}"])}
                                   for n in r["go_points"]}
    res["Q3_B_note"] = ("report-only; if first-of-day retrieval failures are rare, P8 cannot tell rival B from the full "
                        "model, and a B REPRODUCES verdict says nothing on the retrieval-dependence of the claim")
    res["amendment_4_disclosure"] = "the 99% CI was adopted after a failing floor rate at 95% (Amendment 4)"
    if not transfer:
        for k in ("Q1", "Q2", "Q2s", "Q3_A", "Q3_B"):
            res[k] += " (floor not shown to transfer)"
    (OUT / "RESULT.json").write_text(json.dumps(res, indent=1, default=float) + "\n")
    return res


# -------------------------------------------------------------------------------------------------------- selftest
def selftest():
    # seeds
    assert not set(COUNTED_SEEDS) & FORBIDDEN_SEEDS and not set(CONF_SEEDS) & FORBIDDEN_SEEDS
    assert set(COUNTED_SEEDS) | set(CONF_SEEDS) | set(POOL) == set(range(118, 148))
    assert not allowed("floor", 12) and not allowed("floor", 118) and allowed("floor", 5)
    assert not allowed("design", 118) and allowed("design", 0) and not allowed("conf", 0)
    assert allowed("counted", 118) == (OUT / "ADOPTION.json").exists()
    assert not allowed("counted", 100) and not allowed("conf", 97)
    # whitelist
    assert P8 not in keep_for("design") and keep_for("counted") == (P8,)
    import target_registry as TR
    ents = TR.entries(TR.load())
    assert all(ents[k]["role"] == "tuned" for k in TUNED_ROWS), "a refit row is not tuned"
    tuned_recs()
    import target_uncertainty as TU
    r = TU.build(staged=True)[P8]
    assert all(r[k] == P8_REC[k] for k in P8_REC), "P8 record differs from the frozen one"
    # boxes and the install's override string
    for rid in RIVALS:
        U, H = design(rid)
        assert U.shape == (N_DESIGN, len(RIVALS[rid]["box"])) and (0 <= U).all() and (U <= 1).all()
        c = to_cfg(rid, U[0])
        assert all(RIVALS[rid]["box"][k][0] <= c[k] <= RIVALS[rid]["box"][k][1] for k in RIVALS[rid]["box"])
    assert override(ARMS["space_off"]) == BASE_OV + ",SPACE_RULE=none"
    # install checks, each in a fresh process
    code = ("import sys; sys.path.insert(0, %r); import rival_spacing_p8 as S; import numpy as np\n"
            "W, P = S.install(%s)\n"
            "W.N_LEARNERS = 60\n"
            "w = W.build(3)\n"
            "tot = [0.0]; _sp = W.space\n"
            "def space(w, *a, **k):\n"
            "    h0 = w.half.copy(); _sp(w, *a, **k); tot[0] += float(np.abs(w.half - h0).sum())\n"
            "W.space = space\n"
            "for _ in range(25): W.school_day(w)\n"
            "print(W.SPACE_RULE, W.KC_HALF, tot[0])\n")
    outs = {}
    for tag, cfg in (("none", {"SPACE_RULE": "none", "KC_HALF": 400.0, "FLOOR_FRAC": 0.2}),
                     ("v7h", {}), ("v7f", {"SPACE_RULE": "v7f", "SP_G": 0.3, "SP_T": 5.0, "KC_HALF": 300.0})):
        env = {**os.environ, "OVERRIDE": ""}
        p = subprocess.run([sys.executable, "-c", code % (str(HERE), repr(cfg))], capture_output=True, text=True,
                           cwd=HERE, env=env)
        assert p.returncode == 0, p.stderr[-2000:]
        outs[tag] = p.stdout.split()
    assert outs["none"][0] == "none" and float(outs["none"][1]) == 400.0
    assert float(outs["none"][2]) == 0.0, "SPACE_RULE none: practice changed a half-life"
    assert outs["v7f"][0] == "v7f" and float(outs["v7f"][2]) > 0, "v7f: no lengthening"
    assert outs["v7h"][0] == "v7h" and float(outs["v7h"][2]) > 0, "v7h: no lengthening"
    # v7f lengthens on a failed first-of-day practice; v7h shrinks it (SP_FAIL): checked on world.space directly
    code2 = ("import sys; sys.path.insert(0, %r); import rival_spacing_p8 as S; import numpy as np\n"
             "W, P = S.install(%s)\n"
             "W.N_LEARNERS = 4\n"
             "w = W.build(1)\n"
             "w.last_prac[:, 0] = 0; w.half[:, 0] = 100.0\n"
             "i = np.arange(4); k = np.zeros(4, int); y = np.array([False, False, True, True])\n"
             "W.space(w, i, k, 20, y)\n"
             "print(*w.half[:, 0])\n")
    h = {}
    for tag, cfg in (("v7f", {"SPACE_RULE": "v7f"}), ("v7h", {}), ("none", {"SPACE_RULE": "none"})):
        p = subprocess.run([sys.executable, "-c", code2 % (str(HERE), repr(cfg))], capture_output=True, text=True,
                           cwd=HERE, env={**os.environ, "OVERRIDE": ""})
        assert p.returncode == 0, p.stderr[-2000:]
        h[tag] = [float(x) for x in p.stdout.split()]
    assert h["v7f"][0] > 100 and h["v7f"][0] == h["v7f"][2], "v7f must lengthen regardless of success"
    assert h["v7h"][0] < 100 < h["v7h"][2], "v7h: failure shrinks, success lengthens"
    assert h["none"] == [100.0] * 4
    # specificity arm through the frozen cc switch: installs, limit() == k_tilde, protected constants unchanged
    p = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, %r); import rival_spacing_p8 as S; "
                        "W, P = S.install({'_GC': 0}); print('ok')" % str(HERE)], capture_output=True, text=True,
                       cwd=HERE, env={**os.environ, "OVERRIDE": ""})
    assert p.returncode == 0 and p.stdout.strip() == "ok", p.stderr[-2000:]
    p = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0, %r); import rival_spacing_p8 as S; "
                        "S.install({'SPACE_RULE': 'none', 'BETA_LAMBDA': 0.5})" % str(HERE)], capture_output=True,
                       text=True, cwd=HERE, env={**os.environ, "OVERRIDE": ""})
    assert p.returncode != 0 and "BETA_LAMBDA" in p.stderr, "install must refuse BETA_LAMBDA"
    # verdict strings, on synthetic values
    c, st = P8_REC["centre"], P8_REC["sd"]
    z = np.linspace(-1, 1, 10) * 1e-4
    f = c + z
    assert q1(f)[0] == "REPRODUCED (I <= 3)"
    assert q1(c + 4 * st + z)[0] == "NOT REPRODUCED (above band)"
    assert q1(c - 4 * st + z)[0] == "NOT REPRODUCED (below band)"
    assert q2(f, f - 5 * st + z[::-1])[0].startswith("NECESSARY")
    assert q2(f, f - 2 * st + z[::-1])[0] == "LOWERS BUT STAYS IN BAND"
    assert q2(f, f + z[::-1] * 50)[0] == "NO DETECTABLE EFFECT"
    assert q2(f, f + 2 * st + z[::-1])[0] == "OPPOSITE DIRECTION (spacing off raises P8)"
    assert q2(f, f + 5 * st + z[::-1])[0].endswith("and leaves the band upward")
    # "LOWERS BUT LEAVES THE BAND UPWARD" needs the off arm's seed variance far below the full arm's; it is a defensive
    # branch (Amendment 1 (1)); no hand-built paired case reaches it, so this only checks q2 runs on such input
    assert q2(np.array([c + 2.0 * st, c + 3.4 * st, c + 4.8 * st]),
              np.array([c + 3.20 * st, c + 3.21 * st, c + 3.22 * st]) - 0.0)[0] in (
        "NO DETECTABLE EFFECT", "LOWERS BUT LEAVES THE BAND UPWARD (full model near the upper cut)")
    assert q2(c + 4 * st + z, f)[0] == "NOT ASSESSED (full model not reproduced)"
    base5 = f - 5 * st + z[::-1]
    assert q2s(f, base5, {"a": f - 1.5 * st + z, "b": f + z})[0].startswith("SPECIFIC")
    assert q2s(f, base5, {"a": f - 5 * st + z, "b": f + z})[0] == "SHARED (also leaves the band: a)"
    assert q2s(f, f - 2 * st + z, {"a": f})[0] == "NOT ASSESSED"
    assert override(SPEC_ARMS["no_growth_coupling"]) == BASE_OV
    assert q3("A", [f]).startswith("RIVAL A REPRODUCES P8 (1 of 1")
    assert q3("A", [c - 5 * st + z, c + 5 * st + z]) == "RIVAL A FAILS P8 (0 of 2 GO points inside the cut; below and above band)"
    assert q3("B", []) == "RIVAL B: GO NOT FOUND UNDER THIS SEARCH"
    assert q3("B", [], coverage_ok=False) == "RIVAL B: GO NOT FOUND (screen coverage failed)"
    assert q3("A", [f], edge=["KC_HALF"]).endswith("(edge-fitted: KC_HALF)")
    # GO rule
    I0 = {k: 1.0 for k in TUNED_ROWS}
    assert go_distance({**I0, "G2_share": float("nan")}, I0)[0] == math.inf, "a NaN row must fail GO"
    assert row_I({k: [np.nan, 0.0, 0.0] for k in TUNED_ROWS}, tuned_recs())["G2_share"] == math.inf
    try:
        p8_I([0.87] * 9 + [float("nan")])
        raise AssertionError("a NaN P8 must not reach a verdict")
    except SystemExit:
        pass
    assert go_distance(I0, I0)[0] == 0.0
    assert go_distance({**I0, "G2_share": 3.4}, I0)[0] > 0
    assert go_distance({**I0, "G2_share": 5.4}, {**I0, "G2_share": 5.0})[0] == 0.0
    assert go_distance({**I0, "G2_share": 6.1}, {**I0, "G2_share": 5.0})[0] > 0
    # emulator helper
    g = np.random.default_rng(0)
    U = g.random((24, 3))
    Y = 1 + U[:, 0] - 2 * U[:, 1] ** 2
    Uh = g.random((6, 3))
    assert emulate(U, Y, Uh, 1 + Uh[:, 0] - 2 * Uh[:, 1] ** 2)[1] > 0.999
    print("selftest: PASS")


def selftest_pipeline():
    """The refit and counted code end to end on SYNTHETIC run files in a temporary folder (no simulator, no real seed
    is touched): every phase, the screen, coverage, GO, replacement of a failed seed, and every report field."""
    import tempfile
    g = globals()
    saved = {k: g[k] for k in ("OUT", "RUNS", "MARK", "run_jobs")}
    recs = tuned_recs()
    tmp = Path(tempfile.mkdtemp())
    g["OUT"], g["RUNS"], g["MARK"] = tmp, tmp / "runs", tmp / "markers"
    fail_once = {"counted": 121}
    UA, _ = design("A")
    plantA = int(np.lexsort((np.arange(N_DESIGN), np.abs(UA - 0.5).max(1)))[0])
    nan_at = (f"Ad{plantA:02d}-s0", "G2_share")

    def fake_run_jobs(specs, workers=2, deadline=None):
        for sp in specs:
            f = RUNS / sp["phase"] / f"{sp['name']}.json"
            if f.exists():
                continue
            if sp["phase"] == "counted" and sp["seed"] == fail_once.get("counted") and "space_off" in sp["name"]:
                continue  # a crash: no file
            rng = np.random.default_rng(abs(hash((sp["name"], sp["seed"]))) % 2 ** 32)
            c = sp["cfg"]
            st = {}
            for k in keep_for(sp["phase"]):
                if k == P8:
                    shift = -0.04 if c.get("SPACE_RULE") == "none" and "KC_HALF" not in c else 0.0
                    st[k] = 0.87 + shift + 0.005 * rng.standard_normal()
                else:
                    r = recs[k]
                    base = r.get("centre", r.get("edge", 0.0) + r.get("sign", 1) * 0.1)
                    pen = 0.0
                    if "KC_HALF" in c:
                        pen = 2.0 * (c["KC_HALF"] / 1755 - 0.3) ** 2
                    st[k] = base + (r.get("sd") or 0.05) * (pen + 0.1 * rng.standard_normal())
            if sp["name"] == nan_at[0] and sp["phase"] == "design":
                st[nan_at[1]] = float("nan")
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(json.dumps({"spec": sp, "seconds": 0, "stats": st}) + "\n")
    try:
        g["run_jobs"] = fake_run_jobs
        (tmp / "ADOPTION.json").write_text(json.dumps({"registration": "test", "commit": "test", "p8_record": P8_REC}))
        (tmp / "floor.json").write_text(json.dumps({"F1_base": {"between_seed_sd": 0.006}}))
        rf = refit()
        for rid in RIVALS:
            r = rf["rivals"][rid]
            assert len(r["confirmation"]) == 3 and "identification_sd_units" in r and isinstance(r["covered"], bool)
        assert rf["rivals"]["A"]["covered"] is False, "a NaN at the plant must leave coverage failed"
        res = counted(rf)
        assert res["replacements"] == 1 and 121 not in res["seeds"] and 133 in res["seeds"]
        for k in ("Q1", "Q2", "Q2s", "Q3_A", "Q3_B"):
            assert isinstance(res[k], str) and res[k]
        assert res["Q1"].startswith("REPRODUCED") and res["Q2"].startswith("NECESSARY"), (res["Q1"], res["Q2"])
    finally:
        for k, v in saved.items():
            g[k] = v
        import shutil
        shutil.rmtree(tmp, ignore_errors=True)
    print("selftest pipeline (synthetic): PASS")


def main(argv):
    if not argv:
        raise SystemExit(__doc__)
    cmd = argv[0]
    if cmd == "job":
        job(json.loads(argv[1]))
    elif cmd == "selftest":
        selftest()
        selftest_pipeline()
    elif cmd == "floor":
        floor()
    elif cmd == "run":
        rf = refit()
        counted(rf)
    else:
        raise SystemExit(f"unknown command {cmd}")


if __name__ == "__main__":
    main(sys.argv[1:])
