# Band review: the 1.1.0 release base (D0063)

Written 4 Dec 2026 for the pull request that records D0063. It changes the release base (`model/world.py` defaults,
`model/release_base.py`) and so regenerates guarded files (`checks/fast-targets-sd.json`, `checks/reference/`);
`tools/check_band_review.py` asks for a band review.

| file | change | band effect |
|---|---|---|
| `checks/fast-targets-sd.json` | remeasured on the 1.1.0 base (16 spent seeds, N 500) | none |
| `checks/reference/` | regenerated on the 1.1.0 base; `base.json` digest `98a97a1c7a647a6d` (was `ee7be3200aeb46cd`) | none: the stored band records are copies the run writes |
| `checks/fast_tier.py`, `checks/estimator_smoke.py` | `FORMS_OFF` keeps the 1.0 forms reachable for the state-estimator smoke | none |

No band, band edge, `band_from`, type, role or clause changed, and no target moved between `targets` and
`confirmed_out`.

## What the new base does to the fast targets

The fast tier passes on the 1.1.0 base with three near misses at seed 0 and the two confirmed-out targets of D0061.
Per target, the seed-to-seed mean over the 16 spent seeds, before (the shipped 1.0 base, R5 on) and after:

| target | band | 1.0 mean | 1.1.0 mean | 1.1.0 SD | in band, 16 seeds (1.0, 1.1.0) | seed 0 |
|---|---|---|---|---|---|---|
| P1_gain | [.020, .100] | .0199 | .0176 | .0055 | 10, 5 | near miss, .10 SD below |
| NWi_wicked | [1.0, 3.0] | 1.695 | 1.643 | .621 | 12, 14 | near miss, .18 SD above |
| C4S_top | [.60, .78] | .611 | .619 | .017 | 11, 13 | near miss, .10 SD below |
| P2_achievement | [.55, .80] | .799 | .781 | .019 | 10, 13 | in band |
| PH_supportive | [.05, .35] | .085 | .122 | .053 | 14, 14 | in band |
| P13_summer_loss | [.05, .35] | .281 | .278 | .033 | 16, 16 | in band |
| C4S_gap | [.26, .44] | .102 | .109 | .020 | 0, 0 | confirmed out (D0061) |
| C4S_bottom | [.23, .44] | .509 | .510 | .012 | 0, 0 | confirmed out (D0061) |

Every other fast target is in band on at least 14 of 16 seeds under both bases.

**P1_gain is the one to watch.** Its fast-world mean moves from just inside the lower edge to just outside it
(.0199 to .0176; in band on 5 of 16 seeds). It is a near miss, not a failure, at seed 0. At full size (N 1500, four
spent seeds, the combined-base reading) it is in band under the 1.1.0 forms together (.0229) and under each alone
(interleaving .0239, memory .0229). Its band is not touched. If the release's full-size reading puts it out, it is
reported as a finding about the model, as C4S_gap was.

**Nothing moved to pass.** The forms were chosen on their own studies' registered patterns and guards, read on fresh
seeds before this reference was made; no band edge was looked at to choose them.

Written without reading any held-out value or band: the reference and seed SDs are written by `checks/fast_tier.py`,
which drops held-out statistics (D0047), and this review names none.
