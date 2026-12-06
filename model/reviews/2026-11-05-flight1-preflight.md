# Flight 1 pre-flight check (rig 3b), scoped to flight 1: candidate, rule, and the spent-seed GO pass (DRAFT, before any run)

Written 5 Nov 2026 by a worker agent of the main session, before any run of this candidate. PLAYBOOK §5d–5e (rig 3b: "on
the subsystems the flight needs"), (scope), (GO margin), (graded scoring), (cross-rival check),
(AT4_r and P8 after the fresh-eyes audit). Scorer `score_flight1.py`; job `a working note not in this repository` (resume:
`a working note not in this repository`); gated set `out/flight1-gated-rows.json`; prior `out/ledger/prior-flight1-go.json`. Everything
in the v8h registration (`reviews/2026-11-04-v8h-registration.md`) stands unless this file changes it.

## 1. The candidate

**The v8h stack, unchanged**, with the value constants at their current values (nothing staged from the value re-fit,
): `S = V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8E2_PSI=0.0,V8F_CA=0.30,
GAME_HARD=2.0,GAME_BASE=-6.25,OBS_2PL=1,HARV_MAP=0.0,HARV_PAP=0.0`.

**Every staged fix that touches a flight-critical row**, applied in memory by `score_flight1.apply_staged()` and
`staged_registry()` (never written into `targets.py`, so every past scorer re-scores unchanged):

| Fix | Decision | In this registration |
|---|---|---|
| Estimand-audit staged fixes (`STAGED_ESTIMAND_1`, as amended) | | yes, via `staged_check.overlay` (as v8h) |
| HARNESS_1104 (LC on `LC_rho_cr_mid`, sign band) |, STAGED_PATH_1 | yes, every patterns run |
| HARNESS_P8REL = 1; P8 counted on `P8_pre_post_dis` against the blind band **[[sealed], [sealed]]** |; `reviews/2026-11-05-blind-band-P8.yaml` | yes. The observed `P8_pre_post` [[sealed], [sealed]] is printed with its counterfactual and still feeds P8's harm rule |
| W1_INDEP_SITTING = 1 | | the estimator harness's setting (`estimator_recovery.py`, default 1). No simulator run reads it; it governs the estimator flag quoted in §6 |
| C1 and C2 iAFM held-out tests, HARNESS_IAFM = 1 (`targets.STAGED_HELDOUT_1`) | | yes, every patterns run (base and arms). Floor met (`out/audit/iafm-floor.json`) |
| IL1_d1's re-derived band [[sealed], [sealed]] (`STAGED_GRADES_1`) | | yes (band task applied, role recomputed). IL1_d1's mapping is provisional, so the registry reports it, not counts it |
| graded scoring and the target registry | (David) | yes, `graded_scoring=True`, `target_registry=True`; old and new harmed sets printed side by side |
| AT4_r's sign band, fit-only, not counted | | yes: the re-derived [[sealed], [sealed]] that v8h applied is **not** applied |
| V8E5_effort_on_value_given_sc report-only | | yes |

Not applied (reasons in `apply_staged`): AT5_d (harness change not built); the report-only and
sign-only rows (no staged check on spent seeds); anything from the value re-fit. Owed and not on flight 1's path:
OBS_2PL's G1R_pap re-fit (G1R_pap is a goals row, report-only here).

## 2. Arms and seeds

- Harness on every patterns run: `patterns.HARNESS_1101=1, patterns.HARNESS_1101B=1, patterns.HARNESS_1104=1,
  patterns.HARNESS_P8REL=1, patterns.HARNESS_IAFM=1` (P8REL draws on its own branch stream and IAFM reads the logs, so
  neither changes a run's draws).
- Tags: base `base-f1` (harness only), candidate `f1` (patterns and self-concept), near-null `f1-psi05` (ψ .05), matched
  arms `f1-h30`, `f1-h78` (shift-gated, k 2), memory rivals `f1-mem-r1`, `f1-mem-r2`, `f1-mem-r3` (the memory ensemble's
  arms, set as environment variables).
- Null for the counted tests: the base re-run, except C1 and C2, whose null-first condition is the detection floor's
  null worlds (F4 no learning fails C2 dir; F5 mastery fails C1 dir): the base carries the same learning mechanism and
  is no null world for a clause about learning per opportunity (`FloorNullBand`).
- **Spent-seed GO pass: seeds 0–4.** Counted seeds, only after a clean GO and the review: **62–66** (reserved, unspent).

## 3. The gated rows (computed, not chosen)

`python3 score_flight1.py --gated --write` computes them from the cones and writes `out/flight1-gated-rows.json`; the
scorer recomputes the set at scoring time and refuses to score if the cone or the set has moved.

- Flight 1's cone: `flight_readiness.compute()` → `flights[next-answers].cone` (19 mechanisms; unchanged against the
  committed `flight.yaml` block). Its needed subsystems: answering, observation, estimation, memory, structure,
  misconceptions, effort (list; `flight_readiness` labels all seven "flies flagged").
- A row's **owners**: the mechanisms whose held-out test it is (`model-map.json`, via `held-out`) and the mechanisms
  owning a constant fitted on it (`tuned_by` × `mechanisms.yaml` constant names). A row is **gated** when an owner is in
  the cone, or when a decision adopted it for flight 1 (C1, C2:). Owners, not reach: every row in the model is
  reached by a cone mechanism through the graph's input and empirical cones, so reach would gate the value rows too.
- **Gated (49):** every held-out row, the four iAFM keys, and five calibration rows owned by effort-state:
  V8E_r_effort_pre (.25, .35), V8F_TE1_r_effort_score (.05, .30), V8F_TE3_effort_given_sc (.015, .21),
  V8E4_PF2_value_direct (−.10, .06), RE2 (.03, .13).
- **Report-only (23):** the value rows (owned by value-achievement: r(value, β), value stability, class support,
  r(P, value) within, EY4, VS6, ach → value, r(value, pre)), the self-concept rows (DV1, BF1, BF2, DC1–DC4, RE1, RE4,
  V8E2_r_sc_pre), P2-SC (no owner; drops it), and V8E5 (by).
- For the reviewer: V8E4_PF2_value_direct is named for value but its fitted constant is owned by effort-state, so the
  computation gates it. That is the rule doing what it says, not a choice; if the reviewer finds the ownership record
  wrong, the fix is in `mechanisms.yaml`, and the gated set is recomputed before the counted run.

## 4. Verdict rule (written before any run)

- **Counted tests:** every gated held-out row with a band under the overlay, rule "band", 4 of 5 seeds and the pooled
  mean in band, null first. The registry and grading keep only acceptance-graded keys; at the time of writing
  that leaves **three**: C1 dir `IAFM_theta_below_mastery` (−∞, [sealed]), C2 dir `IAFM_delta_positive` ([sealed], ∞), and
  `P8_pre_post_dis` [[sealed], [sealed]]. Every other gated held-out row prints its counterfactual (30 moved: provisional
  mapping or a fit-band / report-only grade).
- **Gated calibration:** the five effort rows above, pooled, each in its band.
- **Harm:** gated (k 1.5) against a harm reference rebuilt under this overlay from the same pooled base
  runs 32–56 (`out/harm-reference-f1.json`, pinned by sha256 in each result); no-veto set applies. Harm is
  checked on **every** carried pattern: a value or motivation pattern can block by harm, never by a band or a margin.
- **Value and motivation rows:** printed report-only with band status and the counterfactual "if gated".
- **Near-null (ψ .05) and matched (h30, h78) arms:** as v8h (verdict + calibration compare; shift-gated, k 2).
- **GO:** `python3 score.py --go score_flight1 --seeds 0,1,2,3,4`. GO only if the scorer would pass and every
  gated row (counted tests and gated calibration) sits ≥ 1 between-seed SD inside each finite edge. GO with a row
  inside its band but under that margin is **GO (advisory)**: it stops here and goes to triage with the edge rows
  listed. NO-GO stops the work.
- **Staging, pre-stated:** stage A runs base, candidate and the candidate's self-concept file. Any gated row out of its
  band on stage A, or vetoing harm, is **NO-GO** and stage B is not run. Otherwise stage B (ψ .05, h30, h78) runs and
  `--go` decides. Stage C (memory rivals on spent seeds, the dry run) runs only after a clean GO and decides
  nothing.

## 5. The cross-rival check, for the counted run

Every flight prediction is computed under each carried rival, and the flight states only the ones on which the rivals
agree. Predictions: flight 1's proxies (LF_rt on its sign band, LC_rho_cr_mid on its sign band, P5_item_repeat
([sealed], [sealed]), IL1_d1 [[sealed], [sealed]]) and the three counted tests. Rivals: the memory ensemble's r1 (power law, no floor),
r2 (savings), r3 (interference clock), each as a full arm on the counted seeds. A prediction is **rival-independent**
when the candidate and all three rivals agree on in band (pooled mean); otherwise **RIVAL-DEPENDENT**, and the flight
may not state it. The estimator flag (`traces/estimator_flag.json`, W1_INDEP_SITTING = 1, posterior variance × 1.5) is
not a rival spread: none of these statistics reads the estimator's interval, so each is printed beside the flag's
measured miscalibration, and flight 1's coverage and false-mastery predictions on real learners are estimator-dependent
by construction. (false mastery for slow and fast learners separately) is not computed by Part J: an open
build item before the flight, not before this verdict. The cross-rival check qualifies what the flight may state; it
does not change the pass/fail of the counted verdict.

## 6. The counted verdict string (counted seeds 62–66, only after a clean GO and the review)

`score_flight1.verdict_string()` prints exactly one line:

> FLIGHT 1 PRE-FLIGHT (rig 3b): {PASS | FAIL}: counted real tests k/3 pass (each named pass or fail); gated
> calibration {held | NOT held}; vetoing harm {none | list}; near-null and matched arms {same | DIFFER}; cross-rival:
> m of 7 flight predictions rival-independent.

PASS requires every counted test to pass, the gated calibration held, no vetoing harm, and the near-null and matched
arms the same (the scorer's adoption rule). A FAIL on a held-out real test goes to triage with a fresh-eyes audit first
(PROCESS 28). Flight 1 may then be flown only on the rival-independent predictions.

## 7. Prior (recorded before any run; `out/ledger/prior-flight1-go.json`)

P(GO) = .07; P(GO advisory) = .05; P(NO-GO) = .88. Why: read in the decision ledger while assembling this file,
records that reliability-matched the v8h stack read P8_pre_post_dis [sealed]–[sealed], above even the looser envelope
[.867, .937]; the blind band [.872, .922] is narrower. No iAFM value on this stack has been read. v8h's stage A had no
gated harm and its effort rows inside their bands. Disclosure: that P8 read is a spent-seed value of a counted key,
seen before this rule was written; the band itself was derived blind.

## 8. Review before counted seeds (only after a clean GO)

PROCESS §7 and §10: an independent diff review of `score_flight1.py` (the gated-set computation, `FloorNullBand`, the
registry overlay for `P8_pre_post_dis`), the harm-reference rebuild, `a working note not in this repository`; and the cross-model adversary
(`adversary.py --bears-on registration`). This worker does not launch it: on a clean GO it writes the brief
(`reviews/2026-11-05-flight1-preflight-review-brief.md`) and stops.

## 9. Result of the spent-seed pass

Stage A, seeds 0–4 (`out/flight1-go-stageA.md`, `.json`; scorer log `out/consolidate/flight1-go-stageA.log`; harm
reference sha256 …85dd; no traceback in any run's own log): **NO-GO.**

- **Counted real tests: 1 of 3 pass.** C1 dir `IAFM_theta_below_mastery` −[sealed] (5/5 in (−∞, [sealed])): pass. **C2 dir
  `IAFM_delta_positive` [sealed] (0/5 in [[sealed], ∞); SD [sealed], −[sealed] SD from the edge): fail.** **`P8_pre_post_dis` [sealed]
  (0/5 in [.872, .922]; SD .009, −4.0 SD): fail.** Both misses are the base's too (base-f1: .043 and .973), so neither
  comes from the value stack: they sit in the answering/learning and memory/observation subsystems flight 1 needs.
- **Gated calibration held** (all five effort rows in band): V8E_r_effort_pre .299, V8F_TE1 .111, V8F_TE3 .110,
  V8E4_PF2 .036, RE2 .074.
- **No harm**, registered or under graded veto set (old and new harmed sets both empty).
- Report-only (value and motivation): V8E_r_value_pre .285 out of (.168, .271); four rows inside their bands at the
  edge. Would not have decided under this registration's scope.
- The other 30 gated held-out rows printed their counterfactuals as registered; none was read beyond that print.
- Prior P(NO-GO) .88 (recorded before the run). By §4, stage B (ψ .05, h30, h78) and stage C were not run, no review
  brief was written and no counted run was made: **seeds 62–66 stay unspent.**

Registry repair made during the pass (the main session's heartbeat flagged it; committed before stage A was scored): C1/C2's
`first_outcome_read` now records git's first committed output (this pass's seed-0 runs), `out/flight1-gated-rows.json`
(names only) joins the registry's names-only maps, and a staged target first read by its adopting registration
(`active_in`, committed before the read) needs no blind re-grade. `target_registry.py --check`: 0 problems.

For the main session (none of it done here): triage both misses with a fresh-eyes level 1–4 audit first (PROCESS 28).
C2 is new: the simulator's iAFM learning rate per opportunity (.04–.05 on base and candidate) is a third of the source's
lower bound; the floor recovered planted rates, so the estimator is not the first suspect, the harness's opportunity
definition and the model's per-attempt gain are. P8 reliability-matched stays above the blind band (already
recorded it as a real miss above level 4).

## Amendment 1 (5 Nov 2026): attempt 2 under, written before any attempt-2 run

Attempt 1's rule and result (§1–§9) stand as the record. Attempt 2 changes only what decided; every
other part of §1–§8 applies unchanged. Scorer `score_flight1.py` with `ATTEMPT = 2`; job `a working note not in this repository` (stages
H, A, B, C); prior `out/ledger/prior-flight1-a2-go.json`.

**A1. Candidate.** The attempt-1 candidate plus **OCC_SD = 0.32** (registered in `constants.yaml` as sourced, soft, from
`reviews/2026-11-05-occ-sd-source.md`; world.py's default stays 0, so the base is unchanged). Candidate tag `f1occ`
(`f1occ-psi05`, `f1occ-h30`, `f1occ-h78`, `f1occ-mem-r1..r3`); the base is `base-f1`, whose attempt-1 runs on seeds 0–4
carry no candidate switch and are reused. Harness on every new patterns run adds `patterns.HARNESS_OCCRT=1` (own branch
streams; no run's draws move). `CANDIDATE_SWITCHES` and `CANDIDATE_FIXES` (P8_pre_post_dis ← OCC_SD) are declared in the
scorer for the precheck. **P8 is scored once, at 0.32: no re-tuning.** If it fails, that is the finding.

**A2. Bands.** C1 and C2 read the re-derived direction bands now in `targets.STAGED_HELDOUT_1` (`reviews/2026-11-05-blind-bands-C1C2.yaml`, `reviews/2026-11-05-blind2-iafm.yaml`): C1 dir `IAFM_theta_below_mastery`
(−∞, [sealed]], C2 dir `IAFM_delta_positive` [[sealed], ∞). The size keys `IAFM_theta` [[sealed], [sealed]] and `IAFM_delta`
[0.033, 0.220] are fit bands: printed with their counterfactuals, never counted. P8 stays on `P8_pre_post_dis` [[sealed], [sealed]].
The gated set is recomputed and unchanged (`out/flight1-gated-rows.json`, 49 gated, 23 report-only).

**A3. Harness check first (stage H).** Before the precheck and any GO run: candidate (`f1occ-hc500`) at N 500 on
spent seeds 0, 1, 2; the statistic `OCC_retest_drop` = (r_same − r_week) / r_same, r_same between two fresh random
40-item maths forms in one sitting at P8's pre time point, r_week the mean r of each with a third form after five school
days (one calendar week), on a branch. **PASS if the 3-seed pooled mean is in [.03, .08]; otherwise FAIL: stop and
report**, nothing else runs. The base at N 500 (`base-f1-hc500`, OCC_SD 0) is printed beside it as the null (a week of
true change alone), decides nothing. Only the three `OCC_*` keys of those runs are read.

**A4. Then the precheck (with BASE-FAIL), then the GO pass** on spent seeds 0–4, seed by seed: after each seed,
`score.py --go score_flight1 --sequential` applies rule (historical between-seed SDs of the base, at least 3 seeds
unless a row is out by more than 5 such SDs) and stops NO-GO-EARLY when the verdict can no longer change. Stage A's
verdict, stage B and `--go` as in §4. NO-GO stops; GO (advisory) stops with the edge rows; only a clean GO goes on to the
review brief (§8), and then this worker stops: the main session launches the reviewer. Seeds 62–66 are not touched.

**A5. Every key this registration reads** (guard (b)). Gated: `AT1_d`, `AT3_beta`, `AT3_quit`, `AT4_r`, `AT5_d`,
`B1_test`, `D1_interactivity`, `D1_trap`, `G2_partial`, `G3_pap`, `G4_map`, `G4_skip`, `G4_wa`, `H1_bottom_1101b`,
`H1_top_1101b`, `IAFM_delta`, `IAFM_delta_positive`, `IAFM_theta`, `IAFM_theta_below_mastery`, `IL1_d1`, `KPa_intuitive`,
`KPg_gap`, `LA_diff`, `LA_r`, `LC_rho`, `LF_rt`, `M4_density`, `N2_bottom`, `NWa_r`, `P10_spurt`, `P10_var_ratio`,
`P1_gain_1101b`, `P1_share_1101b`, `P3_d10`, `P4_expert`, `P4_novice`, `P7_level_ratio`, `P8_pre_gain`, `P8_pre_post`,
`RE2`, `RF1_d`, `TF_ratio`, `TG_routine`, `TK_trap`, `V8E4_PF2_value_direct`, `V8E_r_effort_pre`,
`V8F_TE1_r_effort_score`, `V8F_TE3_effort_given_sc`, `Z3_increase`. Report-only: `BF1_context`, `BF2_ratio`,
`DC1_near`, `DC2_far`, `DC2_gap`, `DC3_far_ratio`, `DC3_near_ratio`, `DC4_near_minus_far`, `DV1_r_maths_verbal`, `P2-SC`,
`RE1`, `RE4_coef`, `RE4_r`, `V8E2_r_sc_pre`, `V8E5_effort_on_value_given_sc`, `V8E6_VS6_within_ar`,
`V8E_C2_class_support`, `V8E_ach_to_value`, `V8E_r_P_value_within_a70`, `V8E_r_value_beta`, `V8E_r_value_pre`,
`V8E_stab_value`, `V8F_EY4_within_r`. Derived and harness keys: `P8_pre_post_dis`, `P8_rel_pre`, `P8_rel_post`,
`OCC_retest_drop`, `OCC_rt_same`, `OCC_rt_week`, `IL1_d30`, `LC_rho_cr_mid`, `P5_item_repeat`, `G1R_pap`,
`V8E_r_value_pre_gc4`, `V8E_r_value_pre_exp`; and the deciding keys of every carried pattern in the harm reference.

**A6. Prior** (recorded before any attempt-2 run): harness check PASS .70. Given PASS: P(GO) .35, P(GO advisory) .30,
P(NO-GO) .35. Basis and disclosure: attempt 1's stage A (C1 −0.61 and C2 .047 both clear the re-derived bands;
P8_pre_post_dis [sealed]); records K1 at OCC_SD [sealed] reading P8 in band at rig 2, and a grep of
`traces/p8_form_triage.md` while assembling this amendment showed that rig-2 line (.902, SD .014), which would sit about
1.4 SD inside the upper edge; OCC_SD adds test noise, so test-read rows (IL1, effort-score rows) carry harm risk.

### Attempt 2 result

**Reviewers: do not read below this line** (spent-seed values; the review brief lists what to read).

- **Harness check (stage H): PASS.** `OCC_retest_drop` pooled .058 on seeds 0–2 at N 500 (band .03–.08); base null
  −.005 (`out/consolidate/flight1-a2-occ-check*.log`).
- **Precheck: BASE-FAIL** on the four effort calibration rows (base-f1 has no value stack; these rows are the value
  stack's fit rows). Given a run reason (logged in the process ledger and `out/consolidate/flight1-a2-go-precheck.json`),
  then PASS. P8_pre_post_dis carried its declared fix (OCC_SD).
- **Stage A (seeds 0–4, seed by seed, no sequential stop): GO** (`out/flight1-a2-go-stageA.md`). Counted: C1 dir
  −[sealed] (5/5), C2 dir [sealed] (5/5), **P8_pre_post_dis [sealed] (5/5 in [[sealed], [sealed]])**, all pass; gated calibration held; no
  harm; no row at the edge.
- **Stage B and `--go`: GO** (`out/flight1-a2-go.md`, `.json`; `out/consolidate/flight1-a2-go-fixed.log`): ψ .05 and
  h30/h78 give the same verdict, harmed sets empty, no calibration flips.
- **Scorer bug found and fixed in this pass, for the reviewer.** The job's first `score.py --go score_flight1` printed
  NO-GO (`out/consolidate/flight1-a2-go.log`). Cause: `score.py --go` runs score.py as `__main__`, a second module copy,
  so `score_flight1`'s `counted_rule` wrapper (§2's registered C1/C2 null rule, `FloorNullBand`) did not reach the
  `run()` that scored. C1 then fell back to the base-re-run null (the base passes C1 too; paired shift up on 1/5) and
  failed. The wrapper now patches `__main__` as well; the same runs re-scored read GO. Under the base-re-run null C1
  would fail: the reviewer should judge both the fix and the null rule itself (§2), which was registered before attempt 1.
- Stage C (memory rivals, dry run) not run: the coordinator's instruction is to stop at the brief. Seeds 62–66 unspent.


## Amendment 2 (5 Nov 2026): the review's conditions, met before the counted run on seeds 62–66

The independent review (`reviews/2026-11-05-flight1-preflight-review.md`) approved with conditions. None changes the
pass/fail rule, a band, a constant or a seed. Met in `score_flight1.py` before any counted run:

- **(a) PROCESS §10 counterfactual.** The counted result prints C1 and C2 under attempt 1's direction bands, C1
  (−∞, .718] and C2 [.08, ∞), beside the registered (−∞, 1.109] and [.005, ∞), together with the verdict string with
  those two tests substituted (`attempt1_counterfactual`, report-only). is the decision David should see (PROCESS 30).
  The size keys `IAFM_theta` [[sealed], [sealed]] and `IAFM_delta` [[sealed], [sealed]] are printed beside the direction tests, as fit
  bands (review finding 4).
- **(b) Shared source.** OCC_SD's sourced range and P8's band share a source, the NWEA MAP Growth Technical Report
  2024–25 (Tables 7.7 and 7.10). The OCC_SD note uses it as the ceiling of f; the P8 band comes from its fall–spring
  column. The point value f ≈ .06 comes from the G-studies and the adult estimate. The source agent read the earlier
  screen value 0.3, which was chosen with P8 in view, before searching. Printed beside P8 in the result (`P8_SOURCE_NOTE`).
- **(c) BASE-FAIL bookkeeping.** `CANDIDATE_FIXES` declares the four effort rows (V8E_r_effort_pre, V8F_TE1,
  V8F_TE3, V8E4_PF2) as rows the value stack aims at, in place of the free-text run reason.

**Counted run.** `python3 score_flight1.py` on seeds 62–66. Arms: base `base-f1`, candidate `f1occ` with its
self-concept file, `f1occ-psi05` (and its self-concept file), `f1occ-h30`, `f1occ-h78`, and the memory rivals
`f1occ-mem-r1..r3` for the cross-rival check. Job `a working note not in this repository`, resume `a working note not in this repository`. No
sequential stop: every seed is run. The verdict string is printed exactly as §6 states it. The result is
`out/flight1-preflight-a2-RESULT.md`. Nothing is re-scored or adjusted after it. Prior (recorded before the run,
`out/ledger/prior-flight1-counted.json`): P(PASS) .60.

### Counted result

Seeds 62–66, all 50 runs, no traceback (`out/flight1-preflight-a2-RESULT.md`, `-cross-rival.json`; log
`out/consolidate/flight1-counted-score.log`). The job was stopped once by the 2-hour limit and resumed; the three runs
in flight were re-run whole. Scored once, as registered:

> **FLIGHT 1 PRE-FLIGHT (rig 3b): PASS: counted real tests 3/3 pass (IAFM_delta_positive pass,
> IAFM_theta_below_mastery pass, P8_pre_post_dis pass); gated calibration held; vetoing harm none; near-null and matched
> arms same; cross-rival: 6 of 7 flight predictions rival-independent.**

- Counted: C2 dir [sealed] (5/5), C1 dir −[sealed] (5/5), P8_pre_post_dis [sealed] (5/5 in [[sealed], [sealed]]; base [sealed]).
- Cross-rival: LF_rt, LC_rho_cr_mid, P5_item_repeat, IL1_d1, C1 and C2 are rival-independent passes. **P8_pre_post_dis is
  RIVAL-DEPENDENT** (r1 power law .845, out; r2 .915, r3 .888), so the flight may not state P8 as rival-independent.
  "Rival-independent" is judged on pooled means in band, not on the 4/5 counted rule (review condition 3). on
  flying the memory rivals flagged is for the main session to reconcile.
- Counterfactual under attempt 1's bands (condition (a)): C1 passes, **C2 fails [.08, ∞) (0/5)**, so the verdict would
  be FAIL, 2/3. is the decision David should see.
- Size beside direction (condition 4): IAFM_theta −[sealed] is outside its fit band [[sealed], [sealed]], and IAFM_delta [sealed] is
  inside [0.033, 0.220]. The direction pass does not match the source's intercept size.
- Report-only margin line: V8E_r_effort_pre .267 is +0.45 SD inside its band edge. The margin is a GO-pass rule
  and does not enter the counted verdict.
- Observed P8_pre_post [sealed] against [[sealed], [sealed]] (counterfactual, not counted). Shared MAP source disclosed (condition (b)).
- Seeds 62–66 are now spent (a working note not in this repository). Nothing was re-scored or adjusted after the verdict.

