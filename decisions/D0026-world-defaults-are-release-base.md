# D0026 World.py's defaults are the release base (row 404)

Recorded 24 Nov 2026. A change to the code's defaults, not to the base: the release base (D0002, `release_base.REL`,
digest 7d366b40e642d4f8) is unchanged, and the model it defines is unchanged.

**Why.** Until now `world.py`'s defaults were the model before the release base's settings (G9 0, OCC_SD 0, QUIT_CURVE
0, FACT_FIX 0, R401_SD 0, ...), so a run with no override gave the older model, and two readings had been made on world
defaults by mistake (D0002). Row 404 makes the code as it stands the release base.

**Decision.**

- Every key of `release_base.REL` is now `world.py`'s default, at the base's value: `G9` 1, `G9_F1_SESS` 4,
  `G9_F1_RTRACE` True, `G9_R102` 1, `G9_R102_AS` .0625 (was .5), `G9_T1` 1.7435547991921907 (was the rule's
  3.4871095983843814), `OCC_SD` .32, `FACT_FIX`, `FACT_FIX_GROWTH` and `FACT_FIX_SHOWN` 1, `QUIT_CURVE` 2, `R56_POT`
  .11248, `R188_RED` 2, `R188_KNOWN` 4, `R188_RED_C` 32.0, `WD_CLOCK` 1, `R401_CS` 1, `R401_SD` 3. The other REL keys
  already had their base values. No line was added or removed in `world.py`, so every recorded line and code anchor
  stands.
- `release_base.WORLD_DEFAULTS_ARE_REL` is now True (`python3 model/release_base.py`: "world.py defaults are the release
  base").
- Every switch's earlier setting stays reachable by `OVERRIDE`: the fast world (500 learners, seed 0) run with the 18
  earlier defaults written as an override gives every statistic of the commit before this one on its world defaults,
  exactly (377 of 377).
- The fast tier now runs the code as it stands: its runs set no base override, so IDENTITY reads world.py's defaults,
  and BASE also fails when world.py's defaults are not the release base. A later change to the base therefore sets
  REL and world.py's default in the same commit. The reference was regenerated (`--update-reference`) and came out
  identical, byte for byte: world.py's defaults give exactly the statistics the release base gave by override (376 of
  376), as they must, since the defaults now are that base. The seed SDs are unchanged (same base digest).
- `constants.yaml`: the 18 entries' `value` is the new default and each entry's notes say what it was (`--check` 0
  problems; `--reline` changed no line).

**Not changed.** Scripts that read world.py's defaults on purpose (the static analysers `mechanism_map.py`,
`tangle_classification.py`, `judgement_screen.py`, and diagnosis scripts with a "world defaults" reading) now read the
release base when run again; their stored outputs describe the earlier defaults and were not regenerated here.
Scripts that set a switch from 0 to its base value by override (as the two re-reads below did) now set what is already
there.

**Re-reads on the release base.** The V1 quitting-curve test (`diag/v1_quit_curve.py`) and row 262's FAM_HALF_X test
(`diag/row262_fam_half.py`) were read on world defaults and again on an earlier, partial release base
(`diag/v1_release_base_reread.py`: G9 family and OCC_SD only, FACT_FIX 0). `diag/row404_reread.py` (its pass rule
committed with this record, before any run) re-reads both on the release base as it now is, N 1500, spent seeds 0-9,
paired (`model/out/row404-reread/result.json`, `ka.json`; development evidence on spent seeds). The code check passed
(one fingerprint for all 30 runs) and both settings express on seed 0.

- **The quitting curve** (QUIT_CURVE 2 against 0 on the base): **BRING TO DAVID**, the same decision as both recorded
  readings, with different reasons.
  - Target harm: `G2_share` .0572 -> .0613 against an upper edge of .06 (not within one SE of the edge). As recorded.
  - Target gain: `H1_bottom` .2003 -> .1885, into [.05, .20] (EDGE). The world-defaults reading had this gain; the
    earlier release-base reading did not.
  - `V8E_ach_to_value`, a harm on the earlier release base, is not a flip here: it is outside its band [.09, .14] with
    the curve off and on (.0822 and .0842).
  - Known answers (N 400, seeds 0-9): **B2 is now a harm**, PASS -> "FAIL (no effect)" (g .029 -> .009; paired change
    in D -.0033, SE .0014). The earlier release-base reading had B2 and B6_novice as gains; neither is a gain here
    (B6_novice passes with the curve off and on, g .206 -> .147).
  - Design advice: FLOOR FAIL: NOT READ, as on the earlier release base, but for a different reason: the planted
    worked-example effect (R55_WE 2) now moves E6 the wrong way (-.0123, SE .0011, against + at 3 SE required), so
    whether any recommendation changes with the curve is not established. F0 (null) and F4 (the switch takes) pass.
  - 15 statistics move by 3 or more base SDs, all quitting readouts or unregistered or diagnostic ones (the largest:
    `P5_item_pairs` +12.9, `P11_between` -11.9, `P11_within` -11.3, `quit_day_share` -10.5).
- **Row 262** (FAM_HALF_X 1 against 3 on the base): **BRING TO DAVID**. One flip, a gain: `V8E_ach_to_value` .0842 ->
  .0923, into [.09, .14] (EDGE; base SE .0066). Changed from the world-defaults reading ("KEEP 3 AND DISCLOSE", no
  flip) and, in its reason, from the earlier release-base reading (`H1_bottom` IN -> OUT, which is not a flip here:
  .1885 -> .1901, in band both ways). No statistic moves by 3 base SDs.
- On the release base itself (the curve on, FAM_HALF_X 3) two tuned targets read outside their bands over these seeds:
  `G2_share` .0613 (band [.01, .06]) and `V8E_ach_to_value` .0842 (band [.09, .14]).

Both decisions are for the maintainer; this record changes no setting because of them.

(FAM_HALF_X was kept at 3 then. D0087, 23 Dec 2026, sets it to 1.)
