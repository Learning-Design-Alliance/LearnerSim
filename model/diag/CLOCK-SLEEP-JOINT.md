# The clock and sleep fitted to every source at once: covariates, joint fits and a weighted rival set (22 Nov 2026)

Follows `diag/CLOCK-SLEEP-MECHANISM.md` (the design note, candidates A-C) for work queue row 401. It answers David's
request of 22 Nov: "dig deeper to find a solution to fact forgetting and sleep that meets multiple studies ... we're
building a giant model of learning theory uncertainties, not necessarily a single correct answer". Nothing here was
run on the simulator. No setting, default, `world.py` or `release_base.py` changed. The fits are analytic, single-logit
fits of formulas to printed values (`diag/row401_joint_fit.py`, output `diag/out/row401-joint/result.json` and
`run.log`). They are development work, not a pre-registration, and no number below is a criterion.

**In short.**
- **Most of the conflict was in how the studies were read, not in the studies.**
  - Payne's "+0.8 points after 12 h awake" is measured from the last training trial, and that trial was followed by
    feedback. Payne say so (p. 3), and their own 30-minute groups show the feedback is worth +12 to +16 points
    (Fig. 4A, p. 6).
  - Measured from the 30-minute level, Payne's 12 waking hours lose 7 points (related pairs) and 19 (unrelated).
    Bailes et al. 2020 (-21.5) and Ellenbogen et al. 2009 (-27) agree, and both measure from a fresh immediate test.
  - So waking band (-7 to +4) is not a waking loss, and the model's 12-hour loss is not "too large" against
    the sources once they are read on one footing.
- **Three covariates reconcile Gais, Payne, Bailes and Wilhelm:**
  - feedback after the reference read;
  - whether the reference read is an unaided test of the same items (retrieval practice);
  - associative novelty (related against unrelated pairs).
  Age needs no term.
- **One joint mechanism meets those studies and the model's own day curve together (J1P / J3P):**
  - a labile item term that decays in waking and sleeping hours at nearly the same rate;
  - at sleep onset, most of it moves into a slower component that fades over about two days.
  The whole-day identity, which option B would have given up, is kept to about 1.4 SE.
- **Two disagreements survive every covariate tried.**
  - Whether sleep stabilises durably (Gais) or only slows forgetting (Payne, Bailes).
  - Whether sleep protects against later interference (Ellenbogen) or not (Bailes, Pöhlchen).
  Both are written below as weighted rivals, with three smaller ones beside them.

## 1. Every sourced number, with its covariates

Points are percentage points of the list. "Fig" means a figure read-off (about ±0.3 points). "Ref" is what the change
is measured from.

| Study, condition | Ref | Change | Age | Learning, level at ref | Material | Interval (wake / sleep / wake, h) | Retest | Location |
|---|---|---|---|---|---|---|---|---|
| Gais E1 I | immediate written test, no feedback | -10.5 (SEM 4.5) | 17.4 | 10-min sheet, one study; .81 | English-German vocabulary (10 dissimilar nouns, 5 cognates, 5 verbs) | 15 / 7.4 / 13.6 (36 h) | same items | Table 1 p. 260 |
| Gais E1 II | same | -2.5 (2.0) | 17.4 | .865 | same | 3 / 7.4 / 16.6 / 7.4 / 1.6 | same items | same |
| Gais E1 III | same | -3.5 (3.0) | 17.4 | .76 | same | 3 / 7.4 / 13.6 (24 h) | same items | same |
| Gais E1 IV | same | -10.5 (3.5) | 17.4 | .805 | same | 15 / 7.4 / 1.6 (24 h) | same items | same |
| Gais E2 sleep / deprived | same | -1.0 / -9.0 (3.0 each) | 18.1 | .78 / .795 | same | sleep 3 h after, or awake to 06:00 then 5.6 h day sleep; 48 h | same items | Table 1 p. 260 |
| Payne 30 min, AM / PM | last criterion trial | R +15.8 / +12.2; U +14.1 / +13.3 (fig) | 20 | 60% criterion, feedback after every response including the last; training .70-.79 | related (R) and unrelated (U) English pairs, 40 | 0.5 h | other subjects | Fig. 4A p. 6; Tables 1-3 |
| Payne W12 (9am-9pm) | same | R +6.7, U -5.3 (fig); +0.8 collapsed | 20 | .753 R, .686 U | same | 12 / - / - | other subjects | Fig. 2A p. 4; text p. 3 |
| Payne S12 (9pm-9am) | same | R +6.6, U +6.9; +6.6 collapsed | 20 | .786, .709 | same | 2 / 8 / 2 (bedtime not printed: judgement) | other subjects | same |
| Payne I24 (sleep first) | same | R +4.0, U -2.9; +0.7 ± 2.1 collapsed | 20 | .769, .737 | same | 2 / 8 / 14 | other subjects | Fig. 3A p. 5; text p. 4 |
| Payne D24 (wake first) | same | R -0.9, U -8.6 (fig); text -6.5 ± 2.6, Fig. 3B about -4.7 | 20 | .756, .709 | same | 14 / 8 / 2 | other subjects | same (text and figure disagree; the figure's per-type values are used) |
| Payne, 2nd 12 h awake after a night against 1st 12 h | | U -9.8 against -19.4; R -2.6 against -9.1 (fig) | 20 | | | | | Fig. 4B p. 6 |
| Bailes 2020 sleep / wake 12 h | immediate test of 20 other pairs, no feedback | -9.4 / -21.5 (refs 82.1, 83.8; retest 72.7 ± 2.8, 62.3 ± 3.5) | 23.2 | 60 unrelated pairs to 100% with feedback | unrelated English pairs | 1.5 / 7.5 / 3 and 12 awake (9am, 9pm) | fresh set | pp. 7-8 |
| Bailes 2020, A-C interference before the test | | drop of 16.9 ± 2.3 (sleep) and 14.6 ± 3.0 (wake); interaction F(1, 95) 0.38 | 23.2 | | | | | p. 8 |
| Ellenbogen 2009 sleep / wake 12 h | 10-min test of 20 other pairs | -14 / -27 (refs 95, 92; 81 SD 18, 65 SD 22) | 18-22 | same paradigm as Bailes | unrelated pairs | 12 h, 9-10 pm or am | fresh set | pp. 2-3 |
| Ellenbogen 2009, A-C | | 71 against 44; drop 10.0 (SD 13.2) against 20.8 (18.9) | 18-22 | | | | | p. 3 |
| Wilhelm 2008 children S / W | criterion trial (feedback not stated) | +1.8 (SEM .42) / +0.2 (.53) of 20 = +9 / +1 (fig) | 7.5 | 60% criterion; level not printed | "moderately associated" German pairs | 1 / 9.5 / 1 and 11 awake | same items | Fig. 1A p. 374; p. 373 |
| Wilhelm 2008 adults S / W | same | +2.3 (.78) / -0.3 (1.2) of 40 = +5.75 / -0.75 | 26.5 | same | same | 1 / 8.5 / 1.5 and 11 | same items | same |
| Potkin & Bunney 2012 | none (no test at learning) | sleep 73.7% against wake 61.1%: +12.6 (SE 5.5; both derived here from Table 1's 7.37 (SD 1.74, n 19) and 6.11 (SD 1.60, n 18) of 10 pairs; the paper prints the means, SDs and a 20.6% relative increase, not the gap or its SE) | 10-14 | three study passes | 10 pairs, related and unrelated | 12 h, 9pm or 9am | none | Table 1 p. 3 |
| Tucker & Fishbein 2008 (read, not fitted: a 1-h daytime nap) | immediate test of 20 of 60 pairs, then all 60 re-shown for 1 s | tested pairs: nap +1.6 ± .7 of 20 (+8), no nap -0.3 ± .4 (-1.5); untested pairs: no difference (ANCOVA F 1.60) | 23.3 | 60 unrelated pairs, 2 s each | unrelated, imagery instruction | 12:45 to 16:00, nap 13:00-14:00 | same and untested | PMC2225575, Results |
| Rubin & Wenzel 1996 | first delay | 10-13 points per e-fold (Luh 1922), 6.9-11 (Runquist 1983) | adults | lists, serial or cued recall | | 20 min-48 h, clock time (nights included) | | Table 4 p. 744 |
| Model's fitted day curve | lag 0 | MEM_FAST 1.2 -> .52 (1 d) -> .10 (3 d) logits: ratios .43, .083 | 8-14 | platform practice | maths items | calendar days | | `world.py`; design note section 1 |
| XES3G5M exposure | never met | +1 to +1.7 within half an hour, then fading to nothing after three days (bins withheld until the exposure study is published) | school | platform | maths | | | H1-repo-forgetting.md line 37 |
| T-REP1 | other rows | EdNet +.239; release base +.138; no item memory +.019 | adults | review re-dos with explanation | TOEIC | median 14 min | | `diag/ROW28-35-TARGETS.md` |

Sources read for this note beyond those in the design note: Bailes et al. 2020 and Ellenbogen et al. 2009 (PLOS,
in full), Tucker & Fishbein 2008 (PubMed Central, in full), Payne 2012 re-read for its methods and Figs. 2-4. The
abstracts of Bäuml et al. 2014, Abel et al. 2019, Drosopoulos et al. 2007, Talamini et al. 2008, Pöhlchen et al. 2021,
Petzka et al. 2021 and Ellenbogen et al. 2006 were read (Europe PMC). Copies are in a working copy and not
committed.

## 2. The covariates, and what each does

All fits are on the logit scale. Each study's printed reference level enters as its own reference, and only changes
are fitted, so differences in initial level (and so ceiling) are handled by the scale. This is Petzka et al.'s (2021)
reading of "weak items benefit more": stronger memories' benefit is hidden by the ceiling.

1. **Feedback or restudy after the reference read.** This covariate does the most work.
   - Payne state that "feedback on the final training trial constitutes a learning event that does not manifest itself
     in performance until the retest session" (p. 3). Their 30-minute groups measure that event at +12.2 to +15.8
     points (Fig. 4A). So Payne is read from training plus the pooled 30-minute gain for the pair type.
   - Read from the training trial instead, the best joint form fits far worse (J1 chi2 165.8 against 33.0 on 22
     values; S1 32.9 against 14.4).
   - Wilhelm 2008 does not say whether answers were given at learning. The same laboratory's child protocol of the
     same year (Backhaus et al. 2008, p. 77) gives feedback, so Wilhelm is coded the same way (judgement, marked).
     With that coding, Wilhelm's children and adults lose like everyone else, and nothing needs a sleep gain (G fits
     to .03; J1 chi2 67.5 without the coding against 33.0 with it).
   - Consequence: Payne +0.8, Wilhelm +1 and James -1 to -7 (band of -7 to +4) are changes from a pre-feedback
     read. They are not waking losses.
2. **The reference is an unaided test of the same items** (Gais only: one 10-minute study, then a written test with no
   feedback).
   - Gais loses about a quarter as much in logits as the fresh-reference designs: theta .24-.45.
   - Without this covariate the fit fails (J1-no-theta chi2 131.4, Gais 51.5).
   - The sourced reading is the testing effect. Tucker & Fishbein 2008 (read): only pairs tested at learning gained
     over a nap. Bäuml et al. 2014 and Abel et al. 2019 (abstracts): retrieval practice reduces time-dependent
     forgetting. Roediger & Karpicke 2006 is not read.
   - **Gais is the only study with this design.** Theta therefore also absorbs everything else unique to Gais:
     high-school students, foreign vocabulary, a cash prize, a fixed condition order. It is a candidate, not an
     identified cause.
3. **Associative novelty** (Payne related against unrelated, within one study).
   - Unrelated pairs decay iota .34-.52 times faster again in waking hours (rate x1.17-1.26 at u .5, x1.34-1.52 at u 1).
   - It matters for Payne alone (Payne chi2 10.0 without it against 7.9 with; total 34.2 against 33.0).
   - Gais's coding (u 0, .5 or 1) moves the total by less than 0.3.
4. **Interference during waking.** Payne read their related-unrelated split as waking interference (p. 6), and the
   novelty term carries it. Whether sleep also *protects* against later interference is disputed (section 4, rival
   I).
5. **Age: no term needed.**
   - Wilhelm's children fit as well as its adults (J1P residuals +1.0 and +3.0 points, against +4.5 and +4.7).
   - Potkin (ages 10-14), not fitted, is predicted at +6.8 to +8.4 against +12.6 ± 5.5 in every joint form.
   - This agrees with R&W p. 738, Berres's age test (p = .60) and Wilhelm's interaction (P > .40).
6. **Time of day.** Payne's 30-minute AM and PM groups do not differ (p. 3), and Gais's recall time does not matter
   (Fig. 2C). Using time-of-day-matched 30-minute gains instead of pooled ones lowers J1's chi2 from 33.0 to 30.0 and
   changes no conclusion.
7. **Initial learning level.** The logit scale carries it. Wilhelm's assumed criterion level (.62 to .75) moves chi2
   by at most 1.3.

## 3. Joint fits

The mechanism family (`row401_joint_fit.py` has the code and the full docstring):
- A labile logit term starts at A at the end of learning (A times theta after an unaided same-item test).
- It decays with e-folding T / (1 + iota u) waking hours, and at rho times that rate during sleep.
- At the first sleep onset after learning, a share sigma moves to a stabilised component. That component decays with
  a clock e-folding T_s days.
- G is an optional additive gain at onset.

Fitted to 22 values: Gais 6, Payne 8, Bailes 2, Ellenbogen 2, Wilhelm 4.

| Form | What it is | chi2 (k) | Gais | Payne | Bailes | Ellenb. | Wilhelm | Potkin, +12.6 ± 5.5 | Day curve 1 d / 3 d (.43 / .083) |
|---|---|---|---|---|---|---|---|---|---|
| B0 | the design note's B, no covariates | 147.8 (2) | 34.5 | 60.5 | 3.4 | 22.3 | 27.1 | +14.8 | .27 / .23 |
| A0 | sleep only pauses (candidate A) | 164.8 (2) | 64.8 | 47.0 | 4.3 | 24.2 | 24.5 | +5.6 | .01 / .00 |
| J1 | covariates; sigma, rho, T_s free | 33.0 (7) | 8.0 | 7.9 | 1.2 | 12.5 | 3.4 | +8.0 | .15 / .01 |
| J1-no-theta | | 131.4 (6) | 51.5 | 39.7 | 2.2 | 21.4 | 16.6 | +8.2 | |
| J1-no-iota | | 34.2 (6) | 6.8 | 10.0 | 1.3 | 14.4 | 1.8 | +7.5 | |
| J2 | J1 + gain G (fits .03) | 33.0 (8) | 8.0 | 7.9 | 1.1 | 12.6 | 3.4 | +8.2 | .18 / .05 |
| J3 | J1 with its own sleep terms for the unaided-test design | 26.0 (10) | 1.0 | 7.5 | 1.1 | 12.9 | 3.5 | +7.6 | .16 / .01 |
| **J1P** | J1 + the model's day curve in the fit | 35.6 (7) + 2.1 | 7.3 | 8.1 | 0.6 | 13.6 | 6.0 | +8.4 | **.32 / .095** |
| **J3P** | J3 + the day curve | 29.3 (10) + 1.0 | **1.3** | 7.2 | 0.5 | 14.3 | 6.0 | +7.8 | **.35 / .083** |
| W1 | Wixted gradient, no step | 33.2 (6) | 6.9 | 8.5 | 1.7 | 13.1 | 2.9 | +7.8 | .81 / .80 (A at its bound 6) |
| S1 | free amplitude per study, one shared shape | 14.4 (11) | 7.2 | 4.8 | 0.8 | 0.4 | 1.2 | +6.9 | .51 / .31 |
| S1P | S1 + the day curve | 14.8 (11) + 0.4 | 8.2 | 3.9 | 0.6 | 1.1 | 1.1 | +6.8 | .41 / .13 |

Settings of the forms the rivals use:

| Form | A | T (waking h) | sigma | rho | T_s (d) | theta | iota | Gais branch (sigma, rho, T_s) |
|---|---|---|---|---|---|---|---|---|
| J1 | 1.39 | 9.7 | 1.0 | .54 | .83 | .25 | .53 | |
| J1P | 1.77 | 15.8 | .73 | .93 | 1.90 | .24 | .36 | |
| J3P | 1.88 | 18.0 | .94 | .90 | 1.42 | .45 | .34 | .90, .02, 55 |
| S1P | per study: Gais .46, Payne 1.87, Bailes 1.94, Ellenbogen 3.58, Wilhelm 2.74 | 22.2 | .67 | .70 | 1.73 | 1 | .46 | |
| B0 fitted to Gais alone | .79 | 13.6 | 1 | 0 | 14 | | | |

Residuals in points (prediction minus observation) of the two best joint forms with the day curve:

| Condition (observed change) | J1P | J3P |
|---|---|---|
| Gais I (-10.5), II (-2.5), III (-3.5), IV (-10.5) | +4.4, -1.4, -1.4, +4.9 | +0.6, -0.2, -0.3, +0.8 |
| Gais E2 sleep (-1.0), deprived (-9.0) | -5.2, +2.5 | -3.2, +0.7 |
| Payne W12 R (-7.3), U (-19.0) | -4.6, -1.8 | -4.1, -1.2 |
| Payne S12 R (-7.4), U (-6.8) | +2.4, -3.6 | +2.2, -3.3 |
| Payne I24 R (-10.0), U (-16.6) | -0.8, +1.8 | -1.8, +1.1 |
| Payne D24 R (-14.9), U (-22.3) | -2.1, -2.9 | -2.4, -3.0 |
| Bailes S12 (-9.4), W12 (-21.5) | -3.0, 0.0 | -2.6, +0.7 |
| Ellenbogen S12 (-14.0), W12 (-27.0) | +9.5, +14.0 | +9.6, +14.5 |
| Wilhelm child S (-8.5), W (-16.5) | +1.0, +3.0 | +0.5, +3.5 |
| Wilhelm adult S (-11.8), W (-18.3) | +4.5, +4.7 | +4.1, +5.2 |

What the fits show:
1. **One shared shape fits every study once each study keeps its own amplitude** (S1, S1P: chi2 14-15 on 22 values,
   no study above 8.2).
   - So the studies disagree mainly about how much is labile, not about how it behaves in time.
   - The covariates in section 2 explain most of the amplitude differences: Payne 1.87, Bailes 1.94 and Wilhelm 2.74
     are close, and Gais .46 is the unaided-test design.
   - Ellenbogen (3.58) is the outlier. It uses the same paradigm as Bailes, with half the sample and references at
     92-95%, where the logit is steep.
   - **Ellenbogen is the largest residual in every covariate form (9-15 points).** No coded covariate explains it.
     Its own replication (Bailes, n 97) fits within 3 points. I read it as Ellenbogen's sampling and ceiling, and
     weight Bailes's size over it.
2. **The best joint mechanism with the model's day curve is J1P (7 settings), or J3P where Gais is fitted too.**
   - The labile term decays at nearly the same rate asleep as awake (rho .90-.93).
   - Sleep onset moves .73-.94 of it into a component with a clock e-folding of 1.4-1.9 days.
   - So sleep works by **changing which component the trace is in**, not by pausing the clock.
   - It meets the model's day curve: 1 day .32-.35 against .43 (SE .08), 3 days .083-.095 against .083. Option B's
     "give up the whole-day identity" is therefore not forced.
   - At the model's own amplitude (1.2) it predicts:
     - the rerun's WAKE readout at -14.3 to -15.8 points (current kappa 1, plant off: -12.4);
     - Payne's 12-hour sleep-against-wake design at +5.2 to +6.0 (P5 band +2 to +13);
     - Gais's 24-hour timing gap at +4.1 to +4.9 (Gais +7.0, about +2.2 to +12.8);
     - Gais Exp 2 at +1.3 to +2.0, below Gais's +8.0 (+1.5 to +14.5).
3. **Even with the covariates, Gais's own pattern and the fresh designs want different sleep terms.**
   - Gais wants durable stabilisation: I = IV, II about equal to III, and the deprivation cost still there at 48 h.
     J3's Gais branch: sigma .90, rho .02, T_s 55 days.
   - Payne and Bailes want a stabilisation that fades within days, and forgetting that goes on across the night.
     Payne: the second 12 hours awake still lose about half as much as the first (Fig. 4B), and nights lose about 6
     points whether they come first or second (Fig. 4C, text p. 4).
   - Fitted to Gais alone, B fits Gais (chi2 1.4) and misses everything else: Payne 123, Wilhelm 52.
   - Fitted to the other studies alone, the fresh shape misses Gais (chi2 297 without theta).
   - J3 joins the two only by giving the unaided-test design its own sleep terms. That is the testing-conditioned rival
     (R2 below), not a reconciliation.
4. **Wixted's temporal gradient (W1) fits the lab data as well as J1** (33.2 against 33.0). It does so only with an
   amplitude at its bound and a day curve that never decays (.80 at 7 days). These lab values cannot tell a sleep
   step from a gradient of vulnerability with clock age.
5. **A consolidation gain (G) is not needed once feedback is coded** (it fits to .03). With Wilhelm coded without
   feedback, a gain of .31-.40 logits appears.
6. **Out-of-fit checks.**
   - Potkin: +6.8 to +8.4 against +12.6 ± 5.5, inside 1 SE in every joint form.
   - R&W: the joint forms give 5.5-6.6 points per e-fold of clock time over 20 min-48 h (learning at 10:00, from .85,
     unrelated pairs). Luh's lists give 10-13 and Runquist's 6.9-11. So the forms are at or below the low end, and
     the form (front-loaded in clock time) agrees.
   - T-REP1: the fitted lab amplitudes (1.8-1.9 logits at the end of learning) are above MEM_FAST's 1.2. That is the
     direction T-REP1 asks for (EdNet .239 against the base's .138). Read crudely as linear, about .20. This is a
     consistency note only (adults, feedback, review selection).

## 4. The rival set

The shape follows `mechanisms.yaml` (`rivals:` entries: mechanism, predictions against the others, repo evidence,
switch). Each rival adds a proposed prior weight and its basis. The ensemble is unweighted for V1 (rows 31,
152, 230 and 234), so **the weights are proposals for when David decides weighting, not inputs to any run.** Within
each set they sum to 1. Every rival is a fact-engine form: skill attempts keep the calendar day (design note section
4).

### Set C: the clock and sleep for item memory (pick one per world)

| id | Mechanism | Settings (fitted) | Fits | Misses | Proposed weight and basis |
|---|---|---|---|---|---|
| **C1 slow-and-stabilise** | Labile term in waking and sleeping hours at near-equal rate. At the first sleep onset, most of it moves to a slower component that fades over about two days. Testing (theta) and novelty (iota) covariates. | J1P: A 1.77 (lab) or 1.2 (model), T 15.8 waking h, sigma .73, rho .93, T_s 1.9 d, theta .24, iota .36 | Payne (8.1), Bailes (0.6), Wilhelm as coded (6.0), the model's day curve (2.1), Potkin; Gais only in size | Gais's timing gap and Exp 2 (residuals +4.9, -5.2); Ellenbogen's size | **.40**: fits the most studies with the fewest settings, and the only form that also meets the model's own day curve with every lab study in the fit |
| **C2 testing-conditioned** | As C1. An item whose last event before sleep was an unaided successful retrieval is stabilised durably at sleep onset (sigma about .9, T_s weeks). | J3P: as C1 (T 18.0, sigma .94, rho .90, T_s 1.4 d, theta .45, iota .34); unaided-test branch sigma .90, rho .02, T_s 55 d | All of C1, and Gais (1.3) | Ellenbogen's size | **.25**: it fits everything, but the extra branch rests on one study. Tucker & Fishbein 2008 (tested pairs gain over a nap, untested do not) supports it. Bäuml et al. 2014 (sleep helps restudied, not retrieved, items) and Abel et al. 2019 (no lasting benefit after 24 h) point the other way. |
| **C3 pause-and-freeze** (the design note's B) | Labile term in waking hours only; all of it stabilised at the first sleep onset, durably | Gais alone: A .79, T 13.6, sigma 1, rho 0 | Gais (1.4) | Payne (123), Wilhelm (52), Ellenbogen (33), Bailes (15); the day curve's tail (.49 at 1 d but .43 at 3 d, against .083) | **.10**: Gais is the cleanest design (no feedback, within subjects, nearest school age), but its form fails every other study and the platform |
| **C4 temporal gradient** (Wixted 2004; Mednick et al. 2011) | No step. Waking vulnerability falls with clock age since learning, and the night is a time of low vulnerability. | W1: tau_c 8.6 h, rho .50, theta .27, iota .10 (A at bound) | as J1 (33.2) | day curve (.80 at 7 d); degenerate amplitude | **.15**: equal fit on the lab data, a sourced theory, and the main alternative account of the timing effect (Payne p. 5 calls their 12 h result what an opportunistic account predicts). It differs from C1 in its interference predictions (set I) and its multi-day tail. |
| **C5 pause only** (candidate A; null) | Sleep stops the labile clock; no step | A0 at the model amplitude: T 17.3 waking h | the model's day curve exactly (1.2 / .52 / .096); Payne-design gap +8.2 | Gais's gap (0 by construction); every lab study (164.8) | **.10**: the null arm. It keeps the day curve exactly and tells whether a run can see a step at all. |

Predictions that separate them (derived at the model's amplitude 1.2, u .5):

| Readout | C1 | C2 | C3 | C4 | C5 |
|---|---|---|---|---|---|
| 12 h awake, points from .736 | -15.8 | -14.3 (fresh) | -15.6 | -19.2 | -13.1 |
| Payne design (sleep minus wake, 12 h) | +6.0 | +5.2 | +11.6 | +4.2 | +8.0 |
| Gais 24 h gap (sleep 3 h against 15 h after learning) | +4.9 | +4.1 fresh; Gais-like after an unaided test | +11.3 | +1.9 | 0 |
| Labile term left at 1 / 3 / 7 days (ratio; the model's day curve .43 / .083 / about 0) | .32 / .095 / .011 | .35 / .083 / .005 | .49 / .43 / .32 | .27 / .25 / .25 | .44 / .080 / .003 |
| A-C interference after sleep against after wake | equal unless set I says otherwise | same | same | smaller after sleep (vulnerability fell with age in both arms: equal at equal clock age) | equal |

All columns are at the model's amplitude 1.2 and u .5. C1 and C2 use their fitted T; C3 uses the Gais-alone fit
(T 13.6); C4 and C5 use their shapes with T refitted to the model's day curve (5.5 and 17.3 waking hours,
`platform_anchored` in `result.json`). Computed in the session from `result.json` with `row401_joint_fit.py`'s
functions.

### Set I: does sleep protect against later interference? (orthogonal to set C)

- **I1 none.** A-C learning costs the same after sleep as after wake. Bailes et al. 2020 (n 97; logit drop ratio
  sleep / wake 1.26; interaction F 0.38; their 90% CI excludes Ellenbogen 2009's effect, p. 9). Pöhlchen et al. 2021
  (two experiments, a nap and a night; abstract: "Sleep did not stabilize memory for the original wordlist in either
  study"). **Proposed weight .75**: three experiments by two other laboratories, the larger samples.
- **I2 protection.** The stabilised share is protected. Ellenbogen et al. 2009 (ratio .65; F 4.7, p .036) and 2006
  (abstract only). The protection Ellenbogen asks for is pi .54-.96 in the forms above (Bailes asks for -.2 to -.26).
  **Proposed weight .25.**

### Set S: which traces does the step act on? (orthogonal; acts on sigma)

- **S1 flat in logits.** Petzka et al. 2021: "all memories are consolidated", the weak-only benefit being a ceiling
  effect; the logit scale reproduces that. **.50.**
- **S2 weaker traces more.** Drosopoulos et al. 2007 (less intense encoding gains, abstract) and Bäuml et al. 2014
  (restudied, not retrieved, items gain, abstract). **.25.**
- **S3 stronger traces more.** Tucker & Fishbein 2008 (read: only high performers and tested pairs gain) and
  Talamini et al. 2008 ("strong memories tend to be preserved, while weaker memories erode", abstract). **.25.**

### Set P: does the benefit last? (orthogonal; acts on T_s)

- **P1 lasting for days.** Gais at 36-48 h, Payne at 24 h, Talamini at 24 h (abstract), James et al. 2020 at 1-2 months
  (review section 3c). **.80.**
- **P2 transient.** The benefit has faded by 24 h. Abel et al. 2019 Exps 2a-2b, abstract: "failed to observe any
  long-lasting benefits of sleep directly after encoding" at 24 h or 7 days. **.20.**

Age: no rival. No study read asks for an age term (section 2, item 5).

## 5. Recommendation

1. **Restate the waking target before any run.** -7 to +4 is a change from a pre-feedback read.
   - On a protocol that measures from an early read with no restudy after it, the sources' 12-hour waking losses are:
     - -7.3 (Payne related);
     - -16.5 to -21.5 (Wilhelm as coded, Payne unrelated, Bailes);
     - -27 (Ellenbogen).
   - Proposed band for the rerun's WAKE readout (an immediate read, no feedback, fresh arm reference): **-27 to -7
     points, central about -15**.
   - On Gais's same-item unaided-test protocol it stays at most -10.5, and only C2 models that protocol.
   - The current clock at kappa 1 with the plant off (-12.4) is inside this band.
2. **Carry set C as a switch with C1 as the reference form, not B alone.**
   - C1's settings come from four studies and the model's own day curve.
   - It keeps the whole-day identity to about 1.4 SE, so multi-day fact retention and the XES3G5M match are kept,
     which B gave up.
   - C2 is C1 plus one branch, so the two can share code.
   - C3, C4 and C5 are the rival arms. C5 is the null for the step readout (the design note's candidate A).
3. **Pre-registered readouts that separate the rivals** (design note section 5, revised):
   - R3 on the fresh protocol with the band above.
   - R4 (Gais's 24 h gap) read on both an unaided-test protocol and a feedback protocol. C2 alone predicts a large
     gap after the unaided test, and C1 a moderate gap after both.
   - R5 (deprivation) as before.
   - R6 (P5) unchanged.
   - Add a 3-day and 7-day multi-day readout against the day curve. It separates C1 and C2 from C3 and C4.
   - Interference (set I) and trace strength (set S) need readouts the simulator does not have yet. Leave them as flags.
4. **Do not tune to Ellenbogen 2009's size.** Weight its replication (Bailes) over it.
5. Nothing here is adopted. The settings are fitted on spent sources. The doc's decisions for David are below.

**Decisions for David.**
- (a) The restated waking band (-27 to -7) in place of.
- (b) Whether Wilhelm 2008 is coded as a feedback protocol (inferred from Backhaus 2008). The answer is in the paper's
  methods or with its authors, and it moves Wilhelm from "no waking loss" to "ordinary waking loss".
- (c) The weights, if and when weighting is used.

## 6. Articles that would decide between rivals

Every DOI was checked against Crossref on 22 Nov, with title, first author and year matching. "Register" means it is
on the maintainers' list of source articles.

| Article | Decides | Status |
|---|---|---|
| Backhaus, J., Hoeckesfeld, R., Born, J., Hohagen, F., & Junghanns, K. (2008). Immediate as well as delayed post learning sleep but not wakefulness enhances declarative memory consolidation in children. *Neurobiology of Learning and Memory, 89*(1), 76-80. doi:10.1016/j.nlm.2007.08.010 | C1 against C2 and C3 in ages 9-12: post-sleep waking loss (second retrieval) and the size of immediate against delayed sleep. Its protocol (feedback to 50%) also settles decision (b) indirectly. | **In the register, pp. 76-77 only**; pp. 78-80 needed |
| Talamini, L. M., Nieuwenhuis, I. L. C., Takashima, A., & Jensen, O. (2008). Sleep directly following learning benefits consolidation of spatial associative memory. *Learning & Memory, 15*(4), 233-237. doi:10.1101/lm.771608 | Gais's 24 h sleep-first against wake-first design with face-location pairs: the durability of the step (C1 against C2 and C3) and set S | abstract only (publisher PDF blocked by a captcha); request |
| Bäuml, K.-H. T., Holterman, C., & Abel, M. (2014). Sleep can reduce the testing effect: It enhances recall of restudied items but can leave recall of retrieved items unaffected. *Journal of Experimental Psychology: Learning, Memory, and Cognition, 40*(6), 1568-1581. doi:10.1037/xlm0000025 | C2 (whether an unaided retrieval changes what sleep does) and set S; the sizes of theta | abstract only; request |
| Abel, M., Haller, V., Köck, H., Pötschke, S., Heib, D., Schabus, M., & Bäuml, K.-H. T. (2019). Sleep reduces the testing effect—But not after corrective feedback and prolonged retention interval. *JEP: LMC, 45*(2), 272-287. doi:10.1037/xlm0000576 | Set P (24 h and 7 d) and the feedback covariate | abstract only; request |
| Ellenbogen, J. M., Hulbert, J. C., Stickgold, R., Dinges, D. F., & Thompson-Schill, S. L. (2006). Interfering with theories of sleep and memory: Sleep, declarative memory, and associative interference. *Current Biology, 16*(13), 1290-1294. doi:10.1016/j.cub.2006.05.024 | Set I (and C4 against C1) | abstract only (open archive blocked from this session); request |
| Pöhlchen, D., Pawlizki, A., Gais, S., & Schönauer, M. (2021). Evidence against a large effect of sleep in protecting verbal memories from interference. *Journal of Sleep Research, 30*(2), e13042. doi:10.1111/jsr.13042 | Set I: sizes from two experiments | abstract only (open access at Wiley; blocked here); request |
| Drosopoulos, S., Schulze, C., Fischer, S., & Born, J. (2007). Sleep's function in the spontaneous recovery and consolidation of memories. *Journal of Experimental Psychology: General, 136*(2), 169-183. doi:10.1037/0096-3445.136.2.169 | Set S (weak against strong) and whether sleep recovers interfered items (a gain, G) | abstract only; request |
| Roediger, H. L., & Karpicke, J. D. (2006). Test-enhanced learning: Taking memory tests improves long-term retention. *Psychological Science, 17*(3), 249-255. doi:10.1111/j.1467-9280.2006.01693.x | The size of theta from a source, not from Gais | not read; request |
| Diekelmann, S., & Born, J. (2010). The memory function of sleep. *Nature Reviews Neuroscience, 11*(2), 114-126. doi:10.1038/nrn2762 | A review: frames the active-consolidation (C1 and C2) against opportunistic (C4) accounts; decides nothing by itself | not read; low priority |
| Wilhelm, I., Rose, M., Imhof, K. I., Rasch, B., Büchel, C., & Born, J. (2013). The sleeping child outplays the adult's capacity to convert implicit into explicit knowledge. *Nature Neuroscience, 16*(4), 391-393. doi:10.1038/nn.3343 | Not retention; children's sleep transforms implicit knowledge. Not decisive for these rivals. | not read; low priority |
| Wilhelm, Diekelmann & Born 2008, doi:10.1101/lm.803708 | Whether feedback was given at learning: decision (b) | **Read (copy obtained by the maintainer)**; the methods (p. 373) do not say, so the question is for its authors |
| Tucker, M. A., & Fishbein, W. (2008). Enhancement of declarative memory performance following a daytime nap is contingent on strength of initial task acquisition. *Sleep, 31*(2), 197-203. doi:10.1093/sleep/31.2.197 | C2 and set S | read in full (PMC2225575) |
| Bailes, C., Caldwell, M., Wamsley, E. J., & Tucker, M. A. (2020). Does sleep protect memories against interference? A failure to replicate. *PLoS ONE, 15*(2). doi:10.1371/journal.pone.0220419 | Set I; fitted | read in full |
| Ellenbogen, J. M., Hulbert, J. C., Jiang, Y., & Stickgold, R. (2009). The sleeping brain's influence on verbal memory: Boosting resistance to interference. *PLoS ONE, 4*(1), e4117. doi:10.1371/journal.pone.0004117 | Set I; fitted | read in full |
| Petzka, M., Charest, I., Balanos, G. M., & Staresina, B. P. (2021). Does sleep-dependent consolidation favour weak memories? *Cortex, 134*, 65-75. doi:10.1016/j.cortex.2020.10.005 | Set S | abstract read (open access) |

The most decisive single request is **Backhaus 2008 pp. 78-80**. It is the only study in the target ages with a
second retrieval after sleep, so it measures C1's post-sleep fading against C2 and C3's durable stabilisation. Its
protocol also bears on decision (b).

## 7. Caveats

- Single-logit arithmetic with one representative learner. Group means of proportions are not the proportion at the
  mean logit, so residuals of a few points are within this approximation.
- Clock times the papers do not print are judgements: the adult 9 pm groups' bedtime (2 h awake, 8 h asleep, 2 h
  awake) and Wilhelm's criterion level.
- Ages are mostly adult. Only Wilhelm's children (6-8) and Potkin (10-14, out of fit) are in or near the target ages.
- All the sources are spent for this purpose: they were used to choose the forms. Nothing here is evidence for a form,
  only for its fit.
- Payne's per-type values and Wilhelm's are figure read-offs.
- Several local optima exist with near-equal chi2:
  - J1: sigma 1 with T_s .8 d and rho .5, against sigma .3 with T_s long and rho .6-1 (sensitivity runs in
    `result.json`).
  - The day curve picks between them (J1P).
  - This is a reason to carry C1's settings as a band rather than a point.
