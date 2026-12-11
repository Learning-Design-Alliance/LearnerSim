# HELP_DAY 1 as a release-base candidate: result

Plan: `preregistration.md` (committed before this result). Aggregates: `out/reading.json`, `out/fast-tier-helpday1.log`.
Code: dev df1bc41556eac9a215edacd2bde1d85d3b5ea8f9. Fast world (500 learners), the fast tier's 16 spent SD seeds, each with `HELP_DAY` 0 and 1.

## Verdicts

- **HELP_DAY 1 KEEPS THE BAND SET: no registry target leaves its band** (0 of 65 computed registry targets; P2-SC is not
  produced by the fast world).
- **FAST TIER PASSES WITH HELP_DAY 1** (`python3 checks/fast_tier.py --with HELP_DAY=1`: 16 of 16 fast targets in band,
  the plant found; the confirmed-out C4S and M4N rows read as on the release base).

## What moved

Two targets moved (paired |t| >= 3.5):

| target | band | HELP_DAY 0 | HELP_DAY 1 | shift (SE) | status |
|---|---|---|---|---|---|
| G1_pav | [-0.29, 0.02] | -0.3672 | -0.3472 | +0.0199 (0.0055) | out at both; toward its band |
| P5_item_repeat | [0.02, 0.12] | 0.0673 | 0.0642 | -0.0030 (0.0006) | in band at both |

Three changed status with no significant shift (|t| < 2). These need the full-size confirmation D0023 requires before
adoption:

| target | band | HELP_DAY 0 | HELP_DAY 1 | shift (SE) | status |
|---|---|---|---|---|---|
| ES_day_carry_r | [0.17, 0.40] | 0.1837 | 0.1667 | -0.0170 (0.0117) | in, then near miss |
| PS2_quit | [0.058, 0.14] | 0.0589 | 0.0572 | -0.0018 (0.0013) | in (on its lower edge), then near miss |
| NWc_gap_sd | [2, 4] | 2.0116 | -28.0321 | -30.0 (31.4) | in, then out; not a leave (t -1.0) |

NWc_gap_sd cannot be read in the fast world. It is NaN on 4 (HELP_DAY 0) and 5 (HELP_DAY 1) of the 16 seeds, and its
means are carried by single seeds (+19.0 and -311.4). Most seeds sit near zero in both arms, outside [2, 4]. So its
status change says nothing about HELP_DAY, and it needs a full-size reading.

Eighteen registry targets are out of band on the release base. None changes status under HELP_DAY 1.

No refit is needed. The default stays 0.

## D-record draft (awaiting the monthly validation; not numbered, not adopted)

> **HELP_DAY 1 joins the release base: helplessness lasts its school day.** *Draft. Adopted only if the monthly
> validation picks it as the most probable form in the helplessness-carry family; until then `HELP_DAY` stays 0 and this
> is not a decision.*
>
> **What would be set.** `HELP_DAY` 1 in `model/release_base.py` and `world.py`'s default, with the reference
> regenerated (`checks/fast_tier.py --update-reference`) and the seed SDs remeasured (`--measure-sd`) in the same commit.
>
> **Why.** In the release, learned helplessness decays by `HELP_DECAY` (.7) a school day with no bound, and that carry is
> unsourced. It is what gives the release's wrong-sign order effect on practice accuracy: teaching A before B lowers
> B's practice accuracy (the order-baseline study). Diener & Dweck 1978 observe the deterioration within one session of
> unsolvable problems and report nothing across days. With `HELP_DAY` 1, every tested order link reads with the right
> sign.
>
> **Evidence on the targets.** This study: no registry target leaves its band, and the fast tier passes. G1_pav moves
> toward its band. P5_item_repeat moves within its band.
>
> **To confirm before adoption (D0023).** Read ES_day_carry_r and PS2_quit at full size (1,500 learners, several spent
> seeds); in the fast world both are near misses under HELP_DAY 1. Read NWc_gap_sd at full size; it cannot be read in
> the fast world. Then score the held-out bands, which the validation alone reads.
>
> **Rivals.** The release's day-level carry (`HELP_DAY` 0, `HELP_DECAY` .7) is the default. The family's other forms
> (a sourced multi-day decay, a carry bounded by the learner's history) are not built. The validation's rival test
> answers both questions: is the default rejected, and which form leads.
