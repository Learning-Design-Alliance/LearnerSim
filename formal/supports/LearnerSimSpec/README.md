# LearnerSimSpec: the Lean specification of the simulator's code — spec of version 1.2.0

**Spec of version 1.2.0.** This library specifies LearnerSim's code at version 1.2.0 (tag `v1.2.0`; `SPEC.json`'s
`simulator_commit` is `8bef95a9104643c1dfe4b8758a165d7018cd47c6`, the code commit the release branch was cut from,
whose specified functions the tag carries unchanged; the release base in `model/release_base.py` is 1.1.0's, digest
`c6e49e9e1f3fa037`). The spec of version 1.1.0 was tag `v1.1.0`, simulator commit
`650ff54dfa67c250977b18bcda8c8f59339015c1`. It is frozen
with that release: a later release gets its own spec version, made by updating the definitions, their proofs and
`SPEC.json` together. It is not a second simulator. Each mechanism's state update is a Lean definition that
transcribes one code path, its invariants are proved against that definition, and the same invariants are tested on
the Python by property tests that run the real code. A CI check ties each definition to the code by hash.

Every constant is a symbol (a field of each file's structure `C`, named as in the code). No constant value appears in
any definition or proof, so no value, sealed or not, can enter the spec. The code's numerical guards (`1e-9`, `1e-6`,
`1e-12`) are symbols too.

    cd formal/supports
    lake exe cache get && lake build                          # builds LearnerSimSupports and LearnerSimSpec
    lake env lean -DwarningAsError=true Audit.lean > axioms.txt && python3 check_axioms.py axioms.txt
    cd ../.. && python3 tools/check_spec_drift.py             # the drift guard (standard library only)
    python3 checks/test_spec_properties.py                    # the property tests (needs hypothesis)

## First scope: the core updates

| file | specifies (code) | the definitions |
|---|---|---|
| `Memory.lean` | `model/world.py`: `decay_to`, `dur_kept`, `_g9_decay`, `_g9_m1_ret`, `_g9_set_ret`, `_g9_event`, `_g9_m1_event`, `_g9_add`, `space`, and `attempt`'s memory path | `ret`, `setRet`, `g9Decay`, `factor`, `floorOf`, `compStep`, `famStep`, `decayTo`, `newS`, `event`, `g9Add`, `spaceMult`, `space`, `practice` |
| `Practice.lean` | `model/world.py` `attempt`'s gain on a short item (`rate`, `_r188_no_halving`) | `effortBonus`, `retrieved`, `gen`, `gain`, `step` |
| `Observation.lean` | `model/world.py` `p_of` in `attempt`, `ability`, `known`, `respond`, `fires`, `readout`, `correct_error`; `model/response.py` `observed` | `ability`, `known`, `respond`, `eta`, `q`, `observed`, `fires`, `correctChance`, `misAfter`, `scAfter` |
| `SchoolDay.lean` | `model/world.py` `school_day`'s call structure, `effort`, `attribute` | `slots`, `domainDay`, `helpless` |
| `E3.lean` | `model/e3_core.py` `step`; `model/estimator.py` `run_filter` | `kappa`, `Lg`, `P`, `dPdS`, `d2P`, `gO`, `JoRaw`, `vv`, `Jo`, `J`, `g`, `mk`, `vk`, `vg`, `update`, `filterStep` |
| `DecayGap.lean` | no code of its own: theorems on `Memory.ret` and `Memory.compStep` | `expR`, `powR` (the two decay families the theorems compare) |
| `ClaimReader.lean` (1.2.0) | `model/claim_reader.py`: `decide`, `_lapse_tail`, `_nodes`, `lapse_mass`, `lapse_features`, `read_claims`; the switch `CLAIM_READER` | `mass`, `tail`, `margin`, `bandVerdict`, `never`, `e3Verdict`, `cutAdj`, `lapseScore`, `eta`, `node`, `lapseMass`, `lapseVerdict`, `verdict`, `nb2`, `isNew`, `isOld`, `pbar`, `LI`, `CI`, `features` |

`SPEC.json` lists, for each definition, the file, the functions it specifies, the SHA-256 of each function's source
(all module-level definitions of the name, in file order, so `attempt`'s XFER wrapper is included), the switch
settings the transcribed branches assume (49, read from the module defaults), and the property tests that back it.

**The call structure is part of the spec.** A proof about one function's arithmetic can be right and still say the
wrong thing about a run (#332: effort is computed once per day per domain, so a conclusion about effort applies across
days, not within a sitting). So the spec models when each function is called: `decay_to` once per school day at the
day's calendar time and again at any readout's time (`Memory.decayTo_split`), spacing only at a component's first
retrieval of a day (`Memory.space_same_day`, `practice_then_space`), effort read once per (day, domain) before the
sitting (`SchoolDay.taus_fixed`, `effort_ignores_outcomes`), helplessness reaching effort on the next school day after
one HELP_DECAY (`SchoolDay.helpless_ignores_today`, `helpless_next`), and E3's prediction of an answer read from the
evidence its previous answer left (`E3.predictive_ignores_gap`).

## What is proved (170 theorems, standard axioms only)

- **Memory.** Ret lies in (0, 1] and never rises with time (`ret_pos`, `ret_le_one`, `ret_antitone`); a fall of ret
  never raises theta and never takes it below `min(theta, theta0)`, and away from the clip moves it by exactly
  `G (new - ret)` (`setRet_fall_le`, `setRet_fall_ge`, `setRet_fall_eq`); a rise is capped at the limit
  (`setRet_le_limit`). `decay_to` never raises theta and keeps it at or above theta0 (`decayTo_θ_le`,
  `decayTo_θ0_le`). **Two calls are one above the floor** (`decayTo_split`: theta, G, ret and familiarity), using
  `factor_mul` and the one-call closed forms `decayTo_above`, `decayTo_below`; **where the labile fall crosses the floor
  between two calls, the split keeps more**, by `(1 - f₁)(F - θ - G (n₂ - ret))` (`decayTo_split_crossing`), and that
  region is reached for every value of the constants (`crossing_witness`). An event sets ret to 1 and `tev` to its
  time and gives back the labile loss under the limit (`event_ret`, `event_restores`); a success never lowers the
  stability (`newS_success_ge`); spacing changes the half-life only on a new day and never past HALF_MAX
  (`space_same_day`, `space_le_max`); after a counted retrieval ret is 1, and `tev` and `last_prac` are the day
  (`practice_ret`).
- **A constant log gap means equal decay rates** (`DecayGap.lean`, added 11 Dec 2026). Under an exponential law
  `a exp(-k t)` or a power law `a (1 + t / h)^(-k)`, two learners' log recall differs by the same amount at two distinct
  delays exactly when their decay rates are equal, and the gap is then the starting-level difference `log (a₁ / a₂)`
  (`expR_gap_two_iff`, `expR_gap_const_iff`, `expR_gap_level`, `powR_gap_two_iff`, `powR_gap_level`). On the spec's
  definitions: the labile term `G ret` read a delay after each learner's last event has a constant log gap exactly
  when the stabilities `S` are equal, and it is then `log (G₁ / G₂)` (`labile_gap_two_iff`, `labile_gap_level`); the
  durable excess over the floor after `decay_to`'s step from the last practice is `(theta - floor) / (1 + t / half)`
  (`compStep_excess`), and its log gap is constant exactly when the half-lives are equal (`durable_gap_two_iff`,
  through `hyp_gap_two_iff`). So a gap that holds from minutes to weeks is a difference in starting level, not in decay
  rate. These are statements about each forgetting term, not about the answer chance, which reads theta through the
  observation model. Property tests `test_labile_log_gap` and `test_durable_log_gap` run the same statements on
  `_g9_m1_ret` and `decay_to`.
- **The practice gain.** Non-negative (`gain_nonneg`); rising with effort and falling with overload at fixed
  `retrieved` (`gain_mono_tau`, `gain_anti_overload`); the effort bonus falls with the predicted chance and is bounded
  (`effortBonus_anti`, `effortBonus_bounds`); the step never lowers theta, keeps it under the limit when the gain is at
  most L, shrinks the distance to the limit by `1 - g / L`, and is fixed at or above the limit (`step_ge`,
  `step_le_limit`, `step_gap`, `step_fixed`, `step_strict`, `step_mono_g`).
- **The observation model.** The answer chance is a probability and at least chance on multiple choice (`respond_mem`,
  `q_mem`, `observed_mem`); it rises with the logit (`observed_mono`, `p_mono_eta`), the logit rises with effort and
  falls with overload (`eta_signs`), ability and the known chance rise with theta (`ability_mono`, `known_mono`). A
  misconception correction never switches a fragment on and can switch it off (`misAfter_le`, `scAfter_ge`,
  `fires_after_imp`, `fires_switched_off`).
- **The school day.** `slots_taus`, `taus_fixed`, `effort_ignores_outcomes`, `helpless_ignores_today`,
  `helpless_next`; `postError_within_sitting_positive` and `postError_hyp_met` (below).
- **E3.** The site precision is positive (`Jo_bounds`, `J_pos`); one answer's moment-matched variance is
  `v - v² J_o ∈ [(1 - 0.95) v, v)` (`post_var`) and its mean `Sm + v g_o` (`post_mean`); a correct answer never lowers
  the evidence's value and a wrong one never raises it (`g_sign`); the predictive mean is a precision-weighted mean of
  prior and evidence (`mk_weighted`, `rho_mem`), its variance is positive and its residual part falls with evidence
  (`vk_pos`, `resid_anti`, `vg_mem`); an update loses no precision beyond the decay (`update_prec`); an answer's
  prediction ignores the time since the component's last answer (`predictive_ignores_gap`). With one component the
  predictive mean is the Gaussian posterior's (`mk_one`); decaying the evidence before the read (`decay_read`) leaves it
  unchanged at zero gap (`predictive_mean_decay_one`) and never raises it when the evidence sits at or above the prior
  mean (`predictive_mean_decay_le`).

- **The claim readers** (`ClaimReader.lean`, added 11 Dec 2026 for version 1.2.0, whose default reader is LAPSE-RLC,
  D0075). The domain curve and the normal survival function are parameters, with the order hypotheses each theorem
  states; every constant (the cut, `τ`, the review band, `N`, `θ`, `σ`, `m_learner`, `m_component`) is a symbol.
  *E3's claim* (`decide`): its mass is a probability, never falls with the posterior mean and never rises with the
  crossing (`mass_mem`, `mass_mono_s`, `mass_anti_r`, `tail_anti`); the margin rule at the lower quantile is the mass
  rule (`e3_mass_iff_quantile`, which is `ClaimQuantile.claim_via_lower_quantile` on these definitions), so outside the
  review band an issued claim has mass at least `τ` and a withheld one below it (`e3_issue_mass`); no answer, no claim
  (`e3_ineligible`); a cut at or below the floor issues and a cut the curve never reaches does not (`e3_certain`,
  `e3_never`). *LAPSE-RLC*: each node's threshold `(c - p fl) / (1 - p)` is exact, `D = (1 - p) f + p fl ≥ c` exactly
  when `f` reaches it (`lapse_event_iff`), and `D` lies between the floor and `f` (`lapseScore_between`); the threshold
  is the cut with no lapse or a floor at the cut, and otherwise rises with the lapse above the cut (`cutAdj_zero`,
  `cutAdj_floor`, `cutAdj_mono`, `cutAdj_ge`, `cutAdj_gt`); every lapse lies in (0, 1) (`node_pos`, `node_lt_one`);
  the mass is a probability, never falls with the posterior mean, never rises with the linear predictor, and raising one
  input moves it against the sign of that input's coefficient (`lapseMass_mem`, `lapseMass_mono_s`,
  `lapseMass_anti_eta`, `mass_raise_pos`, `mass_raise_neg`). The features: `NEW` and `OLD` never both on and both off
  while the component is taught (`isNew_add_isOld`, `taught_reference`); `|LI| ≤ U / (U + m_learner) < 1`, LI never
  falls with the learner's errors and is zero at the cohort's rate or with no answers (`LI_bounds`, `LI_mono_E`,
  `LI_zero`, `LI_no_answers`); CI never falls with the pair's errors and is zero with no excess errors (`CI_mono_O`,
  `CI_zero`). The decision: on a cell with no taught neighbour it is E3's (`lapse_nb0`); otherwise issue, review and
  withhold are exactly the band rule on `mass - τ` for a cell with an answer (`lapse_issue_iff`, `lapse_review_iff`,
  `lapse_is_mass_rule`), and no reader issues without an answer (`verdict_ineligible`); the default is LAPSE-RLC, an
  unannounced claim (`default_unannounced`). **The rival pair with E3's claim**, the reader it replaced: LAPSE-RLC's mass
  is at most E3's at the same posterior (`lapseMass_le_e3`), strictly where the floor is below the cut and the tail
  falls past it (`lapseMass_lt_e3`), and equal when the floor is the cut (`lapseMass_floor`); so where LAPSE-RLC issues
  a claim with a taught neighbour E3 issues it or sends it to review, never withholds it (`rival_lapse_issue_e3`), and
  they differ only where E3 issues and LAPSE-RLC reviews or withholds. Nothing here is about calibration (P4): which
  reader is calibrated on unannounced truth is a question for studies. Property tests `test_claim_lapse_threshold`,
  `test_claim_lapse_mass`, `test_claim_lapse_features` and `test_claim_reader_verdicts` run the same statements on
  `_lapse_tail`, `lapse_mass` (with the fitted `θ` and `σ`), `lapse_features` and `read_claims`.

## The existing `formal/supports` theorems, restated

Restated against the spec's definitions (the old statements are kept unchanged):

| existing | restated as | how |
|---|---|---|
| `MemoryM1.setRet_fall_ge`, `setRet_le_limit` | `Memory.setRet_fall_ge`, `setRet_le_limit` | re-proved on the spec's `setRet`; `setRet_toM1` shows the two definitions agree |
| `MemoryM1.decayTo_closed` | `Memory.decayTo_closed` | `decayTo_θ_eq_M1`: the spec's `decayTo` is MemoryM1's after the familiarity step, with the guard at `1e-9` and the call past `w.decay_cal` |
| `MemoryM1.total_conserved` | `Memory.total_conserved` | through `setRet_toM1` |
| `MemoryM1.m1S`, `spaceHalf` | `Memory.newS_eq_M1`, `space_eq_M1` | the spec adds what MemoryM1 left to the caller: `Rt` computed at the event, and `space`'s new-day guard |
| `MemoryReach.event_restores`, `spaceHalf_le_max` | `Memory.event_restores`, `space_le_max` | re-proved on `event` and `space` |
| `RivalsRound2.respond_mono`, `known_rise_lowers_answer` | `Observation.respond_mono`, `known_rise_lowers_answer` | `respond_eq_R2` |
| `RivalBacklog.postError_shift_nonneg_iff` | `SchoolDay.postError_across_days` | its algebra stands across days; its within-sitting reading does not (below) |

Not restated: results about switches that are off on the 1.1.0 base (`MemoryM1.consMove`, `consFall`,
`consKept_mono_K` for G9_CONS; `r30Half` for R30_RET_HALF; `gapDrop` and its results for GAP_DROP), the lesson
half-life (`lessonHalf`: lessons are outside the first scope), results stated on closed forms or small models rather
than on code (`MemoryM1.after_*`, `MemoryReach`'s regions, the rival files), and the claim-curve results
(`DomainMonotone`, `ReviewBand`), which concern E3's claim curve (`DomainMonotone` gives the increasing curve
`ClaimReader`'s theorems take as a hypothesis; `ReviewBand` bounds the crossing's numerical error, not modelled there).
`ClaimQuantile.claim_via_lower_quantile` is restated as `ClaimReader.e3_mass_iff_quantile`, and P3 of
`ScopedMasteryClaim` as `e3_issue_mass` (E3) and `lapse_is_mass_rule` (LAPSE-RLC, on its unannounced event).

## Where the code and an existing theorem's assumptions disagree

1. **The post-error change within a sitting is not signed** (`RivalBacklog.postErrorShift`'s docstring, and §19 of
   `formal/supports/README.md`, which read it as `−g (1 − fl) ≤ 0` within a sitting because effort is fixed for the
   day). The effort part is right (`taus_fixed`). But the same `attempt` that records a misconception error on a trap
   item calls `correct_error`, which lowers the fragment's priority and raises the schema's cue; the fragment's
   readout is a stable threshold, so the correction can switch it off for the rest of the sitting. The next trap answer
   on that component and framing then has chance `p` where, after a success that triggered no correction, it had 0
   (`postError_within_sitting_positive`; its hypothesis is met for any theta the success leaves,
   `postError_hyp_met`). A second within-sitting channel, not proved here: an ability attribution raises
   `goal_state[., d, PAV]` at once, and `goals` feeds the help request's propensity on the next attempt.
   A third, also not proved here (found 9 Dec 2026 for `experiments/post-error-split`): on an uncued item, a confusion
   trains discrimination by `1 + DISC_ERR` times a correct choice's increment (`attempt`, `IL_D1` on at the release
   base), so the gap is not signed on uncued items either. The post-error target is split accordingly: misconception-trap
   items (either sign) and other items in cued practice (at most zero, the one cell that separates the rival).
2. **The memory closed forms assume one `decay_to` call per gap.** `MemoryM1.decayTo_closed`, `after` and
   `MemoryReach`'s region results (`decayTo_below_floor`, `labile_cone`) state theta after a gap crossed by one call.
   `school_day` calls `decay_to` every school day and readouts call it at their own times. Above the floor this changes
   nothing (`decayTo_split`). Where the labile fall carries theta across the floor within a gap that is crossed by
   several calls, each earlier call has already moved theta part of the way to the floor and kept G shrunk, and the run
   keeps more than the one-call closed form (`decayTo_split_crossing`, `crossing_witness`). The property test confirms
   both on the real code (equality in the above-floor region; never lower elsewhere).
3. **E3 predicts an answer from undecayed evidence.** With the defaults (`decay_read` False, no gap term) an answer's
   predictive mean, variance and P are those left by the component's previous answer, whatever time has passed
   (`predictive_ignores_gap`; tested by moving later answers later). The forgetting law reaches the evidence only after
   the answer. `model/estimator.py`'s docstring records this as the lazy decay; the design note it cites says the
   evidence "decays before it is read". Claims read at a claim time are not affected (`sites_at` decays to the claim).
   With `decay_read` on, one component, the decayed forecast's mean is never above the lazy one when the evidence sits
   at or above the prior mean, and equal at zero gap (`predictive_mean_decay_le`, `predictive_mean_decay_one`; property
   test `test_e3_decay_read_forecast`). Held-out answers did not decide between the two reads (9 Dec 2026): decaying
   first scored better on KDD Cup Bridge to Algebra 2006-07 and worse on ASSISTments 2017, so the default stays lazy.

Two notes on `model/claim_reader.py`, found writing `ClaimReader.lean` (the code is unchanged; reported, not fixed):
its docstring gives `pbar` as "0 for a learner with no unannounced answer", but `pbar` is the cohort's rate that day and
is 0 only when the whole cohort has no unannounced answer that day; it is the learner's `LI` that is 0
(`LI_no_answers`). And the fitted coefficient of `LI` is negative, so a learner with more unannounced errors than the
cohort is given a smaller lapse and a larger mass (`LI_mono_E` with `mass_raise_neg`); the docstring states no
direction, so this is not a contradiction, but it is the opposite of the reading the name suggests. Both are now
written in the docstring (11 Dec 2026; the code is unchanged): the research programme traced the sign to `LI` standing
in for a skill term the model lacks (raw errors index a weaker learner; with the logit of E3's domain score added to the
fit, `LI`'s coefficient turns positive, as the simulated world's own lapse does), and found that on the fit's worlds the
term adds few claims, each meeting the cut.

One more property of the code, not a disagreement with an existing theorem: effort's effect on a recalled answer's
gain is not signed. `gain` rises with `sigmoid(1.5 + tau)`, but `retrieved`'s effort bonus falls with `p`, and `p`
rises with tau through `ZETA tau` in the logit. `gain_mono_tau` holds at fixed `retrieved`, which is how it is stated.

## Since the tag

The hashes in `SPEC.json` were re-recorded for 1.2.0 at the commit above (six functions moved since 1.1.0:
`school_day`, `_g9_m1_event`, `attempt`, `rate` and `attribute` in `model/world.py`, and `run_filter` in
`model/estimator.py`), and the `unchanged` records that carried each change are kept as their history. Between
`v1.1.0` and 1.2.0, `model/world.py` gained branches
behind switches that are off by default (`DUR_FORM` in `decay_to` through `dur_kept`; `G9_CONS` 3's marks in
`_g9_event` and `_g9_add`). With those switches off, the specified functions compute what they computed at the tag;
the switch settings are recorded in `SPEC.json` and checked.

## The drift guard (`tools/check_spec_drift.py`, in CI)

It fails when a specified function's source no longer has its recorded hash, a recorded switch default changes, or a
named function or Lean definition is missing, unless the change is marked unchanged. It also fails when a definition
names a property test that is not a function of the test file or is missing from the file's `TESTS` list, so would
never run (added 11 Dec 2026; it found `decayTo`'s `test_school_day_calls` named and never written, now written). To change specified code:

- **if the spec changes**: update the Lean definition and its proofs, then the function's hash in `SPEC.json`
  (`python3 tools/check_spec_drift.py --show` prints recorded and current hashes);
- **if it does not** (a comment, a refactor, a branch behind a switch that is off): add to `unchanged` a record
  `{"file": ..., "function": ..., "from": <recorded hash>, "to": <current hash>, "reason": "..."}` (for a switch,
  `"switch"` in place of `"function"` and JSON values as `from` and `to`). Records chain.

## Candidates stay where they are

The candidate mechanisms (a tacit stage, poly-motivation, derived parent claims, uncertainty and faith, dissonance and
belonging) stay in their files in `LearnerSimSupports` (`TacitPolymotive`, `ParentClaims`, `UncertaintyFaith`,
`DissonanceBelonging`) until one is adopted into the release base; then it is specified here, in the spec of the
version that adopts it.

## The spec of version 1.2.0

LearnerSim 1.2.0's release base changes no specified function's behaviour: `model/release_base.py` is unchanged since
`v1.1.0`, and every change to specified code since the tag is a branch behind a switch or option that is off by default
(the `unchanged` records in `SPEC.json`; `DUR_FORM` and `G9_CONS` 3 before them, under "Since the tag"). LAPSE-RLC, the
1.2.0 default claim reader, is in `model/claim_reader.py`, specified in `ClaimReader.lean` (with E3's claim decision,
the reader it replaced; added 11 Dec 2026). So the 1.2.0 spec is the 1.1.0 spec plus `DecayGap.lean` and `ClaimReader.lean`. The cut-over was made in the 1.2.0
release pull request: `spec_version` 1.2.0, `simulator_commit` the release branch's code commit, every hash
re-recorded there (`--show`) with the `unchanged` records kept as the history, and this file's and the Lean headers'
version lines changed.

## Next scope

Lessons (`lessons`, `_g9_study`, `_g9_wrap`, `_r56_wrap`), the motivation updates (`attribute`'s other effects, `weekly_beliefs`,
`value_update`), quitting (`quit_chance`) and E3's claim-time posterior and curve (`sites_at`, `to_ref`, `gauss_summary`; the decision
on them is in `ClaimReader.lean`), in that order.

Written by Claude Code.
