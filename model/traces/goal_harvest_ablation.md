# Goal -> harvesting ablation (PLAYBOOK §1 level 7, §6, §7; spent seeds 0-4; exploration, not counted)

Rule written 2026-11-04, before any ablation run. No constant is re-fitted here, and nothing is adopted.

## The term

`world.attempt`, ordinary practice in a taught domain (world.py 1664-1665), the per-attempt chance of answer
harvesting (`behav == 3`, answering wrong on purpose to be shown the answer):

    logit P(harvest) = HARV_BASE + harv_disp + GOAL_SCALE * (HARV_WA * WA + HARV_PAP * PAP - HARV_MAP * MAP)

with HARV_BASE -6.0, HARV_WA 1.0, HARV_PAP 0.6, HARV_MAP 0.8 (world.py 546; constants.yaml: judgement, unsourced) and
GOAL_SCALE .3 (shared by every goal -> behaviour link). WA, PAP, MAP are the learner's current goal (trait + weekly
state) in that domain. since G4_map's band is withdrawn and the gaming literature prints r ~ 0 between goal
orientation and detected gaming (Baker, Walonoski et al. 2008: "students do not game because of performance goals"),
this term has no direct support. The no-link rival: harvesting propensity does not depend on goals at all
(the learner's stable `harv_disp` and the base rate only).

## The switch

None is added: the three coefficients are module constants, and `OVERRIDE` sets them (world.apply_overrides; read at
call time). `HARV_WA=0.0,HARV_PAP=0.0,HARV_MAP=0.0` makes the goal sum exactly zero, so the logit is
HARV_BASE + harv_disp. The uniform draw is taken whatever the logit, so no random draw is added or moved; the
constants are read nowhere else (grep: world.py 546 and 1664-1665 only). With no override the code is the code that
produced the stored base runs, so byte-identity off holds by construction (no line of world.py changes).

## Arms (a working note not in this repository goalharv)

| arm | base | overrides added | patterns tag | self-concept tag |
|---|---|---|---|---|
| A0 (decides, off-base) | vpre: c2 + GAME_HARD 2 + GAME_BASE -6.25 (`c2-gh2-gb-6.25`, `c2gb625-h42.0`) | HARV_WA, HARV_PAP, HARV_MAP = 0 | `c2-gb625-gh0` | `c2gb625-gh0` |
| A1 (decides, 2PL-base) | vpre + OBS_2PL 1 (`c2-gb625-obs2pl`, `c2gb625-obs2pl`) | HARV_WA, HARV_PAP, HARV_MAP = 0 | `c2-gb625-obs2pl-gh0` | `c2gb625-obs2pl-gh0` |
| B0 (decomposition, information) | vpre | HARV_PAP, HARV_MAP = 0 (work avoidance kept) | `c2-gb625-gh0wa` | `c2gb625-gh0wa` |

B0 separates the mastery/performance part (the part sources speak to) from the work-avoidance part (G4_wa's
row). Seeds 0-4 (spent), patterns and self-concept runs, at most 3 cores.

## What is read (traces/goal_harvest_ablation.py -> out/audit/goal-harvest-ablation.txt)

For each arm against its base, as traces/obs2pl_screen.py:

- **Harm.** Every live pattern under the gated harm rule (`score.judge(base, arm, pids, seeds, mode="gated",
  ref=REF)`, pooled reference `out/harm-reference.json`) against the arm's base (decides) and, for information,
  against the reference c2 run `r7psi0-ca0.30-bi0.40`. Pass counts (of 5) for every live pattern, base and arm.
- **Calibration rows.** Every row of `score_v8g_c2.SPEC.calibration`, 5-seed means, base and arm, in or out of band;
  "left its band" = in on the base, out on the arm.
- **Every banded row by `targets.yaml` role** (held-out / tuned / diagnostic): means, paired difference and its SE
  (SD of the five per-seed differences / sqrt 5). Moved = |difference| > 2 SE. Held-out "better" / "worse" as in
  the OBS_2PL screen (into / out of band, or nearer / farther by more than 2 SE when out on both). Tuned rows are
  the calibration guard, never evidence.
- **The rows the question names**, printed whether or not they moved: harvesting (`harvest_share`,
  `S1_harvesters`), the G family (G1R_*, G1_*, G2_share, G2_heavy, G2_partial, G3_pap, G3_value, G4_map, G4_wa,
  G4_skip), H1 (H1_bottom, H1_top, H1_*_1101b), help (Z3_r_with_help, Z3_r_hint_rate, PS4_helpless, M4_density,
  M4_reciprocity) and achievement (P1_gain_1101b, P1_share_1101b, P2_achievement, V8E_C2_ach_controlled, AT1_d), each
  with its role and band where it has one.

## Predictions, written first

- G4_map moves toward 0 (the term is what makes it negative); G4_wa moves toward 0 in A0/A1 and stays in B0.
- harvest_share and S1_harvesters change little (the goal sum has mean near 0; the spread of harv_disp, SD 1.5, is
  five times the goal sum's GOAL_SCALE-scaled spread), so G2_share/H1 (tuned through GOAL_SCALE) stay in band.
- Achievement and help rows do not move by more than 2 SE.
- Prior, recorded before any arm run was read: P(no gated harm on A0 and A1, and no calibration row leaves its
  band) = .60.

## Verdict strings, written first

Per decision arm (A0, A1): `GOAL-HARVEST ABLATION <arm>: NO GATED HARM; CALIBRATION HELD` when no pattern is harmed
against its base and no calibration row leaves its band; otherwise `GOAL-HARVEST ABLATION <arm>: GATED HARM ON
<patterns>` and/or `CALIBRATION OUT <rows>`. B0 prints the same line marked `(information)`. Either way this is an
ablation, not a registration: it says what the term carries, the seeds are spent, and keeping or removing the term
is a separate decision.

## Results (2026-11-04, after the runs; out/audit/goal-harvest-ablation.txt)

Verdicts: `GOAL-HARVEST ABLATION A0: NO GATED HARM; CALIBRATION HELD`; `GOAL-HARVEST ABLATION A1: CALIBRATION OUT
V8E_r_value_pre`; B0 (information): no gated harm, calibration held. The A1 calibration exit is an edge crossing,
not a move: V8E_r_value_pre .298 -> .309 against an upper edge of .300, inside 2 SE of the paired difference, and the
OBS_2PL-off base already sits at .309 (out on both in A0 and B0). No pattern is harmed under the gated rule on either
base, against the base or the reference c2 run.

What the term carries (A0 / A1, diff, SE):

- **G4_map** [sealed] -> [sealed] ([sealed], [sealed]) / [sealed] -> [sealed] ([sealed], [sealed]): leaves its band (which withdraws).
  B0 (mastery and performance parts only) takes it to [sealed], so the MAP/PAP part carries G4_map.
- **G4_wa** [sealed] -> [sealed] ([sealed], [sealed]) / [sealed] -> [sealed] ([sealed], [sealed]): leaves its band. In B0 it stays at +.098
  (in band), so the work-avoidance part carries G4_wa. This is the one held-out row the full ablation costs, and it
  is the WA coefficient, not the mastery/performance one is about.
- **Harvesting** share .0073 -> .0066 (-10%, 2 SE moved) and S1_harvesters .024 -> .020 / .026 -> .019 (in band):
  the logistic's convexity, the goal sum's variance lifts the mean rate. Prediction "change little" held.
- **Other G rows**: G2_share, G2_heavy, G2_partial, G3_pap, G3_value, G4_skip within 2 SE. G1R_pav moves by about
  2 SE in opposite directions on the two bases (out on both); G1R_pap .022 -> .013 crosses its lower edge .02 in A0
  within noise (tuned, not evidence).
- **H1** (H1_bottom, H1_top, H1_*_1101b): every diff under .002, within 2 SE. **Help rows** (Z3, PS4, M4): within
  2 SE. **Achievement**: P1_gain_1101b and P1_share_1101b stay in band (A1 moves [sealed] and [sealed], > 2 SE, in
  band); V8E_C2_ach_controlled [sealed] / [sealed] (no band); AT1_d, P2_achievement within noise.
- **Other held-out rows** that moved: A0 P10_spurt better; LC_rho ([sealed]) and P10_var_ratio ([sealed]) worse, out on
  both; A1 N2_bottom [sealed] -> [sealed] leaves its band (N2 passes 3 -> 0 of 5, not a gated harm).

Reading: the goal -> harvesting term carries G4_map and G4_wa (the two rows that read the term's own correlation)
and about a tenth of the harvesting rate; nothing else the question names moves outside its noise, and removing it
harms no pattern. The no-link rival therefore costs exactly the rows that restate the term: G4_map (band withdrawn,
) and G4_wa (held, by the WA part alone). Prior P(no harm, calibration held on both) [sealed]: held on A0, A1 out
by an edge crossing.
