# Beta trace: why self-concept tracks attainment (QUEUE 4c-m4 step 1; exploration, seed 0)

`beta_trace.py`: lean loop (no harness), tests at patterns.main()'s times; beta's update re-implemented in `value_update`
(the world rule reproduced weekly under `--check`) and split into shadows that sum to beta. Maths; SC readout = beta +
noise at reliability .85/.90; test retest r .85–.92. N 1,500 unless "500". No registered statistic computed (no
maths–verbal SC r, P2, P8, G, C4). Outputs `out/beta-trace/`.

## Chain (world.py)
1. Day 0: beta = .3 general + .5 domain noise (694), independent of θ; value = beta (695).
2. Input: each practice answer adds to week_correct/week_n (1345); weekly_beliefs (1559) takes the class z of the
   week's accuracy (1567); λ = 1 unless SC_V7W (384–390, 1584).
3. Update (1600): beta += .10(own − beta) − .15(far − own) + .05(near − own) (418, 423, FAMILY 426): fixed point
   2·own − 1.5·far + .5·near, 10-week memory. SC_V7W's residual (1596) is off.
4. Only other input: AB_BETA −.02 per ability-attributed failure (1822, 470), itself attainment-graded.
5. Readers: value (1601 → 1648; v8e w_B .13), sigmoid(beta) in attribution (1268). Base test τ reads value (1885).
var(beta) at start y2 (base): accuracy contrast .90 (r with pre .75), failure hits .10 (r .47), day-0 draw .00;
r(beta, level) .20 → .53 → .65 at weeks 1, 5, 9 (500). So yes: a ~10-week average of class-relative accuracy, nothing else.

## Numbers (maths; r with the test then; level = mean θ of the taught pool)
| | day 0 (500) | end y1 | start y2 (pre) | end y2 |
|---|---|---|---|---|
| base: latent / obs .85 / obs .90 | .08/.09/.07 | .78/.72/— | .75/.69/.73 | —/.68/— |
| base: obs .85 within class; latent r(level) | .10; −.02 | — | .71; .67 | — |
| v8e: latent / obs .85 / obs .90 / within | — | .76/.70 | .72/.66/.69/.69 | —/.67 |
- BFLPE (z(SC obs) ~ z(own test) + class mean): base context β −.70 (y1) / −.66 (y2), ratio −.93/−.90; v8e −.66/−.92.
  K14 3.1–3.2 (checked): Marsh & Hau −.20 (SD .08); Fang 2018 −.28 [−.32, −.24], primary −.21, college −.23 (k 2);
  ratio −.25 to −.70. λ = 1 gives ≈ −1 by construction. Test ICC only .06–.10.
- CLPM end y1 → y2 (latent / obs .85): base ach→SC −.09/.11, SC→ach .21/.14, stability .89, SC₂|SC₁,t₁,t₂ .88; v8e
  .21/.30, .08/.06, .75, .55. K25 .15–.23 / .08–.16; K14 RE4 .35–.65, r .55–.80. Base's reversal is beta → value → learning.
- Ablations (500, latent): value out of effort and rate .76 (base .78): not the loop; no I/E comparison .87; λ .45 .77.
## Measurement share
K25's targets are observed r. Readout: latent .75–.78 → .69–.73 (−.05/−.06 at .85, −.02/−.04 at .90), ≈ 15–20% of the gap
to K25's top (.50). Plus base test τ reads value ≈ beta: r(beta, test) − r(beta, level) .08 (v8e .01). ≲ .1 of ≈ .3.

## Candidates (v8e background, λ .5 unless stated; start y2 r obs .85 / within; CLPM latent)
| # | Change (source) | r obs/within | BF ctx, ratio | ach→SC, SC→ach | stab, RE4 | note |
|---|---|---|---|---|---|---|
| 1 | Drifting self-view trait, target own + σR (K14 2.7: SC stability .71 > grades .64, RE4 .54; K14 proposal 4; SC_V7W residual), σ 1.5, τ 52 wk | .41/.41 | −.20, −.48 | .05, .04 | .66, .62 | SD 1.84 |
| 1a | σ 2, τ 52 | .35/.35 | −.16, −.45 | .04, .05 | .67, .64 | SD 2.25 |
| 1b | σ 1.5, τ 36 (500) | .40/.43 | −.39, −.87 | .16, .03 | .61, .52 | BF noisy at 500 |
| 1c | σ 1.5–2, τ 24 (500) | .44–.48/.46–.50 | −.35 to −.41 | .17–.21 | .51–.58, .41–.44 | stab at low edge |
| 2 | Partly local frame λ .5 alone (K14 3.2) | .67/.68 | −.44, −.62 | .23, .07 | .76, .54 | fixes BF2 only |
| 3 | Teacher judgement in standing, ρ .65 (K18), 70% stable halo, w .3/.5 (500) | .67/.71, .65/.69 | ratio −1.0 | .22/.17 | .79–.81 | weak; w unsourced |
| 4 | RHO_SELF .03 (500) | .57 | ratio −.98 | −.11 | .93 | rejected: SD unbounded; ach→SC is lag 0 (K14 2.7) |
| — | Closed v7w3 m01, base / v8e (500); 1a on **base** | .48/.39; .59 | −.29/−.23; −.27 | .20/.28; −.07, **.31** | .56/.46; .77 | trait feeds learning on base |

Ranking: **1 with 2** (trait drifting at τ ≈ 30–40 school weeks, ≈ .3–.4 kept over a year, λ ≈ .5) is the only change
reaching K25's level and K14's rows together: level, RE1 and RE4 pin σ and τ; BF2 pins λ. 3 sourced but weak
(optional); 4 rejected (stable trait τ 0: stability .87–.94, too high); readout always on. Cautions: (a) **order**: on base the trait reaches attainment through value →
effort/RATE_V (r(trait, test) .35, SC→ach .31), so step 1 needs v8e's decoupled value underneath. (b) SC→ach is
.03–.08 in every v8e arm: K25's .08–.16 belongs to step 2 (effort reads self-concept), with K14 RE5 (a CLPM path can
appear with no causal route). (c) SD(beta) rises to 1.8–2.3: hold it at base's (SC_SCALE); sigmoid(beta) and step 2
read its scale. (d) **v7w3's setting is closed** (PROCESS §10) and candidate 1 is its structure class: the
registration must state the model change (K25 level target; decoupled value, cutting the SC → value → effort route
suspected in v7w3's LA harm) and get the reviewer's ruling. (e) N 500 CLPM and BF are noisy (1a ach→SC .12 at 500,
.04 at 1,500; 20 classes): calibrate at full size.

## Calibration targets for a registration (computed here, so calibration or reported only, never counted)
- r(SC obs .85, maths test) at start y2, cohort and within: **.35–.45** (K25 2.1–2.3, primary; model age 9.5–10.5).
- BF1 −.10 to −.35 (primary ≈ −.21), BF2 ratio −.25 to −.70 → λ. RE1 .08–.20 latent (K25 .15–.23); RE4 coefficient
  .35–.65, latent stability .55–.80 → σ, τ. SD(beta) at base's. Trait's general share from P2-SC/DV1 (calibration).
- Counted tests only from rows never computed here (K14 DC1–DC4, DV2, RE3). SC→ach and RE5 go to step 2.

## Scope by setting
- K–12: every band above is school-age (7–16); BFLPE grows primary −.21 → high school −.32 (Fang). Higher
  education: BFLPE −.23 rests on k = 2; Talsma 2018 (self-efficacy, A-learner): performance → SE in children,
  reciprocal in adults, so the SC → achievement route may be larger after school; Richardson 2012's university r ≈ .59
  is unverified and self-efficacy. TVET/workforce: K32 carries self-concept over unchanged without evidence; the
  reference group (course, cohort, team) makes λ a setting parameter; adult stability unsized. A strand is needed first.
