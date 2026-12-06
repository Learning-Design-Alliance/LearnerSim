# D0027 The motivation stack R5 joins the release base

Recorded 24 Nov 2026 (David: "put R5 in the release base"). The release base's digest moves from
7d366b40e642d4f8 to 27c8636ceda0d0c5.

**Why.** Every V1 target reading (`clone_lab.Readout.targets`, `emulator_v2`'s C2 configuration, the diag scripts that
add `emulator_v2.R5`) reads the model with the motivation stack R5 on, but `release_base.REL`, and so `world.py`'s
defaults (D0026), left it out. The release base was therefore not the configuration the targets are read on.

**Decision.**

- `release_base.REL` gains R5's nine settings, exactly `emulator_v2.R5`: `V8E2` 1, `V8E4` 1, `VALUE_UNITS` 1, `V8E5` 1,
  `V8F` 1, `V8F_BV` 0.0, `V8F_BI` .40, `V8E2_PSI` 0.0, `V8F_CA` .30 (SOURCES: D0027). The harness flags `H`
  (`patterns.HARNESS_1101`, `1101B`, `1104`) stay outside the base, as before.
- `world.py`'s defaults move to match (V8E2, V8E4, VALUE_UNITS, V8E5, V8F 0 -> 1; V8E2_PSI .30 -> 0; V8F_CA .25 ->
  .30; V8F_BV .05 -> 0; V8F_BI .15 -> .40); no line added or removed. `WORLD_DEFAULTS_ARE_REL` stays True.
  `constants.yaml`: the nine values updated, each entry's notes say what it was (`--check` 0 problems).
- Readers that add R5 themselves (`clone_lab.readout_targets`, `emulator_v2`, the diag scripts) now set what is already
  there; they were not changed. Scripts that read world.py's defaults or REL as the release base now read
  R5 on, as intended; their stored outputs were not regenerated.

**Equivalence** (N 300, seeds 0 and 1, `Readout.targets`' job, 33 statistics each): the readers' configuration before
(old base + R5 + H, the commit before) and the new base + H with R5 not added give identical statistics and the same
digest on both seeds; so does the new base with R5 added again. R5 off by override
(`V8E2=0,V8E4=0,VALUE_UNITS=0,V8E5=0,V8F=0,V8F_BV=0.05,V8F_BI=0.15,V8E2_PSI=0.30,V8F_CA=0.25`) on the new base + H
equals the old base + H exactly. The check can see the change: R5 moves all 33 statistics.

**Fast tier.** Its reference (`checks/reference/`), plant and seed SDs (`checks/fast-targets-sd.json`) were made
with R5 off, and they stay as they were. Its runs set R5 back off (`fast_tier.R5_OFF`, the override above), and so do
E3 smoke's (`checks/e3_smoke.py` takes its override from the fast tier's base). David approved editing the BASE check
(option b) on 24 Nov 2026: BASE now compares the reference's digest with `fast_tier.read_digest()`, the digest of the
release base with `R5_OFF` applied (REL without R5's nine keys, which `R5_OFF` returns to their defaults before this
record: 7d366b40e642d4f8, the reference's), and the seed SDs are checked against the same digest. `read_digest()`
asserts that the keys `R5_OFF` sets are exactly the keys this record added to REL, so the exemption cannot hide any
other change to the base; a later base change still fails BASE until the reference is regenerated. With it the fast
tier gives exactly the statistics it gave before: RULE, BASE, IDENTITY (376 of 376 exact), PLANTS, and TARGETS 42 of
43 with the same near miss (`AT5_d`); E3 smoke passes.

Not chosen: (a) rewriting `base.json`'s digest, REL and SOURCES and `fast-targets-sd.json`'s `base_digest` would have
made two stored references claim a base their statistics were not made on; (c) regenerating the reference and the seed
SDs on the new base (R5 on) changes the fast tier's statistics, and it does not pass as things stand: one run (N 500,
seed 0) moved 423 statistics and failed TARGETS, `P8_pre_post` [sealed] against [[sealed], [sealed]], [sealed] seed SDs (measured
without R5) outside, with five near misses (`P1_gain`, `H1_bottom`, `C4S_gap`, `KPbT_weak_e`, `KPbT_weak_n`).

`diag/c4s_gap_diagnosis.py`'s `PH` and `N0` configurations, read on world defaults without R5, now set `R5_OFF`, so
a re-run reads what they read before.
