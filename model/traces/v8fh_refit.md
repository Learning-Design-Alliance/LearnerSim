# V8F_H re-fit on the model's value lag profile (PROCESS §19b; spent seeds 0-4; exploration, not counted)

Why: `out/audit/rederivation-1.md` §7. H 42 was converted from Arens, Schmidt & Preckel 2019 (Table 2, maths intrinsic
value, latent lag correlations: lag 1 mean .559, lag 2 .454, lag 3 .396, lag 4 .323; yearly waves at the end of Grades
5-9, ages ~11-15) by H = 36 ln2 / -ln phi, which assumes the EMA's input is white. It is not (the input is a persistent
cascade), so H cannot be read off the source and has to be fitted on the model's own value lag profile.

## Fit rule (written 2026-11-04, before any run of this grid was read)

**Readout.** The model's year-to-year correlation of maths value at lag 1 year, latent (no readout error), at the
source's wave timing (end of school year). The stored key `V8E_stab_value` is exactly that:
`patterns.v8e_stats`, `corr(v8["value_y1"], v8["value_end"])`, where `value_y1` is latent maths value at day 180 (the
end of school year 1, before the summer break) and `value_end` latent maths value at day 360 (the end of school year 2).
No readout is applied. So no trace script is needed. **Lag 2 cannot be read**: a run is two school years (360 school days),
so it has only two end-of-year waves. Lag 2 is reported as not available.

**Base arm.** The c2 stack + GAME_HARD 2 + GAME_BASE -6.25 (the `vpre` block's C2 in `a working note not in this repository`).
H 42 on this arm is the existing run `c2-gh2-gb-6.25`. The other arms are `c2-gb625-h<H>`, made by the `v8fh` block.
Self-concept rows (RE1, RE4) come from `explore_selfconcept.py` on the same arm, tag `c2gb625-h<H>`, at every H including 42.

**Grid.** H in {15, 20, 25, 30, 42}, spent seeds 0-4.

**Choice.** Among the grid values that qualify, choose the one whose 5-seed mean `V8E_stab_value` is nearest .559 (the
source's lag-1 mean). An H qualifies when both hold:
1. **no pattern harmed**: the gated rule (`score.judge(..., mode="gated", ref=REF)`, pooled reference
   `out/harm-reference.json`), as in `out/audit/gbase-refit.txt`'s script (`traces/value_pre_screen.py`). It is judged
   against the base arm at H 42 (`c2-gh2-gb-6.25`, which differs only in H) and against the reference c2 run
   (`r7psi0-ca0.30-bi0.40`). An H qualifies only if neither judgement finds a harmed pattern;
2. **every `targets.V8F_CALIB` row in band** (5-seed means). That includes `V8E_stab_value`'s own VS9 band (.43, .80)
   and `V8E_r_value_pre` (.12, .30).
If no H qualifies, there is **no change**: H stays at 42 (role `judgement`, held).

**Why the aim is .559 and not the band centre (§20 rule 2).** The VS9 band (.43, .80) is wide and pooled over ages 8-12.
The constant's own source gives a point (.559, latent, the same statistic at the same wave timing), so the rule aims at it.
The source is off-age (ages ~11-15), and the registry entry keeps the flag `off-age`.

**Edge-fit condition, reported.** If, at the chosen H, any `V8F_CALIB` row's 5-seed mean lies within 1 SE of a band
edge, the choice is `edge-fit` (SE = seed SD / sqrt 5). If the chosen H is an end of the grid (15 or 42), that is
reported too: the grid would need extending before the value is taken.

**Reported, not gating.** Lag-1 `V8E_stab_value` (and its seed SE), `V8E_r_value_pre`, `V8E_ach_to_value`, RE1 and RE4
(coef, r) against `V8F_RE_ROWS`, G2 pass count and `G2_share`, harmed patterns, and calibration rows out of band.

## Results (read 2026-11-04 by `python3 traces/v8fh_refit.py`; runs `a working note not in this repository v8fh`)

5-seed means (SE). Lag 2: not available (two-year run). Harmed patterns: none for any H, against H 42 or the reference c2.
RE rows all in band at every H (RE1 .08-.20, RE4_coef .35-.65, RE4_r .55-.80).

| H | lag-1 value r (VS9 .43-.80; aim .559) | r_value_pre (.12-.30) | ach_to_value (.09-.14) | VS6 | EY4 | RE1 | RE4_coef | RE4_r | G2 pass | G2_share | calibration out |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 15 | **.565** (.008) | .312 (.018) | .115 (.015) | .305 | .513 | .122 | .526 | .599 | 2/5 | .037 | r_value_pre |
| 20 | .583 (.008) | .306 (.018) | .110 (.008) | .279 | .475 | .125 | .526 | .599 | 4/5 | .037 | r_value_pre |
| 25 | .601 (.008) | .315 (.015) | .113 (.009) | .257 | .445 | .116 | .527 | .599 | 5/5 | .037 | r_value_pre |
| 30 | .610 (.008) | .307 (.013) | .106 (.012) | .244 | .422 | .123 | .530 | .604 | 4/5 | .037 | r_value_pre |
| 42 (base) | .633 (.007) | .309 (.012) | .098 (.006) | .215 | .383 | .120 | .532 | .605 | 5/5 | .037 | r_value_pre |

**Choice under the rule: none qualifies, so no change; H stays 42.** Every H fails one calibration row, `V8E_r_value_pre`
(.306-.315 against a ceiling of .30). That row is already out at H 42 and H does not move it (all values within about 1 SE
of each other), so the gate is failing on a known miss that H does not touch (traces/value_pre_trace.md: c_A's f_bach term
carries it).

Ungated, the H nearest .559 is **15**, the grid end (lag-1 .565, within 1 SE of the aim). It would need the grid extended
below 15 before it could be taken, and at 15 G2 passes on only 2 of 5 seeds (G2_partial [sealed] against [sealed] at 42).
Edge-fit condition: not applicable, since nothing was chosen. No calibration row at any H lies within 1 SE of a band edge
except `V8E_r_value_pre`, which is outside its band.

**H is a weak lever on lag-1.** Moving H from 42 to 15 (a factor of 2.8) moves lag-1 by only .068, while VS6 (.215 to .305)
and EY4 (.383 to .513) move more. The source's .559 sits at the end of what H can reach.

## Rival (PROCESS §21): the stability is in the fixed and the zero-memory parts, not in H

Value's variance shares at this arm are: fixed interest e .204 (HS (1 - w_T^2 - w_C^2), constant forever, so lag correlation 1);
the beta_bar trait .289; c_A^2 f_bach .09; and the occasion part S .28 with a weekly phi of .82 (annual .82^36 = .0008, so it
contributes nothing at a year). The source's three-part fit has a stable part T of about .32 and an occasion part of about
.25 that decays at about .56 a year. The model has no year-scale occasion part. Its S forgets within weeks, and e never
forgets. So lag-1 is held up by e plus the slowly moving beta_bar and f_bach, whatever H is.

**Discriminating prediction.** Under the rival, the model's lag profile is flat after lag 1 (lag-2 roughly equal to lag-1,
floor near e's share plus f_bach's persistence), whereas the source falls from .559 to .454 to .396. Under "H is the lever",
lowering H should bring lag-1 to .559 with lag-2 near .45. Testing this needs a lag-2 wave, which means a three-year run or a
trace with a third end-of-year reading. Alternatively, an ablation that gives S a year-scale phi (or lets e drift) should move
lag-1 more per unit than H does.
