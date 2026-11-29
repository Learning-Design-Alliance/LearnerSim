# Effort trace: which terms tie effort to attainment under v8e2 (QUEUE 4c-m5; exploration, seed 0, N = 500)

`effort_trace.py` (OVERRIDE `V8E2=1`, `patterns.HARNESS_1101=1`) runs `patterns.main()` with a term-scalable copy of `effort()` (checked equal
to world.py's), stops at the year-2 pre-test, runs year 2 on a branch for k_β's statistic; no registered pattern is computed. Files
`out/effort-trace/<arm>-seed0-n500.json`. Share = cov(term, pre)/(sd effort · sd pre); shares sum to r.
**Premise corrected:** self-concept enters practice τ as a_S β̂ (a_S .40, fitted on K14 RE2); k_β only colours the rapid-guess expectancy (§4).
## 1. Terms of practice effort τ (world.py 1091–1097, V8E2 motive 1105–1107; τ drawn once a day per domain, 1452)
| term | where | source | share | r alone / r without | attainment link |
|---|---|---|---|---|---|
| a_S β̂ | 1107; β 1620–1660 | v8e2 reg. (K25 2, a_S on K14 RE2) | .151 | .42 / .32 | legitimate: expectancy → effort (K25) |
| a_V v̂ | 1107; value 1732–1745 | v8e2 (a_V = a_S/4, judgement) | .031 | .35 / .41 | legitimate, small (w_B β) |
| .4 π | 1094; π 681 | v0 judgement (docstring 41, 48); none | .097 | .29 / .37 | 0 at day 0 (−.03); half of it via the shared test term below |
| incentive[cls] | 1094; 686, classes h-sorted 683 | v0 judgement; none | .059 | .19 / .39 | class-level only (within share 0); flat-pre share .037; r(incentive, class-mean pre) .66 |
| state | 1094; 1479 | v2 (P7b/P8 prompt); none | −.003 | −.01 / .49 | none |
| engage | 1094; 1491 | v3 (P7b/P8 prompt); none | .029 | .11 / .43 | small, causal (also in rate) |
| goals | 1095; 769, GOAL_FAIL 1670 | v5b reg. (I2), GOAL_SCALE on G1 | .024 | .30 / .42 | partly constructed: GOAL_FAIL feeds standing into MAP/PAV |
| IDC·ident·(1 − acc) | 1096; ident 818/1760, acc 1471 | v5d (docstring 199–203, Oyserman 2006) | .054 | .26 / .41 | constructed: ident ← ID_REC·standing (r .45), (1 − acc) is yesterday's accuracy (r −.58); d0 ident .19 (h-sorted afford) |
| −helpless | 1096; 1474, 1907–1908 | v6b (docstring 248–251, Diener & Dweck 1978) | .016 | .09 / .44 | constructed but weak: count of ability-attributed failures (r −.09) |
| daily noise | 1097 | v0 | −.021 | — | chance |

Path: τ → p0 via ZETA·τ (1204); low-value floor (1110–1113, 1254); rapid guess reads judged(p0) + k_β β̂ (1115–1118, 1255–1257; judged
861–865 reads level). Test effort (1972–1973) = b_V v̂ + **.4π + incentive**, the same π and incentive as practice effort.

## 2. r(effort, pre) at the start of year 2, base v8e2
Cohort **.437**, noisy α .80 .391 (one draw .349), within class .407, test effort flattened .379, true level .380 (seeds 1–4 full size .456).
Shares: S + V .18, π + incentive .16, identity + goals + helplessness .09, engage .03. Without S .322; without π, incentive, goals, identity and
helplessness together (whole run) .295 (noisy .26) with a_S at .40.
## 3. Constructed or legitimate
- **Shared measurement (constructed):** π and the class incentive sit in both practice effort and test effort, so the pre-test carries them.
  Flattening test effort cuts π's share .097 → .065 and incentive's .059 → .037. r(incentive, class mean h) .16 at day 0 is chance with 20 h-sorted classes.
- **Fed by standing (constructed):** identity (ID_REC·standing times 1 − yesterday's accuracy), goals (GOAL_FAIL), helplessness (count of failures).
  Oyserman (2006) sets an interaction, how a learner reads difficulty, not a main effect of identity or of accuracy.
- **Legitimate:** a_S β̂ (K25: expectancy predicts effort and performance; r(β, pre) .42, in band), π's learning route (opt rate 1444, quitting
  1920; r(π, pre) .29 near Credé's perseverance .26, K25 3.2), engage → rate. Teacher-rated effort runs higher (K25 3.1: .43); the target is self-report.
## 4. k_β: why it calibrates to its edge
r(SC readout .85, mean logit e) at k_β 0 = .464 (registered full size .479); static curve k_β .1/.2/.5 → .518/.562/.651 (registered .530/.583/.666).
**It does not move when effort's other terms go**: .449–.490 in every arm, .475 with all five removed. Two things set it: judged(p0) reads level,
and r(β, level) ≈ .42 is already inside the .40–.55 band; τ carries a_S β̂ into p0 (ZETA·a_S = .16 logit per SD). noS gives .376 (k_β centre .15);
pF gives .388 (centre .11, one step from the edge). The target r(SC, expectancy) is met by level alone, so it cannot identify k_β.
## 5. Proposals (theory first; seed-0 arms, whole run; none registered)
| arm | change and source | r pre / noisy / within | identity share | k_β 0 / k at .40–.475–.55 |
|---|---|---|---|---|
| base | — | .437 / .391 / .407 | .054 | .464 / 0–.02–.17 |
| pA | test effort reads value only; π and incentive drop out (Penk & Richter 2017: test effort from importance; K12 2.2–2.3: test effort from the test's own stakes) | .385 / .344 / .372 | .055 | .464 / same |
| p3 | identity × difficulty as a pure interaction, both centred (Oyserman 2006) | .405 / .363 / .369 | .002 | .460 / same |
| **pA+p3** | both | **.346 / .310 / .336** | .003 | .460 / 0–.03–.17 |
| pF | rapid-guess expectancy read at cohort-mean τ (EVT order: expectancy before effort; Penk & Richter's expectancy → effort path; source not re-read) | .493* / .441 / .476 | .070 | .388 / .02–.11–.25 |
| pA+p3+pF | all three | .383* / .343 / .362 | −.009 | .411 / 0–.08–.20 |

\* path noise: one seed at N 500 shifts dynamic r by ±.05 (nogoals .51, nostate .53 against base .44).
- **pA+p3 brings r(effort, pre) into K25's .25–.35 (noisy .31) with a_S interior.** Static interpolation: noisy r .25–.35 ↔ a_S ≈ .2–.5 (without S,
  static: .215, noisy .19). r(β, pre) stays .43. Goals and helplessness are left alone: .024 and .016, below what one seed can resolve.
- **k_β stays at the edge under every effort change.** It goes interior only if (a) pF removes the double route (a_S β̂ inside the expectancy)
  **and** (b) k_β gets a target level cannot meet: SC's association with expectancy **given achievement** (Penk & Richter's partial path; not
  verified, read the paper first). On the current target, with pF or noS, the band maps to k_β ≈ .0–.3 (centre .11–.15): interior by one grid step at most.
- Not proposed: compensatory effort (Trautwein & Lüdtke 2007, K25 3.3) is about time, not effort. Two-sided boredom (K27 1.2: under-challenge
  +.44, over-challenge −.62 with grades) is sourced but a new mechanism: queue it. Caveats: one seed, N 500 (20 classes); pA moves every test
  score, so a re-registration re-checks carried patterns; calibrate on the K25 row only, never on a registered pattern.
