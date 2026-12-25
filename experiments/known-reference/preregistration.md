# Pre-registration: knowing a skill read without the learner's other skills (KNOWN_REF)

- **Study id:** `known-reference`
- **Issue:** none: a question the coupling membership trial (#11) left for a decision
- **Authors and coders:** a maintainer's agent wrote the plan and the switch; the lead runs it. No coded construct (every
  statistic is a simulator output)
- **Date written:** 2026-12-24

## 1. Question

With the known state read against a reference that a learner's other skills cannot move (`KNOWN_REF` 1 or 2 in
`model/world.py`), (a) does the membership contrast T of `experiments/coupling-membership-trial` stop being negative, and
(b) does any target in the registry (`model/targets.py` `current()`; held-out bands are not in it) leave its band?

It bears on `known-state` and `coupling` in `model/mechanisms.yaml`. It supports no rung by itself: (a) says whether the
rival removes the wrong-sign reading, (b) says whether it could be a candidate as it stands or needs settings refitted.

| arm | setting | what knowing is read against |
|---|---|---|
| BASE | (the release base) | the limit L = k_tilde + M theta, which moves with the learner's other skills |
| KR1 | `KNOWN_REF=1` | k_tilde, the learner's own limit for the skill |
| KR2 | `KNOWN_REF=2` | k_tilde times, for each skill, the other learners' summed L over their summed k_tilde |

A gain's room to grow (1 - theta / L) keeps L in every arm. The switch is off by default and byte-identical off
(`checks/test_known_reference.py`). Neither value adds or fits a constant.

## 2. Why it is open

- The release reads the known state from theta / L. L rises when linked skills improve, so a learner whose own skill is
  unchanged answers it worse: up to -.044 in the chance of a right answer for L up 10%
  (`experiments/coupling-membership-trial/README.md`). The repository has not decided whether that is intended
  (`model/PREREGISTRATION.md`, v7d; `model/rival_coupling_cc.py` section 4; `model/README-HISTORY.md`).
- Published near-transfer results are zero or positive, not negative (the registry's K55 sources), and knowledge tracing
  gives each skill a known state of its own (Corbett & Anderson 1995; the v7d convention).
- A reference that does not move cannot follow L as it grows. Read on one release world (600 learners, seed 16, two
  school years, latent state only): L / k_tilde is 1.10 at the start, 1.33 at day 179 and 1.51 at day 360. So KR1 counts
  more skills as known than the release was fitted with, and the targets may move for that reason alone. KR2 was built to
  follow the cohort's mean L and move the known share least; the price is that it reads the other learners.
- What would change the model: nothing directly. No verdict here changes a default.

**Already seen, before this file was written.**

1. The coupling trial's result (its README): COUPLED T = -0.0193 [-0.0246, -0.0139] on seeds 0 to 9.
2. Its exploratory readout check, on the same ten COUPLED worlds, changing only what the sitting at day 135 reads (the year
   was grown under the release): with the known state out of the answer rule T = +0.0191 (SE .0022); with the ceiling read
   as k_tilde scaled to the same mean, T = +0.0268 (SE .0023); at a quarter of the dose +0.0020 and +0.0025, not told from
   0. The second form is close to KR2 at the sitting. So a positive T at the sitting is expected for both arms; what has not
   been seen is a year grown with the switch on.
3. On the release world of point 2 above, the mean of known() over the taught skills, read again against each candidate
   reference without running anything forward: .14 (release), .30 (k_tilde) and .16 (k_tilde scaled to the mean L) at day
   179; .13, .53 and .20 at day 360. theta is past k_tilde in .19 of taught skills at day 179 and .33 at day 360. Two
   references that were set aside were read the same way (L as built: .26 and .47; the limit with every skill at its
   limit: .00).
4. Worlds with the switch on, for the test file only: 40 to 300 learners, up to 46 school days, seed 0, compared for
   equality with other worlds (bytes, and one learner's row with and without a raise in that learner's other skills), and
   chances at planted states against hand values. No score, target, T or other statistic of sections 6 was computed or
   printed from them.

No target and no T has been read with the switch on.

## 3. Hypotheses and rivals

- Release form (BASE): T negative, as seen.
- KR1 and KR2: the readout no longer falls when a neighbour rises, so T reads the growth route alone and is positive.
- Calls made now (chance each is right): KR1's T interval lies above 0 (.8); KR2's (.8); KR1 - BASE on T above 0 in all ten
  seeds (.85); KR1 takes at least one registry target out of band at full size (.85); KR2 does (.5); the non-member control
  T_non is not negative under KR1, interval including 0 or above it (.6).
- No direction is claimed for any single target. With more skills counted as known, more answers are right but for a
  slip and scores late in the year are higher; a reference that does not fall over the summer lets the summer's loss
  show in full on answers. Which targets that reaches is the question.
- Q1 (is the default rejected against the family?) and Q2 (which alternative leads?) are not asked: no data is read.

## 4. Design

**Part A, the membership trial.** The design, dose, sittings, statistics and code of
`experiments/coupling-membership-trial/trial.py` (`job`), unchanged: 1,500 learners a world, a random half with 8 extra
maths attempts after each of school days 0 to 134 and the other half with 8 in verbal, sittings at days 135 and 180.

- Unit: seed (world). Arms: KR1 and KR2, each the release base plus its setting, as `OVERRIDE=KNOWN_REF=1` and
  `OVERRIDE=KNOWN_REF=2`. BASE is the trial's COUPLED arm, whose ten runs are stored
  (`experiments/coupling-membership-trial/out/runs/COUPLED-s0.json` to `-s9.json`) and are not run again, except seed 0
  once as a check of the runner (section 5).
- Seeds: 0 to 9, the trial's verdict seeds, so each new world is paired with a stored one: the same learners, groups and
  test draws. They are spent seeds; none is held out.
- The verdict is read once, on the ten seeds together.

**Part B, the registry targets.** The rule, layout and code of `experiments/code-corrections/study.py` (`one`, `judge`,
`place`, `floor`), with the arms replaced by BASE, KR1 and KR2.

- Stage 1, the fast world (500 learners), the fast tier's settings (`fast_tier.PORTABLE`, one thread), on its spent SD
  seeds without seed 0: 1 to 11 and 13 to 16 (15 seeds), all three arms. (Seed 16 at 500 learners through `patterns.py`
  is not the latent read of section 2, which printed no target.)
- Stage 2, full size (1,500 learners), all three arms, on spent seeds 20 to 27 (8 seeds). It is run whatever stage 1
  says. Where the stages disagree about a target, stage 2 stands (D0023).
- BASE runs are the same worlds as the code-corrections study's BASE; its cached runs may be copied in place of running
  them again, and that is said in the result if done.
- Data: none.

The runner (`experiments/known-reference/run.py`) is committed after this file and before any run. It adds the two
settings to the two existing programs and nothing else.

## 5. Detection floor and positivity

- **Floor, part A.** (i) `trial.py selfcheck` and `test_stats.py` pass. (ii) COUPLED on seed 0, run again through the new
  runner, gives the stored run's T, B and T_non to every digit: the runner changes only the override. (iii) The trial's own
  floor stands as run: PLANT4 - MATCHED was -0.0333 [-0.0383, -0.0283], so a contrast of the size in question (about .02,
  either sign) is inside what the instrument tells from 0 at this dose and N. A T of about 0 is **not** read as "no
  coupling" or as "fixed": the trial's README says why (two routes that oppose, or a trial below its floor).
- **Floor, part B.** `study.py floor` (the leave rule on planted seeds) passes before any run.
- **Positivity.** The manipulation check of the trial (the practised subject's summed theta leads by at least .5 in both
  groups) holds in every KR1 and KR2 world; if not, part A is `UNANSWERABLE` for that arm. In part B a target with fewer
  than 6 seeds read in stage 1, or 5 in stage 2, is UNREAD.
- **Power.** Part A: the trial's single-arm SE of T on ten seeds was about .0024, so a T of +.019 is about 8 SE. Part B:
  the paired SE of each shift is reported; a target that does not move is reported with its interval.

## 6. Measures and analysis

**Part A.** As the trial's section 6 and `stats.py`: T (primary), T_non (the non-member control at day 180), B and B_non
(reported, no verdict), each pooled over the ten seeds with a 95% interval, t on 9 degrees of freedom. The contrast
KR - BASE on T is paired by seed. Reported beside them, never counted: the member contrast in log theta, in theta / L and
in theta over the arm's own reference, and the practised subject's lead. Sign convention: T above 0 means the maths
group answers the maths-linked science items better, relative to the verbal group and the verbal-linked history items.

**Part B.** As the code-corrections study's section 6, for each registry target and each of KR1 and KR2 against BASE: the
means, the between-seed SD at the base, the paired shift d with its SE; IN, NEAR or OUT of band; MOVED (|d| / SE >= 3.5);
LEAVES (IN or NEAR at the base, OUT with the switch, d signed toward the missed edge, |d| / SE >= 2); ENTERS (the
reverse). Held-out statistics are dropped as each run is read; none is stored or printed.

Reliability: T's ceiling is the trial's (60-item scores; its README gives the SD of a member score, .206). Controls: the
non-member outcome; the paired BASE worlds. Every threshold is signed.

## 7. Verdicts (fixed now)

Part A, one for each of KR1 and KR2, on seeds 0 to 9:

| condition (signed) | verdict string |
|---|---|
| a floor of section 5 fails | `FLOOR FAIL: <which>` |
| the manipulation check fails in a world of the arm | `UNANSWERABLE: the extra practice did not lead` |
| T's interval lies above 0 | `<arm>: T POSITIVE` |
| T's interval includes 0 and KR - BASE's interval lies above 0 | `<arm>: T NO LONGER NEGATIVE, NOT TOLD FROM 0` |
| T's interval lies below 0 and KR - BASE's interval lies above 0 | `<arm>: T STILL NEGATIVE, LESS SO` |
| otherwise | `<arm>: T UNCHANGED OR LOWER` |

and, added to it, on the non-member control: `NON-MEMBER CONTROL AT 0` if T_non's interval includes 0, else
`NON-MEMBER CONTROL NOT AT 0 (<sign>)`.

Part B, one for each of KR1 and KR2, judged on stage 2 (stage 1 is reported beside it):

| condition | verdict string |
|---|---|
| the floor fails | `FLOOR FAIL: the leave rule misses its plant` |
| no target LEAVES | `<arm> KEEPS THE BAND SET: no registry target leaves its band` |
| otherwise | `<arm> TAKES TARGETS OUT OF BAND: refit the settings they depend on` |

The targets that leave, enter and move are listed by name under each verdict. No verdict here changes a default or a
band; a rival that takes targets out of band is a candidate only after a registered refit.

## 8. Compute

One thread a run. Part A: one world took about 50 s of processor time in the trial; 20 worlds and one check run. Part
B: a fast-world run took 2 min 26 s in the code-corrections study on this machine (4 cores); 45 fast runs (30 if BASE is
copied) and 24 full-size runs (16 if BASE is copied). A full-size run's time was not measured here; it is taken from the
first one that ends. Each run is saved as it ends and is not repeated. Everything fits on the one machine.

## 9. What is returned

`out/trial.json`: for each arm T, B, T_non, B_non, the paired contrasts with BASE, the latent contrasts, the manipulation
check, the verdict strings. `out/stage1.json`, `out/stage2.json`: for each arm and target the means, s0, d, its SE, n and
statuses; the counts and verdicts. Aggregates only; no held-out key.

## 10. Ethics and consent

Simulation only, no participants.
