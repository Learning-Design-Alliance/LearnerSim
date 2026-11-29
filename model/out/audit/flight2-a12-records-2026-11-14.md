# Flight 2 Amendment 12: pre-flight records at the final pins (14 Nov 2026)

Under (David adopted Amendment 12 revision 2 for flight 2) and. **The hold stands:** half B stayed
sealed. There was no RUN-OPEN, no G1 conditions-met line, no S-H1 sign file and no flight 2 scoring. Prior first:
`out/ledger/prior-flight2-a12-part2.json` and the three per-corpus G6 priors (`-1114`), committed alone at an earlier commit
before any code or run.

**Verdict: `PRE-FLIGHT RECORDS BUILT (G6 V2: A PASS, bridge06 PASS, assist17 FAIL: slopes paired; G5 FULL-PATH
REHEARSAL: PASS; recovery E3 RECOVERY A12: H4 PASS, H5 PASS; DIFFERS FROM TRIAL 4 (27 cells))`**, with the A12.8 code
check NOT CHECKED (below).

## The records

| record | string | commit | prior p |
| --- | --- | --- | --- |
| part 2 code (A12.8; A12.15 in the amendment) | applied; PINNED 36 files | and later | |
| A12.8 code check, parts 1 and 2 together (gpt-6-sol) | **NOT CHECKED**, re-check **NOT CHECKED** | reviews/2026-11-14-...-part2-code-check.md, -recheck.md | CHECKED .65 |
| gate selftest / closure / score selftests | PASS (105 checks) / PASS / SCORE SELF-TESTS: PASS | | .35 first try |
| G6 v2 half A | `E3 NULL RULE V2: PASS` | | .62 |
| G6 v2 bridge06 | `E3 NULL RULE V2: PASS` | | .72 |
| G6 v2 assist17 | `E3 NULL RULE V2: FAIL: slopes paired` (recorded, NOT accepted) | (first added) | .72 |
| G5 full-path rehearsal (spent half A) | `FULL-PATH REHEARSAL: PASS` | this commit | .6 |
| E3 recovery H1-H5 | `E3 RECOVERY A12: H4 PASS, H5 PASS; DIFFERS FROM TRIAL 4 (27 cells); W1 cov80 0.67-0.70, W2 cov80 0.54-0.71, false mastery 0.13-0.30` | | H4/H5 equal .85 |

G6 v2 numbers (all rows unless U; unrounded in the records):

| corpus | invalid judged | pooled T [t-CI] all; U | CIs excl. 0 all/U | plain-type | H_s slopes paired | H_r real-strength pair [CI] | stress line |
| --- | --- | --- | --- | --- | --- | --- | --- |
| half A | 0 | -.0009 [-.0022, +.0004]; -.0008 [-.0022, +.0006] | 2 / 4 | -.0013 | -.0013 | +.0023 [+.0013, +.0033] | systematic -.0012, paired +.0005 [-.0026, +.0035], 2 of 25 over the cap (.080-.111) |
| bridge06 | 0 | +.0009 [+.0002, +.0016]; +.0011 [+.0004, +.0019] | 0 / 2 | +.0015 | -.0020 [-.0030, -.0010] | +.0016 [+.0011, +.0020] | systematic +.0073, paired +.0059 [+.0049, +.0068], 0 of 25 (.030-.045) |
| assist17 | 0 | +.0018 [+.0005, +.0032]; +.0016 [-.0002, +.0033] | 0 / 0 | +.0010 | **-.0033 [-.0062, -.0003]** | +.0001 [-.0011, +.0012] | systematic +.0009, paired +.0006 [-.0019, +.0032], 0 of 25 (.009-.013) |

All three match trial 4's unpinned readings: the pinned code reproduces them. Half A's real-strength pair passes at
+.00229 against .0025, the margin A12.3 (e) prints. assist17 fails on slopes paired alone, with no invalid world, as
trial 3 and trial 4 read it.

## How they were run
- Half A and assist17: locally, nice 19, at most 3 processes (`FLIGHT2_SCRATCH=/dev/shm/f2a12`; the assist17 cache was
  rebuilt there from `assist-longitudinal`, md5 equal to the committed build's).
- bridge06: on RunPod CPU through the benchmark's token-free route (`bench_rent.run_stage`, sealed transport, shipped
  files md5-checked, `bridge06-cache` rentable under), ledgered as study `whole-model-flight2-g6`. One 32-vCPU pod
  timed out with nothing returned; four 8-vCPU pods (44 fits each) then ran at the committed code (all 175 integrity
  records at the current code hashes, none in error); the per-row fits came back to /dev/shm and were scored here. Every
  pod was destroyed, as confirmed by RunPod's own list. Rented spend $6.19 (cap $40).
- G5: `flight2.py --target rehearse-A --run --workers 3` (263-file manifest, 26,587 s), then `score_flight2.py
  --rehearse`: integrity clean, every string in the grammar, spread computed, tertiary fields read, side file built,
  no unpinned module, score self-tests PASS at the current code.
- Recovery: `flight2_a12_recovery.py` (pinned estimator, CAL_KW_A12's options through `estimator_recovery.FLOWN`, no
  hook), 32 jobs, locally.

## Findings
- **Recovery "DIFFERS FROM TRIAL 4":** that is the pre-written 1e-6 relative rule on summed cells. 80% coverage and
  false mastery are identical in every cell, and bias differs by at most 1.2e-7. Trial 4's cells ran on rented AMD
  droplets, and its own write-up records pod-against-local noise of this size. H4 and H5 pass.
- **The code check is not passed.** The world-hash and decision-log items were resolved at the re-check. G14 and the
  recovery disclosure were not. Both were changed after the re-check and are checked by no one but the author:
  - G14 now calls each safeguard's self-test when run_open asks.
  - The recovery numbers are now recomputed from the committed per-job records.

  Neither change touches a G6 file's rule: `flight2_roster.py` is outside G6_FILES. The recovery code is in
  score_flight2.py, which is in G6_FILES, but the G6 records were written after it was final.
- **Prior gap (new):** the version-2 records live at new paths (main session: earlier records are kept, never
  replaced). For a path with no earlier version, `prior_first` accepts any earlier prior, so it accepts the 1107 one.
  The fresh 1114 priors exist, but the gate would not notice their absence. Fixing this changes flight2.py and so
  voids the G6 records.
- **Deleted scratch inputs:** the half-A floor v3 worlds and the answerability side file had been deleted from
  scratch. Both were rebuilt with their committed generators. A container restart at 00:37 also wiped /dev/shm.
- **Fixture change:** the dry-reading fixture's stand-ins for the 15 E3-only worlds are each world's p_true (A12.15).

## What David must decide to lift the hold
1. **assist17:** whether to accept its version-2 FAIL with a new decision. Under A12.2 (e) revision 2, the decision
   must:
   - name `out/flight2-e3null-rehearsal-v2-assist17.json` and its first commit an earlier commit;
   - be decided_by human:david;
   - be committed to the log after that commit.

   The registration then carries `G6 assist17 accepted: <Rnnnn>`. **Recommendation: accept, on structure
   argument, as Q2 did for the registered E3.** The failure is the slopes-paired clause alone (-.0033 against
   ±.0025; its CI excludes 0), with no invalid world. Every other clause passes. It is the same miss, by identity,
   that Q2 accepted. assist17's KC structure (4.03 combinations per KC, .467 of rows multi-KC) is far from
   half B's (.057). On half B the slopes-paired clause is judged again in flight. The miss pushes T toward a false
   `MISSES FORGETTING`, the conservative side, and it is printed in the PASS wording.
2. **The A12.8 code check:** order a fresh cross-family check of the final pins (or let the G2 code check of record
   cover them, as it must anyway).
3. **The G14 prerequisite:** the order-W roster amendment, with safeguards whose self-tests G14 calls.
4. **The prior gap above:** whether it needs a code fix before RUN-OPEN. A fix voids the G6 records.
5. **The hold itself:** after the above, the benchmark's E3-A12 entries, the S-H1 sign file and the
   registration of record.

## Proposed decision lines (for the main session; none written)
- R04xx: Flight 2 A12 part 2 applied (flight2_e3worlds.py, v2 rule, all-35 world sha, G6/G7 acceptance lines,
  G14 in flight2_roster.py; PINNED 36). Code check of parts 1 and 2: NOT CHECKED after one re-check (G14 and the
  recovery disclosure, both since changed, unchecked). Records at the final pins: G6 v2 A PASS, bridge06 PASS,
  assist17 FAIL: slopes paired (-.0033, recorded, not accepted); G5 FULL-PATH REHEARSAL: PASS; recovery H4 and H5 PASS
  (W1 .67-.70, W2 .54-.71, false mastery .13-.30, still over-confident). Rented $6.19. Hold stands.
- For David: accept assist17's v2 FAIL by a decision naming flight2-e3null-rehearsal-v2-assist17.json at an earlier commit (or not).

## Spend and compute
LLM $0.29 (code check $.18, re-check $.11). Rented $6.19, all of it RunPod CPU: $4.22 for the timed-out pod and $1.97
for the four shards. Local work ran at nice 19 with at most 3 processes, about 50 core-hours.
