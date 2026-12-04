# D0063 The 1.1.0 release base: interleaving D1+D2, G9's defect fix and memory form M1, on by default

Recorded 5 Dec 2026. Proposed and tested by an agent for the maintainer. Four switches change their defaults in
`model/world.py`, and `model/release_base.py` follows them (D0026):

| switch | 1.0 | 1.1.0 | what it is | evidence (each confirmed alone, fresh seeds, shipped base) | rivals not taken |
|---|---|---|---|---|---|
| `IL_D1` | 0 | 1 | interleaving: strategy choice separated from execution, discrimination learned from juxtaposition (#413) | the literature's qualitative pattern reproduced: blocked ahead in practice and behind at the delayed test, the benefit through choice not execution, larger for similar kinds; guards held | D1 alone: breaks a fast target |
| `IL_D2` | 0 | 1 | interleaving: sequential attention (Carvalho & Goldstone 2014, 2017) (#413) | as above, read with D1 | |
| `G9_GFIX` | 0 | 1 | G9's labile part decays once (D0060), a defect fix | every guard held | |
| `G9` | 1 (F1) | 5 (M1) | multiplicative stability (D0062), with `G9_M1_S1` 30 and `G9_M1_M` 5 | the review-gap effect, growing with the retention interval; guards held (D0062) | S1 20 (fails the fast tier); MCM's cascade and ACT-R's decay (the testing effect reverses); a two-rate model (consistent with, but needs an unsourced days-scale store) |

**Read together.** The four switches were also read together ("the combination"), with each strand's own instrument, against each form
alone and the 1.0 base. The run used eight fresh seeds, the shipped base and N 1500, and its rule was registered before the run: every component's pattern holds, and no guard is worse than under each form alone. The verdict was **PASS**.
- **Interleaving's pattern holds with M1 on.**
  - Blocked practice is ahead during practice (+.075 [+.058, +.091]) and behind at the day-7 test (d +.307 [+.178, +.435]; interleaving alone +.248).
  - The interleaving guards held.
  - Paired against interleaving alone, nothing shrinks: confusion removed +.001 [-.006, +.008], and the similarity moderator +.053 [+.023, +.083].
- **M1's lag effect holds with interleaving on.**
  - Gap 8 minus gap 1 at RI 35: +.0063 [+.0051, +.0076] (M1 alone +.0063).
  - Growth with RI: +.0205 [+.0190, +.0221].
  - KAP-R d .048.
  - The memory guards held.
  - Paired against M1 alone at RI 35: +.0001 [-.0006, +.0008].
- **No guard is worse than under each form alone.**
  - No implausibility is newly 3 or above. The largest under the combination is DC-KAP-S at 2.05 (interleaving alone 2.15, M1 alone 1.95).
  - P13 is .275 [.257, .294], I .98.
  - The signs of the worked-example novice and reversal contrasts and of the testing effect hold.
  - B2, paired against each form alone: +.017 [-.022, +.055] against interleaving alone, and +.007 [-.028, +.043] against M1 alone.
  - No retention-by-gap bin falls below the cut.
  - No fast target at N 1500 is out of band (P1_gain .0244).
- **On four spent seeds**, the fast tier with the combination's settings passed, and so did every fast-tier class rule. The 1.1.0 reference made here passes with three near misses: P1_gain, NWi_wicked and C4S_top.

**Constants carried unchanged.** `G9_R102_AS`, `G9_T1` and `KC_HALF` were fitted under F1 with the double count in
place (D0006, D0026, D0060). They are carried into this base unchanged, not refit; the calibration readings rerun for
1.1.0 say how far they still fit. `G9_R102_AR` becomes inert: M1 sets the stored gain on success from its own rule.

**Unsourced and fitted values, disclosed.**
- `D2_G` .1 and `D2_B` .5 are unsourced. `constants.yaml` flags both and widens their ranges (.025-.4 and .125-2.0, log
  scale) as for any unpublished value.
- `D1_G` .092 is set by formula from Taylor & Rohrer 2010, Fig. 2B (match partial).
- `G9_M1_S1` 30 days is fitted to P13_summer_loss. Every S1 tried: 7, 30, 90, 180 without `G9_GFIX`; 20, 30, 45, 90 with
  it (D0062's table). `G9_M1_M` 5 is a judgement (D0062).

**Known gaps** (to be disclosed with the release): practice accuracy .50 against a real .74-.87; C4S_gap and C4S_bottom
confirmed out (D0061); the lag effect at the floor of its band; interleaving reproduces about a third of the confusion
removed, against four-fifths in the source.

**Reference.** The fast tier's reference and seed SDs (`checks/reference/`, `checks/fast-targets-sd.json`) are remade on
this base (band review `model/reviews/2026-12-04-band-review-release-base-1-1-0.md`). `checks/fast_tier.py` keeps the 1.0
forms reachable as `FORMS_OFF`, which the state-estimator smoke reads.
