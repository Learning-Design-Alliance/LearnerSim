# Review: re-flight registration (Algebra I 2006-07 half A), DRAFT of 6 Nov 2026

Independent review, 6 Nov 2026, by a fresh reviewer with no part in the work (PROCESS 36). The context (flight 1's
failures and the fix bundle) came pasted in the brief.

**What I read:** the draft [`reviews/2026-11-06-reflight-registration-DRAFT.md`](2026-11-06-reflight-registration-DRAFT.md), all of it; flight 1's registration
(`a separate study`) through Amendment 1 and "Run code", stopping before "Harness result";
PROCESS 35-43; PLAYBOOK §5e; `reflight_loader.py`, `reflight_split.py`, and the parts of `reflight.py`,
`score_reflight.py` (`harness_check`), `preflight2.run_e3` and `flight1_bridge06.job_harness` that the registration
relies on. I read the `verdict` and `clauses` keys of `out/preflight2-RESULT.json` (GO; S, R1-R4, W1, W2 all true).
I also checked that `out/reflight-fullpath-rehearsal.json` does not exist yet.

**What I did not open:** anything under `out/sealed/`, any sealed scratch folder, any other key of the pre-flight
result, the ledgers or decision log, other reviews, git history, a private research file of the programme, and any Algebra I 2006-07 data. Because
I did not open git history, I have not checked the commit order the draft states (priors at an earlier commit, before the GO
at an earlier commit). Condition 5 hands that check to the code checker.

## Summary

The draft is careful, and most of it carries flight 1's rule over unchanged:
- N1-N3 have the same thresholds, the same signed form, the same bootstrap and the same scored sets.
- C7, C8 and C9 are kept, as are the retention rule (C1-C3, with the floor before any real T) and F1/F2.
- The split, the two-pass loader, the poison test and its negative control are sound. Half B cannot reach the parser,
  and the M6 rehearsal shows this with a control that could have failed.
- The gates are strong on the text side: verbatim pre-flight verdict, pinned hashes and a write-once manifest.

I found no blocking problem. Most of what I found falls into two groups:
- **The harness on half A is nearly unable to fail in the direction that matters.** A weakened Best-LR makes N1 easier,
  and nothing on half A anchors Best-LR.
- **Run-time paths could spend half A with no valid reading,** or let code change after outcomes are on disk.

There is also one real mismatch between the text and the code (H3). And CLAUDE.md's positivity check, which flight 1
ran before its registration, has not been run on half A.

## Findings

### Blocking

None.

### Major

**M1. The harness on half A cannot detect a baseline that is too weak, and a too-weak baseline makes N1 easier.**
Flight 1's H1 tied Best-LR and IRT to Gervet's printed bands. The draft drops H1, which is fair because no reference
exists for Algebra I 2006-07, and puts H0 in its place. But H0 is a reproduction on bridge06. It is already satisfied
before half A is opened, and it can fail only through a code change, which RUN-OPEN refuses anyway. So H0 is a
precondition, not a test of half A. That leaves H2 (Best-LR - IRT > 0, prior .97) and H3.

The transport risk lives on half A: a new KC model (`KC(Default)`), and a `~~` delimiter assumed and never checked for
it. If multi-KC labels do not split, Best-LR's skill features collapse to combinations. If the KC column is mostly
null, the corpus shrinks. Either would weaken Best-LR's KC features and keep H2 passing. Because N1 is non-inferiority
to Best-LR, the error falls on the side of a pass.

The draft does say that half A's harness is unanchored, but it is not put in the verdict string.

*Fix:* before RUN-OPEN, register a half-A harness clause that can fail.
- *Preferred:* a lower bound on Best-LR - IRT (pooled AUC, all rows). Derive it only from Gervet's printed Best-LR and
  IRT values on his KDD corpora, read from the paper's Table 4 and never from any of our outputs, for example half the
  smallest printed gap. Its failure reads `REFLIGHT NOT READ: HARNESS`.
- *Or:* state why no defensible band exists, and append a fixed disclosure, `(HARNESS UNANCHORED ON HALF A: Best-LR -
  IRT <value>)`, to every next-answers and flight string.

The KC structure check of M2 covers the delimiter.

**M2. Positivity and structure have not been counted on half A.** CLAUDE.md requires a positivity check before
fitting. Flight 1 ran its counts before registering: rows after Gervet's filters, KCs, combinations, the multi-KC
share, and the short-gap bins with their learner counts. For half A the draft has only learner ids and raw rows (s1).
Its N1 width uses 638 learners as an upper bound, and its retention prior leans on half A being about 60% of bridge06
without knowing how many gap rows it has. All of these fields are non-outcome fields. The structure count can be
extended to them with flight 1's `cut` and `guard()` pattern (outcome fields never reach Python) on half A's learners
only. That is no more opening than the field-2 count already made.

*Fix:* before RUN-OPEN, run and commit a guarded, outcome-free count on half A:
- the KC-null share, the KC delimiter as written in `KC(Default)`, KCs, combinations, the multi-KC share, and items;
- rows and learners after the KC filter, de-duplication and the 10-row filter;
- the 1-3, 3-7, 7-14, 14-28 and 1-28 day gap bins with rows and learners, and same-session rows.

If 1-28-day gap rows are too few for the floor, state retention as expected-unanswerable before the run. Thresholds,
predictions and priors stay as written. A revised prior may only be added as a separate dated line marked "after the
structure count and after the pre-flight GO was known", with the original kept.

**M3. H3: the text and the code disagree, and neither matches flight 1.** Flight 1's H3 was "drops no row, or the
counts are recomputed and the drop reported", and the draft's s4 repeats that wording. But s4 also says "If H0, H2 or
H3 fails: NOT READ: HARNESS". And `score_reflight.harness_check` sets `H3 = (h3_dropped_correct_not01 == 0)`, a hard
gate. As coded, a handful of non-{0,1} Correct First Attempt values would make the whole flight `NOT READ: HARNESS`
and spend half A on nothing. As written, H3 cannot fail at all.

*Fix:* pick one before RUN-OPEN and make the text and the code agree.
- *Preferred, flight 1's rule:* the drop is reported and the cache is built after it, as the loader already does. H3
  fails only if the drop exceeds a stated share, for example 1% of half A's raw rows.
- *Or:* keep the hard gate, and state it in s4 as a deliberate tightening of flight 1, with its reason.

If the code changes, re-run the code check and the full-path rehearsal at the new pins.

**M4. The code check may come after the run, and the crash-fix path conflicts with the gates.**

The first problem is the order. s7 runs "the code check (if not already done)" after the jobs, and `run_open` does not
require it. If the independent checker finds a defect after half A's jobs have run, any fix changes a pinned file.
`records_ok` will then refuse forever, because the jobs ran at the old hashes, and run-once refuses a re-run. Half A
would be spent with no reading, or tempt a deviation.

The second problem is the crash-fix path. The draft keeps flight 1's C5: "a crash with no output may be fixed and
re-run". Under these gates, fixing a pinned file after any job has written output has the same effect: READ-OPEN
refuses, because the jobs' recorded hashes differ.

Nothing states what is allowed after RUN-OPEN, and some jobs' outputs (the baselines) are unsealed by then.

*Fix:*
1. Make the committed code check (`pins()` passing) a RUN-OPEN condition, in `run_open` itself.
2. Write a post-RUN-OPEN rule into s7:
   - No criterion, threshold, string, set or stratum changes after RUN-OPEN. Any change is a deviation, reported with
     both readings, and the first rules (flight 1's C5).
   - A crash fix to a pinned file is a dated note with the crash log and the diff, followed by a new code check.
   - Every job is then re-run from nothing at the new code. The first attempt's outputs move unread to a discarded
     folder and are logged (PROCESS 38).
3. Have `reflight_loader.gate` call `reflight.run_open` (or check that the file is committed and reviewed). At present
   any non-DRAFT file carrying the open line opens algebra0607 to a direct loader call.

**M5. Best-LR's convergence can favour a pass, and nothing in the verdict would show it.** N1 is judged against
Best-LR at `max_iter` 1000, as flown in flight 1 (A1.5). The `max_iter` 5000 fit is printed beside the verdict but not
judged. On a new corpus, Best-LR not converging at 1000 iterations weakens the baseline, and that again moves N1 toward
a pass. Keeping flight 1's judged fit is right for comparability.

*Fix (a disclosure, decided now):* if N1 computed against the 5000-iteration fit gives a different result from the
judged N1, append `(BEST-LR MAX_ITER 5000: N1 <PASS|FAIL>)` to the next-answers and flight strings, as C8 does for
U-strict. Carry flight 1's C12 wording for an N1 pass ("within .02 AUC of Best-LR ...; never reported as matching
Best-LR").

### Minor

**m1. The seal is tamper-evident, not read-proof, and the unsealed files hold outcome statistics.** Everything sits in
scratch, so the manifest detects changes to files, not reads of them. The cache carries `cfa`. The unsealed harness
JSONs (`jobs/harness-main-*-f*.json`, written by `flight1_bridge06.job_harness`) carry each C's inner-validation AUC on
half A. That is an early read of H2 and of Best-LR's strength. *Fix:* in s7, extend the no-read rule to `cache/`
outcome arrays, `a working note not in this repository` and the logs until READ-OPEN, with only the programmatic C lookup of the 5000-iteration job
exempt. After writing, make the run root's sealed and jobs folders unreadable to other processes (`chmod`). State
that the seal is a rule plus tamper evidence.

**m2. The record in s11 is inaccurate.** It says "Nothing in s1-s10 was changed after [the pre-flight verdict] was
read". But the ~18:35 entry, listed after the verdict-line entry, changed s2 (three modules added to PINNED) and s9 (the
full-path rehearsal made a RUN-OPEN condition). The changes are harmless, since neither touches a prediction, prior,
threshold or string, but the statement should say exactly that, with times.

**m3. The mechanism check in s5.1 contradicts itself.** It says "not better than flight 1's -.06 analogue, i.e. at or
below -.05". Pick one number. It is report-only, so either serves.

**m4. Version names are confusing.** "Statistic version 2" in s4 and s5.2 is flight 1's floor/statistic iteration
version 2 of `stat_v3`. Say so once, and name the code parameter, so it is not read as a different statistic from
flight 1's "v3".

**m5. Where the M7 copy goes (s4.1).** If the main session copies the pre-flight's M7 half-width beside the verdict
line, it goes in a dated addendum marked as read after GO, and it changes nothing.

**m6. Priors.** They are coherent: the flight strings sum to 1.00 and the retention row to 1.00. The joint priors
assume a stated positive correlation among N1-N3. They were written with the development values known, which s0
discloses, and the verdict does not depend on them. Nothing to fix. Note only that N1's rise from .35 to .55 rests
mainly on a mechanism argument whose only evidence is in-sample.

## Answers to the brief's questions

1. **Same as flight 1?** N1, N2, N3, C7, C8, C9, the retention rule (C1-C3, both sets, separation, the corpus clause),
   F1/F2, the bootstraps, the folds and the baselines are the same. H1 is replaced by H0, which is justified (there is
   no reference band) and was decided before any half-A outcome. But H0 tests nothing on half A (M1).
   - H2 is the same.
   - H3 differs: in the code it is stricter than flight 1, and in the text it is the same (M3).
   - The strata are an addition, report-only, required by PROCESS 40, and harmless.
   - N1's width at half A's size is report-only. N1 is judged on its own CI, as in flight 1, so a wider CI makes the
     pass harder, not easier.
   - The floor is frozen at version 2 instead of allowing up to five iterations. That is justified: the iteration was
     spent on bridge06. It is decided before reading, and it makes a pass harder.
   - The retention prediction changes from FAIL to PASS, with new regions. That is legitimate for a fix bundle, and
     the regions are report-only.
2. **Can each clause fail?**
   - N1, N2, N3, retention (all its strings), the floor, F1/F2 and C7 can all fail on plausible data. N1's margin is
     about .0015.
   - H0 cannot fail on half A.
   - H2 is close to unfailable.
   - H3 as written cannot fail, and as coded can fail on benign data (M1, M3).
3. **Predictions and priors fixed before the GO was read?** They are disclosed as written at an earlier commit before an earlier commit,
   and I could not verify the order (condition 5). They are conditional on GO and lean on flight 1's held-out reading
   and on mechanism, not on development numbers as evidence. The author was not blind to those numbers, which the
   draft discloses (m6).
4. **Half A opened only after approval?** Yes, through `reflight.run --corpus algebra0607`. Before approval only the
   header, the MD5 stream and field 2 were read, and no outcome column. But the loader's own gate is weak (M4, item 3),
   and after RUN-OPEN, outcome statistics sit in unsealed scratch files (m1).
5. **s8 open questions:**
   - Q1: keep the floor fixed at version 2. Do not iterate on half A: an iteration would be chosen after real outcomes
     are on disk, and no step separate from the single reading exists to run it.
   - Q2: the analogue is enough. No M7 rerun is needed before the run (m5).
   - Q3: no prediction about the KC model is needed. The KC structure count is needed before the run (M2). The
     multi-KC stratum already covers combination size.
   - Q4: the H0 timing is adequate. The code check's timing is not (M4).
6. **Tuning to half A?** The NO-GO clause (s10) is moot: the result reads GO, and s10 applied only before any half-A
   run, so it opened no path. The paths that could tune or lose half A are all after RUN-OPEN: the crash-fix and
   code-check routes, and the absence of a rule against amendments after RUN-OPEN (M4).

## Conditions

Each is met by a commit before RUN-OPEN, listed on the registration's `Review conditions met:` line.

1. M1: a half-A harness clause that can fail (a Best-LR - IRT lower bound from Gervet's printed values), or the fixed
   `HARNESS UNANCHORED` disclosure with its reason, in s4 and in `score_reflight.py`.
2. M2: the guarded, outcome-free structure and positivity count on half A, committed, with the KC delimiter checked.
   Priors are kept, and any revision is added only as a separate labelled line.
3. M3: H3's text and code agree, preferably on flight 1's rule with a stated drop limit.
4. M4: the code check is a RUN-OPEN condition in `run_open`. A post-RUN-OPEN change and crash-fix rule is in s7. The
   loader's gate defers to `run_open`.
5. The code checker verifies from git that `out/ledger/prior-reflight.json` and s5 were committed before the commit
   that added `out/preflight2-RESULT.json`, and records it in the code check.
6. M5: the max_iter-5000 N1 disclosure suffix and C12's wording, in s4/s6 and the scorer.

If any of these changes a pinned file, the code check and the full-path rehearsal run at the final pins (RUN-OPEN
already requires the rehearsal at the current pins).

Verdict: APPROVED WITH CONDITIONS
Conditions: 6
