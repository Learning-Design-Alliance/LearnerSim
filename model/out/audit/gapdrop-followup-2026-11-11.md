# The session-start drop finished: new GAP_DROP defaults and a drop on the observed answer (11 Nov 2026)

Items `finding-gap-term-simulator` and `e3-simulator-alignment`. Follows (`gapdrop-resize-2026-11-11.md`). Build
and check only: no estimator or E3 run.

- Prior, design, targets, tolerances and verdict rule: `out/ledger/prior-gapdrop-followup.json`, committed alone before
  any edit or run.
- Code: `world.py` (defaults, `GAP_DROP_OBS`), `estimator_recovery_gapobs.py` (driver; the answer measure is
  `estimator_recovery_gapresize.py`'s, imported unchanged), `checks.py` (`GapDropObs`).
- Outputs: `out/estimator/gapobs/` (identity record, I3, derivation and check worlds), `out/estimator/gapobs-check.json`.

## Verdict (by the registered rule)

**`LONG-GAP DROP BUILT (GAP_DROP_OBS step 0.22 dose 0.45; answer-level check 1 d 0.313 vs 0.300 +/- 0.050; 2-3 d 0.444
vs 0.421 +/- 0.063; 4-7 d 0.507 vs 0.515 +/- 0.077; 8+ d 0.778 vs 0.716 +/- 0.107; not-return contrast at most 0.035)`**

## (1) GAP_DROP's defaults

`GAP_DROP, GAP_STEP, GAP_DOSE = 0, 0.15, 1.45` (was 0, .17, .2). The switch stays off by default.

Identity (SHA-256 over every World field and the RNG streams, seed 0, 180 school days, against origin/main's world.py
at an earlier commit; `out/estimator/gapobs/identity.txt`):

| check | result |
| --- | --- |
| I1 off, defaults (also with the new switch's sizes overridden, switch off) | IDENTICAL |
| I2 new `GAP_DROP=1` against old `GAP_DROP=1,GAP_STEP=0.15,GAP_DOSE=1.45` | IDENTICAL |
| I3 full answer-check world (seed 0, OBS 0, 4,000 learners, days 0-179), new code | off log, on log: both equal the committed hashes |
| negative controls (`GAP_DROP=1` at .17 / .2; `GAP_DROP_OBS=1`) | DIFFERENT |

`constants.yaml` updated (GAP_STEP, GAP_DOSE; three new entries) and relined; `constants_registry.py --check` 0
problems; `code_anchors.py --check` every anchor resolves; `out/ledger/subsystems.json` re-exported.

## (2) GAP_DROP_OBS

**Design.**
- Switch `GAP_DROP_OBS` (default 0), sizes `GAP_OBS_STEP`, `GAP_OBS_DOSE`.
- Same day return as `GAP_DROP`: the first short answer on a component on a calendar day after practice on an earlier
  day.
- The success draw uses expit(logit(p) − step − dose × (log(1 + gap) − log(1 + 1/24))). Here p is attempt's final
  probability: after the known-state mixture, the observation layer, and the guess, copied-answer and confusion
  floors. The elimination draw reads the same draw.
- p itself is unchanged elsewhere: the effort bonus, attribution, help and guessing read the learner's own p. It is a
  loss in what is observed, not in state or expectancy.
- No draws: off is byte-identical; on is paired draw for draw with off.
- Independent of `GAP_DROP`. The long-gap world is `GAP_DROP_OBS=1` alone.
- Known cost: a floor-set probability (a guess, a copied answer) is pushed below its floor.

**Derivation** (seed 0, OBS 0; the prior's rule). At the sourced sizes (.17, .2) the realised drop was .175 / .230 /
.247 / .372 against offsets of .300 / .421 / .515 / .721. That is an attenuation of .58 / .55 / .48 / .52: misconception
errors, gamed answers, non-collapsibility and the not-return contrast. The share-weighted fit gave (.223, .449), rounded
to (.22, .45). Its world read .310 / .442 / .497 / .754, every bin inside tolerance, so no refinement was run. Two
on-worlds were used of the four allowed.

**Answer-level check** (seeds 0, 1 × OBS 0, 1, each paired with its off world; realised = day-return contrast minus
the not-return contrast):

| bin | pooled | target | tolerance | result | per world (s0o0, s0o1, s1o0, s1o1) | outside derivation |
| --- | --- | --- | --- | --- | --- | --- |
| 1 d | .313 | .300 | .050 | pass | .310, .308, .317, .318 | .314 |
| 2-3 d | .444 | .421 | .063 | pass | .442, .442, .444, .447 | .444 |
| 4-7 d | .507 | .515 | .077 | pass | .497, .512, .503, .516 | .511 |
| 8+ d | .778 | .716 | .107 | pass | .754, .762, .802, .792 | .785 |

- The not-return contrast is .024-.035.
- The raw return contrast is 1 d .33-.35 and 8+ d .79-.84.
- Every bin is planted. The short bins sit about .01-.02 above target, and 8+ d sits .06 above, inside its tolerance.
  Out of the derivation, 8+ d reads .785, which uses .069 of its .107.

**checks.py** passes (152 tests, 6 skipped). The new `GapDropObs` class checks four things:
- the defaults;
- off is byte-identical to attempt with the switch's hunks reverted;
- on, the main stream is unchanged, non-returns are untouched, and some returns lose a success while none gains one;
- two mutants are caught (the drop on every short answer, and on none).

c4e's base edits now revert `GAP_DROP_OBS` first, and two c4e mutants name `p_y`.

## Priors against outcomes

| prior | p | outcome |
| --- | --- | --- |
| I1 off byte-identical | .95 | yes |
| I2 worlds reproduced | .95 | yes |
| I3 committed log hashes reproduced | .90 | yes (both) |
| derivation fits every bin on the derivation world | .70 | yes (second world) |
| check passes 1 d / 2-3 d / 4-7 d / 8+ d | .85 / .82 / .75 / .65 | yes / yes / yes / yes |
| all four bins and divergence | .50 | yes |
| verdict BUILT / EXCEPT / STOPPED | .50 / .40 / .10 | BUILT |
| derived sizes above the sourced ones | .85 | yes (.22 / .45 against .17 / .2) |
| not-return contrast .03-.10 in every world | .60 | no (.024 and .027 on OBS 1) |

## What it is for

The second E3 trial's gap variants can now be judged on a world that carries the sourced dose at every gap. That world
is `OVERRIDE=GAP_DROP_OBS=1`, at the default sizes. `GAP_DROP=1` remains the eta form: sized to answers up to 3 days,
under-planted beyond. No E3 run was made here, so whether E3 recovers a long-gap dose is still untested.

## Run record

- Ran: 8 identity worlds (1,500 learners, 180 days), the I3 pair, 2 derivation pairs and 4 check pairs (4,000
  learners, days 0-179).
- Each world took about 1 minute.
- Local only, at most 2 jobs at nice 19, one thread each, each gated on 4.5 GB available.
- Spent seeds 0 and 1. $0, no corpus read, no rows written (tallies in memory).
