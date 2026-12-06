# Calibration speed audit: where the cost of history matching goes (phase 1, 19 Nov 2026)

Exploration, no simulator run and no code change. Read only from the stored rig 2 runs (N = 500,
`out/patterns-v7k-ee-hm-*-seed*.json`), the wave designs (`out/history-design*.json`) and the reports
(`out/HISTORY*.md`), through `history.py`'s own `load`, `emulators` and `implausibility`. AT4_r and P8_pre_post were
dropped on load and are in no number below. The four analysis scripts (audit, rule-out budgets, round-1 subsampling,
active variables) are committed with phase 2 on branch `calib-speed`.

The two studies run under the current protocol (PROCESS §9) carry the measurements: **pc** and **pd**, 18 constants
each, round 1 = 300 + 60 held-out single-seed points (seed 0 at every point), round 2 = 100 + 20 refocused points on
seeds 0, 1, 2. pc's box is 0.5-1.5×, pd's 0.333-3× log-uniform. 32 emulated statistics each (history.py's set: banded,
safe at N = 500, not in the study's held-out split).

## 1. What a wave costs, and what it bought

| study, round | runs | core-hours | non-implausible share of the box afterwards (passing rows; all trusted rows) | gate |
|---|---|---|---|---|
| wave 1 (hm), r1 + r2 | 360 + 360 | 13.0 + 14.2 | 45.6%; 0.32% (10 failing accepted) | passes |
| pb, r1 + r2 | 360 + 240 | 12.3 + 8.2 | 48.0%; 4.65% | r2 FAILS (7 of 20) |
| identity, r1 | 510 | 20.2 | 66.5%; - | passes |
| pc, r1 | 360 | 11.8 | 52.1%; accepted region 0.82% | passes (9 of 13) |
| pc, r2 (3 seeds) | 360 | 12.4 | 47.9%; accepted region **7.23%** | passes (7 of 13) |
| pd, r1 | 360 | 14.7 | 40.3%; accepted region 3.16% | passes (8 of 13) |
| pd, r2 (3 seeds) | 360 | 12.5 | 39.4%; accepted region 2.50% | FAILS (6 of 13) |

All nine rounds: 3,270 runs, 119 core-hours (median 118-129 s a run). **Round 2 bought almost nothing in either current
study**: pc's accepted region grew from 0.82% to 7.23% of the box and pd's moved from 3.16% to 2.50%, while the gate
lost a trusted row in pc and failed in pd. The passing rows alone rule out only half the box at any noise level (with
zero noise, the oracle row of section 3, 32-37% would still be kept): the decisions come from five failing rows
(G1R_pav, LC_rho, AT1_d, P2_self_concept, D1_interactivity bind at 85-[sealed] of round-2 points).

## 2. Per statistic: emulator R², and how much of its error is seed noise

Held-out R² is history.py's (ridge on log-multipliers, squares and products, 190 features; λ by 5-fold CV), round 1
on its 60 single-seed points, round 2 on its 20 three-seed means after fitting on round 1 and round 2's fit points.
Seed noise: σ²_rep is the pooled within-point variance of round 2's three seeds; σ²_u, its **idiosyncratic** part, is
half the across-point variance of a difference between two seeds (a shock common to every point on a seed cancels
in a difference); the **common share** is (σ²_rep − σ²_u)/σ²_rep. The seed part of the held-out error is the
held-out point's own noise plus the training noise carried into the prediction:
σ²_u/k_val + σ²_u·Σ_j w_j²/k_j, with w the ridge smoother's weights for the held-out point and k the seeds behind
each point (Σ w² is 0.31 median in round 1 of both studies; .28 and .73 in round 2). The rest is emulator misfit.
">1" means the in-region noise estimate exceeds the whole error (noise in round 2's narrow region is larger than
the box average for that row).

| statistic | R² r1 pc | R² r1 pd | R² r2 pc | R² r2 pd | seed SD, base | seed share r1 pc | r1 pd | r2 pc | r2 pd | common share pc | pd |
|---|---|---|---|---|---|---|---|---|---|---|---|
| AT1_d | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| AT3_beta | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| AT3_quit | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| B1_test | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | >1 | [sealed] | [sealed] |
| C4S_bottom | 0.72 | 0.68 | 0.82 | 0.73 | 0.0259 | 0.11 | 0.12 | 0.17 | 0.17 | 0.74 | 0.46 |
| C4S_gap | 0.54 | 0.46 | 0.83 | 0.68 | 0.0365 | 0.12 | 0.18 | 0.16 | 0.13 | 0.79 | 0.51 |
| D1_interactivity | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| D1_trap | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | >1 | >1 | [sealed] | [sealed] | [sealed] | [sealed] |
| G1R_map | 0.79 | 0.66 | 0.84 | 0.72 | 0.0388 | 0.80 | 0.29 | >1 | 0.41 | 0.52 | 0.29 |
| G1R_pav | 0.89 | 0.73 | 0.66 | 0.43 | 0.0297 | 0.91 | 0.30 | 0.90 | 0.34 | 0.80 | 0.52 |
| G2_share | 0.99 | 1.00 | 0.97 | 0.96 | 0.0026 | 0.07 | 0.12 | 0.10 | 0.09 | 0.66 | 0.65 |
| G3_value | 0.86 | 0.83 | 0.90 | 0.69 | 0.0268 | 0.52 | 0.55 | >1 | 0.66 | 0.24 | 0.22 |
| H1_top | 0.88 | 0.73 | 0.97 | 0.89 | 0.0248 | 0.45 | 0.35 | 0.45 | 0.58 | 0.31 | 0.31 |
| KPa_intuitive | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | >1 | [sealed] | >1 | [sealed] | [sealed] |
| KPbT_strong | 0.98 | 0.93 | 0.95 | 0.83 | 0.0266 | 0.92 | 0.15 | 0.58 | 0.10 | 0.75 | 0.65 |
| KPbT_weak_e | 0.97 | 0.94 | 0.95 | 0.85 | 0.0370 | 0.75 | 0.23 | 0.43 | 0.14 | 0.78 | 0.67 |
| KPbT_weak_n | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| KPb_before | 0.60 | 0.72 | 0.48 | 0.68 | 0.0096 | 0.86 | 0.57 | 0.22 | 0.56 | 0.86 | 0.67 |
| KPg_gap | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | >1 | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| LC_rho | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | >1 | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| LF_rt | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| M4_density | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | >1 | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| N2_overall | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | >1 | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| P13_summer_loss | 0.79 | 0.74 | 0.92 | 0.86 | 0.0294 | 0.40 | 0.17 | 0.73 | 0.14 | 0.10 | 0.07 |
| P1_gain | 0.48 | 0.55 | 0.54 | 0.76 | 0.0138 | 0.65 | 0.53 | 1.00 | 0.58 | 0.07 | 0.08 |
| P2_achievement | 0.81 | 0.77 | 0.73 | 0.77 | 0.0298 | 0.15 | 0.11 | 0.33 | 0.13 | 0.37 | 0.32 |
| P2_self_concept | 0.88 | 0.89 | 0.95 | 0.91 | 0.0732 | 0.33 | 0.15 | 0.63 | 0.16 | 0.54 | 0.43 |
| P5_item_repeat | 0.76 | 0.55 | 0.88 | 0.74 | 0.0034 | 0.04 | 0.04 | 0.12 | 0.04 | 0.41 | 0.14 |
| P5_rich_pt | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| TG_routine | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| TK_trap | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |
| Z3_increase | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] | [sealed] |

Medians: R² .84 (pc) and .73 (pd) in both rounds; trusted (≥ .7) 23 and 21 of 32 in round 1, 21 and 19 in round 2.
**Seed noise is about two-thirds of the error in pc (median .66 r1, .56 r2) and a quarter in pd (.27, .23).** pd's
wider box is misfit-limited, pc's narrower one noise-limited. Four facts sit behind every estimate below:

1. **The design already uses common random numbers, and half the seed variance is already common.** Every round-1
   point runs on seed 0 and every round-2 point on seeds 0-2. Median common share .47 (pc, IQR .23-.76) and .30 (pd,
   .08-.55). It is real, not an artefact of three seeds: round 2's common shocks correlate with the base runs' own
   seed deviations at r = .66 (pc) and .73 (pd) over 96 statistic × seed pairs. It does not grow as two points get
   closer (pairs 1-9 log units apart: .44-.47 in pc, .31-.37 in pd), which is what shared *population draws* at
   build would give, with the day-by-day stream desynchronised as soon as a constant changes how many draws a day
   takes (every `rng.random(len(idx))` on a behaviour-dependent `idx`). Where only one value constant is stepped
   (the v8h re-fit arms, full size, five seeds), the common share is **.88** (median over 402 statistics,
   36 pairs of arms).
2. **The implausibility counts seed noise twice and credits replicates nowhere.** `history.emulators` sets the error
   to the held-out (or CV) MSE, which already contains the held-out points' seed noise, and `implausibility` adds
   σ²_base/N_SEEDS_MIN on top; N_SEEDS_MIN is the smallest seed count behind *any* loaded point, which is 1 once
   round 1 is loaded, so round 2's three seeds never shrink that term.
3. **Refocused rounds lean on single-seed points.** At round 2's held-out points, 86% (pc) and 90% (pd) of the
   prediction's noise variance comes from round 1's single-seed runs (Σw² from round 1 .24 of .28; .66 of .73).
4. **Refocusing shrinks the signal, not the noise.** The held-out variance of round 2 is 35% (pc) and 54% (pd) of
   round 1's, with seed SD in the region 1.06 and 1.13 times base (median). So the noise share rises from round to
   round and R² falls (G1R_pav [sealed] → [sealed], LC_rho [sealed] → [sealed] in pc), which is why round 2 failed to shrink the region.
   The noise is close to constant across the box for most rows (σ_rep/σ_base .57-1.90 in pc), with one outlier
   (KPa_intuitive in pd, 30×: a ratio with a small denominator).

## 3. Estimated speed-up of each method

The currency is the non-implausible share of the box for **all trusted rows together** (round 1's box sampled at
100,000 points), against what the current formula would reach with s times the seeds per point. pc's joint region is
empty under every error budget, including zero noise (its failing rows clash structurally), so no method changes a pc
decision; its numbers are the R² and trusted counts. The noise budget B removes the double count: misfit + σ²_u Σw²/k
+ σ²_base/k with k the seeds actually run; "oracle" keeps the misfit only.

pd, kept share: current 3.44% (r1), 2.46% (r1+r2). Current formula with 1.5×, 2×, 3×, 4× the seeds: r1 2.59%, 2.17%,
1.76%, 1.52%; r1+r2 1.99%, 1.75%, 1.51%, 1.39%. Oracle 0.96% and 1.01%.

**(0) Bookkeeping, free (not on the list; found on the way).** Budget B: r1 2.56%, r1+r2 1.71%, which is what the current
formula reaches with **1.5× (r1) and 2× (r2) the seeds**. Zero runs, a history.py change.

**(a) Common random numbers, done properly: synchronised streams.** The common share is already .30-.47; the gain is in
raising it toward the .88 measured for one-knob steps (a stream reset per school day and per probe branch keyed on
(seed, day, call), so a constant that changes one day's draw count stops desynchronising every later day). Arithmetic,
taking .88 as reachable: idiosyncratic variance goes from (1 − .47)σ² to .12σ² in pc (× .23) and from (1 − .30)σ² to
.12σ² in pd (× .17), equivalent to 4.4× and 5.8× the seeds *for the emulator's training noise*; the seed term of the
implausibility is not reduced (a common shock is still a bias at a single seed). Held-out R², misfit held fixed: median
.84 → .91 (pc), .73 → .83 (pd); trusted rows 23 → 29 (pc), 21 → 25 (pd) in round 1, 21 → 27 and 16 → 21 under round 2's
gate (P1_gain [sealed] → [sealed], B1_test [sealed] → [sealed], AT3_beta [sealed] → [sealed], TK_trap [sealed] → [sealed], N2_overall [sealed] → [sealed] in pc). pd kept
share with B: 2.12% (r1), 1.37% (r1+r2), which the current formula reaches with **about 2× (r1) and 4× (r2) the seeds**
(1.4× and 1.9× over B alone). Uncertain: whether .88 holds when 18 constants move at once; phase 2 measures it.

**(b) Rao-Blackwellised statistics.** Only rows that are linear in the answers given the history qualify: a mean or
mean difference of answers on a probe branch (TG_routine, TK_trap, KPb_before, KPbT_*), a numerator (P13_summer_loss),
an OLS coefficient on logged answers (D1_*), counts of errors (H1_*). Correlations, SDs and ratios (P2_achievement,
G1R_*, LC_rho, AT1_d, AT3_*, B1_test, N2) change their estimand when the 0/1 answers are replaced by probabilities
(measurement error is part of the observed statistic), and latent-state rows (AT3_beta, P2_self_concept) have no
answer noise at all. Binomial bounds (p(1−p) ≤ [sealed], N = 500, the items each row reads): TG_routine Var ≤
.25/40·(2/250) = 5.0e-5, SD ≤ .0071 against seed SD .016-.017 in region, α (answer share of seed variance) ≤ .19;
TK_trap (≈ 8 trap items × 12 components, 250 v 250) SD ≤ [sealed] against [sealed]-[sealed], α ≤ [sealed]; KPb_before (5 items × 500 ×
4 domains) SD ≤ .0044 against .014-.016, α ≤ .10; KPbT_* (5 items × 250 × 12) SD ≤ .004 against .021-.026, α ≤ .03.
P13, D1 and H1 need the probabilities to bound (D1's item logits on ≥ 30 first attempts suggest α could be .5).
With those α (and .5 on D1, P13, .3 on H1), pd's kept share moves 2.56% → 2.50% (r1), i.e. **1.0-1.04×**; R² rises for
the rows themselves (TG_routine [sealed] → [sealed] in pc) but none of the binding rows is RB-eligible except D1_interactivity.
Cheap and exact, low yield for these targets; larger for rate targets (accuracy by condition, retention by gap).

**(c) Replicates, heteroscedastic emulators, a GP with active variables.** Replicates are already run in refocus rounds
and are wasted by facts 2 and 3; crediting them is (0). Heteroscedasticity matters for one row in 32 (KPa_intuitive).
The GP with a replicate nugget (`out/HM-GP-COMPARE-pc-repnoise.md`) adds one trusted row (23 → 24) and calibrates the
intervals (z-SD 1.03 against ridge .63). **Active variables pay most**: a full quadratic in the 8 constants a linear
ridge ranks first (45 features against 190), measured on the same held-out points: pc median R² .86 at n = 300 and .84
at n = 150 (full quadratic .84 at 300), pd .84 at 300 and .80 at 150 (full .73 at 300, .62 at 150; trusted 23 and 20 of
32 against 21 and 12). **Half the round-1 runs give the current round-1 emulators: 2× (pd, misfit-limited), ≥ 2× (pc).**
No simulator change; checkable on stored runs, as here.

**(d) Sequential or refocused design.** Refocusing already places runs where implausibility is uncertain: by round 1's
emulators, 95% (pc) and 90% (pd) of round-2 points sit at maximum implausibility 2-3 (one or none below 2), because the
kept region is a thin shell. A boundary-targeted design would move few of them: ≤ 1.1×. The gain is in stopping
rules: refitting pc's round 1 on random subsets, 150 runs reproduce the 300-run decision at every sampled setting
(agreement 1.0000; 200 and 250 the same), so a rule that adds runs until the region stops moving would have saved
150 of pc's 360 round-1 runs (about 5 core-hours); in pd 250 runs still kept 8.1% against 3.4% at 300 (agreement .945), so
the same rule would have asked for more. **1-2×, study-dependent**, and it also says when a round is not worth running
(pc's round 2).

**(e) Multi-fidelity.** A run costs about 0.24 s per learner (118-129 s at 500, 365 s at 1,500 in the v8h arms), and
learner-mean statistics have seed variance ∝ 1/N, so noise per core-hour is flat in N: a cheaper level buys design
points, not precision. On misfit-limited rows N = 250 doubles the points per core-hour, discounted by the
cross-fidelity correlation (≥ .8 only on the 132 of 225 rows safe at 500; fewer at 250) and biased by the size
effects `size_invariance.py` is testing (F4-F6 and P13 0.4-2.4 tolerance units higher at 1,500): at most 2 × .8² ≈
**1.3×**, and rig 2 already is the low-fidelity level.

**(f) Amortised SBI (neural posterior estimation).** 18 constants and 32 statistics need of the order of 10⁴-10⁵
simulations for a trustworthy amortised posterior (the sbi benchmark tasks, Lueckmann et al. 2021, use up to 10⁵ on
problems of ≤ 10 dimensions). 10⁴ runs at 2 min is 333 core-hours against 24-27 for a whole pc or pd study. The
amortisation is spent at every model change (each fix makes the training runs stale), and the targets are bands, not a
likelihood. **≈ 0.07× (14 times slower)** at 10⁴. Not for this use.

## 4. Ranking

| rank | method | estimated gain | cost | why |
|---|---|---|---|---|
| 1 | active-variable emulator (c) | 2× fewer round-1 runs | history.py only, checkable now | the pd box is misfit-limited; fewer features need fewer points |
| 2 | (0) bookkeeping: no double count, credit replicates | 1.5-2× seeds-equivalent | history.py only | a defect, not a method; free |
| 3 | synchronised streams (a) | R² +.07-.10, +4-6 trusted rows; 1.4-1.9× over (0) | a world.py switch (a new engine when on) | pc is noise-limited and half its noise is idiosyncratic |
| 4 | stopping rule on round size (d) | 1-2× | history.py | pc's round 1 was twice what its decision needed; round 2 bought nothing |
| 5 | Rao-Blackwellised rows (b) | 1.0-1.04× on these targets | narrow switches, exact | binding rows are correlations; worth it for rate targets |
| 6 | multi-fidelity (e) | ≤ 1.3× | runs at a third size | flat noise per core-hour; size bias |
| 7 | neural posterior estimation (f) | ≈ 0.07× | 10⁴+ runs per model version | amortisation lost at every model change |

(1), (2) and (4) are emulator-side and need no simulator run to check; they belong to the revision of the
calibration design that QUEUE's "AFTER AMENDMENT 12" item asks for (declared discrepancy per target would replace
the σ²_base term that (2) shows is mis-sized). Phase 2 prototypes (a) and (b), the two that need simulator switches,
as asked: (a) for its yield, (b) because it is exact and nearly free, to measure the α that this audit could only
bound.
