# D0083 The COVAR-neighbourhood term is on by default in the cold-unit combiner

This default is replaced by [D0084](D0084-within-day-form-term.md) (form within a day on, the COVAR term off).

Recorded 22 Dec 2026. Made by an agent, under the programme's rule for an agent's own pull request and the
maintainer's standing rule that a candidate which passes the adoption rule is adopted without a further decision. A
minor change under VERSIONING.md: a default of the state estimator's cold-unit combiner changes, not the simulated
learners. It ships with D0080 and D0081 in the release after 1.2.0, not before; 1.2.0 is unchanged. No band, target,
plant, reference or fast-tier check changes, so no band review is needed.

**Decision.** `estimator.COVAR_TERM` is `True`. `covar_design(feat, base_logit)` now returns the design with the
neighbourhood score and its indicator (COVAR, ICOVAR) after the forecast logit.

- **What it changes.** Only the design a caller of `covar_design` gets when `covar` is not passed. No other function in
  this repository calls it, so `calibrate`, `run_filter`, every claim and every stored result are unchanged.
- **What it applies to.** A learner's first answer on a never-met unit, after at least `COVAR_MIN_PRIOR` earlier answers.

**The earlier behaviour stays reachable byte for byte:** `covar_design(..., covar=COVAR_TERM_EARLIER)` (`False`) is the
design before this record.

**Evidence.** The research programme's pre-registered development readings on two public corpora, both already spent
(development, not validation), over E3's present default (NEST on, K16 off). The adoption rule was the programme's:
shown better overall on each corpus (the interval's lower end above zero), and in both pre-declared strata (another unit
of the module already met, or none) the lower end above a stated non-inferiority margin. A planted detection floor on
fresh simulated seeds passed before each reading; on the second corpus one of its clauses held at its limit, after one
rerun declared in advance.

- The term passed on both corpora.
- The score passed beyond the indicator on both corpora. On the first corpus that split was made after its reading.

The readings and their numbers are reported with the research release that carries them.

**Rivals disclosed.**

- **The indicator alone** (a neighbour was already met, without how the learner did there): not shown better on the
  second corpus, so it is not offered as an option.
- **Off**: the default before this record.
- **Recent form** (how the learner did on their last answers). Not a registered rival. On the second corpus it overlaps
  most of the term's gain, though the term still added to a base that held it. It is queued as a rival; this default
  may change with that reading.

**Known limits.**

- The claim is predictive. Transfer, a shared cause and allocation give the same gain on a cold unit.
- The combiner's coefficients are fitted on the caller's own training targets; none are shipped.

**Tests.** `checks/test_covar_term.py`, in CI: DEFAULT (new: the default is the term on, bit for bit), OFF (now at
`COVAR_TERM_EARLIER`), ZERO, NOREAD, MAPONLY, BRUTE, ON and GUARDS.
