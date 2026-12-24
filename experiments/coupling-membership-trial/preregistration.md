# Pre-registration: a statistic that tells coupling from a matched common cause (the membership trial)

- **Study id:** `coupling-membership-trial`
- **Issue:** #11 (the simulator says skills help each other grow; no statistic it uses tells that from learners
  differing in general ability)
- **Authors and coders:** a maintainer's agent; no coded construct (every statistic is a simulator output)
- **Date written:** 2026-12-24

## 1. Question

Is there a statistic, computable from observed answers, that reads differently in the simulator's coupled world
(`coupling` in `model/mechanisms.yaml`: M, C_COUPLING, limit L = k_tilde + M theta) than in a world with no
skill-to-skill influence whose common cause has been raised until its cross-sectional correlations between subjects
match the coupled world's? A pass is the statistic the entry's `next_step` asks for before C3; it is not C3 itself (no
constant is fitted here).

## 2. Why it is open

- Cross-sectional correlations cannot do it: mutualism and one factor give the same covariance (van der Maas et al.
  2006, the entry's first source), and in this simulator the shared term of k_tilde carries the cross-subject
  correlation with or without growth coupling (the entry's common-cause rival, `repo_evidence`).
- `model/rival_coupling_cc.py` (factorial result in its docstring) tried two statistics. Practising one skill and
  reading one untaught neighbour moved the neighbour by -0.003 SD between coupling and none (10 worlds): one link is
  .067 of the practised skill's change. A random-intercept cross-lagged panel on observed scores read about .38 with or
  without coupling. `model/near_transfer.py` says in its docstring that its ratio is above 0 with no coupling, because
  the practised skill is part of the task read.
- What coupling predicts and a common cause does not, worked out from `world.py`:
  1. Under coupling the ceiling of skill k moves with the level of skill j: dL_k / dtheta_j = M_kj. Under any common
     cause it is 0: L_k = k_tilde_k is fixed at build, however strongly it loads on the shared factor. Raising the
     shared loading changes the covariance of the ceilings, never this derivative.
  2. The ceiling enters growth three ways: the lesson's gain G_LESSON rate (L_k - theta_k) / mean L_k (headroom times
     prep), each attempt's gain times (1 - theta_k / L_k), and the daily R_INTRINSIC theta_k (1 - theta_k / L_k). So a
     change dL_k raises the lesson gain by the share dL_k / (L_k - theta_k) and a practice gain by
     theta_k dL_k / (L_k (L_k - theta_k)).
  3. One link is small, but the links from a whole subject add: dL_k = M_k,subject x (change in the subject's summed
     theta). Omega gives the size a contrast: science q0-2 are members of maths (.5) and history q0-2 of verbal (.6),
     so their link to each maths (verbal) skill is .0362 (.0425) against .0050 for science or history q3-5. The same
     push on maths moves a member's ceiling about 7 times as far as a non-member's in the same subject.
  4. Only a change in theta_j that the learner's own factor did not cause can show the derivative. In a log, a
     learner's level in j carries the common cause; assigned extra practice does not.
  5. Lessons read M a second way: `anchor_strength` (encoding of a lesson rises with the recent level of linked
     skills). That is also one skill helping another, it is not the ceiling term, and `ABL_GROWTH_COUP 1` leaves it on.
- On answers the sign is not fixed by the equations. A response is known(theta / L) (1 - SLIP) + (1 - known) x
  logistic(1.6 log theta - difficulty + ...). A higher ceiling raises theta (more right) and lowers theta / L (fewer
  in the known state). `rival_coupling_cc` saw the second reverse a sign on observed scores.
- Confounds considered, and what the design does with each:
  - shared lesson: every subject's skill q is taught on the same school day, so the lesson day is the same for the
    science and the history members and drops out of their difference;
  - shared occasion: a learner's day state and engagement act on every subject that day; both groups get the same
    number of extra attempts on the same days, in different subjects, so time, fatigue and day effects are equal;
  - learning rate and capacity: learner-level, so they drop out of a within-learner difference of two scores, and
    random assignment balances what is left;
  - subject motivation (value, self-concept, their internal/external comparison): extra maths practice may move
    beliefs about other subjects. If it moves science and history differently, the common-cause arms and the
    non-member outcome will show it (section 6);
  - classmates: friends in the other group can explain; this dilutes the contrast and is the same in every arm.
- What would change the model: nothing directly. A statistic that separates gives C_COUPLING a fitting rule to be
  written; one that does not says the ceiling term cannot be identified by a design of this kind.

Read before this file was written (design reads, seed 16 only, the coupled base; no reading of any outcome below):
one world with 6 extra attempts on 3 school days in 5 on the taught skills of maths (one random half) or verbal (the
other): the practised subject led by about .24 theta on each taught skill at day 135; science members had mean theta
.85-1.02 and mean L 1.46 at day 135; M entries as in point 3. The dose below is larger than that one and its lead was
not read. Two smoke runs (seed 16; N 100 on PLANT4, N 1,500 on COUPLED) printed only the output's keys and whether
its numbers were finite. Seed 16 is not used again.

## 3. Hypotheses and rivals

- Current form (COUPLED): the release base. Predicts T (section 6) different from 0. Its sign on answers is not
  predicted by the equations; my call is positive with chance .55. On latent theta the member contrast is predicted
  positive (chance .85) and on theta / L negative (chance .6).
- Rival (MATCHED): no skill-to-skill route at all (`ABL_GROWTH_COUP=1,ABL_ANCHOR=1`), with CEIL_B and CEIL_H multiplied
  by c so that the mean correlation between subjects' scores equals the coupled world's (rule in section 4). Predicts
  T = 0 and B = 0.
- COMMON: the same with c = 1 (the unmatched common cause). Predicts 0.
- ANCHOR_ONLY (`ABL_GROWTH_COUP=1`): the registry's coupling-off arm; lessons still read M. GROWTH_ONLY
  (`ABL_ANCHOR=1`): the ceiling term alone. These say which route a reading comes from.
- Q1 (is the default rejected against the family?) is not asked: no data is read. Q2 likewise. The question is
  whether the two worlds can be told apart at all, and by which statistic.
- Calls made now (chance each is right): T separates, either sign (.5); T does not separate at this size (.3); a
  common-cause world reads an effect (.1); floor fail (.1); given T separates, feasible as a trial (.2); the ceiling
  term seen on its own (.35); B separates (.35).

## 4. Design

- Unit of assignment: the learner, at random within a world (stream [seed, 5610]), two groups of 750. Group 0 makes 8
  extra attempts in maths, group 1 makes 8 in verbal, one on each of the subject's eight skills, after the day's own
  events on each of school days 0-134 (1,080 attempts). No untreated group: the two groups are each other's control,
  with the same load. The dose is large on purpose (about a homework sheet a day for three terms, ahead of the
  curriculum): the question is whether the statistic can separate at all.
- Sittings (a copy of the world sits fixed forms and is thrown away): start of school day 135 and of day 180. Forms
  and items are in `trial.py`'s docstring. Constructed response, fresh-item table.
- Arms, as `OVERRIDE=` strings on the release base (world.py's defaults):
  - COUPLED: (none)
  - ANCHOR_ONLY: `ABL_GROWTH_COUP=1`
  - GROWTH_ONLY: `ABL_ANCHOR=1`
  - COMMON: `ABL_GROWTH_COUP=1,ABL_ANCHOR=1`
  - MATCHED: `ABL_GROWTH_COUP=1,ABL_ANCHOR=1,CEIL_B=<.25 c>,CEIL_H=<.15 c>`
  - PLANT1, PLANT4: MATCHED with the member links planted at 1 and 4 times the model's (section 5)
- The matching rule for c (run before the study seeds, on seeds 14 and 15, worlds stopped at day 135). R is the mean
  of the six correlations among the four taught subjects' 40-item scores on q0-2, computed within group and averaged
  over the two groups and the two seeds. R is read in COUPLED and in COMMON at c = 1.0, 1.25, 1.5; a line is fitted to
  the three; c is where the line meets COUPLED's R, clipped to [0.5, 2] and rounded to 3 places. A check run at that c
  must give |R - R_COUPLED| <= .01; if not, one secant step and a second check. If it still misses, the arm is run at
  the last c and the README says the rival is not matched. If c comes out as 1.0 the MATCHED and COMMON runs are the
  same worlds; both names are kept. Only the correlation is matched; mean scores are reported beside it.
- Seeds: development seeds only (`fast_tier.SD_SEEDS`, 0-16 without 12). Tier 1: seeds 0 and 1. Tier 2: seeds 2-9. The
  verdict is read once, on seeds 0-9 together (10 worlds, 15,000 learners an arm). Seeds 14, 15: matching only.
  Seed 16: the design reads above. Seeds 10, 11, 13: not used.
- Tier 1 decides nothing but whether to go on: every run finishes, every number is finite, and the manipulation check
  (section 5) holds. Its per-seed readings are written to `out/tier1.json` and are part of the pooled result.
- Data: none.

## 5. Detection floor and positivity

- **Floor:** in the MATCHED world the ceiling is replaced by k_tilde + theta P^T, where P holds only the member
  links, at mult times the excess of the model's member link over a non-member's (science q0-2 with each maths skill
  mult x (.0362 - .0050); history q0-2 with each verbal skill mult x (.0425 - .0050); symmetric). mult 1 is the size
  the two forms disagree by on these pairs; mult 4 is the instrument check. The floor passes when PLANT4 minus
  MATCHED, paired by seed, has a 95% interval that excludes 0. PLANT1 is reported: it is the ceiling route at the
  model's own size without anything else M does.
- **Positivity (manipulation check):** in every COUPLED world at day 135 the mean summed theta of the practised
  subject leads the other group's by at least 0.5, for maths and for verbal. Otherwise UNANSWERABLE.
- **Power:** not run beforehand. 15,000 learners an arm; a 60-item score's profile difference has an SD near .15, so
  the pooled standard error of T is expected near .003 of a score point. Whether the effect is larger than that is the
  question.

## 6. Measures and analysis

Code: `trial.py` (runs), `stats.py` (arithmetic, tested on toy arrays by `test_stats.py`).

- Y = share right on the science members (q0-2, 60 items) minus share right on the history members (q0-2, 60 items).
- **T (primary; a randomised design):** mean Y in the maths group minus mean Y in the verbal group, at day 135, in
  score points. Coupling's ceiling route raises science members' ceilings in the maths group and history members' in
  the verbal group, so both halves push the same way. Positive = the member of the practised subject scores higher.
- **B (secondary; computable from an ordinary log if it holds skill tags):** D = share right on maths q0-2 minus on
  verbal q0-2 (60 items each, day 135); B is the slope of Y on D with each centred within its group. It asks whether
  learners who are ahead in maths relative to verbal are ahead on the maths-linked science skills relative to the
  verbal-linked history skills. It is a cross-sectional profile: it is protected against one general factor and
  against factors that load on whole subjects, not against a factor shaped like Omega's memberships.
- **Negative controls:** (1) COMMON and MATCHED, where no skill can help another: T and B must read 0. (2) T_non and
  B_non: the same statistics with Y read on science q3 minus history q3 at day 180. Those skills are taught after the
  extra practice ends and are not members, so their link is a seventh of a member's. (3) MATCHED is the planted
  link's size 0.
- Reported, not counted: T on the members again at day 180; T on latent log theta, theta / L and log L; mean scores;
  T in units of a member score's SD; the lead in the practised subject.
- Pooling: each statistic is the plain mean of the per-seed values. A single arm's standard error is the larger of
  the within-seed one (root of the summed squared per-seed errors, over the number of seeds) and the between-seed one
  (SD over seeds / root of the number of seeds). A contrast between two arms is the mean of the per-seed differences
  (the arms share learners, assignment and test draws), with the standard error from the spread of those differences.
  Every interval is the estimate +- t(.975, seeds - 1) x SE (2.262 for 10 seeds).
- Reliability: 60-item fixed forms; the per-learner noise is in each standard error. No grader.
- N80: learners a two-group trial would need for 80% power at two-sided .05 to see COUPLED's T against 0:
  1,500 x (2.8016 x se_1 / T)^2, se_1 the root mean square of the per-seed standard errors.
- Direction: the contrasts are signed, and each sign has its own verdict string.

## 7. Verdicts (fixed now)

Read once on seeds 0-9, for T and separately for B, in this order; the first line that applies ends the list unless
it starts with SEPARATES, after which the three further lines are read (the last for T only).

| condition (signed) | verdict string |
|---|---|
| manipulation check fails in a COUPLED world | `UNANSWERABLE: THE EXTRA PRACTICE DID NOT RAISE THE PRACTISED SUBJECT` |
| PLANT4 - MATCHED interval includes 0 | `FLOOR FAIL: A PLANTED LINK FOUR TIMES THE MODEL'S IS NOT SEEN` |
| MATCHED or COMMON: interval excludes 0 and the reading is over a quarter of COUPLED's in size | `DOES NOT SEPARATE: THE STATISTIC READS AN EFFECT IN A COMMON-CAUSE WORLD` |
| COUPLED - MATCHED lower end > 0 | `SEPARATES: THE COUPLED WORLD READS HIGHER THAN THE MATCHED COMMON CAUSE` |
| COUPLED - MATCHED upper end < 0 | `SEPARATES: THE COUPLED WORLD READS LOWER THAN THE MATCHED COMMON CAUSE` |
| otherwise | `DOES NOT SEPARATE AT THIS SIZE` |
| then: COUPLED - ANCHOR_ONLY interval excludes 0 | `THE CEILING TERM IS SEEN ON ITS OWN` |
| otherwise | `THE CEILING TERM IS NOT SEEN ON ITS OWN` |
| then: COUPLED's non-member reading excludes 0 and is at least half the member reading in size | `NON-MEMBER CONTROL MOVES TOO` |
| otherwise | `NON-MEMBER CONTROL CLEAN` |
| then (T only): N80 <= 3,000 | `FEASIBLE AS A TRIAL` |
| otherwise | `NOT FEASIBLE AS A TRIAL AT THIS DOSE` |

3,000 is a judgement: several times the largest tutoring trial the entry cites (375 pupils), and still a trial one
district could run.

## 8. Compute

One world to day 180 at N 1,500: 53 s of processor time, 77 s of wall time on the shared machine under load (measured
on seed 16; peak memory not measured, the run fitted). Matching: about 12 worlds to day 135. Study: 7 arms x 10 seeds =
70 worlds (60 if c = 1). About 100 processor-minutes, two processes at once, inside the 2 hours allowed. A restart
skips finished runs.

## 9. What is returned

`out/match.json` (c, R per arm), `out/runs/<ARM>-s<seed>.json` (per world: each statistic with its standard error,
group means, latent contrasts; no per-learner row), `out/tier1.json`, `out/result.json` (per arm and contrast: value,
interval, seeds, per-seed values; the verdict strings), `README.md`.

## 10. Ethics and consent

Simulation only, no participants.
