# V8E_r_value_pre and V8E_ach_to_value at the sources' reliabilities; the reverse-path rival (2026-11-04; spent seeds 0-4; exploration, not counted)

Rival 1 (harness) and rival 2 (reverse path) of `traces/value_pre_trace.md`. Script: `traces/value_pre_harness.py`
(patterns.main unchanged; in-memory hooks on world.test_score and patterns.v8e_stats; the pre-test's item matrix is
taken from the same call with `raw=True`, so no draw changes: every seed reproduces the stored `V8E_r_value_pre` and
`V8E_ach_to_value` exactly). Arms: c2 + GAME_HARD 2 + GAME_BASE -6.25 (`gb625`), and the same with `V8F_AV=0`.
Per-learner arrays are synthetic and stay in the working copy. Nothing under the programme's private research folder or
`a separate study` was opened. No world/score/targets/patterns edit.

## 1. What the band rests on, and on what scale

Band (.12, .30), re-stated 3 Nov (`reviews/2026-11-03-g2-rvaluepre-blind-target-review.md`). The review
keeps it **observed-scale** on both sides ("a latent-against-test version would scale by about 1/sqrt(.8) to (.13, .34),
and is not what the harness computes").

| source | role in the band | value instrument and reliability | achievement instrument and reliability |
|---|---|---|---|
| Garon-Carrier 2016 (Table 2, observed r): G2 .11, G4 .22 | lower edge (G2 + age rise), centre | ESMS intrinsic motivation, 3 items, 4-point; alpha .75-.81 quoted from Guay 2010 (Grades 1-3), not this sample | CAT (+, -, x, /); alpha .76 (G2), .81 (G4); NKT .79 (G1) (K25 addendum §5) |
| Lepper 2005: .27 with standardised tests, Grades 3-8 pooled | holds the upper edge | intrinsic motivation scale; alpha **not read** (K5 3.1) | standardised tests; reliability **not read** |
| TIMSS 2019 G4 liking, eta .19-.24 (derived), ~.21-.26 continuous | holds the upper edge | one 3-category "like" index; reliability not read | plausible-value category means (close to latent on the test side) |

So the ceiling .30 rests on the two sources whose instrument reliabilities are not in the repository; the one source
with stated reliabilities (Garon-Carrier) sets the floor and centre. All three are observed (attenuated) r.

## 2. The harness's own instruments (measured here)

- Value: `readout(value, .80)`, one seeded draw (rng 6262).
- Pre-test: 40 fresh items per learner. **Internal consistency .855** (odd/even split-half, Spearman-Brown, .849-.860;
  KR-20 .855). The two-day same-form retest (`SIG_retest_r`) is .905, higher because it shares items and the test-day
  state; split-half is the comparable quantity to a source's alpha.

## 3. V8E_r_value_pre recomputed (gb625, 5 seeds; per-seed SD ~.03, SE of the mean ~.013)

| reading | mean | per seed |
|---|---|---|
| as scored (one readout draw) | **.309** | .322 .308 .265 .334 .318 |
| r(latent value, pre) | .338 | |
| expected value at readout .80 (x sqrt .8; removes the draw) | **.302** | .318 .292 .276 .320 .304 |
| r(latent value, true pre-test score) = .338 / sqrt .855 | .365 | |
| at Garon-Carrier G4 instruments (value .78, test .81) | **.290** | .306 .280 .265 .308 .291 |
| same, value alpha at .75 / .81 | .284 / .296 | |
| at Garon-Carrier G2 instruments (value .78, test .76) | .281 | |
| at a value .80 / test .90 instrument (Lepper/TIMSS-like; **reliabilities not established**) | .310 | |

- The single readout draw adds +.007 to the 5-seed mean (.309 against its expectation .302). That part is harness
  noise and needs no source.
- At the reliabilities of the only source that reports them, the statistic is **.29 (.28-.30)**: inside the band, at
  about 1 SE under its ceiling. The miss does not survive there.
- At a high-reliability test (.90), the miss returns (.31). Whether that is the right instrument for the ceiling cannot
  be told: Lepper's and TIMSS's reliabilities were never read, and TIMSS's test side is near latent, which would raise
  the harness's comparable value, not lower it.
- **Verdict: not a robust miss and not a robust pass.** The harness artefact is real but small (.01-.03), the same size
  as the miss (.009) and the seed SE (.013). The statistic sits on the ceiling under every reading; no reading puts it
  near the centre (.21).

## 4. V8E_ach_to_value recomputed (band .09-.14, centre .115)

Source: Garon-Carrier Figure 2, a **latent** CLPM (both constructs latent; achievement adjusted for Block Design). The
harness reads latent value (no readout) against the observed pre-test, so only the pre-test side is attenuated.

| reading | mean | per seed |
|---|---|---|
| as scored | .098 | .110 .104 .077 .095 .103 |
| pre disattenuated at .855 (latent CLPM, as the source) | **.108** | .122 .115 .085 .106 .114 |
| pre replaced by true mean theta (`level_y2`) | .101 | |

The harness understates this row by about .01; the source-matched reading moves it toward its centre. The ability
adjustment in the source (achievement only) would, if anything, lower the source paths, so it cannot be applied to the
harness without the ability measure's reliability (suspended, PREREGISTRATION "ach -> value ability control: withdrawn
on the source").

**Together:** at the source's own scale both rows sit inside their bands (r_value_pre ~.29, ach_to_value ~.108). The
c_A trade-off of `value_pre_trace.md` remains (both still move together through f_bach), but the source-matched
harness leaves room on both sides that the scored harness does not.

## 5. Reverse-path rival: V8F_AV = 0 (switch exists: `V8F_AV`, practice effort's value weight; screen, spent seeds 0-4)

| statistic | gb625 | + V8F_AV 0 | band |
|---|---|---|---|
| V8E_r_value_pre (scored) | .309 | .263 | .12-.30 |
| r(latent value, pre) | .338 | .288 | |
| V8E_ach_to_value | .098 | .105 | .09-.14 |
| V8E_value_to_ach (report-only) | .077 | .055 | source ~0 (-.01, .02 ns) |
| V8E5_effort_on_value_given_sc | .289 | **.029** | .25-.45 |
| V8E_r_effort_pre | .295 | **.211** | .25-.35 |
| G2_partial | [sealed] | [sealed] | [sealed] to [sealed] |

- value -> practice effort -> learning carries about **.05 of the latent .338 (15%)**, twice the trace's "e" share
  (.026), because every part of value drives effort, not only the fixed interest e.
- AV = 0 is not a candidate: it takes two effort rows out of band. It sizes the rival only.
- The model's reverse path is **larger than the source's**: V8E_value_to_ach .077 (and .055 with no effort route left,
  so other value -> learning routes remain) against Garon-Carrier's -.01 / .02 ns. That row has no band; it is the
  one place where achievement -> value and value -> achievement are distinguished, and the model leans the wrong way
  for its age.

## 6. Next step

1. **Harness correction as its own decision, not for this candidate** (PROCESS §10 "corrections prompted by a
   candidate do not serve that candidate"; §19b). Two parts, separable:
   - (a) score the readout at its expectation (or average several readout draws) instead of one draw: pure noise
     removal, no source needed; .309 -> .302 here.
   - (b) put value, pre-test and any test-side statistics on the source's instrument (value alpha ~.78, test ~.81 for
     Garon-Carrier; latent pre for the CLPM row). This needs Lepper's and TIMSS's reliabilities read first, because
     they hold the ceiling, and the symmetric re-examination §10 (i) requires: every row of the family read against
     the same instrument (V8E2_r_sc_pre was already converted at the model's .91 retest; that should be re-checked
     against the split-half .855, and r_effort_pre and r_value_post read the same pre/post test).
   Effective from the next registration; the prompting candidate gets a counterfactual verdict under the old rows.
2. **The form question stands regardless.** No reading reaches the centre .21, and the reverse path (value_to_ach .077
   vs source ~0) is a second, unbanded mismatch carrying ~.05 of the correlation. A form change that lowers value's
   effect on learning, or makes value read a lagged accuracy summary, would address both; the cheap first step is a
   blind target review of a `V8E_value_to_ach` band (Garon-Carrier latent paths; K25 §5 target table "value ->
   achievement ~0-.05"), stated before any arm reads it.

Rule 10b: this check needs a ledger entry (`discovery_ledger.py --add`, source measurement-check, 10 runs).
