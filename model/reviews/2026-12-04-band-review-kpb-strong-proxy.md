# Band review: the `proxy:` block, with KPb_strong as its first entry (L9, L10)

Written 4 Dec 2026 for the pull request that adds the optional `proxy:` block to the target registry
(`model/target_registry.py`) and fills it on KPb_strong. **No band changed.** No band, band edge, `band_from`, type, role
or clause in `model/targets.py`, `model/targets*.yaml` or `model/target-ages*.json` was touched, and no fast target, seed
SD, plant or reference.

| file | change | band effect |
|---|---|---|
| `model/target_registry.py` | the `proxy:` schema: `--check` refuses a block with any field missing, `unspecified` or a placeholder, a field outside the schema, or a bad or future date; a complete block's `production` carries `harness.statistic` at T3; `--ladder` labels proxies, and a block on a retired key covers its restated key | none: a label and a mapping field, no band and no role |
| `model/targets.yaml` | KPb_strong gains `proxy:` (construct, stands_in_for, why_closest, production, transport, wanted) | none. KPb_strong stays provisional (its mismatches are still unspecified) and diagnostic; its T3 rung does not move |
| `checks/test_proxy_block.py` | the schema's refusals, and KPbT_strong's production against the code | none |

**What the block says, for whoever sets the band.** KPb_strong (read as KPbT_strong, its restated key) is a proxy: the
construct is whether the class teacher knows the misconception (TEACHER_KNOWS); the source, Bao & Redish (2006), varied
recitation format (Tutorials against traditional recitations), not teacher knowledge. The search found no closer
source. Sadler et al. (2013) measures teacher knowledge of student misconceptions directly, but its outcome is item
correctness on twelve mixed physical-science items, not a model-density weight, its main effect is not significant,
the advantage holds for high reading and maths scorers only, and it already sources the trap-item teacher-knowledge
target; so it does not turn this target into a new one. A wave that reads KPbT_strong reads it with a transport
variance and never as the sole basis of a finding (the proposal's reading rules); both, and any band on the KPbT_ keys,
are set in the research repository by a reader who has seen no simulated value of those keys.

**L9 (KPbT_strong's production).** No new code: KPbT_strong, KPbT_weak_e and KPbT_weak_n already exist
(`patterns.kp_term_end`, pooled by `patterns.kp_term_pooled`). The test checks that every code name the production
field cites exists, that the run reads at the KP_TERM_END days, and, on a built world, that the per-term values equal an
independent computation of the expert and naive shares among learners whose class teacher knows the misconception (on)
and the rest (off). A mutation that swaps the conditions fails it.

Written without reading any simulated value of the KP-b keys: the test prints pass or fail only, and the equivalence on
seeds 3 and 4 (500 learners) printed key names and counts only (every key identical but `version`). While locating
the code, the author saw the registered band of one KP-b key (KPbT_weak_n) on a line of `model/targets.py`; it is
reported for the research repository's exposure record, no band is set here, and that author sets none.
