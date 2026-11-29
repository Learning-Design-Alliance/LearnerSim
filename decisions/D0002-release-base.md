# D0002 The release base

Recorded 23 Nov 2026 (the base itself was set on 22 Nov 2026). Decided by the maintainer (David).

**Decision.** The release base is the set of world settings every study reads its comparisons on, unless the study
says why not. It is defined once, in `model/release_base.py` (`REL`, with `REL_OVERRIDE` in the form the `OVERRIDE`
environment variable takes, and `HARNESS` for the evaluator flag read with it). A study imports it rather than
retyping it; a study that reuses stored runs checks the runs' settings with `assert_settings()`. `world.py`'s own
defaults are still the model before these settings, so running `world.py` with no override gives the older model.

| settings | value | decision |
|---|---|---|
| `G9`, `G9_F1_SESS`, `G9_F1_RTRACE` | 1, 4, True | D0005 |
| `G9_R102`, `G9_R102_AS`, `G9_T1` | 1, 0.0625, 1.7435547991921907 | D0006 |
| `OCC_SD` | 0.32 | D0007 |
| `FACT_FIX`, `FACT_FIX_GROWTH`, `FACT_FIX_SHOWN` | 1, 1, 1 | D0008 |
| `QUIT_CURVE` | 2 | D0009 |
| `R56_POT` | 0.11248 | D0010 |
| `R188_RED`, `R188_KNOWN`, `R188_TAU`, `R188_RED_C` | 2, 4, 0.0, 32.0 | D0011 |
| `WD_CLOCK`, `R401_CS`, `R401_T`, `R401_SIGMA`, `R401_RHO`, `R401_TS`, `R401_IOTA`, `R401_TAU`, `R401_BRANCH` | 1, 1, 13.649, 1.0, 0.0, 1.896, 0.0, 0.0, 0 | D0012 |
| `evaluate.R58_DESIGN_FIX` (harness flag) | True | this record: a design correction in the pattern evaluator, which is not in this repository yet |

**Why.** Before the base was defined in one place it was retyped in each study script (at least nine copies, some
missing a setting), and two readings were made on runs that used the world's defaults instead of the base. Defining
it once, and checking stored runs against it, makes a reading on the wrong base fail loudly.

**Changing the base** is a new decision: edit `REL` in the same commit as the record, and name the record in `SOURCES`.

`R401_SD` 3 was added to the base by D0025 (24 Nov 2026).
World.py's defaults became the release base by D0026 (24 Nov 2026).
