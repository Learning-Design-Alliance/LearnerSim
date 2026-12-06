# Row 408 joint re-score: NOTICE_K, SKIP_PAV and Q_RUN together

Design: the docstring of `diag/row408_joint_rescore.py` (pre-registered; one code-only amendment to
floor check F4(d), made before any result past the floor was read). Outputs: `diag/out/row408-joint/`.
Development evidence on spent seeds. A proposal, nothing adopted, no default changed.

Base: D0025/D0026 (the release base with R401_SD 3). Main has since added R5 (D0027); this was not re-run on it.
Compute: 505 jobs, 19.5 core-hours, local, nothing rented.

## Floor

All seven checks pass (F0-F6). F2 reproduces the fast tier's reference exactly, and the hold's three readings
(P8_pre_post [sealed], AT5_d [sealed] and [sealed]) are reproduced on the pre-D0025 base.

The amendment: F4(d) asked that QRUN and NOTICE rise strictly with their constants "over the stage-2 cells". Stage 1
kept only NOTICE_K 8, so for NOTICE there was one level and the check could not be evaluated. Both readouts are analytic
in their constant, so with one level kept the mapping is now checked over the 18-cell grid (and asserted equal to the
values used on the kept cells).

## What came back

**The verdict line reads "no admissible combination but the current; current (8, .6, .5) stays". That is true by the
pre-registered rule, and it is not evidence that the current setting fits best.**

- NOTICE_K 5 and 3 (12 cells) are INADMISSIBLE at stage 1, by +5 to +10 SD on TF_ratio and TG_ratio. That part is
  decided: NOTICE_K stays 8.
- The five other NOTICE_K 8 cells are UNRESOLVED, for two different reasons (correction, 24 Nov: an earlier
  version of this note said every one had an interval crossing the band edge; only one does):
  - (8, .6, .74), (8, .6, .81) and (8, .53, .74) pass the guard on every key on the real data. They are UNRESOLVED
    because the G3 plant check fails at 31 seeds: on P10_spurt, T1_dip_share, P10_var_ratio or P4_novice the interval
    is about +-.5 to .6 SD wide, so a planted +.5 SD move and a planted +1.5 SD move both read UNRESOLVED. For
    (8, [sealed], [sealed]) the only such key is P4_novice, at exactly the edge (planted [sealed] reads [[sealed], [sealed]]); its real move
    is +.16 SD [-.34, +.66].
  - (8, [sealed], [sealed]) is UNRESOLVED on the data: P10_var_ratio moved [sealed] SD [[sealed], [sealed]], an interval containing the
    1 SD limit.
  - (8, .53, .5) has the NWc_gap_sd defect below and fails the plant check on nine keys at 16 seeds.
  Only an ADMISSIBLE cell enters the likelihood, so REL is scored alone and takes posterior 1.
- With the unresolved cells admitted (sensitivity S7, pre-registered beside), the likelihood ranks:
  (8, .53, .81) .370, (8, .53, .74) .354, (8, .6, .81) .155, (8, .6, .74) .109, (8, .53, .5) .010, REL .003.
  REL misses QRUN by -2.71 SD; every Q_RUN .74/.81 cell removes that miss. SKIP_PAV .53 improves SCHW (+2.83/+2.86
  against +3.14/+3.19).
- Q_RUN .74 v .81 remains a tie (.370 v .354 at SKIP_PAV .53).
- The guard-only targets do not separate the cells: TG_ratio [sealed]-[sealed], AT5_d [sealed]-[sealed], P8_pre_post [sealed]-[sealed], all
  in band on every NOTICE_K 8 cell. S6 (AT5_d and P8_pre_post in the likelihood) changes nothing.

## For row 412

SKIP_PAV stays .6 under the pre-registered verdict, so row 412's staged read at .6 would stand. But the marginal is not
clear: if David moves SKIP_PAV to .53 on the S7 reading, row 412's read has to be redone.

## Known defect

NWc_gap_sd (a patterns.py statistic, pinned) returns inf on some seeds (four of 16 on (8, .53, .5); 17.9 on one seed of
(8, .53, .74); REL's own values range -3.0 to +4.0). That is why (8, .53, .5) reads "-inf SD [nan, nan]". It decides
nothing here (the cell is UNRESOLVED on two other keys and has posterior .010 under S7), but it is a heavy-tailed guard
key and should not be used as a guard until the statistic is fixed.

## Confirmation of (8, .53, .74) (25 Nov, David: "Yes run the confirmation.")

`diag/row408_confirm.py` (pre-registered before any run; chosen after reading the re-score, so it is a confirmation
David asked for, not the re-score's rule). REL and (8, .53, .74) on 17 more spent seeds (41-57; 32-36 reserved for
v8f and not used), the same lab, base and guard. Outputs: `diag/out/row408-joint/confirm/`.

- ROW 408 CONFIRM (8, .53, .74): ADMISSIBLE AT 48 SEEDS. Every one of 26 guard keys admissible; G3's plants all read
  as expected. P4_novice [sealed] SD [[sealed], [sealed]].
- Likelihood with REL and (8, .53, .74) the admissible set: (8, .53, .74) .991, REL .009.
- Advice (E19 on 31 seeds): floor AF1-AF3 pass; NO RECOMMENDATION CHANGES ON E1-E9. E10 (held out of the advice)
  settled, arm ahead, shift +.000.
- 159 jobs, local, nothing rented. Base D0025/D0026; D0027 not in it.
