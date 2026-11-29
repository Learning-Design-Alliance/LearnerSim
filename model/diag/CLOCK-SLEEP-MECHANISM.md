# The within-day clock and sleep: why 12 hours awake loses too much, and three candidate mechanisms (22 Nov 2026)

A design note for work queue row 401, following (the rerun: NOT A CANDIDATE), (kappa 1 is central) and 
("a sourced short-delay forgetting curve for the clock with sleep as a stabilising step (Rubin & Wenzel 1996; Gais 2006;
Payne 2012; kappa 1)"). It is not a pre-registration, and nothing was run. No model setting, default, `world.py` or
`release_base.py` was changed. Every number marked "derived" below was computed here from the world's equations or the
sources' printed values by single-logit arithmetic (one representative learner, no learner term, no draws). Those
numbers are expectations for a pre-registration to state, never criteria.

Sources (page-level records in `SOURCE-CHECKS.md`, `reviews/2026-11-21-row401-sleep-sources.md` and `README.md`
"Row 401 rerun"):
- Rubin, D. C., & Wenzel, A. E. (1996). One hundred years of forgetting: A quantitative description of retention.
  *Psychological Review, 103*(4), 734-760. doi:10.1037/0033-295X.103.4.734 ("R&W"; read 22 Nov, `SOURCE-CHECKS.md`
  "Row 401: Rubin & Wenzel 1996").
- Gais, Lucas & Born 2006, *Learn Mem* 13(3), 259-262, doi:10.1101/lm.132106 ("Gais").
- Payne et al. 2012, *PLoS ONE* 7(3) e33079, doi:10.1371/journal.pone.0033079 ("Payne").
- Potkin & Bunney 2012, *PLoS ONE* 7(8) e42191, doi:10.1371/journal.pone.0042191 ("Potkin").
- Wilhelm, Diekelmann & Born 2008, *Learn Mem* 15(5), 373-377, doi:10.1101/lm.803708 ("Wilhelm").
- The repo's own exposure study (`a literature note`, lines 37-38): the item
  recency gain on XES3G5M and ASSISTments, by time since the item was last met.

## 1. What the current clock does

**Off (the release base).** Item memory in the fact engine (`world.fact_recall_p`) is
`sigmoid(logit R + fast - difficulty + u)`, with R = (1 + 19/81 t / S)^-.5 clipped to [.02, .95] and
fast = MEM_FAST e^(-lag / MEM_FAST_DAYS), MEM_FAST 1.2 logits and MEM_FAST_DAYS 1.2 days (`world.py` 383, 2211-2219).
Lags are whole calendar days: every same-day repeat reads lag 0 and the full 1.2 logits; the next day reads .52; three
days .10. MEM_FAST was matched at day grain to the repo's XES3G5M exposure study ("+1 to +1.7 logits within half an hour"; the
exposure study's binned item advantage, withheld until published, falls to nothing after three days; H1 line 37). A first study on the release base gives S = 6.75 d
(FACT_FIX_GROWTH), so R sits at the .95 clip (logit 2.944) for days after one study. G9's component storage
(`_g9_f1_ret`: e^(-t / (G9_T1 (1 + ss))), t in calendar days) is not read by the fact engine and stays day-keyed under
every candidate below.

**WD_CLOCK** stamps each presentation in seconds, so a lag can be a fraction of a day (ROW401-TIME-WITHIN-DAY.md §2.2).
Alone it is near-null: the rerun's P2(b) read +0.015 points.

**WD_SLEEP** (the re-split, ROW401 §6a.1) counts waking time in "waking units": one learner's waking span (about 14.6 h:
12 h read .822 fitted days at kappa 1) is one fitted day, and the night counts nothing. Before the first bedtime a
waking hour counts kappa / span days. So the whole fitted day of fast-term decay is placed inside the waking hours, and
12 waking hours read .82 kappa fitted days.

**What 12 hours awake costs, from the rerun's records** (`out/row401-rerun/result.json`, P5 NIGHT, seeds 4-7):

| spec | training | WAKE at 12 h | WAKE - training | fast term at test | logit R at test |
|---|---|---|---|---|---|
| kappa 2 (night) | .728 | .343 | -38.5 points | .305 | 2.944 (clip) |
| kappa 1 (night-k1) | .731 | .404 | -32.6 | .605 | 2.944 |
| kappa 2, short trace off (night-amp0) | .53 | .343 | -18.7 | .305 | 2.944 |
| kappa 1, short trace off (derived, `derived_expectation`) | .467 | .342 | -12.4 | | |

**Exactly why it loses too much.** Three parts, in order of size:
1. **The plant inflates the training read by about 20 points.** The training retrieval comes 10 s after the study, when
   WD_SHORT's plant (WD_S_AMP 1.0 logit, WD_S_TAU 600 s: §6 of ROW401, a plant fixed before any source, not a size)
   is still at full strength; by the test it is 5e-32. With the plant off, the same loss reads -18.7 (kappa 2).
2. **The fast term is read at hour grain.** Retrievability stays at the clip in both arms, so the remaining loss is all
   MEM_FAST: 1.2 -> .605 logits at kappa 1 (.595 lost) and 1.2 -> .305 at kappa 2 (.895 lost). The sources allow
   about -.335 logit (-7 points at training .736) to +.217 (+4 points).
3. **Kappa stacks on the compression** (D2(b)-(c)): that is the difference between the first two rows, and 
   removed it.

**Why no re-reading of MEM_FAST can fix it on its own (derived).** At 1.2 logits the fitted day curve drops .68 logit
across any 24 h gap holding one night. Every sleep source has the night pausing or reversing loss, so all .68 must fall
in the roughly 14.6 waking hours of that 24 h. Every function R&W found to fit (§2) is concave in time (it loses fastest
first), so at least 12/14.6 of the day's loss falls in the first 12 waking hours: at least .56 logit, -12.2 points at
training .736. So keeping the fitted day curve exactly (P2s(a)'s whole-day identity) and putting the 12-hour waking loss
in band are incompatible at amplitude 1.2. One must give: the identity, or the amplitude of the short-delay term in the
fact engine. Every candidate below gives up the identity for fact items.

**Why kappa 1 also removes the sleep-timing effect (derived).** Gais's 24-hour conditions hold the same waking time:
learning at 20:00 with sleep at 23:00 and testing at 20:00 next day, or learning at 08:00 with sleep at 23:00 and
testing at 08:00 next day, are each about 16.6 h awake around a 7.4-hour night. Under the re-split, the age is
u + keep (kappa - 1) max(before - ref, 0); at kappa 1 the second term is 0 whatever keep is, so both conditions read the
same age, and Gais's +7.0 points (24 h, Table 1, p. 260) is predicted as 0. Any mechanism in which sleep only pauses a
time-invariant waking decay predicts the same 0. A sleep-timing effect at kappa 1 needs a step at sleep onset.

## 2. What Rubin & Wenzel 1996 contributes

Read in full from the linked copy (the published version: a 27-page scan with journal pagination 734-760; text from its
OCR layer, Tables 3, 4 and 10 read from page images). R&W fitted 105 two-parameter functions to 210 published retention
data sets (each with 5 or more points, and r >= .90 for at least one function; abstract, p. 734; p. 740).
- **Winners** (p. 734; pp. 750-753): the logarithmic y = b - m ln t, the power y = b t^-m, the exponential in the square
  root of time (EP) y = b e^(-m sqrt t), and the hyperbola in the square root of time (HP) y = 1 / (b + m sqrt t). "It is
  difficult to distinguish among these 4 functions with the available data" (p. 734). The logarithmic is among the best
  10 functions in 109 of 210 data sets, against 20 by chance (SD 4.25; p. 750). Over the 205 non-autobiographical data
  sets the logarithmic beats the power, t(204) 3.20, 1.5% more variance (5.68 and 3.2% on transformed data; p. 753).
- **Mean r^2** (Table 10, p. 751, untransformed, without the autobiographical Table 9): linear .69, hyperbolic .83,
  exponential .79, logarithmic .87, power .86, EP .87, HP .88, best of 105 .95. Recall data sets (Table 4 mean, p. 745):
  linear .71, hyperbolic .89, exponential .86, logarithmic .89, power .88, EP .91, HP .90, best .96.
- **Shape parameter.** Freeing EP's and HP's exponent c between .1 and .9 gave no clear pattern; with more points, c below
  .5 fitted EP better (p. 754). They keep c = .5.
- **Fitted parameters printed:** only the logarithmic slope m, per data set (Tables 1-9). It does not depend on the time
  unit (p. 753). No intercepts and no EP or HP parameters are printed; the raw points are "available from David C. Rubin"
  (p. 740, footnote). Some rows print m on a 0-1 scale although the range column is in percent (Staats .29-.30, Lavach
  .18, Spitzer .22-.70), so m is compared below only where it agrees with the printed range.
- **Data sets nearest our case** (cued or serial recall of lists or pairs, students, minutes to days; Table 4, p. 744;
  P = participants, all adult: g graduate, u undergraduate, a adult). "Points per e-fold" is m where it matches the range,
  else (first - last) / ln(last delay / first delay), computed here:

| data set (Table 4) | P, task, points | delays | % correct | log r^2 (m) | EP / HP / best | points per e-fold |
|---|---|---|---|---|---|---|
| Luh 1922, 6 | g, AR, 5 | 20 min-48 h | 68-10 | .99 (11) | .98 / .98 / .99 | 11 |
| Luh 1922, 6 | g, SR, 5 | 20 min-48 h | 88-27 | .99 (13) | .99 / .99 / .99 | 13 |
| Luh 1922, 11 | g, SR, 5 | 20 min-48 h | 91-40 | .98 (11) | .98 / .98 / .99 | 11 |
| Luh 1922, 15s, 15t | g, SR, 5 | 20 min-48 h | 86-25, 68-14 | .96 (11), .99 (10) | .98-.97 / .97-.98 / .98-.99 | 10-11 |
| Fioravanti & Di Cesare 1992, 2s | a, SR, 7 | 5 min-48 h | 97-68 | .69 (2.6) | .92 / .91 / .95 | 2.6 printed, 4.6 from the range |
| Runquist 1983, ltt, lot, ltu, lou | u, CR, 6 | 20 min-21 d | 100-33 to 75-21 | .65-.95 (6.9-11) | .82-.98 / .82-.98 / .82-.99 | 6.9-11 |
| Staats et al. 1970, 1p, 1n | u, CR, 5 | 5 min-4 w | 30-7, 41-7 | .84, .81 | .94, .93 / .90, .87 / .98 | 2.6-3.8 |
| Burtt & Dobell 1925 | u, CR, 5 | 5 min-4 w | 43-2 | 1.0 (4.7) | 1.0 / .99 / 1.0 | 4.7 |

  The only children's data set is recognition: Spitzer 1939 (Table 3, p. 743; c = children, 7 points, 5 min-63 d,
  52-42 and 52-25; log r^2 .75 and .98; EP .94 and .79; HP .95 and .88).
- **The first 12-24 hours.** Under the logarithmic form, equal ratios of time lose equal amounts (p. 749): 20 min to
  12 h is ln 36 = 3.6 e-folds, the same as 12 h to 18 days. From the Luh and Runquist slopes, 20 min to 12 h would lose
  about 25-47 points (derived, an interpolation: R&W print no 12-hour point). That is the size the model loses, but these
  are lists learned in one session and recalled serially or by anticipation; the sleep sources' pairs learned to a
  criterion lose -10.5 to +4 points (§3). R&W fix the **form** of short-delay loss (front-loaded, roughly equal loss per
  equal time ratio), not its **size** for our material.
- **Age and learning level.** Retention, as distinct from initial learning, "is not affected by age over the range of
  ages tested" once initial learning is equated (p. 738). Under the logarithmic form the slope is steeper where initial
  learning is higher, whatever the age (Wickelgren 1975a reread: log slopes .09 children, .28 adults, .18 older adults;
  p. 753).
- **Time of day and sleep.** Not mentioned anywhere in the article (all 27 pages searched for sleep, night, time of day,
  circadian). All R&W time scales are clock time, so their curves past a few hours hold nights. The one relevant remark:
  "time is not what is important to retention. How the time is filled is what matters ... Time is the best index we have
  of the amount of interfering or competing activity" (p. 736).
- **Design advice** for a study that could discriminate the four winners (p. 756): nine or more delays, small reported
  CIs, a wide range of times and of percentages, single presentations, constant filler activity, per-participant curves.
  "There are no existing data sets that can distinguish among the best fitting functions" (p. 756).

**What R&W do not settle for us.** They do not separate waking from sleeping time, so they cannot say whether a curve
is concave in waking hours or only in clock hours. A check follows from that (derived): a trace that decays exponentially
in waking hours and is frozen at bedtime (candidate B, learning at 15:00, bedtime 21:30, wake 06:50, T 11.2 h, nine
delays 20 min-48 h) reads in clock time as logarithmic or power (r^2 .887 and .893), not exponential (.481), EP (.692) or
HP (.705). So R&W's ranking in clock time does not decide the form in waking time.

## 3. The quantities a mechanism has to hit

| quantity | source and location | raw value |
|---|---|---|
| 12 h awake, change from training | Payne p. 3 (Fig. 2b): wake +0.8 (unrelated pairs about -5, related about 0); Wilhelm Fig. 1A p. 374: children about +1 (+0.2 of 20 pairs); James et al. 2020 Figs. 2, 4: -1 to -7 (read-offs, review §3c) | target -7 to +4 |
| waking loss before sleep, bound | Gais Table 1 p. 260: wake-first, 15 h awake then a night, -10.5 (I and IV) | at most about -10.5 |
| sleep soon against wake first at 24 h, one night each | Gais Table 1 p. 260: III -3.5 against IV -10.5, +7.0; 36 h: II against I, +8.0; F(1, 11) 9.8 on percent forgetting | +7.0 (24 h), +7.5 over both intervals; 95% interval about +2.2 to +12.8 around +7.5 (derived: SE = 7.5 / sqrt 9.8 = 2.4, t_11; the F is on percent forgetting, so approximate) |
| sleep against sleep deprivation, learning time fixed | Gais Exp 2, Table 1 p. 260: -1.0 against -9.0 at 48 h; F(1, 13) 7.1 | +8.0; 95% interval about +1.5 to +14.5 (derived: SE 3.0, t_13) |
| sleep against wake over 12 h | Payne p. 3 +5.8 (adults); Potkin Table 1 p. 3 +12.6 (ages 10-14); Wilhelm about +8 (children 6-8) and +6 (adults) | P5 band +2 to +13, central +7 |
| waking after a night against waking straight after learning | Payne p. 4: about half (adults, unrelated pairs); Gais I = IV at -2.1 words (36 h against 24 h, F(1, 11) 0.2) | Payne: post-sleep loss x0.5; Gais: about x0 |

Two disagreements are in the table and a pass rule has to choose between them:
- **The 12-hour waking loss.** Gais's protocol (a 10-minute study sheet, an immediate written test, foreign vocabulary,
  ages 17-18) loses up to 10.5 points over 15 waking hours and a night. Payne's and Wilhelm's (learning to a 60%
  criterion over rounds with feedback, "training" being the last criterion trial) show about 0 over 12 h, but Payne's
  unrelated pairs about -5. The model's facts are unrelated pairs (novel vocabulary is the nearest case).
- **Stabilisation.** Payne's adults halve post-sleep waking loss; Gais's 17-18-year-olds lose nothing more in 12 h awake
  after the night. Candidate B below fits Gais only with at least nine tenths of the trace stabilised (§4.2), so Payne's
  halving cannot be met at the same time.

## 4. Candidates

All three are default-off flags read only by the fact engine (`fact_recall_p` and the fact paradigms). Off, the literal
current expression runs, so P1 holds by construction. Skill items in `attempt()` (`world.py` 2289) keep the calendar
day, with WD_CLOCK's fractional lag only. The scope is sourced: the sleep benefit is declarative, not procedural (Wilhelm
2008 title; finger tapping gained more over wake, pp. 374-375), and it is retention of what was practised, not
generalisation (Werchan & Gómez 2014, review §3g). This also narrows the route by which P2s(d) failed: the rerun re-split
both item-memory terms everywhere, so the step reached component gain through p on skill attempts.

The readouts for every candidate run with WD_S_AMP 0: the plant is not a size (P4 is unsourced) and carried about 20 of
the 38.5 points.

### 4.1 Candidate A: the fast term in plain waking hours, sleep as a pause (the minimal change)

- **Mechanism.** The fast term keeps MEM_FAST 1.2 and MEM_FAST_DAYS 1.2, but its lag counts waking hours at the fitted
  rate (1/24 day each, no compression to the waking span) and the sleep window counts nothing. No step. Kappa 1.
- **Sources fix:** nothing new (MEM_FAST and its e-folding are the XES3G5M match; kappa 1 is; the window is the
  review's Snell and Olds settings).
- **Judgement:** that a waking hour costs 1/24 of a fitted day (a units choice).
- **Derived:** 12 h awake loses .41 logit, -8.7 points at training .736 (inside -10.5, outside -7). Payne-design gap
  (sleep 1 h before bed and 2.2 h after waking against 12 h awake) +6.1. **Gais 24-hour gap 0 by construction** (equal
  waking hours, §1). A 24-hour gap with one night reads about .60 fitted days, not 1, so whole-day fact retention rises.
- **Verdict:** it would pass P5 and arguably the waking band and must fail Gais. Its use is as the null arm in B's run:
  it shows the Gais readout reads 0 when sleep only pauses decay.

### 4.2 Candidate B: a labile term in waking time, stabilised at sleep onset (recommended)

- **Mechanism.** For fact items, the fast term is replaced by a labile term set at each presentation:
  `lab = A_L h(t_w)`, t_w the waking hours since the last presentation, h(t) = e^(-t / T_L). At the first sleep onset
  after the presentation, a share sigma of it is stabilised: it stops waking decay and from then on decays as the item's
  own retrievability, `stab = sigma lab(onset) R(S, t) / R(S, 0)` (FSRS's form, already in the model; no new constant).
  The rest pauses over the night and resumes on waking. A later presentation resets both. Kappa 1 in sense:
  the waking rate is the same before and after the night, and the stabilising is done by the step (wording).
  Nothing is added to retrievability or stability, so the .95 clip is untouched.
- **Sources fix** (derived, single-logit fit, `p0` per condition from Gais Table 1):
  - A_L and T_L, from Gais Exp 1's two 24-hour conditions (III: 3 h awake before sleep, -3.5 points; IV: 15 h, -10.5):
    **A_L .77 logit, T_L 11.0 waking hours** at sigma 1. That is an exact fit to two numbers: it uses Gais's 24-hour gap
    up, so in the run that gap is a build check, not evidence.
  - Sigma: fits to Gais exist only for sigma >= .9 (sigma .95: A_L .92, T_L 15.6 h; sigma .9: A_L 1.50, T_L 31.6 h;
    none at .85). Gais Exp 1 I = IV supports 1. **Central 1, band .9-1.** Payne's adult halving (sigma about .5) is
    outside it and is reported as an adult disagreement.
  - The post-step decay must be slow: with an extra exponential decay after onset, Gais III/IV are fitted within 0.4
    points only for an e-fold of about two weeks or more (336 h; 168 h misses by 1.1 points, 72 h by 2.4). The
    item-retrievability ratio (e-fold of weeks at S >= 6.75 d) meets this.
- **Rival form, same fit:** Wickelgren's offset power (1 + t / T)^-.5 (R&W p. 753) fits Gais III/IV with A_L 1.67, T_L
  11.4 h and gives the same derived checks within 0.4 points. EP and HP in square-root time cannot fit Gais with any
  sigma (§4.3).
- **Judgement:** the exponential form in waking hours (R&W cannot discriminate forms in waking time, §2; its clock-time
  shape reads as logarithmic or power); the stabilised term's decay; the 2 h and 1 h awake before sleep in the Payne and
  NIGHT designs.
- **Derived expectations** (single logit; no learner term):
  - 12 h awake from an immediate read: **-11.0 points** at training .736, **-9.1** at .81 (Gais's training level).
  - Gais Exp 2 (sleep onset 3 h against 10 h after learning, 48 h): +5.2, against +8.0 (interval +1.5 to +14.5).
  - Payne design, 12 h sleep against wake: +8.4 (Payne +5.8; band +2 to +13). The NIGHT readout's design: +9.8.
  - Gais 36 h against 24 h, wake first: 0.0 (Gais: 0).
  - Remaining recency gain after learning at 15:00: .43 logit at 1, 3 and 7 days (times a retrievability ratio near
    1 at S 6.75 d). Head reads .52, .10 and 0; the exposure study's binned item advantage (withheld until
    published) falls to nothing after three days. So B changes multi-day fact retention: reported, not a criterion.
  - Same-day repeats read at most .77 logit (head 1.2): T-REP1 (EdNet +.239; the release base reads +.138, work queue row
    28) moves down. Reported.
- **What it does not reproduce:** Payne's and Wilhelm's gains over training (+6.6 sleep, +0.8 wake). Those come from the
  criterion procedure (a last test with feedback), which no candidate models; B is fitted to an immediate-read protocol
  and its readouts use Gais's.

### 4.3 Candidate C: R&W's exponential in square-root time, with a consolidation gain at sleep onset

- **Mechanism.** As B, but h(t) = e^(-sqrt(t / T_L)) (R&W's EP, c .5), and the step multiplies the labile term by
  (1 + g) as it stabilises it, so a trace still strong at bedtime gains more (the strength-scaled consolidation in
  Werchan & Gómez's citation of Tucker & Fishbein 2008, p. 434; a lead, not read).
- **Why the gain is needed (derived):** with a pure freeze, Gais needs the 3-hour loss to be .32 of the 15-hour loss;
  under EP or HP that ratio cannot fall below sqrt(3/15) = .45 at any T, and under the logarithm from a 10-minute
  immediate read it is .64. R&W's forms are too front-loaded to give Gais's timing gap without a third parameter.
- **Sources fix:** A_L and T_L only with g given. Fitting g to Payne's sleep-arm gain (+6.6) as the third equation gives
  T_L .13 h and g 86 (derived): not credible, and it spends P5. Tucker & Fishbein 2008 would be the source for g.
- **Judgement:** g, until that paper is read.
- **Derived (with the fit above):** 12 h awake -12.4 points; Gais Exp 2 +7.4.

### 4.4 Ranking

1. **B.** It is the only candidate that can meet Gais's timing gap at kappa 1 with sourced constants, its two free
   constants come from one source in the age range nearest ours (17-18), and its out-of-fit checks (Gais Exp 2, Payne,
   NIGHT) come out in their bands by derivation. Its costs: it gives up the whole-day identity for facts (§1 shows that
   cannot be avoided) and moves multi-day fact retention and T-REP1, and its 12-hour waking loss sits at -9 to -11
   points: inside Gais's bound, outside -7.
2. **C.** R&W's own form, but unidentified without Tucker & Fishbein (or Backhaus pp. 78-80); fitting its third
   constant to Payne gives implausible values and spends P5.
3. **A.** Smallest change, but Gais's gap is 0 by construction. Keep it as B's null arm.

## 5. Pass rule for a pre-registered run of B (proposed; raw units)

Development evidence on spent seeds: **seeds 12-15** for every check, **12-19** for P2s(d)'s MAIN runs (row 401
has used 0-11). Base `release_base.REL` + HARNESS, asserted in every job, as the rerun. Specs: `rel` (flags off),
`clock` (WD_CLOCK 1), `B` (WD_CLOCK 1 + the B flag at sigma 1, A_L .77, T_L 11.0 h; WD_SHORT 0), band ends `B-s9`
(sigma .9 with its fitted A_L 1.50, T_L 31.6) and `B-pwr` (offset power), and `A` (candidate A, the null arm). Each
readout follows the rerun's rules: equal delays to the second, every design condition asserted per learner (else
"NOT READ: DESIGN"), A/A arm with |z| < 2 (SE_L) or "NULL NOT NULL: NOT READ", points = 100 x difference of arm means,
SE_L over learners, rounded once.

- **R1 identical when off** (the rerun's P1, unchanged): MAIN, TGT, KA, DES a-e and WORLD digests identical with every
  flag 0; the changed functions exactly those declared.
- **R2 the clock** (the rerun's P2(a), (b), unchanged).
- **R3 waking loss** (WAKE12): one study then an immediate retrieval without feedback (Gais's protocol); training gate
  76-87% (Gais's initial levels); test 12 h later, awake throughout. Criterion: retention minus the immediate read in
  **-10.5 to +4 points**; else "FAIL, TOO LARGE" / "FAIL, GAIN". The lower edge is Gais's bound; named -7 and
  David should choose before the run (§6). Derived for B: about -9.
- **R4 sleep timing** (GAIS24): the same protocol; arms learn 3 h or 15 h before the learner's own sleep onset; test
  24 h after learning. Criterion: sleep-soon minus wake-first in **+2.2 to +12.8 points**. For B this is a build check
  (its constants were fitted to it); for A, derived 0, it is the floor: A must read below +2.2 or the readout cannot
  separate pause from step, "FLOOR FAIL: NOT READ".
- **R5 sleep against deprivation, out of fit** (GAISDEP): learning 3 h before onset; one arm sleeps, the other is held
  awake until 06:00 and then sleeps; test at 48 h. Criterion: **+1.5 to +14.5 points**. Derived for B +5.2.
- **R6 sleep against wake at kappa 1, out of fit** (P5, the rerun's NIGHT design and gates, WD_S_AMP 0): SLEEP minus
  WAKE at equal 12 h delays in **+2 to +13 points**. Derived for B +9.8.
- **R7 scope** (the rerun's P2s(d), unchanged: same keys, transfer and component-gain sets, Bonferroni t_7(1 - .025/K)):
  `B` minus `clock`, paired, seeds 12-19. Before the run, the build note derives from the rerun's records which path
  moved M1_neither_gain (fact paradigms or skill attempts) and states B's expected value.
- **Reported, not criteria:** R3 against -7; whole-day fact retention against `rel` at 1, 3 and 7 days beside the XES3G5M
  and ASSISTments bins; T-REP1; Gais 36 h against 24 h; MAIN, TGT and KA moves beyond 3 SE against `rel` and `clock`; the
  band-end specs; the rerun's g on observed scores.

Verdict: "ROW 401 B: VALID CANDIDATE" if R1-R7 pass; else "NOT A CANDIDATE (<checks>)". Nothing is adopted either way.

## 6. Decisions for David before a pre-registration

1. **The waking band.** -7 to +4 or -10.5 to +4 (Gais's bound, for an immediate-read protocol). B is derived at
   about -9 on Gais's protocol, so it fails -7 by design.
2. **Giving up the whole-day identity for fact items.** §1 shows it cannot be kept at MEM_FAST 1.2 with any concave
   short-delay curve and the waking band. B lowers same-day fact memory (1.2 to .77 logits) and keeps about .43 logit
   for days after a presentation learned in the afternoon.
3. **Sigma central 1** (Gais, ages 17-18) over Payne's adult halving, which B cannot fit together with Gais.
4. **Articles that would move the constants:** Backhaus et al. 2008 pp. 78-80 (ages 9-12, immediate against delayed
   sleep; would test B's timing step in the target ages); Tucker & Fishbein 2008 (candidate C's g); Payne et al.'s
   30-minute group values (a short-delay point on the criterion protocol).
