# c4m r2 screen (spent seeds 0-4; not a verdict)

| key | base | c4m-misvar | c4m-stack-null | c4m-stack-misvar |
|---|---|---|---|---|
| C4S_bottom | 0.382 | 0.126 | 0.514 | 0.202 |
| C4S_top | 0.612 | 0.412 | 0.614 | 0.396 |
| C4S_gap | 0.230 | 0.286 | 0.101 | 0.195 |
| C4S_bottom_holdout | missing in some arm |
| C4S_top_holdout | missing in some arm |
| EE1_peak_decile | 1.000 | 1.000 | 1.000 | 1.200 |
| EE1_top_over_bottom | 0.175 | 0.250 | 0.250 | 0.337 |
| EE2_ratio | missing in some arm |
| EE3_popular | -1.360 | -1.347 | -1.521 | -1.444 |
| EE3_correct | 1.912 | 1.912 | 2.140 | 2.140 |
| EE3_other | -1.968 | -1.597 | -2.277 | -1.891 |

| pattern | base | c4m-misvar | c4m-stack-null | c4m-stack-misvar |
|---|---|---|---|---|
| C4 | 5/5 | 0/5 | 0/5 | 0/5 |
| EE1 | 5/5 | 5/5 | 5/5 | 2/5 |
| EE3 | 5/5 | 5/5 | 5/5 | 5/5 |
| KP-b | 5/5 | 5/5 | 2/5 | 2/5 |
| KP-g | 5/5 | 5/5 | 5/5 | 5/5 |
| TK | 5/5 | 5/5 | 5/5 | 5/5 |
| AT4 | 5/5 | 5/5 | 5/5 | 5/5 |
| NW-h | 3/5 | 3/5 | 3/5 | 3/5 |

## Harm table: misvar vs base

| Pattern | Base | Edge-sitting (base) | c4m-misvar | c4m-misvar shift (SD) | c4m-misvar verdict |
|---|---|---|---|---|---|
| AT3 | 5/5 | — | 5/5 | AT3_quit [sealed] | ok |
| AT4 | 5/5 | — | 5/5 | AT4_r [sealed] | ok |
| B2r | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| C4 | 5/5 | — | 0/5 | C4S_gap -3.9 | **harmed (count+other statistic)** |
| EE1 | 5/5 | — | 5/5 | EE1_top_over_bottom +2.7 | ok |
| EE3 | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| G3 | 4/5 | G3_value@-0.35 | 4/5 | G3_value -0.0 (edge) | ok |
| IL3 | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| KP-b | 5/5 | — | 5/5 | KPb_before +0.0 | ok |
| KP-g | 5/5 | — | 5/5 | KPg_gap [sealed] | ok |
| LF | 5/5 | — | 5/5 | LF_rt [sealed] | ok |
| N1 | 5/5 | — | 5/5 | N1_low +0.0 | ok |
| N2 | 4/5 | N2_bottom@[sealed] | 4/5 | N2_bottom [sealed] (edge) | ok |
| NW-h | 3/5 | — | 3/5 | — (no banded statistic) | ok |
| P1 | 5/5 | — | 5/5 | P1_share_1101b [sealed] | ok |
| P11 | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| P13 | 5/5 | — | 5/5 | P13_summer_loss -0.0 | ok |
| P3 | 5/5 | — | 5/5 | P3_d10 [sealed] | ok |
| PS4 | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| S1 | 5/5 | — | 5/5 | S1_harvesters -0.0 | ok |
| TF | 5/5 | — | 5/5 | TF_ratio [sealed] | ok |
| TG | 5/5 | — | 5/5 | TG_routine [sealed] | ok |
| TK | 5/5 | — | 5/5 | TK_trap [sealed] | ok |

Harmed: ['C4']

## Harm table: stack-misvar vs stack-null

| Pattern | Base | Edge-sitting (base) | c4m-stack-misvar | c4m-stack-misvar shift (SD) | c4m-stack-misvar verdict |
|---|---|---|---|---|---|
| AT3 | 5/5 | — | 5/5 | AT3_quit [sealed] | ok |
| AT4 | 5/5 | — | 5/5 | AT4_r [sealed] | ok |
| B2r | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| EE1 | 5/5 | — | 2/5 | EE1_top_over_bottom +4.7 | **harmed (count+other statistic)** |
| EE3 | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| G3 | 5/5 | — | 5/5 | G3_pap [sealed] | ok |
| IL3 | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| KP-g | 5/5 | — | 5/5 | KPg_gap [sealed] | ok |
| LF | 5/5 | — | 5/5 | LF_rt [sealed] | ok |
| N1 | 5/5 | — | 5/5 | N1_low +0.0 | ok |
| N2 | 3/5 | N2_bottom@[sealed] | 3/5 | N2_bottom [sealed] (edge) | ok |
| NW-h | 3/5 | — | 3/5 | — (no banded statistic) | ok |
| P1 | 5/5 | — | 5/5 | P1_share_1101b [sealed] | ok |
| P11 | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| P13 | 5/5 | — | 5/5 | P13_summer_loss +0.0 | ok |
| P3 | 5/5 | — | 5/5 | P3_d10 [sealed] | ok |
| P5 | 5/5 | — | 5/5 | P5_rich_pt [sealed] | ok |
| PS4 | 5/5 | — | 5/5 | — (no banded statistic) | ok |
| S1 | 5/5 | — | 5/5 | S1_harvesters -0.0 | ok |
| TF | 5/5 | — | 5/5 | TF_ratio [sealed] | ok |
| TG | 5/5 | — | 5/5 | TG_routine [sealed] | ok |
| TK | 5/5 | — | 5/5 | TK_trap [sealed] | ok |

Harmed: ['EE1']

**Go/no-go:** stack-misvar C4 0/5; EE1 harmed on the base: see first harm table.
