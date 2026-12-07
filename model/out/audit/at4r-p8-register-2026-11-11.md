# AT4_r and P8_pre_post registration: re-pin, helper hash, quitting check (11 Nov 2026, Denver)

Registration agent for the two frozen single-mechanism tests (rival_attribution_rc.py, frozen an earlier commit;
rival_spacing_p8.py, frozen an earlier commit). Prior committed alone first: out/ledger/prior-at4r-p8-register.json.
Aggregates: at4r-p8-register-2026-11-11.json beside this file. Nothing was registered and no counted, refit or
confirmation job ran; seeds 118-177 are untouched (holdout.yaml lists them as named, not reserved).

**Outcome: STOPPED.** Both tests are blocked by one file neither of them owns, and P8 is also stopped by its quitting
check.

## 1. Re-pin: the base world is unchanged

world.py is identical at both freeze commits (sha256). Main's world.py adds only default-off
switches (GAP_DROP, GAP_DROP_OBS, SPARSE_ITEMS, SLOPE_HET, AGE_CYCLES, V8_ADOL, the ablation switches, the
defect fixes). response.py, the one file world.py reads, is unchanged. The world-state hash
(traces/ablation_switch_tests.py --one: every World field after build plus 365 school days, summer at day 180,
N 1,500, spent seed 0) is identical, frozen world.py against main's, for all 13 arms the two tests run: AT4_r full,
bundle, path_quit, path_sc, path_val, msw0 (= the rival world at base constants), a stage-B box corner; P8 full,
space_off, a rival A point, a rival B point, no_attribution, no_growth_coupling (through the cc install). 13 of 13.
Three frozen-side processes were killed by the memory limit on the first pass and re-run alone; all three then
matched.

patterns.py changed since the freezes only in the empty-ES1 case (not-computable instead of a raise),
which leaves non-empty outputs byte-identical. targets.yaml and target_uncertainty.py: the P8 selftest's staged-record
check passes (P8_pre_post still centre [sealed], sd [sealed]); AT4_r's staged record was not re-read beyond the selftest.

## 2. The blocker: the frozen helper's bytes changed on main

Both tests hash-check rival_coupling_cc.py against... (AT4_r: FROZEN_DEPS in the selftest and in every
gate; P8: RCC_SHA in the no_growth_coupling install and so in its selftest). On main it is...: merge 
(11 Nov) kept main's one-word docstring change "PROCESS 47" -> "PROCESS 48". The code is otherwise identical.

- AT4_r selftest at main: FAIL at its first assertion ("frozen helper changed"). Its gate would VOID every phase.
- P8 selftest at main: FAIL at the cc install ("cc file changed"); the install checks before it pass. A failed
  selftest at the adopting commit voids P8 (its section 12).
- Probe, in a throwaway worktree with only rival_coupling_cc.py set back to its pinned bytes (never committed): both
  selftests PASS, AT4_r's identity checks reproduce the frozen floor's (0, 0, 0, 2 bookkeeping fields, 35).

rival_coupling_widebox.py and the fade-out records pin the same hash. Restoring the helper's pinned bytes (one word)
is the smallest change that makes every frozen study's check true again; it edits another study's file, so it is the
main session's call, not this agent's.

## 3. P8: can quitting move its statistic the way it moved the evaluator's spacing result?

The evaluator's case ([evaluator/out/a-spaced-retrieval.md](../../evaluator/out/a-spaced-retrieval.md)): the design gave the massed arm one 24-attempt session, so
the quit rule ended far more of it (completion .25 against .58), and switching quitting off removed the spaced
advantage (+.016 -> -.001) while switching the spacing rule off did not. That asymmetry was imposed by the design.

Code reading: P8's arms (full, space_off, rival A, rival B, the specificity arms) all run the same school_day: the
same 2 or 4 assigned items a day, the same optional-practice rule, the same quit rule. No arm sets a session length or
a quit input. So the evaluator's mechanism, a design-imposed difference in practice lost to quitting, is absent.

But quitting is not held equal: it responds to each arm's errors and attributions, so it can differ downstream. The
diagnostic measured that without scoring any test (no P8_pre_post, no test score, no latent correlation computed):
main-stream worlds, spent seeds 0-9, N 1,500, full and space_off, each also with quitting off (Q0 -50, the evaluator's
no_quitting). Year 2, the window between P8's two sittings:

| arm | maths attempts per learner | share of practice days ended by quitting |
|---|---:|---:|
| full | 575.9 | .205 |
| space_off | 558.0 | .176 |
| full, quitting off | 649.3 | 0 |
| space_off, quitting off | 619.3 | 0 |

- space_off practises 3.1% less than full (range -3.3% to -2.7% over 10 seeds) and quits 14% less often (relative;
  -16% to -12%).
- With quitting off in both arms the practice gap is wider (-4.6%), so quitting does not create the gap (it comes from
  the accuracy-driven assignment and optional practice); quitting narrows it, because full loses more practice to
  quitting (12.8%) than space_off (11.0%).
- Per learner, year-2 practice in the two arms correlates .84.

Against the rule written before the run (prior file): MOVABLE BY QUITTING if practice volume differs by more than 2%
or quitting by more than 10% relative. Both fire (3.1%, 14%). So, by the pre-stated rule, P8 is not registered. In
plain terms: the evaluator's design artefact is not present, but quitting differs between the arms by a seventh and
the comparison cannot yet say that P8's spacing difference does not partly run through it.

Design change needed before P8 registers (an amendment to the frozen test, with its own review): add a
quitting-held-equal pair to Q2 and Q3, either both arms with quitting off (Q0 -50) or the full arm's quit decisions
replayed in the other arms, pre-registered as a sensitivity whose verdict is attached to Q2 and Q3 ("carried by
quitting" if the paired difference loses most of its size there). The quitting-off pair still differs in practice by
4.6% through assignment and optional practice; whether that dose difference counts as the spacing mechanism's own
consequence should be stated in the amendment. Also to note there, unchanged: rival A was built without
no_forgetting (which did not stop forgetting); NO_DECAY now exists and stops it; the frozen rival is not
changed by this note.

## [sealed] What AT4_r would conclude when it runs

AT4_r is one concurrent correlation: the test can show the forward and reverse accounts are indistinguishable on it,
not which way causation runs. AT4_r and AT5_d share a source (Sisk et al. 2018) and count as one source in any core.
The four registration decisions (R1 as the intended reverse-causation rival with R2 added; the staged band adopted;
seeds 148-177 on the seed ledger; the selftest re-run at the pinned commit) were not written into a
registration.json, because decision (d) cannot be recorded as true while the selftest fails.
