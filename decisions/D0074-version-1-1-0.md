# D0074 Version 1.1.0: what it is, its digests, and its known limitations

Recorded 7 Dec 2026. Written by an agent for the maintainer, as the record VERSIONING.md asks of a minor version. It
changes no code, setting, band, target or check. The tag is the maintainer's.

**What 1.1.0 is.** The version the research release *An Open, Bottom-Up Simulator of Learning* (learning-model-2026
1.1.0) reads. Its release base is the one D0063 and D0064 set: interleaving D1 and D2 on, G9's labile part decaying
once, memory form M1, and the practice-observation fit. Its target registry is the one revised since 1.0.0 (D0044 to
D0047, D0059, D0066, D0067, D0069, D0072, D0073). The research release reads the tuned targets and the known-answer
battery on this base; the readings it took on 1.0.0's base (the held-out read, the fingerprints, the design advice and
the world ensemble) are labelled there as 1.0.0's.

| | 1.0.0 | 1.1.0 |
|---|---|---|
| simulator commit | 0119d088b9b604b673006324bdaa7539025006d8 | 650ff54dfa67c250977b18bcda8c8f59339015c1 (the tag goes on the merge carrying this record, whose model code is the same) |
| release base digest (`checks/fast_tier.py` read digest; `checks/reference/base.json`) | `edaf43761f67e507` | `c6e49e9e1f3fa037` |
| `checks/reference/release-base-n500-seed0.json`, SHA-256 | 051a3828d5c05c7fa5d6dcee57dfabff83d52db73bb2429803dcb25c9947b573 | 3ece7e15370a2a6cd542460cce43144a8671339ab34f4c6f00a328284f52aea6 |
| `checks/reference/base.json`, SHA-256 | 8653d2964815d0a86cfd0b68eb0d80b96a4d8133848820ea82db76b83d2fdf3e | 30a10f88dc7e0e9e9a659e438b418e9a7b66286a3eef9d8cdd591e36f705f323 |
| target registry: SHA-256 of the listing `<sha256>  <path>` of `model/targets.yaml`, `targets-2.yaml`, `targets-3.yaml`, sorted by path | 3d59b6e963f07d8743049039f78cf24642566bc9c216309d4a6fde3bbc0c52cc | b72c183a550f14570a9a6b77a5a5460793d1edf074ea9df8dc2ab532ca78a731 |

The release base and the registry are the same before and after #445, which changed only switches that are off by
default, with the fast tier's IDENTITY check exact.

**The monthly validation.** CONTRIBUTING makes a change to the release base or the reference wait for the monthly
validation, whose next freeze is 1 Jan 2027. The band and reference changes of D0044 to D0047 and D0061 ship in 1.1.0
under the maintainer's waiver of 4 Dec 2026, recorded in D0044 and D0061. The base changes of D0063 and D0064 also
ship ahead of that validation, on the maintainer's merge of them and his decision to release 1.1.0 on this base. None
of them has been scored on data no contributor has seen; the January validation scores them with the rest of the
month's candidates.

**Fast targets.** The reference and the seed SDs were remade on the 1.1.0 base with its band review (D0063,
`model/reviews/2026-12-04-band-review-release-base-1-1-0.md`; D0064,
`model/reviews/2026-12-05-band-review-practice-observation-fit.md`), where the full-size readings of the fast targets
are recorded. The fast tier passes on `c6e49e9e1f3fa037`.

**Known limitations of the 1.1.0 base, stated rather than repaired.** Four were found after the base was set. Each is
stated, with its size, in the research release, and is open work here:
- The shape of forgetting over long gaps is not right, in two directions. A simulated course keeps less of its taught
  gain after six months and a year than published studies of course retention find.
- In the other direction, accuracy on a skill in review falls too little after a gap of 60 days or more: the tuned
  target MF_longgap_drop is outside its band on every seed (D0072). The calibration's readout does not compute it, so
  the research release's count of scored tuned targets leaves it out and names it as a known miss.
- The known-answer battery's B2 (spacing at equal dose) no longer shows its direction, and B8 (productive failure)
  turns into a small benefit. 1.0.0's base passed both.
- Accuracy falls more from a one-day to a seven- or fourteen-day gap than four public tutor corpora show.

**Off by default, and used by no 1.1.0 result.** `G9_CONS` (#445, #446), a candidate repair of the first
limitation and of B2 and B8, is under test; a first study of it was read before those fixes and is to be run again. E3-A12+RE (#443), a learner
level and a day effect in E3's state filter, is an option for the state estimator.
