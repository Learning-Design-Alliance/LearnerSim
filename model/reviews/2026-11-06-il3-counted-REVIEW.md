# IL3 counted registration: independent review

Reviewer: a fresh Claude cloud session with no part in the work (an earlier session, 6 Nov 2026
19:24-19:26 UTC), told to open one file only, `reviews/2026-11-06-il3-counted-BRIEF.txt` (the registration with
spent-seed values redacted, the scorer, the driver and the statistic's code, pasted; PROCESS 36). It read no result.
Its reply is transcribed below verbatim by the blocker owner (claude/unspecified); nothing is added to it.

---

1. **The conditions-met check passes before any condition is met.** `approved()` accepts an APPROVED WITH CONDITIONS review when the substring `All review conditions met: yes` appears anywhere in the registration. The registration as drafted already contains that string, in backticks, in its Sealed paragraph ("with a line `All review conditions met: yes` added here after the fixes"). So the sealed directory would open as soon as this review lands, with no condition met. **Fix:** require a whole line that equals exactly `All review conditions met: yes` with nothing else on it, outside code spans. Put it under a heading that lists each condition with its fix (commit or line). Reword the Sealed paragraph so it does not contain the exact string.

2. **The general scoring path can print "IL3 CREDITED" for seeds that were never registered.** `verdict()` treats any seed ≥ 82 as counted. That includes 82–86, which are not reserved for IL3, and 92 onward, which are not reserved at all. The docstring promises that a seed "with no reservation" is read as a counterfactual, but the code never checks reservations. Two failure cases:
   - Copies of the sealed files moved out of `out/sealed/` could be scored through `python3 il3_credit.py il3c-base 87,...,91 --dir <copy>`. That skips both the approval gate and the score-once rule.
   - Someone could run spare seeds from 92 up and score the best five.

   Either way the result prints as credit. **Fix:** only `score_sealed()`, with its fixed gate, tag and seeds, may print "IL3 CREDITED / NOT CREDITED". The general path should always print "WOULD (NOT) CREDIT (not a registered counted run, no credit)", whatever the seed numbers. Make the docstring match the code.

3. **The verdict string does not say what was tested.** Route B tests the truncated base model (`il3c-base`), not a candidate. "IL3 CREDITED: … on seeds 87,…,91" will be quoted on its own, and "After" says IL3's credit "from that registration on follows ". Read either way, it could credit later candidate registrations. **Fix:** the sealed verdict line should read, for example, "IL3 CREDITED (base model il3c-base, route B truncated run): …". "After" should say that this credits the base model's IL3 only, and that each candidate still needs its own counted scoring.

4. **The opening is not recorded before the data are read.** `score_sealed()` reads all five files, then computes, then writes `RESULT`. Anything that raises in between leaves the directory opened and read with no record, and a second scoring becomes possible. Examples: `d_of`'s SystemExit on missing keys, a KeyError on `IL3_high`/`IL3_low`, or a JSON error. Also, score-once rests only on `RESULT` existing, which a deletion undoes. **Fix:**
   - Write and commit an "opened" marker (time, approval reason, SHA-256 of each sealed file) before parsing anything.
   - Refuse to open again while that marker exists.
   - Commit `RESULT` straight after scoring.

5. **The side outputs assume keys that may not be in the record.** The scorer reads `stats["IL3_high"]` and `stats["IL3_low"]`, but the record holds only `IL_KEYS` plus the three IL3q keys. The registration says "the six IL keys", but the brief never lists them. **Fix:** confirm `IL3_high` and `IL3_low` are in `H.IL_KEYS`, or read them with `.get` and print "absent". With finding 4, a missing key must not become an unrecorded opening.

6. **The "undefined" message misnames the cause.** Any non-finite `IL3q_D` yields "a tie in similarity at some position". It can also come from:
   - an empty group for some learners (NaN from `np.nanmean`, which then reaches `v[a].mean()`);
   - zero variance;
   - NaN in `per_comp`.

   **Fix:** use a generic message ("IL3q_D undefined on seed s (tie, empty group or zero variance)") and print which seed failed. Separately, ties are tested with exact float equality, so near-ties pass. That is acceptable, but the registration should say so.

7. **Seeds 72–81 get the wrong label.** With `FIRST_UNSPENT = 82`, these reserved seeds are labelled "SPENT SEEDS" by the general path, while the comment calls 0–81 "spent, burned or reserved". This is harmless to the decision but misstates seed state. **Fix:** with finding 2 in place, label non-registered seeds "not a registered counted run" and drop the spent/unspent split there.

8. **The null and the counted run must use the same pipeline.** The +.04 is the .05 false-pass threshold from the inert-similarity worlds in `il3_harness_fix`. Credit is only meaningful if those worlds used:
   - the same truncated driver, with the same stubs;
   - the same `ov1b-base` harness flags plus `HARNESS_IL3Q`;
   - the same 5-seed mean.

   If they used no harness flags or full runs, the threshold belongs to a different pipeline. **Fix:** state in the registration, before opening, which driver and flags the null used. If they differ, the verdict is NOT SCORED until a matched null exists.

9. **Nothing ties the sealed records to the code that produced them.** Each record carries only `"version": "il3fix-off"`. "If the review changes the simulation, the sealed runs are discarded" cannot be checked without knowing which code produced them. **Fix:** before opening, record in the registration the commit at which the sealed runs were produced and the hashes of these four files: `patterns.py`, `il3_harness_fix.py`, `il3_counted.py`, `il3_credit.py`. Confirm the scored code matches. This is a reading rule; the simulation does not change.

10. **Pool logs could leak results before approval.** The sealed runs go through the shared pool, which may write stdout or logs outside `out/sealed/`. **Fix:** confirm the pool's logs for these jobs contain no statistics, or keep them under the sealed directory.

11. **Printed rounding can contradict the decision.** The verdict prints the mean as `{m:+.3f}` and the threshold as `+0.04`, so a mean of 0.0399 prints "+0.040 <= +0.04". The decision itself uses the unrounded mean, which is correct. **Fix:** print 4 decimals, or add "(decided on the unrounded mean)".

**What checks out:**
- The rule matches: the 5-seed mean of `IL3q_D`, compared strictly (`>`) against +.04.
- The within-position split is correct: at each position the more similar of the chess and typing components goes to "high". Ties at a position become NaN, which becomes NOT SCORED.
- In mode "off", grouping uses `sim_true == sim`.
- The driver accepts only seeds 87–91, the exact tag and flag string, and mode "off". It writes only to the sealed directory and refuses to overwrite an output.
- Seeds 87–91 are reserved for this registration and sit clear of 72–86.
- `load()` refuses sealed paths.

None of the conditions below changes the arm, flags, driver or seeds, so sealed runs already computed can stand.

Verdict: APPROVED WITH CONDITIONS
Conditions: 9
1. Make the conditions-met gate require an exact standalone line, and remove that exact string from the registration's existing prose (finding 1).
2. Let only the sealed path print CREDITED / NOT CREDITED; all other scoring prints "would (not) credit, not a registered counted run" (finding 2).
3. Make the sealed verdict line and the After section name the base model, route B and the truncated run (finding 3).
4. Write and commit an opened marker with the sealed-file hashes before reading, refuse to open twice, and commit RESULT straight away (finding 4).
5. Confirm IL3_high and IL3_low are in IL_KEYS, or handle them as absent without crashing (finding 5).
6. Make the undefined-statistic message generic and say which seed failed (finding 6).
7. Before opening, state in the registration that the null that set +.04 used the same truncated driver, stubs, flags and 5-seed mean; if it did not, the result is NOT SCORED (finding 8).
8. Before opening, record the production commit and the code hashes, and confirm pool logs hold no statistics (findings 9 and 10).
9. Print the mean to 4 decimals, or note that the decision uses the unrounded mean (finding 11).

(The "Conditions: 9" line was added by the transcriber so the count is machine-readable; the reviewer's list has nine
items.)
