# Band review: `discriminating` from the Amendment 5 rerun of discrimination_v2

Written 10 Dec 2026 for the pull request that records the Amendment 5 result. **No band, band edge, role, type, clause
or source changes.** The only edit is each held-out entry's `discriminating` {value, basis} in `model/targets.yaml`,
`targets-2.yaml` and `targets-3.yaml`. The values come from `out/discrimination-v2/result-v5.json`. All 43 existing
blocks were rewritten by `discrimination_v2.py propose`. Two held-out entries had no block (G2_heavy_ts,
P8_pre_post_dis), and one was added before `role:` in the same form. Nothing else in any entry was touched: a diff
filter on the three files shows only `discriminating:`, `value:` and `basis:` lines.

## Source of the values

- **Code and design.** `discrimination_v2.py` (Amendment 5, merged in #478, #479 and #482), on main at 7fb6cb7. It
  ran all 29 ablation arms against the current base, including the new no_board arm. Ablations used seeds 0-4. The
  base SD came from seeds 0-9. An arm moves a statistic when |z| >= 3.
- **Decision rule.**
  - yes: moved by some arms but not all.
  - no: moved by none, or by all.
  - unspecified: not computable, or below the detection floor.
- **Where it ran.** Ten parts, merged with `discrimination_v2.py merge`:
  - one local part, with the base and the two coupling arms;
  - nine rented 8-vCPU machines, each with the base and three arms.
- **Code fingerprint.** One fingerprint across all ten parts. `merge` asserts this.
- **Floor.** Passed in every part, on 41 of 41 held-out keys that have a floor.
- **Base agreement.**
  - The nine rented parts' base runs agree exactly.
  - The local base differs from the rented base on 15 public statistics, because of library versions (local numpy
    2.5.3 / scipy 1.18.1, rented numpy 2.4.6 / scipy 1.17.1). Twelve of them are IAFM fit outputs, plus
    ES1_gap_thirds (already fragile) and V8E_value_mean (1e-17).
  - These differences do not enter any decision. Each z is paired within its own part, and the local part holds only
    the two coupling arms.
  - For the next run, pin the library versions on rented machines.

In the committed result, each part's `path` is its name (`parts/local.json`, `parts/rent-0.json` ...). The
machine-local paths were replaced, and no other field was edited.

## What changes

There are 45 held-out rows: 29 yes, 12 no and 4 unspecified.
- 28 keep their value: 20 yes, 8 no.
- 17 change, listed below.
- The new no_board arm moves no held-out statistic.
- Three yes rows (AT3_quit, G4_map, G4_wa) rest only on arms in `DEFECT_ARMS`. The result flags them as
  `rests_on_defect_arms_only`.

| key | before | after | moved by |
|---|---|---|---|
| AT1_d | no | yes | no_discrimination |
| AT3_beta | yes | no | none |
| AT4_r | yes | no | none |
| G2_heavy_ts | (no block) | yes | no_gaming |
| G2_partial | yes | unspecified | not computable |
| G3_pap | no | unspecified | not computable |
| G4_wa | no | yes | no_goals |
| IAFM_delta | unspecified | yes | no_peers, no_parents, no_item_memory, no_lesson_attachment, no_gaming |
| IAFM_delta_positive | unspecified | yes | no_peers, no_parents, no_item_memory, no_lesson_attachment, no_gaming |
| IAFM_theta | unspecified | yes | no_misconceptions, no_peers, no_lesson_attachment, no_help_seeking |
| IAFM_theta_below_mastery | unspecified | yes | no_misconceptions, no_peers, no_lesson_attachment, no_help_seeking |
| P10_spurt | no | unspecified | not computable |
| P10_var_ratio | no | unspecified | not computable |
| P1_gain_1101b | yes | no | none |
| P4_expert | yes | no | none |
| P8_pre_gain | no | yes | space_v7f, space_off, no_forgetting |
| P8_pre_post_dis | (no block) | yes | space_v7f, space_off |

A row moved by no arm reads `no`. That is a statement about the simulator: none of its 29 switches moves the
statistic beyond 3 base SDs. It is not a statement about the band.

There are four `unspecified` rows (G2_partial, G3_pap, P10_spurt, P10_var_ratio). Each is not computable in at least
one part: the statistic is not a finite scalar on every run, or the base has no between-seed variance. `merge` then
records the row as unspecified, and does not take a decision from the other parts.

## Sealed handling

The result carries arm names, yes/no/unspecified and the floor's pass flags only:
- every number of a held-out row is null;
- the z map and the public base values leave out every held-out and sealed key (#482);
- each run's sealed statistics stay in the gitignored `sealed-runs/` on the machine that made them, and were never
  pushed.

Before the merge, every part and the merged result scanned at 0 sealed hits.

`check_sealed_values` and `seal_bands --check` pass on this branch. The author read no held-out or sealed value or
band.

Before #482, the first launch's local part would have carried sealed keys outside the held-out set. A names-only scan
caught this before any value was read. That part was deleted unread, and the first six rented machines were ended
before their reports ran.

## Checks run

- `tools/check_sealed_values.py`
- `tools/seal_bands.py --check`
- `checks/test_disc_v2_sealing.py`
- `tools/check_band_review.py`: reports no guarded change, because `discriminating` is not a guarded field. This
  review is linked anyway, as the brief for this change asks.
