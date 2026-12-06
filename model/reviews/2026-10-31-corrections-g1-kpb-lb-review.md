# Review: G1, KP-b and LB corrections (PREREGISTRATION drafts of 2026-10-31)

Independent review under the correction rule (PROCESS.md, "Corrections to targets"). Read: both drafts,
`reviews/structural/G1_reporting.md`, `out/DESIGN-CHECKS.md`, `design_checks.py`, `patterns.py` (`g1_reported`,
`v5b_patterns`, `kp_before`, `kp_end`, `lb_year`, `main`), I2 1.4, K1 3.2, H2 2.3, the stored wt500 base JSONs, and
two primary texts: the Bao & Redish preprint (arXiv physics/0207069) and Conway, Cohen & Stanhope 1991 (full scan).

## G1: goals as self-reported
1. **The mismatch is real.** I2 1.4: "self-reported achievement goals and nonself-report performance" (read FULL).
   The structural check found pooled observed r with no unreliability correction and no lag coding. The harness
   uses true, error-free goals on the post-test day. I2 1.4 records neither fact; add both (fix-on-touch).
2. **PALS revised reliabilities .85 / .89 / .74: justified.** The learners are school-age maths learners, and PALS is
   their instrument. Disclose that the source pool was mostly AGQ (about .8–.9, unverified), so PAv .74 is the
   lowest candidate, chosen with the shrinkage known. G1 fails either way, so the choice decides nothing.
3. **Start of year 2: justified.** "Early in the term, performance at its end" is day 180 to day 360, within one
   school year; the source codes no lag, and the model's goals are near-static (.316 → .306).
4. **Separate stream (fixed 6161): fine** (learner i differs per seed; `6161 + seed` cleaner, not required).
5. **Achievement uncorrected: justified.** The test (.955) beats grades, so this errs against the model; sensitivity only.
6. **Code: `g1_reported` is correct.** Noise SD·√((1−ρ)/ρ) gives reliability ρ; goals are captured after the day-180
   summer decay; keys are right. On applying: add the G1R bands to `targets.py`, switch the G1 verdict
   (patterns.py:1502) from `G1_*` to `G1R_*`, and keep `G1_*` reported.
7. **Disclosure error (must fix).** ".32 → about .26" includes the ρ_ach .80 factor the draft does not apply. The
   stored G1R_map is .293 / .291 (seeds 3, 4) and G1R_pav −.336 / −.355. Also disclose that G1R_pap falls to about
   .00 (.004 / .003), below its .02 floor: the restatement can cost a pass, which is evidence against tuning.
[sealed] **Optional.** Restate G4_map (same self-reported mastery goal) with G1, or say why it is deferred.

## KP-b: timing of the post statistics
1. **The mismatch is real, but the draft over-states the source.** K1 3.2 says only "FCI pre/post from 14
   introductory mechanics classes"; the preprint says "pre-post testing of 14 introductory mechanics classes
   (Physics 161)". Neither gives the course length, when force–motion was taught, or when the post test was given,
   so "taught in its first weeks… the lag is weeks" must be labelled an inference. What is secure: the post test
   closes the course that taught the concept, in the same term. Day 360 (135–315 days on, across a summer for
   q = 1, 3) cannot be that.
2. **Recommended analogue: the end of the teaching term, registered as that rule, not as a day count.** Model years
   are 180 school days (semesters of 90). Each misconception component (q = 1, 3, 5) is taught at its semester's
   midpoint, so the semester ends at its block end (days 90, 180, 270). That gives a lesson-to-test lag of 45 school
   days (about 9 weeks), with 30% review continuing, much as later mechanics topics keep using forces.
   "Block end + several weeks" reads it in the next term (for q = 3 across the summer); day 360 is retention.
3. **Tuning risk: real, moderate.** Block end is the best of the three timings seen for strong and weak_e, and every
   week added costs expert weight, so the lag is the knob. Controls: register the term rule with the 90-day
   argument (independent of the numbers); compute no further lags; disclose seed 0 was seen; decide on seeds 1–4.
4. **Code: correct.** `block_end` fires after days 89 / 179 / 269, before the next lesson and the summer decay; `pool` matches `kp_end`.

## LB: recognition vs recall
1. **Interval: the mismatch is real; the means are wrong in detail.** Conway Table 1 has 12 cohorts at RIs 3, 15, 27,
   39, 41, 53, 65, 77, 89, 101, 113, 125 months (n = 33, 37, 35, 25, 42, 48, 28, 27, 27, 23, 18, 30). The 71% / 32.3%
   are means over subjects, so `SOURCE_MONTHS` (3, 12, …, 120, equal weight) should be these RIs, weighted by n.
2. **Option count, found: the recognition test was OLD/NEW (yes/no), not four-option.** It had 16 target and 16
   foil concepts, and subjects were told about half were old. 71% is the **hit rate on old items**, Figure 1 plots
   chance at 50%, and the primary analysis was d′ (concepts 1.20 on average, 2.20 → 0.85 over RIs). Cued recall used
   an initial-letter cue, chance 0 from controls, and different items from recognition.
   The source's 2.22 sits on a 50% floor, the model's MC on 25%: raw ratios are not comparable. Corrected: hits
   only (.71 − .5)/.5 = .42 → about 1.30; d′ 1.20 (equal variance) H − FA ≈ .45 → about 1.40. Model: 1.28.
3. **Tuning risk: high.** A source-correct restatement brings LB to or near passing, with the model's value
   already known. The fact is the source's, so correct it, but not here: LB_ratio goes to "target in doubt" now
   (as KP-a's did); a separate draft restates both sides guess-corrected, band = the registered ratio to source
   (≥ 2 vs 2.22, 0.9×) on a source value fixed by a stated argument (I suggest d′, Conway's primary measure);
   own review; decided on seeds 1–4.
4. **H2 2.3 must record** the OLD/NEW format, hit rate, 50% chance, d′, cued-recall cue, RIs with n, different items.

## Verdicts
- **G1 → G1R_*: ACCEPT WITH CHANGES.** Correct the disclosure (G1R_map about .29, not .26); disclose the G1R_pap
  floor breach and that PAv .74 is the lowest candidate; add the G1R bands and switch the verdict; update I2 1.4.
- **KP-b at block end: ACCEPT WITH CHANGES.** Register "end of the teaching term" (= block end), not a lag of
  several weeks; label the course-timing claim an inference; compute no further lags; decide on seeds 1–4.
- **LB as mean over 3–125 months: ACCEPT WITH CHANGES.** Use Conway's 12 RIs, weighted by n.
- **LB guess correction: REQUIRED, as a separate reviewed draft.** Recognition was yes/no (chance 50%), so LB_ratio
  goes to "target in doubt" until then. Update H2 2.3.
- **G4, no correction: agreed.**

## Follow-up: "LB restated by test format" (PREREGISTRATION draft, in an earlier commit)
1. **Does Conway report a false-alarm rate? No.** Recognition is reported as hits and d′ only.
   - Hits: "overall mean percentage of correctly recognized concepts was 71%… the mean percentage of correctly
     recognized old items never fell below 63%". Figure 1 plots hits per RI against chance.
   - d′: "the raw data were converted to d-primes… The mean values of d-prime were 1.20 versus 1.09"
     (concepts vs names), "ranged from 2.20, for the shortest RIs, to 0.85, for the longest".
   - The only other mention: "false positives did not dominate their responding". No FA figure, overall or per RI.
2. **Is the rule sound? Yes.** `response.observed` is exactly a high-threshold know-or-guess rule on four options:
   P = .25 + .75·(q + rec), where `rec` recognises the target and no state rejects a lure. So (p − .25)/.75 is
   the model's own "share known". The matching old/new rule is single high threshold on old items, (H − FA)/(1 − FA).
   - H − FA (double threshold: foils can be known new) and d′ (equal-variance SDT) assume response models this
     model lacks. Hits-only assumes FA = .5 against a measured, lower FA.
   - Recall uncorrected on both sides (chance 0) is right.
   - The disclosure that the chosen rule is the one the model fails under is good practice.
3. **"Stays in doubt" is not the right fallback: FA can be recovered from what the paper reports.**
   - The draft rejects FA from d′ "as it assumes a different model". That conflates computing d′ with
     interpreting it. d′ = z(H) − z(FA) is how the paper turned each subject's hits and false alarms into a score,
     so inverting it, FA = Φ(z(.71) − 1.20) = .26, is arithmetic and assumes no equal-variance model.
   - Its error comes from aggregation instead: a mean of per-subject d′ is not the d′ of the mean rates, and the
     handling of 0/1 rates is unknown. Bound it with the paper's own d′ range.
     - At H .71, d′ from 2.20 down to 0.85 gives FA .05–.38, a source ratio of 2.15–1.64, and a band of ≥ 1.94 down to ≥ 1.48.
     - The model's 1.28 fails across the whole range. It would pass only with FA ≥ .46, i.e. d′ ≤ .65, below every
       reported value.
   - Leaving LB in doubt drops a failing target on a gap the paper closes: the model-favourable outcome to guard against.
   - Register: FA .26 from mean H and d′ (source 1.88, band ≥ 1.69), with the bound as a stated robustness
     check. Record the derivation and the quotes in H2 2.3.
4. **Verdict: ACCEPT WITH CHANGES.** Keep the rule (single high threshold on both sides). Replace "stays in doubt"
   with FA recovered from the reported mean hits and d′ (.26), with the aggregation bound disclosed. LB_ratio_k
   becomes live, decided on seeds 1–4. Correct the draft's sentence on FA from d′.
