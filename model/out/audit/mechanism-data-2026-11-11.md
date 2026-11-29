# Mechanism data: which corpus could give each mechanism a new on-age held-out target (11 Nov 2026)

Data-expert answer to section 4 of `mechanism-dossier-2026-11-11.md` (same folder). Read-only on data: nothing
under the programme's private research folder was opened; no raw value enters this file. Sources: `data/data-sources.json`, `data/ATLAS.md`
(sections 1, 2.3, 3 C1-C29, 4, 5, 6, "Shared by David"), `mechanisms.yaml` (`claim`, `rivals`), study READMEs named
per row. Field status: **V-disk** = verified on the file on disk this pass; **V-doc** = provider documentation quoted
in the atlas or registry (URL there); **I** = inferred (how said); **U** = unverified.

## 0. What a data study can and cannot supply

- A corpus supplies a **statistic**. Whether "the mechanism's ablation alone would move it" is a property of the
  model, known only after the arms of `discrimination_v2.py` are run on that statistic (|z| >= 3 for this arm, < 3
  for every other). Each row below therefore names the **expected** fingerprint: which arm should move it and which
  arms must not (the named competitor). That expectation is to be written down before the ablation run.
- **12 of the 27 have no ablation** (dossier section 1). For them a data study gives a target but not a fingerprint
  until a switch exists; help-seeking-gaming also needs its own switch (it shares `no_goals`). Model work comes first
  for these 13, whatever the data.
- "New held-out" means the statistic has not been read on that corpus. Already read: TIMSS 2019 G4 IRT item
  parameters and Eedi 8-11 1PL/2PL (the observation-model study), TIMSS 2019 G4/G8 value slopes,
  TIMSS-L G4-5 value cross-lag (`a separate study`), XES3G5M conjunctive triples
  (`a separate study`) and cross-KC lag decay (`a separate study`).
  `eedi-neurips2020` is spent whole (ATLAS C9 flight note, 6.6): no new held-out target can come from it.
- Effort: **S** = data on disk or one scripted fetch of a registered source, under a day; **M** = register, range-read
  and codebook a new open source, plus a floor, 1-3 days; **L** = sign-up, request, new export or new collection.

## 1. Ranked data studies (most mechanisms served per unit of effort; S = 1, M = 2, L = 4)

Ties are broken by the number of served mechanisms that already have an arm (ECLS-K:2011 3, TIMSS G4 2, TIMSS-L 0).

| rank | data study | mechanisms served (arm exists?) | effort | on-age | licence / access blocker | first blocker to clear |
|---|---|---|---|---|---|---|
| 1 | **`xes3g5m`** (on disk) | known-state (yes), memory-forgetting (yes), familiarity-recognition (yes), chunking (no), state-estimation (no) | S | **I only**: "Chinese primary" by description; no grade or age column (V-disk: columns `fold, uid, questions, concepts, responses, timestamps, selectmasks, is_repeat`) | licence unstated: apply research use, no redistribution, aggregates only | can an age band be recovered (e.g. grade in `kc_routes`, U)? Without it no target is test-capable as on-age |
| 2 | **ECLS-K:2011 K-5 public-use** (candidate, open, 483 MB range-readable) | coupling (yes), lesson-attachment (no), belonging-identity (yes), self-concept-comparison (no), age-development (no), parental-help (yes; items U) | M | yes: spring G3, G4, G5 rounds (2014-2016, V-doc round list) | NCES public-use, "statistical purposes" only; register in `data-sources.json` | codebook read (Electronic Codebook zip) for theta, belonging, SDQ reading, homework-help names |
| 3 | **TIMSS G4: 2019 ASA/ASG/eTIMSS (registered route) + 2015 G4 IDB (candidate, same route)** | option-elimination (yes), effort-state (yes), observation-measurement (no), self-concept-comparison (no), value-achievement (no) | M | yes, age ~10 | IEA: "for non-commercial, educational, and research purposes only" | read `T19_G4` ASA item file layout and eTIMSS time variables; confirm science confidence is in the ASG extract |
| 4 | **`timss2023-longitudinal-g45`** (registered, used) | age-development (no), value-achievement (no), self-concept-comparison (no) | S | yes, G4->G5 | IEA terms as above | PVs imputed for a missing wave (braided conditioning): r(pre, gain) from PVs is not usable; latent model needed |
| 5 | **SOCIOMET-F** (candidate, Zenodo 7406865 / 7406907) | peer-help-networks (yes) | S | yes, G4 and G5 | CC BY 4.0 (record read 4 Nov) | friendship, not help; the simulator must expose friendship ties to score it |
| 6 | Gilbert IRW `gilbert_meta_110/111` (Mosher & Kim 2025, G3) | transfer-span (yes) | M | yes, G3 | per-table licence (U for these two) | near/far item labels (U); reading, not maths |
| 7 | Florida Twins PALS + grades (IRW/LDbase) | goals-behaviour (yes, shared arm) | M | partly: ages 9-18, one wave | LDbase per dataset (ODC-By seen) | n at 9-11 (U); no behaviour log |
| 8 | `kremer-bbs0sh` (registered, CC0) | discrimination (yes) | S | yes, primary | none | fade test power .53 (ATLAS 1a); main effect also predicted by the spacing-only rival |
| - | no source: misconceptions, help-seeking-gaming, task-class-rich-tasks, summer-break, item-memory, cognitive-load, discussion-persuasion, response-and-within-task-learning | - | L | - | - | section 2 rows |

## 2. Per mechanism (dossier order)

| mechanism | best route | statistic (expected fingerprint) | grain | fields | positivity | blocker | effort |
|---|---|---|---|---|---|---|---|
| belonging-identity | ECLS-K:2011 | r(G5 school belonging, G4->G5 maths theta gain given G4 theta); expected: `no_belonging` moves it, `no_state` must not (the arm also zeroes IDC) | child x round | belonging G5, thetas: V-doc (atlas row, 2026-10-31); names U | continuous, all children | arm not clean (IDC); one belonging wave | M |
| discrimination | `kremer-bbs0sh` | interleaved minus blocked at delay; fingerprint needs a similarity x interleaving interaction (spacing-only rival predicts the main effect) | test x topic, cluster | treatment, delay V-doc; topic similarity U | randomised | power .53 already (floor fails) | S, likely unanswerable |
| effort-state | eTIMSS 2019 G4 | share of rapid screen times, its rise with booklet position, r with score; expected: `no_rapid` / `no_state` move it, `no_attribution` must not | student x item screen | "total time spent ... on each item screen and the frequency of distinct visits" V-doc (User Guide); names and units U | eTIMSS countries only | screen, not item; IEA terms | M |
| goals-behaviour | Florida Twins PALS | r(mastery-approach, grade), r(performance-avoidance, grade) at 9-11 | child, one wave | PALS, grades V-doc (6.2); ages U per child | U | arm shared with help-seeking-gaming: nothing it moves is its alone until split | M |
| transfer-span | Gilbert 110/111 | far/near ratio of treatment effects (TF_ratio analogue) at G3 | item x student x wave | `treat`, `wave` V-doc (IRW metadata); near/far label U | randomised | reading; licence U | M |
| misconceptions | none at 8-11 | persistence of a tagged distractor over time per learner | - | - | - | Eedi spent whole; TIMSS options untagged; route: a fresh Eedi export (ATLAS C9 a) | L |
| peer-help-networks | SOCIOMET-F | friendship reciprocity, density, isolates per class (the claim's "mutual friendships by similarity" clause); expected: `no_peers` only | dyad within class | records read 4 Nov; variable names U; achievement absent (U) | intact classes | not help ties; similarity on skill not computable | S |
| help-seeking-gaming | none at 8-11 open | hint use per error by prior level | - | `assist2012`, `edmcup2023` are G6-8 | - | no own arm; no school-age 8-11 hint log | L (model first) |
| familiarity-recognition | `xes3g5m` | within-KC accuracy of MC (单选) minus fill-in (填空) items as a function of prior exposures to the KC; expected: `no_familiarity` moves the slope, `no_forgetting` must not | attempt | `type` V-disk (6,142 fill-in, 1,510 single-choice of 7,652 questions); `responses` binary V-disk (no option chosen) | yes | format confounded with item difficulty (not stem-equivalent) | S |
| memory-forgetting | `xes3g5m` | same-KC accuracy at first return by gap bin (<1 d, 1-6, 7-30, >30) holding the number of earlier sessions fixed; expected: `no_forgetting` moves it, spacing arms move only the sessions dependence | learner x KC x return | `timestamps` ms V-disk; ties: duplicate stamps seen V-disk, 64% shared (ATLAS C29); kc-level rows repeat a question per KC (`is_repeat`, V-disk) | **risk**: the cross-KC lag estimand was UNANSWERABLE on positivity (`lag-forgetting-v2`); same-KC count not done | no record of feedback or worked solution shown (`analysis` is in `questions.json`, its display is unrecorded) | S |
| coupling | ECLS-K:2011 | RI-CLPM within-child cross-lags maths <-> reading (<-> science) over spring G3, G4, G5; expected: `no_growth_coupling` removes them, common-cause rival predicts none | child x round | thetas V-doc; names U | yes | observed cross-lags were uninformative on two waves (work queue-2026-11-10-targets s1a); three waves is the minimum for RI-CLPM, floor first | M |
| option-elimination | TIMSS 2019 G4 ASA (fit), 2015 G4 (held out) | among wrong MC answers, concentration on the modal distractor by attainment band; mechanism: flat in attainment; format rival: falls with attainment | student x item | MC coded 1-4, key in item files V-doc (User Guide p. 66) | every MC item; ~2/14 of a sample per item (I, booklet design) | `no_misconceptions` also moves KPa: both arms must be run; not separable today (PARSIMONY) | M |
| parental-help | ECLS-K:2011 parent interview | r(homework-help frequency, next-year gain given prior), by prior level | child x round | homework-help item **U**; TIMSS 2019 G4 ASH is the home "Early Learning" survey, help items U (likely pre-school activities) | U | items unverified | M |
| known-state | `xes3g5m` | after k >= 5 correct on a KC, slope of error rate on item difficulty (slip: flat; logistic-only rival: rising); `no_known` moves no held-out key today, so this would be its first | attempt | V-disk (as above) | yes, long runs common (I, ~304 attempts per learner, ATLAS C29) | strip kc-level expansion; age band | S |
| task-class-rich-tasks | none | - | - | TIMSS CR two-digit codes are not rich tasks | - | arm moves nothing; no scored rich-task data at 8-11 | L |
| value-achievement | TIMSS 2015 G4 IDB | r(value, maths) within class, replication of on an unspent cohort | student, class | same scales as 2019 V-doc (page read 4 Nov) | yes | no arm | M (S once 2019 route reused) |
| observation-measurement | TIMSS 2015 G4 IRT parameters + 2019 ASR | SD(log a), share of items needing a guessing parameter; double-scored CR agreement (rater facet) | item | parameters zip V-doc (p. 60); ASR V-doc | yes | 2019 G4 parameters already read: not held-out | S-M |
| self-concept-comparison | TIMSS 2019 G4 ASG (then TIMSS & PIRLS 2011 G4 for three domains) | I/E cross-path: science achievement -> maths confidence (negative) given maths achievement, within class | student, class | maths confidence V-doc; science confidence in our extract **U** (ATLAS C13 item 4) | yes | no arm | S |
| state-estimation | `xes3g5m` | held-out forecast loss of the filter vs a lower-dimensional state | attempt | V-disk | yes | a performance comparison, not an ablation fingerprint; no arm | S |
| lesson-attachment | ECLS-K:2011 | r(G3 theta, G3->G4 gain) and G4->G5 with IRT thetas | child x round | V-doc | yes | no arm; TIMSS-L PVs unusable for r(pre, gain) | M |
| chunking | `xes3g5m` | step vs gradual per learner x KC | learner x KC | V-disk | per-KC density NOT COUNTED; simulator detectors failed at ~2 attempts a day | no arm in set | S (density count first) |
| response-and-within-task-learning | none new | conjunctive vs compensatory per task type | - | - | - | `xes3g5m` triples already read (not new); no step logs at 8-11 | L |
| summer-break | none on-age | component retention across summer vs equal term gap | - | - | - | ECLS-K:2011 fall rounds are 2010-2012 only (V-doc), so its summers are K->G1 and G1->G2, ages ~6-7 (I): **off-age**; Eedi spent; Junyi 2012-15 ds1198 ages U (DataShop, David downloads) | L |
| item-memory | none | same item twice without feedback | - | `xes3g5m` `is_repeat` is KC expansion, not a repeat (V-disk); question-level repeats across days not counted; feedback unrecorded | - | no open source (ATLAS C4) | L |
| cognitive-load | none | element interactivity effect | - | - | - | needs a human-coded reference | L |
| discussion-persuasion | none | revote after peer disagreement | - | - | - | gap at school age (C17); new collection only | L |
| age-development | ECLS-K:2011 or TIMSS-L | within-grade age (assessment age) slope of G3-G5 gains or of G4->G5 change | child | TIMSS-L `ASDAGE_23/24` V-doc (codebook); ECLS ages U | yes | no arm; puberty clause outside 8-11 | S-M |

## 3. Corrections to the dossier's provisional reading (its section 3, "On-age data we hold")

1. **Eedi gives no new held-out target** for memory-forgetting or summer-break: it is spent whole, not only for
   misconceptions (ATLAS C9, 6.6).
2. **XES3G5M's ages are not known per learner** (no grade column, V-disk). Every XES3G5M target is "primary, ages
   unknown", not on-age, until an age band is recovered. Its retention-by-gap test carries a positivity risk already
   met once (`lag-forgetting-v2`: UNANSWERABLE on positivity), and its clock has ties (64% shared stamps).
3. **response-and-within-task-learning**: the XES3G5M conjunctive statistic is already read; it is not a new target.
4. **observation-measurement**: TIMSS 2019 G4 item parameters are already read (observation-model study); the
   unspent copy is TIMSS 2015 G4 parameters, or ASR rater data.
5. **summer-break**: ECLS-K:2011's summer is off-age (K->G1, G1->G2); no on-age summer source is open.
6. **lesson-attachment**: TIMSS-L PVs are imputed with braided conditioning, so r(pre, gain) from them is not
   interpretable; ECLS-K:2011 IRT thetas over G3-G5 are the route.
7. **coupling**: ECLS-K:2011 gives three on-age waves (G3, G4, G5), the minimum TIMSS-L's two waves lack; listed in the
   dossier only for C12 trial data.
8. **peer-help-networks**: not "No": SOCIOMET-F has G4/G5 friendship nominations (CC BY 4.0) for the claim's friendship
   clause; help nominations remain a gap.
9. **self-concept-comparison**: science confidence in our TIMSS 2019 extract is unverified (ATLAS C13 item 4), not
   given.
10. **parental-help**: TIMSS 2019 G4 ASH is the home early-learning survey; ECLS-K:2011's parent interview is the more
    likely source. Both unverified.
11. **option-elimination**: TIMSS options are untagged and `no_misconceptions` also moves KPa: a dispersion target is
    expected to be moved by both arms unless shown otherwise.
12. **effort-state**: eTIMSS times are per item screen, not per item.
