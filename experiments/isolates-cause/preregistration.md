# Pre-registration: why M4N_isolates reads above its band (asking since D0064, the count threshold, or the network)

- **Study id:** `isolates-cause`
- **Issue:** none: the next step `model/mechanisms.yaml` names for peer-help-networks ("establish why M4N_isolates is
  high ... with the runs kept")
- **Authors and coders:** a maintainer's agent; no coded construct (every statistic is a simulator output or a count
  of its events)
- **Date written:** 2026-12-25
- **Code:** 0f1cb191320cce285024787de2d3c27a4b30fdd3 (the release base as `model/world.py` ships it there)

## 1. Question

Why does M4N_isolates (the share of learners per class who name no helper and are named by nobody, band [.02, .10])
read above its band on the release base: because D0064's six constants lowered peer requests, because the count rule's
frozen threshold (`patterns.M4_C` = 7) no longer gives the source's nomination volume, or because of the help network's
shape? Bears on `peer-help-networks` and its C3 blocker. A settled cause is evidence for C3 only when a later change
acts on it; this study changes no default, no band and no statistic.

## 2. Why it is open

**What the code does (read before writing this; it corrects the description the study was asked with).**
- `patterns.m4_nominations`: an asker names helper j when j gave at least `M4_C` (7) of the asker's year-2 peer help
  events. An isolate neither names anyone **nor is named by anyone**: a learner who asks little is still tied when a
  friend took 7 requests to them. So "too few requests to reach 7 with one helper" is necessary, not sufficient.
- `world.attempt`: an event is logged for every peer request that reaches a classmate in year 2 (day >= `SUMMER_AT`,
  learning attempts), whether the helper explains, answers or passes a misconception. A request goes to a peer only on
  a short item, with chance `PEER_SHARE` (.4), and only to someone on the asker's friend list. A learner with no
  friends asks the teacher, and nobody can ask them (friendship is the union of both draws), so a friendless learner
  is an isolate by construction. Hand estimate of that share from `build`'s draw (own draw Poisson(2 exp(s - .125)), s
  ~ N(0, .5), is 0 with chance .196; no classmate's draw picks them, about (1 - 2/24)^24 = .124): about .024, already
  at the band's lower edge.
- The ask rule: chance min(1, prop / (1 + exp(-3 (.5 + ASK_DT - ph)))) and only when ph < .6 + ASK_DT, ph the judged
  chance of success, which includes `ATT_ETA0`. So `ASK_DT` .22 by itself **raises** asking at a given ph, and
  `ATT_ETA0` 3.4 lowers it by raising ph. "D0064 cut asking" is at most the net of two opposed constants.
- In a `patterns.py` run friend lists are drawn once in `build` and never redrawn (checked on every run, section 5).
- `C4_ETA0` with `C4S_DIAG` writes a second outcome without a draw, so reverting it cannot move any help event.

**What has been seen (all of it; none of these seeds or values enters a count).**
- An unkept exploration, fast world, seeds 0, 1 and 7: most isolates had friends but too few peer requests to reach
  the threshold; reverting D0064 whole gave .028 on seed 7 against .130 shipped; about a fifth of isolates were
  friendless. It did not tell the six constants apart. No file records it.
- `checks/reference/release-base-n500-seed0.json` (seed 0, the fast world): M4N_isolates .144, M4N_named_mean 1.566,
  M4N_named_none .448, M4N_never_named .244; the share rule at mean 2.466 names nobody for .024.
- `checks/fast-targets-sd.json`: M4N_isolates on the release base, fast world, seeds 0-11 and 13-16: mean .153, SD
  .022 (the per-seed values were read while writing this).
- That reference's history in this clone (it starts 6 Dec 2026): seed 0 read .208 (7 Dec), .212 (16 Dec), .204 (23
  Dec, D0087) and .144 after the reference was remade "on the merged base" the same day. Which merge moved it is not
  recorded.
- D0071 and its band review: .197 at full size, seeds 20-31, 0 of 12 in band, on main of 7 Dec 2026. D0064 was
  adopted 5 Dec, so that reading is **after** D0064 and on a base older than today's; it does not show the statistic
  was high before D0064. No reading of M4N_isolates before D0064 is in this clone.
- `model/reviews/2026-10-31-m4-harness-review.md` (before D0064, seeds 0 and 1, N 1,500): the threshold 7 was frozen
  on seed 0 to the source's mean named, 2.47; at 7 the model named 2.45 / 2.37 on average, .173 / .182 named nobody,
  .121 / .131 were never named. It says to report M4N_named_mean on every run and "flag it if it leaves 2.0-3.0". On
  the release it reads 1.57 on seed 0: flagged by that rule, and nobody has acted on the flag.

**What the band's source counts, by the repository's record** (`model/targets-2.yaml` M4N_isolates, two blind grades
of 6 Nov 2026 read at full text; the D0071 band review; the 31 Oct harness review). van Rijsewijk et al. 2018 (PLOS
ONE, Table 1 and Results): 54 classrooms, 1,144 pupils, one nomination item ("Who helps you with problems?"),
unlimited names within the class; proportion of isolates per classroom M .06, SD .09, range 0 to .50, 22 classrooms
with none; an isolate gives and receives no nomination. The graders note help "of any kind" and that 30 pupils who
named almost everyone were recoded as missing. The harness review gives the item as having no reference period ("whom
do you generally turn to") and, from the 2016 paper and the SNARE samples, 2.47 named on average, 18.5-21.9% naming
nobody, 8.1-10.0% never named. So the count rule matches the source's **definition** of an isolate (no tie in or out).
It does not match the source's **instrument**: the source has no event count, names are not limited to friends or to
academic requests, and the number 7 comes from the model's own event volume on the base of 31 Oct, not from the
source. The source fixes how many are named, not how many requests make a name. Two errors in the record, not
corrected here: `targets-2.yaml` says the harness reads "the year-1 help events" (the code reads year 2) and credits
the count rule to D0042 (it was frozen by the 31 Oct review; D0042 added the isolate key).

A result would change the model or the harness as section 7's last table says; the choice between them is the
maintainer's.

## 3. Hypotheses and rivals

- **H-ask (the first suspect).** D0064 lowered peer requests; with its constants reverted the isolate share is in
  band. Predicts Q1 "accounts", and Q2 names the constant(s).
- **H-measure.** The threshold is off its calibration: at the source's mean named the release's isolate share is in
  band. Predicts Q3 "volume only". H-ask and H-measure can both hold (one fact seen from two sides).
- **H-shape.** Neither: friendless learners and the spread of requests keep the share above band even with D0064
  reverted or the threshold refitted. Predicts Q1 "does not" or Q3 "shape too".
- Q1: is the default (release) rejected? Not a rival-family test: the questions are Q1-Q3 and D in section 7.

## 4. Design

- Unit: seed, every arm paired on the same seed. World: the fast world, `OVERRIDE=N_LEARNERS=500` plus the arm's
  settings, with the fast tier's PORTABLE environment and `OMP_NUM_THREADS=1`; `patterns.main()` unchanged, run in a
  process that only reads the main world when `m4_nominations` is called.
- Seeds: spent development seeds 20-31. None of 0, 1, 7 (seen) or 12 (set aside). The fast-world values on 20-31 have
  not been read. S12 = 20-31; S6 = 20-25; S2 = 20, 21.

| arm | `OVERRIDE` over the fast world | seeds |
|---|---|---|
| `release` | none | S12 |
| `revert_all` | `ATT_ETA0=0.0,C4S_DIAG=0,C4_ETA0=0.0,ASK_DT=0.0,G_LESSON=0.35,G_PRACTICE=0.04,G9_M1_S1=30.0` (`fast_tier.PRACTICE_OFF`) | S12 |
| `revert_ATT_ETA0` | `ATT_ETA0=0.0` | S6 |
| `revert_ASK_DT` | `ASK_DT=0.0` | S6 |
| `revert_G_LESSON` | `G_LESSON=0.35` | S6 |
| `revert_G_PRACTICE` | `G_PRACTICE=0.04` | S6 |
| `revert_G9_M1_S1` | `G9_M1_S1=30.0` | S6 |
| `revert_C4_ETA0` | `C4S_DIAG=0,C4_ETA0=0.0` (the sixth constant; draw-free, so a control) | S2 |
| `who_tie` | `WHO_KNOWS=0.2` (`WHO_FORM` "tie", the default form; .2 is the share its comment takes from its source) | S6 |
| `who_ask` | `WHO_KNOWS=0.2,WHO_FORM=ask` | S6 |

- Measure variants, computed from each run's saved event counts with no rerun: the count rule at every threshold 1
  to 12; the threshold **refitted** to the source's mean named (2.47, the 31 Oct review's calibration; linear
  interpolation between the two whole thresholds that bracket 2.47 instead of that review's jitter); the threshold
  **scaled to requests** (7 times the arm's mean year-2 peer requests per learner over `revert_all`'s on the same
  seed, interpolated the same way); and the share rule fitted to 2.47 (`M4N_share_*`'s rule).
- Decomposition of each run's isolates at threshold 7 (exclusive, in this order): **A** friendless; **B** has friends,
  no year-2 peer request reached a friend (B1 never asked anyone in year 2, B2 asked only the teacher or system);
  **C** has friends and at least one peer request, fewer than 7 with every helper (C1 fewer than 7 in all, C2 7 or
  more in all, spread over helpers); **other** (must be 0 without `WHO_KNOWS`). Every isolate is also named by nobody;
  the count of isolates' friends who asked them at least once is reported.
- Data: none.

## 5. Detection floor and positivity

- **Floor 1, the decomposition and thresholds.** A hand-built class (friend lists and events written out; wanted
  counts are literals worked by hand: 19 of 25 isolates at 7, split A 15, B1 1, B2 1, C1 1, C2 1; 17, 17, 23, 25 of 25
  at thresholds 6, 4, 8, 10). The study's counter must give them and must equal the real `patterns.m4_nominations`
  at each threshold. Four planted faults (a strict threshold; isolates read from names given only; helper and asker
  swapped; the friendless test dropped) must each give a wrong count.
- **Floor 2, the refit.** Fifty pairs who ask each other 2, 4, 6, 8 or 10 times: the mean named and isolate share at
  each threshold are known by hand, the refit to a mean of .5 must give an isolate share of .5, and a target above the
  reachable mean must come back as unreachable.
- **Floor 3, the verdict rules.** Synthetic seed tables shaped like the runs (seed SD .022, 12 and 6 seeds) with a
  planted answer for each verdict string of section 7, including a reversal that **raises** isolates (must not be read
  as accounting for anything) and a share of exactly one half (must be not settled).
- **Run checks (every counted run).** The study's count at threshold 7 equals `patterns.py`'s own M4N_isolates
  exactly; the friend lists at the end equal those `build` drew; "other" is 0 without `WHO_KNOWS`. **Control:**
  `revert_C4_ETA0`'s event counts equal `release`'s exactly on S2.
- **Before this file was committed:** the floors were run (53 of 53 checks pass) and the script was tried on two
  uncounted runs of seed 0 (100 learners, which `patterns.py` refuses; then 400 learners). They printed the run checks
  only (all pass); no M4N value from them was read or kept.
- **Positivity:** at least 30 isolates pooled over `release`'s seeds for the decomposition; a positive mean
  difference `release` - `revert_all` for Q2's ratio.
- **Power:** the seed SD is .022 (fast-targets-sd.json). Unpaired, a mean over 12 seeds has SE .006 and over 6 seeds
  .009, so a difference of half the excess over the band (.153 - .10 = .053, half .027) is 3 SE on 6 seeds before
  pairing. No power run was made.

## 6. Measures and analysis

I(a, s): M4N_isolates of arm a on seed s at threshold 7. U = .10, the band's upper edge. t-tests are over seeds, on
paired per-seed quantities, two-sided .05: critical value 2.201 at 12 seeds, 2.571 at 6. Every quantity is signed.

- Q1, on S12: z1(s) = [I(release, s) - I(revert_all, s)] - .5 [I(release, s) - U] (above 0 when the reversal removes
  more than half the excess over the band).
- Q2, on S6, for each of the five constants k: zk(s) = [I(release, s) - I(revert_k, s)] - .5 [I(release, s) -
  I(revert_all, s)]; and the plain difference I(revert_k, s) - I(release, s) for "raises".
- Q3, on S12, `release`: m = mean over seeds of M4N_named_mean at threshold 7; J(s) = the isolate share at the
  refitted threshold. J is unreachable on a seed where threshold 1 names fewer than 2.47.
- D, on S12, `release`: the pooled share of isolates in A, B, C and other, and each seed's.
- WHO_KNOWS, on S6: I(who_tie, s), I(who_ask, s).
- Side effects: the 13 gated fast targets (`checks/fast-targets.yaml`) per arm: mean over the arm's seeds, classed
  against its band with `fast_tier.classify` and the stored seed SD over the square root of the seeds. LEAVES: in band
  or a near miss on `release` (same seeds), a fail in the arm. Reported for every arm; no verdict rests on them.
- Reported beside them per arm: year-2 peer requests per learner (mean, median, share with none), M4N_named_mean,
  named-none and never-named shares, the isolate share at thresholds 1 to 12 and under each variant.
- Reliability: not applicable (counts of simulated events). Held-out statistics: none is read, stored or printed; every
  stored key is checked with `checks/sealed_keys.is_sealed`.

## 7. Verdicts (fixed now)

| condition (signed) | verdict string |
|---|---|
| any floor fails | `FLOOR FAIL: <which>` |
| a run check or the control fails | `RUN CHECK FAIL: <which>` |
| fewer than 30 isolates pooled on `release` | `UNANSWERABLE: too few isolates to decompose` |
| mean I(release) - 2.201 SE <= U | `NOT REPRODUCED: M4N_isolates is not above its band on these seeds` |
| **Q1** t(z1) >= 2.201 and mean I(revert_all) <= U | `Q1 D0064 ACCOUNTS FOR THE EXCESS: reverted whole, M4N_isolates is at or below .10` |
| t(z1) >= 2.201 and mean I(revert_all) > U | `Q1 D0064 ACCOUNTS FOR MOST OF THE EXCESS, NOT ALL` |
| t(z1) <= -2.201 | `Q1 D0064 DOES NOT ACCOUNT FOR MOST OF THE EXCESS` |
| otherwise | `Q1 NOT SETTLED: D0064's share of the excess` |
| **Q2** Q1 is not one of its first two strings | `Q2 NOT ASKED: D0064 does not account for most of the excess` |
| t(zk) >= 2.571 for at least one k, and no k has -2.571 < t(zk) < 2.571 | `Q2 CONSTANTS: <list> undo most of D0064's effect alone` |
| t(zk) <= -2.571 for every k | `Q2 NO SINGLE CONSTANT: none undoes half of D0064's effect alone` |
| otherwise | `Q2 NOT SETTLED: <the constants with -2.571 < t < 2.571>` |
| (added to Q2 for each k whose reversal raises isolates, t >= 2.571) | `; RAISES: <list>` |
| **Q3** 2.0 <= m <= 3.0 | `Q3 ON CALIBRATION: the count rule names the source's number on the release` |
| J unreachable on 6 or more seeds | `Q3 UNREACHABLE: no threshold names 2.47 on the release` |
| mean J + 2.201 SE <= U | `Q3 VOLUME ONLY: at the source's mean named the isolate share is at or below .10` |
| mean J - 2.201 SE > U | `Q3 SHAPE TOO: above .10 even at the source's mean named` |
| otherwise | `Q3 NOT SETTLED: the isolate share at the source's mean named` |
| **D** one of A, B, C holds at least half the pooled isolates and at least half on 10 of 12 seeds | `D MOST ISOLATES: <A friendless / B have friends, no peer request / C asked a friend, under the threshold>` |
| otherwise | `D NO CATEGORY HOLDS HALF` |
| **WHO_KNOWS**, each form: mean I + 2.571 SE <= U and mean I >= .02 | `WHO_KNOWS <form> BRINGS M4N_isolates INTO ITS BAND` |
| mean I - 2.571 SE > U | `WHO_KNOWS <form> LEAVES IT ABOVE` |
| mean I < .02 | `WHO_KNOWS <form> TAKES IT BELOW` |
| otherwise | `WHO_KNOWS <form> NOT SETTLED` |

The answer to "the asking rule or the measure", from Q1 and Q3 (ON CALIBRATION and UNREACHABLE count as SHAPE TOO;
the first two Q1 strings count as "accounts"):

| Q1 | Q3 | verdict string |
|---|---|---|
| accounts | VOLUME ONLY | `BOTH, ONE FACT: D0064 lowered peer requests and the threshold frozen before it no longer names the source's number; refitting M4_C or raising asking is a decision` |
| accounts | SHAPE TOO | `THE ASKING RULE: reverting D0064 clears most of the excess and refitting the threshold does not` |
| does not | VOLUME ONLY | `THE MEASURE: the threshold is off its calibration for a reason other than D0064` |
| does not | SHAPE TOO | `NEITHER: the shape of the help network` |
| either not settled | | `NOT SETTLED` |

## 8. Compute

One job kind: a fast-world `patterns.py` run, 2 min 37 s on one core (measured for `helpday-release-base`, seed 0)
and about 0.5 GB. 24 + 30 + 2 + 12 = 68 runs: 2 h 58 min of processor time, the same wall time on one core
(`run.py run --jobs 1`, the default). On a machine shared four ways the 400-learner trial took 206 s, so
allow up to 4.5 hours of wall time there. Each run is saved as it ends and skipped on a restart. The floors and the
reading take seconds. No full-size run: see the limits below.

## 9. What is returned

`out/runs/<arm>-seed<s>.json` (per run: the 13 fast targets, the event-count summaries, the decomposition, the
threshold sweep; no per-learner row), `out/floor.json`, `out/reading.json` (every quantity of section 6 with its
mean, SE, n and seeds, and the verdict strings).

**Limits, stated before the run.** The fast world has 20 classes of 25; D0071's reading was at full size on an older
base and is not repeated here, so a verdict is about the fast world on today's base. S6 gives each single constant six
seeds. Refitting the threshold to the mean named removes the effect of request volume by construction, so Q3 can only
fail on shape. The five single reversals need not add up: two of the constants act on asking in opposite directions.
Reverting any D0064 constant undoes a joint fit; section 6's side effects show what it costs and nothing here proposes it.

## 10. Ethics and consent

Simulation only, no participants.
