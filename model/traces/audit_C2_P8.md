# Fresh-eyes audit, levels 1-4: C2 (IAFM_delta_positive) and P8_pre_post_dis (flight 1 pre-flight stage-A misses)

Written 5 Nov 2026 by an agent with no part in the flight 1 pre-flight, the iAFM harness or the P8 work (PROCESS 28,
). Read: CLAUDE.md; PLAYBOOK §1, §4.4, §5e; decisions; `reviews/2026-11-05-flight1-
preflight.md` and `out/flight1-go-stageA.md`; `iafm.py` and `out/audit/iafm-floor.json`; C1/C2 in
`reviews/2026-11-05-firm-target-candidates.md`; `traces/audit_AT4_P8.md`; the `IAFM_delta_positive` and `P8_pre_post`
records in `targets.yaml`; `reviews/2026-11-05-blind-band-P8.yaml`; `world.attempt`, `world.school_day`,
`world.lessons`, `world.decay_to`, `world.choose`, `world.test_score`, `patterns.main`; `target_registry.py` and its
diffs. Nothing under any of the programme's private research folders was opened; no corpus; no source paper was re-read (I have
seen model values, so I may not re-derive a band). Spent seed 0 only, one core. Nothing was tuned; no scored result
changed.

Script `traces/audit_C2_P8.py`: `--planted` (level 3) and `--world <tag>` (a light run of the main world, as
`patterns.main` changes `w`, with `W.attempt` instrumented to record each logged short-item answer's theta/L before and
after the attempt). Outputs `traces/audit_C2_P8/{base,gprac3x}-seed0.json`, `planted.json`. The light run reproduces the
scored base on seed 0 (its own draws differ from the full run's harness calls): IAFM_delta [sealed] (scored [sealed]),
P8_pre_post_dis [sealed] (scored [sealed]).

The misses (stage A, pooled seeds 0-4): C2 dir [sealed] (f1; base [sealed]), SD [sealed], against [[sealed], inf). P8_pre_post_dis [sealed]
(f1; base .973) against [.872, .922].

## Level 1: target

**Rule (written first).** The band must be the source's estimand: same opportunity definition, success rule, statistic
(the iAFM fixed slope on log odds), aggregation over datasets, age, and the same conditions between opportunities
(instruction, spacing). A clause's band must test what the clause says, and a key may be no firmer than the clause it
tests. Any difference is converted by a stated rule or declared, and its direction recorded.

**C2: fails at level 1, at the band derivation (the dir key tests a size floor).**
- Checked and matching: one logged answer is one item and one attempt (the simulator has no within-item retries), so
  a row is the source's first attempt at a step; success = correct and `help == 0`, as the source's no-hint rule
  (hint asked before answering is help 1, bottom-out and gaming help 2); the statistic is iAFM's fixed delta on log odds
  (`fit_iafm`); the key is a mean over four domain fits as the source's is a mean over 27 datasets (domains .037-.055,
  none near .08). The 9-opportunity cap is generous to the model: the source fits every opportunity, and the
  20-opportunity fit reads lower (.030), the learning curve being concave.
- Between opportunities the model adds nothing: the change in theta/L between a learner's consecutive opportunities,
  outside the attempt itself, is 0.3-1.1% of the attempt's own gain (.00002-.00007 against .0061-.0067 per
  opportunity); opportunities are .54 days apart on average, 53% on the same day. No lesson, forgetting or spacing
  sits inside the window. Whether the source's datasets have classroom instruction between opportunities is not stated
  (record: "timing relative to practice is not given"). If they do, the source's delta is inflated relative to a
  pure-practice estimand, a declared difference that would need a source to size it.
- Response format is not the cause: 58% of the harness's rows are multiple choice with a .25 floor, but the CR-only fit
  reads *lower* (.036) than the MC-only fit (.050).
- The source's mastery-based attrition (C2's own risk note) biases its delta down, so matching it would widen the miss.
- **The band.** The clause graded firm is "the rate per opportunity is positive". The key's band is [.08, inf), the
  pooled-age CI's lower edge, i.e. one side of the size clause, which both graders graded **soft** for AGE (elementary
  to college pooled; median .09). So the counted key applies a soft clause's bound at the strength of a firm one. The
  model's rate is positive by any null-world standard: .041-.049 on all ten stage-A runs, against the floor's
  no-learning world F4 at .0001 (max .002 over ten seeds). On the clause as written C2 passes; on its band it fails.
  C1's dir key has the same construction (its band ends at the CI's upper edge .718, not at mastery 1.386), and passes.
- **Fix (staged, `targets.STAGED_AUDIT_C2P8`, not applied; the role and band are the main session's and a blind
  agent's, because I have read the values).** (a) A blind re-deriver sets both iAFM dir bands from the null, not from
  the size CI: the edge is the smallest value the detection floor's null worlds cannot reach (for C2, F4's spread; for
  C1, mastery), written before reading any model value. Do it for C1 and C2 together so it cannot be read as a rescue
  of C2. (b) The size clause stays a fit band; it also gets an age task: re-derive [.08, .22] on the upper-elementary
  datasets of SI Table S1 (the model's ages are 8.5-10.5). Until (a) is done the C2 dir result should be reported as
  "fails a size floor", not "learning rate not positive".
- **What survives the fix is real.** The model's rate is about a third of the source mean and below the pooled CI;
  that is the size clause, a fit band, and levels 2-4 below are clean for it. A diagnostic arm (not a candidate) with
  G_PRACTICE tripled (.04 to .12) reads .079: the gap is the attempt's own gain, which is level 5/6.

**P8_pre_post_dis: clean at level [sealed]** NWEA MAP fall-spring alternate-form r, grades 3-8, disattenuated per grade by the
blind re-deriver.
- Interval: the model's pre and post are 180 school days apart (day 180 after the summer, end of year 2); MAP's
  fall and spring windows are closer (about seven months, typically fewer school days). A longer interval should lower
  r, so matching it would raise the model's value: the mismatch favours the model.
- Grade: the model's ages are 8.5-10.5, grades 3-5. On those rows alone the blind band is [.890, .922]; the model (.959)
  is still above it.
- Content and instruction: the model's year contains four lessons on new components plus daily practice, and its post
  test covers components 0-7 against the pre test's 0-4 (MAP keeps one blueprint). Different content lowers r, so it
  also favours the model. The model does not lack instruction time: its latent year-2 gain on components 0-4 is .35 SD
  of the pre level in mean and .67 SD in spread.
- The residual mismatch the earlier audit declared (MAP's r carries occasion error that marginal reliability does not
  remove; the model has none) makes the miss, if anything, an understatement.

## Level 2: harness

**Rule (written first).** The key must compute on the simulator's log what the record says: rows, ordering, the
opportunity counter and what falls between counted opportunities, success, sample and time points. Planted values
must be recovered in the log's shape.

**C2: clean.** `prepare` reads only the main world's log (branches deep-copy the log lists, so a branch's answers
never reach it, and `patterns.py` calls `W.attempt` only on branches). The log is appended in
time order and `argsort(kind="stable")` keeps attempt order within each learner-component pair, so T is the count of
earlier answers. Composites (comp -1) are dropped as rows and opportunities, but they teach their components; that gain
lands in the between-opportunity change above, which is nil, so including or excluding it cannot move delta. Lesson
gains are excluded exactly as a tutor log would exclude them: a component's lesson falls on its first day, before its
first logged answer (T = 0 is after instruction, as in the source). The light run's attempt-by-attempt record agrees
with the fit: own gain .0065 theta/L per opportunity times an empirical link of 4.3-4.7 logits per unit theta/L gives
.026-.031, of the same order as the fitted .044 (the rest is item memory and familiarity, which also rise with T).

**P8: clean** (the level-2 reliability miss was fixed by HARNESS_P8REL). The light run reproduces the key
(.966 against .972 scored); `parallel_rel` draws on its own stream at both points.

## Level 3: arithmetic

**Rule (written first).** Recompute each statistic on planted cases with a known answer near the observed value, and
each printed margin from unrounded values.

**C2: clean.** The floor's planted .05 world reads .052 (ten seeds, .038-.066); this audit's planted .03, .05, .08
read .028, .048, .077 (three seeds each). Recovery near .05 is unbiased to about .002, while the model sits .033 under
the edge; the per-seed spread in synthetic worlds (about .01, from the planted KC slopes) is larger than the model's
between-seed SD (.002), which only makes the GO margin (-19.3 SD) look sharper, not the miss less real.
**P8: clean.** f1 seed 0: .831 / sqrt(.829 x .887) = .969, as printed. Margin (.959 - .922) / .009 = 4.0 SD, as printed.

## Level 4: code

**Rule (written first).** For each switch in the candidate, establish whether it changes what the keys read
(definition, rows, timing, observation model); compare arms that differ only in it.

**Clean for both.** HARNESS_1101/1101B/1104 act on other keys or on branches; HARNESS_P8REL and HARNESS_IAFM read
branches with their own streams or the finished log, so neither changes a draw. `apply_staged()` changes bands, not
keys. The value stack moves C2 only from [sealed] to [sealed] and P8_pre_post_dis from [sealed] to [sealed]. Both misses are the base
model's.

## Shared cause? Tested, mostly not

If learners gained too little per opportunity and so changed too little across a year, raising the per-attempt gain
would bring both into band. The G_PRACTICE x3 diagnostic arm (seed 0, not a candidate) raises C2 to .079 but lowers
P8_pre_post_dis only from [sealed] to [sealed], still above [sealed]. The year's change is not small (gain SD .67 of the pre SD in
base, 1.15 in the arm); what keeps r high is that gains are nearly proportional to level: latent r(pre, gain) is +.81
(base) and +.84 (arm). P8's driver is the fan spread (gains scale with a stable rate and prior level), not the size of
the per-opportunity gain. The two misses share the gain mechanism only weakly.

## Verdicts

- **C2: fails at level 1** (band derivation): the counted dir key's band [.08, inf) is the soft size clause's lower
  bound, not a direction test; the model's rate (.047) is positive against a null world at .0001. Staged fix above. The
  size shortfall (a third of the source mean) is clean at levels 2-4 and goes to triage as a fit band (level 5/6:
  the attempt's own gain).
- **P8_pre_post_dis: levels 1-4 clean.** Form triage is authorised (items.py `audit:` this file). First suspects:
  gains proportional to level (r(pre, gain) +.81) and no occasion error.

## The two ratchet changes in target_registry.py

The safeguard's intent: an assumption or grade must predate the outcome.
- **(a) names-only `out/flight1-gated-rows.json` excluded from git's "first outcome": UPHOLD.** The file holds the cone,
  subsystems and key-to-owner lists and no number (checked: no numeric token), and was committed at 10:23, before the
  first run output (10:38). Counting it would date a "read" before any value existed. Guard to add: `score_flight1
  --gated --write` (or `--check`) should refuse a NAME_MAPS file that carries a numeric value, so the exclusion cannot
  later hide one.
- **(b) a staged target first read by its adopting registration needs no blind re-grade: UPHOLD for C1/C2, REVISE the
  rule.** For these keys the order holds: blind grades committed 01:05-01:07, the reliability assumption recorded 03:20,
  the registration committed 10:26, the first output 10:38. But `active_in_registration` checks only that some
  `reviews/*.md` named in free-text `active_in` was committed before the read. Revise to also require (1) that the
  registration file at that first commit names the key, and (2) that every clause grade's file (`graded_by`) and every
  assumption's `recorded` time predate the first read, so the exemption cannot cover a grade written after the read.
  (`target_grades.graded_after_first_read` covers part of this today only because `first_model_read` is unset, which
  forces a blind pair.)

Bears on: flight-1, C2, P8_pre_post
