# P8_pre_post_dis form triage (5 Nov 2026, PLAYBOOK 5e and PROCESS 34; audit on record: traces/audit_C2_P8.md)

The miss: flight 1 candidate f1 reads P8_pre_post_dis [sealed] (base [sealed]), pooled spent seeds 0-4, against the blind
reliability-matched band [.872, .922] (grades 3-5 rows [.890, .922]; reviews/2026-11-05-blind-band-P8.yaml). The audit
(PROCESS 28) found levels 1-4 clean and named a lead: latent r(pre, gain) +.81, so gains rise with prior level. Its
second suspect: the model has no occasion error.

Read for this: CLAUDE.md; PLAYBOOK 1, 4.4, 5d, 5e; PROCESS 25, 27, 28, 34, 35; the audit and its script;
mechanisms.yaml `coupling`; world.py `World.limit`, `lessons`, `rate`, `attempt`'s practice gain, `school_day`'s
intrinsic growth, `test_score`; patterns.py's P8 harness and `parallel_rel`; out/FAN-ABLATION.md (older world,
seed 0); README v7a/v7a2; K21 and K48; the P8 band file. Nothing under any of the programme's private research folders; no
corpus; held-out AT4_r is never computed or read (no patterns.py run here; the light run below computes only the keys
named). P8_pre_gain (held-out, hazy, report-only) is not computed either.

## Rules, written before any run or rig computation below (05:01 MST)

**Rig 0 (arithmetic, no simulated learner).** True-score two-wave stability with pre SD 1, gain SD g and r(pre, gain)
rho is r = (1 + rho g) / sqrt(1 + g^2 + 2 rho g). For an occasion share o of each sitting's (true + occasion) variance,
the disattenuated statistic the harness and the band both compute (divisor: one-sitting reliability, which counts
occasion state as true score) is r (1 - o). Inputs are the literature's, not the model's: rho in [-.16, +.20] (MAP
grades 3-5 true-score .00 to +.20, Little et al. grades 3-5 -.16 to +.16; K21 1.2, 1.5), g in [.25, .45] (MAP: true
gain SD from the printed gain SD 6.2-6.9 at gain reliability .45-.56, over fall SD; K21 1.2; a judgement range around
the derived ~.33). Rule: if no (rho, g) in that box reaches the band with o = 0, the band is **unreachable by gain terms
alone at literature-consistent gains**, and any gain-term candidate that reaches it does so outside the literature
(right number, wrong reason); this is a rig-0 "unreachable band" finding, which rig 0 may decide (5e). Reported, not
deciding: the o that maps the box centre into the band.

**Rig 0 (balsa signs).** `balsa.py --screen` on each candidate below. It may decide only a structural zero, an
impossible held-out sign, equivalence or an unidentifiable combination. Pass rule: no held-out target (C1, C2, IL1_d1,
P8 keys) becomes impossible.

**Rig 1.** A phase block isolating the gain terms exists only if windtunnel_block.BLOCKS names one (lessons(),
attempt's practice gain, school_day's intrinsic growth or World.limit). If none does, rig 1 is recorded "no isolated
test possible" and the candidates fly flagged.

**Candidates (default-off switches in world.py, byte-identical off, registered in constants.yaml).**
- **K1 OCC_SD** (observation form; the audit's second suspect): each sitting shifts every item's logit by OCC_SD z, z
  ~ N(0, 1) per learner, per calendar day and per domain, from its own stream, so two forms in one sitting
  (`parallel_rel`) share it and the pre and post sittings do not. Screen size, fixed now: **OCC_SD = 0.3 logits**, from
  an occasion share of about .05 against the simulator's ability SD 1.28 (OBS_ABILITY_SD): 1.28 sqrt(.05/.95) = .29.
  The .05 is the upper end MAP itself allows: fall-winter alternate-form r .90-.91 over marginal reliability .96 is
  .94-.95 (K48 1.7), and that ratio also holds three months of true change, so occasion share <= ~.05-.06.
  Prior P(f1 + K1 reads P8_pre_post_dis inside [[sealed], [sealed]], seeds 0-1 pooled, N = 500): **[sealed]**.
- **K2 CURRIC_LESSON + RATE_COMMON** (gain form; K21 stage 1): a lesson teaches toward the component's curriculum
  target T (its population-mean limit), gain = G_LESSON mean(rate) max(0, 1 - theta/T) (prep and the learner's own rate
  leave the lesson); RATE_COMMON sets rate() to its population mean everywhere (K21 3.1: per-opportunity rates barely
  differ). Prior P(in band): **[sealed]** (the older-world fan ablation's curric+rate arm took observed P8_pre_post [sealed] to
  .863, about -.04; the rig-0 arithmetic predicts that only a fan-close or wide-gain world reaches the band).

**Rig 2 (scale model, N = 500, spent seeds 0 and 1, at most 3 cores).** Light run of the main world (as
traces/audit_C2_P8.py: school days, the summer decay, P8's instruments and parallel_rel as patterns.main calls them,
the iAFM fit on the main log) under f1's switches plus HARNESS_P8REL, for arms f1, f1+K1, f1+K2. Reported per arm:
P8_pre_post_dis, rel_pre, rel_post; latent r(pre, gain) and gain SD / pre SD on components 0-4 on both the theta scale
and the response scale A(theta) = [sealed] log(theta/[sealed]); C2's IAFM_delta and C1's IAFM_theta (reach check).
- A candidate **passes rig 2** if its pooled P8_pre_post_dis is inside [[sealed], [sealed]] (the one-SD margin rule needs more than
  two seeds, so it is applied at rig 3; the two-seed SD is reported), AND it does not take C2's IAFM_delta further from its band by more than [sealed] or C1's IAFM_theta above [sealed].
- **Right-reason check (K2 only):** its latent r(pre, gain) on the A scale must lie in K48's latent range [-.46, +.50];
  outside it, K2 is recorded as reaching the band for the wrong reason.
- A candidate **retires at rig 2** if it moves P8_pre_post_dis by less than a third of the gap to the band centre
  (.959 - .897: under .021), or overshoots below .872.
- Whatever the outcome, nothing is adopted here: a pass goes to rig 3 (full model, all patterns, harm) by the main
  session. Defaults are not changed.

**Precheck (PROCESS 34 (1)).** Before rig 2, `precheck.py --candidate` for each arm with rows P8_pre_post_dis,
IAFM_delta_positive, IAFM_theta_below_mastery. C2 already fails on existing runs and is unreachable by K1 (practice
logs are not test sittings), so a GO is known impossible for any candidate here: the rig-2 runs are screens of P8, not
GO passes, and say so.

## Results

### 1. Literature (targeted; PROCESS 25 is no longer the default)

The repo already holds the targeted search: K21 (prior level and gains, §1.2-1.6) and K48 (status-growth by window,
§1, with its blind review's corrections). Two fresh web searches (MAP within-year growth, Kuhfeld & Soland 2021,
JREE 14(1); "initial status" x one-year growth, grades 3-5) found nothing newer that prints the estimand.
- **No source prints a latent one-school-year intercept-growth correlation for maths at ages 8-11 with an interval**
  (K48's GAP stands). Kuhfeld & Soland (EdWorkingPaper ai20-214) model within-year curvature on MAP and report no
  intercept-slope correlation (text read).
- Closest points: MAP Growth norms (Thum & Kuhfeld 2020), true-score r(fall, fall-spring gain) **G3 .00, G4 +.14, G5
  +.20**, derived by K21 from the conditional-growth tables and the printed CSEM (no interval; observed -.13, -.02,
  +.03). ECLS-K (von Hippel et al. 2018) latent school-year r, first grade -.04 and -.31, second grade -.22 (AGE).
  Little et al. 2021, grades 3-5 intercept-slope -.16 to +.16 (ns, multi-year). Pfost et al. 2014 (reading, precise
  measures) -.079 (k = 5, ns). Latent multi-year range across samples -.58 to +.50 (K48 corrected).
- **Proposed new held-out clause (not graded here; needs two blind grades, PLAYBOOK 4.4):** "In school maths at grades
  3-5, the measurement-corrected correlation between fall status and fall-to-spring gain is near zero (MAP norms
  derived .00 to +.20), not strongly positive." Statistic: latent r(pre, year gain) on the response scale. Its
  evidence will likely grade soft or hazy (ID: a derived, not printed, true-score value; no interval); it is useful
  mainly as a right-reason check on any gain-term change, and its band must be set by an agent who has read no model
  value (I have).

### 2. Rig 0

**Arithmetic (rule above; `traces/p8_form_triage.py --rig0`, out `p8_form_triage/rig0.json`).** Over the literature
box rho [-.16, +.20] x g [.25, .45], true-score stability runs **.902 to .974**; the centre (rho .05, g .33) is
**.951**. Nine of the 50 grid cells reach the band, all at g >= .40 (wide gains) and mostly fan-close rho. So by the
written rule the band is not strictly unreachable by gain terms, but **a world with the literature's central gains
has true one-year stability about .95, above the band**: the band is reached at the centre only with an occasion
share o of .031 (upper edge) to .083 (lower edge), .057 at mid-band. At the model's own gain spread (g .665), the
band needs rho between +.23 and +.52 (mid +.38) against its +.81.
- **Reading.** The real world's band value (.87-.92) is itself what one expects from MAP's true-score stability (about
  .95) once occasion state is left in: the band's divisor (one-sitting marginal reliability) counts occasion state as
  true score, exactly as the harness's `parallel_rel` does. The model has no occasion state, so its value is pure
  true-score stability.
- **Direction check on the audit (CLAUDE.md: check the direction).** traces/audit_C2_P8.md, level 1, says the
  occasion-error mismatch "makes the miss, if anything, an understatement". It is the other way: occasion error lowers
  the source's r and is not removed by its divisor, while the model has none, so the mismatch **inflates** the model's
  value relative to the band and the miss is partly a missing observation form, not a gain form. This does not
  reopen levels 1-4 (the band is the source's estimand, and the harness computes it correctly); it re-ranks the form
  suspects: occasion state first, gain fan second.

**Balsa signs (`balsa.py --screen`, out `p8_form_triage/balsa-K1.json`, `balsa-K2.json`).** K1 (two independent
occasion nodes into pre and post): no target's sign changes and no held-out target becomes impossible; the screen's
own verdict reads "RETIRE: observationally equivalent", because K1 is magnitude-only on a statistic whose base sign is
'?' (P8_pre_post, P8_pre_gain, IL1_d1 all '?'). That is the rig's listed failure region (a magnitude change), not a
retirement under 5e (no structural zero, no unreachable band, no rival already carried); by the pre-stated pass rule K1
passes to rig 1. K2: see below.

### 3. Rig 1

`windtunnel_block.BLOCKS` holds B08 (spacing), B07 (chunking/transfer span) and B48 (interleaving). None isolates
`lessons()`, attempt's practice gain, intrinsic growth or `World.limit`, and P8's block (knowledge growth and
retention) has `harness: none` in mechanisms.yaml. **No isolated test possible**: both candidates fly flagged
to rig 2.

K2 balsa: same shape as K1. No sign changes, no held-out target becomes impossible (C1, C2, IL1_d1 and the P8 keys
included). The screen calls it Markov-equivalent to the current form and to the carried rivals curriculum-ceiling,
rate-only and common-cause (magnitude only). So K2 differs from K21's curriculum-ceiling rival only in size, and no
sign test on data can separate them. It passes on to rig 1 under the pre-stated rule.
- **IL1 and the C1/C2 directions:** neither candidate makes them impossible. K1 adds test noise and never touches the
  practice logs, so the iAFM keys cannot see it. K2 keeps the mean rate, so C2's delta stays positive (no structural
  zero), and C1's band (-inf, .718) is open on the side K2 could move it.

### 4. Precheck (PROCESS 34; `p8_form_triage/precheck-OCC_SD.json`, `precheck-CURRIC.json`)

Both candidates PASS once the fix is declared (`--fixes P8_pre_post_dis`, with a run reason). BASE-FAIL notice
names C2 (base-f1 .043, -18 SD). Neither candidate aims at C2, so these runs are screens of P8, not GO passes.

### 5. Rig 2: scale model, N = 500, spent seeds 0 and 1 (`p8_form_triage/{f1,k1,k2}-seed{0,1}.json`, `run.sh`)

Byte-identity with the switches off: 200 school days at N = 200, seed 0, before vs after the edit. theta, two test
scores and the main stream's state hash are identical (...).

| arm | P8_pre_post_dis (mean, SD) | rel pre / post | latent r(pre, gain), theta / A scale | gain SD / pre SD, theta / A | IAFM_delta (C2) | IAFM_theta (C1) |
|---|---|---|---|---|---|---|
| f1 | .953 (.003) | .833 / .888 | +.72 / +.57 | .47 / .25 | .046 | -.629 |
| f1 + K1 (OCC_SD .3) | **.902 (.014)** | .847 / .887 | +.72 / +.57 (unchanged) | .47 / .25 | .046 | -.629 |
| f1 + K2 (CURRIC + RATE_COMMON) | .926 (.016) | **.711 / .758** | +.50 / **+.20** | .34 / .26 | .050 | -.619 |

The light run at N = 500 reads f1 at .953, against .959 for the full-size scored f1 (seeds 0-4).
- **K1 passes rig 2** under the pre-stated rule. It is in band (.902, 1.4 two-seed SDs inside .922) and leaves C1 and
  C2 untouched. Prior P(in band) .55, observed: in band. It brings P8 into band without touching any gain, which is
  what the rig-0 arithmetic predicted (an occasion share near .05). It does not change the model's fan: latent
  r(pre, gain) stays +.57 on the response scale, well above the MAP-derived .00 to +.20.
- **K2 neither passes nor retires.** It moves P8 by .027 (the retire bar was under .021) but stops .004 above the
  edge. Its right-reason check holds: latent r(pre, gain) on the A scale is +.20, inside K48's range and at the MAP
  value. Prior P(in band) .35, observed: not in band. Its side effect is large. With rates common, ability spread
  narrows and the one-sitting reliability of the 40-item test falls from .83-.89 to .71-.76. Every test-read row
  would move, so this is a harm question for rig 3 and not a P8 question.
- **Scale note.** The audit's +.81 is on the theta scale. Tests read A(theta) = 1.6 log(theta/.6), on which f1's fan
  is +.57. It is still strongly positive, so the lead stands, smaller.

### 6. What this means and what goes on

- The P8 miss is mainly a **missing observation form, occasion state**. The model's true-score stability (.95-.97) is
  about what MAP's own growth norms imply for real learners (rig 0: about .95 at the literature's gains). The band
  sits lower because MAP's r keeps occasion error and its divisor does not remove it. The audit's line calling this
  mismatch an understatement has the direction reversed (section 2).
- The **gain fan is a separate, real mismatch** (latent +.57 on the response scale against about 0 to +.2). It does
  not decide P8: fixing it alone overshoots unless gains also narrow (rig 0: at the model's gain spread the band needs
  rho +.23 to +.52). K2 is the right-reason form for the fan, but its reliability side effect has to be fixed before
  it can be screened fairly. A RATE_COMMON that keeps the ability spread (for example, rate removed from practice only)
  would be the next form to try. It is not run here (limit two candidates).
- **To rig 3 (main session):** f1 + OCC_SD .3 on spent seeds 0-4 at full size, all patterns. Watch every test-read
  row, P13 summer loss, IL1_d1 (test noise lowers d), the two-day retest and ST4. The v7a2 test-day state of a
  similar size cut the retest to .88-.89. OCC_SD's size is a judgement (an occasion share of .05 from MAP fall-winter
  over marginal reliability) and needs a source before adoption. The literature task: a short-interval (days to
  weeks) alternate-form retest for a grades 3-5 maths CAT, to size the occasion share.
- **New held-out clause proposed** (section 1). It needs two blind grades, and its band must come from an agent who
  has read no model value.
- Defaults unchanged. All three switches are default-off and NOT REGISTERED in constants.yaml.

Bears on: P8_pre_post, flight-1
