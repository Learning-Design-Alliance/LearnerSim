# Equation audit, area 8: beliefs (self-concept, value, attribution) and the DC rows blocking v8f r5

Lead: beliefs (claude/unspecified), 4 Nov 2026. Nothing in world.py, patterns.py, targets.py or score.py was edited, and
nothing was committed. Nothing under the programme's private research folder was opened. Traces ran on spent seeds 0–3 only, at N 500, two processes
at a time. Script: a working copy
(working copy; the orchestrator should commit it as `traces/beliefs_far_contrast.py` if this section is kept). Its outputs
are `b*.json` (live) and `fz*.json` (isolation arm, `FREEZE=1`) in the same folder; the numbers below are copied from them. It is an exploration: no counted statistic,
and no registered row was read on a new seed.

## 0. Memory first (PROCESS §13 rule 8b; the session's repo-memory settings (not in this repository), run by hand)

What the repository already holds, beyond the inputs named in the brief:
- **Self-concept constants were fitted to the bands now judged mis-targeted.** v8e2's calibration ([PREREGISTRATION.md](../../PREREGISTRATION.md),
  "v8e2: registration", constants paragraph, ~line 2662) fitted A and C to DC1, DC2, DC3 far and DC3 near ≤ .150; ψ to
  DC4; φ to P2-SC and DV1; λ to BF1/BF2; σ and τ to r(SC, pre), RE1 and RE4. The blind review
  (reviews/2026-11-04-dc-bands-blind-review.md) found every DC band grade-based, adolescent and 5–6-domain. So A, C and
  ψ are not sourced for this harness; they are fitted to the wrong targets.
- **v7w3 / v7w4 (2026-10-31):** the same structure (λ .5, weak far contrast, no near assimilation,
  a three-level residual) met 10 of 11 K14 rows on new seeds and was closed, not adopted, with DC3 near at .154 against
  .150 "at its edge on every seed set". The DC3 near miss is a month old and survived every value version.
- **out/BETA-TRACE.md (base model):** β is about 90% a ten-week moving average of class-z practice accuracy and 10%
  ability-attributed failure hits. Its fixed point is 2·own − 1.5·far + .5·near. **On the r5 stack this no longer holds**
  (section 1.3): the achievement part is about 15% of β's variance. a working note not in this repository line 88 quotes the base figure as "Model now";
  it describes the default world, not the r5 candidate.
- **K14, "Proposed mechanism" item 1** (a literature note) already
  proposed replacing `FAMILY` with a graded, asymmetric similarity s(d, k), with core domains acting as standards for
  non-core ones and not the reverse. Item 3 proposed comparison weights that rise with age. Neither was built.
- **K53 §3.2 (Guo et al. 2018)** and the blind review give the only age-10, test-based, within-class paths (below).
  Arens & Preckel (2018) and Ehm et al. (2014), both elementary-school I/E studies, are unread and requested from David.
- **K52 §2.2 and "minimal grade mechanisms":** a teacher-grade object, grade stakes and a feedback-form effect, with
  sizes; nothing sizes feedback weight by level or permanence. The teacher-grade harness check ([PREREGISTRATION.md](../../PREREGISTRATION.md),
  "Teacher grade in the harness: result") showed that reading DC rows on grades is incoherent while self-concept reads
  practice accuracy.
- **Not found:** any source for AB_BETA, STAB_W, AB0/EF0/EX0, STYLE_*, MS_W, TASK_W or CLIM_W (attribution); any study in
  the repository of how a single graded event's weight on self-concept depends on its level or permanence. Searched:
  a literature note (K4, K14, K25, K35, K52, K53), a working note not in this repository, [PREREGISTRATION.md](../../PREREGISTRATION.md), reviews/.

## 1. The self-concept update (`weekly_beliefs`, world.py 1871–1918)

### 1.1 What the code does

Every fifth school day, per taught domain d (maths, science, verbal, history), for learners with practice in all four:
- **Input:** the week's practice accuracy (`week_correct / week_n`, world.py 1610–1611: every practice answer, effortful
  or not, with gamed and guessed answers scored wrong). Standing zs = λ·class z + (1 − λ)·cohort z, λ = V8E2_LAM .5.
- **Comparison:** `near = FAMILY[d]` (maths↔science, verbal↔history, world.py 501); `far` = the other two; the far
  contrast is against the **mean** of the two far standings (world.py 1905–1906).
- **Update (V8E2 on):** β_d += ρ[S(zs_d + σR_d) − β_d] − S·Aρ(far̄ − zs_d) + S·Cρ(zs_near − zs_d), with ρ = RHO_SELF .10,
  S = .57, σ = 2.0, A = .40, C = 0. Fixed point: S[(1 + A)zs_d − A·far̄ + σR_d] (C = 0). Per far domain the weight is
  −A/2(1 + A) of own: −.143 at A .40.
- **Residual R_d** = √φ g + √ψ b_group + √(1 − φ − ψ) u_d (φ .15, ψ .30; `sc_residual`, world.py 606), an AR(1) drifting
  at τ 36 weeks, on its own stream. **b_group is shared within the FAMILY pair** (`sc_group`, world.py 601), so FAMILY sets
  the residual's structure as well as the comparison.
- **Attribution hits:** each ability-attributed failure on self-directed short practice lowers β_d by AB_BETA .02
  (`attribute`, world.py 2162). Successes, whatever their attribution, never move β.
- **Shadow (V8F):** f_bach repeats the update with the accuracy and contrast terms only (no residual, no hits);
  β − f_bach is self-concept's non-achievement part, which value reads.
- **Default world (V8E2 = SC_V7W = 0, the adopted base):** a different rule, class-only standing,
  β += .10(own − β) − .15(far̄ − own) + .05(near − own), fixed point 2·own − 1.5·far̄ + .5·near.

### 1.2 Code against the theory document (page/model.html 259–260) and section 8's inputs

| Point | Code | Document | Agree? |
|---|---|---|---|
| Contrast form | mean of far standings, one near domain, explicit weights | κΣ over all other domains | **document wrong** (code safe from domain count) |
| Recognition r_ic | **none in β**. A standing-based "recognition" term exists in belonging (BS_REC .3 × class z, world.py 2015) and identity (ID_REC .5), not in self-concept | recognition term with a context index | **document describes a term β lacks**; section 8's input ("code recognition = MC recognition memory") is incomplete |
| Perceived performance ŷ | weekly practice-accuracy standing, half class, half cohort | unspecified | **document incomplete** |
| Self-belief in the state equation τ | **on the r5 stack self-concept is not in effort** (V8E4: `v8e2_motive` returns value only, world.py 1279–1280). V8E2_AS .4 is read only with V8E4 off. **Section 8's input row is wrong on this point.** Its roles on the r5 stack: value (three routes, §3), the attribution cue sigmoid(β) (world.py 1515), quitting (V8E5_QS .17 per SD, world.py 2190). Natural zeros: optional practice (V8E5_OS 0), the response logit (V8E4_ES 0), rapid guessing (k_β 0) | τ = g(v, ι, f, χ), no β | **document out of date**, and it omits β's causal roles |
| Two rules | base: class-only rule above; r5 stack: V8E2 rule | one equation | **document silent** that the adopted base and the candidate differ |
| Structure source | symmetric pairs maths↔science, verbal↔history | "fall when other domains go better" | **both wrong at age 10** (§1.4) |

### 1.3 What the trace found (spent seeds 0–3, N 500, year-1 end, r5 stack at b_V 0, b_I .25)

β was split into its achievement shadow f_bach and the rest, and each was regressed on the four tests, on practice
accuracy and on the update's own input (mean weekly zs).

| Quantity (mean over seeds) | A .40 (4 seeds) | A 0 (2 seeds) |
|---|---|---|
| f_bach's share of var(β) | .146–.154 | .139–.142 |
| β on tests: harness far/matching (DC3 far as defined) | −.138 (per-seed SD .046) | −.091 |
| β on tests: maths↔verbal far/matching (Guo's pair) | −.02 | −.08 |
| f_bach on tests: harness far/matching | **+.067** | **+.269** |
| non-achievement part (β − f_bach) on tests: far/matching | −.36 | −.46 |
| exogenous residual R on practice standing: far/matching | −.48 | −.56 |
| practice accuracy, mean cross-domain r | .861–.886 | .867–.894 |
| tests, mean cross-domain r | .794–.825 | .814–.822 |
| r(own − far̄ difference on practice, same difference on tests) | .46–.51 | .46–.49 |

**Isolation arm (added after the adversary, §8).** Every route from β to behaviour cut: V8F_CS = V8F_WT = V8F_CA = 0,
V8E5_QS = 0, and attribution reads the day-0 β as its expectancy cue (a wrapper in the trace; world.py unchanged). The
other β readers on the stack were already at zero (V8E4_ES, V8E5_OS, k_β). Seeds 0–1, N 500. It is a different world
(value no longer reads β), so it isolates the formation rule; it is not the r5 model. Two seeds at N 500 are noisy (seed
0's matching path on tests is .07):

| Quantity | frozen, A .40 | frozen, A 0 | live, A .40 (from above) |
|---|---|---|---|
| R on practice standing, own path | ≈ 0 (−.06 to +.13, no structure) | same | +.23 to +.48 |
| β on practice accuracy, harness far/matching | **−.149** | **−.025** | −.274 |
| β on tests, matching path | .25 (seed 0 .07, seed 1 .33) | .20 | .49 |
| β on tests, cross paths | positive on most pairs | positive | mixed, mostly negative |

Reading:
1. **A acts only on the achievement part, and that part's far ratio on tests is positive.** In f_bach, A moves the far
   ratio by about −.5 per unit (+.27 → +.07 from A 0 to .40). It starts positive because the input is general
   (practice accuracy r .86–.89) and each test measures only part of it, so the other tests act as further indicators of
   own accuracy (the near-inflation mechanism of the pre-escalation review, acting on far tests too). At A .40 the
   achievement channel's contrast only cancels that leakage.
2. **The negative far path in β comes from the reverse route (self-concept → behaviour → accuracy), not from the
   dimensional comparison.** The residual R is drawn on its own stream, so any association with accuracy is caused by
   β's effects on behaviour. Live, R gives own +.33 and far −.48 of own on practice standing: the pattern of a variable
   that raises the domain-specific part of accuracy. Cutting only V8F_CS and V8E5_QS left it (−.49 to −.61), as the
   adversary noted it would, because T and the attribution cue carry the same route. **Cutting every route removes it**
   (own path ≈ 0, isolation arm). And in the frozen world the comparison does what its algebra says on its own input:
   far/matching on practice accuracy is −.149 at A .40 (−A/2(1 + A) = −.143) and −.025 at A 0. On tests it is positive
   at both. So on the r5 stack the DC far rows on tests are carried by the reverse route, and the formation contrast is
   invisible on tests at A .40. The same arm shows that about half of β's matching path on tests (.49 → .25) is the
   reverse route too, which bears on r(SC, pre) and the RE rows.
3. **Why the far contrast is insensitive to A (the 4 Nov observation).** The live DC far ratio on tests is roughly
   the two channels' ratios weighted by each channel's matching path in β-SD units (.648·√.15 ≈ .25 for f_bach and
   .282·√(1.13/1.53) ≈ .24 for the rest; the two parts correlate only .10–.15, so the variance split is close to
   additive). This is an accounting of the live run, not a causal split: changing A also changes β's downstream effects
   (adversary point; the isolation arm is the causal check). At A .40 that is
   .5 × (+.08) + .5 × (−.12) ≈ −.02 for maths↔verbal, as measured. A moves only the first channel, after its leakage, by
   about −.27 a unit on the β scale, and the measured harness ratio moved −.05 from A 0 to .40. The A sweep's flat line
   (−.103 … −.123 on tests) is that small slope inside seed noise.
4. **What form could move it.** A larger A alone needs a_mv ≈ .7–1.1 to put maths↔verbal far/matching at −.10 to −.21
   (from the channel slopes above; 2–4 seeds at N 500, so wide), outside A's registered grid (.05–.60); with the
   reverse route frozen, the contrast's far ratio on tests is still positive at .40. The old base rule
   (A_eff 1.5) failed every K14 row. The binding property is the input: its domain-specific part correlates only
   .46–.51 with the test's domain-specific part. A comparison can be seen on tests only if it compares something whose
   domain differences are the test's domain differences: graded events (tests, report grades) rather than a week of
   practice accuracy (the later item, §6), or a less general practice accuracy (coupling and memory: the general factor).
5. **The model's comparison structure has the wrong signs for science at age 10.** At A .40 on tests (latent β, total):
   maths → science SC +.118 (Guo −.087), verbal → science −.043 (Guo +.140), science → maths +.077 (Guo +.032),
   science → verbal −.130 (Guo +.035). The near-ratio inflation (+.188) sits mostly in the maths↔science pair, the
   pair Guo shows to be a contrast or about zero.

### 1.4 What it rules out (concrete cases)

- **Asymmetric standards.** A core subject cannot be the standard for a non-core one without the reverse: at age 10
  maths → science is a contrast and science → maths about zero (Guo 2018); the code's pairs are symmetric.
- **An assimilative "far" pair.** Verbal → science is +.140 at age 10 (three-quarters of science's matching path); the
  code files it as far and contrasts it.
- **Pair-specific contrast strength.** One A for every far pair, averaged; maths↔verbal and science↔history get the same.
- **Age.** No age dependence: K14 §4 and Wolff & Möller (2022) put the dimensional weight rising with age.
- **Recognition.** No term for being recognised by a teacher, peers or parents (K18: teacher expectation β .1–.2), and
  no source-specific feedback.
- **Graded feedback.** Self-concept reads only practice accuracy: a report grade, a test mark and a practice item count
  the same, and a success attributed to ability does nothing.
- **An update without all four subjects.** `ok` requires practice in every taught domain that week (world.py 1906), so
  a learner who practised maths but not history gets no maths update. How often this bites was not measured.
- **Own and cross weights that vary separately.** The fixed point is S[(1 + A)zs_d − A·far̄ + σR]: the own weight is
  tied to the cross weights (each row of standing coefficients sums to S). This is the I/E parameterisation
  (Wolff & Möller 2022: own = S + D, cross = −D), so it is sourced, but it is a restriction.
- **Bounds.** β is unbounded; the relaxation bounds it in practice, and sigmoid(β) reads its raw scale as a probability
  cue (S .57 × (zs + 2R): SD ≈ 1.2, so the cue spans about .2–.8).

### 1.5 Sourced?

- Social plus dimensional comparison (I/E, DCT): **sourced** (Marsh 1986; Möller & Marsh 2013; K14, K53).
- Weekly linear relaxation with ρ .10: **plausible-unsourced** (ach → SC is contemporaneous, K14 2.7).
- λ .5: sourced by its BF rows (K14 3.2), fitted. σ, τ: fitted to K25 / K14 RE rows (sourced targets).
- A .40, C 0, ψ .30: **fitted to bands that do not fit this harness** (§0). Their values have no source here.
- FAMILY map: **known-wrong at age 10** (Guo 2018; K14 §1.4 on biology-like science; blind review).
- Attribution hits (AB_BETA .02, failures only): **plausible-unsourced**; the asymmetry is unsourced.

**Class: sourced phenomenon, plausible-unsourced update, known-wrong comparison map at the model's age.**

### 1.6 Dependent patterns, and can their tests fail?

DC1–DC4, DV1, P2-SC, BF1–BF2, RE1–RE4 (`explore_selfconcept.py`), the AT attribution rows, value's 14 v8f rows (value reads
β three ways), quitting and persistence (V8E5_QS), and through value → effort, P2_achievement.
- **DC3 near on tests cannot judge the structure:** it swings .019–.159 across settings of one form and moves with b_V
  (pre-escalation review §2).
- **DC2/DC3 far on tests cannot judge A:** the A sweep shows it flat, and §1.3's isolation arm shows the reverse route
  carries it.
- **The harness's far set pools a contrast pair and an assimilation pair at age 10** (collapsed heterogeneity, PROCESS
  §13): the derived Guo value of DC3 far as defined is +.076, so its band's sign is itself in doubt.
- **DC4 fails the re-stated band (.229 against ≤ .15) by construction:** ψ .30 shares the residual inside each FAMILY
  pair, and ψ was fitted to the adolescent DC4 band (.15–.55).
- The teacher-grade check could fail and did, so that harness can fail.

## 2. Perceived standing zs

λ·class z + (1 − λ)·cohort z of the week's practice accuracy. A guessed or gamed answer counts as wrong, so a learner's
disengagement lowers their self-concept like a real failure. There is no difficulty adjustment: practice accuracy on
harder assigned items reads as lower standing. Class: **plausible-unsourced** (the frame mix is sourced through BF;
"practice accuracy is what children compare" is not). This input's generality (.86–.89 across domains, latent level .955)
is the cross-area property behind the DC rows (§1.3, interactions file).

## 3. Value (V8E2 → V8F, `v8f_value`, world.py 971–1000)

**Code (r5 stack):** value_d = SIG0[√h z(T_d) + c_S z(r_d) + c_P z(P − P̄_class) + c_A z(f_bach,d) + rest·z(S_d)], with h .5,
c_S .20, c_P .30, c_A .25. T = w_T z(β̄_sv) + w_C C + rest·e, w_T .76, w_C .12; β̄_sv is a 42-update average of β − f_bach;
r is β_sv's residual on β̄; S is a weekly AR(1) state (φ .82). Value is computed from its parts each week; the sum does
not relax.
- **Self-concept enters value three times:** through T (β's non-achievement part, averaged), through c_S (its recent
  deviation) and through c_A (the achievement shadow, which carries the A contrast). So value inherits the dimensional
  comparison through c_A, and the reverse route of §1.3 runs β → value → practice → accuracy.
- **Rules out:** value with its own dynamics (the shares are exact by construction each week); interest that is
  domain-general beyond the shared support term (P is learner-level, so c_P² .09 is a floor on value's cross-domain r);
  value from grades or stakes (K52 mechanism 2: no grade-stakes value Vg).
- **Sourced?** The shares are sized on K40 (stability), K25 (value–attainment .10–.32) and Lazarides (support ICC); the
  additive composition is **plausible-unsourced**. b_V 0, b_I .25 (test effort) rest on K42.
- **Dependent patterns:** the 14 v8f value rows, TE1/TE3, AT4, gaming (VALUE_UNITS), the gain fan.
- **Can its tests fail?** Yes: b_V .05 → 0 moved DC3 near .146 → .154 and TE1 failed at b_I .15 ([PREREGISTRATION.md](../../PREREGISTRATION.md),
  "v8f r5, step 1: result").
- Class: **sourced shares, plausible-unsourced form**. Document: page/model.html 253 lists v_i(t) as a state; nothing
  describes its parts. **Document incomplete.**

## 4. Attribution (`attribute`, world.py 2149–2172)

A softmax over ability / effort-strategy / external, read from a style per domain, mindset, the expectancy cue
sigmoid(β_d), item difficulty, the class error climate and a self-serving bias SSB .5 (Mezulis et al. 2004). Only
self-directed short practice items are attributed. A failure put down to ability: β −.02, performance-avoidance +.05,
helplessness +.3 (effort); effort or strategy: helplessness −.15; external: nothing under V8E2 (EXT_VAL off).
- **Rules out:** successes moving self-concept (an ability-attributed success should raise expectancy, Weiner); any
  attribution of graded events, tests or report grades; attribution moderating how much an outcome weighs (David's
  4 Nov note); attributions read from the learner's history beyond err_run.
- **Sourced?** Direction and SSB sourced (K4; Mezulis); every weight unsourced (§0).
- **Dependent:** AT rows, quitting (Q_AB), helplessness; in consolidation, attribution carried the most patterns
  (page/model.html 413).
- Class: **sourced phenomenon, plausible-unsourced constants, an unsourced success/failure asymmetry**.

## 5. Stub DRAFT (not in [PREREGISTRATION.md](../../PREREGISTRATION.md); not reviewed; nothing run beyond §1.3's exploration)

### SC10: the self-concept comparison structure at ages 8–10

**Problem.** The comparison map is symmetric pairs (maths↔science, verbal↔history) with one averaged far contrast. At
age 10 on tests (Guo et al. 2018, within class, 3 domains), maths↔verbal is a contrast, maths → science a contrast,
science → maths about zero, and verbal → science an assimilation. The model gives the opposite sign on three of the four
science paths and a maths↔verbal far/matching of about −.02 (Guo −.15 to −.21). The far contrast cannot be seen on
tests at any A in the grid (§1.3).

**Change, in two stages (one mechanism at a time, PROCESS rule 6).**
- **Stage A (map):** replace `FAMILY` and the averaged far term by a directed weight matrix W[d ← o], one constant per
  ordered pair with a sign class fixed from the sources before any run:
  - contrast (W > 0): maths ← verbal, verbal ← maths, science ← maths;
  - about zero (W fixed at 0): maths ← science, verbal ← science;
  - assimilation (W < 0): science ← verbal;
  - history: no age-10 source. Declared assumption, report-only: history treated as a non-core subject like science
    (contrast from maths, assimilation from verbal), and history rows never counted.
  Update: β_d += ρ[S(zs_d + σR_d) − β_d] − S·ρ Σ_o W[d ← o](zs_o − zs_d), summed over named pairs (weights per pair, so
  the domain count does not scale the contrast). ψ's broad groups follow the assimilation pairs (science with verbal)
  or ψ → 0; which one is a calibration choice on DV1 and the SC correlations below, not on a counted test. Behind a flag,
  default off, byte-identical when off.
- **Stage B (input, later item §6):** perceived standing from graded events. Stage A alone is predicted by rule 8 below
  to fail C1; it is still worth running first, because it settles the sign structure independently of the input.

**Sources are split so that what sets the map does not also score it** (adversary, §8):
- **Sets W's signs:** Guo et al. 2018 only (K53 §3.2).
- **Calibrates W's magnitude** (one common contrast magnitude a and one assimilation weight; spent seeds
  {0,1,2,3,4,9}): DV1, the maths–verbal SC correlation .15–.35 at ages 9–11 (Wan et al. 2021 meta-analysis, K14 §4.3;
  not Guo), with r(SC, pre) .35–.45, BF1, BF2, RE1 and RE4 held in band as in v8e2, and the 14 v8f value rows re-checked
  (value reads f_bach and β − f_bach). ψ's broad groups either follow the assimilation pair or ψ → 0, chosen on DV1.
- **Scores it:** the counted tests below, from Guo's paths (magnitudes, which the signs do not fix) and from the two
  elementary-school I/E studies not yet read (directions, held out).

**Counted tests (named now, never used to fit; harness test readout, latent β and observed at .85, within-class as
Guo, total reported beside; maths, verbal, science only):**
- **C1** maths↔verbal far/matching, mean of both directions: −.30 to −.10 (blind review's split band; Guo).
- **C5** DC4 re-stated, latent −.05 to +.15 (blind review; Guo for the near–far split, Wan for the level).
- **C2–C4 held out:** the directions of science's three cross paths (verbal → science positive, maths → science ≤ 0,
  science → maths about zero) scored against **Arens & Preckel (2018) and Ehm et al. (2014)**, read by a reviewer blind
  to the model after W is frozen. If neither can be obtained, C2–C4 are reported against Guo as **implementation checks,
  not evidence**, because Guo set their signs.
- **Isolation report (required, not a pass rule):** every C row computed twice, live and with β's downstream routes
  frozen (§1.3's isolation arm). The frozen run must show W's own effect on practice standing at its algebraic value
  (−W/(1 + ΣW) per pair, as A gave −.149 against −.143); the live run gives the total path the sources measure. A pass
  on the live run with no W-specific effect in the frozen run is reported as passing for the wrong reason (§13 rule 2).
- Disconfirming: C1 or C5 out of band pooled over a fresh seed set; a held-out direction wrong; a guard (RE, BF, DV1, the
  v8f value rows) out of band.
- **Caution, disclosed:** Guo is one study, with integrated science; history has no age-10 source and is never counted.
  Fresh simulation seeds test Monte Carlo robustness, not an empirical prediction; only the held-out studies make C2–C4
  more than that.

**Rule 8 feasibility (from §1.3; spent seeds at N 500, so to be redone at full size first):**
- (a) **C1 is not reachable in stage A inside a sourced grid.** In the isolation arm the formation contrast's far ratio
  on tests is positive at A .40; live, the achievement channel's maths↔verbal ratio is +.08 at .40 and +.30 at 0
  (slope ≈ −.54 a unit) and the reverse-route channel adds about −.1 to −.4, noisily. A mixed ratio of −.10 needs
  a ≈ .7 and −.21 needs a ≈ 1.1, against the registered A grid's top of .60 and the old base's A_eff 1.5, which failed
  every K14 row. **Stage A's C1 is predicted to fail, stated now.** If it passes, the isolation report decides whether
  for the right reason.
- (b) **Prediction under the exact rule:** W's science paths take their signs only after overcoming the test leakage
  (+.15 to +.20 on every cross path at a = 0; for maths → science a ratio of about +.27 against about −.54 a unit), so
  maths → science needs |W[sci ← maths]| ≈ .5 on the achievement channel alone. Computable on spent seeds before review:
  the first job.
- (c) **Guards can fire on the comparator:** BF, RE, DV1 and DC4 are computed by explore_selfconcept on the r5 stack.
- **The A-insensitivity is explained by the form, not the setting:** A multiplies a difference of practice standings
  that correlates .46–.51 with the test difference, inside a channel whose matching path on tests is half of β's, and
  the negative far rows on tests come from the reverse route. A form that could move them changes the input (stage B:
  compare graded events whose domain differences are the test's) or the general factor upstream (coupling, memory),
  not the weight.

**Relation to David's pending r5 decision (not decided here).**
- **Option 1** (r5 with all six SC rows report-only; recommended in reviews/2026-11-04-QUESTION-FOR-DAVID.md):
  **compatible.** SC10 is the "self-concept item of its own" from the next registration; C1–C5 replace the DC rows there.
  r5 is judged first, on what value changes, and SC10 stage A then recalibrates on top of the adopted v8f.
- **Option 2** (blind review's bands for r5): **compatible only as the redesign r5 waits for.** r5 fails on DC4, and SC10
  changes β, which value reads three ways, so r5's 14 value rows must be recalibrated after SC10. Two mechanisms change
  in sequence, and v8f's verdict then rests partly on SC10. Disclose that if chosen.
- **Option 3** (old bands): **incompatible.** SC10 redefines near and far, so the old DC1–DC3 rows no longer mean what
  their grade-based, five-domain bands meant, and SC10's counted tests are not those bands.
- Stage B fits David's 3 Nov "read grades" decision; stage A does not need it.

## 6. Later item (sketch only): perceived performance from graded events

The input to self-concept becomes a perceived-performance state per domain, P̂_d, fed by graded events, not by a week of
practice accuracy:
- P̂_d ← P̂_d + Σ_events w(level) · m(attribution) · (z(outcome_e) − P̂_d), with the event's own memory set by its
  permanence: a recoverable mark (practice item, a quiz with a retake) decays toward the running average; a recorded one
  (report grade) is kept as a step.
- **Level:** item < test < report grade (David, 4 Nov). **Permanence:** recoverable vs on the record. **Attribution:**
  an ability attribution raises the event's weight, effort or strategy lowers it, external near zero. Successes count.
- **Needs first:** the teacher-grade object as a world state (K52 mechanism 1: G = achievement + completion/conduct +
  leniency + noise), the grading regime as a setting (a working note not in this repository parked notes: continuous marks, terminal exam, pass/fail,
  standards-based, comments only), and a literature strand for every weight: feedback level and self-concept;
  attribution × grade feedback; Butler 1987/1988 and Koenka et al. 2021 (K52 §2.2) for grades against comments. No
  constant before that strand.
- **Counted tests it opens** (each source split as in SC10: what sets a weight never scores it): DC rows on teacher grades against the grade-based bands (Marsh et al. 2015, adolescents,
  so a later age); the instrument contrast at fixed age (|far/matching| about half on grades vs tests: Marsh, Kuyper 2014;
  Wolff & Möller 2022); K52's GT rows; Butler's low-attainer harm (sign).
- **Teacher and student standards** (a working note not in this repository parked note) enter here: a teacher's expectation shapes the grade and the
  feedback (K18 3.4), and a student–teacher standard gap would be a second input to P̂.

## 7. Next steps

1. Correct section 8's input table in out/EQUATION-AUDIT.md (effort row; recognition row; two rules; β's roles) and the
   theory document (page/model.html 259–260) to the code.
2. Commit the trace as `traces/beliefs_far_contrast.py` and rerun it at full size on spent seeds {0,1,2,3,4,9} before any
   number here is used in a stub (N 500 cross paths have an SE of about .07 per seed).
3. SC10 stage A: rule 8 (b) on spent seeds (live and isolation arm), the same-family review, and a second adversary
   pass on the revised source split, after David's r5 decision. Ask David again for Arens & Preckel (2018) and Ehm et al.
   (2014): C2–C4 are only implementation checks without them.
4. The input-generality question goes to the coupling and memory leads (interactions file).

## 8. Cross-model adversary (reviews/2026-11-03-adversary-beliefs-stub.md; openai/gpt-6-sol; advisory) and responses

The review file is dated 3 Nov because `adversary.py` stamps the UTC date; it belongs to this 4 Nov audit.

| Objection | Checked against the code | Response |
|---|---|---|
| The f_bach / β − f_bach split is an accounting identity; changing A also changes β's downstream effects, so it cannot show a causal suppressor route | Correct: f_bach is the shadow by definition (world.py 1914–1916) | **Accepted and tested.** Isolation arm added (§1.3): with every route from β to behaviour cut, the residual's association with accuracy vanishes, A gives its algebraic far ratio on practice accuracy (−.149 vs −.143), and the far ratio on tests is positive. The reverse-route reading now rests on that arm, and §1.3 item 3 is labelled an accounting of the live run |
| Cutting only V8F_CS and V8E5_QS cannot discriminate | Correct: T (w_T .76) and the attribution cue remain | Accepted; superseded by the full cut |
| "15% share" is not an explained-variance share when parts covary | r(f_bach, β − f_bach) .10–.15 in the trace | Stated in §1.3: close to additive, not causal |
| "Equal mix" needs matching-path weights | Weights were the channel matching paths in β-SD units | Made explicit (.25 and .24) |
| `ok` requires all four subjects' practice for any update | Confirmed (world.py 1906) | Added to rules-out; frequency not measured |
| Fixed point ties own weight to cross weights (rows sum to S) | Confirmed algebraically | Added; it is the I/E parameterisation (Wolff & Möller 2022), so a sourced restriction |
| A zero W entry is a zero direct update, not a zero observed path | Correct (leakage +.15 to +.20) | That is why C4 is a held-out direction and the isolation report is required |
| Guo sets W's signs and scores C2–C4: weakly testable | Correct | **Accepted.** Sources split: Guo sets signs; DV1 (Wan) calibrates magnitude; C2–C4 scored on held-out elementary studies or demoted to implementation checks; C1 and C5 are magnitudes the signs do not fix |
| Residual covariance cannot be directional or negative | Correct (√ weights, world.py 606–609) | Recorded as a restriction; no source asks for a directional residual at this age, so not changed |
| Validate on independent children: longitudinal change after subject-specific feedback | Outside the simulator | Recorded as the evidence that would settle the map; the closest the repository can do now is the held-out studies. Belongs with stage B (feedback events) |
