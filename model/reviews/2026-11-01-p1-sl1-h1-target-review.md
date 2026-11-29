# Blind target and harness review: P1, SL1, H1 (2026-11-01)

Blind (no v8e* material). Read: PREREGISTRATION l.15/105/410 + non-v8e corrections, `patterns.py`, `world.attempt`,
`targets.py`, graph-state + filter-recheck READMEs, J2 §1.5, Wood & Wood 1999 (full text). No model run.

## P1 (P1_share, P1_gain)
1. **Source.** graph-state + filter-recheck, three open K–12 maths corpora (XES3G5M, ASSISTments 2012-13, Eedi 2020;
   no HE/TVET/workforce). Cold attempt = first attempt at a skill never attempted (not the learner's first). Gain = log
   loss of C0 (a per-item baseline, ≈ the item's average; CLIM beats it slightly) minus the variant's, TEST learners.
   Full = C2 (Gaussian state, covariance WWᵀ + D, rank 2–12, Laplace filter); general = C2g (one factor). C2g/C2 and the C2 gain per corpus (figures of the learner-state analysis, not quoted here). ASSISTments first-action coding; no rapid-guess/gaming filter.
2. **Harness.** Maths, first attempt at component q ≥ 2; evidence = earlier components before q's start; baseline =
   out-of-fold item difficulty; general = pooled smoothed logit; full = one smoothed logit per earlier component (≤ 7
   predictors), logistic, 2-fold CV by learner. All behaviours count: gamed/harvested/protest attempts as wrong, rapid
   guesses at chance, hinted or friend-answered attempts by their outcome.
3. **Mismatches.**
   - *Full model not nested (major).* C2 contains the general factor, so C2g/C2 ≤ ~1 up to noise (CI edge 1.01). The
     harness's full model is no superset: noisy per-component logits estimate the general level worse than the pooled
     logit, so share > 1.05 can read estimator inefficiency, not an absence of specific coupling.
   - *Minor.* Baseline ≈ CLIM, not C0 (the source gains over CLIM are a little smaller; share barely moves). Grain: ≤ 7 earlier
     components vs 262–865 skills (disclose). ASSISTments scores a hint-first answer wrong; the harness by outcome.
4. **Band.** Share .85–1.05 contains the source shares and their CIs; gain .02–.10 contains the source gains, over C0 and over CLIM.
5. **Verdict: STANDS (band); CORRECT the harness:** make the full model nest the general one (general + per-component
   deviations, ridge; or a one-plus-specific factor fit), as C2 nests C2g; optionally score hinted attempts as wrong.

## SL1 (SL1_err)
1. **Source.** None measured. The registration says "band by judgement around the convention; no empirical estimate".
   The convention is a BKT parameter bound (Corbett & Anderson 1995, slip < .10, a LISP tutor for university students;
   later bounds up to .5) and the slip values (.05–.15) the programme's own identifiability simulators chose. A bound
   is not a rate. BKT's slip is P(wrong | latent known) on first actions: careless errors are its core, a hint-first
   scores wrong. Settings: HE (C&A) and school maths tutors; none for TVET/workforce.
2. **Harness.** Practice, **day ≥ 300** (registered "year 2" starts at day 180; undisclosed), all domains, behav == 0
   and help == 0, non-trap short items, share of limit ≥ .75. Rapid and low-effort guesses (behav 0) stay in as errors.
3. **Mismatches.** (a) It drops careless errors (behav 2), the core of a slip, and hinted attempts (wrong in BKT);
   (b) the threshold .75 is κ's midpoint (κ = .5 there), so the rate mixes the known state with q and is not
   P(wrong | known); (c) the day window differs from the registration. Errors (a) and (b) push in opposite directions.
4. **Band.** It does not follow from a measurement. It sits around SLIP = .05, which v7d wrote into the response, so a
   pass mostly checks that constant (compare R1's share and S2: built in).
5. **Verdict: IN DOUBT** (no sourced target; report as a check). Align the window with the registration. A live target
   needs an empirical P(error | mastered), e.g. tutor errors after a mastery criterion, scored as BKT scores them.

## H1 (H1_bottom, H1_top)
1. **Source.** Wood & Wood 1999: 42 pupils aged 14–15 in two UK secondary schools (K–12 only), two sessions on the
   QUADRATIC algebra tutor. Groups: **median split** of an algebra pre-test (High n = 22, Low n = 20). Statistic: the
   probability that an error is **followed by** a help request (the next logged operation), .27 vs .11 (P < .02),
   beside self-correction .59 vs .33. Eleven High learners with no errors, or who self-corrected nearly all, were
   excluded. No rapid-response or gaming filter. Help could be asked any time; Low asked more in total (errors 16 vs
   8), so total help per error is *not* what .11/.27 measure.
2. **Harness.** Year-2 maths: Σ help requests on behav-0 attempts ÷ Σ wrong attempts of every kind, pooled over the
   **extreme thirds** of prior. Help in the model is asked before answering (judged success < .6), not after an error.
   The denominator includes gamed, harvested and protest attempts (forced wrong) and rapid guesses. Gaming's help
   (bottom-out clicks) is left out of the numerator, though the source would count any help request.
3. **Mismatches (major).** All requests ÷ all errors is not P(help next | error): it can exceed 1 and mixes help with
   error frequency (the source's own totals diverge). Thirds widen the median-split contrast. Non-effortful errors are
   counted asymmetrically and concentrate in the bottom third (RG1, G2). Source learner-level with exclusions, not pooled.
4. **Band.** .05–.20 / .18–.40 around .11 / .27: reasonable for n = 20 vs ~11, but for the source's statistic only.
5. **Verdict: CORRECT the harness; bands STAND** (Wood & Wood §2.2, §3.6): per learner, P(next attempt on the same
   component asks for help | error), median split of prior, mean over learners with errors; count any help (gaming
   included) and all errors as the source did, or drop non-effortful attempts from both terms and disclose it.
