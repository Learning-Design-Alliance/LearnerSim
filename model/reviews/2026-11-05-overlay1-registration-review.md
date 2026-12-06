# Independent review: staged overlay 1 (rig 3b) registration, before counted seeds 67-71

Reviewer: claude/unspecified (independent subagent, no part in the work), 5 Nov 2026. Reviewed at HEAD.

Verdict: APPROVED WITH CONDITIONS. Conditions 1-5 must be met, and recorded in an Amendment 3 of the registration that
names the commit meeting each one, before any output for seeds 67-71 is merged or scored. Conditions 6 and 7 apply to
the write-up of the counted result. None of them changes the APPLIED rule, a gating list, a band, a constant or a seed.

## What I read, and a disclosure

I read `reviews/2026-11-05-overlay1-registration.md` (s1-s8 and Amendments 1 and 2), `score_overlay1.py` (all),
`staged_check.py` (all), `out/staged-check/STAGED-CHECK.md`, `out/overlay1-go.md`, `out/overlay1-go.json` (verdict
fields only), `out/ledger/prior-overlay1-go.json`, the flight-1 pre-flight registration and its review, PLAYBOOK §3, §4.4
and §5e, PROCESS 38, and decisions. In `score.py` I read
`il1_rules`, `passes`, `IL1_SPENT_SEEDS`, `NOT_CREDITED`, `no_veto_set`, `harmed_of` and the `go` return values. In
`score_flight1.py` I read `apply_staged` and `staged_registry`. I also read `rent.py`'s self-check, [SETUP.md](../SETUP.md) §4, the two
job lists (commands only), a working note not in this repository's seed line, and `out/harm-reference-ov1.json` compared field by field with
`out/harm-reference-f1.json`. From git I read commit times and diffs of the registration and the scorer.

Spent values I saw: the stored flight-1 run `patterns-v7k-ee-f1occ-seed0.json` (key names, its stored bands and its
verdict strings) and everything in `out/overlay1-go.md`. I did not look at, fetch or merge any
counted machines' branches, and I read no output for seeds 67-71. No `ov1rep*` output exists on disk.

## Findings by question

**(1) Is everything fixed before the counted seeds?** Mostly yes. The APPLIED rule (I1, I3, I4, no vetoing harm) and the
verdict string are written out, and so are the gating, fit-band and report-only lists (s3, s4, s5). The code fixes the
rules the prose leaves open: a fit band is "in" when its pooled mean is in the band, and the pre-rule is 4 of 5
seeds plus the pooled mean. Five things are still open:

- The vetoing set is not frozen. `no_veto_set(graded_scoring=True)` reads `targets.yaml` live through
  `graded_not_counted`, and the headline (`counted_kept`) does too. If anyone re-grades a target between now and
  scoring, the patterns that can veto change, after this review and with no record (condition 3).
- I3 checks *which* keys move, not *what they move to*. If `targets.STAGED_*` or `staged_check.overlay()` is edited,
  I3 still holds while the overlay differs from the one registered in s1 (condition 3).
- The counted batch's prior must be "recorded before it runs" (s6). The counted runs are already computing under
  PROCESS 38, and no `prior-overlay1-counted.json` exists. That is a deviation, and it must be recorded as one (condition 5).
- The dates in the amendments are wrong. Amendment 1 says 22:15 UTC and Amendment 2 says 22:12 UTC. The commits that
  contain them are (21:59:14) and (22:08:34), so each stated time is later than its own commit. The
  commits still show that both amendments came before any I2 output. But a written time that cannot be true is the kind
  of artefact CLAUDE.md warns about (condition 7).
- Amendment 1 says "the largest difference is printed". `reproduction()` prints only how many keys differ and the
  names of the first eight. It never prints the largest difference (condition 2).

**(2) I1-I4 and I2's amended tolerance.** I1 and I4 are sound, mechanical checks. I4 is close to a tautology: `_gc4`
is computed as the factor times `_exp`, so I4 can only catch code drift. That is still worth having, and the
registration says what it is. I3 is the right check. The fixed replica now matches the stored rule (see (4)), and the
claim that no pattern outside the 11 can move holds by construction, because `score.passes` reads stored verdicts for
every other pattern.

The I2 tolerance is justified. On this machine forced onto AVX2, the largest relative difference was 6e-14 over 343
statistics, with no divergence, so 1e-9 leaves about four orders of magnitude of headroom. A real code or platform
difference that stayed below a relative 1e-9 on every statistic could not change any verdict. The ES1 exemption is
narrow: I checked that `ES1_by_third` and `ES1_gap_thirds` appear only in `patterns.py`, where they are computed, and in
`rent.py`'s list. Both amendments come before any I2 output: the commit times are 21:59 and 22:08, and no `ov1rep`
output exists.

Two caveats. First, the evidence for the tolerance comes from base seed 0 at N 500, not from the value stack at full
size. Failing that check would be conservative, so this is acceptable. Second, the argument for exempting ES1 (one
learner on a third's cut point) applies just as well to statistics that are gated: `C4S_*`, `EE2_S_by_third` (EE2's pass
rule reads it) and `DF1_loss_by_third`. These stay gated, which is correct. If one of them moves on the I2 re-run, that
is NO-GO and must not become a third amendment (condition 2).

**(3) Can APPLIED be reached without the overlay doing what it claims? Is vetoing harm well defined?** The rule that
the model's results on the overlay's targets never decide is right for a correction overlay (PLAYBOOK §4.4, "Upgrades").
A band is right or wrong about its source. The simulator cannot settle that; and the blind grading did it
upstream. What the simulator can check is that the overlay is what it says: its keys exist (I1), it moves only what it
names (I3, once the values are pinned by condition 3), and the value projection uses the stated constants (I4). APPLIED
therefore certifies that the overlay was implemented as registered. It is not evidence that the corrections are true,
and the write-up must not present it as such (condition 6).

The harm veto is well defined, but it does not measure the overlay. It compares `f1occ` with `base-f1`, which is the
model's harm, under a harm reference that matches flight 1's (`harm-reference-f1.json`) field for field except for
IL1_d1's band. IL1 is not carried in either reference. None of the 11 touched patterns can veto:

- AT3 and LF are carried but not counted under.
- IL1, Z3, LC, P8, G4 and LA are not counted.
- AT5, P3 and KP-a are not carried.

So the overlay can neither cause nor hide a vetoing harm. The veto is flight 1's harm question asked again on five new
seeds. If it fires, the overlay goes NOT APPLIED for a reason that has nothing to do with the overlay. That error only
runs one way: it can withhold a correction, never admit a bad one. Changing the rule after registration would be worse,
so it stands, but the write-up must report a veto as a flight-1 finding (condition 6).

**(4) The scorer bug fixed in the GO pass.** The fix is right. The original line called
`staged_check.rules(st, cur_off, True)`, which reads LC on `LC_rho_cr_mid` but also drops IL1's d30 > d1 clause. The
fixed line uses the stored rule (`on=False`, full IL1 rule) and switches only LC, exactly as `staged_check` does for its
vpre base. This also holds on the counted seeds: the stored IL1 verdict comes from `patterns.py` (line 2402), which
always applies the full rule. The reduced rule lives only in `score.passes`, so the replica will match the stored
verdict on 67-71 as well. The fix brings the code into line with the registered text ("the replica agrees with every
stored verdict"). It was found on spent seeds and disclosed, and it is in the diff from an earlier commit.

There are three issues of the same kind:

- **The seal in `main()`** (counted branch) tests `"GO" in str(go["summary"]["go"])`. That test is true for `"NO-GO"`
  and for `"GO (advisory)"`. It also ignores the GO pass's own I1, I3 and I4 failures. Today it holds only because
  `reproduction_ok` is false. Its review check accepts any line starting "Verdict: APPROVED", so this review's verdict
  line unseals it before conditions 1-5 are met (condition 1).
- **The off column on the counted seeds** shows the stored rule (full IL1 rule), not the scorer's current rule for an
  unspent seed (reduced rule). An IL1 off-to-on flip on 67-71 therefore mixes clause change with this
  overlay's band change. The overlay declares the clause as riding with it, so the check is right, but the narration
  must not credit the flip to the overlay alone (condition 6).
- **LA.** s1 says LA "is judged by LA_diff alone (closes code gap)". That is true only in
  `score_overlay1._rules_on`. `score.passes`, which the harm rule uses, still hard-codes `LA_r >= [sealed]`. This does no harm
  here, because LA is neither carried nor counted, but the claim is wrong as written (condition 7).

**(5) Is part of this registration redundant with flight 1, or does it double-count?** Flight 1 (`score_flight1.apply_staged`)
applied this whole overlay in memory on the same arms, switches and harness flags, with one exception: it used 
IL1_d1 band [[sealed], [sealed]] instead of (0, ∞). Its counted batch (62-66) already scored LF_rt, LC_rho_cr_mid and IL1_d1 as
rival-independent, reported but not counted, and it found no vetoing harm with an almost identical harm reference.
Three parts of this registration repeat that work:

- the harm veto, which is flight 1's question again;
- the pre-held-out rows, which are the same keys on the same model, and two of them on the same bands;
- I1 and I3, which could be decided on spent seeds alone.

Nothing in the verdict is double-counted, because none of these keys counts under. The risk is in the narration:
"held-out passes on 62-66 and again on 67-71" would read as two confirmations, or as ten seeds of independent evidence.
It is one model, measured twice on the same keys. A second, smaller risk is a band conflict. If APPLIED writes
IL1_d1 = (0, ∞) into `targets.py`, flight 1's IL1_d1 statement on [[sealed], [sealed]] must not be re-described under the new
band. A later the programme board's history.json (not in this repository) entry should not record f1occ's no-harm as having moved anything again (condition 6).

**(6) Priors and run_reason.** The GO priors were recorded at an earlier commit, before the GO log was written (21:24), and their
basis names the risks. The run_reason for I2's .95 prior (confirming reproduction on rented machines at full size,
before the counted seeds) is a real reason. But that prior was for *exact* reproduction, and the evidence behind
Amendment 1 shows exact reproduction is close to impossible on any CPU without AVX-512. The process metrics should score
the .95 against the event as it was registered, and the amended event needs its own prior before the I2 re-run
(condition 2).

There is also a gap in PROCESS 38. It does not let a spent-seed GO gate counted seeds compute early, and I2 is a check
"whose result changes what stage 2 should be": the counted runs are on rented machines, which is exactly what I2 tests.
If I2 does not pass, the sealed runs for 67-71 have to be discarded unread (condition 4).

**(7) Ways the result could be narrated afterwards as a success.**

- APPLIED is close to certain by construction. It is not a test the model passed.
- In the verdict string, "pre-held-out 3/3 pass" sits right after "APPLIED", and unlike the fit-band clause it does
  not say it is not counted.
- `base-f1` also passes all three sign bands on spent seeds, so they do not tell the candidate from the base.
- The IL1 0/5 -> 5/5 and Z3 flips are changes to the rules and bands. They are not changes to the model.

Conditions 6 and 7 close these.

## Conditions

1. **Fix the seal.** `main()`'s counted branch must open only when all of the following hold:
   - the GO pass's own result reads exactly `GO`, stored as a new field (for example `go_pass`) and tested for equality,
     not as a substring;
   - `integrity.fails` is empty and `reproduction_ok` is true;
   - the registration carries an Amendment 3 that records conditions 1-5 as met.

   Check: with the current `out/overlay1-go.json` the scorer refuses. It also refuses with `summary.go` set to
   `"NO-GO"`, with `summary.go` set to `"GO (advisory)"`, and with no Amendment 3.
2. **I2.**
   - `reproduction()` prints the largest relative difference per run (Amendment 1's promise) and the CPU model of the I2
     machine.
   - A prior for the amended I2 (agreement to 1e-9) is recorded before the re-run.
   - No statistic is exempted after any I2 output exists: a gated statistic that moves is NO-GO.

   Check: the code, the prior file's timestamp against the first `ov1rep` output, and an unchanged `fragile` set.
3. **Pin what is read.**
   - The scorer asserts that `staged_check.overlay()` equals a frozen literal of s1's table: the band values, the
     report-only set and the declared keys.
   - It prints the sha256 of `targets.py` and `targets.yaml` at scoring. If they differ from the values at this review
     (`bbc617e29e2d26a4f9dcae57b51387879e0f33629609a9abe2ea4bfb1de7b2c3` and
     `fc84905df5d2bba682f7b3aef80526ecc26c3bd2944c06524748a30d4e15b0fe`), it stops and reports.
   - It asserts that the no-veto set and `counted_kept` equal the GO pass's values.

   Check: the assertions exist in `score_overlay1.py`, and each one fires when its input is changed.
4. **Provenance of the counted runs.**
   - The result records the commit and CPU model of every run for seeds 67-71, and shows that the diff against 
     is empty for the simulator files.
   - If the I2 re-run does not pass, the sealed runs are discarded unread and logged (PROCESS 38), and 67-71 are not
     read.
5. **The counted prior** is recorded (`out/ledger/prior-overlay1-counted.json`) before any output for 67-71 is merged.
   Amendment 3 states that it was written after the runs began, which deviates from s6.
6. **The write-up.** The result says the following, on the verdict line or directly under it:
   - (a) The pre-clause is not counted under. Add "(not counted)" to the printed string; the wording changes,
     the rule does not.
   - (b) The harm check is `f1occ` against `base-f1`. None of the 11 touched patterns can veto, so the overlay can
     neither cause nor hide a vetoing harm. A veto would be a flight-1 finding (re-open), not a defect of the
     overlay.
   - (c) APPLIED certifies that the overlay was implemented as registered, not that the corrections are true or that
     the model passes anything.
   - (d) The base also passes the sign bands.
   - (e) The IL1 and Z3 flips are changes to the rules and bands. On 67-71, IL1's off column is the stored full rule.
   - (f) The IL1_d1 band in force after APPLIED, set beside flight 1's [[sealed], [sealed]].
   - (g) 62-66 and 67-71 are two batches on one model, not independent confirmations.
   - (h) The the programme board's history.json (not in this repository) entry credits only the criteria this overlay moves.
7. **Corrections.**
   - Replace the amendment times with the commit times (21:59:14 and 22:08:34 UTC), or mark them as unverified.
   - Correct s1's LA sentence: LA_diff-only judging applies to the replica, and `score.passes` still requires
     `LA_r >= [sealed]`.
