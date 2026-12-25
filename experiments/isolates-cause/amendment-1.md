# Amendment 1 to `isolates-cause` (before any counted run)

Written 2026-12-25 after an independent review of the plan and the script. No arm has been run and no M4N value from
this study exists. Where this file and `preregistration.md` differ, this file governs.

## 1. A held-out statistic could be worked out from what a run stored

`M4_density` is held out (`checks/sealed-keys.json`). In the fast world (20 classes of 25) it is a fixed multiple of the
number of distinct (helper, asker) pairs, and so of the mean named at threshold 1. The script stored both. Now:

- `pairs` is not stored. Nothing is computed, stored or printed at threshold 1: the sweep, the refit, the scaled
  threshold and the reading start at threshold 2 (a scaled threshold under 2 is held at 2 and flagged).
- "Unreachable" now means threshold 2 names fewer than 2.47.
- Before a run is saved, and again when it is read, the record is refused if any key at any depth is a held-out name
  (`sealed_keys.is_sealed`), is one of `pairs`, `M4_ties`, `ties`, `edges`, `density`, or if the sweep does not start
  at threshold 2. A refusal is a `RUN CHECK FAIL`. Floor 4 plants each and must see it refused.
- Everything else stored was checked against the held-out list: the 13 gated fast targets (none held out), isolate,
  named-none and never-named shares at thresholds 2 to 40, requests per learner, friend counts, the share rule's q and
  isolate share, the decomposition counts, the total number of events and a digest. None gives a held-out statistic.
- Not this study's to fix, reported to the lead: the committed fast-tier reference already stores `M4_ties`, which is
  that same pair count.

## 2. Q3 is nearly foregone, so it no longer decides between the asking rule and the measure

Refitting the threshold to the source's mean named absorbs any fall in request volume whatever its cause. **VOLUME ONLY
is expected and does not show the measure is at fault.** Two more readings decide, both on seeds 20-31:

- **Requests:** paired t over seeds of `requests_mean`(release) - `requests_mean`(revert_all). At or below -2.201:
  `REQUESTS FELL UNDER D0064`. Otherwise `REQUESTS NOT SHOWN TO FALL UNDER D0064`.
- **The threshold with D0064 reverted:** the mean over seeds of revert_all's mean named at threshold 7. Inside 2.0 to
  3.0: `REVERTED BASE ON CALIBRATION`. Otherwise `REVERTED BASE OFF CALIBRATION`.

Q3 now gives J's verdict alone. `Q3 ON CALIBRATION` (release's mean named at 7 inside 2.0-3.0) is a note printed
beside it and no longer counts as SHAPE TOO. The VOLUME ONLY string ends "(expected; does not show the measure is at
fault)". The final table of section 7 is replaced by:

| Q1 | readings | verdict string |
|---|---|---|
| not settled | | `NOT SETTLED` |
| accounts (either string) | requests not shown to fall | `NOT SETTLED: the reversal clears the excess but requests are not shown to fall` |
| accounts | requests fell, reverted base on calibration | `THE ASKING RULE: D0064 lowered peer requests, and with it reverted the threshold names the source's number` |
| accounts | requests fell, reverted base off calibration | `BOTH: D0064 lowered peer requests, and the threshold misses the source's number even with it reverted` |
| does not | J VOLUME ONLY | `THRESHOLD OFF FOR TODAY'S VOLUME, NOT THROUGH D0064` |
| does not | J SHAPE TOO | `NEITHER: the shape of the help network` |
| does not | J not settled or unreachable | `NOT SETTLED` |

`THE MEASURE` and `BOTH, ONE FACT` are withdrawn. Where Q1 accounts, J is reported and does not enter the verdict.

## 3. Gates stop the reading

After `FLOOR FAIL`, `RUN CHECK FAIL` or `NOT REPRODUCED` the reading stops: no Q1, Q2, Q3, D or final string is
printed or written.

## 4. Q1's first string needs the interval, not the mean

`Q1 D0064 ACCOUNTS FOR THE EXCESS` needs t(z1) >= 2.201 **and** mean I(revert_all) + 2.201 SE <= .10. With
t(z1) >= 2.201 and not that: `Q1 D0064 ACCOUNTS FOR MOST OF THE EXCESS; NOT SHOWN TO CLEAR IT` (replaces "..., NOT
ALL").

## 5. Q2: one verdict per constant, and what six seeds can show

Each constant gets its own string, so one open constant does not blank the rest:
`Q2 <k> UNDOES MOST OF D0064'S EFFECT ALONE` (t(zk) >= 2.571), `Q2 <k> DOES NOT UNDO HALF OF IT ALONE` (t(zk) <=
-2.571), `Q2 <k> NOT SETTLED` (otherwise); each with `; RAISES ISOLATES` appended when t of I(revert_k) - I(release)
>= 2.571. The three joint Q2 strings are withdrawn. **Power, restated:** the plan's figure was for a mean, not for zk,
whose paired SD is unknown before the run. Six seeds can tell a constant that undoes nearly all of the effect from one
that undoes none; a share between about a quarter and three quarters will usually read NOT SETTLED. No power run was
made.

## 6. Arms, phases and cost

- `G_PRACTICE` and `G9_M1_S1` are reverted together in one arm, `revert_G_PRACTICE_G9_M1_S1`
  (`G_PRACTICE=0.04,G9_M1_S1=30.0`); Q2 has four rows (ATT_ETA0, ASK_DT, G_LESSON, G_PRACTICE+G9_M1_S1) and cannot
  tell those two apart.
- The control `revert_C4_ETA0` runs on seed 20 only.
- **Phase 1** (25 runs, about 65 processor-minutes): `release` and `revert_all` on seeds 20-31, the control. Gives
  the gates, Q1, the two readings of section 2, Q3, D, the side effects of `revert_all` and the final verdict.
- **Phase 2** (24 runs, about 63 minutes), only if Q1 is one of its two "accounts" strings: the four single arms on
  seeds 20-25. Gives Q2. Otherwise `Q2 NOT ASKED`.
- **Phase 3** (12 runs, about 31 minutes), only if Q3 is SHAPE TOO: `who_tie` and `who_ask` on seeds 20-25.
  Otherwise the WHO_KNOWS arms are not run and no WHO_KNOWS string is given.
- The script refuses phase 2 or 3 when the saved phase-1 reading does not meet its condition.

## 7. More that had been seen, and what `revert_all` is

- `experiments/code-corrections/out/stage1.json` holds M4N_isolates on fast-world seeds 1-11 and 13-16. Neither the
  reviewer nor the author of this plan has read that row. None of those seeds is counted here.
- D0085 (23 Dec 2026, merged just before the seed-0 reference went from .204 to .144) moved six base values. Its
  record says M4N_isolates moved under `GAMMA_R`, and it changed `SOC_SD` from .7 to .5, which sets how many learners
  are friendless (the plan's hand estimate of .024 uses .5). The author read those two lines of D0085 and no value.
- `revert_all` is **today's base with D0064's constants put back**, not the world as it was before D0064: every later
  decision (D0085 among them) stays in. Q1 is about what those constants do on today's base.

## 8. Floors added

Floor 3 now makes each string of sections 2, 4 and 5 and every row of the new final table occur on a planted table.
Floor 4: a record with a planted `pairs` key, one with a held-out key nested inside it, and one whose sweep starts at
threshold 1 must each be refused; the clean record must pass.
