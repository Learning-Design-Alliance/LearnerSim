# Ruling on the 22 mapping-fill flags (blind target-fix review)

claude/unspecified, 4 Nov 2026. Not committed. Scope: the 22 entries in `reviews/mapping-fill/FLAGS.yaml` (21 keys;
LC_rho carries two flags). Nothing in `targets.yaml` or code was edited. Every action below is a proposal for the
orchestrator to stage (PLAYBOOK §3, TARGET/HARNESS FIX → STAGED), and goes to the adversary as usual.

## What was read
- PLAYBOOK.md §1, §4; CLAUDE.md (model-coded constructs); `targets.yaml` entries for the 21 keys; FLAGS.yaml and
  batch files A–D (headers and flag sections, the flagged entries); `targets.py` STAGED_OFF_AGE_1/2.
- Harness code: `patterns.py` d1_item_difficulty (l.429-443), v6b_end (l.1139-1151), at5_mindset (l.1154-1170),
  lc_levels (l.975-991) and the LC pass rule (l.2329), m4_help_network (l.768-783), p10_chunks (l.348-377),
  n2_board (l.897-912), the year-1 snapshot (l.2190) and its year-2 use (l.2016); `world.py` l.1795-1813, 967-969.
- PREREGISTRATION.md target tables only (l.10-24, 84-88, 180-190, 205-218, 238-246).
- the difficulty-sources study (result lines 30-50, human-reference lines 315-372) and
  `xes_sources.py` RATERS; `a separate study` headline table; `a separate study
  README.md` M3 table. These are real-data results, not simulator output.
- `out/audit/target-ages.md` row D1 only.

**Blindness disclosure.** No file under `out/` except `out/audit/target-ages.md` was opened. Allowed files quote some
simulator values and I saw them: FLAGS.yaml (LC "+.145"), batch D's header (P7 "1.04-1.11", P8 ".82-.85", H1/K21
figures), and a grep over PREREGISTRATION.md that returned four result-section lines (P2, value SD). No ruling below
uses them; every ruling rests on the source's own numbers and on the code.

## Sources checked online (4 Nov 2026)
All 20 DOIs resolve at api.crossref.org with title and first author matching (Fritz 2023, Yeager 2019, Sisk 2018,
van Rijsewijk 2018, Sala & Gobet 2017 and 2016, Simonsmeier 2021/22, Kibble & Johnson 2011, Bursztyn & Jensen 2015,
van der Maas & Molenaar 1992, diSessa 2004, Rodriguez 2003, Feng 2009, Gentner 2003, Rohrer 2015, Burnette 2013,
Koedinger 2012, Bao & Redish 2006, Brunmair & Richter 2019, Taylor & Rohrer 2010 [10.1002/acp.1598]).

| Source | Read level here | Where |
|---|---|---|
| Fritz et al. 2023 | FULL (Tables 4, 5; moderator text; Discussion) | Freiburg repository PDF |
| Yeager et al. 2019 | FULL (Results) | Europe PMC PMC6786290 |
| van Rijsewijk et al. 2018 | FULL (Results, Table 1) | Europe PMC PMC6300215 |
| Sala & Gobet 2017 | FULL (Experimental studies, Table 1) | Europe PMC PMC5724589 |
| Feng, Heffernan & Koedinger 2009 | FULL (§4.3-4.4, Tables 2, 4, 6) | CMU figshare preprint 6469778 |
| van der Maas & Molenaar 1992 | FULL for p. 401 (page image) | UvA repository scan |
| Bao & Redish (arXiv physics/0207069) | FULL pp. 5-6 | arXiv |
| Gentner et al. 2003 | FULL (Exp. 2 Results) | Gentner lab PDF |
| Kibble & Johnson 2011; Bursztyn & Jensen 2015; diSessa 2004; Rodriguez 2003; Rohrer 2015; Taylor & Rohrer 2010; Burnette 2013; Simonsmeier 2021 | ABSTRACT | OpenAlex |
| Simonsmeier 2021 Table 2 (rAG) | not re-reached (Trier handle dead); rests on batch D's FULL read | — |

## Rulings, in order of consequence

"Counted" = held-out and not provisional, so a registration with the registry on counts it today. "Wait" = whether it
can wait for the next registration (nothing is applied mid-line in any case); "must" = it should be in that
registration, not a later one.

| # | Key | Ruling | Action | Wait? | Held-out row changes? |
|---|---|---|---|---|---|
| 1 | D1_trap (counted) | CONFIRMED | REMOVE-AS-TARGET | must; report now that it does not count | yes: held-out → diagnostic; D1's "trap ≥ 2 × interactivity" rule falls with it |
| 2 | D1_interactivity (counted) | CONFIRMED (both parts) | REMOVE-AS-TARGET | must | yes: held-out → diagnostic |
| 3 | P7_level_ratio (counted) | CONFIRMED | REPORT-ONLY; compute a level-only target from data (§[sealed]) | must | yes: held-out → diagnostic |
| 4 | Z3_increase (counted) | CONFIRMED, and the source prints the matching model | RE-STATE | must | band changes; role stays held-out |
| 5 | P8_pre_gain (counted) | CONFIRMED | HARNESS-FIX (normalised gain) | must | statistic changes; band and role stay |
| 6 | G4_map | CONFIRMED (point estimate outside; interval overlaps) | RE-STATE | yes | band changes; role stays |
| 7 | AT5_d | CONFIRMED | DOSE-FIX | yes | no |
| 8 | AT3_quit | CONFIRMED (AT1 part not) | HARNESS-FIX | yes | no |
| 9 | LC_rho (flag 2) (counted) | CONFIRMED, already approved | HARNESS-FIX (HARNESS_1104 = 1) | must | statistic changes; staged sign band (0, ∞) |
| 10 | P3_d10 | CONFIRMED | RE-STATE | yes | band changes; role stays |
| 11 | P10_spurt | CONFIRMED | REPORT-ONLY | yes | yes: held-out → diagnostic |
| 12 | P10_var_ratio | CONFIRMED | REPORT-ONLY | yes | yes: held-out → diagnostic |
| 13 | N2_bottom | CONFIRMED | REPORT-ONLY (conflicts with "stands") | yes; needs the orchestrator | yes: held-out → diagnostic |
| 14 | IL1_d1 | CONFIRMED | SIGN-ONLY | yes | band → (0, ∞); role stays |
| 15 | M4_density | CONFIRMED | REPORT-ONLY | yes | yes: held-out → diagnostic |
| 16 | LA_r | CONFIRMED | RE-STATE from Rodriguez's printed table (blocked on a full-text read) | yes | band may change; provisional meanwhile |
| 17 | KPg_gap | CONFIRMED | SIGN-ONLY | yes | band → (0, ∞); role stays |
| 18 | LF_rt | CONFIRMED | SIGN-ONLY | yes | band → (−∞, 0); role stays |
| 19 | G4_wa (counted) | CONFIRMED (minor) | SIGN-ONLY | yes | band → (0, ∞); role stays |
| 20 | KPa_intuitive | CONFIRMED in part (not "lenient") | RE-STATE floor | yes | floor [sealed] → [sealed]; role stays |
| 21 | LC_rho (flag 1) | CONFIRMED, already corrected in the LC/Z1 review | none further | — | no |
| 22 | TF_ratio | CONFIRMED, already staged (sign-only) | none further | — | no (already staged) |

## Evidence per flag

### 1-[sealed] D1_trap, D1_interactivity: REMOVE-AS-TARGET
- `xes_sources.py` l.117: `RATERS = ["google/gemini-3.8-flash", "deepseek/deepseek-v4.1-flash"]`. Both
  "misconception" and "interactivity" are 1-5 model ratings (family Spearman .63 and .81). The difficulty-sources
  README has no human reference sample for any rated dimension (l.322, l.350: "a human reference sample is still owed
  before any use as a predictor"; the only human-validated object there is the CCSS map, l.358, which is not these
  dimensions).
- CLAUDE.md: a model-coded construct with no independent reference "may not be used as a predictor, target or gate
  in a later study". The values +0.22 and +0.08 are coefficients on exactly those constructs (README l.36-43), so the
  band rests on an unvalidated code. This is a standing rule, not a band judgement.
- Second part of the D1_interactivity flag also holds: the source is an 18-feature ridge partial with correlated
  rated controls; the harness is a 3-regressor OLS on an error-free (size + item_ext) regressor (patterns.py l.439-441).
  Different estimands. Moot once removed.
- The catalogue error is real (`out/audit/target-ages.md` l.35 says "this programme, Eedi"; the README is XES3G5M);
  targets.yaml already says "Not Eedi".
- Not affected: D1_mc. Multiple-choice is a surface feature, not a model rating; it carries no band in the
  registration and can stay reported.
- Route back: a human-coded reference sample (one coder blind to the models) on the misconception and interactivity
  ratings, with agreement stated; then re-derive. Until then, diagnostic.

### [sealed] P7_level_ratio: REPORT-ONLY, then a computed target
- The band [.55, .85] comes from M3's coupled state and grey-box's frozen full state. The harness's only feature is a
  windowed level against an item-offset baseline (targets.yaml mapping; patterns.py l.302-345).
- What the sources say about the level alone, checked in the READMEs: grey-box "M1 (g) over M0" gains H1 → H3
  ASSISTments +.0201 → +.0381, XES3G5M +.0354 → +.0396, Eedi +.0380 → +.0663 (ratios 1.90, 1.12, 1.74, derived;
  different attempt sets per horizon); graph-state "C2's gain over C0 grows with the gap" (XES3G5M +.025 → +.044).
  dynamic-level reads STATIC LEVEL ADEQUATE where answerable. None of these is near .55-.85.
- But none is the harness's estimand either: each is the level's increment over a skill-local engine that itself goes
  stale, so it is not a source for a ratio over an item-offset baseline. No published number bounds the harness's
  statistic, so neither the current band nor a re-stated one can be derived. Report-only now; a §4.2 computed target
  (the harness's ratio, computed on XES3G5M and Eedi with the same item-offset baseline, windows and lags) for a later
  registration. P7(a) is unaffected.

### [sealed] Z3_increase: RE-STATE
- Feng et al. 2009 print the matching model. Besides lean (IRT proficiency) and mixed, they fit a **help model**: IRT
  proficiency plus hint metrics (Hint_Request_Count, Avg_Hint_Request, Bottom_Out_Hint_Count, Avg_Bottom_Hint
  entered stepwise). Table 2 (2004-05, n 391): lean .733, help .765; Table 6 (2005-06, n 616): lean .784, help .818.
  Increments .032 and .034 (derived). Correlations are of leave-one-out adjusted predictions (footnote 11). Lean vs
  help is reliably different in both years (paired t on absolute deviations, p = .031 and p < .001).
- The harness adds hint share and bottom-out share to a correctness baseline: the help model, not the mixed model
  (.733 → .841, which adds scaffold correctness, time and attempts). The current band .03-.15 has its lower edge on
  the matching source value, so a correct model fails it about half the time.
- Proposed: target value .033 (mean of .032 and .034, unrounded inputs .765 − .733 and .818 − .784); band (0.00,
  0.07): lower edge from the direction, reliable in both years; upper edge about twice the larger increment,
  **declared judgement** (Feng print no interval). Correct the registration text ("hint rate and attempts per item")
  to "hint rate and bottom-out rate". Residual mismatches to declare: the source's baseline is difficulty-adjusted IRT
  proficiency, not raw share correct; in-sample OLS vs leave-one-out (small at N 1,500 with 3 predictors).

### [sealed] P8_pre_gain: HARNESS-FIX
- Harness: `corr(pre, post − pre)` = absolute gain (AG). Registered value −.06 and band (−.25, .10) are the
  normalised-gain mean rNG −.059 [−.150, .034] (abstract confirms rNG −.059 and PI [−.688, .621]). Batch D reports
  rAG −.263 [−.370, −.149] from Table 2 (I could not re-reach the manuscript; SECONDARY for me). The registration's
  statistic text itself says "r(pre, post − pre)", so the registration is internally inconsistent.
- Fix: compute rNG as the source defines it, NG = (post − pre)/(max − pre) with max = 1 on proportion correct,
  dropping learners with pre = 1 (state the count); keep AG reported. Band unchanged. Alternative if the harness is
  kept: re-state to the rAG interval (−.37, −.15); I prefer the fix because the band's source and the pattern's claim
  are about NG. Declared either way: pre and post forms draw from different content pools.

### [sealed] G4_map: RE-STATE
- Fritz et al. 2023 Table 5 (p. 24): primary r −.019 [−.158, .121], n = 2 effect sizes, from one study
  (Mendoza-Nápoles 2022; Discussion), significantly different from secondary (−.213) but not from tertiary (−.128) (moderator
  text). That study's dishonesty items are PALS items whose authors report low internal consistency below Grade 4. The authors themselves say mastery-goal associations "might not hold true for all ages".
- Correction to the flag: the point estimate is outside the band; the interval overlaps it on (−.158, −.06).
- Proposed: band (−.16, .12), the Table 5 primary 95% CI, rounded once from the printed values; type constant
  (a null-centred band); disclosed as one study, two effect sizes. The present band reproduces the older strata.

### [sealed] AT5_d: DOSE-FIX
- Yeager et al. 2019 Results: among lower achievers the intervention moved self-reported fixed-mindset beliefs by
  B −0.38, "standardized mean difference effect size of 0.33" (n 5,650), measured at the end of the second session;
  GPA effects .11 (lower achievers) and .01 (higher). The harness adds 1.0 latent SD to everyone (patterns.py l.1162).
- Fix: `b.mindset[treat] += 0.33`. 0.33 is an observed-scale change; the latent change is 0.33/√(reliability), and the
  mindset measure's reliability is not in the main text, so 0.33 is a lower bound; declare. Band unchanged.

### [sealed] AT3_quit: HARNESS-FIX
- Registration l.217 says year 2. `quit_days`/`prac_days` are zeroed once (world.py l.968-969) and accumulate every
  day (l.1810, 1813), so patterns.py l.1146 pools both years.
- Fix: quit_rate = (quit_days[:, MATHS] − quit_y1) / max(prac_days[:, MATHS] − prac_y1, 1), using the day-180
  snapshot already stored at patterns.py l.2190 and already used this way at l.2016; pass the snapshot to v6b_end.
- Not confirmed for AT1: the AT1 registration row names no period, so cumulative attributions are not a mismatch.

### [sealed] LC_rho (flag 2): HARNESS-FIX, already approved
- l.2329 reads LC_rho unless HARNESS_1104; LC_rho's level 0 is the MC format (lc_levels comment l.983), so it measures
  format as well as level. The next registration sets HARNESS_1104 = 1 (LC_rho_cr_mid) with the staged sign band.
  Note for that registration: Kibble's own ρ is not significant (abstract: ρ −0.09, P 0.14, 300 items); in the
  harness direction about +.09 with a 95% interval of about −.02 to +.20 (derived, SE ≈ 1/√297). The sign therefore
  rests on Ilhan et al. 2020 (Grade 4; not read here), not on Kibble.

### [sealed] P3_d10: RE-STATE
- Sala & Gobet 2017 (PMC5724589): "the chess interventions included only one study with an active control group (with
  minimal effects: 0.10 SD)"; active-control music 0.03 [−0.07, 0.12] k 54 and WM 0.05 [−0.05, 0.15] k 40; chess
  overall 0.34 [0.24, 0.44] mostly passive. The 0.03-0.05 cited in the registration are music and WM.
- Proposed: band (−.07, .15), the union of the two printed active-control 95% CIs (lower −.07 music, upper .15 WM),
  declared as a transfer across training families; the single active-control chess study (.10) lies inside. The
  10-week duration is the harness's design, not a source quantity; declare.

### 11-[sealed] P10_spurt, P10_var_ratio: REPORT-ONLY
- p. 401 (page image): anomalous variance is "large increases in the variance of behavioral variables near a
  catastrophe"; "Another important distinction is that between a sudden jump and a developmental acceleration ...
  It may be hard to differentiate between these two kinds of developmental changes on the basis of noisy data." No
  size, window or ratio anywhere in pp. 400-401.
- An after-minus-before accuracy difference is positive for any learner who is improving, and a ratio of daily
  accuracy variances moves with p(1 − p) and with attempt counts, so neither the thresholds nor the signs separate a
  catastrophe from smooth learning (both rows already move under 0 of 19 ablations). A sign-only version would not be
  a test. Diagnostic; a real test would need a flag the paper names (bimodality, or variance in excess of binomial
  expectation), which is a design item, not a fix.

### [sealed] N2_bottom: REPORT-ONLY
- Abstract: "poor performing students improved slightly"; no SE; the outcome and the definition of poor performers are
  in tables nobody has read. The −.05 floor is not a source number; a sign test is not supported either, because
  "slightly" may not differ from zero.
- The harness also restricts to classes above the median hide norm (patterns.py l.907-911): it selects on the latent
  the source hypothesises. overruled the batch's report-only on an age argument (a pro-effort norm at Grade 4),
  which does not apply inside high-hide classes. This conflicts with a staged decision, so it goes back to the
  orchestrator. Cheapest unblock: read the QJE leaderboard table; if the low-performer gain is significant, stage
  SIGN-ONLY (> 0) computed over all classes.

### [sealed] IL1_d1: SIGN-ONLY
- Rohrer 2015 abstract: Grade 7, 3 months of practice, then a review, ds 0.42 (1 day) and 0.79 (30 days). Taylor &
  Rohrer 2010 abstract: children, four kinds of maths problem, spacing fixed, interleaving "doubled scores on a test
  given one day later" (the d 1.21 and its interval are from K49, not read here). The harness runs one session of
  chess and typing components between learners. The size does not transfer; the sign holds in every source,
  including the on-age one. Band (0, ∞); IL1's other two parts unchanged. Minor harness note: the d denominator
  is the SD over both arms, which shrinks d by about √(1 + d²/4) relative to a pooled within-arm SD; use the latter.

### [sealed] M4_density: REPORT-ONLY
- PLOS ONE 2018 Results and Table 1: "The density in classrooms ranged from .03 to .29, with an average of .12
  (SD = .04)", 54 classrooms. The band is the min-max of single classrooms; the harness's statistic is the mean over
  classes (patterns.py l.778-781), whose source uncertainty is about ±.01 (.04/√54, derived).
- The tight mean band would be an instrument test: the harness makes a tie from any single help event over half a
  year, so its density grows with the observation window, which neither the nominations nor the Grades 5-6 source
  have. No source number bounds that statistic. Diagnostic until the harness defines a nomination-like tie (for
  example a helper named by repeated help); then re-state as a distribution target (mean .12, between-class SD .04).
  This conflicts with "stands"; the orchestrator decides.

### [sealed] LA_r: RE-STATE from the printed table
- Abstract only says the stem-equivalent mean correlation "approaches unity"; no number. I could not reach the full
  text. Re-state from Rodriguez's printed stem-equivalent estimate and interval once read; the row is provisional
  meanwhile and moves under 0 of 19 ablations, so nothing counts on it.

### [sealed] KPg_gap: SIGN-ONLY
- diSessa et al. 2004 abstract: subjects "changed answers systematically based on these features"; "Students' ideas
  are not random and chaotic; but neither are they ... strongly systematic." Direction (within-framing agreement
  above across-framing) is supported; the .15 is judgement (registration l.244 says so). Band (0, ∞).

### [sealed] LF_rt: SIGN-ONLY
- The only source named is KLI's statement that fluency-building continues after accuracy is reached (SECONDARY via
  K3 §5.1); no quantity. Band (−∞, 0). If a size is wanted later, it needs a cited speed-up study, not KLI.

### [sealed] G4_wa: SIGN-ONLY (minor)
- Fritz Table 4: work-avoidance r .190 [.015, .354], PI [−.246, .562], 6 effect sizes, 3 studies, levels not given in
  the main text. The band .08-.30 is narrower than the source's own CI, and a latent predictor would read above an
  uncorrected r. The CI excludes zero; nothing else about the size transfers. Band (0, ∞).

### [sealed] KPa_intuitive: RE-STATE floor (minor)
- Bao & Redish pp. 5-6 confirmed: 54% correct, 36% the intuitive elevator answer, so 36/46 = .78 of errors (derived).
- The flag's "lenient" does not hold: with N 28 (Redish 2003 via K16) about 13 errors, the Wilson 95% interval for
  about 10 of 13 is roughly [.50, .92] (derived), so .60 sits inside the source's own uncertainty. Proposed floor
  .50 ("most everyday errors are the intuitive answer"), the derived lower bound; the pooling-over-items mismatch
  stays declared (staged disclosed transfer).

### [sealed] LC_rho (flag 1): no further action
- Kibble abstract: ρ −0.09 between cognitive level and actual student **scores**; harness ρ is with difficulty
  (−logit p). The flag is right, and the LC/Z1 review already carries a dated correction (its §"Correction, 4 Nov
  2026"). Carry the corrected disclosure, not (b) as first written.

### [sealed] TF_ratio: no further action
- Gentner et al. 2003 Exp. 2: 48% vs 19% of participants transferred, χ²(1, N = 128) = 11.85, a binary per-person
  outcome in one session; the harness ratio is of mean item accuracy after 5 days. Already staged sign-only.

## The three most consequential
1. **D1 (both rows) must stop counting.** The band is a coefficient on a model-rated construct with no human reference,
   which CLAUDE.md forbids as a target outright. Both rows are held-out and counted today, and D1's pattern rule
   (trap ≥ 2 × interactivity) goes with them.
2. **P7(b) has no source for its statistic.** The band measures how a full state goes stale; the harness measures a
   level, and every level-only reading in the programme's own studies is near or above 1. It is counted,
   discriminating (5 of 19 ablations) and not provisional. Report-only now; compute the level-only target from data.
3. **Z3's matching number is printed and sits on the band's edge.** Feng's help model (proficiency + hint metrics)
   adds .032 and .034 to r; the band .03-.15 came from the mixed model's .108. Re-state to the help-model increment.
