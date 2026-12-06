**Outline, committed before the body (brief: prior first, `out/ledger/prior-amendment12-revise.json`).**
Revision 2 of Amendment 12 to flight 2's registration DRAFT, text only, no run. It supersedes the 10 Nov draft
(`reviews/2026-11-10-flight2-amendment-12-DRAFT.md`, kept unchanged as the record of revision 1) in one respect above
all: **E3 changes.** (David) decided E3's slip asymptote is fixed before flight 2 flies; adopted E3 trial 4's
s30h1 with h1 and g2 as the change this amendment may carry. A12.0 status and what changed since revision 1.
A12.1 G7 (unchanged from revision 1). A12.2 G6: the E3 null rule version 2 (the rule unchanged from revision 1; its
expected readings replaced by what the screens read). A12.3 **NEW: the E3 change, s30h1 + h1 + g2, with its evidence
and its disclosures.** A12.4 the secondaries (order W, decided; the E3 they are predicted against). A12.5 the
review-depth proposals (the floor-first screen is done: E3 trials 3 and 4). A12.6 the decisions since Amendment 11,
now to. A12.7 the strings. A12.8 the code (patch for the E3 change; revision 1's diff for G6 v2 and G7). A12.9
what David decides when he lifts the hold. A12.10 what the reviewer and the code checker check. A12.11 the maintainer's
answers.

# Flight 2 (`retention-weeks`): Amendment 12 DRAFT, revision 2 (G7, G6 version 2, the E3 change s30h1 + h1 + g2, the secondaries)

**Status: DRAFT, NOT IN FORCE.** Revision 2 written 13 Nov 2026 by a worker agent for the main session, as text only.
It is an amendment to `reviews/2026-11-07-flight2-registration-DRAFT.md` (s1-s11, Amendments 1-11), meant to be
appended there once a fresh cross-family reviewer has read it (PROCESS 46, 48) and David has decided A12.9. Nothing
here was run by this revision. Nothing here lifts hold: half B stays sealed, and no RUN-OPEN, G1 conditions-met
line, S-H1 sign file or scoring follows from this text. The code is a proposed patch
(`reviews/2026-11-13-flight2-amendment-12-code-DIFF.md`, with revision 1's
`reviews/2026-11-10-flight2-amendment-12-code-DIFF.md`), **not applied to any pinned file**.

**For the reviewer under PROCESS 46.** Three parts change what a pass means. A12.2 changes what a PASS of E3's null
rule means (G6, and in flight s4.3b, which decides whether retention is read). A12.1 changes how G7 is satisfied.
**A12.3 changes the estimator whose retention T is the primary statistic**: every E3 fit flight 2 makes (real
outcomes, every arm and variant, the null worlds, the spread arrays) is made by a different calibration. A12.4 and
A12.5 change no rule of the primary.

**What changed since revision 1 (10 Nov).**
- Revision 1 said "E3 flies as registered" (A12.3) and expected G6 v2 to pass on half A. The screen under the
  registered E3 read NO GO on all three corpora: half A failed validity because E3's profiled slip asymptote d
  fell to its grid floor .90 and the folds clipped past C7's cap; bridge06 failed the plain-type clause by a hair
  (+.002512); assist17 failed slopes paired alone. David decided to fix E3 before flight 2 flies. Four trials
  followed; adopted **s30h1** (with **h1** and **g2**). A12.3 is rewritten for it;
  A12.2 (g), A12.4's "against which E3", A12.5, A12.6, A12.7, A12.8 and A12.9 follow from it.
- A12.1 and the version-2 rule's clauses (A12.2 (a)-(f)) are revision 1's text, with the E3 they are fitted with
  named and the cost lines re-measured. No clause, limit or count changed.
- The maintainer's answers stand as A12.11 and are applied throughout, with two gaps that the E3 change opens
  and that only David can close (A12.9 Q2, Q3).

**What this author read.** Revision 1 and its code diff in full; the decision log at -,
and the subjects of -; `out/audit/e3-trial4-2026-11-12.md` and the
scores in its JSON; the assist17 scores in `out/audit/e3-dfix3-trial-2026-11-11.json`; `e3_trial4.py`
(`freq_hook`, `install_variant`, `calcheck`), `e3_dfix2.py` (`fit_gap_copy`, `_d_at`, `install`), `e3_dfix._fit_gap_g2`;
`estimator.py`'s `calibrate`, `_profile_cd` and `fit_gap`; `preflight2.run_e3` and `CAL_KW`; `flight2.py`'s `PINNED`,
`FLOOR_FILES`, `G6_FILES`, `H0_FILES`, `job_e3`, `job_e3spread`; a working note not in this repository's FOR DAVID item 1.

**What this author did not read.** No outcome field of half B, nothing under `out/sealed/`, the working copy's
`flight2/` or `preflight2/sealed`; no untouched KDD file, nothing of ASSISTments 2012 or XES3G5M, nothing under
a private research file of the programme.

**Disclosure: what is known when writing the rules below.** Every G6 number on the three spent corpora under the
registered E3 and under every trial variant is known, including s30h1's. The version-2 rule (A12.2 (e)) was written on
10 Nov, before any variant; this revision changes none of its clauses. **But the E3 change was selected on those same
worlds:** trials 1-4 judged eight variants (d1, d2, g1, g2, h1, d3, d3+h1, s30h1; k30h1 not reached) against the G6 v2
worlds of half A and bridge06, and s30h1 is the first to pass every clause. So a G6 v2 PASS of the new E3 on half A or
bridge06 is not an out-of-sample test of it; the binding test is the in-flight rule on half B (s4.3b), which nobody
has fitted. No number of half B's outcome enters anything here.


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
- **No E3 variant removed either miss without harm**, and the E3 change this amendment flies (A12.3) leaves
  both in place: it addresses the slip asymptote's grid floor, not these two.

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

E3 (the bundle, `step+dose@all`, with the change of A12.3: `job_e3` with `preflight2.CAL_KW_A12`) is fitted on all 35 worlds, 5 folds each (175 fits). The judged
statistic and its arithmetic are s4.2's. Clauses:

1. **Validity. CHANGED in revision 2: no invalid judged world is allowed** (the review's blocking item 1, under
   Q4). A world with any C7-invalid fold fit is invalid. The rule fails on validity if any of the 30 judged
   worlds is invalid. The stress family's validity is reported only (clause 7).
   The real run's C7 (s4.1) is unchanged.
   - *Derivation:* across the spent G6 and fits of plain-type and slopes worlds (half A 123, bridge06 80,
     assist17 105), 1 of 308 fits was invalid: half A's twin s2005, fold 3, clipped .106 (§1). That is .0032 a
     fit, .016 a five-fold world, so .48 invalid worlds expected among 30. "None allowed" would then fail a sound E3
     about 38% of the time; "at most one" about 8.5%.
   - *Written knowing* that twin s2005 is one invalid world, and that a twin built as was reproduces it
     deterministically. With "none allowed", half A would fail version 2 on that fit alone.
   - **Revision 2: the allowance is removed.** Q4 kept it only if the cross-family reviewer judged it fair and not
     post hoc; the reviewer judged it post hoc (`reviews/2026-11-13-flight2-amendment-12-review.md`, item 3): it was
     derived from the fit it excused, and showed that fit failed systematically (d at the grid floor), not at
     random. The derivation above is kept as the record. **What this costs:** under the derivation's rate, "none
     allowed" fails a sound E3 about 38% of the time; under the E3 change, no judged world was invalid on any corpus
     (0 of 90 judged worlds, assist17's by identity with d3+h1; clipping .019-.062 on half A and bridge06), so that rate overstates the risk, but the true rate under the new E3 is not
     measured, and in flight one invalid judged world now reads `RETENTION NOT READ: FLOOR (E3)`.
2. **N-centring (as registered, on the judged worlds).** The pooled mean of the valid judged worlds' T, with its t-CI
   (t at k - 1 df; 2.045 for 30), lies inside ±.005, on all rows **and** on U.
3. **N-calibration. CHANGED (NEW count).** At most **4 of 30** judged CIs exclude 0, on each set. *Derivation:* the
   registered "at most 3 of 20" fails a calibrated instrument with probability .016 (binomial, .05 a world); "at most 4
   of 30" keeps it at .016 ("at most 3" would be .061). The SD ratio is reported,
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

**In flight (s4.3b, CHANGED).** The same seven clauses on half B's run cache. A FAIL, including any invalid judged world
(clause 1), still reads `RETENTION NOT READ: FLOOR (E3)` and the flight `FLIGHT 2: RETENTION NOT READ: FLOOR (E3)`, as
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
  at the current `G6_FILES`. **Revision 2 (review blocking item 2):** the named decision must postdate that record and
  name it (its file and its commit); a decision made before the record existed, Q2 among them, does not satisfy
  the line, because it was made about a different E3 and a record not yet written. The gate checks the decision's
  date against the record's first commit and refuses an earlier one (a new `--gate-selftest` refusal). The registered `G6 assist17 cut:` line (A1.8, a cost cut) is kept and is a different act:
  it skips the run, it does not accept a result.
- A1.8's "the 10 plain nulls at least" on assist17 is superseded: every family exists there.

**Cost (re-measured for the E3 change).** E3 null fits with s30h1 + h1 + g2 took a median of 307 s on half A and 507 s
on bridge06 in trial 4 (`out/audit/e3-trial4-2026-11-12.md`); assist17's 122 s is the registered E3's (trial 4 did not
refit there). `g6_score` refuses fits not run at the current code (G2 n3), and the patch changes pinned files, so all
175 fits per corpus are refitted at the new pins: about 15 core-hours on half A, 25 on bridge06 and 6 on assist17,
about 45 in all. None of trial 4's fits is reused as a record (they ran through an unpinned hook). In flight on half B,
175 E3 null fits at about 5.8 core-minutes (half A's 5.1 scaled by 957k / 851k rows) are about 17 core-hours, against
the registered 10. G5's full-path rehearsal on spent half A re-runs at the new pins.


### (f) What a pass now means (PROCESS 46)

A version-2 PASS on a corpus means, on that corpus's structure, with no forgetting planted:
- E3's retention T is centred within ±.005 and calibrated, pooled over 30 null worlds that include learning-slope
  heterogeneity and a real-strength item-frequency gradient;
- E3's systematic offset is within ±.0025 where difficulty and learning are as the plain worlds plant them;
- planted slope heterogeneity adds no more than ±.0025 to E3's offset, against the same draws with one shared slope;
- an item-frequency gradient of half A's real strength adds no more than ±.0025, against the same draws without it.

It no longer means:
- **that E3 is centred under the registered item-frequency gradient** (4.5 times real half A's). E3 is known not to be:
  under the registered E3 it clipped over the cap on every such half-A fit and read +.0074 on bridge06; under the
  E3 change it has not been fitted (A12.2 (g)). That family is disclosed, not
  judged. A positive offset of this kind pushes E3's T up toward 0, the false-PASS side, so the disclosure is printed
  beside any PASS (A12.3);
- **that the total offset on a slopes world is within ±.0025.** The plain-type and paired limits add, so a slopes
  world's total offset can reach about ±.005, which N-centring still bounds in the pool. A negative offset of this kind
  pushes E3's T toward `MISSES FORGETTING OVER RETURNS`, the false-FAIL side;
- (revision 1 allowed one invalid judged world; revision 2 does not, so every invalid judged world still stops the
  reading, as under the registered rule.)

What is unchanged: the judged statistic, its four-step rule, the retention strings, Best-LR's floor of record (G9), C7
for the real run, and the rule that a failure of E3's null rule leaves retention unread.

### (g) What version 2 read on the screens (spent data only; not records of the gate)

Revision 1 wrote expectations here from the registered E3's fits. They were replaced by screens. Under the registered
E3 the screen read NO GO: half A `FAIL: validity, item frequency (real strength) paired` (d at the grid floor
.90 in 19 of 25 real-strength folds), bridge06 `FAIL: plain-type family` (+.002512), assist17 `FAIL: slopes paired`
(-.0032 [-.0061, -.0003]). With the E3 change (s30h1 + h1 + g2), through the unpinned hook in `e3_trial4.py`:

| corpus | verdict (screen) | validity | plain-type (20) | slopes paired (5) | item frequency, real strength, paired (5) | N-centring, all rows | N-calibration |
|---|---|---|---|---|---|---|---|
| half A | `E3 NULL RULE V2: PASS` | 0 of 30 invalid; clip .024-.062 | -.0013 [-.0025, -.0001] | -.0013 [-.0034, +.0008] | **+.0023 [+.0013, +.0033]** | -.0009 [-.0022, +.0004] | 2 of 30 (U 4) |
| bridge06 | `E3 NULL RULE V2: PASS` | 0 of 30 invalid; clip .019-.033 | +.0015 [+.0007, +.0023] | **-.0020 [-.0030, -.0010]** | +.0016 [+.0011, +.0020] | +.0009 [+.0002, +.0016] | 0 of 30 (U 2) |
| assist17 | `E3 NULL RULE V2: FAIL: slopes paired` | 0 of 30 invalid | +.0010 [-.0001, +.0021] | **-.0033 [-.0062, -.0003]** | +.0000 [-.0011, +.0011] | (not restated) | (not restated) |

Sources: `out/audit/e3-trial4-2026-11-12.json` (`scores`, half A and bridge06, s30h1); assist17 from
`out/audit/e3-dfix3-trial-2026-11-11.json` (`scores.assist17`, d3+h1), which equals s30h1 there by identity: on all
150 assist17 folds the frequent-item d equals the registered d (.99), so s30h1's rule changes nothing and the fit is
h1 + g2's (trial 4 "G6 v2 on the corpora"). Bold: the closest margin on each corpus. 95% t-intervals, t at 19 or 4 df.

- **The closest margins.** Half A's real-strength pair is +.00229 against the .0025 edge (per pair +.0026, +.0020,
  +.0016, +.0035, +.0017; two of five pairs are outside the edge on their own). Bridge06's slopes pair is -.0020, inside
  by .0005. The rule judges the point, as registered; the intervals of both reach past the edge.
- **The stress family (registered-strength item frequency) was not fitted under the E3 change on any corpus** (trial 4
  fitted the 30 judged worlds only). Its disclosure line under s30h1 is therefore unknown until the G6 records at the
  new pins; under the registered E3 it clipped over the cap on all 25 half-A fits and read +.0074 on bridge06.
- **Assist17 fails slopes paired alone**, which is the condition Q2 set for accepting it, but was decided
  about the registered E3 (A12.9 Q2).
- **Half B.** Nothing is fitted there. Half B is the other random half of half A's tutor; half A now passes with no
  invalid world and its closest clause at .0002 from the edge, so a FAIL in flight (`RETENTION NOT READ: FLOOR (E3)`)
  remains a real possibility, most likely on the real-strength item-frequency pair.


## A12.3 The E3 change: s30h1 + h1 + g2. CHANGED: s2 (the bundle), every E3 fit

Revision 1's A12.3 ("E3 flies as registered") is withdrawn. David decided to fix E3's slip asymptote before flight 2
flies, because half B is half A's twin corpus and the registered E3 hit the grid floor there.

### (a) What changes, exactly

The bundle (s2) stays `step+dose@all` with item pool `("eb", 1.0)` and `CAL_KW` (accept-). Three things are added
to its calibration, each as an option of the pinned `estimator.calibrate`, default off, and turned on for flight 2
only, by `preflight2.CAL_KW_A12 = {**CAL_KW, d_freq_n=30, gap_dose_free=True, gap_refit_ftol=1e-10}`:

1. **s30 (the slip asymptote by item frequency).** In each of the two calibration rounds, after the registered
   profile chooses (c, d) per format group (MC, CR) on the grid `GRID_D = (.90, .93, .95, .97, .99, 1.0)`, a second
   profile chooses d at the same c on the group's rows whose item has 30 or more stage 1-2 calibration rows
   (d_freq; if fewer than 200 such rows, d_freq is the registered d). **Items with 30 or more rows take d_freq; rarer
   items keep the registered d.** The grid, c, the 30 (estimator.calibrate's own pooling line, not tuned on a G6
   outcome) and the rest of calibration are unchanged.
2. **h1 (the gap term's dose unbounded).** The gap term's nine dose increments, bounded at 0 in the registered
   fit, are left unbounded. The step was already free. So the fitted gap offset need not grow with gap length: it may
   fall at longer gaps.
3. **g2 (the gap pass's ABNORMAL refit).** When a gap pass's L-BFGS-B stops with success False and "ABNORMAL",
   the same penalised fit is re-run from that pass's own start at ftol 1e-10 (registered 1e-14; objective, gradient,
   bounds, gtol and maxiter unchanged), and that run's success is C7's `converged`. found the flagged point
   already a KKT point; elsewhere g2 is byte-identical.

Nothing else in the E3 path changes: `gstate.py`, `fstep.py`, `calibrate.py`, `engine.py`, `tstate.py`,
`irt_guess.py` and the filter are untouched, and `CAL_KW` itself is unchanged, so every other caller of
`preflight2.run_e3` (re-flight, benchmark, recovery scripts) is byte-identical unless it passes `CAL_KW_A12`.

### (b) Where the change was judged, and what it read

| clause | where | read | source |
|---|---|---|---|
| G6 v2, half A | 30 judged worlds, 150 fits | PASS, 0 invalid (registered E3: 6 invalid, FAIL) | A12.2 (g) |
| G6 v2, bridge06 | 30 judged worlds, 150 fits | PASS, 0 invalid (registered E3: FAIL plain-type +.0025) | A12.2 (g) |
| G6 v2, assist17 | identity with d3+h1 (frequent d = registered d on every fold) | FAIL slopes paired alone, -.0033 | A12.2 (g) |
| recovery H5 SPARSE_ITEMS | 4 seeds x 2 OBS, 8 high-count cells | pass: \|bias\| change -.013 to +.011 against flown (d3+h1: +.022 to +.084) | trial 4 |
| recovery H5 GAP_DROP, SLOPE_HET | | pass, within .0003 of flown | trial 4 |
| recovery H4 (Part L's world) | | pass: worst 80% coverage fall -.016; false mastery up at most +.013 | trial 4 |
| step 0 | SPARSE_ITEMS | trial 3's harm is d3's (8 of 8 cells); h1 alone inert there | trial 4 |

Priors were committed before each variant's fits (trial 4: `out/ledger/prior-e3-trial4.json`; addendum 1,
reordered only, before any corpus result was read). Trial 4's prior put ADOPT s30h1 at .04 and half A's
PASS at .15.

### (c) Disclosures, each with the direction it pushes flight 2's readings

1. **Selected on the gate's own worlds.** Eight variants across four trials were judged on the same G6 v2 worlds of
   half A and bridge06 (A12.0). s30h1 is the first to pass. The G6 records at the new pins refit those worlds; they
   confirm the patch reproduces the trial and that nothing else moved, not that the change generalises. The in-flight
   rule on half B is the out-of-sample check, and its failure reads `RETENTION NOT READ: FLOOR (E3)` as registered.
   Direction: unknown; the risk is a G6 PASS read as stronger evidence than it is.
2. **The closest margins** (A12.2 (g)): half A's real-strength item-frequency pair +.0023 against .0025 (the
   false-PASS side: a positive offset pushes E3's T toward 0, toward a pass); bridge06's slopes pair -.0020 (the
   false-FAIL side). Keeping the registered d on rare items moved half A's real-strength pair from d3+h1's -.0004 to
   +.0023.
3. **SPARSE_ITEMS is denser than half A**: .12-.21 of rows on items under 30 rows in the simulator's sparse-item world,
   against half A's .59. H5's pass says s30h1 does not bias claims where rare items carry about a
   seventh of the rows; it does not test a half-A-like tail, where most rows sit on items that keep the registered d.
   Direction on knowledge-state claims: unknown on a half-A-like tail.
4. **k30h1 was not judged on the corpora.** The shrunk rule d_i = d_reg + (d_freq - d_reg) n_i / (n_i + 30) passed H4
   and H5 but its corpus fits were not reached (trial 4 addendum 1 ran s30h1 first and the run ended at its stop). It
   could have outranked s30h1 only through the registered tie-break (equal validity on half A, then a smaller
   |plain-type| on bridge06 than +.0015), which was not judged. Flying s30h1 is flying the first variant that passed,
   not the best judged one.
5. **Assist17's FAIL is the accepted case only if David says so for this E3** (A12.9 Q2). The slopes-paired miss is
   unchanged by s30h1 (-.0033 against the registered -.0032); h1 and g2 do not touch it. Direction: a negative offset,
   toward a false `MISSES FORGETTING OVER RETURNS`, larger on structures where gap rows lag furthest (assist17 .76,
   half B .41).
6. **h1 changes what the gap term can say.** With the dose unbounded the offset may fall with gap length. On the
   long-gap worlds h1 changed nothing (trial 4 L4), and the long-gap under-read is a testbed limit, not an E3
   fault, with one part open: on realism fix 1's world, net of the off world's own forgetting reading, E3's
   implied drop (.15 at 1 d, .39 at 8+ d) sits below the answers' paired drop (.24, .51) by about .09 and .12, two pairs
   and no interval, so whether E3 splits forgetting from a session-start drop correctly is not shown. traced bridge06's plain-type +.0025 to the bounded dose pulling null fits toward
   forgetting; with h1 + g2 + s30 it reads +.0015. Direction: removes a push toward forgetting in null fits.
7. **s30 moves the slip asymptote of frequently seen items up** (to .99 on half A and bridge06; row-mean d .952-.978
   on half A, .981-.990 on bridge06, against the registered .93-.97). Fewer predictions are capped low, so clipping
   falls (.019-.062 on half A and bridge06, against over .10 on half A's invalid folds). Rarely seen items keep the low asymptote, so the sparse-item placement miss
   below stays as it was.
8. **The stress family was never fitted under s30h1** (A12.2 (g)). Its disclosure line in flight is new information.

### (d) The known misses, revised

| miss | status with the E3 change | bears on | direction |
|---|---|---|---|
| **slip asymptote at the grid floor** | **addressed for frequently seen items** (s30): 0 invalid judged worlds on half A and bridge06 (6 and 0 before); rare items keep the registered d | C7 validity of the real run and of E3's null fits | a floor hit invalidates fits: `RETENTION NOT READ` |
| **sparse-item placement** | unchanged: items under 30 rows are still placed by the empirical-Bayes pool, at the registered d; real-strength pair +.0023 (half A), +.0016 (bridge06) | E3's null rule (judged at real strength, disclosed at stress); E3's T | positive offset in T: toward a false PASS |
| **combination slopes** | unchanged: slopes paired -.0013 half A, -.0020 bridge06, -.0033 assist17 | E3's null rule (judged paired); E3's T | negative offset in T: toward a false `MISSES FORGETTING OVER RETURNS` |
| **over-confidence** | unchanged or slightly worse: H4's worst 80% coverage fall -.016, false mastery up at most +.013 | the false-mastery secondary (s4.7) and any knowledge-state claim; not T | intervals too narrow; mastery claimed too often |

The two simulator results revision 1 disclosed (the gap term absorbing day-scale forgetting with no drop in the
world; under half of a sourced session-start drop taken back) are superseded as evidence by 
and: the long-gap worlds' gap mix is inverted against all three corpora, so they are read as testbed limits.
They stay in RESULT.md as such, report only, with the open part named in A12.3 (c) 6 (whether E3 separates forgetting
from a session-start drop is not shown).

### (e) Where they are disclosed. CHANGED: `pass_wording`, RESULT.md and the false-mastery line (report only)

- Beside a PASS, after A1.3's wording: "E3 flies with a registered change (Amendment 12: items seen 30 or more times
  take a slip asymptote profiled on such items; the gap term's dose is unbounded; an ABNORMAL gap pass is refitted),
  chosen on the spent G6 worlds that also judge it (on spent half A its closest clause, the real-strength
  item-frequency pair, passed at +.0023 against a limit of .0025), and with three known misses flown as flagged gaps:
  it mis-places items with little calibration data when difficulty depends on frequency (on half B's structure: the
  real-strength paired offset <H_r> [<CI>] against the limit of .0025, and the stress family <the disclosure line>); it
  under-fits item-by-learner learning slopes (paired offset on half B's structure <H_s> [<CI>]); and on the simulator
  its knowledge-state intervals are over-confident (80% coverage <lo>-<hi>, false mastery <lo>-<hi>, from <the
  recovery record>). The first pushes T toward a pass, the second toward a fail." **The recovery numbers are filled
  from E3's recovery records at the new pins (A12.3 (f)); until those exist, the sentence prints .54-.73 and
  .13-.30 with "(registered E3, before Amendment 12)" after them** (review major item 4). <H_r> and <H_s> print with
  their t-CIs whether or not the clause passed (review major item 3).
- Beside any other retention string, the same sentence in RESULT.md.
- Beside the false-mastery readout (s4.7), in RESULT.md, as revision 1.
- **Subsystem status.** Flagged gaps of the state-estimator subsystem under `state-estimator-overconfidence` and
  `e3-simulator-alignment`; the `fly_flagged` entries in `flight.yaml` are the main session's to write.

### (f) What the change voids, and what is redone at the new pins (each after a fresh prior)

- **Void:** every G6 record (all three corpora), G5, the code self-tests, the gate self-test and the G2 code check of
  record; the flown-E3 recovery records as evidence about the E3 that flies (numbers describe the registered
  E3).
- **Redone:** G6 v2 on half A, bridge06 and assist17 (175 fits each, A12.2 (e) cost); G5; E3 recovery with
  `CAL_KW_A12` passed by the recovery runner (step 2): H1-H3 on W0-W2 including the Part M worlds (  coverage and false-mastery numbers, which A12.3 (e) prints), and H4 and H5, which must equal trial 4's s30h1 cells
  to float noise;
  the benchmark's E3 entries with `CAL_KW_A12` (step 3), before the roster amendment writes any prediction.
- **Still required before RUN-OPEN, not done by this review:** Q5's cross-family review of the whole flight 2
  registration (s1-s11 and Amendments 1-12) and of its code, serving G1 and G2; this review read Amendment 12 with the
  trial report and the cited decisions only.
- **Stand:** G3 and G4 (H0 files unchanged), G7 with its line (A12.1), G8 (no spread-runner file changes), G9 (no `FLOOR_FILES` file changes).
- **If E3 changes again before RUN-OPEN** (k30h1, or any candidate), that needs its own amendment, voids
  the same records and needs a fresh review.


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
- **Against which E3. CHANGED.** DESIGN §4.3 and §11 write the secondaries' predictions against "the E3 the amendment
  registers". That is now the E3 with `CAL_KW_A12` (A12.3), so the benchmark's E3 entries are refitted with it
  (step 3) before the roster amendment writes any prediction, and every rival - E3 contrast in the roster
  amendment names that E3. Revision 1's proposed edit to DESIGN §11 (no E3 fix) is withdrawn; DESIGN §11's sentence
  naming Amendment 12 as the one that adopts the E3 fix is now correct.
- **(benchmark fit weights and per-row predictions not kept) is about the benchmark's spent-data fits.** Item 2
  above needs a per-row prediction file on half B for each secondary, hashed into the manifest; the roster amendment
  must keep those files (sealed) or the integrity check in item 3 cannot run. Flagged for the roster amendment.

**Half B opens once. Order W, decided (Q1).** Flight 2 waits for the state-estimator benchmark (Option A); the
rivals that pass are trained on half B after RUN-OPEN and scored in the same single opening, through
`READ-OPEN SECONDARIES`, after the primary's result file exists. Revision 1's table of orders W and P is kept in the
10 Nov draft as the record of the choice. Order P's text (`SECONDARY COMPARATORS: NONE REGISTERED (primary scored
first)`) is not registered. Half B on rented machines at flight time follows (A12.11 item 7).

- **No third order.** Opening half B for the primary and training the rivals on it afterwards is excluded by item 5:
  their predictions would be made after the primary's reading, by agents who had seen it.
- Best-LR, IRT and Best-LR with per-KC time windows stay flight 2's own comparators; their benchmark numbers only
  inform the roster amendment (DESIGN §11).

## A12.5 The review-depth audit's proposals (reviews/2026-11-10-flight2-review-depth.md)

1. **Floor first, then amend. ADOPTED, and carried out.** The floor-first screen ran under the registered E3 and read
   NO GO; the E3 trials then served as the screen for each candidate change, each with its prior committed
   before its fits, on spent data, through unpinned scripts importing pinned code read-only (). The go rule revision 1 stated (apply the pinned diff only if half A and bridge06 read version-2 PASS on the
   screen) holds for s30h1 + h1 + g2. The screen is not a gate and is never read as one; the G6 records at the new
   pins are the records of the gate.
2. **Batch minor fixes. ADOPTED**, as revision 1: one code check covers the E3 patch, the G6 version-2 code, the G7
   line, the disclosures and the RESULT.md fix; minors fold into the next pinned change, each with a self-test; a
   blocking or major finding is re-checked by the same checker.
3. **Keep the expensive checks where they paid. ADOPTED**, as revision 1. Added: the patch's bit-for-bit check
   against trial 4's hook (A12.8).
4. **Log each review's findings and cost. ADOPTED** for A12's stages. Revision 2: one worker agent, about 1.5 hours;
   the equivalence test about 1 local core-hour on the simulator; LLM spend in the review and code-check files.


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
| | PROCESS 48: a second judgement from a different model family | **yes, for the gates:** A12's review is cross-family. The registration review of record, the two amendment reviews and the code check of record were same-family and predate the rule; Q5 decided that one cross-family review covers the whole registration and code, serving G1 and G2; it is still to run (A12.3 (f)) |
| | XES3G5M reserved | no |

**Decisions since revision 1 (-).**

| decision | what it says | changes what flight 2 reads? |
|---|---|---|
| | revision 1 drafted; the G6 v2 screen under the registered E3: NO GO on all three corpora (d at its grid floor on half A) | yes: A12.2 (g), A12.3 |
| | David's answers to revision 1's questions | yes: A12.11, applied throughout; two gaps the E3 change opens are A12.9 Q2, Q3 |
| | half B on temporary rented machines at flight time, after sign-off, four conditions | no for the primary; the roster amendment states the rented jobs (A12.11 item 7) |
| | fix E3's slip asymptote before flight 2 flies; the path (trial, amendment, cross-family review and code check, recovery and G5/G6 at the new pins, benchmark E3 entries) | yes: A12.3, A12.8 |
| | E3 trials 1-4: g2 adopted; h1 alone fails; d3+h1 fails H5; s30h1 + h1 + g2 adopted | yes: A12.3 |
| | session-start drop resized and built; the default simulator's logs miss real session and gap structure (8, then 11 of 20 fingerprints) | report only: the simulator's long-gap results are testbed limits (A12.3 (d)) |
| | decision authentication stays procedural | the gate lines naming a `human:david` decision (A12.1, A12.2) check the log's `decided_by` field; that is a procedural safeguard, not authentication |
| | model the fuzziness as uncertainty ranges; hard gates only where the knowledge is hard | no change proposed; the reviewer may judge whether G6's point-judged paired clauses fit it |
| | benchmark: DKT eligible so far; AKT, simpleKT, IEKT gates PASS; HawkesKT joins; DKT2 out | no: rivals reach flight 2 only through the roster amendment (A12.4) |
| | benchmark fit weights and per-row predictions not kept | flagged for the roster amendment (A12.4) |
| ------------| benchmark build and runs, machine management, simulator targets and realism, other studies, research aims | no |


## A12.7 The strings

- **Unchanged:** every flight, retention, harness, integrity and suffix string of s6 and Amendments 1-11, including
  `RETENTION NOT READ: FLOOR (E3)` and `FLIGHT 2: RETENTION NOT READ: FLOOR (E3)`.
- **G6 records, CHANGED:** `E3 NULL RULE V2: PASS` or `E3 NULL RULE V2: FAIL: <clauses>` (A12.2 (e)). Records written
  under the registered rule keep their strings; `g6_ok` no longer accepts `E3 NULL RULE: PASS`.
- **NEW, report only:** the stress-family disclosure line (A12.2 (e) 7); the E3-change and three-misses sentence
  (A12.3 (e)).
- **Withdrawn:** revision 1's `SECONDARY COMPARATORS: NONE REGISTERED (primary scored first)` (order P was not chosen).
- **NEW registration lines read by the gates:** `G7 assist17 accepted: `; `G6 <corpus> accepted: <Rnnnn>` (only
  if David accepts a version-2 FAIL; A12.9 Q2). Neither is written by this amendment.

## A12.8 Code (proposed, NOT applied)

Two parts, one code check (A12.5 item 2):

1. **The E3 change** (`reviews/2026-11-13-flight2-amendment-12-code-DIFF.md`, with the patch file): `estimator.py`
   gains `calibrate(..., d_freq_n=None, gap_dose_free=False, gap_refit_ftol=None)`, `_d_by_freq`, `_profile_d_at`,
   `D_FREQ_MIN_ROWS` and `fit_gap(..., dose_free=False, refit_ftol=None)`, and writes `meta["e3_a12"]` only when an
   option is on; `preflight2.py` gains `E3_A12`, `CAL_KW_A12` and `run_e3(..., cal_kw=None)` and records
   `fitted["e3_a12"]`; `flight2.py`'s `job_e3` and `job_e3spread` pass `CAL_KW_A12`. Checked before review:
   with every option off the patched `calibrate` equals the pinned one bit for bit, and with s30 + h1 + g2 it equals
   trial 4's `install_variant("s30h1")` bit for bit, on a simulator world (the code-DIFF file, section 3): **PASS** on SPARSE_ITEMS seed 0, where s30 moves the CR asymptote .97 -> .99; g2's refit branch was
   not shown to run there.
2. **G6 version 2, G7 and the disclosures:** revision 1's diff (`reviews/2026-11-10-flight2-amendment-12-code-DIFF.md`),
   unchanged except: the `e3null` jobs and G5 fit with `CAL_KW_A12` through `job_e3`; the disclosure sentence is
   A12.3 (e)'s, with <H_r> and the recovery record; order P's string is dropped; **validity fails on any invalid judged
   world** (no allowance; pairs and clauses then need no exclusion logic); `g6_ok` checks that a `G6 <corpus>
   accepted:` decision postdates the record's first commit.
- **Not touched:** every `FLOOR_FILES` and `H0_FILES` file; in the E3 path, everything but `estimator.py` and
  `preflight2.py`; the spread runner, rivals, decomposition and Best-LR-with-windows files.
- **Pins:** 35 files (34 + `flight2_e3worlds.py`); `estimator.py`, `preflight2.py`, `flight2.py` and
  `score_flight2.py` change.
- **Records to redo and records that stand:** A12.3 (f).

## A12.9 What David decides when he lifts the hold

These replace revision 1's questions, which answered (A12.11).

1. **Fly the E3 change.** Whether flight 2 flies s30h1 + h1 + g2 as registered here (flying it is David's),
   given A12.3 (c): chosen on the gate's own worlds, closest margin .0002, a sparse-item test denser than half A, and
   k30h1 unjudged. The alternatives are to judge k30h1 on the corpora first (about 34 core-hours on half A and bridge06, to judge trial 4's tie-break),
   or to wait for further E3 work, each of which voids the same records again.
2. **assist17.** Q2 accepted assist17's version-2 FAIL (slopes paired alone) for the registered E3. With the E3
   change it still fails slopes paired alone (-.0033). Under A12.2 (e)'s gate (revision 2), does not satisfy a
   `G6 assist17 accepted:` line: only a new decision of David's, made after the record at the new pins is committed and
   naming it, does. Whether to make it, on structure argument or not, is David's. Without it, G6 does not hold
   and flight 2 does not open.
3. **The validity allowance is removed** (Q4 applied: the reviewer judged it post hoc). Nothing to decide unless
   David wants to overrule the review; note the cost in A12.2 (e) 1: any invalid judged world on half B now leaves
   retention unread.
4. **Lift the hold**, after the review, Q5's whole-registration cross-family review, the code check of the applied patch, the G6 and G5 records at the new pins,
   E3's recovery at the new pins, and the benchmark's roster amendment (order W).

## A12.10 What the reviewers must check

**The fresh cross-family reviewer (PROCESS 46, 48).** Prior first; the evidence this author read (A12.0); no ledger
outcome beyond what this text cites. Revision 1's checks 1-10 stand (A12.1, A12.2 (b)-(f), A12.4-A12.6, and that
nothing reads half B), with check 5 now: that A12.2 (g) reports the screens as screens and that no clause, limit or
count of version 2 moved after them. Added:
11. A12.3 (a): that the three options are described as the patch implements them, and as trial 4 judged them.
12. A12.3 (b): that each number is the cited record's, rounded once, and that the selection history is complete
    (every variant judged on these worlds is listed).
13. A12.3 (c): whether the disclosures are sufficient and honest, above all the selection on the gate's own worlds, the
    .0002 margin and the unjudged k30h1; whether the rule should say more (for example, judge an interval rather than
    a point) before an E3 chosen this way flies. Any such change is a change to what a pass means and is David's.
14. A12.3 (d)-(e): that every miss is disclosed with its direction, and that nothing implies E3 was fixed beyond the
    slip asymptote of frequently seen items.
15. A12.3 (f): that the void and stand lists are complete; that the benchmark's E3 entries are refitted before any
    roster prediction.
16. A12.9: that David's decisions are laid out without a recommendation.

**The code checker (cross-family for PROCESS 48), on the patch, and again on the applied code.** Revision 1's checks
1-9 stand, with check 7 now "no file in `FLOOR_FILES` or `H0_FILES`, and nothing in the E3 path but `estimator.py` and
`preflight2.py`, changed". Added:
10. Off is the registered E3: with `d_freq_n=None, gap_dose_free=False, gap_refit_ftol=None`, `calibrate` and
    `fit_gap` compute exactly what the pinned functions compute, and `meta` gains no key.
11. On is trial 4's s30h1: `_d_by_freq` equals `e3_trial4.freq_hook("s30")` (n_i over stage 1-2 single-component
    rows; per format group; the 200-row fallback; only items with n_i >= 30 move); `fit_gap(dose_free=True,
    refit_ftol=1e-10)` equals `e3_dfix2.fit_gap_copy(free=True)` with g2 on, including `converged` and the bounds of
    the refit.
12. Every E3 fit flight 2 makes passes `CAL_KW_A12` (real outcomes, every variant and arm, the null worlds, G5, the
    spread arrays), and nothing else's E3 changes.
13. C7's `gap_converged` reads g2's refit, as the trial did.

## A12.11 The maintainer's answers (10 Nov 2026; 10 Nov; 13 Nov)



1. **Order W.** Flight 2 waits for the state-estimator benchmark (Option A); the rival secondaries are scored in the same
   single opening of half B. The primary verdict is unchanged. No E3 change is made in the meantime (it would void G6
   and G5): superseded by for the slip asymptote.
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

8. **Fix E3 before it flies.** E3's slip asymptote is fixed as a registered change before flight 2 flies: an
   unpinned trial first; if a variant passes, Amendment 12 is revised to fly it, with a cross-family review of the
   whole registration and a cross-family code check; then E3's recovery and G5/G6 at the new pins; the benchmark's E3
   entries use the E3 that flies.
9. **The change Amendment 12 may carry (a main-session decision on trial 4's report, not David's).**
   s30h1 + h1 + g2, subject to this revision and a fresh independent review; flying it and lifting the hold stay
   David's.

## A12.12 The review and the code check of revision 2, and what changed in answer (13 Nov 2026)

- **Code check** (`reviews/2026-11-13-flight2-amendment-12-code-check.md`, openai/gpt-6-sol): `VERDICT: CHECKED`, no
  blocking or major finding. Minor: `_d_by_freq`'s call records name their fields differently from trial 4's
  (`d_registered`/`d_freq` for `old`/`new`; no `rows_at_freq_d`); the fit is unaffected. Folded into the next pinned
  change with a self-test, as A12.5 item 2 sets; no re-check stage.
- **Review** (`reviews/2026-11-13-flight2-amendment-12-review.md`, google/gemini-4-argon): `APPROVED WITH CONDITIONS`,
  two blocking, two major, three minor. Answered in this text:
  1. BLOCKING, the one-invalid-world allowance is post hoc: **removed** (A12.2 (e) 1, A12.2 (f), the in-flight
     sentence, A12.8, A12.9 Q3), as Q4 set in advance.
  2. BLOCKING, cannot accept assist17's FAIL under a changed E3: **the gate now requires a decision that
     postdates and names the record at the new pins** (A12.2 (e), A12.8, A12.9 Q2).
  3. MAJOR, the PASS wording omitted the real-strength margin: **<H_r> [CI] and half A's +.0023 against .0025 added**
     (A12.3 (e)).
  4. MAJOR, recovery H1-H3 missing from the redo list: **added**; until redone, numbers print labelled as the
     registered E3's (A12.3 (e), (f)).
  5. MINOR, bridge06's N-centring upper bound: the JSON reads +.0016452, so +.0016 is the once-rounded value; the trial
     4 report's +.0017 is the one to correct (not this text's).
  6. MINOR, the long-gap net-drop separation is open: **stated** (A12.3 (c) 6, (d)).
  7. MINOR, Q5's whole-registration review: **listed as still required** (A12.3 (f), A12.6, A12.9 Q4).
- The reviewer's advisory, recorded and not adopted as a rule: judging the paired clauses on their intervals would fail
  a zero-bias E3 at five pairs, so the point rule stays; the reviewer put the chance of `RETENTION NOT READ: FLOOR (E3)`
  on half B at about 40% or more (the reviewer's estimate, not measured).

## A12.13 The E3 change applied (14 Nov 2026)

David adopted revision 2 for flight 2 on 13 Nov. The E3 change (A12.8 part 1) is **applied**; the G6 version-2
code (A12.8 part 2, `reviews/2026-11-10-flight2-amendment-12-code-DIFF.md`) is **not yet applied** (see the last item).

- **Applied:** `working copy amend12/amendment12-e3-change.patch` (`git apply`, clean, against the A11 pins), plus
  `estimator.selftest_g2`, the forced-ABNORMAL test of g2's refit branch that A12.8 left open. Pinned hashes now
  (sha256; the A11 pins in brackets):
  - `model/estimator.py` c483ff061a3f8d21c6f5fd1d714c8cbac06e21fb658f8ba8b25fc84e31f8826f (...)
  - `model/preflight2.py` ae70b90aaac4b296f49f706c3b0cd0d29a10cd27d0d929ecf2867cf71843d79c (...)
  - `model/flight2.py` 53fe5440b93e70d55943eaab26d042bf6c95833febc0dec4712b2272b48db941 (...)
  Every other file in `flight2.PINNED` is unchanged. The G2 code check of record
  (`reviews/2026-11-07-flight2-code-check.md`) no longer matches these three files and is void as A12.3 (f) says; note
  that it already pinned `estimator.py` at an earlier commit..., not at the A11 text..., so G2 was stale for that
  file before this change.
- **Equivalence (working copy `amend12/eqtest_applied.py`, simulator world SPARSE_ITEMS seed 0 OBS 0, no corpus):** the
  applied `calibrate` with every option off equals the A11 pinned `calibrate` bit for bit (a, b, c, d, beta, gap) with
  no `e3_a12` key; with s30 + h1 + g2 it equals trial 4's `install_variant("s30h1")` on the pinned module bit for bit
  (CR d .97 -> .99 in both rounds, MC .99). **PASS.** The edits after that run are confined to `selftest_g2`, which
  no fit calls (the text before it is identical, checked).
- **g2 self-test** (`out/audit/flight2-a12-selftest-g2-2026-11-14.json`): the first L-BFGS-B pass is forced to report
  success False, 'ABNORMAL', with its x shifted by .5; with refit_ftol 1e-10 fit_gap makes exactly one refit, from
  theta0, with the same bounds, gtol and maxiter at ftol 1e-10, returns that run's x (bit-equal to a direct ftol 1e-10
  run, and not the first pass's) and reports its success as `converged`; with refit_ftol None the forced failure
  passes through unchanged; a first pass that succeeds is not refitted; h1's bounds are free, the registered ones
  (0, None). Bounded and free, 16 checks: **PASS.** Four mutants (return the first x; refit at 1e-14; converged from
  the first pass; refit from the first x) each **FAIL** it.
- **Disclosure, NEW (from the applied-state code check's blocking item):** E3's arms E0, E1 and E2 are computed in
  `run_e3` from the same calibrated model as E3, so in flight 2 they take the amended calibration, as the bundle's
  parts. They are report only: they enter the per-set model table and E2 the retention table, and no clause or string
  reads them (next answers N1-N3 read E3, Best-LR and IRT; retention reads E3 and Best-LR; false mastery reads
  `E3_mast`). Their entries are not comparable with flight 1's or the re-flight's, which used the registered
  calibration.
- **Code check of the applied state** (cross-family, openai/gpt-6-sol): `reviews/2026-11-14-flight2-amendment-12-applied-code-check.md`
  and its re-check `-applied-code-recheck.md` (verdicts in A12.14 when final).
- **Not applied: the G6 version-2 code** (A12.8 part 2: `flight2_e3worlds.py`, the v2 rule in `score_flight2.py`, the
  `g6_ok` and `g7_ok` lines and their gate self-tests). It is a sketch with elided arithmetic and self-tests, never
  code-checked, and outside the patch named. Until it is written, applied and checked (one check with this
  applied state, as A12.8 says), `flight2.py --g6` still fits the registered 20 worlds and scores `E3 NULL RULE`
  version 1, so no G6 version-2 record, and no G5 at the final pins, can be built.

## A12.14 The applied-state code check (14 Nov 2026)

`VERDICT: NOT CHECKED` at the first pass (one blocking item, E0-E2 take the amended calibration, answered by the A12.13
disclosure after reading every consumer; one major, the g2 self-test could pass a mutant returning the first x, fixed
with the shifted first x and four mutants); re-check 1 asked for the consumer exhibits and the disclosure text;
re-check 2: **`VERDICT: CHECKED`** (`reviews/2026-11-14-flight2-amendment-12-applied-code-recheck2.md`). One minor
accepted: "off computes the same operations" means the same numerical path and fitted values, not that no statement
was added. This check covers part 1 only; part 2 (G6 version 2) needs its own check with this applied state.

## A12.15 The G6 version-2 code applied (A12.8 part 2; 14 Nov 2026)

Written from `reviews/2026-11-10-flight2-amendment-12-code-DIFF.md` with revision 2's edits, by the part-2 worker (prior
`out/ledger/prior-flight2-a12-part2.json`, committed before any code). What it is:

- **`flight2_e3worlds.py` (new, pinned, in `G6_FILES`):** the 15 E3-only worlds of A12.2 (d) (`planted`, resolved by
  (family, name) only), their sha256 (y as int32, p_true as float64), `clauses_v2` (A12.2 (e) clauses 2-7; every value
  unrounded; t at k - 1 df), `stress_line`, `verdict_v2` and the version-2 grammar. **No invalid-world allowance:**
  validity fails on any invalid judged world (`MAX_INVALID` is gone).
- **`score_flight2.py`:** `e3_null_rule` version 2 on the 35 worlds; `e3_world_integrity` re-plants ALL 35 worlds and
  compares each with all five e3null job records' `world_sha256` before any sealed file opens (an integrity failure,
  `FLIGHT 2 NOT READ: INTEGRITY: ...`); `e3_worlds` re-checks the registered 20 as read and the 15 as re-planted; the
  bias correction subtracts the valid judged pool (the registered 20-world pool printed beside it); per-bin keeps the
  registered 20 and marks invalid fits; `known_misses` prints A12.3 (e)'s sentence with H_r and H_s and their t-CIs,
  the stress line, half A's +.0023 margin and the recovery numbers, which `recovery_ranges` RECOMPUTES from the
  committed per-job recovery records at the current estimator.py and preflight2.py (else, labelled); every
  disclosure is guarded. The G6 record reads `E3 NULL RULE V2: PASS | FAIL: <clauses>` with the stress line beside it.
- **`flight2.py`:** 35 e3null jobs per target, each recording `world_sha256`; `_null_y` resolves E3-only worlds by
  (family, name); `g6_ok` refuses a version-1 PASS; `G6 <corpus> accepted: <Rnnnn>` opens only for a decision committed
  at HEAD, unchanged since added, decided_by exactly human:david, naming the record file and the commit that first added
  its version-2 FAIL, added to the log after that commit and dated no earlier (revision 2); `G7 assist17 accepted:
  ` as A12.1 (holds on the real state now: human:david, the FAIL record unchanged since an earlier commit).
  **The version-2 records have their own files, `out/flight2-e3null-rehearsal-v2-<corpus>.json`; the version-1 records
  stay beside them, unchanged** (main session, 14 Nov: earlier records are never replaced).
- **G14 (`flight2_roster.py`, new, pinned, NOT in `G6_FILES`; Q5 condition 4):** `run_open` refuses until the
  registration names an order-W roster amendment that is committed, non-DRAFT, `Roster amendment: REGISTERED`, reviewed
  (APPROVED or WITH CONDITIONS) and code-checked (pinning each safeguard file as it is now), and whose safeguards for
  conditions 1-4 and each name a committed module function that the gate CALLS when run_open asks and that
  must return pass with every check true and every behaviour `flight2_roster.REQUIRED` names present. Refuses now.
- **Pins: 36 files** (34 + `flight2_e3worlds.py` + `flight2_roster.py`). sha256 at the records below:
  - `flight2.py` 70c4aef035eddf2eb187838929a06241c11a146cf830b2edd51fe2bcaafa18
  - `score_flight2.py` 028ccae7f1ddfa560e66dd8b0ae759028f28f3205ba63f53c876c527691f066e
  - `flight2_e3worlds.py` e0bb2619b696943207e8dd78d9d7ec7aef1f16f374794852b65e94e96c2d951e
  - `flight2_roster.py` 5e00ab6d3be69366c2ea6e10135c2756978b9d557408539372e2b0b4f86f19f5
  - `estimator.py` c483ff061a3f8d21c6f5fd1d714c8cbac06e21fb658f8ba8b25fc84e31f8826f, `preflight2.py`
    ae70b90aaac4b296f49f706c3b0cd0d29a10cd27d0d929ecf2867cf71843d79c (part 1, A12.13, unchanged)
- **Self-tests at these pins:** `flight2.py --gate-selftest` PASS (105 checks: G6 v1 refused, G6 acceptance refusals
  including an agent, delegated, uncommitted, edited, earlier or unnamed decision and an edited record; G7's five
  refusals; G14's fourteen); `--closure-selftest` PASS; `score_flight2.py --selftest` SCORE SELF-TESTS: PASS (all nine
  parts, including the new `--selftest-e3v2`: the 15 worlds bit for bit against `truth` and `truth_variant`,
  the arithmetic against a hand computation, a one-bit flip refused for an E3-only and a registered world, the dry
  version-2 reading on the fixture, the disclosures raising with the retention string unchanged).
- **Code check (A12.8: parts 1 and 2 together, cross-family, openai/gpt-6-sol):** `NOT CHECKED`
  (`reviews/2026-11-14-flight2-amendment-12-part2-code-check.md`: blocking, the world-hash check covered 15 worlds,
  not 35; blocking, G14 admitted nominal safeguards; major, acceptance decisions read from the worktree; major, the
  recovery disclosure not tied to the pins). Fixed (`-part2-FIXES.md`); **re-check: `NOT CHECKED`**
  (`-part2-code-recheck.md`): the world-hash and decision items resolved; G14 and the recovery disclosure not. Both were
  changed again after the re-check (G14 executes each safeguard's self-test; recovery recomputed from the job
  records); those changes are **not checked by anyone but the author** (the brief allowed one re-check). The G2 code
  check of record must cover these pins in any case before RUN-OPEN.
- **Fixture change, disclosed:** the dry-reading fixture's stand-ins for the 15 E3-only worlds are each world's own
  p_true (with a Best-LR stand-in the version-2 rule fails on the fixture and the error self-tests could not reach the
  PASS branch); the fixture's numbers mean nothing and are not printed.
