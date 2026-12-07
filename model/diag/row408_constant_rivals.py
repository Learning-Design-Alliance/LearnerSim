"""
work queue row 408 (David, 23 Nov 2026): six constants kept by judgement, re-decided by rival test. For each
constant, every defensible value (the current one and each published reading) is run as a rival on the same base and
the same spent seeds and scored by its probability against every target it affects; the most probable is PROPOSED as
the default and the rest are disclosed with their scores. A PROPOSAL, NOT AN ADOPTION: no default changes here
(release_base.py, constants.yaml and every pinned file are untouched; constants are set per job on a clone, runtime
overrides only). DEVELOPMENT EVIDENCE ON SPENT SEEDS. Supersedes, once David decides, the judgement parts of
-. This docstring is the pre-registration; the file is committed alone, before any run of it. Amendments are
separate commits made before the result they affect is read, and the registered verdicts are reported beside them.

ADDENDUM 1, THE RE-READ ON THE BASE (23 Nov 2026; committed alone, before any re-read run). Row 408 ran from a
worktree at an earlier commit, whose release base carried redundancy load (R188_KNOWN 1, R188_TAU .25, R188_RED_C 4).
Main then committed (rows 55/188 at H2-KS KS32: R188_KNOWN 4, R188_TAU 0, R188_RED_C 32). GAMMA_R
multiplies that load, so every row 408 reading is re-read on the current base before any release_base.py change. What
changes: ONLY THE BASE. release_base.REL is imported as before, so every cell is the REL plus its constant; the
expected base commit is origin/main HEAD at this addendum's parent, (release_base.py as at an earlier commit; world.py
unchanged since an earlier commit, before an earlier commit). The rivals, targets, readouts, seeds, scorer, admissibility rule (A1, A2,
A3 one REL seed SD), positivity, CLEAR/ADEQUATE rules, sensitivities, combination rule, advice rule and every verdict
string are unchanged (the strings keep "ROW 408"). The clone is frozen at this addendum's commit and run from a
worktree at it. Records go to <scratch>/row408-reread/ and aggregates to diag/out/row408-reread/ (the first read's
scratch and outputs are left as they are). Three reproduction references had to move, because row 26e's kept records
are on the base and no longer the current base's:
  F2 (REPLACED): REL reproduces the current base's committed records, those of the run that set it (row 188 KS edge,
     diag/out/row188-ks-edge/records, cell KS32, spec set equal to the REL): KA seeds 0-9 and TGT seeds 0-3 by
     record digest, and SA1 seeds 0-9 by per-seed g (row267_session_carry.per_seed "SA1rel"; that run used another SA1
     readout function, so digests differ by construction). Checked before this commit on already-kept records only (no
     new run): row 408's first-read REL equals row 188 follow-up's T25_4 cell (the base) on all 10 KA digests, all
     4 TGT digests and all 10 SA1 g. Beside, deciding nothing: whether REL's W26E acc and gap statistics on the new base
     equal the first read's (row 26 part 4 found school_day has no assisted attempts, so the load should not reach it).
  AF1 (REPLACED): no E19/E10 records exist on the base. A new spec OLDREL (the REL with R188_KNOWN 1,
     R188_TAU .25, R188_RED_C 4, i.e. the first read's base) runs on E19 and E10, all 31 seeds, and must equal the first
     read's kept REL records (which equalled row 26e's) by digest and comps; with AF3 (every advice record took the
     current REL) this shows the harness unchanged and only the base moved. OLDREL's records must have rel_took equal to
     that set and GAMMA_R .5. Beside, deciding nothing: REL against OLDREL by row 26c's adv_level ("ROW 408 RE-READ:
     AGAINST ..."), i.e. what itself moves in the advice.
  F3, F4, AF3 read release_base.REL, so they check the new base without change. F1 (INERT R188_RHO .75) still holds by
     construction: R188_GAIN is 0 on the base.
Code test before this commit (no new run): floor() and advice_floor() fed the first read's kept records ran without
error (F2 there fails at KA and SA1, as it must on the old base; TGT digests already equal KS32's, so the load does not
reach the targets readout; AF1 passes with REL's records standing in for OLDREL's, and the -against-beside
line was formed).
Old-base and new-base results are set side by side in the README from the two report.json files (descriptive, after the
read). Compute: as row 408 (timing.json there: about 3 h wall at 4 workers, peak about 2.8 GB) plus OLDREL's 62 jobs
(about 0.15 h); same 4 workers, nice 10; launched detached with a tracked watcher, resumable from the records.

BASE: release_base.REL and HARNESS, imported, never retyped (at this commit: G9 1, G9_F1_SESS 4, G9_F1_RTRACE True,
G9_R102 1, OCC_SD .32, FACT_FIX 1, FACT_FIX_GROWTH 1, QUIT_CURVE 2, FACT_FIX_SHOWN 1, R56_POT .11248, G9_R102_AS .0625,
G9_T1 1.7435548, R188_RED 2, R188_KNOWN 1, R188_TAU .25, R188_RED_C 4, WD_CLOCK 1, R401_CS 1, R401_T
13.649, R401_SIGMA 1, R401_RHO 0, R401_TS 1.896, R401_IOTA 0, R401_TAU 0, R401_BRANCH 0; HARNESS
evaluate.R58_DESIGN_FIX True). Every rival is REL plus one constant (the combination: REL plus the leaders). Clone:
lab/clone_lab.py frozen at this file's commit and run from a git worktree at it (another session commits in the
checkout); edit/ = HEAD + diag/row115_slot_tau.patch (inert at default), the tree of rows 403b and 26b-26e, so the floor
can compare with row 26e's kept records. If main moves mid-run, the run finishes on this commit and the README says so.

THE RIVALS (values; every one is a runtime override; each value is its own single-cell family, equal priors):
  GAMMA_R (logit cost per element of overload in the response; world.py attempt and the test response): .5 (current),
    1.4, 2.0, 2.7. Halford, Baker, McCredden & Bain 2005 (SOURCE-CHECKS "Row 26, part 2"): 1.40 raw and 2.04 corrected
    for guessing on the display-held contrast (2 x 3-way vs 4-way), 2.02 / 2.72 on 3-way vs 4-way.
  PK0 (chance of using a newly found shortcut at the next chance): .10 (current; Siegler & Stern 1998's next-session
    reading, about 0-.13) against the same-session reading .73 and .80 (pp. 387-388). world.py has one pK and no session
    boundary, so a pK high within the sitting that falls back by the next session is NOT EXPRESSIBLE without a world.py
    change; only scalars are scored.
  Q_RUN (log-odds step of stopping after an error): .5 (current) against Johansson, Savi, van der Maas & Hofman 2024
    (preprint) .74 (subtraction) and .81 (addition).
  NOTICE_K (slope of noticing that a component applies beyond its taught context): 8 (current) against Gick & Holyoak
    1983's bound 0.75-7.1: .75, 1.5, 3 (row 26b's points) and 7.1 (the bound's top).
  SKIP_PAV (weight of performance-avoidance on skipping assigned work): .6 (current) against Schwinger et al. 2022's
    relative bound .53-.94 at SKIP_MAP .5: .53, .7047 (the point ratio .272 / .193 x .5) and .94. Mapping (row 26's):
    self-handicapping (mostly self-reported) stands for skipping assigned work, and bivariate correlations are taken as
    proportional to logit weights, so SKIP_PAV / SKIP_MAP = .272 / .193 (CI ends 1.06-1.87).
  G_UNANCHORED: NOT SCOREABLE (verdict string below). Simonsmeier et al. 2022 correlate pretest knowledge, a test score
    on a fixed scale, with gain normalised by the test's maximum. The model's analogue needs two choices reserved
    for David: prior as the absolute level or as the level relative to the learner's own limit L, and "max" as L or as
    a common scale. Row 26b showed the choice reverses the answer (absolute: r +.15 to +.32, above the source at every
    level and rising with G_UNANCHORED; relative: -.08 to -.13, inside the source's CI from .067 to .25), and the
    source's own scale (a test score, a fixed maximum) maps onto neither model quantity without a further judgement. So
    no mapping is stated here and no family is scored. Beside, deciding nothing: r under the three readings (absolute
    with L as max, absolute with a common max, relative), at G_UNANCHORED 1/15, 1/8 (current), .25, .5 and 1, on this
    base (row 26b's readout).
  Beside every per-value table (deciding nothing): the READING-LEVEL score, the current value against the source's range
  as one family with its values as cells (rival_score's uniform grid): GAMMA_R {1.4, 2.0, 2.7}, PK0 {.73, .80}, Q_RUN
  {.74, .81}, NOTICE_K {.75, 1.5, 3, 7.1}, SKIP_PAV {.53, .7047, .94}.

THE TARGETS. Method (the callers' own, stated): rows 267 and 401 scored each mechanism against (a) the sourced targets it
was built to answer and (b) the known answers and P13 every caller carried (row 188 the same, plus SA1), and used the
other tuned targets, row 30's sign pattern and B7's sign as an admissibility guard. Here: (a) each constant's own
primary-source target, (b) every known answer in the battery with a published size, SA1 and P13. One target set for all
six constants, since each target is scored for every constant that reaches it (a target that no rival of a constant
moves is identical in its cells and cancels in rival_score, kept so the score is over every affected target, as
asks). Sigma convention: known answers as the battery scores them (sqrt(spread^2 + widening^2), known_answers.
PUBLISHED); a band read as +-2 sigma (rival_score.band_target); a printed 95% CI as half width / 1.96; derived sampling
SEs as stated; a judgement widening W, stated per target, added in quadrature where one estimate from another population
or instrument stands for the model's ages 8-11 (sensitivity S1 removes every W).
  HALFORD   GAMMA_R's. The model's accuracy drop per element of overload on the PRODUCTION scale (row 26c's primary
            readout "prod": mean over overloaded practice attempts in the first 180 school days of (logit q0 - logit q)
            / overload, q0 the same attempt with no overload; before multiple-choice guessing and recognition), against
            Halford's display-held contrast corrected for guessing: q = 2p - 1 at p = 53/60 (2 x 3-way) and 39/60
            (4-way), Table 1 p. 74: 2.037; SE .747 (derived here: binomial on 60 answers a cell, delta method, cells
            independent, which is conservative since the same 30 people answered both); W .5 logits (experienced adults
            on one graph task). Sigma sqrt(.747^2 + .5^2) = .899. S4 (beside): the OBSERVED-scale readout "raw" against
            the raw contrast 1.405 (SE .484, W .5).
  PKMIX     PK0's. The source's reading applies per next chance: Siegler & Stern's same-session use (.73 mixed, about .80
            blocked; band [.73, .80], centre .765, sigma .0175) to a next chance on the discovery's own school day (on
            the release base SIT_SCHED is 0, one practice block a taught domain a day, so the same day is the same
            sitting), the next-session use (about 0 for the shortcut, .13 for the unconscious one, Fig. 6; band [0, .13],
            centre .065, sigma .0325) to a later day. The readout per seed: PK0 minus the source's expectation over that
            seed's discovery events with an uncensored next composite attempt on the hyperedge (row 26c's gap readout;
            pK before every such attempt is PK0 exactly, its FP3), i.e. PK0 - (s .765 + (1 - s) .065), s the same-day
            share among uncensored events (same_day_share / (1 - censored_share)). Target 0, sigma sqrt(sm^2 + .10^2) =
            .1027, sm = sqrt((.3 x .0175)^2 + (.7 x .0325)^2) = .02335 at s = .3 (rows 26c-26e: .30), W .10 (second
            graders on a conceptual shortcut a week apart, against a chunked route a school day apart).
  QRUN      Q_RUN's. Mapping: under QUIT_CURVE 2 world.quit_chance is called only after a failure, with Q_RUN x min(err_run,
            1) + QC_KSTEP x [err_run >= 2]; the source fits a linear slope over 0-10 sequential errors, quits after a
            correct answer included. The model never evaluates quitting at err_run 0, so no slope over the runs it visits
            contains Q_RUN (from the first error on, Q_RUN shifts every post-failure logit equally; the slope from the
            second error is QC_KSTEP, dataset-derived and not this row's). The source's per-error beta is therefore read
            as the model's step from no error to one, logit(quit | 1) - logit(quit | 0) = Q_RUN exactly (an identity,
            computed from the installed value, no seed noise). Target band [.74, .81] (centre .775, sigma .0175) with W
            .10 (a preprint; heavy users of one platform; learner-chosen practice): sigma .1015. The between-learner SD
            of the slope (.35-.37) is NOT EXPRESSIBLE (one scalar Q_RUN) and is not a target.
  NOTICE    NOTICE_K's. Row 26's mapping: one story = one taught case, two stories compared = "compare"; the rise in
            logit noticing from one to two analogs is NOTICE_K x SPAN_CMP x (1 - span after one case) = NOTICE_K x .25 x
            .665 = NOTICE_K x .16625 at world.py's SPAN0 .3, SPAN_CASE .05, SPAN_CMP .25 (read from the clone's world.py,
            asserted). An identity, no seed noise. Target: the band over the source's 16 one-vs-two readings (one analog:
            30/75 restated p. 4, 21/53 Table 6; two compared, without principle or diagram: 45/80 Table 6, 40/67 Table
            7A, 40/79 and 34/79 Table 9A; noticing = unhinted / total, or (unhinted - 10) / (total - 10) with the 10% no-
            analog base rate): logit rise .1252-1.1732 (NOTICE_K .753-7.057), read as +-2 sigma (centre .6492, sigma
            .2620), W 0 (the band already spans conditions and both definitions, a factor of nine). Adults, cross-domain.
  SCHW      SKIP_PAV's. r(performance-avoidance, share of assigned work skipped) across learners, Fisher-z mean over the
            taught domains (row 26b's B4 readout, the latent goal), against Schwinger et al. 2022 Table 3 .272 [.231,
            .312] (sigma .0206) with W [sealed] (self-handicapping, mostly self-reported and broader than skipping; G4_skip's
            declared mismatch): sigma .1021. S5 (beside): the goal read at the PALS reliability .74 (row 26b's beside).
  B1, B2, B3, B4, B5, B9, B6_novice, B6_reversal: the known-answer battery (Readout.ka(400), the full battery), per seed g
            by known_answers.contrast's rule (row55_release_base.per_seed_contrast), against known_answers.PUBLISHED with
            sqrt(spread^2 + widening^2).
  SA1       row 267's carry readout (design SA1, N 1000, unpatched clone: SA_C 0, the release base), g integrated - split
            at delayed_10, against Mwangi & Sweller 1998 pooled g .46, SE .24.
  P13       P13_summer_loss from the targets readout (seeds 0-3), band [.05, .35] as +-2 sigma (row 188's convention;
            row 267 used row 102's implausibility, disclosed).
  HELD-OUT CHECK (made from targets.yaml's roles and the readouts' code; holdout.yaml and shared/holdout.py are not
  opened): every scored statistic is a known answer (a readout, not a registry target), a tuned registry row (P13) or a
  source value no registry row holds. Targets with role held-out are not scored, P4_novice and P4_expert included
  (row 188 scored P4 under its own brief; GAMMA_R surely reaches P4, and that reach is not read here). No readout
  computes IAFM_theta (staged held out; row 26b's ask 4 stays unrun), G4_skip (skip share against the post-test; SCHW
  is against the goal), P8_pre_gain or any patterns.py statistic. E10 is held out of the advice: reproduction
  and beside only.

THE READOUTS (each reused, not rewritten; seeds: KA, SA1, W26E, W26B 0-9; TGT 0-3; R30 0-5; advice all 31 spent seeds):
  KA     Readout.ka(400), the full battery (B1, B4, B5, B6, B7, B8, B9, B2SRC_M, B2SRC_S); spec with HARNESS.
  SA1    Readout.custom("row267_session_carry:readout_carry", design SA1, n 1000, lever none, plant None), imported
         from the clone's own frozen copy of diag (rows 267 and 188: freeze's extra files row267_session_carry,
         row245_split_attention, row266_fact_growth and release_base).
  TGT    Readout.targets() (the 33 tuned C2 rows, N 1500); world-side spec ("T" + cell).
  R30    Readout.design("a-spaced-retrieval", n 400, row30_schedules()): row 30's sign pattern (admissibility).
  W26E   row26e__split:world_readout (row 26c's capture: the per-element drop and the discovery gap; 180 school
         days, N 1500).
  W26B   row26b_constant_reads:world_readout (the lesson capture and the goal accumulator: r(prior, NG) three ways, and
         r(pav, share skipped); 180 school days, N 1500).
  E19    row26c_gamma_pk_reads:adv_readout part e19 (row 26e's harness: designs a (base, no_quitting), b, c; E1-E9).
  E10    the same, part e10 (design d; E10 beside only).

THE SCORE (diag/rival_score.py as committed; nothing in it changed). Per constant: families = its values, one cell each,
equal priors; evidence = the cell's Gaussian likelihood over the 15 targets (HALFORD, PKMIX, QRUN, NOTICE, SCHW, B1, B2,
B3, B4, B5, B9, B6_novice, B6_reversal, SA1, P13); the posterior normalised over the ADMISSIBLE families; paired seed
bootstrap, 2000 replicates, rng seed 408 (one index vector over seeds 0-9 for KA, SA1, W26E, W26B and the two identities,
one over 0-3 for P13). Reported per value: point posterior, bootstrap 2.5-97.5%, P(top), best-cell z per target, misses
(|z| > 2); for the top value: drivers against the runner-up and leave-one-target-out. The unconstrained posterior over
every value is reported beside.
  ADMISSIBLE (rows 267 and 401, fixed on the full seed sets before the bootstrap): A1 row 30's verdict "SIGN PATTERN MET";
  A2 B7's P(expected "+") >= .95 (known_answers.unc); A3 no TGT row other than P13 moves away from its band beyond one
  REL seed SD (clone_lab.side_effects against REL, targets.bands()). REL passes A3 by definition; a condition REL itself
  fails (A1 or A2) cannot tell its rivals apart, so it is reported and not applied. An inadmissible value keeps its
  unconstrained P in the table, marked, and is never proposed.
  POSITIVITY: a target MOVES for a constant when some non-current value shifts its seed mean from REL's, paired by seed,
  by at least 3 SE of the paired shift (or by any amount, for an identity with no seed noise). A constant with no moving
  target is NOT SEPARATED: the current value stays and nothing is proposed. A constant whose only moving target is its
  own identity target (QRUN, NOTICE) is reported "SEPARATED BY ITS OWN TARGET ONLY".
  CLEAR: rival_score's rule (posterior >= .5 and P(top) >= .8); else LEADING, NOT CLEAR. ADEQUATE: the top value's cell
  has no |z| > 2 on the targets the constant MOVES; else INADEQUATE AT <targets (z)>. A miss on a target the constant
  does not move is another constant's (or the base's) and is listed beside, "(MISSES ON TARGETS IT DOES NOT MOVE:
  ...)", not counted against it. Signs are printed with every z (positive = the model above the source).

THE VERDICT STRINGS (fixed here; the values above, none added after a result is read; p point posterior, [lo, hi] the
bootstrap 2.5-97.5%, q P(top)):
  "ROW 408 <C>: NOT SEPARATED (NO TARGET MOVES PAST SEED NOISE); CURRENT <v> STAYS"
  "ROW 408 <C>: NO ADMISSIBLE VALUE BUT THE CURRENT <v>; CURRENT STAYS; INADMISSIBLE: <v (reasons)>, ..."
  "ROW 408 <C>: PROPOSED DEFAULT <v> (p <p> [<lo>, <hi>], P(top) <q>); <CLEAR | LEADING, NOT CLEAR>; <ADEQUATE |
    INADEQUATE AT <t (z)>, ...>; CURRENT <v0> p <p> [<lo>, <hi>]; DRIVEN BY <three targets, log-lik difference against
    the runner-up, + favours the leader>; RIVALS: <v p [lo, hi]>, ...; INADMISSIBLE: <...|none>; MOVES: <targets>"
    with "ROW 408 <C>: CURRENT <v0> KEPT" in place of "PROPOSED DEFAULT <v0>" when the top is the current value, and
    "; SEPARATED BY ITS OWN TARGET ONLY" appended where that applies.
  "ROW 408 G_UNANCHORED: NOT SCOREABLE (THE PRIOR-KNOWLEDGE MAPPING IS UNDECIDED,: ABSOLUTE OR RELATIVE TO THE
    LEARNER'S LIMIT, AND THE GAIN'S MAXIMUM; ROW 26b SHOWED THE CHOICE REVERSES THE ANSWER); CURRENT 1/8 STAYS"
  "ROW 408 READING-LEVEL <C> (beside): CURRENT <p>, SOURCE RANGE <p>"
  CAVEAT on every result: development evidence on spent seeds; every own target rests on a mapping stated above and on
  adult or older samples except Johansson (grades 3-8) and Schwinger (39% school samples); the widenings W are
  judgement; QRUN and NOTICE are identities of the installed value under their mappings; the known answers are scored
  on the battery's designs; one constant at a time, the combination once, no other interaction read; a proposal is not
  an adoption: a default changes only by David's decision.

THE COMBINATION (run once, after the single reads, by rule). COMB = REL plus every constant's proposed default that
differs from its current value (G_UNANCHORED never; NOT SEPARATED and current-kept constants not). If none: "ROW 408
COMBINATION: NONE (NO CONSTANT PROPOSES A CHANGE)". If one: COMB is that cell, nothing further runs. Otherwise COMB runs
on KA, SA1, TGT, R30, W26E and W26B (same seeds) and is read: per target z at COMB; COMB's misses (every target);
admissibility; and, per leader, its misses on the targets its constant moves, alone against at COMB. Strings: "ROW 408
COMBINATION (<C v, ...>): <ADEQUATE | INADEQUATE AT <t (z)>, ...>; <ADMISSIBLE | INADMISSIBLE: reasons>"; "ROW 408
COMBINATION CHANGES NO SINGLE WINNER'S ADEQUACY" or "ROW 408 COMBINATION CHANGES ADEQUACY AT <C (alone -> combined)>,
..." (adequacy = no |z| > 2 on the constant's moved targets; a change of the set of misses without a change of adequacy
is listed beside). Interactions beyond this one combination are not read.

THE ADVICE (report-only; row 26e's harness and rule, imported). Specs: REL, each proposed default alone, and COMB (when
it has two or more leaders), each on E19 and E10 at all 31 spent seeds. Rule: row 108's (row 26c's adv_level: g in
learner SD, I3 = g +- 3 SE, margin .05 SD, .02 and .10 beside, K 3), against REL; advice change by row 403b's definitions
(REL SETTLED and the spec SETTLED in another class, or REL OPEN and the spec reverses its sign). Lines: "ROW 408 <spec>
(against REL): NO RECOMMENDATION CHANGES ON E1-E9 | RECOMMENDATION CHANGES AT <c (old -> new)>; ..." with "; OTHER
LABEL CHANGES AT ..", "; SIGN REVERSES AT ..", "; MOVES AT 3 SE: .."; "ROW 408 ADVICE: NO ADVICE LABEL CHANGES" or "ROW
408 ADVICE: <c> CHANGES AT <spec>, ...; ..."; E10 beside "ROW 408 <spec> E10 (HELD OUT OF THE ADVICE): <label>
(g <g>, shift <s>)". If no constant proposes a change, only REL runs (the reproduction).

SENSITIVITIES (beside, deciding nothing; per constant, the top value and its p): S1 every W removed; S2 without the
constant's own target; S3 the own target alone; S4 HALFORD on the observed scale against the raw 1.405 (SE .484, W .5);
S5 SCHW at the PALS reliability.

THE FLOOR (nothing is read unless all pass: "ROW 408: FLOOR FAIL: NOT READ (<checks>)"; an advice-floor failure (AF*)
withholds the advice only; fixed only by a dated amendment committed before the read it affects):
  F0 SCORER: rival_score.selftest passes.
  F1 INERT, IDENTICAL WHEN SET: INERT = REL with R188_RHO .75 (read only under R188_GAIN, 0 on the base) equals REL by
     record digest on KA, SA1, TGT, R30, W26E, W26B, E19 and E10 at seed 0.
  F2 REPRODUCTION: REL's W26E records, seeds 0-9, equal row 26e's kept "g26e-world" WREL records by digest and by the acc
     and gap statistics (JSON, sort_keys) (the code changed since row 26e, is inert on the base).
  F3 TOOK: every W26E record's took has GAMMA_R and PK0 at the cell's values and every REL key at REL's; every W26B
     record's took SKIP_PAV and G_UNANCHORED likewise (KA, SA1, TGT and R30 assert their sets in the job).
  F4 INSTRUMENTS: (a) HALFORD: in every W26E record the composite overloaded attempts' logit change equals +GAMMA_R x
     overload to 1e-6 (ka_max_dev; ka_n > 0), so the drop's sign is "correctness falls"; and REL's prod drop lies
     between 0 and GAMMA_R; (b) PKMIX: in every W26E record pK before every found next attempt equals PK0
     (pk_at_next_is_pk0) and there is an uncensored event; (c) SCHW: on REL's W26B records the planted r(pav, share)
     of +.30, -.30, +.27 and 0 are each recovered within .03 (seed mean) and the deranged control's |mean| <= .02;
     (d) QRUN and NOTICE: the identities recomputed from the clone's world.py (SPAN0, SPAN_CASE, SPAN_CMP; Q_RUN and
     NOTICE_K defaults) and strictly increasing in their constants.
  F5 PLANT ON THE REAL TARGETS: for each scored constant, rival_score.plant_family (the published values plus REL's
     per-seed noise) added as a family to its values has the top posterior, posterior >= .5 and P(top) >= .8.
  F6 RES: on REL, 3 x seed SE <= .15 for B1, B6_novice and SA1 (g), <= .05 for HALFORD (logits), <= .03 for SCHW (r);
     P13's seed SE <= .03.
  AF1 ADVICE REPRODUCTION: REL's E19 and E10 records equal row 26e's kept "g26e-e19" and "g26e-e10" REL records by digest
     and comps on all 31 seeds. AF2 PLANTS (rows 26c-26e's): each SETTLED ARM or REFERENCE AHEAD comparison of REL negated
     reads the opposite class, tagged [RECOMMENDATION CHANGES]; +-.10 SD on E6 and E9 where NO MATERIAL DIFFERENCE read
     ARM AHEAD and REFERENCE AHEAD; adv_level names a planted E6 +.10 among the advice changes (where REL's E6 is NO
     MATERIAL DIFFERENCE) and gives REL against itself no change and no move. AF3 TOOK: every advice record has
     base_kind "rel", rel_took = REL, and gamma_took the spec's GAMMA_R.

PRIORS (before any run; from rows 26b-26e's committed reports). GAMMA_R: the production drop is about .48 at .5 and 2.39
at 2.7 (row 26c), so HALFORD favours 2.0-2.7; the advice and the known answers moved little at those levels; 2.0 or 2.7
leads, NOT CLEAR. PK0: PKMIX near .28 for a scalar, so .10 (z about -1.7) far ahead of .73 and .80 (z above +4); CLEAR,
ADEQUATE only through W. Q_RUN: .5 sits at z about -2.7 on QRUN, .74 and .81 at about -.35 and +.35; between .74 and
.81 the other targets decide (quitting is off in most battery designs), so a source value leads, NOT CLEAR between them.
NOTICE_K: z on NOTICE about +2.6 at 8, -.6 at 3; 3 leads, 1.5 close; the battery barely moves. SKIP_PAV: r about .56-.71
(row 26b), all INADEQUATE at SCHW; .53 leads. G_UNANCHORED: not scored.

COMPUTE AND PLACEMENT (section 11; local only, no rented machine; this container:
4 cores, 15 GB, bash cgroup memory limit unset (memory.limit_in_bytes 9223372036854771712), so the host's 15 GB binds;
sibling sessions share the cores). Measured by a timing smoke before this commit (one job each, REL seed 0, a throwaway
lab; seconds and memory only, no readout looked at; disclosed):
  | job                          | n (stage 1 + 2)       | measured s/job | peak memory | source                | device                    | limit  |
  | TGT (targets, N 1500)        | 15 x 4 + 1 (+ 4)      | 168.9          | 675 MB      | timing smoke (row 408)| local, 4 workers, nice 10 | 15 GB  |
  | KA (full battery, N 400)     | 15 x 10 + 1 (+ 10)    | 24.4           | 148 MB      | same                  | same                      | same   |
  | SA1 (carry, N 1000)          | 15 x 10 + 1 (+ 10)    | 27.7           | 342 MB      | same                  | same                      | same   |
  | R30 (design a, N 400)        | 15 x 6 + 1 (+ 6)      | 21.2           | 168 MB      | same                  | same                      | same   |
  | W26E (180 days, capture)     | 15 x 10 + 1 (+ 10)    | 36.7           | 703 MB      | same                  | same                      | same   |
  | W26B (180 days, capture)     | 19 x 10 + 1 (+ 10)    | 33.7           | 241 MB      | same                  | same                      | same   |
  | E19 (designs a, a, b, c)     | (up to 7 x 31) + 1    | 61.8           | 172 MB      | same                  | same                      | same   |
  | E10 (design d)               | (up to 7 x 31) + 1    | 0.5            | not sampled | same                  | same                      | same   |
  PROJECTION: stage 1 (15 cells x TGT, KA, SA1, R30, W26E, W26B; 4 G_UNANCHORED cells x W26B; INERT seed 0 on all
  eight; REL on E19 and E10, 31 seeds) about 34,100 core-seconds, 2.4 h wall at 4 workers (x1.2: 2.8 h); stage 2 (COMB
  on the six, and up to six advice specs x 31 seeds) at most about 13,600 core-seconds, 0.95 h (x1.2: 1.1 h). Peak 4 x
  703 MB = 2.8 GB against 15 GB. Local is the only measured device and fits with a wide margin; a CPU-bound numpy job
  gains nothing from a GPU. Seen in the smoke: seconds and peak memory only. After it, the read code was exercised on
  copies of the smoke's REL seed-0 records with random noise added (a code test: every "cell" was REL's seed 0, so the
  printed strings carried REL's seed-0 own-target values, e.g. SCHW about z +3.4, row 26b's level; no rival cell had
  run). Launched detached with a tracked watcher (pgrep loop, sleep 120, timeout 7200000, restarted at its limit
  until done), resumable (per-job records are the checkpoint). Per-seed records stay in the scratch
  (LDA_SCRATCH_DIR/row408/); aggregates only in diag/out/row408/ (report.json, report.md, timing.json).

    LDA_SCRATCH_DIR=<scratch> python3 diag/row408_constant_rivals.py setup | go [hours] | report | timing
    LDA_SCRATCH_DIR=<smoke scratch> R408_SMOKE=1 python3 diag/row408_constant_rivals.py smoke   (seconds and memory only)
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")
import ast  # noqa: E402
import copy  # noqa: E402
import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

HERE = Path(__file__).resolve().parent
WM = HERE.parent
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
REPO = layout.repo(WM)
sys.path.insert(0, str(WM))
import release_base as RB  # noqa: E402  (the release base, defined once:)
sys.path.remove(str(WM))
sys.path.insert(0, str(HERE))
import rival_score as RS  # noqa: E402
import row108_advice as R108  # noqa: E402
import row115_eval_defaults as R115  # noqa: E402
import row403b_open_cells as R403B  # noqa: E402
import row26b_constant_reads as R26B  # noqa: E402
import row26c_gamma_pk_reads as R26C  # noqa: E402
import row26e_split as R26E  # noqa: E402
sys.path.insert(0, str(WM / "lab"))
import clone_lab as CL  # noqa: E402
from clone_lab import Lab, Readout, SPENT  # noqa: E402
sys.path.remove(str(WM / "lab"))
sys.path.insert(0, str(REPO / "shared"))
import paths as _paths  # noqa: E402
sys.path.remove(str(REPO / "shared"))

ROOT = _paths.scratch_root() / ("row408_smoke" if os.environ.get("R408_SMOKE") else "row408-reread")  # Addendum 1
SCR, KEEP = ROOT / "lab", ROOT / "records"
KEEP26E = _paths.scratch_root() / "row26e" / "records"
KEEP408 = _paths.scratch_root() / "row408" / "records"  # Addendum 1: the first read's records (base)
KSEDGE = HERE / "out" / "row188-ks-edge" / "records"  # Addendum 1: the run that set the base (cell KS32)
OUT = HERE / "out" / "row408-reread"
PYPATH = [str(HERE), str(WM / "lab")]
WMREL = layout.MODEL_REL
SA1_FILES = [f"{WMREL}/diag/{f}" for f in ("row267_session_carry.py", "row245_split_attention.py", "row266_fact_growth.py")] \
    + [f"{WMREL}/release_base.py"]
SEEDS31 = sorted(SPENT)
assert len(SEEDS31) == 31 and SEEDS31 == R26E.SEEDS
SEEDS = tuple(range(10))
TSEEDS = (0, 1, 2, 3)
RSEEDS = tuple(range(6))
REL = dict(RB.REL)
HARNESS = dict(RB.HARNESS)
BASE_D0011_SET = {"R188_KNOWN": 1, "R188_TAU": 0.25, "R188_RED_C": 4.0}  # Addendum 1: the first read's base keys
assert all(REL[k] != v for k, v in BASE_D0011_SET.items()) and REL["R188_RED"] == 2, "Addendum 1 expects the base"
OLDREL = {"set": {**REL, **BASE_D0011_SET}, "harness": dict(HARNESS)}
DAYS = 180
NBOOT = 2000
BOOT_SEED = 408

# ------------------------------------------------------------------------------------------------ rivals
CURRENT = {"GAMMA_R": 0.5, "PK0": 0.10, "Q_RUN": 0.5, "NOTICE_K": 8.0, "SKIP_PAV": 0.6, "G_UNANCHORED": 1 / 8}
SKIP_POINT = 0.5 * 0.272 / 0.193  # Schwinger 2022: performance-avoidance .272 over mastery-approach .193, x SKIP_MAP .5
VALUES = {"GAMMA_R": [0.5, 1.4, 2.0, 2.7], "PK0": [0.10, 0.73, 0.80], "Q_RUN": [0.5, 0.74, 0.81],
          "NOTICE_K": [8.0, 0.75, 1.5, 3.0, 7.1], "SKIP_PAV": [0.6, 0.53, SKIP_POINT, 0.94]}
SCORED = list(VALUES)
GU_VALUES = {"GU067": 1 / 15, "REL": 1 / 8, "GU25": 0.25, "GU5": 0.5, "GU1": 1.0}
TAG = {"GAMMA_R": "GR", "PK0": "PK", "Q_RUN": "QR", "NOTICE_K": "NK", "SKIP_PAV": "SP"}


def cell_name(c, v):
    if v == CURRENT[c]:
        return "REL"
    return f"{TAG[c]}{v:.4f}".replace(".", "p")


CELLS = {"REL": {}}
for _c, _vs in VALUES.items():
    for _v in _vs:
        if _v != CURRENT[_c]:
            CELLS[cell_name(_c, _v)] = {_c: _v}
for _n, _v in GU_VALUES.items():
    if _n != "REL":
        CELLS[_n] = {"G_UNANCHORED": _v}
GU_CELLS = [n for n in GU_VALUES if n != "REL"]
FULL_CELLS = [n for n in CELLS if n not in GU_CELLS]
INERT = {"R188_RHO": 0.75}
FAMILY_OF = {c: {f"{c} {v:g}": cell_name(c, v) for v in vs} for c, vs in VALUES.items()}

# ------------------------------------------------------------------------------------------------ targets
def _logit(p):
    return math.log(p / (1 - p))


def halford():
    """Halford et al. 2005 Table 1 p. 74: 2 x 3-way 53/60, 4-way 39/60 correct; binary choice (chance .5)."""
    n, p1, p2 = 60, 53 / 60, 39 / 60
    raw = _logit(p1) - _logit(p2)
    se_raw = math.sqrt(1 / (n * p1 * (1 - p1)) + 1 / (n * p2 * (1 - p2)))
    q1, q2 = 2 * p1 - 1, 2 * p2 - 1
    cor = _logit(q1) - _logit(q2)
    v = lambda p, q: (p * (1 - p) / n) * (2 / (q * (1 - q))) ** 2  # noqa: E731
    se_cor = math.sqrt(v(p1, q1) + v(p2, q2))
    assert abs(raw - 1.405) < 0.002 and abs(cor - 2.037) < 0.002 and abs(se_cor - 0.747) < 0.002 \
        and abs(se_raw - 0.484) < 0.002, (raw, cor, se_raw, se_cor)
    return {"raw": raw, "se_raw": se_raw, "cor": cor, "se_cor": se_cor}


def gick_holyoak():
    """Gick & Holyoak 1983: (unhinted %, total %) for one analog and for two analogs compared (no principle, no
    diagram); noticing raw = u / t and base-rate corrected (u - 10) / (t - 10). Returns the logit rises, one to two."""
    one = [(30, 75), (21, 53)]
    two = [(45, 80), (40, 67), (40, 79), (34, 79)]
    rises = []
    for f in (lambda u, t: u / t, lambda u, t: (u - 10) / (t - 10)):
        for a in one:
            for b in two:
                rises.append(_logit(f(*b)) - _logit(f(*a)))
    lo, hi = min(rises), max(rises)
    assert abs(lo - 0.1252) < 1e-4 and abs(hi - 1.1732) < 1e-4, (lo, hi)
    return {"rises": rises, "lo": lo, "hi": hi}


HAL = halford()
GH = gick_holyoak()
W = {"HALFORD": 0.5, "PKMIX": 0.10, "QRUN": 0.10, "NOTICE": 0.0, "SCHW": 0.10}
PK_SAME, PK_NEXT = (0.73, 0.80), (0.0, 0.13)
S_REF = 0.3


def _band(lo, hi):
    return (lo + hi) / 2, (hi - lo) / 4


def pk_mix_sigma():
    _, ss = _band(*PK_SAME)
    _, sn = _band(*PK_NEXT)
    return math.sqrt((S_REF * ss) ** 2 + ((1 - S_REF) * sn) ** 2)


def own_targets(widen=True):
    w = W if widen else {k: 0.0 for k in W}
    q_mu, q_sd = _band(0.74, 0.81)
    n_mu, n_sd = _band(GH["lo"], GH["hi"])
    sch = RS.ci_target(0.272, 0.231, 0.312)
    return {
        "HALFORD": RS.Target(HAL["cor"], math.hypot(HAL["se_cor"], w["HALFORD"]),
                             "Halford et al. 2005 Table 1: 2x3-way vs 4-way, corrected for guessing; SE derived; W"),
        "PKMIX": RS.Target(0.0, math.hypot(pk_mix_sigma(), w["PKMIX"]),
                           "Siegler & Stern 1998 pp. 387-388 and Fig. 6, per next chance by day; W"),
        "QRUN": RS.Target(q_mu, math.hypot(q_sd, w["QRUN"]), "Johansson et al. 2024 (preprint) .74-.81, +-2 sigma; W"),
        "NOTICE": RS.Target(n_mu, math.hypot(n_sd, w["NOTICE"]),
                            "Gick & Holyoak 1983, 16 one-vs-two readings, +-2 sigma"),
        "SCHW": RS.Target(sch.mu, math.hypot(sch.sigma, w["SCHW"]), "Schwinger et al. 2022 Table 3 .272 [.231, .312]; W"),
    }


OWN = {"GAMMA_R": "HALFORD", "PK0": "PKMIX", "Q_RUN": "QRUN", "NOTICE_K": "NOTICE", "SKIP_PAV": "SCHW"}
IDENTITY = {"QRUN", "NOTICE"}
KA_SCORED = {  # name: (contrast id, design, x, y, key, group) as known_answers.CONTRASTS
    "B1": ("B1", "B1", "retrieval", "restudy", "delayed_7", "all"),
    "B2": ("B2", "B2SRC", "spaced", "heavy_massed", "delayed_7", "all"),
    "B3": ("B3", "B2SRC", "heavy_massed", "light_massed", "delayed_7", "all"),
    "B4": ("B4", "B4", "expanding", "uniform", "delayed_30", "all"),
    "B5": ("B5", "B5", "interleaved", "blocked", "immediate", "all"),
    "B9": ("B9", "B9", "interleaved", "blocked", "delayed_7", "all"),
    "B6_novice": ("B6_novice", "B6", "worked", "problem_solving", "delayed_7", "t1"),
    "B6_reversal": ("B6_reversal", "B6", "worked", "problem_solving", "delayed_7", "t3-t1"),
}
B7_READ = ("B7", "B7", "pretest", "extended_study", "delayed_7", "all")
TARGET_ORDER = ["HALFORD", "PKMIX", "QRUN", "NOTICE", "SCHW"] + list(KA_SCORED) + ["SA1", "P13"]


def targets(widen=True, halford_scale="prod", schw="latent"):
    KA = CL.known_answers_module()
    T = own_targets(widen)
    if halford_scale == "raw":
        T["HALFORD"] = RS.Target(HAL["raw"], math.hypot(HAL["se_raw"], W["HALFORD"] if widen else 0.0),
                                 "Halford raw 2x3-way vs 4-way; SE derived; W")
    for c, (cid, *_rest) in KA_SCORED.items():
        assert any(x[0] == cid for x in KA.CONTRASTS), cid
        g0, sp, wd = KA.PUBLISHED[c][:3]
        T[c] = RS.Target(float(g0), math.sqrt(sp ** 2 + wd ** 2), f"known_answers.PUBLISHED {c}")
    T["SA1"] = RS.Target(0.46, 0.24, "Mwangi & Sweller 1998 pooled g .46, SE .24")
    T["P13"] = RS.band_target(0.05, 0.35, "P13 band [.05, .35], +-2 sigma")
    assert list(T) == TARGET_ORDER or set(T) == set(TARGET_ORDER)
    return {t: T[t] for t in TARGET_ORDER}


# ------------------------------------------------------------------------------------------------ readouts and specs
KA_RO = Readout.ka(400)
SA1_RO = Readout.custom("row267_session_carry:readout_carry", {"design": "SA1", "n": 1000, "lever": "none", "plant": None},
                        name="carry-SA1-none")
TGT_RO = Readout.targets()
R30_RO = Readout.design("a-spaced-retrieval", n=400, schedules=CL.row30_schedules(), name="row30-n400")
W26E_RO = Readout.custom("row26e_split:world_readout", {"days": DAYS}, name="g26e-world")
W26B_RO = Readout.custom("row26b_constant_reads:world_readout", {"days": DAYS}, name="world-y1")
E19_RO = Readout.custom("row26c_gamma_pk_reads:adv_readout", {"part": "e19"}, name="g26e-e19")
E10_RO = Readout.custom("row26c_gamma_pk_reads:adv_readout", {"part": "e10", "e10": True}, name="g26e-e10")
RO = {"TGT": TGT_RO, "W26E": W26E_RO, "W26B": W26B_RO, "SA1": SA1_RO, "KA": KA_RO, "R30": R30_RO, "E19": E19_RO,
      "E10": E10_RO}
WORLD_SIDE = {"TGT", "W26E", "W26B"}
SEEDS_OF = {"TGT": TSEEDS, "W26E": SEEDS, "W26B": SEEDS, "SA1": SEEDS, "KA": SEEDS, "R30": RSEEDS,
            "E19": tuple(SEEDS31), "E10": tuple(SEEDS31)}
FULL_KINDS = ("TGT", "W26E", "W26B", "SA1", "KA", "R30")
ADV = ["E1", "E2", "E3", "E6", "E7", "E8", "E9"]


def _sn(kind, cell):
    return ("T" + cell) if kind in WORLD_SIDE else cell


def specs(extra: dict | None = None) -> dict:
    on = R403B.on_base_spec
    sp = {}
    for nm, st in list(CELLS.items()) + [("INERT", INERT)] + list((extra or {}).items()):
        sp[nm] = on({"set": dict(st)})
        sp["T" + nm] = {"set": {**REL, **st}}
    sp["OLDREL"] = copy.deepcopy(OLDREL)  # Addendum 1 (E19, E10 only)
    return sp


def lab():
    return Lab(SCR, keep=KEEP)


def setup():
    L = lab()
    if not L.meta_path.exists():
        sha = L.freeze(extra_files=SA1_FILES)
        L.apply_patch(R115.PATCH, label="row115_slot_tau.patch (SLOT_TAU = .05, the literal)")
        print("clone at", sha, "in", L.dir)
    for k, v in specs().items():
        L.add_spec(k, v)


def J(L, kind, cell, seeds=None):
    pp = [str(L.dir / "edit" / WMREL / "diag")] if kind == "SA1" else PYPATH  # row 267's: the clone's own copy
    return [L.job(RO[kind], "edit", _sn(kind, cell), s, pythonpath=pp) for s in (seeds or SEEDS_OF[kind])]


def _run(L, jobs, deadline):
    r = L.run(jobs, workers=int(os.environ.get("R408_WORKERS", "4")), deadline=deadline, nice=10)
    for f in r.get("failed", []):
        print("FAILED:", f, flush=True)
    assert not r.get("failed"), "jobs failed"
    return r["left"] == 0


def recs(L, kind, cell, seeds=None):
    seeds = tuple(seeds or SEEDS_OF[kind])
    x = L.load(RO[kind], "edit", _sn(kind, cell), seeds, strict=True)
    x = sorted(x, key=lambda r: r["seed"])
    assert [y["seed"] for y in x] == list(seeds), f"missing {kind} {cell}: {[y['seed'] for y in x]}"
    return x


def world_constants(L) -> dict:
    """world.py's module-level defaults in the clone's edit tree (ast, no import)."""
    want = {"SPAN0", "SPAN_CASE", "SPAN_CMP", "Q_RUN", "NOTICE_K", "GAMMA_R", "PK0", "SKIP_PAV", "SKIP_MAP",
            "G_UNANCHORED", "R188_RHO", "R188_GAIN", "QUIT_CURVE", "SIT_SCHED"}
    src = (L.dir / "edit" / (layout.MODEL_REL + '/world.py')).read_text()
    found = {}
    for node in ast.parse(src).body:
        if not isinstance(node, ast.Assign):
            continue
        for tgt in node.targets:
            names = [tgt] if isinstance(tgt, ast.Name) else list(tgt.elts) if isinstance(tgt, ast.Tuple) else []
            vals = [node.value] if isinstance(tgt, ast.Name) else (
                list(node.value.elts) if isinstance(node.value, ast.Tuple) and len(node.value.elts) == len(names) else [])
            for n, v in zip(names, vals):
                if isinstance(n, ast.Name) and n.id in want:
                    try:
                        found[n.id] = ast.literal_eval(v)
                    except ValueError:
                        found[n.id] = float(eval(compile(ast.Expression(v), "<w>", "eval"), {}))  # 1 / 8
    return found


# ------------------------------------------------------------------------------------------------ stages
def stage1_jobs(L):
    jobs = []
    for kind in FULL_KINDS:  # longest first
        for cell in FULL_CELLS:
            jobs += J(L, kind, cell)
    for cell in GU_CELLS:
        jobs += J(L, "W26B", cell)
    for kind in RO:
        jobs += J(L, kind, "INERT", (0,))
    jobs += J(L, "E19", "REL") + J(L, "E10", "REL")
    jobs += J(L, "E19", "OLDREL") + J(L, "E10", "OLDREL")  # Addendum 1
    return jobs


def go(hours):
    deadline = time.time() + float(hours) * 3600
    setup()
    L = lab()
    t0 = time.time()
    if not _run(L, stage1_jobs(L), deadline):
        return print("chunk ended; run go again", flush=True)
    print(f"stage 1 done in {time.time() - t0:.0f} s", flush=True)
    rd = read_singles(L)
    comb, adv = plan_stage2(rd)
    print("stage 2:", json.dumps({"COMB": comb, "advice": adv}), flush=True)
    L = lab()
    if comb:
        L.add_spec("COMB", R403B.on_base_spec({"set": comb}))
        L.add_spec("TCOMB", {"set": {**REL, **comb}})
    jobs = []
    if comb:
        for kind in FULL_KINDS:
            jobs += J(L, kind, "COMB")
    for cell in adv:
        jobs += J(L, "E19", cell) + J(L, "E10", cell)
    t0 = time.time()
    if jobs and not _run(L, jobs, deadline):
        return print("chunk ended; run go again", flush=True)
    print(f"stage 2 done in {time.time() - t0:.0f} s; all runs done; run report", flush=True)


# ------------------------------------------------------------------------------------------------ values
def _ms(v):
    import numpy as np
    v = np.asarray(v, float)
    return float(v.mean()), (float(v.std(ddof=1) / math.sqrt(len(v))) if len(v) > 1 else 0.0)


def cell_spec_value(cell, const, comb=None):
    st = (comb or {}) if cell == "COMB" else INERT if cell == "INERT" else CELLS[cell]
    return float(st.get(const, CURRENT[const]))


def values_of(L, cell, wc, comb=None):
    """Per-seed values of every scored readout, plus what admissibility and the floor read, for one cell."""
    import row55_release_base as R55
    import row267_session_carry as R267C
    import row30_restudy as R30
    KA = CL.known_answers_module()
    v, extra = {}, {}
    ka = recs(L, "KA", cell)
    cs = {c[0]: c for c in KA.CONTRASTS}
    for nm, (cid, d, x, y, key, grp) in KA_SCORED.items():
        assert cs[cid][1:6] == (d, x, y, key, grp), (cid, cs[cid])
        rows = R55.per_seed_contrast(ka, d, x, y, key, grp)
        ref = KA.contrast([{"summary": r["stats"]["summary"]} for r in ka], cs[cid])
        assert abs(ref["g"] - sum(rw["g"] for rw in rows) / len(rows)) < 1e-12, nm
        v[nm] = [rw["g"] for rw in rows]
    b7 = R55.per_seed_contrast(ka, *B7_READ[1:])
    (m, se), (gm, gse) = _ms([r["D"] for r in b7]), _ms([r["g"] for r in b7])
    extra["B7"] = {"D": m, "se": se, "g": gm, "p_expected": KA.unc(m, se, gm, gse, len(b7), "+")["p_expected"]}
    v["SA1"] = [r["g"] for r in R267C.per_seed(recs(L, "SA1", cell), "SA1rel")]
    we = recs(L, "W26E", cell)
    pk0 = cell_spec_value(cell, "PK0", comb)
    mu_s, mu_n = _band(*PK_SAME)[0], _band(*PK_NEXT)[0]
    v["HALFORD"] = [r["stats"]["acc"]["all"]["prod"] for r in we]
    extra["HALFORD_raw"] = [r["stats"]["acc"]["all"]["raw"] for r in we]
    su = [r["stats"]["gap"]["same_day_share"] / (1 - r["stats"]["gap"]["censored_share"]) for r in we]
    v["PKMIX"] = [pk0 - (s * mu_s + (1 - s) * mu_n) for s in su]
    extra["same_day_share_uncensored"] = su
    wb = recs(L, "W26B", cell)
    v["SCHW"] = [r["stats"]["b4"]["r"] for r in wb]
    extra["SCHW_pals"] = [r["stats"]["b4"]["r_pav_at_rel"] for r in wb]
    dspan = wc["SPAN_CMP"] * (1 - (wc["SPAN0"] + wc["SPAN_CASE"] * (1 - wc["SPAN0"])))
    v["QRUN"] = [cell_spec_value(cell, "Q_RUN", comb)] * len(SEEDS)
    v["NOTICE"] = [cell_spec_value(cell, "NOTICE_K", comb) * dspan] * len(SEEDS)
    tg = recs(L, "TGT", cell)
    v["P13"] = [r["stats"]["P13_summer_loss"] for r in tg]
    extra["tgt"] = {r["seed"]: r["stats"] for r in tg}
    rr = recs(L, "R30", cell)
    rd = R30.readout([{"seed": r["seed"], "summary": r["stats"]} for r in rr])
    extra["R30"] = {"verdict": rd["verdict"], "D": {k: rd["RK"][k]["D"] for k in ("immediate", "delayed_7", "delayed_30")}}
    extra["we"], extra["wb"] = we, wb
    return {t: v[t] for t in TARGET_ORDER}, extra


def gu_values(L, cell):
    wb = recs(L, "W26B", cell)
    out = {}
    for k in ("r", "r_common_max", "r_share"):
        out[k] = R26B.agg([r["stats"]["b3"][k] for r in wb])
    return out


# ------------------------------------------------------------------------------------------------ scoring
def zrow(vals, T):
    out = {}
    for t, tg in T.items():
        m, se = _ms(vals[t])
        out[t] = {"mean": m, "se": se, "z": (m - tg.mu) / math.sqrt(tg.sigma ** 2 + se ** 2)}
    return out


def moves(vals, const, T):
    """Positivity: per target, whether some non-current value moves its seed mean from REL's past seed noise."""
    import numpy as np
    out = {}
    for t in T:
        best = None
        for fam, cell in FAMILY_OF[const].items():
            if cell == "REL":
                continue
            d = np.asarray(vals[cell][t], float) - np.asarray(vals["REL"][t], float)
            m, se = float(d.mean()), float(d.std(ddof=1) / math.sqrt(len(d)))
            mv = (abs(m) >= R108.K * se) if se > 0 else (m != 0)
            if best is None or (mv and not best["moves"]) or (mv == best["moves"] and abs(m) > abs(best["shift"])):
                best = {"cell": cell, "shift": m, "se": se, "moves": bool(mv)}
        out[t] = best
    return out


def admissibility(V, X, cells):
    import targets as TG
    bands = TG.bands()
    rel = X["REL"]
    rel_fail = {"A1": rel["R30"]["verdict"] != "SIGN PATTERN MET", "A2": not rel["B7"]["p_expected"] >= 0.95}
    out = {}
    for c in cells:
        x = X[c]
        a1 = x["R30"]["verdict"] == "SIGN PATTERN MET"
        a2 = x["B7"]["p_expected"] >= 0.95
        away = [] if c == "REL" else [k for k in CL.side_effects(rel["tgt"], x["tgt"], bands=bands)["moved_away_from_band"]
                                      if k != "P13_summer_loss"]
        reasons = ([f"A1 ({x['R30']['verdict']})"] if not a1 and not rel_fail["A1"] else []) + \
                  ([f"A2 (B7 P {x['B7']['p_expected']:.2f})"] if not a2 and not rel_fail["A2"] else []) + \
                  ([f"A3 ({', '.join(away)})"] if away else [])
        out[c] = {"A1": a1, "A2": a2, "A3_away": away, "admissible": not reasons, "reasons": reasons}
    return out, rel_fail


def _fmt_v(fam):
    return fam.split(" ", 1)[1]


def score_const(V, const, T, adm, n_boot=NBOOT, use=None):
    fams = FAMILY_OF[const]
    tt = {t: T[t] for t in (use or T)}
    ok = {f: [c] for f, c in fams.items() if adm[c]["admissible"]}
    vals = {c: {t: V[c][t] for t in tt} for c in fams.values()}
    r_un = RS.score({f: [c] for f, c in fams.items()}, vals, tt, n_boot=n_boot, seed=BOOT_SEED)
    r = RS.score(ok, vals, tt, n_boot=n_boot, seed=BOOT_SEED) if ok else None
    return r, r_un


def _p(x):
    return f"{x:.3f}" if x >= 0.001 else "<.001"


def _pq(r, f):
    q = r["families"][f]
    return f"p {_p(q['posterior'])} [{_p(q['boot_2.5'])}, {_p(q['boot_97.5'])}]"


def verdict_const(const, r, r_un, adm, mv, T):
    cur = next(f for f, c in FAMILY_OF[const].items() if c == "REL")
    moving = [t for t, m in mv.items() if m["moves"]]
    inad = [f"{_fmt_v(f)} ({'; '.join(adm[c]['reasons'])})" for f, c in FAMILY_OF[const].items()
            if not adm[c]["admissible"]]
    head = f"ROW 408 {const}: "
    if not moving:
        return head + f"NOT SEPARATED (NO TARGET MOVES PAST SEED NOISE); CURRENT {_fmt_v(cur)} STAYS", None
    if r is None or (list(r["families"]) == [cur]):
        return (head + f"NO ADMISSIBLE VALUE BUT THE CURRENT {_fmt_v(cur)}; CURRENT STAYS; INADMISSIBLE: "
                + (", ".join(inad) or "none")), cur
    top = r["top"]
    q = r["families"][top]
    zz = q["best_cell_z"]
    mine = [t for t in q["best_cell_misses"] if t in moving]
    other = [t for t in q["best_cell_misses"] if t not in moving]
    adequacy = ("ADEQUATE" if not mine else "INADEQUATE AT " + ", ".join(f"{t} ({zz[t]:+.2f})" for t in mine))
    if other:
        adequacy += " (MISSES ON TARGETS IT DOES NOT MOVE: " + ", ".join(f"{t} ({zz[t]:+.2f})" for t in other) + ")"
    lead = f"CURRENT {_fmt_v(top)} KEPT" if top == cur else f"PROPOSED DEFAULT {_fmt_v(top)}"
    s = head + f"{lead} ({_pq(r, top)}, P(top) {q['p_top']:.2f}); {'CLEAR' if r['clear'] else 'LEADING, NOT CLEAR'}; "
    s += adequacy
    if top != cur:
        s += (f"; CURRENT {_fmt_v(cur)} " + (_pq(r, cur) if cur in r["families"] else "INADMISSIBLE"))
    if r["drivers_top_vs_runner_up"]:
        drv = sorted(r["drivers_top_vs_runner_up"].items(), key=lambda kv: -abs(kv[1]))[:3]
        s += "; DRIVEN BY " + ", ".join(f"{t} {d:+.2f}" for t, d in drv)
    s += "; RIVALS: " + (", ".join(f"{_fmt_v(f)} {_pq(r, f)}" for f in r["order"] if f != top) or "none")
    s += "; INADMISSIBLE: " + (", ".join(inad) or "none")
    s += "; MOVES: " + ", ".join(moving)
    if set(moving) <= IDENTITY:
        s += "; SEPARATED BY ITS OWN TARGET ONLY"
    return s, top


def read_singles(L, n_boot=NBOOT):
    wc = world_constants(L)
    T = targets()
    V, X = {}, {}
    for c in FULL_CELLS:
        V[c], X[c] = values_of(L, c, wc)
    adm, rel_fail = admissibility(V, X, FULL_CELLS)
    res = {}
    for const in SCORED:
        mv = moves(V, const, T)
        r, r_un = score_const(V, const, T, adm, n_boot=n_boot)
        line, top = verdict_const(const, r, r_un, adm, mv, T)
        cur = next(f for f, c in FAMILY_OF[const].items() if c == "REL")
        res[const] = {"line": line, "top": top, "current": cur, "moves": mv, "score": r, "score_unconstrained": r_un,
                      "proposes": top is not None and top != cur and any(m["moves"] for m in mv.values())}
    return {"wc": wc, "T": T, "V": V, "X": X, "adm": adm, "rel_fail": rel_fail, "res": res}


def plan_stage2(rd):
    """The registered rule: COMB = REL plus every proposed default that differs from the current value."""
    comb, cells = {}, []
    for const in SCORED:
        x = rd["res"][const]
        if x["proposes"]:
            cell = FAMILY_OF[const][x["top"]]
            comb.update(CELLS[cell])
            cells.append(cell)
    adv = list(cells)
    if len(cells) >= 2:
        adv.append("COMB")
        return comb, adv
    return {}, adv


# ------------------------------------------------------------------------------------------------ floor
def floor(L, rd):
    import numpy as np
    res, ok = {}, {}
    st = RS.selftest()
    res["F0"], ok["F0"] = st, st["pass"]
    f1 = {k: recs(L, k, "INERT", (0,))[0]["digest"] == recs(L, k, "REL", (0,))[0]["digest"] for k in RO}
    res["F1"], ok["F1"] = f1, all(f1.values())
    # Addendum 1: F2 against the current base's committed records (row 188 KS edge, KS32); W26E beside
    import row267_session_carry as R267C
    kk = lambda ro, sp, s: json.loads((KSEDGE / ro / "edit" / sp / f"seed{s}.json").read_text())  # noqa: E731
    js = lambda r: json.dumps({"acc": r["stats"].get("acc"), "gap": r["stats"].get("gap")}, sort_keys=True)  # noqa: E731
    f2 = {}
    for kind, ro, sp in (("KA", "ka-n400", "KS32"), ("TGT", "targets-n1500", "TKS32")):
        for r in recs(L, kind, "REL"):
            try:
                k = kk(ro, sp, r["seed"])
                f2[f"{kind} {r['seed']}"] = r["digest"] == k["digest"] and k["spec"]["set"] == REL
            except FileNotFoundError:
                f2[f"{kind} {r['seed']}"] = False
    sa_new = recs(L, "SA1", "REL")
    try:
        sa_ref = [kk("carry-SA1-cells", "KS32", r["seed"]) for r in sa_new]
        g_new = [x["g"] for x in R267C.per_seed(sa_new, "SA1rel")]
        g_ref = [x["g"] for x in R267C.per_seed(sa_ref, "SA1rel")]
        for r, a, b, k in zip(sa_new, g_new, g_ref, sa_ref):
            f2[f"SA1 {r['seed']}"] = a == b and k["spec"]["set"] == REL
    except FileNotFoundError:
        f2["SA1"] = False
    res["F2"], ok["F2"] = f2, all(f2.values())
    bw = {}
    for r in recs(L, "W26E", "REL"):
        try:
            k = json.loads((KEEP408 / "g26e-world" / "edit" / "TREL" / f"seed{r['seed']}.json").read_text())
            bw[r["seed"]] = js(r) == js(k)
        except FileNotFoundError:
            bw[r["seed"]] = None
    res["F2_beside_W26E_equal_first_read"] = bw
    bad = []
    for c in FULL_CELLS:
        for r in rd["X"][c]["we"]:
            t = r["stats"]["took"]
            if t["GAMMA_R"] != cell_spec_value(c, "GAMMA_R") or t["PK0"] != cell_spec_value(c, "PK0") \
                    or any(t[k] != v for k, v in REL.items()):
                bad.append(f"W26E {c} seed {r['seed']}")
        for r in rd["X"][c]["wb"]:
            t = r["stats"]["took"]
            if abs(t["SKIP_PAV"] - cell_spec_value(c, "SKIP_PAV")) > 1e-12 or abs(t["G_UNANCHORED"] - 1 / 8) > 1e-12 \
                    or any(t[k] != v for k, v in REL.items()):
                bad.append(f"W26B {c} seed {r['seed']}")
    for c in GU_CELLS:
        for r in recs(L, "W26B", c):
            if abs(r["stats"]["took"]["G_UNANCHORED"] - CELLS[c]["G_UNANCHORED"]) > 1e-12:
                bad.append(f"W26B {c} seed {r['seed']}")
    res["F3"], ok["F3"] = {"bad": bad}, not bad
    f4 = {}
    devs = [(c, r["stats"]["acc"]["ka_max_dev"], r["stats"]["acc"]["ka_n"]) for c in FULL_CELLS for r in rd["X"][c]["we"]]
    f4["a_composite_identity"] = {"max_dev": max(d for _, d, _ in devs), "min_n": min(n for _, _, n in devs)}
    hrel = _ms(rd["V"]["REL"]["HALFORD"])[0]
    f4["a_rel_prod_between_0_and_gamma"] = {"prod": hrel, "pass": 0 < hrel < CURRENT["GAMMA_R"]}
    f4["a_pass"] = f4["a_composite_identity"]["max_dev"] <= 1e-6 and f4["a_composite_identity"]["min_n"] > 0 \
        and f4["a_rel_prod_between_0_and_gamma"]["pass"]
    pk = [(r["stats"]["gap"]["pk_at_next_is_pk0"], r["stats"]["gap"]["n_uncensored"]) for c in FULL_CELLS
          for r in rd["X"][c]["we"]]
    f4["b_pass"] = all(a for a, _ in pk) and min(n for _, n in pk) > 0
    wb = rd["X"]["REL"]["wb"]
    pl = {k: float(np.mean([r["stats"]["b4"]["plants"][k] for r in wb])) for k in ("+0.30", "-0.30", "+0.27", "+0.00")}
    der = float(np.mean([r["stats"]["b4"]["r_deranged"] for r in wb]))
    f4["c_plants"], f4["c_deranged"] = pl, der
    f4["c_pass"] = all(abs(m - float(k)) <= 0.03 for k, m in pl.items()) and abs(der) <= 0.02
    wc = rd["wc"]
    f4["d_world_constants"] = wc
    d_ok = (wc["SPAN0"], wc["SPAN_CASE"], wc["SPAN_CMP"]) == (0.3, 0.05, 0.25) and all(
        abs(wc[k] - CURRENT[k]) < 1e-12 for k in CURRENT)
    dspan = wc["SPAN_CMP"] * (1 - (wc["SPAN0"] + wc["SPAN_CASE"] * (1 - wc["SPAN0"])))
    d_ok = d_ok and abs(dspan - 0.16625) < 1e-12
    for const, t in (("Q_RUN", "QRUN"), ("NOTICE_K", "NOTICE")):
        xs = sorted((cell_spec_value(c, const), rd["V"][c][t][0]) for c in FAMILY_OF[const].values())
        d_ok = d_ok and all(b[1] > a[1] for a, b in zip(xs, xs[1:]))
    f4["d_pass"] = bool(d_ok)
    res["F4"], ok["F4"] = f4, f4["a_pass"] and f4["b_pass"] and f4["c_pass"] and f4["d_pass"]
    f5 = {}
    T = rd["T"]
    for const in SCORED:
        fams = FAMILY_OF[const]
        vals = {c: {t: rd["V"][c][t] for t in T} for c in fams.values()}
        vals.update(RS.plant_family(vals, T, "REL"))
        r = RS.score({**{f: [c] for f, c in fams.items()}, "PLANT": ["PLANT"]}, vals, T, n_boot=500, seed=BOOT_SEED)
        f5[const] = {"top": r["top"], "posterior": r["families"]["PLANT"]["posterior"],
                     "p_top": r["families"]["PLANT"]["p_top"]}
        f5[const]["pass"] = r["top"] == "PLANT" and f5[const]["posterior"] >= 0.5 and f5[const]["p_top"] >= 0.8
    res["F5"], ok["F5"] = f5, all(x["pass"] for x in f5.values())
    Vr = rd["V"]["REL"]
    rs = {t: 3 * _ms(Vr[t])[1] for t in ("B1", "B6_novice", "SA1", "HALFORD", "SCHW")}
    rs["P13_se"] = _ms(Vr["P13"])[1]
    res["F6"] = rs
    ok["F6"] = all(rs[t] <= 0.15 for t in ("B1", "B6_novice", "SA1")) and rs["HALFORD"] <= 0.05 and rs["SCHW"] <= 0.03 \
        and rs["P13_se"] <= 0.03
    res["ok"] = ok
    res["verdict"] = "ROW 408: FLOOR PASS" if all(ok.values()) else \
        "ROW 408: FLOOR FAIL: NOT READ (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    return res


def advice_floor(L, adv_cells, comb):
    import numpy as np
    k26 = lambda ro, s: json.loads((KEEP408 / ro / "edit" / "REL" / f"seed{s}.json").read_text())  # noqa: E731
    rel19, rel10 = recs(L, "E19", "REL"), recs(L, "E10", "REL")
    old19, old10 = recs(L, "E19", "OLDREL"), recs(L, "E10", "OLDREL")  # Addendum 1: OLDREL against the first read
    af1 = {}
    for r in old19 + old10:
        if r["stats"]["gamma_took"] != [CURRENT["GAMMA_R"]] or any(
                t[k] != v for t in r["stats"]["rel_took"] for k, v in OLDREL["set"].items() if k in REL):
            af1[f"OLDREL took {r['seed']}"] = False
    for ro, rs_, comps in (("g26e-e19", old19, ADV), ("g26e-e10", old10, ["E10"])):
        for r in rs_:
            try:
                k = k26(ro, r["seed"])
                af1[f"{ro} {r['seed']}"] = r["digest"] == k["digest"] and all(
                    r["stats"]["comp"][c] == k["stats"]["comp"][c] for c in comps)
            except FileNotFoundError:
                af1[f"{ro} {r['seed']}"] = False
    ok = {"AF1": all(af1.values())}
    rel = rel19
    fl2 = {}
    for c in ADV:
        b = R108.summarise(R26C._comp(rel, c, "g"), R26C._comp(rel, c, "d"))["primary"]
        if b["settled"] and R403B._cls(b["label"]) in R403B.OPPOSITE:
            p = R108.summarise([-x for x in R26C._comp(rel, c, "g")], [-x for x in R26C._comp(rel, c, "d")])["primary"]["label"]
            ln = R403B.change_line(c, b["label"], p, head="ROW 408:")
            fl2[f"{c} flip"] = {"label": p, "pass": R403B._cls(p) == R403B.OPPOSITE[R403B._cls(b["label"])]
                                and ln.endswith("[RECOMMENDATION CHANGES]")}
        if c in ("E6", "E9") and b["label"] == "SETTLED FOR ADVICE: NO MATERIAL DIFFERENCE":
            for sgn, want in ((+1, "SETTLED FOR ADVICE: ARM AHEAD"), (-1, "SETTLED FOR ADVICE: REFERENCE AHEAD")):
                lb = R108.summarise([x + sgn * 0.10 for x in R26C._comp(rel, c, "g")], R26C._comp(rel, c, "d"))["primary"]["label"]
                fl2[f"{c} {sgn * 0.10:+.2f}"] = {"label": lb, "pass": lb == want}
    plant = copy.deepcopy(rel)
    for r in plant:
        r["stats"]["comp"]["E6"]["g"] += 0.10
    pl = R26C.adv_level("PLANT", "PLANT", plant, rel, ADV)
    sm = R26C.adv_level("SAME", "SAME", rel, rel, ADV)
    e6_nmd = R108.summarise(R26C._comp(rel, "E6", "g"), R26C._comp(rel, "E6", "d"))["primary"]["label"].endswith(
        "NO MATERIAL DIFFERENCE")
    fl2["verdict machinery"] = {"plant_changes": [c for c, v in pl["comparisons"].items() if v["advice_change"]],
                                "pass": ((not e6_nmd) or pl["comparisons"]["E6"]["advice_change"])
                                and not any(v["advice_change"] or v["shift"] != 0 for v in sm["comparisons"].values())}
    ok["AF2"] = all(v["pass"] for v in fl2.values())
    bad = []
    for cell in ["REL"] + list(adv_cells):
        g = cell_spec_value(cell, "GAMMA_R", comb)
        for kind in ("E19", "E10"):
            for r in recs(L, kind, cell):
                if r["stats"]["base_kind"] != "rel" or r["stats"]["gamma_took"] != [g] or any(
                        t[k] != v for t in r["stats"]["rel_took"] for k, v in REL.items()):
                    bad.append(f"{kind} {cell} seed {r['seed']}")
    ok["AF3"] = not bad
    verdict = "ROW 408 ADVICE FLOOR PASS" if all(ok.values()) else \
        "ROW 408 ADVICE FLOOR FAIL: ADVICE WITHHELD (" + ", ".join(k for k, v in ok.items() if not v) + ")"
    beside = R26C.adv_level("OLDREL", "AGAINST ", rel19, old19, ADV)  # Addendum 1, deciding nothing
    fx = lambda s: s.replace("ROW 26c: GAMMA_R ", "ROW 408 RE-READ: ").replace("ROW 26c GAMMA_R ", "ROW 408 RE-READ: ").replace(  # noqa: E731
        "(against REL)", "(against OLDREL, the first read's base)")
    s_new = R108.summarise(R26C._comp(rel10, "E10", "g"), R26C._comp(rel10, "E10", "d"))
    s_old = R108.summarise(R26C._comp(old10, "E10", "g"), R26C._comp(old10, "E10", "d"))
    base_move = {"verdict": fx(beside["verdict"]), "lines": [fx(x) for x in beside["lines"]],
                 "comparisons": beside["comparisons"],
                 "E10": {"REL": {"g": s_new["g"], "label": s_new["primary"]["label"]},
                         "OLDREL": {"g": s_old["g"], "label": s_old["primary"]["label"]}}}
    return {"AF1": af1, "AF2": fl2, "AF3_bad": bad, "ok": ok, "verdict": verdict,
            "n_af1": len(af1), "af1_all": bool(np.all(list(af1.values()))), "beside_D0011_vs_first_read": base_move}


# ------------------------------------------------------------------------------------------------ the read
def _table(r, r_un, const, adm, T):
    rows = {}
    for f, c in FAMILY_OF[const].items():
        q = r_un["families"][f]
        e = {"cell": c, "admissible": adm[c]["admissible"], "reasons": adm[c]["reasons"],
             "posterior_unconstrained": q["posterior"], "z": q["best_cell_z"], "misses": q["best_cell_misses"]}
        if r is not None and f in r["families"]:
            a = r["families"][f]
            e.update({"posterior": a["posterior"], "boot_2.5": a["boot_2.5"], "boot_97.5": a["boot_97.5"],
                      "p_top": a["p_top"]})
        rows[f] = e
    return rows


def reading_level(V, const, T, adm):
    fams = FAMILY_OF[const]
    cur = [c for c in fams.values() if c == "REL"]
    src = [c for c in fams.values() if c != "REL" and adm[c]["admissible"]]
    if not src:
        return {"line": f"ROW 408 READING-LEVEL {const} (beside): NO ADMISSIBLE SOURCE VALUE"}
    vals = {c: {t: V[c][t] for t in T} for c in fams.values()}
    r = RS.score({"CURRENT": cur, "SOURCE": src}, vals, T, n_boot=500, seed=BOOT_SEED)
    pc, ps = r["families"]["CURRENT"]["posterior"], r["families"]["SOURCE"]["posterior"]
    return {"current": pc, "source": ps, "source_cells": src,
            "line": f"ROW 408 READING-LEVEL {const} (beside): CURRENT {_p(pc)}, SOURCE RANGE {_p(ps)}"}


def sensitivities(V, const, adm):
    out = {}
    own = OWN[const]
    base = targets()
    for name, T in (("S1_no_widening", targets(widen=False)),
                    ("S2_without_own", {t: v for t, v in base.items() if t != own}),
                    ("S3_own_only", {own: base[own]}),
                    ("S4_halford_observed", targets(halford_scale="raw"))):
        Vx = V if name != "S4_halford_observed" else {
            c: {**V[c], "HALFORD": V["_raw"][c]} for c in FAMILY_OF[const].values()}
        r, _ = score_const(Vx, const, T, adm, n_boot=500)
        out[name] = None if r is None else {"top": r["top"], "p": r["families"][r["top"]]["posterior"]}
    Vx = {c: {**V[c], "SCHW": V["_pals"][c]} for c in FAMILY_OF[const].values()}
    r, _ = score_const(Vx, const, base, adm, n_boot=500)
    out["S5_schw_pals"] = None if r is None else {"top": r["top"], "p": r["families"][r["top"]]["posterior"]}
    return out


def combination(L, rd, comb):
    wc, T = rd["wc"], rd["T"]
    Vc, Xc = values_of(L, "COMB", wc, comb)
    V = dict(rd["V"], COMB=Vc)
    X = dict(rd["X"], COMB=Xc)
    adm, _ = admissibility(V, X, ["REL", "COMB"])
    zc = zrow(Vc, T)
    miss_c = [t for t in T if abs(zc[t]["z"]) > 2]
    per, changes, set_changes = {}, [], []
    for const in SCORED:
        x = rd["res"][const]
        if not x["proposes"]:
            continue
        cell = FAMILY_OF[const][x["top"]]
        mine = [t for t, m in x["moves"].items() if m["moves"]]
        za = zrow(rd["V"][cell], T)
        ma = [t for t in mine if abs(za[t]["z"]) > 2]
        mc = [t for t in mine if abs(zc[t]["z"]) > 2]
        per[const] = {"value": x["top"], "targets_moved": mine, "misses_alone": ma, "misses_comb": mc}
        if bool(ma) != bool(mc):
            changes.append(f"{const} ({'ADEQUATE' if not ma else 'INADEQUATE'} -> {'ADEQUATE' if not mc else 'INADEQUATE'})")
        elif set(ma) != set(mc):
            set_changes.append(f"{const}: {sorted(ma)} -> {sorted(mc)}")
    keys = ", ".join(f"{k} {v:g}" for k, v in comb.items())
    l1 = (f"ROW 408 COMBINATION ({keys}): " + ("ADEQUATE" if not miss_c else "INADEQUATE AT " + ", ".join(
        f"{t} ({zc[t]['z']:+.2f})" for t in miss_c)) + "; " + ("ADMISSIBLE" if adm["COMB"]["admissible"] else
                                                              "INADMISSIBLE: " + "; ".join(adm["COMB"]["reasons"])))
    l2 = ("ROW 408 COMBINATION CHANGES NO SINGLE WINNER'S ADEQUACY" if not changes else
          "ROW 408 COMBINATION CHANGES ADEQUACY AT " + ", ".join(changes))
    return {"z": zc, "misses": miss_c, "admissibility": adm["COMB"], "per_leader": per, "miss_set_changes": set_changes,
            "lines": [l1, l2], "values_mean": {t: _ms(Vc[t])[0] for t in T}}


def advice(L, adv_cells, comb):
    rel = recs(L, "E19", "REL")
    rel10 = recs(L, "E10", "REL")
    out, chg = {}, []

    def lab_of(cell):
        if cell == "COMB":
            return "COMB (" + ", ".join(f"{k} {v:g}" for k, v in comb.items()) + ")"
        (k, v), = CELLS[cell].items()
        return f"{k} {v:g}"
    for cell in adv_cells:
        lv = lab_of(cell)
        a = R26C.adv_level(cell, lv, recs(L, "E19", cell), rel, ADV)
        fix = lambda s: s.replace("ROW 26c: GAMMA_R ", "ROW 408: ").replace("ROW 26c GAMMA_R ", "ROW 408 ")  # noqa: E731
        a["lines"] = [fix(x) for x in a["lines"]]
        a["verdict"] = fix(a["verdict"])
        for c, v in a["comparisons"].items():
            v["line"] = fix(v["line"])
            if v["advice_change"]:
                chg.append((c, lv))
        e10 = recs(L, "E10", cell)
        s = R108.summarise(R26C._comp(e10, "E10", "g"), R26C._comp(e10, "E10", "d"))
        import numpy as np
        D = np.array(R26C._comp(e10, "E10", "g")) - np.array(R26C._comp(rel10, "E10", "g"))
        a["E10_line"] = (f"ROW 408 {lv} E10 (HELD OUT OF THE ADVICE): {s['primary']['label']} "
                         f"(g {s['g']:+.3f}, shift {float(D.mean()):+.3f})")
        out[cell] = a
    by = {}
    for c, lv in chg:
        by.setdefault(c, []).append(lv)
    line = ("ROW 408 ADVICE: NO ADVICE LABEL CHANGES" if not by else
            "ROW 408 ADVICE: " + "; ".join(f"{c} CHANGES AT {', '.join(v)}" for c, v in by.items()))
    base = {c: R108.summarise(R26C._comp(rel, c, "g"), R26C._comp(rel, c, "d")) for c in ADV}
    s10 = R108.summarise(R26C._comp(rel10, "E10", "g"), R26C._comp(rel10, "E10", "d"))
    return {"specs": out, "line": line, "REL": {c: {"g": b["g"], "label": b["primary"]["label"]} for c, b in base.items()},
            "REL_E10": {"g": s10["g"], "label": s10["primary"]["label"]}}


GU_LINE = ("ROW 408 G_UNANCHORED: NOT SCOREABLE (THE PRIOR-KNOWLEDGE MAPPING IS UNDECIDED,: ABSOLUTE OR RELATIVE TO "
           "THE LEARNER'S LIMIT, AND THE GAIN'S MAXIMUM; ROW 26b SHOWED THE CHOICE REVERSES THE ANSWER); CURRENT 1/8 STAYS")
CAVEAT = ("development evidence on spent seeds; every own target rests on a mapping stated in the docstring and on adult "
          "or older samples except Johansson (grades 3-8) and Schwinger (39% school samples); the widenings W are "
          "judgement; QRUN and NOTICE are identities of the installed value under their mappings; the known answers are "
          "scored on the battery's designs; one constant at a time, the combination once, no other interaction read; a "
          "proposal is not an adoption: a default changes only by David's decision")


def report():
    L = lab()
    rd = read_singles(L)
    V = rd["V"]
    for c in FULL_CELLS:
        V.setdefault("_raw", {})[c] = rd["X"][c]["HALFORD_raw"]
        V.setdefault("_pals", {})[c] = rd["X"][c]["SCHW_pals"]
    fl = floor(L, rd)
    print(fl["verdict"], json.dumps(fl["ok"]), flush=True)
    out = {"design": "diag/row408_constant_rivals.py docstring (pre-registration; Addendum 1, the re-read on "
                     "the base, committed alone before any re-read run)",
           "label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS; a proposal, nothing adopted, no default changed",
           "commit": L.meta["commit"], "base": {"set": REL, "harness": HARNESS}, "seeds": list(SEEDS),
           "target_seeds": list(TSEEDS), "r30_seeds": list(RSEEDS), "advice_seeds": SEEDS31, "values": VALUES,
           "cells": CELLS, "targets": {t: {"mu": v.mu, "sigma": v.sigma, "basis": v.basis} for t, v in rd["T"].items()},
           "halford": HAL, "gick_holyoak": {"lo": GH["lo"], "hi": GH["hi"]}, "widenings": W, "floor": fl,
           "caveat": CAVEAT}
    if fl["verdict"] != "ROW 408: FLOOR PASS":
        _write(out)
        return out
    out["rel_admissibility_conditions_failed_by_REL"] = rd["rel_fail"]
    out["admissibility"] = rd["adm"]
    out["cell_means"] = {c: {t: _ms(V[c][t])[0] for t in TARGET_ORDER} for c in FULL_CELLS}
    out["cell_z_REL"] = zrow(V["REL"], rd["T"])
    per = {}
    for const in SCORED:
        x = rd["res"][const]
        per[const] = {"line": x["line"], "top": x["top"], "current": x["current"], "proposes": x["proposes"],
                      "table": _table(x["score"], x["score_unconstrained"], const, rd["adm"], rd["T"]),
                      "moves": x["moves"], "drivers": (x["score"] or {}).get("drivers_top_vs_runner_up"),
                      "leave_one_out": (x["score"] or {}).get("leave_one_out"),
                      "clear": (x["score"] or {}).get("clear"), "adequate": (x["score"] or {}).get("adequate"),
                      "reading_level": reading_level(V, const, rd["T"], rd["adm"]),
                      "sensitivity": sensitivities(V, const, rd["adm"])}
        print(x["line"], flush=True)
        print(per[const]["reading_level"]["line"], flush=True)
    out["constants"] = per
    gu = {n: gu_values(L, n if n != "REL" else "REL") for n in GU_VALUES}
    out["G_UNANCHORED"] = {"line": GU_LINE, "beside_r": gu,
                           "simonsmeier": {"r": -0.059, "ci95": [-0.150, 0.034]}}
    print(GU_LINE, flush=True)
    comb, adv = plan_stage2(rd)
    out["stage2_plan"] = {"COMB": comb, "advice_specs": adv}
    if not comb and not adv:
        out["combination"] = {"lines": ["ROW 408 COMBINATION: NONE (NO CONSTANT PROPOSES A CHANGE)"]}
    elif not comb:
        out["combination"] = {"lines": [f"ROW 408 COMBINATION: ONE LEADER ({adv[0]}); THE COMBINATION IS ITS CELL"]}
    else:
        out["combination"] = combination(L, rd, comb)
    for x in out["combination"]["lines"]:
        print(x, flush=True)
    af = advice_floor(L, adv, comb)
    out["advice_floor"] = af
    print(af["verdict"], flush=True)
    print(af["beside_D0011_vs_first_read"]["verdict"], flush=True)
    if all(af["ok"].values()):
        out["advice"] = advice(L, adv, comb)
        for cell, a in out["advice"]["specs"].items():
            print(a["verdict"], flush=True)
            print(a["E10_line"], flush=True)
        print(out["advice"]["line"], flush=True)
    _write(out)
    return out


def _f(x, nd=3):
    return "n/a" if x is None else f"{x:+.{nd}f}"


def _write(out):
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    md = ["# Row 408 re-read on the base: constants by rival test (Addendum 1)", "", f"Commit {out['commit']}. {out['label']}.", "",
          f"Floor: {out['floor']['verdict']} {json.dumps(out['floor']['ok'])}", "",
          "F2 beside (W26E acc and gap equal to the first read's, per seed): "
          + json.dumps(out["floor"].get("F2_beside_W26E_equal_first_read")), ""]
    for const, x in out.get("constants", {}).items():
        md += [f"## {const}", "", x["line"], "", x["reading_level"]["line"], "",
               "| value | admissible | p | 2.5% | 97.5% | P(top) | p unconstrained | misses (abs z > 2) |", "|---|---|---|---|---|---|---|---|"]
        for f, e in x["table"].items():
            md.append(f"| {f} | {'yes' if e['admissible'] else 'no: ' + '; '.join(e['reasons'])} | "
                      f"{_p(e['posterior']) if 'posterior' in e else '-'} | {_p(e['boot_2.5']) if 'boot_2.5' in e else '-'} | "
                      f"{_p(e['boot_97.5']) if 'boot_97.5' in e else '-'} | {e.get('p_top', '-')} | "
                      f"{_p(e['posterior_unconstrained'])} | "
                      + ", ".join(f"{t} {e['z'][t]:+.2f}" for t in e["misses"]) + " |")
        md += ["", "Sensitivities: " + json.dumps(x["sensitivity"]), ""]
    if "G_UNANCHORED" in out:
        md += ["## G_UNANCHORED", "", out["G_UNANCHORED"]["line"], ""]
        for n, g in out["G_UNANCHORED"]["beside_r"].items():
            md.append(f"- {n}: r absolute/L-max {_f(g['r']['mean'])}, absolute/common max {_f(g['r_common_max']['mean'])}, "
                      f"relative {_f(g['r_share']['mean'])}")
        md.append("")
    if "combination" in out:
        md += ["## Combination", ""] + out["combination"]["lines"] + [""]
    if "advice_floor" in out:
        md += ["## Advice", "", out["advice_floor"]["verdict"], ""]
        bm = out["advice_floor"].get("beside_D0011_vs_first_read")
        if bm:
            md += ["Beside (Addendum 1, deciding nothing): " + bm["verdict"], "",
                   f"E10 beside: {bm['E10']['REL']['label']} (g {bm['E10']['REL']['g']:+.3f}); "
                   f"{bm['E10']['OLDREL']['label']} (g {bm['E10']['OLDREL']['g']:+.3f})", ""]
        if "advice" in out:
            for a in out["advice"]["specs"].values():
                md += [a["verdict"], a["E10_line"], ""]
            md += [out["advice"]["line"], ""]
    md += ["Caveat: " + out["caveat"], ""]
    (OUT / "report.md").write_text("\n".join(md))


# ------------------------------------------------------------------------------------------------ timing
def timing():
    import numpy as np
    L = lab()
    out = {}
    for kind, ro in RO.items():
        for sp in list(CELLS) + ["INERT", "COMB", "OLDREL"]:
            try:
                rs = L.load(ro, "edit", _sn(kind, sp), SEEDS_OF[kind])
            except Exception:  # noqa: BLE001
                rs = []
            if not rs:
                continue
            sec = [r["seconds"] for r in rs]
            mem = [r["stats"].get("maxrss_mb") for r in rs if isinstance(r.get("stats"), dict)
                   and r["stats"].get("maxrss_mb") is not None]
            out[f"{ro.name}/{sp}"] = {"n": len(rs), "mean_s": round(float(np.mean(sec)), 1), "max_s": round(max(sec), 1),
                                      "peak_mb": round(max(mem)) if mem else None}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "timing.json").write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(out, indent=1))


def smoke():
    """Seconds and peak memory of one job of each readout, REL seed 0, on a throwaway lab; prints nothing else."""
    assert os.environ.get("R408_SMOKE"), "smoke runs on its own scratch (R408_SMOKE=1)"
    setup()
    L = lab()
    jobs = [J(L, k, "REL", (0,))[0] for k in RO]
    import resource  # noqa: F401
    _run(L, jobs, None)
    res = {}
    for k in RO:
        r = recs(L, k, "REL", (0,))[0]
        res[k] = {"seconds": round(r["seconds"], 1), "maxrss_mb": (r["stats"].get("maxrss_mb")
                                                                    if isinstance(r.get("stats"), dict) else None)}
    print(json.dumps(res))


if __name__ == "__main__":
    {"setup": setup, "go": lambda: go(sys.argv[2] if len(sys.argv) > 2 else 24), "report": report, "timing": timing,
     "smoke": smoke}[sys.argv[1]]()
