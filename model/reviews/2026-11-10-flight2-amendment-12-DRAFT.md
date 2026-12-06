**Outline, committed before the body (brief: prior first).** Amendment 12 to flight 2's registration DRAFT, text only, no run. A12.0 status and what the author read and did not read. A12.1 G7: how flight 2 reads retention after G7's assist17 FAIL. A12.2 G6: the E3 null rule, version 2, with paired twins, a real-strength item-frequency family and the registered item-frequency family moved to disclosure; numbers from the spent-data runs; what a pass now means (PROCESS 46). A12.3 E3 flies as registered, its three known misses disclosed as flagged gaps. A12.4 the secondary comparators and the half-B secondary manifest under Option A (benchmark DESIGN.md §4.3, §11), with the two orders laid out for David (wait for the secondaries, or score the primary first). A12.5 the review-depth audit's four proposals, each adopted or declined (reviews/2026-11-10-flight2-review-depth.md). A12.6 the other decisions since Amendment 11 (-) and whether each changes what flight 2 reads (PROCESS 48, among them). A12.7 the strings. A12.8 the code this needs (diff in reviews/2026-11-10-flight2-amendment-12-code-DIFF.md, not applied). A12.9 open questions for David. A12.10 what the cross-family reviewer and the code checker must check.

# Flight 2 (`retention-weeks`): Amendment 12 DRAFT (G7, G6 version 2, E3 as registered, the secondaries)

**Status: DRAFT, NOT REVIEWED, NOT IN FORCE.** Written 10 Nov 2026 by a worker agent for the main session, as text
only. It is an amendment to `reviews/2026-11-07-flight2-registration-DRAFT.md` (s1-s11, Amendments 1-11) and is meant to
be appended there, unchanged, once a fresh cross-family reviewer has read it (PROCESS 46, 48). Nothing here was run.
Nothing here lifts hold: half B stays sealed, and no RUN-OPEN, G1 conditions-met line, S-H1 sign file or
scoring follows from this text. Where this amendment needs code, the code is a proposed diff in
`reviews/2026-11-10-flight2-amendment-12-code-DIFF.md`, **not applied to any pinned file**.

**For the reviewer under PROCESS 46.** A12.2 changes what a PASS of E3's null rule means, both in the G6 rehearsal
(a RUN-OPEN gate) and in flight (s4.3b, which decides whether retention is read). A12.1 changes how G7 is satisfied.
Both change what a pass means, so both need a fresh review before RUN-OPEN. A12.3 and A12.4 change no rule of the
primary. A12.4 registers rules that a later amendment must meet; it registers no rival.

**What the author read.** The registration DRAFT in full at its Amendment 11 text; the registration review of record
, the amendments review and the A8-A9 review; the code check of record; the decision log
-; `flight2.py`'s docstring, `PINNED`, `g6`, `g6_ok`, `g7_ok`, `job_e3`, `job_list`, `outputs`,
`decision_exists`, `at_code`; `score_flight2.py`'s `e3_null_rule`, `core`'s floor and bias-correction lines,
`g6_record`, `g6_score`, `pass_wording`, `write_md` (read only, to write the diff); `flight2_floor.py`'s world list and
`planted`; `reflight_floor_v3_rehearsal.truth`; `diag/g6_slopes_offset.py`'s twin construction (`truth_variant`);
`preflight2.py`'s docstring and `score_preflight2._c7`; the committed G6 records
`out/flight2-e3null-rehearsal-{A,bridge06,assist17}.json`, the G7 record `out/flight2-blr-assist17-rehearsal.json`
and the G9 record `out/flight2-floor.json` (verdicts and aggregates); `out/audit/g6-itemfreq-diagnosis-2026-11-09.md`
and its JSON; `out/audit/g6-slopes-diagnosis-2026-11-10.md` and its JSON; `out/audit/g7-assist17-diagnosis-2026-11-09.md`;
`out/audit/e3-fix-trial-2026-11-10.md`; `out/audit/sim-gap-sparse-2026-11-10.md`;
`out/audit/flown-e3-recovery-2026-11-10.md`; the state-estimator benchmark §4.3, §11, §12, §15,
§16, §17; PROCESS 46-48; PLAYBOOK §5d-§5e; `holdout.yaml`'s algebra0607 entry; a working note not in this repository's flight-2 lines; the median
`seconds` of the G6 fits' integrity records in scratch (no outcome statistic), for the cost lines.

**What the author did not read.** No outcome field of half B, no file under `out/sealed/`, nothing under the working copy's
`flight2/algebra0607-B` and nothing of half B's structure beyond what committed registration text and committed
aggregates already state. No untouched KDD file, nothing of ASSISTments 2012, nothing under the programme's private research folder or
`a separate study`.

**Disclosure: what the author knows when writing the rules below.** Every number the G6 runs produced on the three spent
corpora is known: the family means, the paired twins of on half A and assist17, which fits clipped, and which
clauses failed. The version-2 rule in A12.2 was written with those numbers in view. Its limits are the registered ones
(±.005, ±.0025, the C7 clip cap), with two exceptions marked **NEW**: the N-calibration count for 30 worlds, derived
from the registered false-fail rate, and the validity allowance of one judged world, derived from the spent fits'
invalid-fit rate and written knowing one invalid twin fit (A12.2 (e)). A12.2 (g) states what the version-2 rule
is expected to read on each corpus from the fits that exist. No number of half B's outcome enters anything here.

## A12.1 G7: how flight 2 reads retention after the assist17 FAIL

**What happened.**
- G7 ran the judged all-returns statistic's Best-LR floor v3 on spent assist17 and read
  `Retention floor: FAIL at an earlier commit: N-centring, N-calibration, family` (`out/flight2-blr-assist17-rehearsal.json`,
  committed). The pooled null T was +.0152 (SD .0049, k 20); 17 of 20 null CIs excluded 0; the
  systematic part was +.0135 to +.0146 in every family. S and K passed.
- The diagnosis (`out/audit/g7-assist17-diagnosis-2026-11-09.md`) found a KC-combination mismatch: the planted
  worlds learn per KC combination, Best-LR counts per single KC. Recoding Best-LR's KCs as the combination removed the
  bias in all three families (mean +.0001 against +.0146). The diagnosis prior's row-level clause failed, because the
  error spreads through Best-LR's shared coefficients; the diagnosis flags that deviation.
- David kept judged statistic (option 1) and accepted the refit clause as settling the cause. G9 on half
  B's structure then read `Retention floor: PASS at an earlier commit` (`out/flight2-floor.json`): pooled null T +.0010
  [-.0002, +.0022]; family means plain +.0009, slopes +.0008, itemfreq -.0011.

**How flight 2 reads retention. CHANGED: none of the reading; the gate's text only.**
- The judged statistic, the four-step rule, the sets (U and all rows) and every threshold of s4.2 stand as registered.
- **The Best-LR floor of record is G9** on half B's own structure (s4.3a), which passed. The bias-corrected T stays
  report only (s4.2).
- **The in-flight re-run after an H3 drop stands** (s4.3a): if H3 drops any row, the 23 worlds are rebuilt on the run
  cache and refitted, and that reading becomes the floor of record. This is the one path by which a G7-type bias could
  still reach the reading on half B, and its failure reads `RETENTION NOT READ: FLOOR`, as registered.
- **The G7 FAIL record stays as committed.** It is not re-run, rewritten or relabelled.
- **What the failure limits, disclosed beside any reading.** The floor rule fails on a KC structure like assist17's
  (102 KCs, 4.03 combinations per KC, .467 of rows on multi-KC items; half B .057, half A .054; diagnosis §3). A
  retention reading on half B says nothing about how Best-LR's T, or the E3 - Best-LR contrast, would read on such a
  corpus. The mismatch is Best-LR's encoding against the worlds' learning unit; E3's unit of state is the KC
  combination (s3), and E3's null rule centred on assist17 (+.0018 [-.0001, +.0036]).

**The gate. CHANGED: G7 (s8).** G7 holds when either:
1. `out/flight2-blr-assist17-rehearsal.json` reads `Retention floor: PASS` (as registered); or
2. **NEW.** The registration carries the line `G7 assist17 accepted: `, and all of these hold:
   - the decision log holds exactly once, with `decided_by` `human:david` (a delegated or agent decision does
     not satisfy this line);
   - the record is the committed FAIL record, unchanged since it was first added, and its verdict is
     exactly `Retention floor: FAIL at an earlier commit: N-centring, N-calibration, family`;
   - its prior (`out/ledger/prior-flight2-blr-assist17-1108.json`) was committed before it;
   - it is at the current `FLOOR_FILES` (no floor-path file has changed since; the diff in A12.8 changes none).
- `--gate-selftest` gains five refusals: the line naming a decision not in the log; naming an agent decision; a record
  edited after it was first added; a FAIL record with other clauses; a floor-path file changed.
- No string changes.

**A note for flight 3, not a flight-2 change.** ASSISTments 2012 is reserved for flight 3. If its KC structure
is like assist17's, the G7 lesson applies there: the floor's worlds and Best-LR's encoding must share a learning unit.

## A12.2 G6: E3's null rule, version 2

### (a) What the three rehearsals read (as committed)

| corpus | record (code commit it was run at) | verdict | what failed |
|---|---|---|---|
| half A | `out/flight2-e3null-rehearsal-A.json` | `E3 NULL RULE: FAIL: invalid E3 null fit` | all 25 itemfreq fits over C7's clip cap (.102-.144); all 75 plain and slopes fits valid (.032-.081) |
| bridge06 | `out/flight2-e3null-rehearsal-bridge06.json` (03192713) | `E3 NULL RULE: FAIL: N-calibration all rows, N-calibration U, family all rows` | 4 of 20 CIs exclude 0 (U 5), all itemfreq; itemfreq family +.0074 |
| assist17 | `out/flight2-e3null-rehearsal-assist17.json` | `E3 NULL RULE: FAIL: family all rows` | slopes family -.0026 |

Report only, on half A's 15 valid worlds: centring and calibration pass, and the slopes family reads -.0032 (§5).

### (b) What the diagnoses found, and what each means for the clause

- **Half A's slopes -.0032 is mostly the seeds' draws, not slope heterogeneity** (§1). The same five seeds'
  draws fitted with one shared slope (the "none" twins) read -.0022 (SE .0011). The paired effect, world minus twin, is
  -.0011 (SE .0009). The plain worlds' world-to-world SD on half A is .0025, so a five-world family mean has an SE of
  .0011 with no effect at all.
- **Assist17's slopes offset is heterogeneity** (§1): paired -.0032 (SE .0010), twins +.0006 (SE .0010). It grows
  with the gap rows' lag in opportunity behind the same-session rows (same-minus-gap log(1 + opp): half A .39, half B's
  structure .41, assist17 .76). Interpolated linearly to half B's structure, about -.0012 planted; scaled to real
  heterogeneity, about -.0015 on half A [-.0025, -.0006] (§4; a two-point assumption, not a fit).
- **The item-frequency family is E3's sparse-item miss** (§3). E3 places items with few calibration rows at
  their component's centre, which is wrong under a frequency gradient; on half A that drives the clipping, on bridge06
  a +.0074 offset. **The worlds plant a gradient about 4.5 times real half A's:** real half A's frequency slope is .057
  against the itemfreq worlds' .246-.267 (§4; ratio .220, range .212-.230 over the three worlds measured).
- **No E3 variant removed either miss without harm**. E3 flies as registered (A12.3).

So the registered family clause mixes three things: seed scatter (half A slopes), a real E3 miss at about the planted
strength (assist17 slopes), and a real E3 miss at a strength real data do not carry (item frequency). Version 2
separates them.

### (c) Precision, from the spent runs

World-to-world SD of the systematic part T(p_true - E3), all rows, from the committed records (no refit):

| corpus | plain (10) | slopes (5) | itemfreq (5) | paired slopes - twin (5) | twin (5) |
|---|---|---|---|---|---|
| half A | .0025 | .0019 | (invalid) | .0019 | .0025 |
| bridge06 | .0012 | .0017 | .0010 | not fitted | not fitted |
| assist17 | .0025 | .0017 | .0027 | .0023 | .0022 |

Sources: `out/flight2-e3null-rehearsal-{bridge06,assist17}.json` (`e3_null_rule.sets.all.worlds`);
`out/audit/g6-slopes-diagnosis-2026-11-10.json` (`derived`: `plain_world_sd`, `slopes_full_cached_T`,
`paired_full_minus_none`, `none_controls_T` and the assist17 counterparts; SD = SE x sqrt(5)).

- **Pairing does not shrink the SE.** A pair's SD (.0019-.0023) is about a single world's (.0017-.0025), because E3's
  fit-to-fit noise is not shared between a world and its twin. What pairing removes is the seed-shared offset (half A:
  -.0022 of the -.0032). So pairing changes what the clause measures (the feature's own effect), not how precisely.
- **Five pairs are precise enough for ±.0025.** At assist17's pair SD (.0023) the SE of a five-pair mean is .0010, and
  the limit sits 2.4 SE from 0: a true zero fails about 1.7% of the time (two-sided normal); at half A's (.0019), 2.9 SE
  and 0.4%. More worlds are not needed for the paired clauses.
- **The plain-type family is better resolved with the twins in it.** The twins are plain-type worlds (shared slope,
  no frequency term). With them the family has 20 worlds; at an SD of .0025 its SE is .0006 and the limit sits 4.5 SE
  from 0.

### (d) The worlds. NEW: 15 per corpus, E3 only

- **Registered and unchanged:** plain (10: null-a, null-b, null-c, s1001-s1007), slopes (s2001-s2005), itemfreq
  (s3001-s3005), all from `reflight_floor_v3_rehearsal.truth` via `flight2_floor.planted`. Best-LR's floor (s4.3a, G9)
  keeps exactly these and its 23 worlds; nothing in A12 touches it.
- **`slopes_twin` s2001-s2005 (NEW).** "none" world: the slopes world's draws in its order (alpha, delta, Lu,
  Mc, then the outcome uniforms), with Lu and Mc drawn and not used, and one shared slope .3. It must equal
  `diag/g6_slopes_offset.truth_variant(df, seed, "none")` bit for bit, and the same construction in mode "full" must
  equal `truth(df, "slopes", seed)` bit for bit (both self-tests).
- **`itemfreq_twin` s3001-s3005 (NEW).** `truth(df, "plain", seed)`. The itemfreq branch of `truth` makes no draw of
  its own (it transforms delta), so the plain world with the same seed shares alpha, delta and the uniforms with the
  itemfreq world. A self-test asserts the shared draws.
- **`itemfreq_real` s3001-s3005 (NEW).** `truth`'s itemfreq construction with the gradient at half A's measured
  strength: delta = -0.110 z + sqrt(1 - 0.110²) e, the same draws. 0.110 = 0.5 x .2195 (§4: .0568 against the
  three worlds' mean .2586), rounded once. It is a measurement of spent half A, the other random half of half B's tutor,
  and it is applied unchanged to every corpus. It shares its twin with `itemfreq`.
- **All 15 are E3-only.** They are planted on the frame being fitted (the spent cache in G6; half B's run cache in
  flight, after RUN-OPEN), from non-outcome fields only (learner, item, combination, opportunity, item row counts). They
  have no pre-RUN-OPEN world file, so their integrity is by determinism: each `e3null` job records the sha256 of its
  planted y and p_true, and the scorer re-plants and compares before reading (`FLIGHT 2 NOT READ: INTEGRITY: <...>` on a
  mismatch).
- **Judged worlds (30):** plain 10, `slopes_twin` 5, `itemfreq_twin` 5 (together the 20 plain-type worlds), slopes 5,
  `itemfreq_real` 5. **Disclosed, never judged (5):** itemfreq at the registered strength (the stress family).

### (e) The rule, version 2. CHANGED: s4.3b, A1.8 and G6

E3 (the bundle, `step+dose@all`, `job_e3` unchanged) is fitted on all 35 worlds, 5 folds each (175 fits). The judged
statistic and its arithmetic are s4.2's. Clauses:

1. **Validity. CHANGED (NEW allowance).** A world with any C7-invalid fold fit is invalid. The rule fails on validity if
   more than one of the 30 judged worlds is invalid. An invalid judged world is left out of every clause, and a pair
   with an invalid member is left out of its paired mean. The stress family's validity is reported only (clause 7).
   The real run's C7 (s4.1) is unchanged.
   - *Derivation:* across the spent G6 and fits of plain-type and slopes worlds (half A 123, bridge06 80,
     assist17 105), 1 of 308 fits was invalid: half A's twin s2005, fold 3, clipped .106 (§1). That is .0032 a
     fit, .016 a five-fold world, so .48 invalid worlds expected among 30. "None allowed" would then fail a sound E3
     about 38% of the time; "at most one" about 8.5%.
   - *Written knowing* that twin s2005 is one invalid world, and that a twin built as was reproduces it
     deterministically. With "none allowed", half A would fail version 2 on that fit alone.
2. **N-centring (as registered, on the judged worlds).** The pooled mean of the valid judged worlds' T, with its t-CI
   (t at k - 1 df; 2.045 for 30), lies inside ±.005, on all rows **and** on U.
3. **N-calibration. CHANGED (NEW count).** At most **4 of 30** judged CIs exclude 0, on each set. *Derivation:* the
   registered "at most 3 of 20" fails a calibrated instrument with probability .016 (binomial, .05 a world); "at most 4
   of 30" keeps it at .016 ("at most 3" would be .061). With 29 valid worlds, still at most 4. The SD ratio is reported,
   not judged (as registered).
4. **Plain-type family. CHANGED.** The mean systematic part over the 20 plain-type worlds lies inside ±.0025, on all
   rows.
5. **Slopes, paired. CHANGED.** H_s, the mean over seeds of [systematic(slopes s) - systematic(slopes_twin s)], lies
   inside ±.0025, on all rows. Its t-CI (t at 4 df, 2.776) is printed; the point is judged, as the registered family
   clause judged a point.
6. **Item frequency at half A's real strength, paired. NEW.** H_r, the mean over seeds of [systematic(itemfreq_real s) -
   systematic(itemfreq_twin s)], lies inside ±.0025, on all rows; t-CI printed.
7. **The stress family, disclosed. CHANGED: no longer judged.** For itemfreq at the registered strength: its mean
   systematic part, its paired effect H_f against the same twins, and the number of its 25 fits over the clip cap with
   the range of clipped shares, all printed. It enters no clause and no string of the primary.

**Verdict strings (G6 records and in flight):** `E3 NULL RULE V2: PASS`, or `E3 NULL RULE V2: FAIL: <clauses>`, with
clauses from `validity`, `N-centring all rows`, `N-centring U`, `N-calibration all rows`, `N-calibration U`,
`plain-type family`, `slopes paired`, `item frequency (real strength) paired`. The disclosure line:
`ITEM-FREQUENCY STRESS FAMILY (report only): systematic <v>, paired <v> [<lo>, <hi>], <n> of 25 fits over the clip cap
(<min>-<max>)`, or `... paired NOT READ (invalid twins)`.

**In flight (s4.3b, CHANGED).** The same seven clauses on half B's run cache. A FAIL, or more than one invalid judged
world, still reads `RETENTION NOT READ: FLOOR (E3)` and the flight `FLIGHT 2: RETENTION NOT READ: FLOOR (E3)`, as
registered. The disclosure line rides in the result and in the PASS wording (A12.3), never in the flight string.

**What else reads E3's nulls.**
- **The bias-corrected T (s4.2, A1.2; report only). CHANGED:** E3's null mean is the pooled mean of the valid judged
  worlds. The registered 20-world mean is printed beside it where its fits are valid.
- **Per-bin (s4.4; report only): unchanged.** It keeps the registered 20 worlds. A bin's E3 offset that includes an
  invalid itemfreq fit is printed with `(includes invalid fits)`.

**The G6 gate. CHANGED.** For each of half A, bridge06 and assist17, either:
- the record reads `E3 NULL RULE V2: PASS`, committed after a fresh per-corpus prior
  (`out/ledger/prior-flight2-e3null-rehearsal-<corpus>-*.json`, a new version) and after its previous version, at the
  current `G6_FILES` (as registered); or
- **NEW.** the registration carries `G6 <corpus> accepted: <Rnnnn>`, the decision is in the log once with `decided_by`
  `human:david`, and the record is that corpus's committed version-2 FAIL, unchanged since first added, after its prior,
  at the current `G6_FILES`. The registered `G6 assist17 cut:` line (A1.8, a cost cut) is kept and is a different act:
  it skips the run, it does not accept a result.
- A1.8's "the 10 plain nulls at least" on assist17 is superseded: every family exists there.

**Cost.** E3 null fits take a median of 335 s on half A, 521 s on bridge06 and 122 s on assist17 (the G6 integrity
records). `g6_score` refuses fits not run at the current code (G2 n3), and the diff changes pinned files, so all 175 fits
per corpus are refitted at the new pins: about 16 core-hours on half A, 25 on bridge06 and 6 on assist17, about 47 in
all. In flight on half B, 175 E3 null fits at about 6.3 core-minutes (half A's 5.6 scaled by 957k / 851k rows) are about
18 core-hours, against the registered 10. G5's full-path rehearsal on spent half A re-runs at the new pins (its record
is at every PINNED file), with the 75 new null fits added. The floor-first screen (A12.5) costs about 20 core-hours more,
reusing the existing fits.

### (f) What a pass now means (PROCESS 46)

A version-2 PASS on a corpus means, on that corpus's structure, with no forgetting planted:
- E3's retention T is centred within ±.005 and calibrated, pooled over 30 null worlds that include learning-slope
  heterogeneity and a real-strength item-frequency gradient;
- E3's systematic offset is within ±.0025 where difficulty and learning are as the plain worlds plant them;
- planted slope heterogeneity adds no more than ±.0025 to E3's offset, against the same draws with one shared slope;
- an item-frequency gradient of half A's real strength adds no more than ±.0025, against the same draws without it.

It no longer means:
- **that E3 is centred under the registered item-frequency gradient** (4.5 times real half A's). E3 is known not to be:
  on half A it clips over the cap on every such fit, and on bridge06 it reads +.0074. That family is disclosed, not
  judged. A positive offset of this kind pushes E3's T up toward 0, the false-PASS side, so the disclosure is printed
  beside any PASS (A12.3);
- **that the total offset on a slopes world is within ±.0025.** The plain-type and paired limits add, so a slopes
  world's total offset can reach about ±.005, which N-centring still bounds in the pool. A negative offset of this kind
  pushes E3's T toward `MISSES FORGETTING OVER RETURNS`, the false-FAIL side;
- that every invalid null fit stops the reading: one invalid judged world is allowed.

What is unchanged: the judged statistic, its four-step rule, the retention strings, Best-LR's floor of record (G9), C7
for the real run, and the rule that a failure of E3's null rule leaves retention unread.

### (g) What version 2 is expected to read, from the fits that exist (not a result; the priors come later)

| corpus | plain-type family | slopes paired | item frequency, real strength | validity | expectation |
|---|---|---|---|---|---|
| half A | plain 10: -.0003; twins (5 slopes): -.0022; itemfreq twins not fitted | -.0011 (SE .0009); -.0012 without s2005 | not fitted (linear scaling of the stress offset would give about +.0014; clipping is not linear) | one invalid world known (twin s2005) | likely PASS |
| bridge06 | plain 10: **+.0024** (SE .0004), at the edge | not fitted (slopes raw +.0008) | not fitted (about +.0011 by linear scaling of +.0074 - .0024) | all 100 fits valid | uncertain: the plain-type clause alone may fail |
| assist17 | plain 10: +.0018; twins +.0006 | **-.0032** (SE .0010) | not fitted (about -.0002 by scaling) | all fits valid | likely FAIL on slopes paired |

- **Bridge06's plain family is a real offset, not scatter** (+.0024, SE .0004): if version 2 fails there on the
  plain-type clause alone, that is a finding about E3 on the tutor family half B belongs to, in the false-PASS direction,
  and goes to David (PROCESS 47 first).
- **Assist17's slopes paired effect is expected to fail.** Its structure lags gap rows furthest behind same rows (.76
  against half B's .41). The in-flight rule on half B's own structure is the binding test, as G9 is for Best-LR. Whether
  to accept assist17's version-2 FAIL by a `G6 assist17 accepted:` line, as accepted G7's, is David's (A12.9 Q2).
- **Half B (structure only, §4):** slopes paired about -.0012 planted; itemfreq-type validity unknown. Half A's 25
  invalid stress fits make invalid stress fits on half B likely, which version 2 discloses instead of failing on.

## A12.3 E3 flies as registered, with its three known misses disclosed

**No change to E3.** The bundle (s2), its flags, its fitting rows, knots, prior and constraint stand. The E3-path files
(`preflight2.py`, `estimator.py`, `gstate.py`, `fstep.py`, `calibrate.py`, `engine.py`, `tstate.py`, `irt_guess.py`)
keep their A11 hashes; the diff in A12.8 touches none of them. The E3 fix trial adopted no variant, and the
simulator now reproduces E3's misses.

**The three known misses, flagged gaps, each with its source and the direction it pushes flight 2's readings:**

| miss | evidence | real-data exposure, as measured | bears on | direction |
|---|---|---|---|---|
| **sparse-item placement** | (mechanism, half A); (bridge06 +.0074); (a1, a2: no variant helps; a1 fixes bridge06 but over-corrects half A to -.0040 and wrecks recovery); (SPARSE_ITEMS: W1 claims +.11 to +.15 above truth at 16+ answers, 80% coverage down .05-.13) | real half A's frequency gradient 22% of the stress worlds'; real half A's E3 clips .049-.052, profiled d .97 (§4) | E3's null rule (A12.2, disclosed); E3's T | positive offset in T: toward a false PASS |
| **combination slopes** | (paired -.0011 half A, -.0032 assist17); (b1 moves assist17 by 29% and harms the plain KDD worlds); (SLOPE_HET: W2 +.22/+.23 above truth at 32+ answers) | real-scaled half A -.0015 [-.0025, -.0006]; combination heterogeneity measured at 2.25 times planted, a ceiling (§3-§4) | E3's null rule (A12.2, judged paired); E3's T | negative offset in T: toward a false `MISSES FORGETTING OVER RETURNS` |
| **over-confidence** | (flown E3: W1 and W2 80% coverage .54-.73, false mastery .13-.30, above .07 in every stratum); (c1, c2: no help); (every feature world still over-confident) | simulator only; not measurable on real data | the false-mastery secondary (s4.7) and any knowledge-state claim; not T | intervals too narrow; mastery claimed too often |

**Two further simulator results, disclosed, report only.**
- With no session-start drop in the world, the flown gap term raises W2's bias at 32+ answers by +.087, to +.05 / +.07
  (under the .10 limit): it absorbs ordinary day-scale forgetting.
- At the sourced answer-level size of a session-start drop (one seed, report only, decides nothing), the flown gap term
  takes back under half of the drop, and W2 at 16-31 answers reads -.24 below truth. If real data carry such a
  drop, the residual would push E3's T toward `MISSES FORGETTING OVER RETURNS`.

**Where they are disclosed. CHANGED: `pass_wording`, RESULT.md and the false-mastery line (report only).**
- Beside a PASS, after A1.3's wording: "E3 flies with three known misses, flown as flagged gaps: it mis-places items with
  little calibration data when difficulty depends on frequency (stress family on half B's structure: <the disclosure
  line>); it under-fits item-by-learner learning slopes (paired offset on half B's structure <H_s> [<CI>]); and on the
  simulator its knowledge-state intervals are over-confident (80% coverage .54-.73, false mastery .13-.30; ). The first pushes T toward a pass, the second toward a fail."
- Beside any other retention string, the same sentence in RESULT.md.
- Beside the false-mastery readout (s4.7), in RESULT.md: "on the simulator the flown E3 claims mastery too often
  (false mastery .13-.30 at P >= .95)". The false-mastery suffix and its thresholds are unchanged.
- **Subsystem status.** These are flagged gaps of the state-estimator subsystem, flown with disclosure under
  `state-estimator-overconfidence` and the two misses' items (`e3-simulator-alignment`). The
  `fly_flagged` entries in `flight.yaml` are the main session's to write; this amendment proposes them and writes none.

**If E3 changes before RUN-OPEN** (name the next candidates: a shrunk, bounded frequency centre; a
within-item combination slope; a re-sized drop), the change needs its own amendment, voids every G6 record and G5, and
needs a fresh review. Amendment 12 registers the flown E3 only.

## A12.4 The secondary comparators and the half-B secondary manifest

**What is decided.** The state-estimator rivals (roster: IRT, BKT, PFA, Best-LR, DKT,
AKT, simpleKT, HawkesKT, IEKT; an unpublished comparator, left out) may reach flight 2 only as **secondary comparators**, through the state-estimator
benchmark on spent data, under Option A (item 1): every rival gated on bridge06 and with F1 at 25% on bridge06's
and half A's structure (DESIGN §11). The primary verdict stays as registered.

**What this amendment does and does not register.**
- **It registers no rival.** The benchmark's registration is not ready (about three weeks; DESIGN §11 puts Option A at
  about 21-22 days of local wall time from the run's start). No rival has a half-A result to write a prediction from.
- **It registers the rules a secondary must meet** (DESIGN §11 items 1-8, adopted here as registration text):
  1. a sealed folder `out/sealed/flight2-secondary-rivals/` for the secondaries' half-B outputs, sealed under PROCESS 38,
     written in this container only;
  2. a secondary section in flight 2's write-once manifest, per rival: code pins (file sha256s, the pyKT commit), frozen
     configuration, the sha256 of its per-row prediction file, run status `DONE`, `NOT RUN` or `ERROR <type>`; written
     when the secondaries finish, before any outcome of half B is read for any purpose;
  3. the integrity check extended to that section: a mismatch marks that rival `NOT READ (integrity)` and never changes
     the primary's integrity result;
  4. a separate `READ-OPEN SECONDARIES` step, allowed only when the primary's result file exists at a commit;
  5. the primary does not wait past its scheduled read: a rival not finished by then is `NOT RUN`, and a rival trained
     later on half B is never scored;
  6. outside the verdict, every suffix and every tier; an error reads `NOT READ (error: <type>)`;
  7. the training jobs run under flight 2's half-B access rules after RUN-OPEN, in this container; no half-B per-row
     output or parameter goes through git;
  8. a fresh independent review (PROCESS 46, cross-family under PROCESS 48) before RUN-OPEN.
- **The roster attaches by a later amendment** (call it the roster amendment), written from the benchmark's half-A
  results, before RUN-OPEN. It names each rival that passed, its frozen configuration and training budget, its
  predictions (held-out log loss and AUC on half B as rival - E3 and rival - Best-LR at max_iter 1,000, each with a
  probability; the retention T on U and all rows, with `(no clock)` or `NOT READ (gap floor)` as DESIGN §11 sets; the
  separability check at half B's size), **the primary's scheduled read time** (the deadline in item 5, a fixed number of
  days after RUN-OPEN), and the code for items 1-4 and the training jobs, with its own code check.
- **Against which E3.** DESIGN §4.3 and §11 write the secondaries' predictions against "the E3 the amendment
  registers", expecting an E3 fix in Amendment 12. There is none (A12.3), so the predictions are written against the
  flown E3, the benchmark's own reference, and no `E3-A12` variant is needed. DESIGN §11's sentence naming Amendment 12
  as "the one that adopts the E3 fix" needs a matching edit by the benchmark's author (proposed in the QUEUE text).

**Half B opens once. The two orders, laid out; the choice is David's.**

| | **W: flight 2 waits for the secondaries** | **P: the primary is scored first** |
|---|---|---|
| what happens | the benchmark runs (Option A); the roster amendment is written, reviewed and code-checked; then RUN-OPEN, the primary's jobs and the rivals' training on half B, the manifest with its secondary section, the primary's reading, then `READ-OPEN SECONDARIES` | RUN-OPEN once A12's review, the code check of its diff, the G6 version-2 rehearsals, G5 and David's lift are done; the manifest carries no secondary section; the result reads `SECONDARY COMPARATORS: NONE REGISTERED (primary scored first)` |
| time before RUN-OPEN | about 3 weeks for the benchmark (21-22 days local by DESIGN §11), plus the roster amendment's review; then about 3 days to train five deep rivals on half B (about 27 core-hours each) before the primary's scheduled read | A12's review and conditions, the code check, about 47 core-hours of G6 refits and G5's re-run: days, not weeks |
| what it buys | every passing rival tested out of sample on half B beside E3, IEKT included (the literature's strongest on this tutor family) | the primary verdict without three more weeks of hold; the benchmark runs on spent data with no clock pressure |
| what it costs | about three more weeks under hold; any E3 change adopted meanwhile (A12.3) voids the G6 records and G5 and needs another amendment | no rival is ever a flight-2 secondary: half B is opened once, and DESIGN §11 item 5 forbids scoring a rival trained on half B after the primary is read. The rivals inform flight 3 and later flights only |
| the primary verdict | unchanged | unchanged |

- **No third order.** Opening half B for the primary and training the rivals on it afterwards is excluded by item 5:
  their predictions would be made after the primary's reading, by agents who had seen it.
- Best-LR, IRT and Best-LR with per-KC time windows stay flight 2's own comparators under either order; their benchmark
  numbers only inform the roster amendment (DESIGN §11).

## A12.5 The review-depth audit's proposals (reviews/2026-11-10-flight2-review-depth.md)

1. **Floor first, then amend. ADOPTED, in this form.** The audit found that the additions made after registration
   (rivals, decomposition, Best-LR+) were reviewed and code-checked before their floors ran, and most then failed. For
   this amendment:
   - **The G6 version-2 screen runs before the review reads A12**, on spent data, through an unpinned script that
     imports pinned code read-only (as did), with its prior committed first. It fits the 75 new
     worlds per corpus and reuses the 100 existing fits. About 20 core-hours (A12.2 (e)). No pinned edit.
   - **Stated before it runs:** the pinned diff (A12.8) is applied only if half A and bridge06 read version-2 PASS on
     the screen; any non-PASS starts a diagnosis first (PROCESS 47), and assist17's result goes to David either way.
   - The gate records (G6, at the new pins) are then the refits of record. The screen is not a gate and is never read
     as one.
   - The roster amendment (A12.4) follows the same order already: a rival enters only after its benchmark floor passed.
2. **Batch minor fixes. ADOPTED.** A12's code check is one stage covering the G6 version-2 code, the G7 line, the
   disclosures and the RESULT.md fix. Its minor findings are folded into the next pinned change with a self-test each,
   not given a re-check stage of their own. A blocking or major finding still gets a re-check by the same checker.
3. **Keep the expensive checks where they paid. ADOPTED.** Kept: the fresh cross-family review of A12 (PROCESS 46, 48),
   the full code check of the diff and its re-check, and the instrument gates on spent data (G6 version 2 on three
   corpora, G5). Nothing is cut for A12.
4. **Log each review's findings and cost. ADOPTED for A12's own stages; the standing rule is the main session's.** The
   review and the code check of A12 each record their findings by severity (blocking, major, minor) and their agent
   hours in their own file. Drafting this amendment: one worker agent, about 2.5 hours, no compute. A process-ledger
   rule for every stage is proposed in the QUEUE text, not made here.

## A12.6 The other decisions since Amendment 11 (-)

| decision | what it says | changes what flight 2 reads? |
|---|---|---|
| | no fresh Eedi export | no |
| | DataShop transactions ds331-334 may be fetched under David's key, **not before RUN-OPEN** (they include half B's learners) | no; restated as a seal rule: no ds331-334 file is fetched or read before flight 2 is scored |
| | KPa_diff measures response format, not framing | no |
| -| G7 FAIL, diagnosis, kept; G9 PASS | yes: A12.1 |
| ---| G6 failures and diagnoses | yes: A12.2 |
| | PROCESS 47, diagnose first | applies to every non-PASS in A12.2 and A12.5 |
| -| north star, findings register, grey-box rulings, graded observations, intervention claims out of scope, close the loop, significance | no; holds already: no flight-2 string or wording claims what an intervention causes |
| | half B sealed until David lifts the hold; the seal stays after | no; restated in A12.0 |
| | G8 written, report only; DEPENDS on P9_testing for every mechanism and memory-forgetting on LF_rt and KPg_gap ([sealed], z [sealed]) | no: a DEPENDS never blocks (A1.6 Q6); A12 changes no spread-runner file, so G8 stands |
| -| cleanup: a working note not in this repository archived, the held-out budget moved to `holdout.yaml`, STATUS.md retired | **yes, in text:** s6's "work queue's held-out table records half B as spent" and RESULT.md's same sentence become "`holdout.yaml` (algebra0607, part B) records half B as spent by flight 2", written by the main session. The diff fixes the RESULT.md line |
| | E3 recovery, fix trial, simulator misses | yes: A12.3 |
| | grey-box removal candidates on the simulator | no |
| --| secondaries, roster, licences, benchmark design and code | yes: A12.4. training on half B is permitted by its licence; the seal is not affected. B4: `flight2_floor.libs` defaults `FLIGHT1_SCRATCH` to half B's structure cache; inside flight 2 that default is intended, and the benchmark's guard handles reuse (-); no flight-2 change |
| -| system frame folded in, rung reconciliation, cleanup, session-structure targets | no |
| | PROCESS 48: a second judgement from a different model family | **yes, for the gates:** A12's review is cross-family. The registration review of record, the two amendment reviews and the code check of record were same-family and predate the rule; whether G1 and G2 need a cross-family judgement of the whole registration is A12.9 Q5 |
| | XES3G5M reserved | no |

## A12.7 The strings

- **Unchanged:** every flight, retention, harness, integrity and suffix string of s6 and Amendments 1-11, including
  `RETENTION NOT READ: FLOOR (E3)` and `FLIGHT 2: RETENTION NOT READ: FLOOR (E3)`.
- **G6 records, CHANGED:** `E3 NULL RULE V2: PASS` or `E3 NULL RULE V2: FAIL: <clauses>` (A12.2 (e)). Records written
  under the registered rule keep their strings; `g6_ok` no longer accepts `E3 NULL RULE: PASS`.
- **NEW, report only:** the stress-family disclosure line (A12.2 (e) 7); the three-misses sentence (A12.3);
  `SECONDARY COMPARATORS: NONE REGISTERED (primary scored first)` under order P (A12.4).
- **NEW registration lines read by the gates:** `G7 assist17 accepted: `; `G6 <corpus> accepted: <Rnnnn>` (only if
  David accepts a version-2 FAIL). Neither is written by this amendment.

## A12.8 Code (proposed diff, NOT applied)

`reviews/2026-11-10-flight2-amendment-12-code-DIFF.md` holds it. In short:
- **New pinned file** `flight2_e3worlds.py`: the 15 E3-only worlds (A12.2 (d)), their bit-for-bit self-tests, and the
  version-2 clause arithmetic as pure functions.
- **`flight2.py`:** `e3_null_worlds()` (35) beside `null_worlds()` (Best-LR's 20, unchanged); `job_list`, `g6` and
  `_null_y` use it; the `e3null` job records the sha256 of its planted y and p_true; `g6_ok` reads `E3 NULL RULE V2:
  PASS` or an accepted FAIL; `g7_ok` accepts the line; `--gate-selftest` gains the refusals; docstring.
- **`score_flight2.py`:** `e3_null_rule` version 2; the E3-only worlds' integrity check; the bias-corrected pool; the
  disclosures in `pass_wording` and `write_md`; the RESULT.md `holdout.yaml` sentence; self-tests.
- **Not touched:** `flight2_floor.py` and every other `FLOOR_FILES` file (so G9's and G7's records stay at their
  hashes), the E3 path, the H0 files, the spread runner, the rivals, decomposition and Best-LR-with-windows files.
- **Pins:** 35 files (34 + `flight2_e3worlds.py`); `flight2.py` and `score_flight2.py` change.
- **Records to redo at the new pins, each after a fresh prior:** G6 on all three corpora (175 fits each), G5, the code
  self-tests and the gate self-test; the G2 code check re-pinned. **Records that stand:** G3, G4 (H0 files unchanged),
  G7 (with its line), G8 (runner unchanged), G9 (floor files unchanged).

## A12.9 Open questions for David

1. **The order (A12.4).** W, flight 2 waits about three weeks for the secondaries; or P, the primary is scored first
   and the rivals never reach flight 2. The primary verdict is the same either way.
2. **Assist17 under version 2.** Its slopes paired effect (-.0032) is expected to fail. Accept a version-2 FAIL there by
   a `G6 assist17 accepted:` line, on the structure argument accepted for G7 (half B's structure .41 against
   assist17's .76, with the in-flight rule on half B binding), or not? Only after the screen reports.
3. **The item-frequency family.** Version 2 judges a real-strength family (0.110, from half A) and discloses the
   registered one. The alternatives: disclose only, with no real-strength family (cheaper by 5 worlds a corpus, and no
   judged check of the false-PASS direction); or keep the registered family judged, which with E3 as registered makes
   `RETENTION NOT READ: FLOOR (E3)` on half B likely, given half A's 25 invalid fits.
4. **The validity allowance** of one invalid judged world (A12.2 (e) 1), written knowing invalid twin.
5. **PROCESS 48 and the gates of record.** Should G1 and G2 require a cross-family judgement of the whole registration
   and code, not only of A12? The author's suggestion: give A12's cross-family reviewer the whole registration, so the
   one review serves both, and make the code check of A12's diff cross-family.
6. **Bridge06's plain family at +.0024** (A12.2 (g)). If version 2 fails there on the plain-type clause alone, there is
   no pre-agreed acceptance; it would come to David after a diagnosis.

## A12.10 What the reviewers must check

**The fresh cross-family reviewer (PROCESS 46, 48).** Prior first; the same evidence as this author (A12.0's list, with
the committed records and audits), no ledger outcome beyond what this text cites. Check:
1. A12.1: that accepting G7's FAIL on changes nothing in the reading; that G9 and the H3-drop re-run are the only
   floors that decide; that the limits stated for KC structures like assist17's are stated wherever a PASS is worded.
2. A12.2 (b)-(c): that the arithmetic holds (SDs, SEs, the 2.4 and 2.9 SE, the 1.7% and 0.4% false-fail rates, the binomial .016,
   the invalid-fit rate 1 of 308 and the 38% and 8.5%), from the cited records, rounded once.
3. A12.2 (d): that the twins share the stated draws (the itemfreq branch of `truth` makes no draw), that 0.110 is derived
   as stated, and that applying half A's strength to bridge06 and assist17 is a defensible choice.
4. A12.2 (e)-(f): whether moving the registered item-frequency family to disclosure is honest given that it is the
   false-PASS direction; whether the real-strength family is a sufficient check of that direction; whether the
   paired clauses should be judged on the point or on the CI; whether "at most one invalid world", chosen with the
   invalid twin known, is a post-hoc rule; whether the plain-type family should include the twins.
5. A12.2 (g): that the expectations are stated before any version-2 fit, and that none of them was used to pick a limit
   other than the two marked NEW.
6. A12.3: that every miss is disclosed with its direction, and that nothing implies E3 was fixed or checked further.
7. A12.4: that no rival reaches the verdict, a suffix or a tier; that the two orders are laid out without a choice; that
   order P really forfeits the secondaries (DESIGN §11 item 5); that predictions against the flown E3 are consistent
   with DESIGN §4.3.
8. A12.5: whether the floor-first screen's go rule is pre-stated and sound.
9. A12.6: that no decision since Amendment 11 that changes what flight 2 reads was missed.
10. Whether anything here reads, counts or describes half B beyond committed registration text and aggregates.

**The code checker (cross-family for PROCESS 48), on the diff once applied.** Check:
1. `slopes_twin` equals `diag/g6_slopes_offset.truth_variant(df, seed, "none")` bit for bit on spent half A, and the
   same construction in mode "full" equals `truth(df, "slopes", seed)`; `itemfreq_twin` is `truth(df, "plain", seed)`
   and shares alpha, delta and the uniforms with `truth(df, "itemfreq", seed)`; `itemfreq_real` uses 0.110 and the
   same draws.
2. The E3-only worlds read no outcome column of the frame (only learner, item, combination, opportunity and item
   counts), so planting them on half B's run cache cannot leak an outcome before READ-OPEN.
3. The `e3null` job for an E3-only world records the sha256 of its planted y and p_true, and the scorer re-plants and
   refuses a mismatch before opening any sealed file.
4. `e3_null_rule` version 2 implements exactly A12.2 (e): the 30 judged and 5 disclosed worlds; validity with one
   allowed invalid world and pair exclusion; N-centring with t at k - 1; at most 4 of 30; the three family clauses on
   all rows; the stress family in no clause and no string.
5. `null_worlds()` (Best-LR's 20) is unchanged and still feeds the Best-LR floor, the bias correction for Best-LR, the
   U floor and per-bin; `e3_null_worlds()` feeds only E3's jobs and E3's rule.
6. `g6_ok` refuses `E3 NULL RULE: PASS` (version 1), accepts a version-2 PASS, and accepts a FAIL only with a `G6 <corpus>
   accepted:` line naming a `human:david` decision and an unchanged committed record; `g7_ok` as A12.1; every refusal is
   in `--gate-selftest`.
7. No file in `FLOOR_FILES`, `H0_FILES` or the E3 path changed; G9's and G7's records still pass `at_code`.
8. The retention string is decided before any disclosure runs, and every new disclosure is guarded (`NOT READ (error:
   <type>)`), so none can change it.
9. `closure()` finds no unpinned module; the pins list 35 files.

## A12.11 The maintainer's answers (10 Nov 2026)

1. **Order W.** Flight 2 waits for the state-estimator benchmark (Option A); the rival secondaries are scored in the same
   single opening of half B. The primary verdict is unchanged. No E3 change is made in the meantime (it would void G6
   and G5).
2. **assist17.** A G6 version-2 FAIL there is accepted by a `G6 assist17 accepted:` line on structure argument,
   disclosed beside the result, only if the screen shows the slopes clause alone fails. Any other failure returns to
   David after a diagnosis.
3. **Item frequency** is judged at half A's real strength (K = 0.110) and disclosed at the registered strength, as in A12.2.
4. **The one-invalid-world allowance** stays only if the cross-family reviewer judges it fair and not post hoc;
   otherwise it is removed before the diff is applied.
5. **The cross-family review covers the whole flight 2 registration and code** (PROCESS 48), serving G1 and G2 as well
   as this amendment.
6. **bridge06's plain-type clause:** a failure on that clause alone starts a diagnosis (PROCESS 47) and comes to David;
   no exception is written in advance.

7. **Half B on rented machines at flight time.** Once the hold is lifted and the flight's RUN-OPEN and sign-off
   are recorded, the in-flight jobs that read half B (training the passing deep rivals) may run on temporary RunPod
   machines: half B ships only after the sign-off, enforced in code; every file is sealed in transit and checksummed into
   the flight record; every machine is confirmed destroyed by the provider's own list, also in the flight record.
   Before then half B stays sealed and local. The roster amendment states these jobs and their rented route.
