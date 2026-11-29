# D0036 A switch for carry-over of past learning conditions (COND_LEVEL, CARRY_KAPPA, CARRY_TAU; off)

Recorded 28 Nov 2026. Decided by the maintainer (David) on 27 Nov 2026: V1 ships the mechanism as a switch that is off
by default and byte-identical when off, with the gap disclosed; it is turned on and validated in the next release. A
switch only: the release base (B1, D0029-D0031) does not change.

**Decision.** `model/world.py` gains three constants, all off by default:

- `COND_LEVEL` 0.0: the cohort's learning-conditions level at build, `w.cond` (b-equivalent SD units). A harness may
  change `w.cond` during a run; nothing in the model does.
- `CARRY_KAPPA` 0.0 and `CARRY_TAU` 360.0: the learning rate and working capacity act at an effective level
  `eff = (1 - CARRY_KAPPA) w.cond + CARRY_KAPPA w.cond_hist`, where `w.cond_hist` starts at the cohort's level and moves
  `(w.cond - w.cond_hist) / CARRY_TAU` each school day. `rate()` is multiplied by `exp(RATE_B eff)` and
  `World.capacity()` gains `0.8 eff`.

Only when `COND_LEVEL` or `CARRY_KAPPA` is not 0 is anything applied, and only when `CARRY_KAPPA` is not 0 is the record
updated. With `w.cond` steady the record equals the level, so `CARRY_KAPPA` alone changes nothing. Summer,
interventions and class or teacher changes do not move `w.cond`: which of them is a change of conditions is the next
release's design question.

**Why.** When a cohort's learning conditions change, the model's standing on the next grade's content follows the new
conditions within months: a past gap keeps about 6% of itself on the next grade's test, where a one-year teacher effect
keeps about half (Chetty, Friedman & Rockoff 2014b; the next-year band .20-.60). Lesson preparation is relative within
a cohort, so a cohort's shared history cannot carry through it, and new content starts near zero, where the ceiling
barely binds. A screen of three candidates (readiness from knowledge, against the cohort's own mean and against a fixed
reference; a slow history on the ceiling; a slow history on the rate) passed only the last: at kappa .5 it keeps .405 of
the gap (N 150, two seeds), with both guards holding (districts keep their standing; no fan-out). A registered one-year
run (N 250, spent seeds 0-7) read PERSISTS AS OBSERVED at kappa .5, tau 360: .390 [.360, .420]. The two constants have
no source of their own, and a one-year test does not identify `CARRY_TAU`.

**Checks.**

- Off is byte-identical (`checks/test_v1_switches_identity.py`, with D0037's switch): the code before and after at the
  defaults give the same bytes in every array of the world and the same main-stream state after 50 school days and a
  targeted lesson, on world.py's defaults and on the release base's full override, seeds 0 and 1. The whole run agrees as
  well: `patterns.py` at 500 learners, seed 0, on both codes (world defaults, and the release override), gives the same
  value for every one of the 729 statistics and the same printed summary; only the version tag and wall time differ. So
  the release fingerprints, the calibration and row 31's ensemble stand without a re-run.
- Equivalence with the screen's wrapper (`checks/v1_switch_equivalence.py --carry`): `COND_LEVEL` -1 or +1,
  `CARRY_KAPPA` .5, `CARRY_TAU` 360, `w.cond` set to 0 on day 151, N 150, seeds 0 and 1, persistence read as the screen
  read it: .4052126 against the screen's .4052126, the same to every printed digit, with the guards the same as well
  (slope of day-330 on day-150 standing .983, asymmetry +.026); passes within .01.
- Registries: three structural, unsourced entries in `constants.yaml`; a `carry-over` entry in `mechanisms.yaml`
  (status screened, rung none, tier insufficient; rivals: readiness from knowledge and a slow history on the ceiling,
  both failed the screen). Adding two mechanisms re-derives the subsystem map, so `subsystems.py --write-yaml` moved some
  other mechanisms' isolation blocks and boundary buses (derived fields; no mechanism's form, rung or support changed).

**Next release.** The maintainer's standing decision adopts a default-off switch on for the next release once its
held-out check passes. Still to come: a multi-year design for `CARRY_TAU` (two- and three-year targets), the design of
what changes the level, and a fresh held-out check not yet read. Disclosed in `model/out/release/disclosures-draft.md`
section 47.
