# Pre-registration: HELP_DAY 1 as a release-base candidate (which targets move, does any leave its band)

- **Study id:** `helpday-release-base`
- **Issue:** none: a question no issue names (the next step named by the order-baseline study and the HELP_DAY
  patch, CHANGELOG "helplessness lasts its school day")
- **Authors and coders:** a maintainer's agent; no coded construct (every statistic is a simulator output)
- **Date written:** 2026-12-11

## 1. Question

On the release base at dev df1bc41556eac9a215edacd2bde1d85d3b5ea8f9, which target statistics in the target registry (`model/targets.py` `current()`;
held-out bands are not in it) move when `HELP_DAY` goes from 0 to 1, and does any leave its band? Bears on the
learned-helplessness carry (`HELP_DAY`, `HELP_DECAY`); a pass supports the switch's C3 evidence (fits the targets it
moves without harming others) for the monthly validation, which alone can move it into the base.

## 2. Why it is open

The release carries learned helplessness across school days by an unsourced daily carry (`HELP_DECAY`). The
order-baseline study traced the release's wrong-sign order effect on practice accuracy to that carry, and with
`HELP_DAY` 1 every tested order link reads with the right sign. No one has read the release's targets with it on.

## 3. Hypotheses and rivals

Default: `HELP_DAY` 0 (the day-level carry). Rival: `HELP_DAY` 1 (helplessness lasts its school day). This is not a
rival test of the family (that is the monthly validation's); it asks only whether the rival keeps every registry target
in band, i.e. whether a refit is needed before it can be a candidate.

## 4. Design

- Unit: seed. Arms: the release base (`OVERRIDE=N_LEARNERS=500`) and the release base plus `HELP_DAY=1`, paired on each
  seed, run by `checks/fast_tier.py`'s own `run()` (the fast world, its PORTABLE settings, `OMP_NUM_THREADS=1`).
- Seeds: the fast tier's 16 spent SD seeds (`fast_tier.SD_SEEDS`: 0-16 except 12). Also the CI command
  `python3 checks/fast_tier.py --with HELP_DAY=1` (seed 0).
- Data: none.

## 5. Detection floor and positivity

- **Floor:** synthetic seeds shaped like the committed reference run (`checks/reference/release-base-n500-seed0.json`)
  with the stored seed SDs: no change (must give 0 leaves); one in-band fast target pushed 4 SE past its nearer edge at
  HELP_DAY 1 (must give 1 leave, that target); the same target out at HELP_DAY 0 and back in at 1 (must give 0 leaves
  and 1 entry; an unsigned rule, any status change across OUT, calls it a leave and is refused). Run before this file:
  all three as required.
- **Positivity:** not applicable (no observational contrast).
- **Power:** 16 paired seeds; the paired SE of a shift is the SD of 16 paired differences over 4.

## 6. Measures and analysis

Per registry target: means m0, m1 over the 16 seeds; s0 the between-seed SD at HELP_DAY 0; the paired shift d = m1 - m0
and its SE. Each arm's pooled mean is classed by the fast tier's rule with the pooled mean's SE (s0/4) in place of one
seed's SD: IN (in band), NEAR (outside by at most 2 SE), OUT (by more). MOVED: |d|/SE >= 3.5. LEAVES: IN or NEAR at
HELP_DAY 0, OUT at 1, the shift toward the missed edge (signed) and |d|/SE >= 2. Held-out statistics are dropped when
each run is saved; none is stored or printed.

## 7. Verdicts (fixed now)

| condition (signed) | verdict string |
|---|---|
| floor fails | `FLOOR FAIL: the leave rule misses its plant` |
| N_LEAVE <= 0 | `HELP_DAY 1 KEEPS THE BAND SET: no registry target leaves its band` |
| otherwise | `HELP_DAY 1 TAKES TARGETS OUT OF BAND: refit the settings they depend on` |
| `fast_tier.py --with HELP_DAY=1` TARGETS fails on 0 targets | `FAST TIER PASSES WITH HELP_DAY 1` |
| otherwise | `FAST TIER FAILS WITH HELP_DAY 1` |

A NEAR status at HELP_DAY 1 is carried to the D-record draft as needing the full-size confirmation D0023 requires.

## 8. Compute

32 fast-world runs, 2 min 37 s each measured (seed 0, one core), on 4 cores: about 21 minutes, each run saved as it
ends. Under the 30-minute ceiling.

## 9. What is returned

`out/reading.json`: per target the two means, s0, d, its SE, the statuses and flags; the counts and verdicts.

## 10. Ethics and consent

Simulation only, no participants.

**Correction after the result (no change to the plan).** The code commit was given as a short hash, which the name
check refuses. It is now the full hash of the same commit, df1bc41556eac9a215edacd2bde1d85d3b5ea8f9.
