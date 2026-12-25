# Pre-registration: a fix to the help-ask rule that leaves D0064's practice accuracy alone

- **Study id:** `ask-rule`
- **Issue:** none: the next step `model/mechanisms.yaml` names for peer-help-networks, and the remedy
  `experiments/isolates-cause/README.md` says to test
- **Authors and coders:** a maintainer's agent; no coded construct (every statistic is a simulator output or a count)
- **Date written:** 2026-12-25
- **Code:** 9c5cf9b (the release base as `model/world.py` ships it there), plus the switch of section 4, which did not
  exist when this file was committed. This file is committed alone, before the switch, the runner and any run.

## 1. Question

Does a change to the help-ask rule bring peer requests and M4N_isolates (band [.02, .10]) back to where the count
rule was calibrated, without moving practice accuracy and without taking a registry target out of its band; and can
the outcomes tell a change of what the rule reads (a) from a larger `ASK_DT` (b)? Bears on `peer-help-networks` (its
C3 blocker) and `help-seeking-gaming`. This study changes no default, band, target or stored reference. Adopting
either candidate is the maintainer's choice.

## 2. Why it is open, and what each candidate claims

**The rule** (`world.attempt`). A learner who may ask draws once: chance min(1, prop / (1 + exp(-3 (.5 + ASK_DT -
ph)))), and only when ph < .6 + ASK_DT. `ph = judged(p0)` is the learner's own estimate of success on the item with
no help; `p0` includes `ATT_ETA0` (3.4 logits, D0064: how easy the tutor's items are as attempted). `ph` is a local
of the ask block: it sets who asks and nothing else.

**Other readers of the same judged chance, all left alone here:** the rapid-guess rule (`e_rg`, and through it
`v8e2_expectancy` when V8E2 is on); the confidence that scales the correction of a trap error (`conf_fix`, passed to
`correct_error`); `answer_short`'s returned judgement (probes, which never had `ATT_ETA0`). The learner's actual chance
of answering (`p`), what is logged and what is learned are not touched either.

**What is known** (`experiments/isolates-cause/README.md`, fast world, seeds 20-31): release M4N_isolates .161 and
38 peer requests a learner in year 2; with all of D0064's constants put back .031 and 62; `ATT_ETA0` alone put back
.023 and 146; `ASK_DT` alone put back .750 and 5. `checks/fast-targets-sd.json` gives a seed SD of .022. The count
rule's threshold (7 events) was frozen on the volume of the base of 31 Oct 2026, where it named 2.47 helpers on
average, the source's number; that review flags a mean named outside 2.0-3.0.

**Candidate (a): the ask rule reads the judged chance without `ATT_ETA0`, with `ASK_DT` 0.** Claim about learners:
whether a learner feels a need for help follows how the item stands against what they know, as it did before D0064,
and not the 3.4 logits by which the tutor's items are easier as attempted. Support in the record: D0064 calls
`ATT_ETA0` an observation intercept ("the gap is mostly the observation"), and the ask rule, `HELP_PROP` and the
threshold of 7 were all set on a model without it. Against it: `ATT_ETA0` is applied to the real chance of success,
so under (a) a learner deciding whether to ask underrates their chance by up to 3.4 logits while the same learner's
rapid-guess rule and confidence read the full chance: two judgements of one item. No source in `constants.yaml` or
`mechanisms.yaml` speaks to which judgement drives asking; the help-seeking sources there (Wood & Wood 1999: help
after an error .27 for high and .11 for low prior knowledge) fix a rate, not what the rule reads. (a) has no fitted
value.

**Candidate (b): `ASK_DT` alone, larger.** Claim about learners: they ask when they judge themselves likelier to
succeed than D0064 has them, with the midpoint of the rule at a judged chance of .5 + ASK_DT and no asking above .6 +
ASK_DT. At the values below the midpoint is .79, .90 and .96 and the cut-off .89, 1.00 (none) and 1.06 (none): a
learner nearly certain of the answer asks about half as often as their disposition allows. `ASK_DT` has no source
(`constants.yaml`: fitted, "chiefly M4_isolates"), and D0064's fit box was [0, .3], so two of the three values are
outside it. **(b) is a refit**: it moves a fitted constant further to hit the statistic it was fitted to. A pass
for (b) shows that a value exists, not that the rule is right.

**(a) is not (b) at some value: arithmetic, no run.** The two give the same chance of asking only where release
ph - ASK_DT equals the judged chance without the intercept, ph_a. For an attempt that is not yet known (the plain
logistic case) logit(ph) = logit(ph_a) + 3.4 m, where m in [.3, 1] is the learner's calibration (`judged`: .3 + .7
/ (1 + exp(-2 z)), z the learner's standing in the domain). The shift ph - ph_a that one `ASK_DT` would have to equal:

| ph_a | m .383 (z -1) | m .65 (z 0) | m .917 (z +1) |
|---|---|---|---|
| .05 | .11 | .27 | .49 |
| .10 | .19 | .40 | .62 |
| .30 | .31 | .50 | .61 |
| .50 | .29 | .40 | .46 |
| .60 | .25 | .33 | .37 |
| .80 | .14 | .17 | .19 |
| .95 | .04 | .04 | .05 |

It runs from .04 to .62, and it is smaller again where the component is partly known (the known share of the
response does not carry the intercept). No single `ASK_DT` matches it. What differs in behaviour, for a learner at m
.65 (chance of asking as a share of prop): at ph_a .5, (a) .50, release 0, `ASK_DT` .29 0, .40 .50, .46 .54; at ph_a
.9, (a) 0, release 0, .29 0, .40 .43, .46 .48. So (b) below about .33 leaves the middle learner past the cut-off and
changes little, and (b) above it has learners ask at any confidence, which (a) never does.

## 3. Hypotheses

- **H-a.** (a) brings requests and the mean named back to calibration and M4N_isolates into its band, with practice
  accuracy kept and no registry target out.
- **H-b.** Some `ASK_DT` does the same.
- **H-none.** Neither does without a side effect.

**M4N_isolates entering its band is expected** for (a) and for the larger values of (b): any rule that raises
requests enough does it, as `revert_all` did. It is a condition, not support for either mechanism. What can tell them
apart is the side effects: the mean named, help after an error (H1_bottom, H1_top in the registry), the other
registry targets and practice accuracy.

## 4. Design

- **The switch** (to be added after this commit, off by default, byte-identical when off): `ASK_NO_ETA0` in
  `model/world.py`. 1: the ask rule's `ph` is `judged` of the chance computed without `ATT_ETA0` (the same
  expression with the intercept taken off; no draw). Nothing else reads it. With `ATT_ETA0_OBS` 1 the chance has no
  intercept already and the switch does nothing. A new check, `checks/test_ask_no_eta0.py`, in the house style: off
  byte-identical to the code before it, hand-worked chances, planted faults.
- Unit: seed; every arm paired on the same seed. World: the fast world, `OVERRIDE=N_LEARNERS=500` plus the arm's
  settings, `fast_tier.PORTABLE`, `OMP_NUM_THREADS=1`, `patterns.main()` unchanged, as `isolates-cause/run.py` runs it.

| arm | `OVERRIDE` over the fast world |
|---|---|
| `release` | none |
| `a` | `ASK_NO_ETA0=1,ASK_DT=0.0` |
| `b29` | `ASK_DT=0.29` |
| `b40` | `ASK_DT=0.40` |
| `b46` | `ASK_DT=0.46` |

- **The three values of (b), fixed by rule before any run:** the shift in judged success that `ATT_ETA0` makes at the
  rule's old midpoint (ph_a = .5) for a learner one SD below, at, and one SD above the middle of the domain (m .383,
  .65, .917): 1 / (1 + exp(-3.40044 m)) - .5 = .286, .401, .458, rounded to two places. No isolate value was used.
- **Seeds, stage 1:** 2, 3, 4, 5, 6, 8, 9, 10, in that order, all five arms on a seed before the next. Development
  seeds (`fast_tier.SD_SEEDS`). None of 0, 1, 7, 12 or 20-31. Their release values of the fast targets are pooled in
  `checks/fast-targets-sd.json` and their registry rows in `experiments/code-corrections/out/stage1.json`; the author
  has read neither per seed, and every comparison here is paired within the seed. If the time allowed ends first, the
  reading uses the seeds complete in all five arms, and needs at least 6; with fewer the verdict is `NOT RUN TO THE
  REGISTERED MINIMUM`.
- **Stage 2 (full size, registered; run only if time allows):** `N_LEARNERS=1500`, seeds 13, 14, 15, 16, arms
  `release` and each candidate whose stage-1 final string is PASSES or NOT SETTLED. Same reading with t at 3 degrees
  of freedom (3.182) and at least 4 seeds. Until it is run, every result is a fast-world result.
- Data: none.

## 5. Floors, run checks, positivity, power

- **Floor 1, the verdict rules:** synthetic seed tables (seed SD .022 shared within a seed) with a planted answer for
  every string of section 7, including a candidate that lowers requests (must not read as raising them), one that
  takes isolates below the band, and one exactly at an edge.
- **Floor 2, the leave rule:** `experiments/code-corrections/study.py`'s `floor()` (its three plants), and
  `known-reference/run.py`'s plant at 8 seeds with at least 6.
- **Floor 3, held-out refusal:** `isolates-cause/run.py`'s `sealed_equivalent` on this study's record with a planted
  pair count, a planted held-out key and a clean record.
- **Run checks, every counted run:** the isolate share counted here at threshold 7 equals `patterns.py`'s
  M4N_isolates; friend lists and classes are those `build` drew; the record passes the held-out refusal;
  `N_LEARNERS` is as registered. **Controls:** `release` must read `ASK_NO_ETA0` 0 and `ASK_DT` .220698; arm `a`'s
  event digest must differ from `release`'s on every seed (the switch does something).
- After a `FLOOR FAIL` or `RUN CHECK FAIL` nothing below it is printed or written.
- **Positivity:** none needed (no ratio).
- **Power.** Seed SD of M4N_isolates .022: a mean over 8 seeds has SE about .008, so the interval is about +-.018
  (t 2.365). A candidate whose true share is between about .02 and .08 can read "in band"; one within .018 above .10
  reads NOT SETTLED. The SDs of requests, practice accuracy and the paired differences are not known before the
  run; no power run was made. Eight seeds cannot show a registry target stays put, only that it is not seen to leave.

## 6. Measures

All from the main world of each run; only counts and means leave the process.

- **M4N_isolates** (threshold 7, `patterns.py`'s own) and **mean named** at 7 (`M4N_named_mean`).
- **Peer requests:** year-2 help events that reached a classmate, per learner (`isolates-cause`'s `requests_mean`).
  Also the share of logged year-2 attempts with any request (`ask` > 0).
- **Practice accuracy and first-attempt accuracy.** D0064's fit harness is not in this repository; its record gives
  only the names, the bands ([.742, .870] and [.605, .656], ranges of three tutor-log corpora) and the candidate's
  values (.789 and .576 on its fresh seeds, on the base of 5 Dec). Here: practice accuracy is the mean of the log's
  `correct` over every logged attempt; first-attempt accuracy is that mean over each learner's first logged attempt
  at each logged item. Before any candidate run these two are read once on `release`, seed 0, 500 learners (not
  counted). If either is more than .03 from D0064's value, both are reported as "this study's definition" and the
  practice verdict falls back to the paired rule in section 7.
- **The 13 gated fast targets** (`fast_tier.fast_keys()`): the mean of each arm against its band.
- **Registry targets:** every key of `targets.current()` that is not held out, judged candidate against `release`
  by `experiments/code-corrections/study.py`'s `judge` (the method `known-reference/run.py` uses): a target LEAVES
  when the release mean is not OUT, the candidate's is OUT, the move is away from the band and |t| >= 2; at least
  6 paired seeds, else lost.
- **Held out, never read, printed or stored:** every key `checks/sealed-keys.json` lists (`sealed_keys.is_sealed`),
  and anything they can be worked out from: the count of distinct asker-helper pairs under any name, and anything at
  threshold 1. No sweep over thresholds is stored: only threshold 7. The record is refused before it is saved and
  again when read.

## 7. Verdicts (fixed now)

t over seeds, two-sided .05: tc = 2.365 at 8 seeds (2.447 at 7, 2.571 at 6). m, SE: mean and standard error over
seeds; d: the mean paired difference candidate - release. For each candidate c in a, b29, b40, b46:

| reading | condition (signed) | string |
|---|---|---|
| isolates | m < .02 | `<c> ISOLATES BELOW THE BAND` |
| | else m + tc SE <= .10 | `<c> ISOLATES IN BAND (expected where requests rise; not support for the mechanism)` |
| | m - tc SE > .10 | `<c> ISOLATES STILL ABOVE` |
| | otherwise | `<c> ISOLATES NOT SETTLED` |
| requests | t(d) >= tc | `<c> RAISES PEER REQUESTS` |
| | t(d) <= -tc | `<c> LOWERS PEER REQUESTS` |
| | otherwise | `<c> PEER REQUESTS NOT SHOWN TO MOVE` |
| calibration | mean named at 7 inside 2.0-3.0 | `<c> ON CALIBRATION` |
| | otherwise | `<c> OFF CALIBRATION` |
| practice | practice accuracy m - tc SE >= .742 and m + tc SE <= .870, and first attempts d - tc SE(d) >= -.01 | `<c> KEEPS PRACTICE ACCURACY` |
| | practice accuracy m + tc SE < .742 or m - tc SE > .870, or first attempts d + tc SE(d) < -.01 | `<c> MOVES PRACTICE ACCURACY` |
| | otherwise | `<c> PRACTICE ACCURACY NOT SETTLED` |
| practice, fall-back (definition not reproduced, section 6, or release itself not inside [.742, .870] by the first row's rule) | both accuracies: abs(d) + tc SE(d) <= .01 | `<c> KEEPS PRACTICE ACCURACY (paired, this study's definition)` |
| | either: abs(d) - tc SE(d) > .01 | `<c> MOVES PRACTICE ACCURACY (paired, this study's definition)` |
| | otherwise | `<c> PRACTICE ACCURACY NOT SETTLED` |
| registry | as `known-reference/run.py` | `<c> TAKES TARGETS OUT OF BAND: refit the settings they depend on` / `<c> NOT SETTLED: a target could not be read` / `<c> KEEPS THE BAND SET: no registry target leaves its band` |

Reported beside them, no verdict: every number above per arm; the fast targets whose arm mean is outside its band;
the registry targets that enter, move or are lost; H1_bottom and H1_top; M4N_isolates is itself a registry target
and can only enter.

**Final, per candidate** (first row that applies):

| condition | string |
|---|---|
| ISOLATES IN BAND, RAISES PEER REQUESTS, ON CALIBRATION, KEEPS PRACTICE ACCURACY (either form), KEEPS THE BAND SET | `<c> PASSES` |
| any of: ISOLATES STILL ABOVE, ISOLATES BELOW THE BAND, LOWERS PEER REQUESTS, OFF CALIBRATION, MOVES PRACTICE ACCURACY, TAKES TARGETS OUT OF BAND | `<c> FAILS: <those strings' tails, in this order>` |
| otherwise | `<c> NOT SETTLED` |

**Overall** (first row that applies):

| condition | string |
|---|---|
| floor or run check fails | `FLOOR FAIL: <...>` / `RUN CHECK FAIL: <...>` |
| fewer than 6 complete seeds | `NOT RUN TO THE REGISTERED MINIMUM` |
| a PASSES and no b PASSES | `ONLY THE RULE WITHOUT ATT_ETA0 PASSES` |
| a PASSES and a b PASSES | `BOTH PASS: these outcomes do not tell the rule without ATT_ETA0 from a larger ASK_DT` |
| a b PASSES and a does not | `ONLY A LARGER ASK_DT PASSES: a refit with no source` |
| every candidate FAILS | `NO CANDIDATE PASSES` |
| otherwise | `NOT SETTLED` |

A pass is a fast-world result on development seeds. It is not a default change, and it is not evidence that
learners judge their need for help either way: both candidates were built to raise requests.

## 8. What is not covered

Full size until stage 2 is run. Any base but this commit's. Whether 7 events is the right meaning of a nomination.
`HELP_PROP`, `PEER_SHARE` and the friend lists, which are left as they are. A joint refit of `ASK_DT` with (a) on.
The known-answer battery (B2, DC-SP, the testing effect, worked examples), which D0064 guarded and this study does
not rerun. The held-out statistics, which a change to asking may move and which only the programme's stage 5 reads.
