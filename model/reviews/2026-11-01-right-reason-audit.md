# Right-reason audit 1 (standing, PROCESS §10): the 23 carried patterns

**Auditor:** independent; first standing audit. **Prompt (disclosed, PROCESS §10):** the audit was set up partly because C4
vetoed the value series (v8e5, v8f). Four other patterns flagged below have also blocked value-series or HM candidates:
EE1 (v8e, c4m stack), KP-b (v8f screen), S1 (HM pb), NW-h (v8e5, v8f screen). Each verdict rests on its own evidence, and
every carried pattern is ruled on, not only the blocking ones. Decisions are proposals for the project lead. They are
prospective and apply to every candidate alike. Recording them in PREREGISTRATION and `score.NOT_CREDITED` is left to David.

**Read:** PROCESS §10; STATUS; PREREGISTRATION pattern rows (1–300, 455–590) and the later sections on these patterns
(consolidation result, v7u2 confidence, KP-b correction and K24 flag, v8f screen, c4m r2, the C4 decision); `targets.py`,
`score.py` (`passes`, `deciding_keys`); the `patterns.py` harness for each pattern and the `world.py` processes they read
(`attribute`, `quit_chance`, gaming/harvest logits, `weekly_belonging`, `practice_game`, `board_chance`, `answer_kind`,
`case_lesson`, `decay_to`/`space`, RT block, `open_tasks` NW-h); `traces/c4_error_composition.py`; literature K1, K3, K4,
K9, K24, K41, K45, I2 §7.1; `a separate study` (P11's source).
**Data:** committed outputs only: base seeds 0–4 and the 19 ablations on seeds 0–1 (`consolidate.ABLATIONS`). Shifts are
ablation mean minus base mean, in base between-seed SDs. No model run, no code edited. No seed ≥ 32 was touched, nothing
under the programme's private research folder was read, and `child-composition/` was left alone.

## Verdicts

| Pattern | Deciding statistic(s), base mean | Model route | Source route / harness | Ablation sensitivity | Verdict | Evidence |
|---|---|---|---|---|---|---|
| AT3 | AT3_quit −[sealed]; AT3_beta [sealed] | mindset enters only `attribute()` (ability vs effort weight) → ability attributions raise quitting (`Q_AB`) and lower β | K4 4.4–4.5: mindset → attributions after failure → helpless strategies, expectancy (Burnette r −.24, +.16) | no_attribution: −.019 / .020, 0/2 | **credited** | the only mindset path is the source's chain; quit share and maths self-concept are fair proxies for helpless strategies and expectancy |
| AT4 | AT4_r [sealed] | the same chain, to the end test | Sisk r [sealed]; K4 [sealed]: "if mindset matters, it should act through attributions and persistence" | no_attribution .025 (0/2); spacing arms .12 (pass) | **credited** | the mindset → achievement r disappears without the attribution consequences |
| B2r | B2r_teacher .498 ≥ B2r_peer .206 | belonging's target is .5·tsup + .3·(friends + help given); also reverse: belonging → agentic engagement → tsup (`TS_AE`) | Allen et al. 2018 (abstract not retrieved; via wiki): perceived teacher and peer support correlate with belonging | insensitive: no_belonging (all BS = 0) .274 / .025, still passes | **unclear** | see note |
| C4 | C4S .382 / .612 / gap .230 | bottom-third dispersion from guessed and coin-flip not-known errors | K41: low attainers' dispersed errors come from fragmentary, mixed knowledge | no_rapid .38 / .64 (pass); no_elimination fails | **not credited** (decided; checked) | see note |
| EE1 | EE1_top_over_bottom .175 (≤ ⅓), peak decile 1 | popular share of answers falls only through accuracy. In the EE sitting, concentration is flat and saturated: S by third .71 / .72 / .78; bottom-decile attraction .70–.74 | Eedi M2 27% → 4% on platform answers whose S *rises* .30 / .48 / .61 (M4); the fall happens despite rising concentration | insensitive (passes all 19) | **not credited** | see note |
| EE3 | EE3 correct 1.91 > popular −1.36 > other −1.97 | confidence is `judged(q)` before answering; misconception answers fire regardless of q, other errors need low q, so the ordering is selection on pre-answer p | Eedi M3: confidence reported with the answer; within-question, holdout modal distractor, popular − other +4.0 [3.3, 4.7] (pooled 5.5) | insensitive | **not credited** | see note |
| G3 | G3_pap −[sealed]; G3_value −[sealed] (edge −[sealed]) | gaming logit −`GAME_VALUE`·value + frustration + low prior; no PAP term | Baker et al. 2008: gaming with disliking the subject (raw r −.21 to −.26), not performance goals | no_goals −.091 (fail); space_v7f −.419, no_attribution −.407 (past the edge) | **credited** | the source's link is coded; the attainment path also feeds the raw r, as it can in the source's raw correlation |
| IL3 | IL3_high .397 > IL3_low .228 | discrimination is trained only when the component must be chosen, more for similar neighbours | discriminative contrast (Carvalho & Goldstone 2014; Brunmair & Richter 2019 similarity moderator) | no_discrimination → NaN, fails | **credited** | route is the source's hypothesis; split by neighbour similarity mirrors the moderator |
| KP-b | KPb_before .76; KPbT .615 / .537 / .440 | arms = `teacher_knows`; the strong arm comes from REFUTE / SC_REF | Bao & Redish 2006: arms are a teaching mode (Tutorials: elicit, confront, resolve in groups) vs TA board work; knowledge is in the materials (K24 3.5) | no_teacher_refute: KPbT_strong .543 (< .55), 0/2 | **not credited** | see note |
| KP-g | KPg_gap [sealed] (≥ [sealed]) | fragment cueing held per framing (school / everyday), with partial spill | diSessa et al. 2004: context-cued p-prims; band by judgement | passes all; space_v7f .221 lowest | **credited** | the coded mechanism is the source's |
| LF | LF_rt −[sealed] (≤ −[sealed]) | RT falls with practice count (`RT_SPEED`) and automation, independently of accuracy | KLI 2012 direction (continued strengthening); band by judgement (K3 l.260) | insensitive | **credited** | near built in (see below) |
| N1 | N1_low .011; N1_high .996 | `practice_game`: memory of 12, adopt the majority, update chance rises with identity | Centola et al. 2018: memory-based coordination, tipping at ≈ 25% | insensitive | **credited** | the source's own model; near built in |
| N2 | N2_overall −[sealed]; top < overall; N2_bottom −[sealed] | optional practice × exp(−VIS_COST·hide·P(on board)) | Bursztyn & Jensen 2015: stigma of visible effort; drop concentrated in top performers | insensitive | **credited** | the source's mechanism coded directly; near built in |
| NW-h | wicked early > 0, late < 0; flat late ≥ 0 | copy the best peer or mutate locally with knowledge-dependent noise (Lazer & Friedman's model) | Lazer & Friedman 2007; Derex & Boyd 2016 | "diagnostic", but an artefact (see note) | **credited** | right route; harness defect flagged (correction, not demotion) |
| P1 | P1_share_1101b [sealed]; P1_gain_1101b [sealed] | a general learner rate makes one level carry cold-start prediction | graph-state / filter-recheck: a general level carries nearly all of coupling's gain | weak (four arms at 1/2); no_coupling 2/2 | **credited** | harness blind-reviewed (HARNESS_1101B nested and shrunk, as the source's) |
| P11 | P11_between .0114; within .0009; ratio 29 (SD 69) | between: able, conscientious learners do more and score higher; within: quitting after errors | dynamics D1: Mundlak logistic on attempts; between ≫ within for practice on the skill, session position, time away | insensitive; no_attribution flips both signs, ratio 4.7 (passes) | **unclear** | see note |
| P13 | P13_summer_loss .176 (.05–.35) | unused components decay over the break with spacing-grown half-lives | Cooper 1996 / K15: no school → loss; same form before and after, as von Hippel advises | space_v7f .054, space_off .28, no_coupling .24; no_forgetting .19 (column uninformative) | **credited** | route matches; spacing arms move it as forgetting should |
| P3 | P3_d10 −[sealed] | no pathway from the chess domain to maths or verbal; active control (typing) | Sala & Gobet 2017: no far transfer with active controls | insensitive (true chess gain moves, d does not) | **credited** | absence of a shared pathway is the source's reading |
| PS4 | helpless −.0051 < other +.0066 | an ability attribution → `helpless` += HELP_TAU → effort and accuracy fall; an effort attribution raises them | Diener & Dweck 1978: ability attribution → decrement on solvable problems; mastery-oriented maintain or improve | no_attribution 1/2 (both ≈ 0) | **credited** | near built in; accuracy outcome per K4 2.2 |
| S1 | S1_harvesters .023 (.01–.06) | per-learner disposition (`HARV_DISP_SD`, added after S1 failed in v5b) + goals; deliberate wrong answers within one account at school | Alexandron 2017 / Northcutt 2016: MOOC certificate earners, throwaway accounts; 3% at > 50% of correct answers, 10% at > 1% | insensitive | **not credited** | see note |
| TF | TF_ratio [sealed] ([sealed]–[sealed]) | compare widens span by [sealed] against 2 × [sealed] for separate | Gentner et al. 2003: comparison → schema → far transfer (direction registered as built in) | no_span .96 (fail) | **credited** | the size is the test, as registered |
| TG | TG_routine −[sealed]; TG_ratio [sealed] | invent widens span by [sealed] against [sealed] for tell; same knowledge gain by construction | Schwartz et al. 2011: equal routine, better transfer | no_span .99 (fail) | **credited** | routine equality is built in; the ratio tests the span-to-transfer mapping |
| TK | TK_trap [sealed] > TK_other [sealed] | `teacher_knows` → REFUTE / SC_REF on that misconception | Sadler et al. 2013: teachers' knowledge of the misconception → gains on its items; MC5 matched | no_teacher_refute .009 (still > 0) | **credited** | same route as KP-b, but here it is the source's cause |

**Counts:** credited 16, unclear (stay credited) 2 (B2r, P11), not credited 5 (C4 decided; KP-b, EE1, EE3, S1 proposed).

## Notes

**C4 (record and check).** The decision stands on the evidence. One refinement: no_rapid (RG0 off) leaves C4S at .38 / .64,
so the bottom's dispersion does not depend on RG0's rapid guesses. The trace's `guess` flag also counts low-effort answers
(τ < −1.8, `world.py` l.1427), and STATUS diagnoses not-known answers as independent coin flips. None of these is K41's
fragmentary knowledge. Suggest the NOT_CREDITED text read "guessed (low-effort or rapid) and coin-flip errors".

**KP-b (the long-standing flag, ruled).** Not credited, on the wrong route. K24 3.5 reads the source in full: the strong
arm was a teaching mode, and "a model that passes KP-b through `teacher_knows` passes it for the wrong reason". The
ablation confirms that the model uses that route: removing REFUTE / SC_REF fails the strong arm (.543) on both seeds. The
flag dates from 2026-10-31, before the batched re-baseline's results and before v8f's screen, so the screen did not prompt
it. It vetoed until now only because it was never entered in `score.NOT_CREDITED`; this audit closes that gap. TK, which
uses the same route, stays credited, because there teacher knowledge *is* the source's cause.

**EE1.** Not credited: a mismatched harness, and through it a route the source's own data exclude.
- The EE harness is a year-end sitting on every trap item, both framings, with no guessing behaviour (`answer_kind` draws no rapid or low-effort guesses). On the same answers
  EE1 reads, it gives a systematic share of .71 / .72 / .78 by third. Eedi gives .30 / .48 / .61 on the platform answers
  that EE1's 27% → 4% comes from.
- The model's popular-option curve therefore falls only because accuracy rises, while concentration stays saturated
  (bottom decile .72 of answers, against 27%). In Eedi the curve falls although concentration doubles.
- Where the bottom is given the variety K43/K45 describe (c4m on the value stack), EE1 fails (5/5 → 2/5, ratio .25 → .34).
- EE2, computed on the same answers, has been "target in doubt" since the consolidation because the harness includes
  everyday-framed items. By symmetric scrutiny the same doubt applies to EE1 and EE3.
- Insensitivity is a separate point: EE1 passes under all 19 removals, no_misconceptions included.

**EE3.** Not credited: harness and route, both already on record.
- PREREGISTRATION (v7u2, "Confidence line parked") states that "EE3 as computed does not match its source": Eedi's M3 is a
  within-question, holdout, error-weighted estimate.
- K9 (l.10) says the model "reproduces the order but gives a gap of 0.2 points against 5.5, because its confidence is the
  learner's expectation before answering".
- In the model, popular − other comes from selection: a fired fragment overrides a right answer at any q
  (`answer_kind` l.1796), while other errors need a low q.
- It also reads the EE sitting above. The pass is an ordering of three pooled means 0.6 points apart, against 5.5 in Eedi.

**S1.** Not credited: a mismatched harness.
- Population and behaviour: the source is adult MOOC certificate earners harvesting through second accounts. The model is
  school learners answering wrong within one account. I2 7.1 calls harvesting "a different profile from in-tutor gaming".
- Threshold: the model counts ≥ 5% of attempts. The source reports 3% of learners above 50% of correct answers and 10%
  above 1%, so the share at the model's threshold lies anywhere between those two; the .01–.06 band does not follow.
- I2 7.1's verdict is "SETS A PARAMETER", and the disposition spread was added after S1 failed (world.py l.159). In
  effect S1 is a calibrated rate.
- S1 blocked every arm of HM pb; that is disclosed, not used as evidence.

**NW-h.** Credited.
- The wicked-task half, which is the source's claim, passes in all 43 runs: early +.002 to +.022, late −.001 to −.016.
- Every NW-h failure, in the base (seeds 0 and 1) and in every ablation, comes from `NWh_flat_late ≥ 0`. That is a strict
  sign on a difference that is zero by construction: both networks reach the K = 0 optimum, and the values range from
  −.0020 to +.0014.
- So NW-h's 3/5, its "diagnostic" label (STATUS lists it as one of only two credited-and-diagnostic patterns) and its harm
  verdicts in v8e5 and the v8f screen (3 → 2) are probably coin flips. That should be checked on those outputs.
- Remedy: a harness correction under PROCESS ("Harness or model?"), an equivalence margin on flat_late, not demotion.
 

**B2r (unclear).**
- The statistic correlates belonging with its own update inputs (`weekly_belonging`: weights .5 vs .3).
- The peer measure (friends + help given) was introduced in v7g together with the model change that made it belonging's
  input, after the registered B2 (help received) failed. B2_peer is still −.20.
- With every belonging weight at zero, the pass survives through the reverse path belonging → agentic engagement → tsup.
- Allen et al.'s perceived-support measures were never read, so a harness mismatch cannot be shown, only suspected.

**P11 (unclear).** The route fits the source's reading: selection between learners, little within. The harness does not
match it:
- day-level OLS on daily attempt counts, with learner-days that have no attempts coded as accuracy 0
  (`p11_between_within`), against D1's attempt-level Mundlak logistic on practice, session position and time away;
- a pass rule ("opposite signs or |ratio| ≥ 3") that any model with a within slope near zero meets. The base ratio's SD
  is 69.

**Insensitive, not wrong route (said separately).** B2r, EE1, EE3, KP-g, LF, N1, N2, P11, P3, S1 and TK pass whatever is
removed. For the credited ones the reason is that the source's mechanism is coded directly, or the pattern is an absence:
N1 and NW-h are the sources' own models, N2, PS4 and LF are near built in, TG_routine is equal by construction, and P3 is
an absent pathway. They are right-route passes but carry little evidence. Their vetoes guard plumbing, like P6 and P9.
Whether to treat them as plumbing is a separate question for the phase plan (PROCESS strategy notes), not this audit.
Two ablation columns are uninformative here: no_forgetting leaves P13 at .19, and no_discrimination makes IL3 NaN.

## Proposed NOT_CREDITED additions

- **KP-b**: its arms differ by teacher knowledge (REFUTE / SC_REF carries the strong arm), while the source's differ by
  teaching mode (K24 3.5).
- **EE1**: it passes only through accuracy, under a flat, saturated concentration in the EE sitting (S .71–.78, against
  Eedi's rising .30–.61 on the answers the curve comes from). The harness shares EE2's framing doubt.
- **EE3**: confidence judged before answering, compared through pooled means. Eedi's M3 is post-answer and
  within-question; PREREGISTRATION v7u2 and K9 already record the mismatch.
- **S1**: MOOC throwaway-account harvesting by certificate earners at > 50% / > 1% of correct answers, against school
  learners' within-account wrong answers at ≥ 5% of attempts. The source sets a parameter (I2 7.1).

## Traces that would settle the unclear ones (and confirm the flags)

1. **B2r:** r(tsup, belonging) with `TS_AE` = 0 against `BS_TEACH` = 0, to split the forward and reverse paths. Then
   B2r_peer on a perceived-support analogue (explanations received from friends, not remedial answers), once Allen et
   al.'s table is read.
2. **P11:** a count of learner-days with no attempts in the harness. Then D1's Mundlak logistic on the attempt logs for
   practice on the skill and session length, with empty days excluded.
3. **NW-h (check, not unclear):** v8e5 and the v8f screen outputs, to see which sub-check gave NW-h's harm. Then register
   the equivalence-margin correction.
4. **EE1 / EE3 (check):** EE1 on the practice-log answers C4S reads, and EE3 with M3's within-question holdout estimator.
   Neither would restore credit by itself: the first inherits C4's route.
