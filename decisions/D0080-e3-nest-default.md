# D0080 E3's nested learner level by default, and the shared-level claim rule

**The default is replaced by [D0090](D0090-e3-fading-read-and-level.md): the level is off by default. The claim rule stands for a
model that has the level.**

Recorded 20 Dec 2026. Made and merged by an agent, under the programme's rule for an agent's own pull request and the
maintainer's standing rule that a candidate which passes the adoption rule is adopted without a further decision. A
minor change under VERSIONING.md: the state estimator's default changes, not the simulated learners. It ships in the
next release after 1.2.0, not before; 1.2.0 is unchanged. No band, target, plant, reference or fast-tier check changes,
so no band review is needed.

**Decision.** `estimator.calibrate` turns E3's nested learner level (NEST, the option added before this record) on by
default, and claims add its shared level by default:

- **The variances, per corpus.** `calibrate(nest="default", nest_select=at_sel)` chooses (su2, sd2) by `select_nest`
  on `at_sel`, an `Att` of selection learners kept apart from the calibration learners, over the grid
  `NEST_GRID_U` x `NEST_GRID_D`. This is how the readings below chose them.
- **With no selection set**, the variances are `NEST_DEFAULT`, su2 .1 and sd2 .025: of the grid's points, the one whose
  smaller gain over E3 across the two corpora's selection sets was the largest (the maximin).
- **Set on the finished model.** NEST is added to the calibrated model (`m.meta["nest"]`; `m.meta["nest_default"]`
  records the source, "select" with the scores, or "fallback"). Items, prior and every other field equal
  `calibrate(nest=None)`'s bit for bit.
- **The claim rule.** `claim_level(o, at, l_idx, T)` is the claim rule's single entry point; `CLAIM_LEVEL` "shared"
  adds the shared level's posterior mean and variance (`nest_claim`) to every component's claim-time state and
  variance. For a random-effect run it adds `re_claim`'s effects, as before. Rule "component" reads the component
  posterior alone.
- **Where NEST is not built or not read, the default resolves to off** and `m.meta["calibrate_defaults"]` says so:
  the graph prior, K16 loadings and item variances (not built), a grading likelihood and the gap term (not read). An
  explicit NEST where it is not built raises. At run time, a default NEST beside the format offset, the random-effect
  option, the graph prior or K16 resolves to off and the output says so (`out["nest_off"]`); an explicit one raises.

**The earlier behaviour stays reachable byte for byte.**

- `calibrate(nest=None)` is the calibration before this record. `E3_BEFORE_NEST` (D0078's calibration),
  `E3_EARLIER` and `E3_POOL_K16P` now carry `nest: None`.
- `run_filter(nest=NEST_OFF)` runs E3 on a model that has NEST; a model calibrated before this record has no "nest"
  and runs E3 as it did.
- `claim_level(..., rule="component")` adds nothing.
- Every script here that produced a stored result passes `nest=None` (directly, or through `E3_EARLIER` or its own
  calibration keywords): `estimator_spread.py`, `flight2.py`, `preflight2.py`, `diag/e3_forgetting.py`, the flights
  and `estimator_recovery.py`. The fast tier and the state-estimator smoke test are unchanged.

**Evidence.** The research programme's pre-registered development readings on two public corpora with two answer
formats each, both already spent (development, not validation). The adoption rule was the programme's: shown better
overall on each corpus (the interval's lower end above zero), and in every pre-declared stratum (answer format, new
and repeated components) the lower end above a stated non-inferiority margin. A planted detection floor on fresh
simulated seeds passed first.

- NEST passed that rule against each of its corners, the single learner level and the learner-by-format offset, on
  both corpora.
- LearnerSim's `run_filter` equalled the research copy of the filter on both corpora's evaluation answers.
- The registered default rule ("the simplest option no read option beats") named NEST.

The readings, their numbers and the claims they change are reported with the research release that carries them.

**Rivals disclosed.**

- **The single learner level** (sd2 0) and **the learner-by-format offset** (su2 0): neither passed the rule against
  the other on both corpora, and NEST passed it against each. Both stay reachable (`nest={"su2": x, "sd2": 0}`,
  `nest={"su2": 0, "sd2": x}`).
- **The component-alone claim rule** (`rule="component"`). NEST stores each component's evidence net of the shared
  level, so a claim read from the component posterior alone drops the learner-wide evidence the level carries. The
  shared-level rule reads it back, and changes fewer of E3's claims than the component-alone rule on both corpora.

**Known limits.**

- The readings measured one-step forecasts. The claim rule was chosen by what it changes, with no claim-level truth
  to score it against.
- Why a learner level gains more on real data than in simulated worlds is being investigated separately; the default
  does not depend on its cause.
- Selection costs one filter run per grid point (49).

**Tests.** `checks/test_e3_nest_default.py`, in CI:

- IDENTITY: `calibrate(nest=None)`, `E3_BEFORE_NEST` and `E3_EARLIER` equal the code before this record byte for byte:
  model, meta and filter outputs.
- DEFAULT: the default is the fallback, or `select_nest`'s choice, set on an unchanged calibration.
- OFF.
- CORNER-ONE and CORNER-FO at the default (Hypothesis).
- SHRINK: the claim rule's added variance lies in [0, su2] and never grows with the claim time.
- CLAIM-MONO: the rule adds `nest_claim`'s level exactly, and the claim probability is monotone in the added mean and,
  above the cut, in the added variance.
- RESOLVE.
- GRID.

`checks/test_e3_pool_k16p.py`, `checks/test_e3_graph_prior.py` and `checks/test_e3_mml.py` now name `nest=None` where
they compare against the calibration before this record.
