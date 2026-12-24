# The membership trial: telling coupling from a matched common cause

Issue 11. Plan: `preregistration.md` (committed alone, before any run), `amendment-1.md` (the matched arm's second
lever, committed before any run on a study seed). Code: `trial.py`, `stats.py`, `test_stats.py`; `readout_check.py`
is exploratory and was added after the result. Results: `out/`.
Simulation only.

## Question

The simulator says skills help each other grow: the ceiling of skill k is L_k = k_tilde_k + sum_j M_kj theta_j. No
statistic it uses tells that from learners who differ in general ability. Is there one, readable from answers, that
reads differently in the coupled world than in a world where no skill can help another and the common cause has been
raised until the correlations between subjects match?

## Method

What coupling predicts and a common cause cannot: dL_k / dtheta_j = M_kj. Under a common cause the ceiling is fixed at
build, so pushing skill j from outside leaves skill k's ceiling where it was, whatever the common cause's strength.
One link is too small to see (earlier work: -0.003 SD). The links from a whole subject add, and Omega's memberships
give a contrast inside the receiving subject: science q0-2 are tied to every maths skill at .0362 and history q0-2 to
every verbal skill at .0425, against .0050 for the other skills of science and history.

- **The design (a randomised trial).** In each world of 1,500 learners a random half makes 8 extra maths attempts
  after each of school days 0-134 (one per maths skill); the other half makes 8 in verbal. Same load, same days.
- **T (primary).** Y = share right on 60 science-member items minus share right on 60 history-member items, at day
  135. T = mean Y in the maths group minus mean Y in the verbal group. Learner-level causes (rate, capacity, day
  state) drop out of Y; assignment balances the rest; shared lesson days and the equal load drop out of the contrast.
- **B (secondary; a profile a log with skill tags could give).** The slope of Y on D = maths q0-2 score minus verbal
  q0-2 score, within group. No randomisation: it is a cross-sectional pattern.
- **Arms.** COUPLED (the release base); ANCHOR_ONLY (`ABL_GROWTH_COUP=1`: the ceiling term off, lessons still read M);
  GROWTH_ONLY (`ABL_ANCHOR=1`); COMMON (both off: no skill-to-skill route); MATCHED (COMMON with the common cause
  raised to match); PLANT1 and PLANT4 (MATCHED with only the member links put back into the ceiling, at 1 and 4 times
  the model's size: the detection floor).
- **Negative controls.** COMMON and MATCHED must read 0. T_non and B_non read the same statistics on science q3 minus
  history q3 at day 180 (not members, taught after the extra practice ended).
- **Seeds.** 0-9 (ten worlds, 15,000 learners an arm), read once. Matching on 14 and 15. Design reads on 16.
- **Intervals.** 95%, t on 9 degrees of freedom. A contrast between arms is paired by seed.

## The matched arm (amendment 1)

R is the mean correlation among the four subjects' scores at day 135. COUPLED reads .629 on the matching seeds. The
plan's lever, a multiplier c on CEIL_B and CEIL_H, cannot reach it: R is .586, .588, .579, .546 at c = 0.5, 1, 1.25,
1.5. Raising the ceilings' shared loading does not raise the correlation of scores here. The amendment raises the
common cause through the learning rate instead: RATE_B x 1.273 (.382 for .300) gives R = .620, inside the .01
tolerance. On the study seeds R is .631 (COUPLED), .634 (MATCHED), .595 (COMMON). Only R is matched. Mean member scores
differ (.58 and .55 in COUPLED, .62 and .61 in MATCHED), and so does what the extra practice achieves: the practised
subject's summed theta leads by 5.6 in COUPLED and 3.1 in MATCHED, because a rising ceiling makes practice worth more.

## Result

Score points (share right); 95% intervals; seeds 0-9.

| arm | T | B | T_non | B_non |
|---|---|---|---|---|
| COUPLED | -0.0193 [-0.0246, -0.0139] | -0.0223 [-0.0337, -0.0108] | -0.0080 [-0.0134, -0.0027] | +0.0047 [-0.0113, +0.0207] |
| GROWTH_ONLY | -0.0266 [-0.0314, -0.0219] | -0.0267 [-0.0408, -0.0126] | -0.0117 [-0.0171, -0.0064] | +0.0001 [-0.0132, +0.0134] |
| ANCHOR_ONLY | +0.0049 [+0.0000, +0.0098] | +0.0161 [+0.0036, +0.0285] | +0.0006 [-0.0062, +0.0074] | +0.0169 [+0.0022, +0.0315] |
| COMMON | +0.0001 [-0.0047, +0.0050] | +0.0102 [-0.0024, +0.0228] | -0.0008 [-0.0062, +0.0046] | +0.0219 [+0.0050, +0.0389] |
| MATCHED | -0.0028 [-0.0076, +0.0019] | +0.0006 [-0.0117, +0.0130] | -0.0014 [-0.0068, +0.0040] | +0.0070 [-0.0080, +0.0220] |
| PLANT1 | -0.0221 [-0.0272, -0.0171] | -0.0289 [-0.0406, -0.0171] | -0.0061 [-0.0114, -0.0007] | +0.0058 [-0.0082, +0.0198] |
| PLANT4 | -0.0361 [-0.0421, -0.0301] | -0.0591 [-0.0707, -0.0475] | -0.0125 [-0.0196, -0.0054] | -0.0149 [-0.0349, +0.0052] |

Contrasts, paired by seed:

| contrast | T | B |
|---|---|---|
| COUPLED - MATCHED | -0.0164 [-0.0208, -0.0121] | -0.0229 [-0.0355, -0.0103] |
| COUPLED - COMMON | -0.0194 [-0.0222, -0.0166] | -0.0325 [-0.0452, -0.0198] |
| COUPLED - ANCHOR_ONLY | -0.0242 [-0.0277, -0.0207] | -0.0383 [-0.0467, -0.0300] |
| ANCHOR_ONLY - MATCHED | +0.0078 [+0.0034, +0.0122] | +0.0154 [+0.0002, +0.0307] |
| PLANT1 - MATCHED | -0.0193 [-0.0230, -0.0155] | -0.0295 [-0.0438, -0.0152] |
| PLANT4 - MATCHED (floor) | -0.0333 [-0.0383, -0.0283] | -0.0598 [-0.0723, -0.0472] |

COUPLED minus MATCHED on T is below 0 in each of the ten seeds; on B in nine. The manipulation check holds in every
COUPLED world. COUPLED's T is -0.094 of a member score's SD (.206); N80 is 1,388 learners.

**Verdict for T, as fixed:**
`SEPARATES: THE COUPLED WORLD READS LOWER THAN THE MATCHED COMMON CAUSE` |
`THE CEILING TERM IS SEEN ON ITS OWN` | `NON-MEMBER CONTROL CLEAN` | `FEASIBLE AS A TRIAL`

**Verdict for B, as fixed:**
`SEPARATES: THE COUPLED WORLD READS LOWER THAN THE MATCHED COMMON CAUSE` |
`THE CEILING TERM IS SEEN ON ITS OWN` | `NON-MEMBER CONTROL CLEAN`

Two of the fixed strings say more than the numbers do, and are to be read with these riders:

- `NON-MEMBER CONTROL CLEAN` means only that the non-member reading is under half the member reading (the plan's
  rule). For T it is not 0: T_non is -0.0080 [-0.0134, -0.0027] in COUPLED, and its interval excludes 0 (Limits).
- `FEASIBLE AS A TRIAL` holds only at this dose (1,080 extra attempts a learner) and only for telling COUPLED's T from
  0. At a quarter of the dose T is -0.0018 (SE .0029, six seeds; exploratory, below): not told from 0.

Calls made beforehand: T separates (.5): right. Its sign positive (.55): wrong. Latent theta contrast positive (.85):
right. theta / L contrast negative (.6): right. Ceiling term seen on its own (.35): it was. B separates (.35): it did.
Feasible as a trial given T separates (.2): it was, at this dose.

## What the reading is

The sign is the main thing to take from this. In the coupled world, a learner who practised maths answers the
maths-linked science items **worse**, not better.

| COUPLED, member contrast between groups, day 135 | value |
|---|---|
| log ceiling L | +0.233 [+0.227, +0.239] |
| log theta | +0.089 [+0.081, +0.098] |
| theta / L | -0.082 [-0.086, -0.079] |
| share right (T) | -0.0193 [-0.0246, -0.0139] |

The extra practice raises the members' ceilings by about a quarter. Their theta follows by 9%. The answer rule reads
the known state from theta / L, which falls by .08, and that outweighs the gain in theta. So T sees the ceiling term
through the readout, not through growth passing between skills. PLANT1 (member links only, nothing else M does)
reproduces the coupled reading, and GROWTH_ONLY reads a little lower than COUPLED because the lesson-anchor route
pushes the other way (+0.008 against MATCHED).

### A direct test of that reading (exploratory, run after the result)

The paragraph above was inferred from arm means. `readout_check.py` tests it on the same ten COUPLED worlds: the state
at day 135 is sat again with the same test draws, changing only what the answer rule reads
(`out/exploratory-readout.json`; between-seed standard errors). This was not in the plan and changes no verdict. Its
design and first run came from an independent review of this study; the numbers here are from the committed script.

| what the sitting reads | T, full dose (seeds 0-9) | T, quarter dose (seeds 0-5) |
|---|---|---|
| as shipped | -0.0193 (.0024) | -0.0018 (.0029) |
| no known state at the sitting (`USE_KNOWN` 0) | +0.0191 (.0022) | +0.0020 (.0027) |
| ceiling read as k_tilde (same mean), theta kept | +0.0268 (.0023) | +0.0025 (.0029) |

With the known state taken out of the answer rule, or with the ceiling it reads made blind to what was practised,
the same learners in the same state read **positive**, by about as much as they read negative as shipped. So the
negative sign is the theta / L readout, and under it the growth route is there and positive.

One learner, theta fixed, the ceiling raised 10% (from 1.46, the members' mean), an item of average difficulty and
nothing else in the logit (`readout_check.py table`):

| theta / L | P(correct) | P(correct), ceiling up 10% | change |
|---|---|---|---|
| .40 | .496 | .494 | -.002 |
| .50 | .595 | .588 | -.007 |
| .60 | .690 | .671 | -.019 |
| .65 | .739 | .711 | -.028 |
| .70 | .789 | .752 | -.038 |
| .75 | .837 | .793 | -.044 |
| .80 | .877 | .833 | -.044 |
| .90 | .926 | .897 | -.028 |

A learner whose own skill has not changed answers worse when a linked subject improves. **The repository has not
decided whether this is intended.** It follows from two written choices taken together (the ceiling L = k_tilde +
M theta, and the known state read from theta / L); no record found here says the consequence was wanted or checked.
It is reported for the lead to decide; nothing was changed.

### What T's sign would mean on real data

- T below 0: this simulator's form (ceiling coupling read through theta / L).
- T above 0: skills helping each other with the growth route winning. The simulator can give this too: ANCHOR_ONLY
  reads +0.0049 [+0.0000, +0.0098] at day 135 and +0.0076 [+0.0025, +0.0126] at day 180, and the coupled world reads
  about +0.019 once the known state is out of the answer rule. An earlier draft of this file said a positive T was a
  form the simulator does not have; that was wrong.
- T about 0: **not** evidence for a common cause on its own. The theta route (up) and the theta / L route (down)
  oppose, and a model between the two forms, or a smaller dose, can cancel to 0 with coupling present. Only a
  T different from 0 is informative; 0 is also what a trial below its floor reads.

Published near-transfer results are zero or positive, not negative (the registry's K55 sources), so a real trial is
more likely to count against the as-shipped readout than for it. Nothing here was fitted or compared with data.

## Limits

- **The dose is very large:** 1,080 extra attempts a learner over three terms, ahead of the curriculum. The effect
  should shrink roughly with the lead in the practised subject. At the dose of the design read (6 attempts on 3 days
  in 5, taught skills only) the lead was about a seventh of this one, which would put N80 near 50 times higher. That
  is arithmetic, not a run. The one run there is (exploratory): at a quarter of the attempts T is -0.0018 (SE .0029,
  six seeds), a tenth of the full-dose reading and not told from 0.
- **The non-member control is not flat.** T_non is -0.0080 in COUPLED and its interval excludes 0. It is .41 of T, under
  the half share the plan set, so the fixed string is CLEAN. It also reads -0.0061 in PLANT1, where science q3 and
  history q3 have no link to anything, so a direct link cannot be all of it. What does cause it was not tested. A
  conjecture: a knock-on of the member effect (lower member scores, then lower later learning in the subject).
  The plan's "a seventh of a member's" was wrong about its size.
- **B has a baseline that is not 0.** In COMMON, B is +0.010 (interval includes 0) and B_non is +0.022 (it does not);
  ANCHOR_ONLY reads +0.016. The profile slope picks up something that is not coupling. It separates here by the
  paired contrast, with one seed of ten on the other side. A common cause with a factor shaped like Omega's
  memberships would produce B by construction; the simulator has no such switch, so that rival was not run. B should
  not be used alone.
- **Matched on one number.** MATCHED matches R only, through one lever. It does not match mean scores or the lead in
  the practised subject. For T this is not a threat (no common cause can move T); for B it is.
- **The contrast needs to know the links.** T is built on Omega's memberships, which have no source. A real study has
  to name beforehand which skills of the receiving subject the practised subject is supposed to feed.
- **Paired contrasts are a simulator's luxury.** The arms share learners, assignment and test draws. The single-arm
  intervals and N80 are what a real trial would have.
- **One base, one age.** The release base, days 0-180 of the first simulated year, constructed response only.
- **Not covered by tests:** the extra practice and the sittings in `trial.py` are exercised by runs, not by a unit
  test; `selfcheck` covers the planted link against hand arithmetic, `test_stats.py` the arithmetic.
  `readout_check.py` asserts that its unchanged sitting equals the study's T on every seed, and nothing more.

## What went wrong

- The plan's matching lever could not raise the correlation; amendment 1 replaced it before any study run.
- The first commit of `trial.py` had a syntax error from a late edit; it was fixed before any run.
- **The stage-1 matching file held enough to compute T before amendment 1 was written.** `out/match-stage1.json`
  carries COUPLED's mean member scores by group on seeds 14 and 15, and T follows from them by subtraction: -0.024
  and -0.013. Those means were printed on the screen when the matching result was read, before the amendment. T was
  not computed from them then and its sign was not noticed, but it could have been, so the amendment's "no statistic
  of section 6 has been read" is true only in that narrow sense. What limits the harm: the amendment changed the
  MATCHED arm only, which cannot move COUPLED's T, and seeds 14 and 15 are not in the verdict. The matching runs
  should have written R alone.
- The matching runs are noisy: r = 1.278 read R .641 and r = 1.273 read .620 on the same two seeds. The rule accepted
  the second. On the ten study seeds MATCHED's R is .634 against .631.

## What real data the statistic would need

- T: a trial that assigns learners at random to sustained extra practice in one of two subjects, and then tests
  skills of two other subjects that were not practised: in each, the skills the theory links to a practised subject
  and skills it does not. About 1,400 learners at this dose; many more at a dose a school would accept. No corpus in
  `data/data-sources.json` is such a trial. A platform that randomises practice assignment between two subjects for a
  term, and carries tagged items from linked and unlinked skills elsewhere, could supply it.
- B: any log with skill tags, enough answers a learner on four skill groups (two source subjects, their linked skills
  and unlinked skills in two other subjects), and a link map written down first. Tens of thousands of learners. Its
  reading needs the baseline from unlinked skills beside it, and it cannot rule out a group factor.

## Reproduce

    cd model
    OMP_NUM_THREADS=1 python3 ../experiments/coupling-membership-trial/trial.py selfcheck
    python3 ../experiments/coupling-membership-trial/test_stats.py
    OMP_NUM_THREADS=1 python3 ../experiments/coupling-membership-trial/trial.py match     # then match2
    OMP_NUM_THREADS=1 python3 ../experiments/coupling-membership-trial/trial.py run --seeds 0 1 2 3 4 5 6 7 8 9
    OMP_NUM_THREADS=1 python3 ../experiments/coupling-membership-trial/trial.py report --seeds 0 1 2 3 4 5 6 7 8 9

One world takes about 50 s of processor time; the whole study took about 80 processor-minutes.
