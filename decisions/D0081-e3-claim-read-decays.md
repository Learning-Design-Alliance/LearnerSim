# D0081 E3's claim read decays the evidence to the claim time by default

Recorded 21 Dec 2026. Made and merged by an agent, under the programme's rule for an agent's own pull request and its
pre-registered decision rule. A minor change under VERSIONING.md: the state estimator's claim read changes, not the
simulated learners. It ships with D0080 in the release after 1.2.0, not before; 1.2.0 is unchanged. No band, target,
plant, reference or fast-tier check changes, so no band review is needed.

**Decision.** `estimator.sites_at`, the claim read that turns a run's evidence history into each component's evidence at
a claim time, now decays that evidence to the claim time by default (`CLAIM_READ = "decayed"`). It applies the forgetting
law's discount (`FORGET.claim`) from each component's last update, whatever the filter did between answers. Before this
record a run filtered without `decay_read` (the filter's default, the lazy filter) was read as last updated, so a
claim made long after a component's last answer read that component as it stood then.

- The filter is unchanged. `run_filter`'s predictive for each answer, its evidence history and its `decay_read` option
  are as before; only the read at a claim time changes.
- On a run with `decay_read` the claim read is unchanged: it already decayed to the claim time.
- NEST's shared level and the random-effect option's effects, added by `claim_level`, do not decay; they are added as
  stored, as before.

**The earlier behaviour stays reachable byte for byte.** `sites_at(..., read="filter")` (`CLAIM_READ_EARLIER`) is the
claim read before this record: decayed when the run decays before reading, else as last updated. Every script here that
produced a stored result passes it: `estimator_recovery.py` and `diag/e3_forgetting.py`, and the state estimator's
checks that compare the lazy read with the exact posterior (`model/checks.py`). The fast tier and the state-estimator
smoke test are unchanged: they read claims through those scripts, or not at all. `formal/replay/replay_public.py` reads runs with
`decay_read`, so its claims are unchanged.

**Evidence.** The research programme's pre-registered study, on fresh simulated seeds with known claim truth, under
the claim-tail calibration premise P4 (formal/README.md) at tolerance .05, first crossings, with a planted detection
floor. It read each claim rule (E3 alone, NEST's component posterior, NEST with the shared level) both ways, on a world
with a moving learner state and forgetting and on a world without forgetting. Its registered rule was: if the decayed read with
the shared level holds P4 on both worlds and the lazy read does not, claim reads decay by default.

- The decayed read held P4 for every rule on both worlds.
- The lazy read failed P4 on the moving-state world for every rule: claims made at the lazy read promised more than
  the state at the claim time delivered.
- The decayed read issues fewer claims, since evidence that has decayed no longer clears the claim's cut. P4 does not
  count that loss of coverage; it is disclosed with the study.

The study, its numbers and its limits are reported with the research release that carries them. The models were
calibrated with the lazy filter and read decayed, as a caller of this default would.

**Rivals disclosed.** The lazy read (`read="filter"`) stays an option. A filter that decays before every answer
(`run_filter(decay_read=True)`) is a different, earlier option that changes the filter, not only the claim read; this
record does not change its default.

**Tests.** `checks/test_e3_claim_read.py` (in CI): EARLIER (`read="filter"` is the code before this record, byte for
byte, on lazy and decay_read runs), DEFAULT (the default equals the earlier read of the same run with decay_read set),
DECAY-RUN, SHRINK (one discount in (0, 1] on Q and Sv, N unchanged), LATER (the decayed evidence never grows as the
claim time moves later past every answer) and GUARD, as Hypothesis properties.
