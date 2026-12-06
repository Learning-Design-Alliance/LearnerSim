# Fresh-eyes audit, levels 1-4: the v8h P8_pre_post miss ([sealed] against [[sealed], [sealed]]; base [sealed])

PROCESS 28 audit for item `p8-pre-post-miss`, 5 Nov 2026. The auditor had no part in the P8 work (the v8h run, the two
earlier audits `traces/audit_AT4_P8.md` and `traces/audit_C2_P8.md`, the form triage, OCC_SD's sourcing or flight 1's
pre-flight). Read before the checks: `out/v8h-go-stageA.md` and
`out/flight1-preflight-a2-RESULT.md`, so the auditor knew the model's values for both P8 statistics before starting;
nothing here is a blind band or a blind grade. No simulator run was made (cores busy); every number below is read from
committed outputs or recomputed by hand from them.

## 0. Is this miss superseded? (asked first)

| Question | Answer | Evidence |
|---|---|---|
| Same estimand? | **No.** The v8h miss is the *observed* r(pre, post) of the harness's own 40-item random-form test. The flight 1 target `P8_pre_post_dis` is that r divided by sqrt(rel_pre x rel_post), the one-sitting parallel-forms reliability of the same instrument (`patterns.parallel_rel`, `HARNESS_P8REL`). | patterns.py l.2304-2308, 199-207 |
| Same band source? | **Yes, the same table, converted.** Both come from NWEA MAP Growth Technical Report 2024-25 Table 7.10 (fall-spring maths r, grades 3-8, .85-.89). The dis band [.872, .922] divides each grade's r by that grade's fall and spring marginal reliability (Table 7.7), derived blind. | reviews/2026-11-05-blind-band-P8.yaml |
| Is the observed comparison valid? | **No (level 2).** The source's instrument has reliability .95-.98; the harness's measures .83-.89 (v8h-era) and .855 / .893 in flight 1. Reading the harness's observed r against the source's observed r compares two different instruments. This was already found by; I confirm it independently in §2. | flight 1 report-only table |
| Still a live target? | **In the record, yes; in scoring, no.** Flight 1 counts `P8_pre_post_dis` and prints P8_pre_post as a counterfactual "replaced by P8_pre_post_dis," (score_flight1.py l.286-288). But four places still treat P8_pre_post as live (§5). | |

**Verdict: the v8h miss is superseded.** It was a level 2 miss (instrument reliability), fixed by (HARNESS_P8REL and
the reliability-matched key). The miss that remained on the corrected key (.954-.966 against [.872, .922]) went to form
triage with an audit on record, and its form term (OCC_SD 0.32, sourced blind to P8) passed the
counted pre-flight (.899, 5/5 seeds). Nothing about the .830 reading needs further triage. In flight 1 the observed
key reads .786, further below [.85, .89] than v8h's .830. That is what occasion error should do to an observed
correlation on a less reliable instrument, and it is not a new miss (§3).

## Rules, one per level, written before the checks below were run

1. **Target.** The band reproduces from the source's printed numbers. The age rows used match the model's ages (grades
   3-5, `target_ages.py`). The band excludes the no-effect value. The clause grade and role in `targets.yaml` belong to
   the key that is actually counted.
2. **Harness.** Field by field, the simulator computes the source's estimand. In particular, the divisor's reliability
   is the *same kind* as the source's (internal consistency or one-sitting parallel forms, with occasion state counted
   as true score), and the first PROCESS 28 question holds: the draws the statistic treats as independent are
   independent (seeds, forms, occasions).
3. **Arithmetic.** The band and the model's statistic recompute from unrounded inputs, and observed = dis x sqrt(rel_pre
   x rel_post) holds on the pooled means.
4. **Code.** The code does what the comments and the registration say: the occasion draw is shared within a sitting and
   not across sittings; the scorer counts the blind band with the registered rule; switches are as registered.

## 1. Target

- Recomputed the blind band from its own inputs: .85/sqrt(.95 x .96) = .8901; .87/.96 = .9063; .89/sqrt(.96 x .97) =
  .9223; .87/sqrt(.96 x .97) = .9016; .88/.97 = .9072; .85/sqrt(.97 x .98) = .8718. Band [.872, .922]. **Reproduces.**
- The source prints the r and the reliabilities to 2 dp, so each converted value carries about +/- .006 of rounding. The
  band is a spread across grades, not a sampling interval (N 600k+ per grade). Noted, not a defect.
- **Age (finding 1).** The model's ages are grades 3-5 (8.5-10.5). On grades 3-5 alone the band is **[.890, .922]**.
  `traces/audit_C2_P8.md` says so, but the counted band is the six-grade [.872, .922]. Flight 1's per-seed
  P8_pre_post_dis values are [sealed], [sealed], [sealed], [sealed], [sealed] (seeds 62-66; mean [sealed], between-seed SD .010). On the
  age-matched band that is 4/5 in band, mean 0.9 SD inside the lower edge. The counted verdict would still pass (rule:
  pooled mean in band and >= 4 of 5), but the GO margin rule (>= 1 between-seed SD inside the band) would fail, so the
  value is an edge fit on age-matched rows. **This does not flip.** It should be printed beside the verdict, and it
  should decide which band flight 2 uses.
- Null: r = 0 fails the band; the base (no occasion state) reads .971 and fails too, so the band discriminates. **Pass.**
- **Record (finding 2).** `targets.yaml` has no `P8_pre_post_dis` record. Its clause grade (firm) and its role
  (acceptance, held-out) sit on `P8_pre_post`, and score_flight1.py builds the dis entry at run time by deep-copying
  that record (l.171-190). The grade was given to the observed band [.85, .89]. The blind graders read the same source,
  so carrying "firm" across is defensible, but the record does not say it was carried. See §5.

## 2. Harness

| Field | Source (MAP 2024-25) | Harness | Match |
|---|---|---|---|
| statistic | Pearson r of RIT, fall-spring, alternate adaptive forms | Pearson r of proportion correct, pre (day 180) vs post (year end), fresh random 40-item CR forms | declared mismatch (unit, adaptive vs random form); unchanged |
| divisor | IRT marginal reliability (internal consistency, one sitting) | `parallel_rel`: r of two fresh random forms in one sitting, own stream [seed, 9960, at] | **same kind**: both exclude occasion error from the error term |
| occasion state | in the source's fall-spring r and absent from its marginal reliability | OCC_SD draw keyed [seed, 9971, calendar day, domain]: shared by the two forms in one sitting, independent between pre and post | **matches**: dis removes item sampling and keeps occasion error, as MAP's ratio does |
| timing | fall to spring of one school year | start of year 2 (after the summer decay) to year end | matches as declared |
| content | same blueprint | the post pool covers more components | declared mismatch; unchanged |

Independence (PROCESS 28's first question): the counted rule treats 5 seeds as replicates, and each seed has its own
world, parallel-form and occasion streams. The two forms inside `parallel_rel` share the occasion draw *on purpose*,
since that is the estimand. Pre and post draw on different calendar days, so their occasion states are independent. One
exception is outside the registered arm: under `RIVAL=A` the per-test effort draw `w.rng.normal(TEST_SD)` is fresh per
`test_score` call, so the two forms in one sitting would get *independent* test-level effort. Occasion-like variance
would then be counted as item error and divided out. This does not affect flight 1, which flies no RIVAL=A arm; it
matters if a rival arm is ever read on P8_pre_post_dis. **Pass, one caveat.**

## 3. Arithmetic

- Pooled flight 1 means: dis .899 x sqrt(.855 x .893) = .899 x .874 = .786, against the printed observed .786.
  **Consistent.** At v8h, without occasion state, the same identity gives observed .830 from dis about .95-.96 and rel
  about .83-.89, matching numbers.
- The direction is right. A shared occasion state raises the one-sitting reliability (the form triage's K1 row: rel_pre
  .833 -> .847) and lowers the pre-post r. So observed r falls (.830 -> .786) while dis falls into the band (.95 -> .90).
  This is not a sign error.
- The base-to-candidate drop in one-sitting reliability (.911 -> .855) comes from the candidate's other switches
  (OBS_2PL and the value stack), not from OCC_SD; the form triage's K1-alone row moves it up. **Pass.**

## 4. Code

- world.py l.2538-2539: the occasion draw is deterministic in (seed, calendar day, domain), so repeated `test_score`
  calls on one day share it; patterns.py l.2246-2248 calls `parallel_rel` on the pre day, and `parallel_rel(w, seed, 1)`
  runs after `post_maths` on the same day. The draws are shared within a sitting and independent across sittings.
  **Pass.**
- score_flight1.py: `P8_BLIND_BAND = (0.872, 0.922)`, `Counted(... rule="band", k=4)`, candidate switches include
  `OCC_SD=0.32`, HARNESS_P8REL is on for the run. The registration is followed. **Pass.**
- The OCC_SD harness check reads .057 (band .03-.08). **Pass.**
- **Finding 3:** `patterns.py` l.2140, the P8 pattern's own pass check, still reads the *observed* `P8_pre_post`
  (with `P8_pre_gain`). Any pattern table built from `checks["P8"]` (STATUS.md, harm tables that use the boolean) will
  keep reporting P8 as failing on a statistic that is no longer its test.

## [sealed] What still treats P8_pre_post as live (proposals, not applied)

[sealed] `targets.yaml` `P8_pre_post`: `role: held-out`, clause `role: acceptance`. Proposed: role diagnostic (printed,
   never counted), with a note that the key compares two instruments of different reliability. Write a
   `P8_pre_post_dis` record with its own band (the blind yaml), harness statistic, band adequacy, and a clause grade
   either carried explicitly from the observed clause (same source) or re-graded blind.
[sealed] `patterns.py` l.2140: under `HARNESS_P8REL`, the P8 check reads `P8_pre_post_dis` against the blind band.
[sealed] `flight.yaml`: the open actions "make P8_pre_post pass" and "P8_pre_post v8h miss ... move on from TRIAGED" (l.485,
   812, 1382, 2044, 2063, 3013, 3026, 3744, 3771, 3959) and the proxy list (l.133) still name the observed key. Close
   or re-point them to P8_pre_post_dis.
4. Band choice for flight 2: count the grades 3-5 rows [.890, .922], or count [.872, .922] and print the age-matched
   reading beside it. Either way the choice is made before any further P8 value is read. (The auditor has read P8
   values, so the choice belongs to the main session or a blind agent, not to this audit.)

## Verdict

Levels 1-4 are clean for the counted key, `P8_pre_post_dis`, with two caveats to state with the verdict (age-matched
band, 4/5 seeds and 0.9 SD; rival-dependent, r1 .845, as already says) and three record fixes (§5). The v8h
`P8_pre_post` miss is a superseded level 2 miss, and nothing about it needs higher triage. Item move: the miss is resolved
by (harness) and (sourced form term, adopted at a counted batch).

Bears on: p8-pre-post-miss.
