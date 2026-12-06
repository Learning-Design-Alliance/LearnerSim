# Staged overlay 1b (rig 3b): the re-registration that moves `estimand-audit` and `value-harness` off STAGED (before any run)

Written 6 Nov 2026 by a worker agent of the main session, before any run of this registration (no `ov1b*` output and no
output for seeds 72-76 exists on disk or on any branch this worker has fetched). Decision: (on).
This is a NEW registration. It is based on `reviews/2026-11-05-overlay1-registration.md` (s1-s7, Amendments 1-3) and on
the conditions of its review (`reviews/2026-11-05-overlay1-registration-review.md`), all carried over; s4 below lists
each condition with the mechanism that meets it here. Scorer `score_overlay1b.py` (adapted from `score_overlay1.py`);
job lists `out/consolidate/overlay1b-go-jobs.txt` (spent seeds, rented), `overlay1b-loc-jobs.txt` (I2's reference, this
machine), `overlay1b-counted-jobs.txt` (counted, rented); priors `out/ledger/prior-overlay1b-go.json` and
`out/ledger/prior-overlay1b-counted.json`, committed with this file, before any run.

## 0. What changes from overlay 1, and why (all written before any run)

Overlay 1's GO pass was NO-GO on I2 alone: on the rented CPU the simulated learners reproduced to 1e-9 on every gated
statistic, and the iAFM estimation step did not (15-17 `IAFM_*` keys per run, up to 3.6e-02 relative). The old
fit stopped short of its maximum, so rounding chose where it stopped; the exact fit (`iafm.fit_iafm(exact=True)`,
`patterns.HARNESS_IAFM_EXACT`) reaches the maximum and agrees across CPUs to 4e-10, and passed its detection
floor (`out/audit/iafm-floor-exact.json`). So:

1. **`patterns.HARNESS_IAFM_EXACT=1` on every run of both arms**, spent and counted, and on I2's reference runs. The run
   JSON does not record harness flags, so I1 also checks that the committed job line that produced each run carries
   the flag (`exact_flag_problems`).
2. **The arms are re-run.** The stored flight-1 runs used the old fit, so the GO pass can no longer read them. Tags
   `ov1b` (candidate, the f1occ switches) and `ov1b-base` (base-f1, world defaults). Spent seeds 0-4, both arms, ten
   runs on one rented machine (on its own branch); the GO pass reads these.
3. **I2's reference is this machine.** Seeds 0-1 of both arms are also run here, one core (tags `ov1bloc`,
   `ov1bloc-base`, four runs). I2 compares each rented run of seeds 0-1 with this machine's run of the same arm and seed.
4. **Counted seeds 72-76** (67-71 are burned, unread: a working note not in this repository). Reserved in a working note not in this repository by this commit. Both arms,
   ten runs, on two rented machines each writing to its own branch, computed sealed during the
   independent review (PROCESS 38) and not fetched until the seal opens.
5. **I5, printed and deciding nothing:** the rented spent runs against the stored flight-1 runs of the same arm and seed,
   every statistic outside `IAFM_*` and the two rank-split extras, at I2's tolerance. The exact flag changes no learner,
   so these should agree; the largest `IAFM_*` move (old fit to exact fit) is printed beside them.
6. **The simulator files** (world, patterns, response, iafm, open_tasks, targets, requirements) are those of
   (the last commit changing any of them before this registration). Both rented branches and this machine's
   runs must carry them (`provenance()`, review condition 4).

Nothing else changes: the overlay, the arms' switches, the gating lists, the bands, the harm rule and its reference
(rebuilt as `out/harm-reference-ov1b.json`, sha256 …cffd01, byte-identical to overlay 1's: C1 and C2, the
iAFM patterns, are not carried), the APPLIED rule and the verdict string.

## 1. What is registered (carried from overlay 1 s1, unchanged)

A target and harness overlay, not a model change: `staged_check.overlay()`, exactly as `out/staged-check/STAGED-CHECK.md`
lists it, applied in memory by `score_overlay1b.apply_overlay()` (never written into `targets.py`).

| Item | Key | At this registration |
|---|---|---|
| estimand-audit | AT3_quit, AT5_d | report-only: harness change not built; staged gates ([sealed], [sealed]) and ([sealed], .14) printed as counterfactuals |
| estimand-audit | G4_map, KPa_intuitive, LA_r, P3_d10 | report-only (G4_map). LA is judged by LA_diff alone in this scorer's I3 replica only (`_rules_on`); `score.passes`, which the harm rule reads, still requires LA_r >= [sealed] (harmless here: LA is neither carried nor counted) |
| estimand-audit | P8_pre_gain ([sealed], [sealed]), Z3_increase ([sealed], [sealed]) | source-description bands: fit bands, printed, never decide |
| estimand-audit, value-harness | V8E_r_value_pre (.168, .271) read on `V8E_r_value_pre_gc4`; V8E_ach_to_value (.035, .094) | source-description bands: fit bands, printed, never decide |
| LF_rt, IL1_d1, LC_rho (ride with it) | LF_rt (-inf, 0); IL1_d1 (0, inf) with IL1's d30 > d1 clause report-only; LC_rho (0, inf) on `LC_rho_cr_mid` | the three held-out keys STAGED-CHECK marks "counts at registration: yes" |

Not in this overlay: IL1_d1's re-derived band [[sealed], [sealed]] (printed beside IL1_d1), the later value-row staging,
AT4_r, C1/C2, anything from the value re-fit.

## 2. The model, arms and seeds

- Candidate `ov1b` = f1occ: `V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8F_CA=0.30,GAME_HARD=2.0,
  GAME_BASE=-6.25,OBS_2PL=1,HARV_MAP=0.0,HARV_PAP=0.0,OCC_SD=0.32,V8E2_PSI=0.0`; base `ov1b-base` = base-f1 (world
  defaults). Harness flags on every run: `patterns.HARNESS_1101, _1101B, _1104, _P8REL, _IAFM, _OCCRT, _IAFM_EXACT = 1`
  (no flag changes a learner). No near-null or matched arms and no self-concept runs (as overlay 1 s2).
- Spent-seed GO pass: seeds 0-4, both arms, rented (10 runs); I2's reference: seeds 0-1, both arms, here (4 runs).
- Counted: seeds 72-76, both arms, rented (10 runs). Total 24 full-size runs.

## 3. What gates and what is report-only (carried, unchanged)

- Decides APPLIED: I1-I4 and harm.
- Counted on the simulator's targets (`target_registry` and `graded_scoring` on): LF_rt, IL1_d1 (and LC_rho on
  LC_rho_cr_mid, scored beside them). `targets.yaml` grades none a real test, so the headline is expected to
  count 0 of the overlay's keys; the pre-headline is printed beside it, not counted.
- Fit bands (4) and report-only keys (6): printed, never decide.

## 4. Verdict rule (written before any run)

**(a) APPLIED / NOT APPLIED:**
- **I1** every named key resolves; every run of both arms carries every statistic the overlay reads (the candidate also
  the four value keys); every run's job line carries `patterns.HARNESS_IAFM_EXACT=1`;
- **I2** (spent-seed pass only) each rented run of seeds 0-1 equals this machine's run of the same arm and seed on every
  statistic to a **relative 1e-9 (absolute 1e-12 near zero)**, lists element by element, NaN equals NaN; a key only one
  side carries is a difference. **`ES1_by_third` and `ES1_gap_thirds` are printed, not gated** (overlay 1 Amendment 2).
  **No other statistic is exempted, and none will be after any output exists**: a gated statistic that moves is NO-GO
  (`FRAGILE` is asserted frozen). The rented branch must carry the registered simulator files and all ten spent runs;
  this machine's four runs must carry the exact flag. I2 prints the rented CPU and the largest relative difference per
  run;
- **I3** on and off, on every run: only the declared keys' bands and report-only statuses change; the pass-rule replica
  (`staged_check.rules`, stored rule, LC switched to LC_rho_cr_mid) agrees with every stored verdict of the 11 touched
  patterns (LA excepted);
- **I4** value-harness identity on every candidate run: `V8E_r_value_pre_gc4` = sqrt(.78/.80)·sqrt(.81/.855) ×
  `V8E_r_value_pre_exp` to 1e-12;
- **no vetoing harm**: `score.run`, gated rule (k 1.5), harm reference `out/harm-reference-ov1b.json`,
  no-veto set, every carried pattern.

APPLIED requires all five. The model's own results on the overlay's targets never decide it (PLAYBOOK 4.4).

**(b) The counted record**, printed in full, with the write-up items (a)-(h) of overlay 1's review condition 6.

**GO (spent seeds 0-4).** `python3 score_overlay1b.py --integrity 0,1,2,3,4` and
`python3 score.py --go score_overlay1b --seeds 0,1,2,3,4` (precheck, then the GO verdict). GO only if every check of (a)
holds, `score.py --go` reads GO, and every counted row keeps sits at least one between-seed SD inside its finite
edges (if it keeps none, the pre-margins are printed, advisory). A broken check is NO-GO: stop and report; the
counted seeds are then not launched. The GO pass stores `go_pass` ("GO" or "NO-GO") in `out/overlay1b-go.json`.
Early stop: the ten spent runs run in one batch on one machine, so there is no seed to stop before (a stated
departure, as overlay 1). Precheck: the candidate declares no fix.

**The seal (carried from overlay 1's review condition 1, tightened).** `score_overlay1b.py` refuses the counted seeds
(exit 3) unless all of these hold: `go_pass == "GO"` and `summary.go == "GO"` exactly (equality, not a substring), no
harm, `integrity.fails == []`, `reproduction_ok is True`; `reviews/2026-11-06-overlay1b-registration-review.md` has a
line starting `Verdict: APPROVED`; and this file has a section headed `## Amendment ...`, written after that review,
carrying a line starting `Review conditions met:` that lists each of the review's conditions with the commit or
mechanism that meets it (or says `none set`). Then `provenance()` must show both counted branches carrying all ten
counted runs, each machine's commit with the registered simulator files, and its CPU; the pins (condition 3) must hold.

**Overlay 1's review conditions, carried over, each with its mechanism here:**
1. Seal: `seal()` as above, equality tests on `go_pass` and `summary.go`; shut today (no GO file, no review): met by
   construction, checked before any run (exit 3).
2. I2: CPU and largest difference printed per run; the I2 prior recorded before any run (s6); `FRAGILE` frozen and
   asserted; no exemption after output (rule above): met.
3. Pins: `FROZEN_OVERLAY` (s1's table as a literal), `PINNED_SHA` (targets.py …, targets.yaml …, the
   overlay 1 review's values, unchanged at this registration), and the counted branch stops unless the no-veto
   set and `counted_kept` equal the GO pass's: carried unchanged; checked clean before any run.
4. Provenance: `provenance` for every counted run (branch, commit, CPU, simulator diff empty against), now
   also for the GO branch inside I2; `--discard-counted` deletes local counted output unread and logs it
   (`out/overlay1b-counted-DISCARDED.json`) if the GO or the review fails, and the counted branches are then not
   fetched: met.
5. Counted prior: `out/ledger/prior-overlay1b-counted.json`, recorded with this file, **before** the counted runs
   start (overlay 1 deviated here; this one does not): met.
6. Write-up items (a)-(h) printed under the counted verdict line (carried in `main()`, seeds and tags updated): met.
7. Times are commit times (the commit containing this file is its time of record); s1's LA sentence is the corrected
   one: met.

## 5. The verdict string (counted seeds 72-76, only after a clean GO and the review)

> STAGED OVERLAY 1B (rig 3b; estimand-audit, value-harness; exact iAFM): {APPLIED | NOT APPLIED}: integrity {held |
> BROKEN}; vetoing harm {none | list}; counted real tests under k of the overlay's keys; pre-held-out m/3
> pass on the candidate (names; not counted); fit bands f/4 in band on the candidate (not counted); report-only 6 printed.

Result: `out/overlay1b-RESULT.md`, `.json`. Nothing is re-scored or adjusted after it.

## 6. Priors (recorded before any run, committed with this file)

`out/ledger/prior-overlay1b-go.json`: P(GO) .74, P(GO advisory) .02, P(NO-GO) .24, of which I2 failing .17 (P(I2 passes)
.83). `out/ledger/prior-overlay1b-counted.json`: given a GO and an approving review, P(APPLIED) .85, P(NOT APPLIED on
integrity) .10, P(NOT APPLIED on harm) .05. Run reason for the GO pass (P(GO) is inside .1-.9, so none is required): it is
the confirmation, before counted seeds, that rented machines reproduce the exact iAFM fit and the value stack at full
size. Disclosure: spent-seed values of these arms (old iAFM fit) were read in overlay 1's GO pass (`out/overlay1-go.md`)
and in flight 1's registration before this rule was written; no value of any `ov1b*` run, and no output of seeds 72-76,
has been read.

## 7. Review before counted seeds are read (only after a clean GO)

An independent diff review of `score_overlay1b.py` against `score_overlay1.py` and of this file (PROCESS §7, §10), and
the cross-model adversary (`adversary.py --bears-on registration`). The main session starts it; this worker stops after
the GO pass and the counted launch. The counted runs compute during the review, sealed.

## 8. Result of the spent-seed pass

(Filled after the pass. Reviewers: spent values below this line.)

Spent seeds 0-4 (`out/overlay1b-go.md`, `.json`; logs `out/consolidate/overlay1b-go.log`, `overlay1b-go-scorego.log`;
harm reference sha256 …cffd01). GO machine `wm-overlay1b-go-0` (s-8vcpu-16gb, sfo3, CPU "DO-Regular"; its
N 500 self-check agreed to 1e-9 on all gated statistics, largest relative 1.4e-14), on its own branch,
which ran (this file's commit; simulator files equal to). Its ten outputs and self-check JSON were
copied into `out/` with `git show`; the droplet was deleted after it pushed "complete".
I2's reference: this machine, one core, 04:45-05:17 UTC, the same simulator files (`overlay1b-loc-jobs.txt`).

**GO.** `go_pass` "GO"; `score.py --go score_overlay1b`: precheck PASS (no GO row), **Verdict: GO**, no row at the edge,
no sequential stop.

- **I1 held**: 13 keys resolve; every run carries every key read; every run's job line carries the exact flag.
- **I2 held**: on all four rented runs of seeds 0-1, 0 of 448-450 gated statistics differ beyond a relative 1e-9; the
  largest relative difference is 3.7e-10 (`IAFM_sd_delta_i`, ov1b seed 1; 2.0e-10, 1.2e-11, 1.4e-10 on the others),
  every one on an `IAFM_*` key. The exact fit removed overlay 1's failure (3.6e-02 there). `ES1_by_third` and
  `ES1_gap_thirds` moved by 0.8-7% (printed, not gated, as registered).
- **I3 held, I4 held**: verdicts move as in overlay 1 (IL1 0/5 -> 5/5 on both arms; Z3 0/5 -> 3/5 base, 5/5 candidate);
  nothing undeclared changed; no replica disagreement.
- **Harm: none** (registered and sets empty).
- **I5 (printed)**: every rented spent run agrees with its stored flight-1 run on every non-IAFM statistic (424-429 per
  run) to 1e-9, so the exact flag changed no learner. The exact fit moves `IAFM_sd_delta_i` from the stored old fit by
  0.2-35% (35% on ov1b seed 2), the other `IAFM_*` keys less: disclosure that the stored C1/C2 SDs come from an
  unconverged fit is confirmed and is larger on f1occ seed 2 than ~6-10%.
- headline: 0 real tests among the overlay's keys. Pre-held-out (not counted): LC_rho_cr_mid, LF_rt, IL1_d1
  pass on both arms; advisory margins (pooled mean over between-seed SD from the finite edge): LC_rho [sealed] (candidate),
  [sealed] (base); LF_rt 44, 18; IL1_d1 [sealed], [sealed]. Fit bands on the candidate: Z3_increase and V8E_ach_to_value in,
  P8_pre_gain and V8E_r_value_pre (_gc4 [sealed] against [[sealed], [sealed]]) out; never decide.
- **Scorer bug found and fixed in this pass, for the reviewer.** The first scoring read I2 BROKEN only because
  `provenance()` (carried unchanged from `score_overlay1.py`) listed the branch's outputs with `git ls-tree` on a
  repository-root path while git resolves the path against the scorer's folder, so it found no runs on any branch
  and read every branch incomplete. Fixed to `--full-name ... out/`; the check is unchanged (all ten runs on the branch,
  commit and simulator files). Mutation checks after the fix: an eleventh expected run (seed 5) and a wrong SIM_BASE
 each make it fail. The same bug sits in `score_overlay1.py`'s counted branch, which never ran.

**Counted batch launched (sealed, PROCESS 38).** 05:19:36 UTC, `wm-overlay1b-counted-0` and `-1`
(s-8vcpu-16gb, sfo3, 3 h deadline), job list `overlay1b-counted-jobs.txt` (seeds 72-76, both arms, five runs a
machine), each writing to its own branch. This worker has not fetched either branch. The
scorer refuses them (exit 3) until the review reads APPROVED and an Amendment records its conditions as met. Next
(main session): the independent review (s7), then `rent.py reap` once both branches say complete.

**I5 and flight 1's stored iAFM values (review condition 3): ** corrects. On spent seeds 0-4 the exact fit
moves `IAFM_sd_delta_i` from the stored old fit by [sealed]-[sealed] (per domain up to [sealed]); `IAFM_theta` and `IAFM_delta`
(which decide C1, C2) move by at most about 1e-4 and `IAFM_sd_theta_i` by about 0.1%; no verdict, target or band
reads `IAFM_sd_*`, so no C1/C2 verdict changes; every stored flight-1 `IAFM_*` value, the counted 62-66 included,
comes from an unconverged fit, and its between-learner SDs are not to be quoted. The APPLIED string in
`out/overlay1b-go.*` is the spent-seed rehearsal's, never the verdict (condition 4).

## Amendment 1

Written after the independent review (`reviews/2026-11-06-overlay1b-registration-review.md`, committed in an earlier commit,
05:29:29 UTC, APPROVED WITH CONDITIONS), before any counted branch is fetched or read. None of it changes a verdict
string, a gating list, a band, a tolerance, a seed or the APPLIED rule.

Review conditions met: 1 in an earlier commit (the counted branch re-reads `out/overlay1b-go.json` before its no-veto and
counted_kept pins; it was a NameError; the commit's scorer diff is that one line; stub test passes the pins on the
real GO record, an altered no_veto or counted_kept exits 4, the seal is unchanged); 2 in an earlier commit (`provenance()`
also requires, per branch, `git diff --quiet <ran> -- out/consolidate/overlay1b-counted-jobs.txt` and a
recorded CPU: passes on the GO branch with the GO list, fails with the reference at an earlier commit and with no CPU; the
seal also opens only on a verdict line exactly `Verdict: APPROVED` or beginning `Verdict: APPROVED WITH CONDITIONS`,
refuses any `Verdict: NOT APPROVED` line, and needs a heading exactly `## Amendment N`, N >= 1, holding this line;
I2 on the spent pass still holds); 3 at write-up (cited above and in the result); 4 at write-up (the verdict
cited only from `out/overlay1b-RESULT.*`; "the exact fit changes no learner" stated as shown on spent seeds 0-4 by I5).

Disclosure: conditions 1 and 2 changed `score_overlay1b.py` after the counted runs began computing (05:19:36 UTC on
`wm-overlay1b-counted-0/1`) and before any counted output was fetched or read; both changes read git metadata (and,
for condition 1, the spent-seed GO record) only, and decide no statistic.

## Result of the counted batch (seeds 72-76)

The verdict is cited only from `out/overlay1b-RESULT.md` / `.json` (log `out/consolidate/overlay1b-counted.log`), never
from the spent-seed rehearsal's string in `out/overlay1b-go.*` (review condition 4). Read after Amendment 1:
both counted branches were fetched only once `rent.py status` showed both complete; their ten outputs and self-check
JSONs were copied into `out/` with `git show`; both droplets were then deleted. Provenance: both machines ran 
(CPU DO-Regular, self-check max relative difference 1.4e-14), simulator files equal to, counted job list
unchanged from an earlier commit, all ten runs present. The result file quotes the verdict line; (condition 3) is cited
there and in s8 above. "The exact fit changes no learner" rests on I5, on spent seeds 0-4, not on 72-76.

Write-up wording added after the counted output was read (conditions 3 and 4, "at write-up"): two lines under the
result's items (a)-(h) and item (g)'s sentence on I5. No statistic, rule or verdict changed: `out/overlay1b-RESULT.json`
is identical before and after (compared), only the .md wording differs.
