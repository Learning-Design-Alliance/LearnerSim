# D0075 LAPSE-RLC is the default claim reader (an unannounced mastery claim by default)

Recorded 10 Dec 2026. Made and merged by an agent, under the programme's rule for an agent's own pull request, on the
maintainer's decision that this is a minor change (version 1.2.0). No band, target, plant, reference or fast-tier
check changes, so no band review is needed (`tools/check_band_review.py` finds no guarded change).

**What changes.** `model/claim_reader.py`'s switch `CLAIM_READER` moves from `"e3"` to `"lapse-rlc"`. A mastery claim
read with no reader named is now an unannounced claim: on a cell whose component has a taught neighbour, it allows for
the learner choosing a neighbour's procedure (LAPSE-RLC, a logit-normal lapse with recency, learner, component and
practice terms); with no taught neighbour it is E3's decision, unchanged. E3's claim as flown stays available as
`reader="e3"`, named as an announced claim, and is byte-identical to what it was (`checks/test_claim_reader.py`).

**Why.** The claim policy makes the unannounced claim the default and the goal: expertise includes judging when to use
a skill, while a lesson's own exercises announce the component they call for. An announced claim is legitimate but
narrower, and says so. An unannounced claim may be read from evidence that is mostly announced only through a model
that predicts unannounced performance and has been checked for calibration (P4, `formal/README.md`) on unannounced
truth. In a research programme study (claim-lapse-recency), E3's claim read as an unannounced claim over-promised on
unannounced truth, and LAPSE-RLC held P4 at tolerance .05 on fresh simulated worlds, including the claims with a taught
neighbour. Its result is reported with the research release.

**What does not change.** No simulated learner, no world setting, the release base, E3's posterior and every model
output the fast tier reads. The reader is used by no fast-tier statistic or target.

**Version.** Minor (VERSIONING.md): the default of what a mastery claim says changes, not the simulated learners or the
state estimator. It ships in 1.2.0.

**Known limits.** LAPSE-RLC is conservative and narrow: few claims on components with a taught neighbour. Its
coefficients were fitted on one curriculum shape (domains of eight components in a chain, each taught for 45 days);
another curriculum or cohort is a new fit with its own P4 check. The component term needs a cohort working the same
components at the same time.

**Note, 11 Dec 2026: N = 45, not N = 1.** The fit this record adopted chose its recency window N (from {1, 15, 30, 45,
60, 90}, by training likelihood) from one cold start per N. At N = 15, 45, 60 and 90 that start stopped before
converging (a plateau, or a coefficient at its bound) and was reported converged, so N = 1 was chosen. Refitted from
several starts per N with a convergence check (gradient norm, agreement between cold and warm starts, no coefficient at
a bound), every N converges and the same rule picks N = 45 (log likelihood 308 above N = 60's and 765 above N = 1's).
The maintainer decided to ship N = 45 (11 Dec: "Go with N = 45"). `LAPSE_RLC` takes that fit's N, theta and sigma, and
`checks/claim-reader-parity.json` is regenerated from the implementation the reader was ported from. On the worlds the
fit was read on, re-computed (not a new reading), N = 45 also holds P4 at tolerance .05 on first crossings, on those
with a taught neighbour and on the day-120 read, with slightly fewer claims (343 first crossings with a taught
neighbour, against 392 at N = 1). The default reader, its condition and E3's claim (`reader="e3"`) are unchanged. Band
review: `model/reviews/2026-12-11-band-review-lapse-rlc-n45.md`.
