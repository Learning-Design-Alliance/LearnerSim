# Pre-registration: three corrections to the code (which targets move, does any leave its band)

- **Study id:** `code-corrections`
- **Issue:** none: a question no issue names (defects found by reading the default code path)
- **Authors and coders:** a maintainer's agent; no coded construct (every statistic is a simulator output)
- **Date written:** 2026-12-24

## 1. Question

On the release base, which target statistics in the registry (`model/targets.py` `current()`; held-out bands are not in
it) move when each correction below is switched on, and does any leave its band? The answer says whether a correction can
be a candidate for the release base as it stands, or needs settings refitted first. It bears on
`response-and-within-task-learning`, `peer-help-networks` and `option-elimination`.

| arm | setting | what it corrects |
|---|---|---|
| RECALL | `RECALL_SPLIT=1` | a right multiple-choice answer got by a lucky guess, or where the chance was replaced (a confused try), is no longer credited as recall |
| SMALL | `EXPLAIN_EACH=1`, `ELIM_OWN_ONLY=1` | a friend who explains to several askers gains from each; a wrong answer handed over is not logged as the learner's own elimination error |

A fourth correction found with them, `LESSON_KEEPS_HALF`, is left out: it acts only when a practised skill is taught again,
and the school year never does that (none of 6,400 lessons in a run of 362 school days with 200 learners). It needs a design
that reteaches.

## 2. Why it is open

Each is a fault in the code, not a rival idea about learners, so a target cannot say whether the correction is right. But
the release's settings were fitted with the faults in place, and nobody has read the targets without them.

**Already seen.** While the first fault was being confirmed, one run of the fast world on seed 0 was read with a prototype
of the first correction: P2_achievement .7857 to .8042 (band .58 to .85), P9_testing .3475 to .4058, S1_harvesters
.038 to .030 and NWi_wicked 2.07 to 2.47. Seed 0 is therefore left out of every count here. The choice to look at P2_achievement
first comes from that run.

## 3. Hypotheses and rivals

RECALL lowers what a right multiple-choice answer teaches on average, so practice gains fall slightly. No direction is
claimed for any target. SMALL should move nothing measurable. This is not a rival test of a family; it asks which corrections need a refit.

## 4. Design

- Unit: seed. Arms: the release base and the two above, paired on each seed.
- **Stage 1, the fast world** (500 learners), with the fast tier's settings (`fast_tier.PORTABLE`, one thread), on its spent SD seeds
  without seed 0: 1 to 11 and 13 to 16 (15 seeds), all three arms.
- **Stage 2, full size** (1,500 learners), the base and RECALL only, on spent seeds 20 to 27 (8 seeds). It is run whatever
  stage 1 says. Where the stages disagree about a target, stage 2 stands (D0023).
- Data: none.

## 5. Detection floor and positivity

- **Floor** (`python3 study.py floor`, on synthetic seeds shaped like the stored reference with the stored seed SDs, before
  any run): no change gives 0 leaves; one in-band target pushed 4 SE past its nearer edge gives 1 leave, that target; the
  same target out at the base and back in with the correction gives 0 leaves and 1 entry.
- **Positivity:** not applicable (no observational contrast).
- **Power:** the paired SE of a shift is the SD of the paired differences over the root of the number of seeds. It is
  reported for each target. A target that does not move is reported with its interval, not as "no effect".

## 6. Measures and analysis

For each registry target and correction: means m0 and m1 over seeds; s0, the between-seed SD at the base; the paired shift
d = m1 - m0 with its SE. A seed where either arm is not a number is dropped for that target; under 6 seeds left in stage 1,
or 5 in stage 2, the target is UNREAD.
Each mean is IN its band, NEAR (outside by at most 2 of its SE, s0 over the root of n) or OUT.
MOVED: |d| / SE >= 3.5. LEAVES: IN or NEAR at the base, OUT with the correction, d signed toward the missed edge and
|d| / SE >= 2. ENTERS: the reverse. Held-out statistics are dropped as each run is read; none is stored or printed.

## 7. Verdicts (fixed now)

One for each correction (RECALL is judged on stage 2, SMALL on stage 1):

| condition | verdict string |
|---|---|
| the floor fails | `FLOOR FAIL: the leave rule misses its plant` |
| no target LEAVES | `<arm> KEEPS THE BAND SET: no registry target leaves its band` |
| otherwise | `<arm> TAKES TARGETS OUT OF BAND: refit the settings they depend on` |

And for P2_achievement under RECALL on stage 2: `P2 STAYS` (IN), `P2 AT ITS EDGE` (NEAR) or `P2 LEAVES` (OUT).
No verdict here changes a default. That is the monthly validation's.

## 8. Compute

A fast-world run took 2 min 26 s with its plant on this machine (4 cores). 45 fast runs and 16 full-size runs, four at a
time, one thread each. Each run is saved as it ends and is not repeated.

## 9. What is returned

`out/stage1.json`, `out/stage2.json`: for each correction and target the means, s0, d, its SE, n and statuses; the counts and
verdicts. No held-out key.

## 10. Ethics and consent

Simulation only, no participants.
