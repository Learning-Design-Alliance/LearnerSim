# D0078 E3's calibration defaults: K16 off by default; EB item pooling stays

Recorded 18 Dec 2026. Replaces the K16 part of [D0077](D0077-e3-pool-k16p-defaults.md); D0077's item pooling stands. A
minor change under VERSIONING.md, in the same unreleased minor change as D0077: it ships in a release, not before.

**Decision.** `estimator.calibrate` no longer fits K16's loadings by default:

- `loadings_tau` "default" now resolves to `estimator.E3_LOADINGS_TAU`, which is None: no K16.
- **Item pooling stays the default** (`item_pool ("eb", 1)`, `estimator.E3_ITEM_POOL`), as D0077 set it.
- D0077's K16P stays an option. `loadings_tau=estimator.E3_K16P_TAU` (.15) fits K16's loadings on the pooled
  stage 3 with each item's b refitted jointly, as D0077 described. `estimator.E3_POOL_K16P` is D0077's whole default
  calibration, and gives D0077's fit bit for bit.
- `estimator.E3_EARLIER`, the calibration before D0077, is unchanged.

Since the K16 default is now off, it no longer resolves to off under the gap term or item variances, so
`m.meta["calibrate_defaults"]` records only item pooling being off under a grading likelihood.

**Evidence.** D0077 disclosed that its gain was read on one corpus and that a replication on two more had to read
before the release carrying it. The research programme's pre-registered replication has now read on both, with the
same arms, strata, margin and floor kinds:

- **Item pooling** read better overall than the earlier item rule on the corpus where components hold several items.
  On the other corpus every exercise is its own component, so pooling had nothing to pool toward and could not be read
  there.
- **K16P on the pooled items** read worse overall than pooling alone on the corpus with several items per component,
  with its sparser stratum beyond the registered non-inferiority margin. On the other corpus its detection floor
  failed and the one registered repair did not pass, so that reading was withdrawn.

The programme's adoption rule takes a rival only when it is shown better overall on each corpus and no worse than a
stated margin in every pre-declared stratum. K16P does not meet it, so it is not a default; pooling does where it can
be read. The numbers ship with the programme's research release.

**Tests.** `checks/test_e3_pool_k16p.py`, in CI:

- DEFAULT: `calibrate()` equals `calibrate(item_pool=("eb", 1), loadings_tau=None)` bit for bit and carries no
  loadings. `E3_POOL_K16P` equals `item_pool=("eb", 1), loadings_tau=.15` bit for bit.
- COMPOSE, SPARSE, BCENTRE: as in D0077, now on `E3_POOL_K16P` against the default.
- RESOLVE: `loadings_tau` "default" is None.

The EB invariants (WIDTHS, NOROW, S0, SINF) are unchanged.
