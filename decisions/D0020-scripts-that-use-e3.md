# D0020 The scripts that use E3: what runs here and what stops

Recorded 24 Nov 2026, when the scripts that call E3 were copied here after E3 itself (D0016), under the move's
instruction that code behaviour must not change except where something is not here.

**Decision.** The 37 scripts that import `model/estimator.py`, at load or inside the function that does their work,
are here: flight 2's driver and its scripts (`flight2.py`, `flight2_loader.py`, `flight2_floor.py`,
`flight2_rivals.py`, `flight2_decomp.py`, `flight2_blrplus.py`, `flight2_assist17.py`, `flight2_a12_recovery.py`,
`flight2_readopen_selftest.py`, `flight2_read_launcher.py`, `flight2_answerability.py`, `score_flight2.py`),
`preflight2.py`, `score_preflight2.py`, `prestage_s_jobs.py`, `checks.py`, the E3 trials (`e3_dfix.py`,
`e3_dfix2.py`, `e3_dfix3.py`, `e3_trial4.py`, `e3_variants.py`), `estimator_recovery_gapobs.py`,
`estimator_recovery_gapresize.py`, `estimator_spread.py`, `realism/realism.py`, `realism/fix1.py`,
`traces/audit_flight1_misses.py`, `traces/realism_fix1_tests.py`, and in `diag/` `missing_switches.py`,
`g6_itemfreq_clipping.py`, `g6_slopes_offset.py`, `g6_v2_diagnosis.py`, `g6_v2_screen.py`, `g7_assist17_bias.py`,
`rate_drift_81.py`, `row80_readouts.py`, `row243_summer_spread.py`. Their paths go through `model/layout.py`
(D0015). Three rules decide what each does here.

1. **E3 is the one here.** These scripts call E3 at its default, which is ACT-R's forgetting law (D0016). The numbers
   their docstrings and registrations record were computed with the law E3 carried before, which is not here, so a
   re-run gives other numbers; that is D0016's change, not this move's. With the same law installed in both, the
   scripts that run here give the source's output (`checks/EQUIVALENCE.md`, section 8). Where a script called E3's
   calibration stages or filter step by their old module names (`gstate`, `calibrate`, `fstep`), it now imports
   `e3_core`, which holds copies of exactly those functions: a substitution that leaves every number as it was.
2. **A path through the earlier law or the first filter engine stops.** Three paths read the earlier law or the
   first build's filter engine directly, and stop with a message saying so: fix `c2` of `e3_variants.py` (a drift
   factor on the earlier law), `diag/missing_switches.py`'s `filter_x` (a copy of the filter that reads the earlier
   law; the rival screen's E3 feed, so that step stops), and `checks.py`'s comparison of E3's own engine with the
   first engine (skipped, with the reason).
3. **Code that lives elsewhere stops where it is needed, naming it.** `layout.need(module, what)` imports a module
   that lives with another study or with the programme's working repository and, when it is not here, stops with a
   message naming it: the first re-flight's driver and scorer (`reflight.py`, `score_reflight.py`,
   `reflight_rehearsal.py`, `reflight_floor_v3_longbins.py`), flight 2's roster safeguard (`flight2_roster.py`),
   flight 1's module (`flight1_bridge06.py`), the gap-term study's development code (`gap_dev.py`), a semi-synthetic
   world (`semisynth.py`) and the state-estimator benchmark's scorer and world (`bench_score.py`,
   `bench_simworld.py`). `layout.outside(name)` stands for a file of another study that a script pins, hashes, reads
   or puts on its import path; the value names it and is no path here. Flight 2's driver imports the re-flight's
   driver at load, so `flight2.py` and every script that imports it at load stop there. Flight 2's registrations
   cannot be reproduced here: its pinned code, its frozen commits and its corpora (KDD Cup half B, the spent half A,
   bridge06, ASSISTments 2017) are not here, and a corpus this repository does not register stops with
   `shared/paths.data_path()`'s message (D0015).

**Smaller changes, all in self-tests or labels.** Flight 2's decision-log gates read the earlier log, which is not
here; their self-tests use this log's id form (`D` and four digits) for their invented ids, and the decision the G7
acceptance named stands as `layout.history("an earlier decision")`. A planted commit in the floor's and G7's
self-tests is `0000000`. Four names that carried a decision id or named a session's scratch area are renamed
(the scratch folder's constant as `SCRATCH_ROOT`, and three constants for what they held); two result keys of `diag/g6_v2_screen.py`
name the diagnosis, not its decision.

**Why.** A script that cannot do its work here should say what is missing, at the step that needs it, and every other
step should run as it did; and a script should not quietly reproduce a number with a law that is no longer the
model's.
