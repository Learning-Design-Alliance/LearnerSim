# D0048 KPbT_weak_n joins the held-out set

Recorded 4 Dec 2026. Proposed by an agent for the maintainer; it takes effect when the maintainer's pull request merges.

**Why.** The programme's rule for testing after its held-out stage (approved by the maintainer on 4 Dec 2026) seals a
target that restates a held-out one, meaning the same estimand on the same learners, together with it. KPbT_weak_n
restates KPb_weak_n, which is held out (D0047), so it is held out too. Fitting it would let a fitting decision tune the
model to KPb_weak_n by another name.

**What changes.**
- `checks/sealed-keys.json` is re-exported from the programme's sealed set: 98 names (KPbT_weak_n added) and the same
  three name prefixes.
- `tools/seal_reference.py`, which printed counts only, removed KPbT_weak_n from the fast tier's reference
  (`checks/reference/release-base-n500-seed0.json`, 1 entry), from `checks/fast-targets-sd.json` and from
  `checks/fast-targets.yaml`. The fast tier keeps 20 fast targets.
- `checks/sealed-baseline.json` gains the 53 (path, name) rows of KPbT_weak_n hits that predate this change (the band
  registry, earlier reviews, diagnostics and model outputs), as D0047 did for the rest of the set. No file gained a
  hit.

**What does not change.** The release base, every statistic and every band. The band registry keeps KPbT_weak_n's band.
The removed value stays in git history and is treated as exposed.

**Checks.** See the pull request: the fast tier, both self-tests, `tools/check_sealed_values.py` and the band review
(`model/reviews/2026-12-04-band-review-kpbt-weak-n-held-out.md`).
