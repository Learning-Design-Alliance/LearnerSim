# Independent review: staged overlay 1b (rig 3b) registration, before counted seeds 72-76 are read

Reviewer: claude/unspecified (independent subagent, no part in the work), 6 Nov 2026. Reviewed at HEAD.

Verdict: APPROVED WITH CONDITIONS. Conditions 1 and 2 are code fixes to `score_overlay1b.py`. Both must be committed,
and recorded as met, before the counted branches are fetched or scored. Conditions 3 and 4 apply to the write-up of the
counted result. Condition 5 is the Amendment. None of them changes a verdict string, a gating list, a band, a
tolerance, a seed or the APPLIED rule.

**How the seal opens.** The line above starts `Verdict: APPROVED`, so it satisfies the review half of `seal()`. The
seal stays shut until the registration also carries a `## Amendment` section with a line starting
`Review conditions met:` (condition 5). That section must name the commit that meets conditions 1 and 2, and must say
that conditions 3 and 4 apply at write-up. Without condition 1 the seal would open onto a crash, described under (3).

## What I read, what I ran, and a disclosure

I read:

- the registration, all of it, including s8 (spent values);
- `score_overlay1b.py`, all of it, and its diff against `score_overlay1.py`;
- the diff of `score_overlay1b.py` between the registration in an earlier commit;
- the two prior files and the three job lists;
- `out/overlay1b-go.md`, and the verdict fields of `out/overlay1b-go.json`;
- overlay 1's registration review (its seven conditions);
- in `the earlier decision log (not in this repository)`;
- the relevant part of `traces/iafm_determinism.md`;
- the QUEUE lines for overlay 1b.

I compared stored flight-1 runs with `ov1b*` runs on spent seeds 0-4 only.

From git I read commit times and the log of the GO machine's branch, which was already present locally.

I did not fetch, merge or read the two counted machines' branches, and they are not among the local refs. No
output for seeds 72-76 exists on disk: a filename count gives 0. I read nothing for those seeds. I did not run
`rent.py`.

Everything I ran used stubs or scratch copies, in a working copy:

- `score_overlay1b.py` with no arguments: it refused with exit 3, for the two expected reasons;
- `seal()` against 24 mutated scratch directories;
- `provenance()` on the GO branch, with three mutations;
- the pins with mutations;
- the counted branch of `main()` with `seal`, `provenance` and `C.out_path` stubbed. The stubbed `out_path` pointed at
  the scorer file itself, so no output was opened.

`out/harm-reference-ov1b.json` was not rewritten by any of these runs (its md5 was unchanged).

## Findings by question

**(1) Was everything fixed before the counted seeds?** Yes.

- The registration, scorer, job lists, harm reference and both priors are in an earlier commit (04:43:09 UTC).
- That commit comes before every run of this registration. The GO machine's self-check commit is at 04:52:46 and its
  outputs at 05:03 and 05:15. The local I2 runs were 04:45-05:17, and the first was committed at 04:56. The counted
  launch was at 05:19:36.
- The verdict string (s5), the APPLIED rule (I1-I4 plus harm, s4), the I2 tolerance (relative 1e-9, absolute 1e-12)
  and its two printed exemptions are fixed there. So are the gating, fit-band and report-only lists (s1, s3; pinned as
  `FROZEN_OVERLAY`) and the GO rule.
- Since then the scorer has changed once: the provenance path, discussed under (5). That change reads git metadata
  only and decides no statistic.
- Conditions 1 and 2 add two more metadata-only changes. Both are written now, after the counted runs began
  computing and before any of them is read. This is legitimate under PROCESS 38, and it must be disclosed as such
  (condition 5).

**(2) Do overlay 1's review conditions hold, each by the mechanism claimed?** Five hold as claimed (2, 3, 5, 6, 7).
Two do not hold all the way (1 and 4).

1. **Seal.** `seal()` tests `go_pass` and `summary.go` for equality. It refuses on harm, on
   `reproduction_ok is not True`, on `integrity.fails != []`, on a missing review line and on a missing Amendment. All
   of these refusals are verified below. However, the counted branch of `main()` crashes immediately after the seal
   opens (see (3)), so the pins of condition 3 that sit downstream of the seal never run. This is condition 1 here.
2. **I2.** It holds.
   - Per run, the CPU (`DO-Regular`) and the largest relative difference (2.0e-10, 3.7e-10, 1.2e-11, 1.4e-10, all on
     `IAFM_sd_delta_i`) are printed.
   - The I2 prior (P(I2 passes) .83) was committed at 04:43, before any run.
   - `FRAGILE` is asserted equal to `{ES1_by_third, ES1_gap_thirds}` inside `reproduction()`.
   - A key carried by only one side counts as a difference.
   - No exemption was added after output.
3. **Pins.** They hold as code. `FROZEN_OVERLAY` and `PINNED_SHA` match the values in overlay 1's review. A mutated
   band, a dropped report-only key and a wrong targets.yaml sha256 each make `pins_or_stop()` fail. The no-veto and
   `counted_kept` comparison exists but cannot be reached (condition 1).
4. **Provenance.** It holds for the simulator files, but not for the harness flag. After the fix, `provenance()` on
   the GO branch reads:
   - in an earlier commit, CPU DO-Regular, simulator diff against empty, all 10 runs present;
   - a mutation adding an eleventh expected run (seed 5) fails;
   - a mutation setting SIM_BASE to fails;
   - a mutation naming a missing branch fails.

   The seven simulator files are the whole local import closure of `world`, `patterns`, `response`, `iafm`,
   `open_tasks` and `targets`. Each one exists in an earlier commit at the path the pathspec resolves to, so the `git diff`
   cannot pass vacuously.

   **But nothing ties a counted run to the exact iAFM flag.** The run JSON does not record harness flags, and
   `patterns.HARNESS_IAFM_EXACT` defaults to 0. `exact_flag_problems()` reads the local working-tree job list, not
   the job list at the commit the counted machine ran. On spent seeds, I2 itself proves that the exact fit ran: the old
   fit disagrees across these CPUs by up to 3.6e-2, and I2 held to 3.7e-10. The counted seeds have no I2. A counted
   machine that ran a commit with the right simulator files and a different job list would pass every check. Its I1
   would also pass, because I1 reads the local list. This is condition 2.

   `--discard-counted` exists, and the GO pass did not fail, so it is not needed.
5. **Counted prior.** It holds. The file was committed at 04:43, before the counted launch at 05:19, as s6 says. This
   time there is no deviation.
6. **Write-up items (a)-(h).** They are present in `main()`, with seeds and tags updated. They are not reachable until
   condition 1 is met.
7. **Times and LA.** These hold. The registration's time of record is its commit. The run windows in s8 are given as
   run times, and they agree with the commit and log times I read. The LA row of s1 now says correctly that LA_diff-only
   judging is the replica's, and that `score.passes` still requires LA_r >= [sealed].

**(3) Does the seal hold?** It holds today and in every failure case I tried. It can open only when every component is
present. Then the counted branch crashes.

What I ran against `seal(here=<scratch dir>)`, with the real GO record and the real registration text copied in:

| case | open? |
|---|---|
| as now (no review, no Amendment); also the real scorer, exit 3 | no |
| full valid set (GO record, a `Verdict: APPROVED` line, `## Amendment` with `Review conditions met:`) | **yes** |
| `Verdict: APPROVED WITH CONDITIONS` + Amendment | yes (by design) |
| no review file / indented `  Verdict: APPROVED` / quoted `> Verdict: APPROVED` / lowercase / `Verdict: NOT APPROVED` | no |
| Amendment missing / Amendment heading without the line / the line under another heading / `### Amendment` | no |
| `go_pass` NO-GO / `summary.go` NO-GO / `summary.go` "GO (advisory)" / harm / `reproduction_ok` false or "true" / `integrity.fails` non-empty or missing / no GO file | no |
| `Verdict: APPROVED only if X` (a conditional written on the verdict line) | **yes** |
| `Verdict: NOT APPROVED`, plus a later line starting `Verdict: APPROVED would need X` | **yes** |
| `## Amendments pending` with `Review conditions met: TBD` | **yes** |

The last three rows are weaknesses. The seal accepts any line in the review that starts `Verdict: APPROVED`, not only
the first `Verdict:` line, and it accepts any heading that starts `## Amendment`. They cannot bite through this review:
its only line starting `Verdict:` is the verdict line, and the Amendment will be written against it. A later edit of
this file would show in git. I recommend tightening them (read only the first line starting `Verdict:`, and require a
non-empty value after `Review conditions met:`), but I do not make that a condition. The seal also cannot check that
the Amendment was *written after* this review; condition 5 makes that checkable from commit order.

**The counted branch crashes once the seal opens.** In `main()` (line 556):

```python
if no_veto != go.get("no_veto") or reg["counted_kept"] != go.get("counted_kept"):
```

`go` was a local of `main()` in `score_overlay1.py`. Here it is a local of `seal()`, so `main()` raises
`NameError: name 'go' is not defined`. I reproduced this with the seal, the provenance check and `C.out_path`
stubbed. The crash happens before any counted statistic is opened. Before it, only git metadata and the target
registry are read, so nothing is lost. But the registered scorer cannot produce the counted result as it stands, and
condition 3 of overlay 1's review (the no-veto and `counted_kept` pins) is never reached. If the fix were made after
the counted output is on disk, it would be a scorer change made while sealed data waits beside it. It should be made
now (condition 1).

**(4) I2 and I5.** Both are handled correctly. Flight 1's stored IAFM values need a disclosure.

- *I2.* Replacing the stored flight-1 reference with this machine's runs under the same commit's files is correct and
  necessary. Every stored run used the old fit, so comparing against it would fail on `IAFM_*` by construction, or
  would need an exemption after output, which is the failure mode that overlay 1's review closed. I2 now checks what it
  should: rented machines and this machine compute the registered code identically. It passed with four orders of
  margin on gated statistics. The two printed rank-split extras moved by 0.8-7%, which is far more than anything gated.
  That fits the single-learner-on-a-cut-point explanation, and they were printed, not gated, as registered.
- *I5.* Printing only and deciding nothing is the right handling. Gating on it would judge new code against an old
  fit, and its expected failures on `IAFM_*` would have had to be exempted somewhere. Its non-IAFM half carries a real
  claim: 424-429 keys per run, 0 beyond 1e-9 across all ten spent runs, on a different CPU from the one that wrote the
  stored runs. That is the evidence that the exact flag changes no learner. The write-up's item (g) rests on it and
  must say so (condition 4).
- *What I5 shows about flight 1.* I recomputed it from the spent runs.
  - The deciding keys of C1 and C2 barely move. `IAFM_theta` moves by at most about [sealed] relative
    ([sealed] to [sealed], f1occ seed 3) and `IAFM_delta` by at most about [sealed] ([sealed] to [sealed]).
  - `IAFM_sd_theta_i` moves by at most about 0.1%.
  - `IAFM_sd_delta_i` (the mean over domains) moves by 0.2-35%. The largest move is f1occ seed 2, 0.00919 to 0.00594.
    The per-domain values in `traces/iafm_determinism.md` move by up to 40%.
  - No verdict, target or band reads `IAFM_sd_*`. I searched every `.py`, `.yaml` and `.md` in the study and found
    readers only in `iafm.py` and the traces. So no C1 or C2 verdict of flight 1 can change.
  - summary ("sd_delta_i by up to ~6%", "SDs ~10%") understates the error. The counted flight-1 values
    (62-66) were never refitted, so their error is unmeasured, and of the same kind.

  This must go on the record (condition 3).

**(5) The provenance bug, and whether anything like it remains.** The fix is correct. In a subprocess run with
`cwd` set to the study folder, `git ls-tree origin/<br> model/out/` resolves the path against
the current directory. I checked: it returns 0 entries on the GO branch. `--full-name ... out/` returns the 10 runs.

The other git calls in `provenance()` are sound:

- `git show <sc>:<repo-root path>` is resolved from the root, and it did read the CPU.
- `git diff --quiet SIM_BASE ran -- <bare names>` uses cwd-relative pathspecs that exist. The wrong-SIM_BASE mutation
  proves it detects a difference.

One more of the same kind of thing, a check that passes or reports quietly when it reads nothing: a missing self-check
CPU field prints "not recorded" and does not fail. Condition 2 makes it fail.

`score_overlay1.py:308` still has the old path. Its counted branch never ran: discarded 67-71 unread before
any scoring, and its I2 did not call `provenance()`. So the bug affected no result. That scorer belongs to a closed
registration and should not be edited. The disclosure in s8 is enough. No other scorer in `a separate study`, `shared/` or
the programme board (not in this repository) uses `ls-tree` with a repository-root path from a subfolder. The one `ls-tree` in
`a separate study` runs with `-C <wiki>`.

**(6) Priors and how the result could be narrated.**

- The GO priors (P(GO) .74, P(I2 passes) .83) and the counted priors (P(APPLIED) .85 given GO and approval) were
  committed before any run. Their basis names the real risks: the singular-covariance boundary fit, new check code,
  and the fact that the rented CPU is unknown. The run reason is a real one.
- As overlay 1's review said, APPLIED is close to certain by construction. It certifies that the overlay was
  implemented as registered (I1, I3, I4), not that the corrections are true or that the model passes anything. Item (c)
  carries this.
- Seeds 62-66 and 72-76 are two batches of one model, measured on the same keys. They are not independent
  confirmations; item (g) carries this. The harm veto is flight 1's harm question asked on five new seeds, and a veto
  would be a flight-1 finding; item (b) carries this.
- Two new risks.
  - The GO pass wrote a complete verdict string, "STAGED OVERLAY 1B ... APPLIED ...", into `out/overlay1b-go.md` and
    the `verdict` field of `out/overlay1b-go.json`. The string itself does not say "spent", so it can be quoted as
    the result. It is a rehearsal on spent seeds.
  - Item (g)'s "the exact iAFM fit changes no learner" was shown on spent seeds 0-4 (I5), not on 72-76.

  Condition 4 closes both risks.

## Conditions

1. **Make the counted branch reach its pins (before the seal opens).** `main()`'s counted branch must load the GO
   record it compares against. For example, `seal()` can return the record it read, or `main()` can re-read
   `out/overlay1b-go.json`. Nothing else in the scorer changes.

   *Check:*
   - Rerun the stub test used here: stub `seal` and `provenance`, and point `C.out_path` at a file that is not an
     output. It must get past line 556 with the real GO record.
   - With `no_veto` or `counted_kept` altered in a scratch copy of the GO record, the scorer must stop with exit 4.
   - The seal table in (3) must be unchanged.
   - The commit's diff touches only that.
2. **Tie each counted run to the registered job list (before the seal opens).** For each counted branch, `provenance()`
   must also check two things:
   - the commit its machine ran carries the registered counted job list: `git diff --quiet <ran> --
     out/consolidate/overlay1b-counted-jobs.txt` exits 0;
   - its self-check CPU is recorded. "not recorded" must fail.

   *Check:*
   - On the GO branch, with the GO list in place of the counted list, the check passes.
   - With the reference commit set to (before the list existed), it fails.
   - With the CPU field removed from a scratch copy, it fails.
3. **Disclose what I5 found about flight 1's stored iAFM values (with the counted result at the latest).** Write a
   decision-ledger entry correcting magnitude. Cite it from the registration's result section and from the
   result. It must state:
   - on spent seeds 0-4 the exact fit moves `IAFM_sd_delta_i` from the stored old fit by 0.2-35% (f1occ seed 2) and
     per-domain values by up to 40%;
   - `IAFM_theta` and `IAFM_delta`, which decide C1 and C2, move by at most about [sealed], and `IAFM_sd_theta_i` by at
     most about 0.1%;
   - no verdict, target or band reads `IAFM_sd_*`, so no C1 or C2 verdict changes;
   - every stored flight-1 `IAFM_*` value, including the counted 62-66 values, which were never refitted, comes from
     an unconverged fit, and its between-learner SDs must not be quoted as estimates.

   *Check:* the ledger entry exists and is cited from both places.
4. **Say what the spent-seed strings are (in the write-up).** The result and any ledger, board or STATUS text must
   cite the counted verdict only from `out/overlay1b-RESULT.md` / `.json`. The APPLIED string in `out/overlay1b-go.*`
   is a spent-seed rehearsal and is never quoted as the verdict. Item (g)'s "the exact iAFM fit changes no learner"
   must be stated as shown on spent seeds 0-4 by I5.

   *Check:* read the result and the entries that cite it.
5. **The Amendment.** The registration gets a `## Amendment 1` section, in a commit later than the commit of this
   review. It carries a line starting `Review conditions met:` that lists each condition:
   - 1 and 2, with the commit that meets each;
   - 3 and 4, marked "at write-up".

   It also states that conditions 1 and 2 changed the scorer after the counted runs began computing and before any of
   them was read, and that the changes read git metadata only.

   *Check:* `git log` order, and `seal()` opening only after this commit.
