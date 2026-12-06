# Band review: the memory chain as the release base (D0069, proposed)

Written 6 Dec 2026 for the draft pull request that records D0069. It changes the release base (`model/world.py`
defaults, `model/release_base.py`: `G9_TT` 1, `G9_TT_MU` .03, `G9_M1_S1` 7) and so regenerates guarded files;
`tools/check_band_review.py` asks for a band review.

| file | change | band effect |
|---|---|---|
| `checks/reference/` | regenerated on the proposed base; `base.json` digest `9505e3bc618af096` (was `c6e49e9e1f3fa037`) | none: the stored band records are copies the run writes |
| `checks/fast-targets-sd.json` | remeasured on the proposed base (16 spent seeds, N 500) | none |
| `checks/fast_tier.py` | `TT_OFF` keeps the base as D0064 left it; `PRACTICE_OFF` and `FORMS_OFF` include it | none |

No band, band edge, `band_from`, type, role or clause changed, and no target moved between `targets` and
`confirmed_out`. **The fast tier fails on the proposed base** (KPbT_strong, below), and this review does not change
that: nothing was moved to make it pass.

Written without reading any held-out value or band. The reference and seed SDs are written by `checks/fast_tier.py`,
which drops held-out statistics (D0047); the full-tier readout drops every held-out key before writing; this review
names no held-out value.

## The fast tier (N 500, seed 0; seed SDs over 16 spent seeds)

RULE, BASE, IDENTITY (458 scalars exact against the regenerated reference) and PLANTS pass. TARGETS **fails**: 15 of
17 in band, one near miss, one out.

| target | band | D0064 base, 16-seed mean | proposed, mean | proposed SD | in band, 16 seeds (D0064, proposed) | seed 0 (proposed) |
|---|---|---|---|---|---|---|
| **KPbT_strong** | [.55, .75] | .722 | .772 | .012 | 15, **0** | **.785, 2.95 SD above: FAIL** |
| KPbT_weak_e | [.40, .70] | .642 | .692 | .016 | 16, 12 | .709, near miss (.59 SD) |
| P13_summer_loss | [.05, .35] | .340 | .255 | .033 | 11, 15 | .233, in band |
| H1_top | [.03, .45] | .413 | .376 | .037 | 11, 16 | in band |
| P9_testing | [.20, .90] | .391 | .378 | .052 | 16, 16 | in band (.414 to .320 at seed 0) |
| P5_item_repeat | [.02, .12] | .067 | .058 | .003 | 16, 16 | in band |
| P6_support | [.45, 1.5] | .507 | .488 | .022 | 16, 15 | in band |
| P2_achievement | [.58, .85] | .773 | .758 | .021 | 16, 16 | in band |
| P1_gain | [.02, .10] | .0341 | .0311 | .0091 | 15, 14 | in band |
| NWi_wicked | [1.0, 3.0] | 1.53 | 1.84 | .98 | 14, 12 | in band (2.63) |
| C4S_gap | [.26, .44] | .122 | .159 | .036 | 0, 0 | confirmed out (D0061) |
| C4S_bottom | [.23, .44] | .424 | .399 | .019 | 12, 16 | confirmed out (D0061), inside |
| C4S_top | [.60, .78] | .547 | .558 | .043 | 1, 2 | confirmed out (D0064) |

Every other fast target keeps its count within one seed.

**KPbT_strong leaves its band on every seed.** It is the share answering a strong misconception item correctly at
the course's end (a proxy row with a transport variance, D0059). The chain keeps more of what was taught, so the
end-of-course reading rises by about .05 in the fast world and at full size (.725 to .776, +.050, paired se .002; four
spent seeds, N 1500). KPbT_weak_e rises by the same amount and stays inside, near its upper edge. KPb_before (before
the course) does not move (+.002). So the move is the intended mechanism, more taught knowledge retained, read on a
row that was in band only because taught knowledge was being lost. It is not a band question and its band is not
touched. Options are for the maintainer (the pull request lists them).

**The other moves.** P13_summer_loss falls (.33 to .25 at full size): the summer loses less because more of each
gain is durable; it was fitted against S1 alone (D0062, D0064) and now reads as a guard, inside its band. H1_top and
H1_bottom fall (help asked after an error, -.035 and -.010 at full size), and P9_testing (the testing effect) is
unchanged at full size (+.001, se .024).

**Pattern verdicts in the reference** (the fast tier does not gate on them): P2 now fails and P11 now passes; V5B's
H1 passes; V6C and V7C report KP-b failed (KPbT_strong, which is public, decides the verdict before its held-out
clause is reached); V5C's M1 now reads sealed (its public clause passes and its held-out clause decides).

**Every other moved statistic.** 486 of 725 reference entries change. All follow from one cause, more taught
knowledge kept between practice events: knowledge and retention readouts rise (LB recall and recognition, SM
quarterly scores, SP1 means, KPb and KPc, P9's recall readouts), losses fall (P13 and its ratios, DF1's loss by
third), and the statistics downstream of achievement move with it (value, self-concept and effort correlations in the
V8E families, help-seeking, misconception counts M1 and M2, practice-volume counts T1_events and SL1_n). No statistic
is read at a new place: no readout, band or key changed.

## The full tier (N 1500, the tuned targets' readout, spent seeds)

The tuned targets' readout (TGT and PAT on seeds 0-3, the W423 wave readout on 20 seeds, KA on seeds 0-9), the
proposed base against the base as D0064 left it, on this tree, paired by seed. 219 of 447 statistics move beyond 2
paired SE; as above, a memory change moves most statistics that read learning over time.

Tuned rows (`role: tuned`, numeric band, computed by the readout; 34 rows; read against each row's raw band, this
tree's registry): **33 inside under the D0064 base, 32 under the proposed base.**

| tuned row | band | D0064 base | proposed | paired change (se) | in band |
|---|---|---|---|---|---|
| V8E_r_value_pre | [.168, .271] | .269 | .276 | +.007 (.007), not beyond 2 SE | leaves |
| P13_summer_loss | [.05, .35] | .334 | .252 | -.082 (.012) | stays in |
| H1_top | [.03, .45] | .399 | .363 | -.035 (.002) | stays in |
| H1_bottom | [.03, .45] | .332 | .322 | -.010 (.003) | stays in |
| DV1_r_maths_verbal | [.15, .35] | .180 | .160 | -.020 (.006) | stays in |
| V8E5_effort_on_value_given_sc | [.20, .47] | .291 | .314 | +.023 (.008) | stays in |
| P2_self_concept | [.15, .60] | .215 | .196 | -.019 (.003) | stays in |
| P2-SC | [.15, .60] | .217 | .201 | -.016 (.005) | stays in |
| V8E_ach_to_value | [-.01, .15] | .101 | .082 | -.019 (.005) | stays in |
| V8E4_PF2_value_direct | [-.07, .14] | .037 | .049 | +.012 (.002) | stays in |
| G1R_pav | [-.29, .02] | -.289 | -.280 | +.008 (.003) | stays in (was .001 from its edge) |
| RE1 | [-.06, .40] | .110 | .102 | -.008 (.002) | stays in |
| DC4_near_minus_far | [-.05, .30] | .030 | .037 | +.007 (.001) | stays in |
| G2_share | [.01, .06] | .0472 | .0461 | -.0011 (.0004) | stays in |

The other 20 rows do not move beyond 2 paired SE and keep their status. Four tuned rows (DC2_far, DC2_gap,
DC3_far_ratio, DC3_near_ratio) are not computed by this readout.

**V8E_r_value_pre leaves by .005 on a change inside its noise** (+.007, se .007); it sat .002 inside its upper edge
on the D0064 base. Not a real move; its band is not touched.

This readout scores each row against its raw band and does not apply stage C's filter on the uncertainty record's form
(that filter reads held-out values since D0068 and cannot run without the private file); it is a superset of the rows
stage C scores. A diagnostic on spent seeds, not a registration.

## The shared retention check

The four memory arms (the D0064 base, the proposed arm and the two rivals of D0069) were read against a pooled
retention band referenced at one day. **Every arm fails at 7 and 14 days, the D0064 base included**, and the arms are
within .008 of one another in every bin: the simulator's curve drops almost all the way between 3 and 7 days and is
then flat, where the real curves fall gradually through 60 days. The failure is shared, not the memory form's; its
cause is being diagnosed. D0069 is not adopted before that diagnosis and the maintainer's decision.

**Nothing moved to pass.** The arm was selected by a rule registered before its fresh seeds were read; no band edge was
looked at to choose it, and no band, role or fast-target list is changed here.
