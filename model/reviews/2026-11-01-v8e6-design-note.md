# v8e7 design note (was v8e6): rebuilding the choice channel (not a registration; nothing run)

*Renumbered 2026-11-01 after v8e5's result: v8e6 is the value–self-concept coupling (K39 EY1); this follows it.*

## Why
v8e5's attempt to calibrate optional practice on PISA (VP3/VP3b) failed structurally (stub amendment 3):
- Old form: volume is almost wholly conscientiousness (r(π, volume) ≈ .86; K38's C → homework time is .13). π starts
  independent of value, so given pre, value goes with *less* practice (VP3 −.07 at o = 0).
- c_π form: with π's weight cut, any belief weight ≥ .1 dominates volume (VP3 .14–.50 vs .063), because a year of
  optional attempts is a near-deterministic function of the learner's rate. Nothing per learner adds the unexplained,
  mostly transient variance real homework time has.
- HSLS (out/HSLS-TIME-TARGETS.md): maths homework time grade 9 → 11 r .177 (log; band .140–.214); total homework .25–.30.
  At most a fifth to a third of time variance is a stable person level.

## Mechanism (proposed)
1. **Time availability** per learner and week: log T_iw = √ρ_T u_i + √(1 − ρ_T) e_iw (u stable, e weekly AR with a short
   half-life), scaled by σ_T; it multiplies the optional rate (competing obligations, home, family: K23, S0). It is the
   noise the channel lacks. Own stream.
2. **Conscientiousness** enters the rate as exp(c_π π − c_π²/2) (v8e5's dormant form; R0 keeps the mean rate).
3. **π as a source of value:** w_π z(π) in value's target (v8e2 form; w_B² + w_Pc² + w_Pu² + w_π² < 1), so
   r(π, value) is sourced rather than 0.
4. Beliefs: o_V z(v) + o_S z(S) in the optional logit (as now).

## Targets (one each; bands from the sources)
| Parameter | Target | Source | Role |
|---|---|---|---|
| ρ_T, σ_T | r(year-1 volume, year-2 volume) log .140–.214; share of volume variance between learners | HSLS 1 | calibration |
| c_π | r(π, volume) .05–.21 | K38 (C → homework time .13) | calibration |
| w_π | r(π, value readout) .26–.50 (latent → observed by α) | K38 (C with interest) | calibration |
| o_V | β(value → volume given pre) .021–.113 | PISA 2022 VP3 | calibration |
| o_S | β(SC → volume given pre) .039–.088 | PISA MATHEFF (self-efficacy; construct mismatch disclosed) | calibration |
Six parameters, six targets (the variance share is the sixth; HSLS gives only its upper bound, so it may need a second
source, e.g. a diary study's person-level ICC of homework time).

## Held-out tests (candidates, to be stubbed before any exploration)
- **HSLS β interest → time given theta** .100, band .062–.138 (US, grade 9; independent of PISA): counted-eligible.
- **HT1 r(volume, post)** −.07 to .17 (K23 grades K–6; HSLS log r .043 agrees in sign): counted-eligible.
- **SES ratio of time** (HSLS grade 9: 1.09, band .99–1.19), if the model's home variable maps to SES: report.
- CC2/CC3 (HSLS course choice ORs 1.27): still one channel, so report-only.
- EV1 needs an age-matched (9–12) size before it can count.

## Order
1. Literature/data: person-level share of homework time (diary/ESM ICC), EV1 at ages 9–12.
2. Counted-test stub (HSLS interest β, HT1), committed alone.
3. Implement behind V8E7 (default off), checks, calibration on {0, 1, 2, 3, 4, 9}, review, test on fresh seeds.
