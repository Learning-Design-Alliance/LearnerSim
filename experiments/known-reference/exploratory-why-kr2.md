## Exploratory: why T under KR2 is large, and why its control moves

Run after part A's result was read. Not in the plan or its amendments; it changes no verdict and no default.
`why_kr2.py` (rules and predicted sizes in its docstring, committed before the run), `out/exploratory-why-kr2.json`,
`out/why-kr2/`. Seeds 0 to 5, 1,500 learners, five worlds a seed that share learners, groups and test draws: the release
with the trial's practice (B, equal to the trial's COUPLED run, asserted), KNOWN_REF 2 with it (K, equal to part A's
run, asserted), each with no practice at all (the twins), and N: the practice with knowing read against a reference no
learner can move, k_tilde times the twin cohort's summed L over summed k_tilde for that skill and school day ("the
norm"). Numbers are means over the six seeds with the standard error between seeds.

**What was found.**

| read | size | rule |
|---|---|---|
| The year grown under KR2, against the release's year, both read under KR2 at day 135 | T +.056 against +.026: +.031 (.003), six seeds of six | found |
| The same with only theta exchanged between the two worlds | +.031 (.003) either way | found: theta carries all of it |
| A ratio for each skill against one scalar (the readout check's form) | -.0001 (.0002) | not a cause |
| KR2's reference against the norm, at the sitting | +.004 (.0005) | under the .005 set; not 0 |
| A year under KR2 against a year under the norm | T +.056 against +.052: +.005 (.002) | not found |
| Score per unit of contrast in log theta | .29 to .32 in every arm and read near this level | |
| The KR2 year read against k_tilde | .53 of its T (the rule set: under half) | not found, by a little |

So T is twice the readout check's because the contrast in theta is twice as large (+.176 against +.089 in log theta)
and the sitting reads it at the same slope. The readout check changed the sitting only. With the reference changed all
year, growth changes too: a right answer in practice earns more than a wrong one, and the level of knowing also sets
load and the subject's expectancy. Which of those carries it was not separated.

**Who carries the contrast (against the twin with no practice, day 135).**

| arm | treated group: member log theta | untreated: member log theta | treated: member score | untreated: member score |
|---|---|---|---|---|
| release | +.056 | +.013 | -.011 | .000 |
| KR2 | +.064 | -.021 | +.003 (.001) | -.025 (.002), below 0 in six of six |
| norm | +.097 | +.015 | +.030 (.001) | +.005 (.001) |

Under KR2 the practice lifts every learner's reference for a member skill by 8 to 9% (2% for q3). The untreated group
has not changed, counts as knowing less, answers worse and then learns less. Nine tenths of KR2's T is the untreated
group falling; the treated group's score hardly moves. Amendment 2 was right that the shift is common to the groups
and nearly cancels in T (+.004). It did not foresee the size of T (growth) or how much of it sits on the untreated.
The rules written for this (U2, U4) compared T and a quarter of the contrast and did not flag it; the twin table does.
That reading is after the fact.

**The control.** T_non is +.016 (.002) under KR2 and +.017 under the norm, so the reference does not make it. It is a
contrast in q3's theta (+.045 in log theta at day 180, read at 1.07 times the members' slope), carried by theta alone in
the exchange. q3's limit is 3% higher in the treated group, through its own subject's member skills (q3 is tied to
maths and to verbal alike, so those cancel). q3 is in the same subject as the members, so it is not a clean control
in this design under any reference. `q3_L_via_practised` in the output counts one practised subject only and should
not be read.

**Not explained or not tested.** Which reader of the known state feeds growth; the lesson anchor apart from the
limit's room; how much of q3's contrast is its limit and how much the subject's expectancy and effort (the contrast in
theta is larger than the contrast in the limit); the +.004 between KR2 and the norm at the sitting. Six seeds, one
dose, one design. The norm path was taken from a twin of the same seed, not from one stored curve. No registry target
was read for the norm.

**Conclusions.**

- T under KR2 has the right sign and is a real difference in theta between the groups, but it is not a fair reading
  of transfer: it comes mostly from the untreated group falling, which no trial with a separate control would show.
- KR2 is not a sound candidate as it stands for any world where part of a cohort is treated: the control is moved
  (-.025 here). In a cohort treated alike it equals the norm to 1 part in the cohort size (the twin's two reads agree
  to .00002), so part B's readings carry over to the norm; a practice given to everyone would still move it.
- A better reference follows from two conditions: a learner's own other skills cannot move it, and nobody else's
  practice can. Then it can depend only on the learner's fixed limit and on time: k_tilde[i, k] x c[k, day], with c
  a stored path, the release cohort's summed L over summed k_tilde by skill and school day (here 1.13, 1.40 and 1.48
  at days 0, 135 and 180 for the member skills; 1.09, 1.30, 1.31 for q3). KR1 is c = 1; KR2 is c read live. Under it
  T is +.052 (.002), the treated group gains +.030 and the untreated +.005, which matches its small gain in theta
  through the weak links. Costs: a stored table tied to the calendar and the settings (it must be made again when
  growth settings change, and defined for summers and the second cycle), and it was not built or tested in
  `world.py`. It needs its own plan before it is a candidate.

Computing: 30 worlds, 50 processor-minutes (the plan here was about 40; the machine was shared).
