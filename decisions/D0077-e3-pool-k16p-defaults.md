# D0077 E3's calibration defaults: empirical-Bayes item pooling, and K16's loadings at TAU .15 on the pooled items

The K16 default is replaced by [D0078](D0078-e3-k16-default-off.md) (K16 off by default); item pooling stands.

Recorded 18 Dec 2026, on the research programme's readings below. A minor change under VERSIONING.md: it ships in a release, not
before; which release is the maintainers' decision.

**Decision.** `estimator.calibrate` now calibrates E3 this way by default:

- **Item pooling.** Stage 3 pools every item toward its component centre by empirical Bayes: `item_pool ("eb", 1)`,
  `estimator.E3_ITEM_POOL`, the sparse-item-pooling rule in `e3_core.fit_items_filter`. It was an option before.
- **K16's loadings.** After stage 3, K16's loadings are fitted at TAU .15 (`estimator.E3_LOADINGS_TAU`, through
  `fit_loadings`). Each item's b is refitted jointly with its loadings on every item with 30 or more calibration rows,
  and b's prior N(stage 3's b, 1) is centred on the pooled b.
- **Items under 30 rows** keep their pooled (a, b) and the N1 loadings.

Other defaults:

- The graph prior stays the caller's input (`graph=None`).
- A default whose option is not built with the other options resolves to off, and `m.meta["calibrate_defaults"]`
  records that:
  - under a grading likelihood, stage 3 is skipped, so neither option applies;
  - K16 is not built with the gap term or item variances.

**The earlier calibration stays reachable.** It is `estimator.E3_EARLIER`: `item_pool="centre"` (or None) and
`loadings_tau=None`. It is byte for byte what `calibrate` did before this record, so stored results reproduce. Every
script here that produced a stored result now passes it explicitly:

- the flights;
- `estimator_recovery.py` and the scripts that call it;
- `preflight2.py`, `estimator_spread.py`, `flight2.py` and `diag/e3_forgetting.py`, which already passed their own
  `item_pool` and now also pass `loadings_tau=None`;
- `diag/missing_switches.py`;
- the existing tests.

The fast tier and the state-estimator smoke test are unchanged. TAU .25, the value #523 quoted, is
`loadings_tau=.25`.

**Evidence.** The research programme's pre-registered development readings on XES3G5M's training learners. The corpus
was spent, so these are development readings, not validation. The LLM graph prior was at w .75. That graph is
model-coded (qwen3-1.7b similarity), with no human reference.

- **e3-item-pool.** EB pooling was adopted over the earlier item rule on E3's own prior: +.00238 nats per EVAL
  answer.
- **e3-pool-k16.** Both gains held together, with every floor part passing:
  - pooling under the LLM prior: +.00240 [+.00224, +.00256];
  - K16 at .15 on the pooled items: +.00072 [+.00065, +.00080];
  - together, against the earlier default items: +.00312 [+.00295, +.00328].
- **e3-k16-bfix.** The joint b refit was kept over loadings-only K16: +.00020 [+.00016, +.00025].
- **e3-k16-bhybrid.** Refitting b only on items with 120 or more rows could not be registered: no floor world
  separated it from the joint refit (UNANSWERABLE). The joint refit therefore ships.

LearnerSim's own code reproduces e3-pool-k16's readout on that corpus (a reproduction kept in the research programme's
repository; the pull request for this record gives its numbers).

**Disclosed with it.**

- **One corpus.** The gain was read on XES3G5M only. Replicating it on Junyi 2015 and KDD Cup Bridge to Algebra
  2006-07 (queued in the research programme) must read before the release that carries this default.
- **The prior it was read under.** K16 at .15 was adopted with the LLM graph prior. Without a graph, `calibrate` fits
  K16 at rank 1, which was not read at .15.
- **Where K16 costs.** K16's joint b refit costs on items with 30 to 119 calibration rows (e3-pool-k16: -.00059 and -.00039,
  inside the .001 margin) and pays on denser items.
- **Run time.** Calibration now runs two more filter passes, the K16 moment recording.

**Tests.** `checks/test_e3_pool_k16p.py`, in CI. Its invariants:

- WIDTHS: the EB widths lie in [.05, 3], and both bounds are reached.
- NOROW: an item with no rows sits at its centre.
- S0: s -> 0 recovers the centre.
- SINF: s -> inf recovers the unpooled fit.
- DEFAULT, COMPOSE, SPARSE: K16 on the pooled stage 3, bit for bit.
- BCENTRE: b's prior is centred on the pooled b.
- RESOLVE.
