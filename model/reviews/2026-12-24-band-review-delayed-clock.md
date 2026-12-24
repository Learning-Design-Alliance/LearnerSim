# Band review: a delayed reading reads the delayed day (D0091)

Written 24 Dec 2026 by the agent that made the change. No band, target, plant or fast target is edited. The fast tier's
stored reference is regenerated, because delayed statistics move, so it is reviewed as a change that could move a target.

1. **The change** is `world.today` (D0091). It equals `calendar(w.day)` except after `decay_to` has run past the world's day.
2. **The release base** is unchanged (1c133e1d56c89053). Plants are found and 16 of 16 fast targets are in band.
3. **The reference** (500 learners, seed 0) moves in 11 scalars, all delayed readings. None is a fast target, so
   `checks/fast-targets-sd.json` is not remeasured. This is one seed of a small world; the full-size means follow.

   | statistic | before | after |
   |---|---|---|
   | IL1_d1 | 0.4872 | 0.4390 |
   | IL1_d30 | 0.3556 | 0.3433 |
   | IL1_d30_minus_d1 | -0.1316 | -0.0958 |
   | IL3_high | 0.8562 | 0.8357 |
   | IL3_low | -0.0315 | -0.0922 |
   | LB_recognition | 0.6058 | 0.6025 |
   | LB_recall | 0.4162 | 0.4108 |
   | LB_ratio | 1.4557 | 1.4667 |
   | LB_known | 0.4172 | 0.4172 |
   | LB_recall_conway | 0.3547 | 0.3543 |
   | LB_ratio_k | 1.1760 | 1.1778 |

4. **Full size** (1,500 learners, spent seeds 0 to 7), mean before, after, and the paired change's standard error:

   | statistic | before | after | SE of the change | in band |
   |---|---|---|---|---|
   | IL1_d1 | 0.6525 | 0.6522 | 0.0071 | yes, yes |
   | IL1_d30 | 0.5397 | 0.5412 | 0.0067 | |
   | IL1_d30_minus_d1 | -0.1128 | -0.1110 | 0.0094 | |
   | IL3_high | 0.8123 | 0.8065 | 0.0063 | |
   | IL3_low | 0.4563 | 0.4557 | 0.0078 | |
   | LB_ratio | 1.5734 | 1.5745 | 0.0018 | no, no |
   | LB_ratio_k | 1.2067 | 1.2070 | 0.0007 | no, no |

   The band column is filled where the registry holds a numeric band. The stability reading `ST3` is not computed by
   this run, so its move was not measured.
5. **The state estimator's smoke reference** (`checks/reference/e3-smoke-actr-seed0-obs0.json`) is remade too. One float moves,
   `W2/ece_minus_oracle`, .0538 to .0581: the 30-day test E3's claims are scored against is a delayed test. E3 is unchanged.
6. **Held-out statistics** were dropped before anything was saved or printed. Whether any moved was not looked at.

**Verdict.** A code defect is fixed. No band is set or changed, no target enters or leaves its band, and nothing is re-tuned.
