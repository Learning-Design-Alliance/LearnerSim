# D0051 DC4 once per reading of the pair map

Recorded 4 Dec 2026. Proposed and tested by an agent for the maintainer, from an instrument-matching review of
DC4_near_minus_far; adopted on the evidence under the maintainer's rule of 1 Dec 2026. Report-only keys beside
DC4_near_minus_far, which is unchanged.

**Why.** DC4_near_minus_far is the mean self-concept correlation of near domain pairs less that of far pairs, with the
near pairs read from `world.FAMILY`: maths-science and verbal-history. The on-age sources settle maths-science as near
(Guo et al. 2018, grade 4) and reading-writing as near (Ehm, Lindberg & Hasselhorn 2013, grade 3); none measures history,
so whether verbal-history is a near pair is open, and the row's band was widened to cover both readings. A key per
reading lets each reading carry its own band, so the band no longer spans both.

**What changes.** `explore_selfconcept.stats` (every block it fills: latent, observed, grades, within-class, both years)
also returns, from the same correlation matrix (`dc4_readings`), on the domains' names rather than `world.FAMILY`, so a
family-map rival does not move them:
- `DC4_vh_near`: near maths-science and verbal-history, far the four cross pairs (equal to DC4_near_minus_far under the
  default family map);
- `DC4_vh_far`: near maths-science; far the four cross pairs and verbal-history;
- `DC4_vh_out`: near maths-science; far the four cross pairs; verbal-history in neither;
- `SC_r_ms`, `SC_r_vh`: the two pairs' correlations.

The wave reads them as `year1.observed.DC4_vh_*` (the observed readout, against the sources' observed correlations).
Nothing is drawn.

**Rival, not adopted: switch DC4_near_minus_far's pair map.** A switch would change the registered row's meaning between
runs; keys beside it keep earlier runs comparable and let a reading choose its pair map.

**What does not change.** No band, target, fast target, plant or reference is edited (explore_selfconcept is not in
the fast tier), and no key is scored: a per-reading band is set from the sources by a reader who has seen no simulated
value of these keys, with its own band review. The author of this change has seen none.

**Test.** `checks/test_dc4_readings.py`, 11 of 11 on constructed data: the readings against a constructed correlation
matrix (closed forms, the sign of verbal-history's effect), DC4_vh_near equal to DC4_near_minus_far under the default map,
SC_r_far as DC4_vh_out's far side, and a family-map rival leaving the readings unchanged. explore_selfconcept's whole
output on a spent seed (seed 3, N 500): 252 of 252 existing paths bit-identical, 70 added (the five keys in each of 14
blocks).
