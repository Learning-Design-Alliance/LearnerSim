# Blind target and harness review: C4 (v5a, v7c), LA, EE1 (2026-10-31)

Blind (no v8e/v8e2 material). Read: PREREGISTRATION rows + C4/2c corrections, `patterns.py`, `world.test_score`, `targets.py`,
K3 §2.1, DIFFICULTY-SOURCES §15a, `eedi_errors.py` + aggregate result, Breuer et al. 2023. No model run.

## C4 (v5a and v7c share one verdict: C4S_bottom/top/gap)
1. **Source.** Eedi M4: ~13.8M latest answers, 12,832 four-option diagnostic maths questions. Ability = a learner's
   leave-one-out accuracy on all other answers, deciles; thirds = deciles 1–3 / 4–7 / 8–10 (30/40/30). Per question
   and third (≥ 30 errors): S = 1 − 3·(share of the least-chosen distractor *in that third*), error-weighted.
   Bottom .300, middle .483, top .615.
2. **Harness.** Year-2 practice log, errors on drawn-MC trap items of misconception components (all 4 taught
   domains, repeat attempts included); tertiles of mean raw θ over all taught components; m = share on the
   misconception's option, pooled; S = (3m − 1)/2.
3. **Mismatches.**
   - *Estimator (major).* Eedi's S takes the minimum of noisy counts, so it is biased upward, most when the two
     lesser options are equally attractive — which is the model's structure by construction. Bias of 1 − 3·min
     at the model's structure: n = 30/60/100/200 errors → +.11/.08/.06/.04 at S = .61, +.15/.11/.08/.06 at S = .30
     (M1's own null at question level: S = .09 for pure noise). The harness's analytic S has no such bias, so
     Eedi's levels overstate the population S the harness estimates, by up to ≈ .05–.10 (upper bound; real
     distractor pairs are less equal). The gap moves less (similar bias in both thirds).
   - *Ability.* Latent θ, cross-domain mean, vs observed leave-one-out maths accuracy; the registration itself says
     "domain level". A latent sort sharpens gradients relative to Eedi's.
   - *Thirds / pool.* Tertiles vs 30/40/30; repeat attempts in 4 domains vs one latest maths answer. Minor.
4. **Band.** Bottom .20–.40 and top .50–.75 contain Eedi's .30/.61; gap ≥ .15 is half of .31 (direction-plus).
   They follow from the point estimates, not from the debiased quantity (unknown).
5. **Verdict: IN DOUBT (levels); gap STANDS.** Basis: the band's source estimator differs from the harness's.
   Fix, either: (a) recompute M4 debiased on Eedi aggregates (pick each third's least-chosen distractor on even-
   hash learners, measure on odd, as M2 does) and recentre the bands; or (b) compute the harness's S per item ×
   third with Eedi's estimator ((a) is cleaner: (b)'s bias depends on model sample sizes). Also thirds 30/40/30 by
   observed leave-one-out accuracy (at least the item's domain level, as registered). Doc error: l.1278 calls the
   model's C4S ranges (l.566, .21–.36 / .50–.59) Eedi's; Eedi's are .30 / .61.

## LA (LA_diff, LA_r)
1. **Source.** Rodriguez 2003: 56 correlations, corrected for attenuation; stem-equivalent MC/CR "approaches unity".
   Breuer et al. 2023: d_av −.65 overall [−.78, −.53]; **stem-equivalent −.52 (k = 242)**, non-stem −.88 (k = 61);
   4–5-option single choice −.60; quantitative ages 6–10/11–14/15–17: −.46/−.45/−.70. Breuer's r (.62–.67) is uncorrected.
2. **Harness.** Year end, one maths form, same items MC4 and CR: (MC − CR)/RMS SD; r disattenuated by Spearman–Brown
   split halves. **40 items** (`test_score` default), against the registered 20.
3. **Mismatches.** Test length (undisclosed): observed-score SDs shrink with items, so 40 raises d over 20.
   RMS vs mean SD: negligible. LA_r matches Rodriguez's design.
[sealed] **Band.** LA_r ≥ [sealed] follows. LA_diff [sealed]–[sealed] centres on Breuer's all-items [sealed]; the registered statistic is
   stem-equivalent (.52), and the upper edge .9 is the non-stem-equivalent value.
[sealed] **Verdict: CORRECT LA_diff → [sealed]–[sealed]** (registered half-width ±[sealed] around Breuer Table 3's stem-equivalent
   [sealed]; contains the school-age quantitative values). LA_r STANDS. Harness: give 20 items as registered (or register
   40 with this disclosure) — a harness fix to the registration, independent of the band.

## EE1 (peak decile, top/bottom)
1. **Source.** Eedi M2: ability = leave-one-out accuracy (learners ≥ 20 answers), deciles over learners; modal
   distractor chosen on even-hash learners, attraction P(choose it) among all answers measured on odd learners,
   answer-weighted. Curve .268, .260, .241, .220, .197, .173, .150, .122, .093, .045; peak decile 1 (M2's rule:
   MONOTONE DECLINE iff peak = 1); top/bottom .17. (The registration's "4%" is .045.)
2. **Harness.** Branch at year end, no learning; every learner answers every MC4 trap item (all 4 domains); popular
   option = most chosen over all learners (in-sample); deciles of mean share of limit on taught components.
3. **Mismatches.** Latent cross-domain ability vs observed maths accuracy (disclosed; sharpens the decline, favours
   the ratio test); popular option in-sample vs holdout (small at N = 1,500); trap items only vs all questions and a
   year-end snapshot vs answers during teaching (both move the unbanded level more than the shape).
4. **Band.** Shape-only, lenient: ratio ≤ .33 vs .17; peak 1–2 vs 1, defensible (deciles 1–2 differ by .008).
5. **Verdict: STANDS (band); CORRECT the harness** to the source: deciles by leave-one-out accuracy on the learner's
   other EE answers, and the popular option chosen on one half of learners and measured on the other, as M2 does.
