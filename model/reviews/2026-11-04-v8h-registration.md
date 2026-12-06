# v8h: the next registration (rig 3b pre-flight check): candidate, staged fixes, and the spent-seed GO pass (DRAFT, before any run)

Written 4 Nov 2026 (Denver; 5 Nov UTC) by a worker agent of the main session, before any v8h run. PLAYBOOK §3 (staged
fixes apply only at a registration), §5d (rig 3b), PROCESS §9 (GO margin) and §10. Scorer `score_v8h.py`; spent-
seed job `a working note not in this repository`. Everything in the v8g c3 registration (`reviews/2026-11-03-v8g-c3-registration.md`) stands
unless this file changes it.

## 1. The candidate (each item, its decision, and whether it is staged and checked)

| Item | Decision | Staged / checked | In v8h |
|---|---|---|---|
| The c2 value stack + GAME_HARD 2 + GAME_BASE −6.25 (the "vpre base" every staged screen ran on) |; GAME_BASE re-fit (PREREGISTRATION "GAME_HARD diagnostic") | the arm the OBS_2PL screen and the staged check ran against | yes (the stack the candidate adopts) |
| OBS_2PL = 1 | | SCREENED on spent 0–4 (`out/audit/obs2pl-screen.txt`: no gated harm, calibration held under the old bands) | yes; **precondition open**: requires G1R_pap (.022 → .011, band .02–.18) re-fitted by its own pre-stated rule before registration; no such re-fit exists (traces/goal_refit.py is GOAL_SCALE on the c2 stack, before OBS_2PL) |
| goal → harvesting cut: HARV_MAP = 0, HARV_PAP = 0 | | STAGED; ablation B0 on the vpre base (`out/audit/goal-harvest-ablation.txt`) | yes. A removal at a natural zero, not a fit: no near-null arm (PROCESS §10 applies to a weight *fitted* near zero) |
| Estimand-audit staged fixes (STAGED_ESTIMAND_1 as amended by) | | `staged_check.py` READY (`out/staged-check/STAGED-CHECK.md`) | yes, applied by `score_v8h.apply_staged` from `staged_check.overlay` |
| HARNESS_1104 for LC_rho (LC on LC_rho_cr_mid, sign band) |, STAGED_PATH_1 | staged check READY | yes (HARNESS_1104 = 1 on every run, as in c3) |
| Value-harness keys: V8E_r_value_pre read from V8E_r_value_pre_gc4 |, STAGED_PATH_1 | staged check READY (keys reproduce byte-identically) | yes: calibration row V8E_r_value_pre reads `_gc4` on (.168, .271) |
| Re-derived bands AT4_r [[sealed], [sealed]], AT5_d [[sealed], [sealed]], IL1_d1 [[sealed], [sealed]] | (band tasks, targets.yaml) | the yaml named `targets.STAGED_GRADES_1`, which did not exist in code: **added by this draft**, copied unchanged | AT4_r and IL1_d1 applied (AT4_r's dir clause becomes an acceptance clause on its re-derived band). **AT5_d deferred**: its harness change is not built, so it stays report-only |
| graded scoring ON, old and new headlines side by side | (David) | `score.Spec.graded_scoring` wired, selftest mutants caught | yes (`graded_scoring=True`, `target_registry=True`) |
| (IL1) and (IL3) safeguards | (David), | IL1: coded in `score.passes` (credited by the reduced rule only on unspent seeds; d30 − d1 printed). IL3: **not coded** (traces/il1_reduced_null.md: its null check is open, item `il3-null`) | IL1 yes. IL3: printed full beside "no null check" and **not credited** on any seed until its null exists (second branch) |
| C1 and C2 iAFM held-out tests (STAGED_HELDOUT_1, HARNESS_IAFM) | | **not ready**: the iAFM agent is still running (`iafm.py --floor` in flight, no `out/audit/iafm-floor.json`, nothing committed since an earlier commit) | **deferred** to the following registration |
| W1_INDEP_SITTING | | an estimator-harness switch (`estimator_recovery.py`), not a simulator switch: patterns.py never reads it | not part of this registration's runs; the estimator acceptance (Part J) is its own line |
| Memory rivals carried as a band (report-only) |, traces/memory_ensemble.md | `traces/memory_ensemble.json` (`depends_beyond_noise`) | yes: every counted or calibration row that depends on the memory choice is flagged in the result; nothing decides on it |

Also staged but **not** applied here (deferred, with reason): the report-only and sign-only rows
(STAGED_OFF_AGE_1, STAGED_OFF_AGE_2, STAGED_MAPPING_1). `staged_check.py` checks only the first-flight path items, so
these have no off/on check on spent seeds, and the two sign-only pass-rule changes (H1 top > bottom with levels
report-only; TF_ratio > 1) need code in `consolidate`. They go to a staged check of their own before the registration
after this one.

## 2. Arms and seeds

- Overrides: `S = V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8E2_PSI=0.0,V8F_CA=0.30,
  GAME_HARD=2.0,GAME_BASE=-6.25,OBS_2PL=1,HARV_MAP=0.0,HARV_PAP=0.0`; harness `patterns.HARNESS_1101=1,
  patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1` on every patterns run.
- Tags: base `base-v8h` (harness only), candidate `v8h` (patterns and self-concept), near-null `v8h-psi05` (ψ .05:
  V8E2_PSI is still fitted at the lower edge of its range; patterns and self-concept, decides as in c3), H arms
  `v8h-h30`, `v8h-h78` (shift-gated match, k 2).
- Null for the counted tests: the base re-run.
- **Spent-seed GO pass: seeds 0–4.** Counted seeds, only after a clean GO and the review: the next unspent five, 62–66
  (every seed 0–61 has output on disk; `score.IL1_SPENT_SEEDS` ends at 61).

## 3. Verdict rule (written before any run)

- **Calibration rows**, pooled: `targets.V8F_CALIB` with the staged bands (V8E_r_value_pre on `_gc4` (.168, .271);
  V8E_ach_to_value (.035, .094)), plus c3's self-concept rows (DV1, BF1, BF2 observed; DC1, DC4 latent on the re-stated
  bands; RE1, RE4_coef, RE4_r; RE2; P2-SC).
- **Counted tests**: every held-out row in `targets.yaml` with a band under the overlay, rule "band", 4 of 5, null
  first. The registry and grading keep only acceptance-graded keys; every other one is printed with
  its counterfactual. Expected kept: P8_pre_post and AT4_r.
- **Harm**: gated (k 1.5), graded (patterns not counted print their harm, never veto), against a
  harm reference rebuilt under the overlay from the same pooled base runs 32–56 (`out/harm-reference-v8h.json`; the
  overlay changes the live set and some bands, so the c3 reference refuses itself).
- **GO**: `python3 score.py --go score_v8h --seeds 0,1,2,3,4`. GO only if the scorer would adopt and every
  counted row sits ≥ 1 between-seed SD inside each finite edge.
- **Staging of the pass, pre-stated:** stage A runs base, candidate and the candidate's self-concept file. If any
  calibration row or counted test is out of its band on stage A, the pass is **NO-GO** whatever the other arms show
  (`go_verdict` returns NO-GO on a failed pass), and stage B (ψ .05, H arms) is not run. Otherwise stage B runs and
  `--go` decides.

## 4. Prior (recorded before any run; `out/ledger/prior-v8h-go.json`)

P(GO) = .05; P(GO advisory) = .10; P(NO-GO) = .85. Why: the nearest existing spent arm (`c2-gb625-obs2pl`, OBS_2PL
without the cut) already read V8E_ach_to_value .099 (staged band ≤ .094) and V8E_r_value_pre .298 on the old
readout (the `_gc4` readout read [sealed]–[sealed] lower on the vpre base, so ≈ [sealed]–[sealed] against ≤ [sealed]); AT4_r has read
.04–.09 on every recent arm against the re-derived [.16, .23]. Those reads are of spent seeds and were made while
assembling this draft (calibration rows only, and AT4_r from PREREGISTRATION's printed values).

## 5. Review before counted seeds (only after a clean GO)

PROCESS §7 and §10: an independent diff review of `score_v8h.py`, `targets.STAGED_GRADES_1`, the harm reference rebuild
and the job; and the cross-model adversary (`adversary.py --bears-on registration`). This worker cannot launch agents,
so the reviewer's brief is `reviews/2026-11-04-v8h-review-brief.md`.

## 6. Result of the spent-seed pass (stage A, seeds 0–4; `out/v8h-go-stageA.md`): **NO-GO**

- **Out of band:** V8E_r_value_pre on the `_gc4` readout [sealed] (band [sealed]–[sealed]; −[sealed] SD); counted AT4_r [sealed] (re-derived
  [[sealed], [sealed]]; base [sealed]; −[sealed] SD); counted P8_pre_post [sealed] (band [sealed]–[sealed]; base [sealed]). P8_pre_post's drop comes from the
  vpre value stack (c2-gh2-gb-6.25 reads .831 on the same seeds), not from OBS_2PL (.832) or the cut (.830).
- **At the edge (inside, under 1 SD):** V8E_ach_to_value .086 (+0.40 SD of .094), V8E5_effort_on_value_given_sc (+0.69),
  P2-SC (+0.61), V8E_r_P_value_within_a70 (+0.96).
- **No gated harm** (registered or under graded veto set). Registry and grading kept two counted tests (AT4_r,
  P8_pre_post); the other 26 held-out rows printed with counterfactuals. IL3 5/5, printed, not credited.
- Memory band (report-only): P8_pre_post, V8E2_r_sc_pre and V8E_r_effort_pre among the rows that depend on the memory
  choice beyond noise.
- Prior P(NO-GO) .85 (recorded before the run). By §3, stage B (ψ .05, H arms) was not run; no review, no counted run;
  **seeds 62–66 stay unspent**.

What the pass says for the next attempt (for the main session to decide, none of it done here): the staged value bands
 need a value re-fit (c_A / value stack) on spent seeds before any GO; AT4_r on its re-derived band needs
either the dose/disattenuation mapping decision named in its band task or a mechanism change (every recent arm reads
[sealed]–[sealed]); P8_pre_post needs a look at why the value stack lowers pre–post stability by [sealed]; and OBS_2PL's G1R_pap re-fit
 is still owed.
