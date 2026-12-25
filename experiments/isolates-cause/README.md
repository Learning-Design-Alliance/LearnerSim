# Why do too many simulated learners end up with no help tie?

Plan: `preregistration.md`; `amendment-1.md` (after an independent review, before any counted run) governs where they
differ. Code: `run.py`. Results: `out/reading.json`, `out/runs/`. Fast world (500 learners). Simulation only; no default,
band or target changes here.

## Question

`M4N_isolates` is the share of a class who name no helper and are named by nobody. It reads above its band, [.02, .10].
Is that because D0064 (5 Dec 2026) lowered how often learners ask classmates, because the count threshold is off, or
because of the network's shape?

## Result

**Asking fell under D0064, and that is where the excess comes from.** Final verdict: `THE ASKING RULE: D0064 lowered peer
requests, and with it reverted the threshold names the source's number`.

| arm | isolates (SE) | seeds | peer requests a learner, year 2 |
|---|---|---|---|
| release | .161 (.005) | 12 | 38 |
| all D0064 constants put back | .031 (.002) | 12 | 62 |
| `ATT_ETA0` alone put back (3.4 to 0) | .023 (.004) | 6 | 146 |
| `ASK_DT` alone put back (.22 to 0) | .750 (.010) | 6 | 5 |
| `G_LESSON` alone put back | .173 (.004) | 6 | 35 |
| `G_PRACTICE` and `G9_M1_S1` put back | .143 (.007) | 6 | 39 |

The other strings, as registered:

- `Q1 D0064 ACCOUNTS FOR THE EXCESS: reverted whole, M4N_isolates is at or below .10`
- `REQUESTS FELL UNDER D0064`; `REVERTED BASE ON CALIBRATION` (2.69 named on average with it reverted, 1.54 on the release;
  the source has 2.47)
- `Q2 ATT_ETA0 UNDOES MOST OF D0064'S EFFECT ALONE`; `Q2 ASK_DT DOES NOT UNDO HALF OF IT ALONE; RAISES ISOLATES`;
  `Q2 G_LESSON DOES NOT UNDO HALF OF IT ALONE`; `Q2 G_PRACTICE+G9_M1_S1 DOES NOT UNDO HALF OF IT ALONE`
- `Q3 VOLUME ONLY: at the source's mean named the isolate share is at or below .10 (expected; does not show the measure is
  at fault)`
- `D MOST ISOLATES: C asked a friend, under the threshold`: 787 of 968 isolates asked a friend, but no friend often enough
  to count; 147 have no friends; 34 have friends and never asked one.

71 of 71 checks of the script passed. Phase 3 of the plan (`WHO_KNOWS`) was not called for and was not run.

## How the two constants fit together

`ATT_ETA0` makes every practice item easier as attempted, which D0064 needed to bring practice accuracy to its sources. The
learner's judged chance of success includes it, so learners feel surer and ask less. `ASK_DT` was fitted with it to bring
asking back up. It brings back only part: requests are 38 a learner, against 62 before.

## What this does and does not say

- **It is not a case for undoing D0064.** Putting `ATT_ETA0` back alone would undo its fix to practice accuracy, and gives
  146 requests a learner, far past the 62. None of the 13 gated fast targets leaves its band in any arm, but practice
  accuracy is not one of them.
- The direct remedy to test is the ask rule itself: a larger `ASK_DT`, or a judged chance of success that leaves
  `ATT_ETA0` out. Either changes default behaviour and needs its own plan, with practice accuracy and the help-seeking
  targets read. That is a maintainer's choice.
- "Reverted" means today's base with D0064's constants put back, not the world before D0064.
- `G_PRACTICE` and `G9_M1_S1` were put back together, so they cannot be told apart. The single-constant arms have six seeds.
- The threshold of 7 requests was set on the model of 31 Oct 2026, not by the source, which asked pupils to name helpers.
