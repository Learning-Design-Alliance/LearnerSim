# Pre-staged fix plan for clause S of the bundle pre-flight (simulator, counted seeds 77-81): DRAFT, NOT REGISTERED

Written 6 Nov 2026 (~14:35 UTC) by the pre-stage worker (PROCESS 43.2), **before the pre-flight's sealed reading**. No
sealed file was opened and `score_preflight2.py` was not run. Nothing here runs until the pre-flight's verdict names S.
Prior for S failing: .15, rank 2 of 8 (`out/ledger/prior-preflight2-prestage.json`).

## What S is and where it can fail

S (Amendment 1, A1.2) uses counted seeds 77-81. It applies flight 1's pre-flight counted rule (`score_flight1.SPEC`):
the counted rows, each needing k = 4 of 5 seeds; the gated calibration rows; the gated harm rule. The candidate
is `pf2` (overlay 1b's candidate plus `STATE_HL_SHORT=0.001`). The base is `ov1b-base`. Overlay 1b's overlay is
applied. S holds when the run reads its adopted label with no vetoing harm (`score_preflight2.sim_reading`:
`adopted and not harmed`). A GO-advisory anywhere returns to triage.

What is already known, all on spent seeds:
- V8E4_PF2_value_direct is a value row, report-only in flight 1's scope. It cannot fail S except through harm.
- With STATE_HL_SHORT [sealed], on seeds 0-9: IAFM_delta_positive 10/10, IAFM_theta_below_mastery 10/10,
  P8_pre_post_dis 9/[sealed] At a per-seed pass rate of [sealed], P(fewer than 4 of 5) is about [sealed].
- The drift rows move as the day state predicts: P7_level_ratio further out (z [sealed]), P1_share into its band.
- pf2 has never been scored against `ov1b-base` on any seed. The A1.11 rehearsal scored ov1b against ov1b-base.

## Expected failure modes (pre-stated, read off the scorer's S block)

| what the S block shows | branch |
| --- | --- |
| a counted row fails 4 of 5 (most likely P8_pre_post_dis) | **C**: chance or the switch, decided by the attribution run below |
| vetoing harm on a drift or effort row | **H**: the day-state switch, against a base it was never compared with |
| the label is not adoptable (calibration rows not held; replication) | **K**: a calibration row of the effort or self-concept block |
| I1 fails (a job line without the exact flag) or a machine's self-check fails | **I**: a harness and provenance fault (level 2/4). Rerun under the m6 rule. No model candidate |

## Step 0: the fresh-eyes audit of levels 1-4 (PROCESS 28; about 30 min, local, before any candidate)

- **L1:** the bands of the failing rows are the registered ones: the P8 blind band [.872, .922], and C1/C2 in
  `targets.STAGED_HELDOUT_1`.
- **L2:** pf2 and ov1b-base carry the same harness flags (the job lists `out/consolidate/preflight2-counted*-jobs.txt`).
  The self-concept runs are pf2's own, not f1occ's (A1.11). The harm reference is the one `score_preflight2.sim_spec`
  names.
- **L3:** a second reader recomputes the failing row's per-seed values from the counted outputs.
- **L4:** the counted machines' self-checks, and the code commit they ran.

**Attribution run (development; the counted seeds are spent once S is read).** Run ov1b, which is pf2 without the
switch, on seeds 77-81 and score it by the same rule against ov1b-base. This is a diagnostic on spent seeds and decides
nothing on its own.
- If ov1b also fails the same row, the failure is the base's on these seeds (branch C-chance).
- If ov1b passes, the switch caused it (branches C-switch, H, K).

## Candidates (behind their switches; both are environment overrides in the job lines, so no pinned file is touched)

- **C-Sa, level 5 (parameter), already characterised: `STATE_HL_SHORT=0.3`** in place of 0.001. Rig 3 on spent seeds
  0-4 read a clean GO. Its effort target reads .283, above the one-sided .265, so the effort target becomes a
  disclosed miss. This is the trade-off recorded as rejected. It comes back only if the 0.001 setting is what
  fails S.
- **C-Sb, no change to the model: drop the switch** (the simulator side of the bundle becomes ov1b). The effort
  target's miss returns, item effort-state-support goes back from SCREENED to triage, and the bundle's part 3 is
  removed. Run only if C-Sa fails its rule. Removing a part of the bundle that passed its own gates is a decision under
  PROCESS 19b, logged; the main session takes it.

On branch C-chance (ov1b fails the same row on 77-81) there is no model candidate. A counted row failing 1 time in 12
at a per-seed rate of .9 is the rule working as written.

## Rig 0 (local, minutes)

1. **Switch off is byte-identical:** pf2 without STATE_HL_SHORT reproduces ov1b's stored seed-0 run with 0 differing
   statistics (I5's sim-identity count, counts only).
2. **C-Sa's phi:** with STATE_HL_SHORT 0.3 the day state's half-life and phi update are finite and not the 0.001
   underflow path. A unit check in `world.py`'s state block, read only.
3. Balsa: no new edge. A constant on an existing edge needs no rig-0 graph run.

## Registered rule (draft; the pre-flight's own rule, nothing new)

1. **Spent GO pass (rig 3, PROCESS 38: before any counted seed is spent).** C-Sa against ov1b-base on spent seeds 0-9,
   with flight 1's GO scoring (`score.py --go`, margin, gated harm k 1.5, no-veto set), overlay 1b's overlay
   applied, and self-concept runs for the candidate. It must read a clean GO. GO-advisory goes back to triage.
2. **Counted batch on fresh seeds 82-86** (next free, work queue seeds line; reserved when the registration is written).
   Flight 1's pre-flight counted rule, candidate C-Sa, base ov1b-base: adopted label and no vetoing harm.
   - Strings: `S FIX CANDIDATE: STATE_HL_SHORT 0.3 (spent GO clean on 0-9; counted 82-86 adopted, no vetoing harm)`,
     `S NOT FIXED: <rows> (<seeds>)`, `S NOT READ: <integrity reason>`.
   - On branch C-chance no counted batch is run without David (below).
3. Parts 2-3 of the bundle touch only the simulator, and parts 1 and 4 only E3, so an S-only fix does not reopen R1-R4,
   W1 or W2. Their pre-flight readings stand as read. Whether a new S reading can complete the old pre-flight or needs a
   new registration (A1.9: "the verdict comes from the first") is settled in that registration and its review.

Priors (written now): rig 0 passes .95. C-Sa clean spent GO on 0-9 .70. Given that, counted 82-86 adopted with no
vetoing harm .80, so FIX about .55. Attribution reads C-chance .45, switch .55.

## Compute

- **Spent pass:** seeds 0-9 for C-Sa, plus ov1b-base on 5-9 if its spent 0-4 runs are the only stored ones, with
  self-concept runs. About 25 full-size runs at about 8-10 min each with the exact iAFM fit. That is two 8-vCPU
  droplets for 1 billed hour each.
- **Counted batch:** 82-86 for C-Sa and ov1b-base, plus the candidate's self-concept runs. About 15 runs, two droplets
  for 1 hour.
- **Attribution run:** ov1b on 77-81, 5 runs plus self-concept, 1 droplet for 1 hour.
- **Total: 5 droplet-hours, about $1.25**, through `rent.py up <job list> <machines> <study>` (simulator job lists are
  its native input). The counted batch waits for the spent pass, so allow about 2.5 h wall time.

## What would need David

- **Branch C-chance.** Running a second counted batch (82-86) for the same candidate after its counted batch failed
  changes the counted rule from one batch to "retry on fresh seeds". That is a change to rule structure (PROCESS 30),
  so it is David's decision. Without it the pre-flight stays NO-GO on S, and the re-flight waits.
- Nothing else here. C-Sa against C-Sb is a trade-off between parts of the bundle that both passed their gates, logged
  under PROCESS 19b.

## Launch (staged and dry-run tested 6 Nov 2026, ~16:30 UTC; nothing launched)

Job lists in `out/consolidate/`, written by `prestage_s_jobs.py` (`--check` confirms them). The candidate's tag is
`pfs-hl03`: pf2's switches with `STATE_HL_SHORT=0.3` in place of 0.001, nothing else changed (asserted by the script).

1. Spent GO pass: `python3 rent.py up out/consolidate/prestage-S-spent-jobs.txt 2 prestage-s-spent --size
   s-8vcpu-32gb-amd --hours 1` (pfs-hl03 seeds 0-9 and ov1b-base 5-9; ov1b-base 0-4 are stored), and its self-concept
   runs `python3 rent.py submit model out/consolidate/prestage-S-spent-sc-jobs.txt`. Self-concept
   lines go to the pool because shard.py on an `up` machine knows only patterns.py outputs.
2. Attribution, after S is read: `python3 rent.py up out/consolidate/prestage-S-attrib-jobs.txt 1 prestage-s-attrib
   --size s-8vcpu-32gb-amd --hours 1` plus `rent.py submit ... prestage-S-attrib-sc-jobs.txt` (ov1b on 77-81).
3. Counted batch, only after a clean spent GO, the registration (seeds 82-86 reserved in work queue) and its review:
   `python3 rent.py submit model out/consolidate/prestage-S-counted-jobs.txt --sealed
   prestage-s`. Every output lies under `out/sealed/prestage-s/counted/`.

Each was dry-run: `up` printed the bodies and the budget line ($1.00 and $0.50 at a 2 h deadline; at `--hours 1`, half
that), and `submit --dry-run` printed the job specs. The pool needs a pool worker up (`rent.py pool up`) for the
`submit` lines.
