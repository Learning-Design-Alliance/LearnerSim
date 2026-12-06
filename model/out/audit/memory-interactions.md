# Memory: interactions of the M1F change (failure followed by the answer acts as a study)

For the orchestrator's `out/AUDIT-INTERACTIONS.md`. Change: in `space()` (world.py 1091) a failed new-day retrieval
multiplies the half-life by 1 + SP_G2·EPS_F·(1 − R), EPS_F .15, in place of SP_FAIL .85 (stub in `memory.md` §7).
Measured (scratch trace, r5 stack, N 500, spent seeds 0–1; `memory.md` §6) or reported from committed outputs (cited).

## Statistics the change would move

| Statistic | Evidence | Expected direction under M1F | Role in the stub |
|---|---|---|---|
| Effective half-life of maths components at the summer | trace: median 19.6 → 352 days (seed 0) | ×~18; the base forgets far faster than H2's 6.5 months | report (review B5) |
| Share of new-day retrievals failing | trace: .548 → .389 (seed 0) | down (memory lasts) | report |
| P2_achievement | trace: .860 → .790 (N 500, seed 0); SP_FAIL = 1 full size .82 → .70 (GENERAL-FACTOR-TRACE) | down, toward band | calibration only (read 31 Oct, 4 Nov) |
| DC1–DC4 on tests | SP_FAIL = 1: test-based DC rows move with the near-pair r (GENERAL-FACTOR-TRACE: near ratio .18/.20 vs .19/.16) | small | report; owned by beliefs (r5) |
| DC rows on practice accuracy / grades | did not move under SP_FAIL = 1 (r .86–.88) | none | not this change's lever |
| P13_summer_loss | trace: .201 → .193 | ≈ unchanged: the floor, not the half-life, sets summer loss | guard |
| DF1 (forgetting by ability), SU5, P13r | never computed anywhere (grep) | DF1 toward 0; SU5 more negative | counted tests (not read) |
| M3_pairs, P1, P11 | SP_FAIL = 1, seed 0 (31 Oct): M3 −.372 (out), P1 and P11 lost | harm risk | guards (standing harm rule) |
| H1, KP-c, NW-i, P9, RG1 | SP_FAIL = 1, seed 0: 0 → 1 | may gain; RG1 is noise (review §1) | report only (read) |
| LA_diff | forgetting ×[sealed] moves LA toward band (M1V-EXPLORATION, review §3); no_forgetting −8.6 SD | down; could undershoot .40 | guard / report |
| P7_level_ratio, LB_ratio_k, G4_skip | no_forgetting pushes them further out ([sealed], [sealed], [sealed] SD; PARSIMONY row 12) | risk of moving further out, since M1F moves toward the no-forgetting regime | report; possible harm |
| P8_pre_post | memory ×[sealed] drops it below band on v8f (M1V) | down | guard |
| G3_value | on the base it binds through value copying attainment (m1_g3 trace); on the v8f stack −.21 to −.24 under memory changes | small on r5; harmful on base-s2 | hard guard (review B2) |
| N2_bottom, G3_pap, P1_share | unsafe in wind tunnels, moved by memory (review N2) | unknown | report |

## Mechanisms shared with other areas

- **Coupling (general factor).** The cross-subject correlation has two routes: coupling through shared domains plus the
  learner factor (`general`, k_tilde), and memory's durability factor (SP_FAIL × ability-dependent success). no_coupling
  leaves P2 at .834 (31 Oct table); SP_FAIL = 1 lowers it to .70. So the general factor in tests is mostly memory's,
  not coupling's. If coupling's stub (growth from zero, direction) raises near transfer (K55), it raises P2 again:
  the two changes must be read together on P2, and M1F should go first because it removes an unsourced source of the
  factor before a sourced one is added.
- **Beliefs (value decoupling, v8f r5).** M1 was parked because G3 reads attainment through a value that copies it
  (r .70 vs .06–.32). The stub uses the r5 stack as its base; on base-s2 G3 would bind again. If r5 is not adopted,
  M1F needs B2's hard G3 guard on base-s2 and probably fails it. Self-concept is fed by practice accuracy, which M1F
  does not decorrelate across subjects (.86–.88 under SP_FAIL = 1), so the DC far rows are the beliefs lead's, not this
  change's. Gaming (bottom-out hint) attempts enter `space()` as failures: under SP_FAIL they shrink half-lives; under
  M1F (with the encoding mask, adversary §1) they leave them unchanged, so the gaming–attainment link behind G3
  weakens slightly.
- **A second defect in the same line (next memory stub, not this one).** `space()` reads correctness, not recall
  (world.py 1553 vs `via_recall` 1539): an MC success by recognition earns the full retrieval gain. Fixing it (K7 U7)
  moves LA_diff and LB_ratio (recall vs recognition) and shares FAM_HALF_X's patterns.
- **Chunking.** Chunk discovery and takeover are driven by composite attempts and their successes; longer component
  half-lives keep component levels above CHUNK_LEVEL longer, so more chunks may form (P10, T1). Not measured.
- **Item memory (facts.py, v7k/v7l).** The item layer already treats failure + answer as a study; M1F makes the
  component layer agree. No shared constant.
- **Summer (K15).** P13 is set mainly by FLOOR_FRAC: an 18-fold change in half-life moves it by .008. Any future
  change to FLOOR_FRAC (or summer use, K15's SU1–SU3) is the lever for summer, not M1F.

## Order

M1F changes one line of one mechanism and removes an unsourced constant (SP_FAIL) for a sourced one (EPS_F). It moves
P2 by about as much as coupling's or beliefs' changes would need, so it should not be implemented in the same round as
either. Suggested: after beliefs r5 settles the base (G3 visibility), before coupling's near-transfer stub.
