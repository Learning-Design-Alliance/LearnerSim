# Staged overlay 1 (rig 3b): the registration that moves `estimand-audit` and `value-harness` off STAGED (DRAFT, before any run)

Written 5 Nov 2026 by a worker agent of the main session, before any run of this registration and before its scorer read
any value of its arms. Template: flight 1's pre-flight registration (`reviews/2026-11-05-flight1-preflight.md`,
): its structure, scorer route (`score.py --go`, margin, early stop, `precheck.py`) and review step.
Decisions it rests on: (estimand audit), (value harness), (graded scoring),
PROCESS 33-35. Scorer `score_overlay1.py`; job lists `out/consolidate/overlay1-rep-jobs.txt` (spent-seed pass) and
`out/consolidate/overlay1-counted-jobs.txt` (counted); prior `out/ledger/prior-overlay1-go.json`.

## 1. What is registered

A **target and harness overlay**, not a model change. A staged fix is applied only at a registration (PLAYBOOK §3), and
STAGED-CHECK.md (`staged_check.py`) found both items registration-ready on two spent bases. The overlay is
`staged_check.overlay()`, exactly as `out/staged-check/STAGED-CHECK.md` lists it, applied in memory by
`score_overlay1.apply_overlay()` (never written into `targets.py`, so every past scorer re-scores unchanged):

| Item | Key | At this registration (STAGED-CHECK's last column) |
|---|---|---|
| estimand-audit | AT3_quit, AT5_d | report-only: harness change not built; staged gates ([sealed], [sealed]) and ([sealed], .14) printed as counterfactuals |
| estimand-audit | G4_map, KPa_intuitive, LA_r, P3_d10 | report-only (G4_map). LA is judged by LA_diff alone in this scorer's I3 replica only (`score_overlay1._rules_on`); `score.passes`, which the harm rule reads, still requires LA_r ≥ [sealed], so code gap stays open there (harmless here: LA is neither carried nor counted; corrected per review condition 7) |
| estimand-audit | P8_pre_gain ([sealed], [sealed]), Z3_increase ([sealed], [sealed]) | source-description bands: fit bands, printed, never decide |
| estimand-audit, value-harness | V8E_r_value_pre (.168, .271) read on `V8E_r_value_pre_gc4` (STAGED_PATH_1); V8E_ach_to_value (.035, .094) | source-description bands: fit bands, printed, never decide |
| LF_rt, IL1_d1, LC_rho (ride with it, as in STAGED-CHECK) | LF_rt (-∞, 0); IL1_d1 (0, ∞) with IL1's d30 > d1 clause report-only; LC_rho (0, ∞) on `LC_rho_cr_mid` (HARNESS_1104) | the three held-out keys STAGED-CHECK marks "counts at registration: yes" |

Not in this overlay (later or separate staged items, named so a reader does not assume them): IL1_d1's re-derived band
[[sealed], [sealed]] (STAGED_GRADES_1; printed beside IL1_d1), `targets.py`'s later value-row staging
(V8E_ach_to_value_lat, the contested flag on _gc4), AT4_r, C1/C2 (adopted with flight 1), anything from the value
re-fit.

## 2. The model it is read on, arms and seeds

- The model flight 1 flies, unchanged: candidate `f1occ` = the v8h stack + OCC_SD 0.32
  (`V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8F_CA=0.30,GAME_HARD=2.0,GAME_BASE=-6.25,OBS_2PL=1,
  HARV_MAP=0.0,HARV_PAP=0.0,OCC_SD=0.32,V8E2_PSI=0.0`), base `base-f1` (world defaults). Harness flags on every run:
  `patterns.HARNESS_1101, _1101B, _1104, _P8REL, _IAFM, _OCCRT = 1` (no flag changes a learner). Both arms together cover
  the two bases STAGED-CHECK used (base-s2: world defaults; the vpre value base), and the value keys exist only on the
  candidate.
- No near-null or matched arms (ψ .05, h30, h78) and no self-concept runs: those test a model candidate's adoption; the
  overlay changes no learner, so its null is the overlay switched off on the same runs (I3), and no overlay key is a
  self-concept row.
- **Spent-seed GO pass: seeds 0-4**, read from the stored flight-1 runs (`patterns-v7k-ee-{f1occ,base-f1}-seed{0..4}.json`;
  no simulator file has changed since they were written at an earlier commit, checked with `git diff HEAD`), plus I2, a
  re-run of both arms on seeds 0-1 on a rented machine (tags `ov1rep`, `ov1rep-base`; 4 runs).
- **Counted seeds: 67-71** (unspent: no output on disk for any tag; reserved in a working note not in this repository by this commit). Both arms,
  10 full-size runs, on rented machines (PROCESS 33, 35: this machine's cores are not used).

## 3. What gates and what is report-only (frozen here, before any run)

- **Decides APPLIED:** the integrity checks I1-I4 and harm (s4a).
- **Counted on the simulator's targets** (s4b): the three held-out keys above, judged as requires (`target_registry`
  and `graded_scoring` on). At the time of writing `targets.yaml` grades none of them a real test (LF_rt: provisional
  mapping, population/age and reliability; IL1_d1: provisional mapping, reliability; LC_rho: graded report-only, and
  `LC_rho_cr_mid` has no entry), so the headline is expected to count **0** of the overlay's keys. The pre-
  headline (band rule, 4 of 5 seeds and the pooled mean in band, each arm) is printed beside it, as requires of a
  registration under it.
- **Fit bands** (4): P8_pre_gain, Z3_increase, V8E_r_value_pre (on _gc4), V8E_ach_to_value. Printed; never decide.
- **Report-only** (6): AT3_quit, AT5_d, G4_map, KPa_intuitive, LA_r, P3_d10. Printed (AT3_quit and AT5_d with their
  staged gates as counterfactuals).

## 4. Verdict rule (written before any run)

**(a) APPLIED / NOT APPLIED** (moves `estimand-audit` and `value-harness`):
- **I1** every named key resolves in the current code, and every run of both arms carries every statistic the overlay
  reads (the candidate also the four value keys);
- **I2** (spent-seed pass only) each rented re-run equals its stored flight-1 run on every stored statistic (NaN = NaN);
- **I3** on and off, on every run: the bands and report-only statuses that change are exactly the declared keys; the
  pass-rule replica (`staged_check.rules`) agrees with every stored verdict of the 11 touched patterns (LA excepted, as in
  staged_check); a pattern outside the 11 cannot move because none of its bands changes;
- **I4** value-harness identity on every candidate run: `V8E_r_value_pre_gc4` = √(.78/.80)·√(.81/.855) ×
  `V8E_r_value_pre_exp` to 1e-12 (the projection, no draw);
- **no vetoing harm**: `score.run`, gated rule (k 1.5) against a harm reference rebuilt under this overlay from
  the pooled base runs 32-56 (`out/harm-reference-ov1.json`, sha256 printed), no-veto set, every carried pattern.

APPLIED requires all five. **The model's own results on the overlay's targets never decide it**: a target or harness fix
is applied because it is right about the source and the measurement, never because the model passes it, and is not
withheld because the model fails it (PLAYBOOK 4.4, "Upgrades"). A pre-held-out key that fails on the counted
seeds goes to triage with a fresh-eyes level 1-4 audit first (PROCESS 28); it does not stop the overlay.

**(b) The counted record**, printed in full: the headline, the pre-headline, the fit bands, the report-only
rows, and the pattern verdicts of the 11 touched patterns on and off per seed.

**GO (spent seeds 0-4).** `python3 score_overlay1.py --integrity 0,1,2,3,4` (I1-I4 and harm on the stored runs,
with I2's re-runs) and `python3 score.py --go score_overlay1 --seeds 0,1,2,3,4` (the standing route: precheck, then
the GO verdict). **GO** only if every check of (a) holds, `score.py --go` reads GO, and every counted row keeps sits
≥ 1 between-seed SD inside its finite edges (if keeps none, the margin has no row to read, and the pre-rows'
margins are printed, advisory). A broken check is **NO-GO**: stop and report. Only a clean GO goes to the review.
**Early stop:** the GO reads stored runs and the I2 re-runs all run at once on one machine, so there is no seed
to stop before; the counted runs likewise run in one batch. This is a stated departure from the template, not a skip.
**Precheck (PROCESS 34 (1)):** run by `score.py --go` with the candidate's switches; its rows are the counted tests the
spec declares (LF_rt, IL1_d1). The candidate declares no fix (`CANDIDATE_FIXES` empty): the overlay aims at no row's value.

## 5. The verdict string (counted seeds 67-71, only after a clean GO and the review)

`score_overlay1.verdict_string()` prints exactly one line:

> STAGED OVERLAY 1 (rig 3b; estimand-audit, value-harness): {APPLIED | NOT APPLIED}: integrity {held | BROKEN};
> vetoing harm {none | list}; counted real tests under k of the overlay's keys; pre-held-out m/3 pass on the
> candidate (names); fit bands f/4 in band on the candidate (not counted); report-only 6 printed.

Result: `out/overlay1-RESULT.md`, `.json`. Nothing is re-scored or adjusted after it.

## 6. Priors (recorded before any run; `out/ledger/prior-overlay1-go.json`)

GO pass: P(GO) .82, P(GO advisory) .02, P(NO-GO) .16; I2 exact reproduction .95 (above .9: run reason recorded, a
confirmation before counted seeds that rented machines reproduce the value stack and harness flags at full size, which
their N 500 self-check does not cover). The counted batch's prior is recorded before it runs.
Disclosure: spent-seed values of these arms were read in the flight-1 registration file (V8E_r_value_pre .285 on f1occ,
report-only there; P8, C1, C2) and in STAGED-CHECK.md (other bases) before this rule was written. None of the
overlay's held-out keys was read on these arms by this worker.

## 7. Review before counted seeds (only after a clean GO)

PROCESS §7 and §10: an independent diff review of `score_overlay1.py` (the overlay, I1-I4, the LA rule, the harm
reference rebuild, the registry route) and of this file, and the cross-model adversary (`adversary.py --bears-on
registration`). The main session launches it; this worker stops after the GO pass.

## 8. Result of the spent-seed pass

(Filled after the pass. Reviewers: spent values below this line.)

Spent seeds 0-4 (`out/overlay1-go.md`, `.json`; logs `out/consolidate/overlay1-go.log`, `overlay1-go-scorego.log`;
harm reference sha256 …cffd01): **NO-GO as registered, for one reason only: I2 did not run.**

- **I2 not run.** The rented machine (`wm-overlay1-rep-0`, s-8vcpu-16gb, nyc3; no `c-` size is offered in nyc3) failed
  its own self-check before any job: 48 of 343 reference statistics differ. On this container the current code at the
  pinned versions reproduced `out/reference-n500-seed0.json` on all 343 statistics, twice (one core, 5 Nov), as the 2 Nov
  droplet did, so the reference is not stale and the clone is not the cause: the machine is the suspect ([SETUP.md](../SETUP.md) §4).
  The droplet was deleted; none is left.
- **I1 held, I3 held, I4 held.** Pattern verdicts move exactly as STAGED-CHECK predicted, on both arms: IL1 0/5 -> 5/5
  (the d30 > d1 clause), Z3 0/5 -> 3/5 (base-f1) and 5/5 (f1occ), LC, LF, P8, LA and the rest unchanged; no undeclared
  band or status change; I4's identity holds on every candidate run.
- **Harm: none** (registered and sets empty). `score.py --go score_overlay1`: precheck PASS (no GO row: 
  keeps none of the overlay's keys), **GO**, no row at the edge, no sequential stop.
- headline: 0 real tests among the overlay's keys (as foreseen in s3). Pre-held-out: LC_rho_cr_mid, LF_rt,
  IL1_d1 pass on both arms. Fit bands on f1occ: Z3_increase and V8E_ach_to_value in, P8_pre_gain and V8E_r_value_pre
  (_gc4 .286 against [.168, .271]) out; never decide.
- **Scorer bug found and fixed in this pass, for the reviewer.** The first scoring read I3 BROKEN: the off replica
  called `staged_check.rules(..., on=True)` to get LC on its midrank key, which also dropped IL1's d30 > d1 clause, so
  the "off" IL1 verdict disagreed with every stored verdict (stored keeps the full rule on spent seeds). Fixed to
  the stored rule with only LC switched to `LC_rho_cr_mid` (as staged_check does for its vpre base); nothing else changed.
- Seeds 67-71 untouched. Next (main session): resolve the rented-machine self-check, re-run I2, then the review (s7).


## Amendment 1 (5 Nov 2026, committed 21:59:14 UTC in an earlier commit; the 22:15 first written here could not be true, review condition 7; before any I2 re-run existed)

I2 as written ("each rented re-run equals its stored flight-1 run on every stored statistic") assumed a rented CPU
rounds exactly as this machine does. It does not: forced onto AVX2 maths, this machine's own N=500 seed-0 run differs
from the AVX-512 reference on 38 of 343 statistics, every difference in the last bits (largest relative 6e-14, median
6e-16), with no divergence ([SETUP.md](../SETUP.md) §4). I2 now passes on agreement to a relative 1e-9 (absolute 1e-12 near zero), the
same rule as `rent.py`'s self-check; the largest difference is printed. Nothing else changes: I1, I3, I4, the gating
lists, the verdict string, the priors and the counted seeds 67-71 are as registered. No I2 output has been produced.

## Amendment 2 (5 Nov 2026, committed 22:08:34 UTC in an earlier commit; the 22:12 first written here could not be true, review condition 7; before any I2 output existed)

A droplet's self-check (CPU "DO-Regular") agreed with the reference to 1e-9 on 341 of 343 statistics and differed on
`ES1_by_third` and `ES1_gap_thirds` by up to 5%: both split learners into thirds by rank of the pre-test, so one
learner on a cut point moves them. No target, registry or decision reads either (`grep` finds them only where
`patterns.py` computes them). I2 therefore prints them and does not gate on them, and compares list-valued
statistics element by element. Nothing else changes.

## Amendment 3 (5 Nov 2026): the review's conditions, before any I2 output is read and before any counted output is merged

The independent review (`reviews/2026-11-05-overlay1-registration-review.md`) approved with conditions. None changes the
APPLIED rule, a gating list, a band, a constant or a seed.

1. **Seal** (main session): `main` opens the counted branch only on `summary.go == "GO"` exactly, no harm,
   `integrity.fails == []`, `reproduction_ok is True`, and this amendment. Checked at an earlier commit: it refuses now (exit 3).
2. **I2**: `reproduction` prints the I2 machine's CPU (its self-check JSON) and, per run, the largest
   relative difference on a gated statistic; the exempt set is frozen (`FRAGILE`, asserted), so a gated statistic that
   moves is NO-GO. The amended I2's prior (.85) is in `out/ledger/prior-overlay1-amend.json` (22:27:39 UTC),
   before any `ov1rep` output was fetched.
3. **Pins**: `freeze_problems` checks `staged_check.overlay` against a literal of s1's table (bands,
   report-only set, declared keys); `sha_problems()` stops on a change to `targets.py` / `targets.yaml` from the review's
   hashes; the counted branch stops unless the no-veto set and `counted_kept` equal those stored by the GO pass.
   Each fired under a mutation (band, report-only set, sha), and the clean state passes.
4. **Provenance**: `provenance` records, for every counted run, its droplet branch, the commit that
   machine ran, its CPU and an empty diff of the simulator files (world, patterns, response, iafm, open_tasks, targets,
   requirements) against; the scorer refuses otherwise. If I2 does not pass, `--discard-counted` deletes any
   local counted output unread and logs it, and the counted branches are not fetched.
5. **Counted prior**: `out/ledger/prior-overlay1-counted.json` (P(APPLIED) .80, NOT APPLIED on integrity .15,
   on harm .05), copied unchanged from the main session's 22:27:39 UTC record. **Deviation from s6:** it was written after
   the counted runs began (22:19 UTC on wm-overlay1-counted-0/1); no counted output had been fetched or read.

Condition 6 is built into the counted result's write-up (its verdict string now says "(not counted)" after the pre-
clause, and items (a)-(h) print under it); condition 7 is met (amendment times set to their commit times; s1's LA sentence
corrected). Review conditions 1-5 met.

conditions 1-5 met

## Result of the spent-seed pass with I2 (after Amendment 3)

Reviewers: spent values. `out/overlay1-go.md`, `.json`; log `out/consolidate/overlay1-go2.log`. I2 machine
`wm-overlay1-rep4-0` (CPU "DO-Regular", self-check passed), outputs copied from its branch.

**NO-GO: I2 fails, on gated statistics, so by condition 2 there is no further amendment.** I1, I3, I4 held as before;
no harm; `score.run` reads GO. On every one of the four re-runs, 15-17 gated statistics differ beyond a relative 1e-9,
all of them the iAFM fit's (`IAFM_*`: theta, delta, their direction keys, the per-learner SDs, the cap-20 and
per-decile fits); the largest is 3.6e-02 (`IAFM_sd_delta_i`, f1occ seed 0), the rest up to 6e-04. Every other gated
statistic (about 430 per run) agrees to 1e-9, and the rank-split extras ES1_* moved by up to 7% (printed, not gated).
So the simulated learners reproduce on the rented CPU and the iAFM estimation step does not. None of the overlay's keys
is an IAFM key, but the rule was written before the result and stands. Note for flight 1: C1 and C2 are IAFM keys,
so any C1/C2 number computed on a rented machine is not comparable bit for bit with this machine's.

**The counted batch (seeds 67-71) is discarded unread** (`out/overlay1-counted-DISCARDED.json`): its two
branches were never merged or read and no output for 67-71 was copied into `out/`; both
counted droplets were deleted. `estimand-audit` and `value-harness` stay STAGED. 67-71 are marked burned in a working note not in this repository.
