# Using the measured stopping curve in the evaluator (not a default)

Source: the stopping-hazard study (its README, `out/candidate_quit_curve.json`, `out/posthoc.json`), 2026-11-12.
It bears on holes `long-session-extrapolation` (rank 6) and `dose-carried-by-quitting` (rank 12). Nothing here changes
world.py, which flight 2 pins, or the evaluator's committed defaults (`levers.yaml`, `evaluate.py`).

## What was measured

On ASSISTments 2012-13 (grades 6-8) and EdNet KT1 (adults), within a learner and holding the error run fixed, a
failure late in a sitting (attempts 9-96) ends the sitting more often than an early one (attempts 1-6). The odds
ratio is 1.72 in ASSISTments and 1.61 in EdNet. `quit_chance` has no position term. The verdict on both corpora is
UNDER-PREDICTS LONG-SESSION STOPPING. The rule's error-run term is about three times too steep: the data give an
OR of 1.15-1.20 for a second consecutive failure and stay flat after that; the rule gives 1.72 and keeps rising.
Stopping after correct answers also rises with length.

## How to use it: an adapter world, not an edit

Add a world to `levers.yaml` (status `sensitivity`, so it never enters a counted range). Then wrap the quit hazard
in the evaluator's own `practice()`, the one place the evaluator applies the rule in a design session (`gslot[0]` is
the session slot, 0-based):

```python
# evaluator-side wrapper; W.quit_chance is not modified
def quit_p(W, b, failed, slot, curve):
    p = W.quit_chance(b, failed, W.MATHS)
    if curve is None:
        return p
    lo = np.log(p / (1 - p))
    if curve.get("k_step") is not None:                        # replace Q_RUN * err_run by the measured step
        k = b.err_run[failed, W.MATHS]
        lo = lo - W.Q_RUN * k + W.Q_RUN + curve["k_step"] * (k >= 2)
    lo = lo + curve["gamma"] * np.log2(max(slot + 1, 6) / 6)   # PLANT(t) = (max(t,6)/6)**gamma
    return 1 / (1 + np.exp(-lo))
```

Values (from `candidate_quit_curve.json` and `posthoc.json`):

| setting | ASSISTments (closer in age) | EdNet (adults) |
|---|---:|---:|
| gamma (floor-calibrated) | 0.43 [0.42, 0.45] | 0.19 [0.18, 0.20] |
| k_step (log OR of k >= 2 vs k = 1) | log 1.20 = 0.18 | log 1.15 = 0.14 |

Run three sensitivity worlds next to `base`:
1. `stop_position`: gamma only. This is the minimal fix for the hole. It makes long sittings lose more learners.
2. `stop_measured`: gamma and k_step. This replaces both terms. The level at k = 1 stays the rule's.
3. `stop_measured_edn`: the EdNet values, as a bound.

Then re-read design (a). If the spaced vs massed difference moves by more than the seed noise between `base` and
`stop_measured`, the comparison depends on how quitting is modelled. In that case report it as carried by stopping
and do not attribute it to spacing. A rough calculation at constant accuracy (posthoc) shows the two corrections
partly cancel in a 24-attempt sitting. At 65% accuracy, completion is .57 under the rule and .51-.60 with both
measured terms. Under the measured terms, learners leave late in the sitting whatever their error run, rather than
in error streaks. Compare completion by prior-attainment tercile, not only the mean.

## Caveats to carry into any report

- The logs record when a sitting ended, not why. A late stop can be a quit, the end of the task, the end of the class
  or a daily cap. After-correct stops rise just as much, so the position term is not a frustration effect.
- Neither corpus is ages 8-11. The direction agrees across both. The size does not (gamma .43 vs .19).
- Licences: ASSISTments is analysis only. EdNet is CC BY-NC 4.0, and the project rule forbids model training. Use
  these values in the simulator as research only. Using them as defaults outside research needs the study published first.
