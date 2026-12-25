# Knowing read against what is usual for the grade (KNOWN_REF 3)

Plan: `preregistration.md` (committed alone, before the switch existed). Code: `model/world.py` (`known_ref`,
`known_norm`, `NORM_START`, `NORM_RISE`, `NORM_SUMMER`), `fit_norm.py`, `run.py`. Checks:
`checks/test_known_reference.py`. Results: `out/`. Simulation only. The switch is off by default; nothing here changes
a default, a band or a target.

A review on the day of the run added the cases marked "review" below. They were not in the plan, are one seed each, and
change no verdict and nothing in `out/`.

**What git shows about the order.** The plan's commit comes three minutes before the one that adds the switch, the fit
and this 363-line runner. So the plan was fixed before any run was kept with the switch on; that the code was not yet
drafted cannot be shown. The plan was not blind (its section 3 says so): seeds 0 to 5 had been seen under a near copy
of the reference, the margin was set knowing it would be passed, the calls on `P6_support` and `C4S_bottom` were made
knowing that both leave under `KNOWN_REF 2`, and the form of the norm was chosen on fit seed 14.

## The defect and the candidate

In the release, how well a learner knows a skill is read as theta / L, and L rises when linked skills improve. So extra
practice in one subject makes learners answer linked skills in other subjects worse
(`experiments/coupling-membership-trial`: T = -0.0193 [-0.0246, -0.0139]). `KNOWN_REF 1` (the learner's own limit)
corrects the sign and takes nine targets out of band on the fast world. `KNOWN_REF 2` (scaled by the live cohort) moves
the group that was not treated (`experiments/known-reference/exploratory-why-kr2.md`).

`KNOWN_REF 3` reads theta / (k_tilde x c), with c a stored norm for each skill:

    c[k] = NORM_START[k] + NORM_RISE[k] x school day of the cycle
           - NORM_SUMMER[k] x (1 once the state has been through the summer)

In words: a learner's level in a skill is set against their own limit for it, scaled by how far a usual learner's limit
has grown by that point of the grade. The same level counts as less known in spring than in autumn; it does not count as
less known because the learner, or a classmate, practised something else. c reads the school day and the summer clock
and nothing else, so no learner's skills and nobody's practice can move it. Every gain's room to grow keeps L, as
under 1 and 2.

## The norm

Three constants a skill (144 numbers), fitted by the plan's rule: the release base, 1,500 learners, seeds 14, 15, 17, 18
(not counted below), the cohort's summed L over summed k_tilde at the start of each school day, the four seeds averaged,
least squares for each skill on the day and a step after the summer. Maths q0: 1.096 at the start, +.0016 a school day,
-.041 over the summer. The plan (section 2) says why a short function was taken over a table of 17,328 day values.

| how far a cohort's live ratio is from the stored norm | mean absolute gap | largest | mean (signed) |
|---|---|---|---|
| each fit seed, 1,500 learners (in the fit) | 0.5% | 4.9% | -0.2% to +0.2% |
| seed 14 at 500 learners (not in the fit; same seed as a fit world) | 0.5% | 5.0% | 0.0% |
| a second cycle (seed 14, 500 learners, `AGE_CYCLES=1,V8_ADOL=1`) | 2.1% | 5.6% | +2.0% |

The largest gaps are at unit boundaries in maths and verbal: the cohort's path has a kink each 45 days and the norm
does not. **The second cycle is over the plan's 2% rule**: the cohort's ratio runs above the cycle-0 norm, by 0.9% in
its first quarter and 2.9% in its last. By the plan's rule the norm is stale there and needs its own fit before a target
of a later cycle is read. That reading is one seed, and the release base reaches a second cycle only with the age
switches on, which change growth too; the two were not separated.

Defined, by construction: the summer (the step keys on the state's own clock, so a sitting at the start of day 180
reads the pre-summer norm; tested); each cycle (the day and the clock restart with `new_cycle`; tested, with one
fault, next); any cohort size (the constants do not read N). Refused: `ABL_GROWTH_COUP` (the limit is k_tilde there;
use 1). Under any other setting that changes growth the norm is the release base's and is not refitted by itself:
`fit_norm.py gap` under that setting says how far off it is.

**A fault, found in review and fixed after the runs.** `new_cycle` set the new cycle's starting familiarity before it
restarted the day, so under 3 the new level was read against the norm of day 360, not of day 0. The day now restarts
first. It is reached only in a second cycle; no number of this study is affected, and the release is byte-identical.

**What the norm does to a cohort that grows differently (review).** Release world, 500 learners, seed 14, day 135, q0-2
of the four taught subjects; the gap is the live ratio over the norm, less 1.

| cohort | gap under 3 | mean score grown and read under 0, 2, 3 | change from the usual programme under 0, 2, 3 |
|---|---|---|---|
| the usual programme | -0.9% | .595, .591, .587 | |
| lesson and practice gains x 0.7 for everybody | -4.6% | .504, .513, .503 | -.091, -.078, -.085 |
| lesson and practice gains x 1.3 for everybody | +2.1% | .646, .647, .651 | +.052, +.056, +.064 |
| the trial's extra maths for everybody | +10.9% | .650, .649, .673 | +.055, +.058, +.085 |

With the extra maths given to everybody, the score on science q0-2 (not practised) moves -.009 under 0, -.003 under 2
and +.030 under 3. So a whole cohort that does better than the release's usual learner is read as knowing more, and a
weaker one as knowing less. That is what a norm is for, but it has a price: how much a programme for everybody is
worth depends on the norm's cohort. **The 2% rule does not say what to do here.** On this day and these skills all
three changed cohorts are more than 2% off (the rule's own statistic, every skill over 360 days, was not computed for
them), so the rule would tend to call the norm stale; refitting it to the treated cohort would take the science gain
away again, as `KNOWN_REF 2` does. The rule can only be meant for a new base, not for a programme being judged on a
base. It needs to say so before the switch is used.

## Part A: the membership trial, seeds 0 to 9

1,500 learners a world; a random half makes 8 extra maths attempts after each of school days 0 to 134, the other half
8 in verbal; two worlds a seed under `KNOWN_REF=3`, with the practice (P) and with none (TWIN), sharing learners, groups
and test draws. Share right; 95% intervals, t on 9 degrees of freedom.

| statistic | KR3 | the release (stored) |
|---|---|---|
| T, day 135 (primary) | +0.0535 [+0.0485, +0.0584] | -0.0193 [-0.0246, -0.0139] |
| KR3 - release on T, paired | +0.0727 [+0.0666, +0.0789], above 0 in 10 of 10 seeds | |
| T, day 180 | +0.0633 [+0.0577, +0.0689] | |
| R, the treated group less its twin (member score) | +0.0293 [+0.0269, +0.0317] | |
| U, the untreated group less its twin (member score) | +0.0036 [+0.0013, +0.0059] | |
| the same in log theta: treated, untreated | +0.092, +0.011 [+0.006, +0.017] | |
| T_ctl, chess q0-2, day 180 | +0.0014 [-0.0023, +0.0050] | |
| T_non, q3, day 180 (reported; known not to be clean) | +0.0188 [+0.0124, +0.0253] | -0.0080 [-0.0134, -0.0027] |
| T in the twin (no practice) | +0.0020 [-0.0037, +0.0078]; inside 3 SE in 10 of 10 seeds | |

**Verdict, as fixed:**
`KR3: T POSITIVE` | `UNTREATED GROUP HOLDS: within .010 of its twin` | `U NOT AT 0 (+)` |
`UNLINKED-AS-CAN-BE CONTROL AT 0`

Floors: all passed (`out/check.json`); this runner under the release reproduces the trial's stored seed-0 T, T at day
180 and T_non to every digit; the practised subject leads by 5.6 in summed theta in every world.

Calls made beforehand: T above 0 (.93): right. T between +.040 and +.065 (.75): right. U inside +-.010 (.85): right. U
above 0 (.7): right. The control includes 0 (.7): right; readable (.8): it was (mean score .114).

What the strings do not say:

- **The two main signs follow from the design; the sizes do not.** Under 3 the reference is the same number in P and in
  the twin, so a difference in score has to come from what the learners
  themselves gained, chiefly theta. Practice in a linked skill raises a member's theta (through L in the
  room to grow, the growth of each day and the lessons), so T and the treated group's gain could hardly be
  negative, and the untreated group could not fall as it did under `KNOWN_REF 2`. `T POSITIVE` and `HOLDS` check that
  the switch does what it was built to do. They are not evidence that learners know skills this way.
- **What the treated group's +.029 rests on**: its member theta is higher by .092 in log, read at about .32 a unit.
  The untreated group's +.0036 is its own +.011 read at the same .32. So U shows growth through the weak links, as far
  as these two numbers tell; the reference cannot enter it. The release already has a gain in theta (+.056 in the
  exploratory run) and reads it as a lower score; the rest appears only when the year is grown under the new reference
  (which reader carries it was not separated). The norm's level sets where on the curve this is read. The size is the
  model's coupling at a very large dose, not a finding about transfer. Review, seed 6 (R .0277 as stored, reproduced):
  .0241 with the lesson anchor's differences between learners removed (`ABL_ANCHOR=1`), .0312 with `LESSON_PREP=0`,
  .0288 with both (SE .003 each). So most of it does not need either lesson route, which leaves the limit in the room
  to grow and what follows from it; that part was not isolated.
- **The untreated group is not at 0.** It scores +.0036 above its twin, a tenth of the treated group's gain, with its
  own theta in the member skills up by 1.1%. Its own practice reaches those skills through the background links (.005
  to every skill), so a small real gain is expected; under `KNOWN_REF 2` the same statistic was -.025. The design
  cannot split that gain from any effect of the other group's practice through friends and classes: a world where only
  one group practises was not run. The margin (.010) was set knowing the exploratory run's +.005.
- **The control can hardly move.** No skill in the model is unlinked, so the plan took chess q0-2 (untaught,
  unpractised, tied to both practised subjects alike). Its contrast in P equals the twin's to four digits and each
  group's chess score differs from its twin's by .0001: nothing reaches it. That is what a clean control shows, and also
  what a control with no sensitivity shows; scores sit at .11. It is not
  evidence for this reference: on seed 0 the release, which has the defect, gives the same reading (each group's chess
  score within .0001 of its twin's). It could not show a reference that moves for everybody either: chess is tied to the
  practised subjects by .005 only, and T_ctl is a contrast between groups, in which a common shift cancels.
- **q3 still moves** (+.019), as under every reference tried: it is in the members' own subject. It is not evidence
  against this reference.
- **Seeds 0 to 5 had in effect been seen** under a near copy of this reference (the exploratory run's table for each
  seed). Seeds 6 to 9 alone: T is +.046, +.053, +.050 and +.065.
- T is a difference in theta between the groups read at a positive slope. It is not the growth route alone (the lesson
  anchor is in it), and its size is for a very large dose (1,080 extra attempts a learner).

## Part B: the registry targets on the fast world

The rules of the known-reference study's part B (`code-corrections/study.py` `judge`, the lost-target rule and the
marks of its amendments): arms BASE and KR3, 500 learners, the fast tier's settings, seeds 20 to 34, all 15 read.
BASE was run here on every seed: the known-reference runner has no code-hash rule (it copies a cached run when its
keys are the registry targets), and no cached fast-world BASE run exists for these seeds (the cached 20 to 27 are full
size). When the machine's load fell under 3 a second process ran seeds 34 down to 30, as the plan allows; every seed
is complete.

**Verdict, as fixed (fast world, 15 seeds):**
`KR3 TAKES TARGETS OUT OF BAND: refit the settings they depend on`

67 registry targets read (held-out ones are never read); one is unread in both arms (`P2-SC`); none is lost; none of
the targets whose definition reads theta / L is among them. In band at the base 45, near 2, out 19; with KR3 42, 3, 21.

| target | band | BASE | KR3 | shift (SE), 15 seeds | |
|---|---|---|---|---|---|
| `P6_support` | [.45, 1.5] | .495 (in) | .366 (out) | -.129 (.003) | LEAVES |
| `C4S_bottom` | [.23, .44] | .438 (in) | .473 (out) | +.036 (.005) | LEAVES |
| `M1_switch_rw` | [.05, .17] | .056 (in) | .048 (out) | -.008 (.001) | LEAVES |
| `C4_bottom` | [.20, .40] | .179 (out) | .197 (near) | +.019 (.002) | ENTERS |

Twenty targets move by 3.5 SE or more (`out/targets.json`, `moved`); 16 of them stay where they were against their
band. Under `KNOWN_REF 2` on other fast seeds the first two left by nearly the same amounts (-.136 and +.045) and
`M1_switch_rw` moved -.006 and stayed in; under `KNOWN_REF 1` nine left. `C4S_bottom` and `M1_switch_rw` sit at an edge
of their band in the release itself (.438 against .44; .056 against .05), so a small shift takes them out;
`P6_support` moves by a quarter of its value. `C4S_bottom` is also on the fast tier's list of targets kept as
confirmed out on the release base while `C4S_gap` is (`checks/fast-targets.yaml`, D0061 and D0064), so its leaving
here is the weakest of the three as a finding against this reference; the rule counts it and so does the verdict.

Calls made beforehand: at least one leaves (.75): right. `P6_support` leaves (.6): right. `C4S_bottom` leaves (.5):
right. More than four leave (.25): three did.

This is the fast world only. No setting was refitted and no full-size stage was run.

## Part B at full size (added after the review)

`amendment-1.md` and `full_size.py`, committed before any of these runs: 1,500 learners, seeds 20 to 27, the same rules.
Results: `out/full-size.json`. Run check passed: the base run on seed 20, made again here, equals the stored one on every
target. **Verdict:** `FULL SIZE KR3 TAKES TARGETS OUT OF BAND: refit the settings they depend on`

| target | band | BASE | KR3 | shift (SE), 8 seeds |
|---|---|---|---|---|
| `P6_support` | [.45, 1.5] | .510 | .372 | -.137 (.007) |
| `C4S_bottom` | [.23, .44] | .433 | .472 | +.039 (.003) |

None enters and none is lost. `M1_switch_rw`, which left on the fast world, stays in at full size (0.057 to
0.051, band from .05); by D0023 full size stands. These are the two targets that leave under `KNOWN_REF 2`
at full size, by about as much. Statements above and below that no full-size stage was run predate this section.

## What a maintainer has to decide

1. **Whether the negative transfer is a defect to be fixed.** The repository has not decided that the release's
   theta / L readout is unintended. This study shows what one fix costs; it does not make that decision.
2. **If so, whether this reference is the candidate.** For it: T is positive (+.053), and near transfer in the
   registry's K55 sources is zero or positive, the untreated group stays within .010 of its twin (+.004, where the
   live-cohort form read -.025), nothing in a world can move the reference (by construction; tested exactly), and it
   takes three targets out of band on the fast world where, on other seeds, the own-limit form took nine and the
   live-cohort form two. The first two of these follow from the design (part A). Against it: it adds 144 fitted
   constants that are tied to the release base's growth; in a second cycle the one seed read is over the 2% rule, and
   that cycle's starting familiarity is wrong; a programme given to everybody is judged against the release's cohort,
   and the 2% rule does not cover that; and the three targets that leave need a refit that has not been planned.
3. **A registered refit before it can be a candidate base.** `P6_support`, `C4S_bottom` and `M1_switch_rw` leave.
   The settings they depend on are for their owners to name; a refit changes growth, and then the norm must be
   refitted by its rule too (the two fits depend on each other, so the plan has to say in which order, or jointly).
4. **A full-size reading** (1,500 learners, spent seeds) of BASE and KR3, which D0023 requires before any base is
   adopted and which was not run here.
5. **Whether the form of the norm is acceptable**: a line with a summer step for each skill, fitted to the
   simulator's own cohort. It has no source outside the simulator. The alternatives are a table (follows the kinks,
   breaks with the calendar) or one norm per subject or skill position (fewer constants, a larger gap; not tried).
6. **Whether a later cycle gets its own norm** or the age switches are kept outside this value's scope.
7. **The control.** No skill in the model is unlinked, so no clean, sensitive control exists in this design. A
   maintainer who wants one has to plant it (a skill cut out of M in every arm) and register that.

## Limits and what was not checked

- No full-size stage: by D0023 full size has the last word on a band, and it was not run.
- One base (the release), the first two-grade cycle. The norm in a later cycle is over the plan's 2% rule on the one
  seed read.
- The norm's form is a line with a summer step. It misses the path's kinks at unit boundaries by up to 5% for a few
  days. A table would follow them and was set aside for the reasons in the plan.
- Not run in the study: any setting that changes growth (one seed each in the review's table); a world where part of a
  class is treated and classmates are not (the trial's groups are spread over classes, so this is partly in it, but it
  was not read by class); a dose a school would use; a refit of any setting.
- The statistics whose definition reads theta / L in the harness (`known-reference/amendment-1.md`) are read as
  registered; none is among the targets part B reads.
- `checks/test_known_reference.py` grows no world through a summer or a second cycle with the switch on; the step and
  the restart are checked on the clock and over one school day. It checks the readers' divisor line by line under 1,
  and under 3 with a norm of 1. Part B's 500-learner runs do go through the summer.
- Before the runner was committed, one smoke run with the switch on (200 learners, 8 school days) printed its toy
  numbers; nothing was kept.

## Reproduce

    cd model
    OMP_NUM_THREADS=1 python3 ../experiments/fixed-reference/fit_norm.py path 14    # and 15, 17, 18; then: fit
    OMP_NUM_THREADS=1 python3 ../experiments/fixed-reference/fit_norm.py gap 500 14
    cd ../experiments/fixed-reference
    python3 run.py selftest && python3 run.py check
    python3 run.py trial run && python3 run.py trial read
    python3 run.py targets run && python3 run.py targets read
    python3 ../../checks/test_known_reference.py

Computing: the fit 7 processor-minutes, part A 22 worlds at about 50 s each, part B 30 fast runs at about 2.6 minutes
each on a shared machine.
