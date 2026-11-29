# Part L. Recovery test of the E3 that flies in flight 2 (registration, 10 Nov 2026, written before any run)

Item `e3-simulator-alignment` (handover the programme's 2026-11-10-model-fixes.md (not in this repository), item 1). This is Part L of
`traces/estimator_recovery.md` (that file is not edited in this round; this file is its new part). Priors and the
verdict rule as data: `out/ledger/prior-flown-e3-recovery.json`. Both are committed before any run, including the
off-path smoke check.

## L.1 What is tested

The configuration that flies (`preflight2.run_e3`): `accept-` (decay before read, single-component answers,
first-encounter prior, CR-only reference, no MC term) **plus** sparse-item pooling `item_pool=("eb", 1)`
**plus** the gap term `gap_term="step+dose@all"`. `estimator_recovery.py --partj SEED OBS --item-pool eb:1
--gap-term step+dose@all` passes both to `estimator.calibrate`; both default off, and off is the Part J code path
unchanged.

**Known limit, stated before the run.** The simulator has no session-start drop and no short-gap forgetting
(`findings.yaml` F-gap-term). So this run tests sparse-item pooling and **whether the gap term does harm** on a world
without the phenomenon it models. It cannot test whether the gap term recovers a real drop.

What the claim is. The harness's claim is the claim-time posterior on the component state built from E3's sites
(`E.sites_at`, `E.posterior`, plus `beta log(1 + n)`), with no gap offset subtracted: the knowledge-state claim,
as flight 2's gating claim `E3_mast` is (preflight2.run_e3, `sx = m + beta x`; `E3_mast_h`, the offset predictive, is
not what gates). The gap term reaches the claim through the item fit, the gap-shifted linearisation point of every
site, and `beta`.

W0 with the gap term on draws its answers from E3's own generative model **including** the fitted gap offset, read as
the filter reads it (days since the learner's previous answer on the component; none at the first). Its truth is the
state without the offset. Off, W0 is unchanged.

## L.2 Harness, seeds, arms

- Part J's harness exactly (`run_partj`; `W1_INDEP_SITTING = 1`): 4,000 learners (2,000 calibration, 2,000
  evaluation), days 0-180, W1 planted at day 90 and **scored with the practice term off** (J.1, applied), W2 at
  Part A's claim days, W0 native, the 30-day criterion with its 200-replicate oracle, cut-off c unchanged
  (A.8: .9613 / .9390). OBS_2PL 0 and 1.
- **Spent seeds only:** 0, 1 (Parts B, J) and 39, 40 (Parts I, J). No world constant is fitted on any of them, and
  nothing is fitted to the outcome here.
- **Arms** (each a full `--partj` job): `base` (both off: Part J's configuration, rerun so every comparison is paired on
  the same claims), `flown` (both on), and, on seeds 0-1 only, `pool` (item pool only) and `gap` (gap term only),
  which are reported for attribution and decide nothing.
- Order: seeds 0, 1 first (all four arms), then 39, 40 (base, flown). At most 2 cores, nice 19, OMP threads 1. Stop
  after these or at 4 hours wall clock; if 39-40 do not finish, the verdict reads **NOT READ** with the reason
  "incomplete" (the read set is fixed here, not by what finished).
- Rows: `EST_SCRATCH` = a working copy's `flownrecovery/` (world caches there or in RAM, deleted after their
  jobs; they regenerate from the seed). Aggregate: `out/estimator/recovery-flown-2026-11-10.json`
  (`python3 estimator_recovery_flown.py`). Job json: `out/estimator/partl/` (flown, pool, gap) and
  `out/estimator/partj/` (base, which overwrites Part J's job files for these seeds only if byte-identical; see L.4).

## L.3 Pass rules and the verdict

Rules already written and used unchanged: A.4 (coverage bands .45-.55 / .75-.85 / .92-.97; bias within +-.10; slope
in [.90, 1.10] at 4+ answers; ECE <= .03; the A.4 verdict strings), A.6.2 (false mastery at P >= .95 at most .07 in
every stratum that is not TOO FEW: fewer than 200 claims or fewer than 30 at P >= .95), and J.2's pass rule for the
flag (A.4.1 coverage in every bin with 1+ answers **and** A.6.2, on both OBS_2PL settings, for W1 with the term off and
for W2). The flag `state-estimator-overconfidence` was set on exactly that rule failing (J.3).

New rules (this part). Read on the flown arm, seeds 0, 1, 39, 40 pooled per OBS_2PL setting, worlds W1 (term off) and
W2; "base" is the same claims under the base arm. Applied in this order; the first that holds gives the string.

1. **`NOT READ (recovery harness cannot run the flown config)`** if any flown job is missing or raised, any gap-term
   pass did not converge, E3's clipped sites exceed 10% of a world's answers, any E3 claim is non-finite, or the
   flown E3 is not `RECOVERED` on W0 on either setting (A.2: a W0 failure means the code is wrong, UNCALIBRATED).
2. **`FLOWN E3 BIASED (registration must change)`** if, in W1 (term off) or W2 on either setting, either
   (a) at 16-31 or 32+ answers the flown E3's |bias| exceeds .10 **and** exceeds the base arm's |bias| in that cell
   by more than .05, or (b) in any bin with 4+ answers the flown |bias| exceeds the base's by more than .10.
   (A bias the base already has is the registered E3's, not the flown options'; the base at 16+ was within +-.10 on
   5 Nov, J.4.) The direction (above or below truth) is reported with it.
3. **`FLOWN E3 RECOVERS (flag can lift)`** if J.2's pass rule holds for the flown E3: 50/80/95% coverage in band in
   every bin with 1+ answers, W1 (term off) and W2, both settings, **and** A.6.2 holds in every stratum.
4. **`FLOWN E3 STILL OVER-CONFIDENT (flag holds)`** if any coverage is **below** its band in some bin, or false
   mastery exceeds .07 in some stratum that is not TOO FEW (both over-confident directions).
5. Otherwise (every failure is coverage **above** band, under-confidence, with false mastery in limits): **`NOT READ
   (recovery harness cannot run the flown config)`** with the reason "under-confident only: no registered string
   fits", reported to the main session rather than mapped onto a string whose direction is wrong.

Reported beside, deciding nothing: A.4 verdict strings per world; bias, slope, ECE per bin; A.6.1 (ECE minus the
oracle's) and false mastery overall; learner-bootstrap 95% intervals (200 resamples over learners) of the flown 80%
coverage and bias at 16-31 and 32+, and of the paired flown - base differences; the fitted gap parameters and pool
widths; the pool and gap arms against base on seeds 0-1; the 4 Nov run (`out/estimator/recovery.json`, Part B, the
shared-draw harness: not the same harness, so read as history) and the 5 Nov runs (Part I, Part J) as the reference
the base arm must reproduce.

## L.4 Checks before the real runs

- **Off is byte-identical.** On one quick world (`EST_SMOKE=1`, seed 0, OBS_2PL 0), the `--partj` job json and rows
  from the code before this change (git HEAD before it) and after it, both options off, are compared byte for byte
  (json) and array for array (npz). If they differ, the run stops and is reported.
- **Base reproduces 5 Nov.** The base arm's job json on each seed is compared with Part J's committed one
  (`out/estimator/partj/job-seed*-obs*.json`). Identical is expected; a difference is reported with its size
  (floating point across machines), and the committed file is not overwritten unless identical.

## L.5 What follows (written before the run)

- RECOVERS: the flag `state-estimator-overconfidence` can lift for flight 2 (a proposal; the flag is the main
  session's to change), with "validated against the simulator only; the gap term's drop not tested" beside it.
- STILL OVER-CONFIDENT: the flag holds for flight 2 as registered; the registration needs no change on this account.
- BIASED: flight 2's registration must change before it resumes (its E3 configuration or the claims that read it),
  named by the failing cells.
- NOT READ: nothing changes; the reason is the item's next blocker.
Either way the item `e3-simulator-alignment` moves NOTICED -> TRIAGED with this result as evidence. No decision-log
line is written here; one is proposed.
