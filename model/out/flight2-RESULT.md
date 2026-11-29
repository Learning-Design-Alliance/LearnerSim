# Flight 2 result (Algebra I 2006-07 half B)

**FLIGHT 2: RETENTION PASSED (RIVALS NOT EXCLUDED AS THE WHOLE DROP: R1, R4, R7; UNTESTED: R2, R3, R6, R8, R9, R10, R11) (SECONDARY S-H1: PASS, D -0.035 [-0.044, -0.025]) (TERTIARY, EXPLORATORY: T-S4 READ, T-G READ, T-E READ, T-P READ, T-A READ)**

- retention: `FLIGHT 2 RETENTION: PASS (RIVALS NOT EXCLUDED AS THE WHOLE DROP: R1, R4, R7; UNTESTED: R2, R3, R6, R8, R9, R10, R11)`
- next_answers: `FLIGHT 2 NEXT ANSWERS: PASS`
- false_mastery: `FALSE MASTERY WITHIN TOLERANCE`
- region: `(a) confirmed: E3's CI covers 0 within the band and separates from Best-LR on U and on all rows`
- flight1_replication: `replication on half B: PASS`
- floor_of_record: `out/flight2-floor.json Retention floor: PASS at an earlier commit ()`
- S-H1: `S-H1: PASS, D -0.035 [-0.044, -0.025]`
- RIVAL SETTLING IN: `SETTLING IN: FORGETTING SIDE, F -0.039 [-0.057, -0.021], R -0.038 [-0.053, -0.024]`
- RIVAL R1: `R1: NOT READ (floor)`
- RIVAL R4: `R4: NOT READ (size)`
- RIVAL R5: `R5: FORGETTING SIDE, F -0.030 [-0.044, -0.016], R -0.042 [-0.055, -0.028]`
- RIVAL R7: `R7: NOT READ (size)`
- DECOMPOSITION: `DECOMPOSITION: NOT READ (floor)`
- E3 WITHOUT GAP TERM: `E3 WITHOUT GAP TERM: T U -0.067 [-0.072, -0.062], ALL ROWS -0.075 [-0.080, -0.070]`
- BEST-LR WITH PER-KC TIME WINDOWS: `BEST-LR WITH PER-KC TIME WINDOWS: NOT READ (floor)`
- T-S4: `T-S4: SINK LINE NOT CROSSED, OR 0.924 [0.898, 0.950]`
- T-G: `T-G: DESCRIPTIVE, flagged 0.0028, S1 r -0.383 (control -0.068)`
- T-E: `T-E: TRADE OFF, r -0.135 [-0.157, -0.112]`
- T-P: `T-P: RISES WITH ERRORS, slope +0.018 [+0.016, +0.020]`
- T-A: `T-A: MORE SLIPS AFTER A HINT, OR 1.313 [1.269, 1.357]`

PASS wording (A1.3): E3, with its gap term fitted on half B's training learners, leaves no detected residual drop at a return out of fold (U: T +0.003 [-0.003, +0.008]; Best-LR -0.063 [-0.068, -0.058]; ALL ROWS: T -0.005 [-0.010, +0.000]; Best-LR -0.071 [-0.076, -0.066]); a rival on the forgetting side is excluded as the whole drop, not as a share of it (rivals not excluded as the whole drop: R1, R4, R7); untested by this flight: R2, R3, R6, R8, R9, R10, R11; retention over returns of 1 day or more, pooled (about 85% of gap rows under 28 days); a miss confined to gaps of 28 days or more is detectable at about 50% only from m50 = not computed.

Known misses (A12.3): E3 flies with a registered change (Amendment 12: items seen 30 or more times take a slip asymptote profiled on such items; the gap term's dose is unbounded; an ABNORMAL gap pass is refitted), chosen on the spent G6 worlds that also judge it (on spent half A its closest clause, the real-strength item-frequency pair, passed at +.0023 against a limit of .0025), and with three known misses flown as flagged gaps: it mis-places items with little calibration data when difficulty depends on frequency (on half B's structure: the real-strength paired offset +0.0024 [+0.0005, +0.0044] against the limit of .0025, and the stress family ITEM-FREQUENCY STRESS FAMILY (report only): systematic +0.0016, paired +0.0040 [+0.0013, +0.0067], 5 of 25 fits over the clip cap (0.066-0.105)); it under-fits item-by-learner learning slopes (paired offset on half B's structure -0.0016 [-0.0027, -0.0005]); and on the simulator its knowledge-state intervals are over-confident (80% coverage 0.54-0.71, false mastery 0.13-0.30, from the committed A12 recovery job records at the current E3, recovery and runner code (plain world, seeds 0, 1, 39, 40)). The first pushes T toward a pass, the second toward a fail.

E3 null rule version 2 (A12.2 (e)), report only: ITEM-FREQUENCY STRESS FAMILY (report only): systematic +0.0016, paired +0.0040 [+0.0013, +0.0067], 5 of 25 fits over the clip cap (0.066-0.105)

False mastery, read beside (A12.3): on the simulator the flown E3 claims mastery too often (false mastery 0.13-0.30 at P >= .95, from the committed A12 recovery job records at the current E3, recovery and runner code (plain world, seeds 0, 1, 39, 40)).

Full record: out/flight2-RESULT.json. holdout.yaml (algebra0607, part B) records half B as spent by flight 2.
