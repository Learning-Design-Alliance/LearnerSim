# Chunking's isolation test (rig 1, block B07): re-run decision and fresh-eyes audit of levels 1-4

5 Nov 2026, claude/unspecified (worker; no part in the B07 rule or run, the chunking equation audit or CHUNK_1104).
Flight-1 readiness lists "rerun chunking's isolation test until it passes at C2" (criterion b, subsystem `structure`).
The B07 rule and result are in traces/windtunnel_B07.md (FAIL on 4 Nov: P10_spurt mean [sealed] against >= [sealed],
P10_var_ratio [sealed] against >= [sealed]; byte identity held; null no events). PROCESS 28: no parameter, form or theory
triage of this miss before levels 1-4 are audited by a fresh reader. Nothing here is tuned, and no held-out value is a
target of any change.

## Rules, written before the checks

**Re-run (PROCESS 34 (1), (2)).** B07 replays the live run: with byte identity holding, the block's statistic equals
the integrated statistic by construction (windtunnel_B07.md). So: if world.py at defaults is unchanged in effect since
the 4 Nov run, and the current base's own P10 values on seeds 0-2 (N = 1,500) equal the B07 values exactly, the re-run's
outcome is already known (FAIL, the same numbers) and the run is skipped; the slices are re-checked with
`windtunnel_block.py --check` (seconds). Otherwise B07 is re-run on spent seeds 0-2. Prior P(re-run passes) = .01.

**Audit rule per level** (a level is "clear" only if its check finds nothing that alone would make the test unable to
pass or unable to count):
1. *Target*: each B07 target must be a clause that can decide a pass under PLAYBOOK 4.4 (firm evidence on an adequate
   band = acceptance test). A report-only or fit-band clause cannot pass or fail a gate.
2. *Harness*: the statistic must measure the block's own contribution (rig 1's job: the block alone, boundary inputs
   driven) and match the source's estimand field by field, or declare the mismatch.
3. *Arithmetic*: the statistic's code (patterns.p10_chunks) must compute what targets.yaml says, and the observed size
   must be what the block's own update implies (closed form from TAKEOVER).
4. *Code*: the block's code must do what its spec says (mechanisms.yaml claim, I3/I3b design text); any confirmed
   disagreement is a code-level miss whatever P10 reads.

Disclosure: these rules were written after the auditor had located (and so seen) targets.yaml's P10 grades and the
chunking equation audit, and rules and findings went into this file in one sitting; no model run was made for it.

Prior, before the checks: P(at least one level of 1-4 alone explains why the test cannot pass at C2) = .6.

## Re-run check

- world.py since the B07 run (4 Nov 23:33 UTC): one commit (5 Nov) adds three switches, OCC_SD,
  CURRIC_LESSON and RATE_COMMON, each default 0 and byte-identical off; none touches the B07 slice.
- `windtunnel_block.py --check` (5 Nov): B07 still resolves to attempt() 1832-1833 and 1853-1866, the same stores.
- The current flight-1 base (`base-f1`, run 5 Nov) reads P10_spurt [sealed], [sealed], [sealed] and P10_var_ratio
  1.052123, 1.004633, .983983 on seeds 0-2: equal to B07's block values to every printed digit (out/windtunnel-rig1.json).

So the re-run is **skipped**: its outcome is the 4 Nov FAIL with identical numbers (prior .01, no reason to spend
three full-size runs on it). Reading the existing runs instead cost no core-time.

## Audit findings

1. **Target: not clear (decisive).** Both B07 targets are graded **hazy** by two blind graders (targets.yaml
   P10_spurt and P10_var_ratio, clause `dir`, code QUAL): van der Maas & Molenaar (1992) list spurts and anomalous
   variance as qualitative catastrophe flags and print no size; the floors .05 and 1.15 are not in the source. Under
   PLAYBOOK 4.4 a hazy clause is report-only and "never blocks and never credits". So B07 has **no target that can
   decide a pass**: rerunning it "until it passes at C2" is unreachable by rule, not by the model, and a B07 pass would
   not count even if it came. The B07 rule (4 Nov) predates the grading (5 Nov), so it was correct when written.
2. **Harness: not clear.** (a) Under full replay the block's answers are a boundary input: the statistic is the
   integrated one by construction, so even a pass would validate the integrated model, not the block alone (the trace
   says so). (b) Three declared mismatches stand: the harness aligns on the latent formation day (pK first >= .5),
   which the source would have to detect from data; it scores any after-minus-before rise, including the smooth
   acceleration the source says is not a jump (p. 401); and daily-accuracy variance carries binomial variance that
   moves with attempt counts. Not a bug, but the statistic cannot separate a jump from the block's logistic rise, so a
   size floor on it tests nothing the source claims.
3. **Arithmetic: statistic clear; size check open.** p10_chunks computes what targets.yaml states (10 school days
   after minus 10 before, the formation day excluded on both sides; variance in days 10-0 over 30-20 before; events with
   data in both windows). Closed form: logit(pK) rises by exactly TAKEOVER = .12 per composite attempt (dp = a p(1-p)),
   so with n attempts on the edge in each window the mean pK differs across the crossing by about .03 (n + 1), and the
   spurt is about g x .03 (n + 1), g the chunked-versus-worked accuracy gap. With g = .42 (the chunking audit's seed-0
   trace, on an older base) one attempt per window already gives about .025 and .05 needs n of about 3; the observed
   .004-.013 is below even the one-attempt value. So either g is much smaller on the current base (about .1-.2) or the
   windows mix in attempts the route does not reach. Not resolved here (it needs a traced run of g and n per event); it
   does not change the conclusion, because level 1 already makes any P10 value unable to count.
4. **Code: not clear.** out/audit/chunking.md §2(a) confirmed a code/design disagreement: after discovery pK grows on
   every composite attempt, used or not (spec: "takes over logistically with use"); 22% of pK growth came from attempts
   that never used the route. The fix exists as `CHUNK_1104` (default 0, not registered). mechanisms.yaml already names
   it as chunking's C2 blocker. It does not rescue P10 (seed-0 N 500 trace: P10_spurt [sealed] -> [sealed], var ratio [sealed] ->
   1.029), but chunking cannot reach C2 at any rig while it stands.

**Conclusion.** Levels 1 and 4 each alone stop chunking reaching C2 through B07, and level 2 limits what a B07 pass
could mean. Nothing here licenses parameter or form triage: TAKEOVER or the windows tuned toward .05 would be tuning to
a hazy, held-out row. The isolation route for chunking is: (i) chunking goes the route, flown as the flagged
uncertainty `untested-chunking` (no isolated test with a decision-capable target exists; its spread report is its null
against flight 1's proxies); (ii) CHUNK_1104 goes to registration as a level-4 correction on its own evidence (not
P10's); (iii) an isolated chunking test returns only with a target graded firm or soft (for example a sourced
practice-count to automation curve, I3 9.1 / Rickard 8.3), driven in `schedule` mode so the answers are not replayed.
Audit prior .6; outcome: yes (levels 1 and 4).
