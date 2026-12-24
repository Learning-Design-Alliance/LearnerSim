# SYSTEM-MODEL.md → holistic learning model: drift audit (read-only, 10 Nov 2026)

Abbreviations: SM = the programme's SYSTEM-MODEL.md (not in this repository); WM = `model/`; mech = `WM/mechanisms.yaml`; OV = `WM/OVERVIEW.md`. "(inferred)" marks a judgement, not a recorded fact.

**Root finding.** The holistic model does not descend from SM. It descends from the maintainer's specification of the learner model (`WM/PREREGISTRATION.md:3-4`, written 2026-10-30; `WM/world.py:4`). No decision maps one onto the other. OV:80 says "`SYSTEM-MODEL.md` is not read by any code here". OV:465-468 (Q2) and `:70` leave the adopt-or-archive call open. As a result, almost every SM commitment below that the model lacks is FORGOTTEN, not RULED OUT.

## 1. SM claim by claim

### §1 System, loop, activity

| SM claim (line) | Status | Where |
|---|---|---|
| Separate L, G, C, D, A, Y (16-21) | CHANGED | Replaced by learner-side layers (OV:62-72) and 10 subsystems (`WM/flight.yaml:427-541`). G as a goal with a demand structure has no layer of its own. Demand appears only as element counts (cognitive-load) and item difficulty (observation-measurement). No decision. |
| Closed loop X→Y→X̂→D→A (35-44) | FORGOTTEN | E3 is "not in world.py; reads answers only" (`WM/page/theory.md:38`). The state-estimation entry says "the simulator … estimates nothing" (mech:2271). The platform policy reads raw accuracy from the day before ("two more if yesterday's accuracy was below 0.55", `world.py:43-45`), not X̂. |
| Logged propensities, do(D) as perturbation (42-44, 207-210) | PARTLY CARRIED | Randomised branch treatments exist: assistance, AI support, chess training, retrieval (`world.py:28,132-135`; PREREG P3, P4, P9). No propensity is recorded for D chosen by the system. |
| θ_l hierarchical; population prior updated per learner (32, 46-48) | CHANGED | The simulator draws per-learner capacity, traits and rate (`world.py:7-12, 56`). E3 holds static g + u_lk + β·log practice, with no θ_l (mech:1958 certainty.equation). The split follows grey-box M5, NOT JUSTIFIED (UNCALIBRATED) (`a separate study:50,74`). No WM decision cites it. |
| Unexplained variation kept as four separate parts (50-54) | FORGOTTEN | grep finds no "unmodelled agency" or "irreducible" in world.py, OV, PLAYBOOK or PROCESS. |
| X is an activity system, not only the learner (59-78) | CHANGED | Peers, teachers, parents and the class are carried as mechanisms (see E_t below). Tools, rules and the division of labour are absent (inferred). |
| E_t: other actors not static context (79-87) | CARRIED, unnamed | peer-help-networks, discussion-persuasion and parental-help. Teacher refutation (`world.py:167,268,309`); teacher support and agency (`world.py:199,210-211`); middle-school move (`world.py:2395`). No layer called E. |
| Y* plural valued outcomes (89-92) | CARRIED as observables | The simulator emits accuracy, time, rapid guessing, quitting, gaming, self-concept and value (`world.py:111`; PREREG P2, P11). No plural *objective* (valuedBy) exists (inferred). |
| Levels-of-theory table (94-104) | FORGOTTEN | No WM file cites "activity theory", ESTIMAND levels or "level of claim" (grep). `ESTIMAND` appears only in traces and `score_overlay1.py`. |
| Activity 𝒜 between D and transition; Π_A replaces π_t; O^A ≠ 𝒜 (106-126) | FORGOTTEN | Actions are generated directly from state. Effort τ is the nearest latent organiser (mech effort-state, `world.py:35`). No 𝒜 layer and no H_A. |
| S, significance: relational, not motivation, not a trait (128-138) | CHANGED, no decision | Value, self-concept, four goal traits and belonging are learner-level scalars that drive effort and learning rate (`world.py:38-41, 56`; mech value-achievement, goals-behaviour). The nearest relational form is effort-state's rival "task-level value (situated expectancy-value)", which is untested. (8 Nov) adds "sense of significance (mattering)" as a theory candidate under belonging-identity (item `significance-candidate`, NOTICED). That is a different construct from SM's S. |
| Desirable difficulty ≠ difficulty + significance (140-144) | not represented | |
| Six guardrails (146-160) | 6 CARRIED for E3 (reads answers only); 1-5 FORGOTTEN | |

### §2-§4 Objects, analogy, measured pieces

| SM claim | Status | Where |
|---|---|---|
| Variance tree / dynamics / leverage kept distinct; leverage never read from variance shares (162-172) | PARTLY CARRIED | PREREG P12 (shares depend on the platform). The leverage map has no WM counterpart. |
| §4.1: graph-state covariance is not Φ transfer (196-201) | CHANGED | The coupling mechanism makes mutualism produce *both* the general factor and near transfer (mech:39ff, claim). Rival `common-cause` (mech ~376) is SM's reading. S7 (transfer UNCALIBRATED) is not cited in mech (grep `transfer/` = 0). |
| §4.2: w vs v separated through time (202-206) | FORGOTTEN as a target | No residual-structure target (grep 0). |
| §4.5: nonergodicity (215-217) | CARRIED | PREREG P11 (between ≠ within). |
| §4.6: latent-dimension lifecycle (218-225) | CARRIED in another form | PROCESS "Latent drivers not yet named" (`WM/PROCESS.md:107-121`): flexible slot → fit → read → name. |

### §5 Graded H

| Claim | Status | Where |
|---|---|---|
| H in three layers: ordinal per criterion, rater facet, testlet (269-284); S4 result (292-307) | FORGOTTEN in the simulator / DEFERRED as a rival | observation-measurement has rater error N(0,.3) only: "no rater facet" (mech:1659-1662), "no rater identity … halo" (mech:1947). Rival "many-facet rater model" is untested (mech:1953-1955). S4 and MTMM-1 are not cited. |

### §6-§7 Claims, minimum model, gate

| Claim | Status | Where |
|---|---|---|
| Claim/principle/pattern typed over L, G, C, D, Y (353-367) | CHANGED | WM "targets" carry source, estimand and role (OV:44). They are not typed by object (§8). |
| Minimum model: static g, u_lk, m_li, M_l, z_l, θ_l (371-384) | CARRIED in E3, CHANGED in the simulator | E3 = grey-box M1 (`WM/reviews/2026-11-04-state-estimator-design-note.md:52-56`). Item memory and the sitting shift come back as E3 rivals E7 and E5 (same note:372-373). The simulator generates far more: mutualism growth, chunks, misconceptions. |
| "Smallest adequate" criterion: three horizons, calibration, replication, LOO (418-428) | CHANGED | WM uses pattern-oriented reproduction of targets plus rungs C0-C4 (OV §5). The three-horizon criterion survives only in the state-estimator benchmark (OV:31-32). |
| S3 rulings: g dynamics, M2, M3', M5, M6 NOT JUSTIFIED; M4 skipped after S1 NO GO; S2 HOLD (441-456; `:350-354`) | RULED OUT for E3; not applied to the simulator | The P7 band is corrected from grey-box (`WM/PREREGISTRATION.md:49-51, 4508`; `WM/targets.yaml:24214-24318`). The simulator still has per-learner rates, a daily state and growth of the level through mutualism. No decision says the generator may exceed the forecasting model (inferred to be legitimate, but unrecorded). |
| §7.1 attribution gate: arm-level completion, non-monotonicity, pooled bound (469-480; values withheld until the study is published) | FORGOTTEN | targets.yaml has no Prihar, ATTR-1, j6esa or attributable-fraction row (grep 0). |
| Cautions: traces are not mediators; D must not redefine H (484-490) | FORGOTTEN | not found |
| Class holon (HOLONIC-GRAPHS) | RULED OUT as constitutive state | H-CTX C1 JUSTIFIED (EEDI ONLY; NOT REPLICATED), C2 DETECTED ONLY (`a separate study:29-40`). H-MOVE: "class holon justified as pooling" (the programme board's history.json (not in this repository), 2026-10-08). |

### §8-§10

| Claim | Status |
|---|---|
| One study per object; claims typed by object (499-537) | CHANGED: replaced by mechanisms, rungs and the item ledger. |
| xAPI: four layers, typed references, episodes, design exposure ≠ action, policy provenance (552-570) | DEFERRED: SM §9 "not adopted" until S5 and S6 pass (539-542; NEXT-ROUND:331,342). Outside WM's scope. |
| Organising question (585-587) | CARRIED in spirit (OV:11-25). "Which interventions reliably change trajectories" is not the current priority, which is E3 (OV:27-32). |

## 2. In WM but not anticipated by SM

The following are in WM but not in SM: misconceptions and correction; discrimination; chunking and transfer-span; familiarity and recognition; option-elimination; known-state; cognitive-load (SM names only demand × state); self-concept comparison; attribution and persistence; belonging and identity; goals; peer networks; discussion and persuasion; parental help; summer break; age development and adolescence; rich task classes. The process side is also new: pattern-oriented modelling, rungs, test flights, detection floors on public corpora, history matching, the discovery, item and decision ledgers, and PROCESS §13-38. Only (north star) and (significance) connect back, and neither cites SM.

## 3. Companions against the mechanisms

MODEL-OF-LEARNING has **ten** propositions (P1-P10, `:33-232`). PREREG reuses the labels P1-P12 for different patterns: a naming collision.

| Finding | Use in WM |
|---|---|
| P1 Bernoulli residual | not a target (residual-structure grep 0) |
| P2 g + skill deviations | PREREG P1; E3 |
| P3 graph is a design object | consistent: E3 uses no graph; the simulator's Omega is domain membership (`world.py:14-18`) |
| P4 items ≈ learners | observation-measurement δ_item N(0,.6), idio .35 (mech:1944) |
| P5 measurement filters | observation, familiarity, option-elimination |
| P6 between ≠ within | PREREG P11 |
| P7 two timescales | PREREG P7, corrected 30 Oct |
| P8 momentary state binds on demand, "does not add a constant" | **contradicted in part**: τ enters additively, ZETA·τ (`world.py:35`). Only overload binds on demand. |
| P9 context ~6%, shapes behaviour more than correctness | class is in world.py; no class-share target found |
| P10 designs act on distributions | no tail target found (grep "tail", "order trial": 0) |

VARIANCE-TREE: variance-sources is cited at `WM/targets.yaml:23431-23440`, and that row's source was flagged as mis-cited. T7 G-COMP is cited in coupling (mech:409,447). Rule 1 (shares depend on the population) = PREREG P12. In WM, the companions are named only in a file not in this repository:447` and `theory-narrative.md`.

## 4. Citations of SM in the ledgers

- `discoveries.ndjson` (314 lines), `discoveries-retro.ndjson` (164), `items.ndjson` (220), `decisions.ndjson` (265): **zero** mentions of SYSTEM-MODEL, MODEL-OF-LEARNING, VARIANCE-TREE, activity system, propensity, O^A or Π_A.
- The only construct-word hit is "significance" (item `significance-candidate`, 2026-11-08), used in the sense of mattering.
- `roles.py --history` returns nothing for SYSTEM-MODEL, significance or layer.
- The last study citation of SM is 2026-10-08: H-MOVE and H-CTX on the board, plus `pisa-gc` and `innovation-audit`. That is before WM began on 2026-10-30. The only WM mention is OV (9 Nov).

## 5. OV §3 crosswalk (OV:62-72)

| Row | Judgement |
|---|---|
| Knowledge ↔ L, G | Half right. G (goal and demand) is not knowledge. Its demand part lives in cognitive-load and observation. |
| Beliefs and value ↔ L (beliefs) | Wrong anchor. SM has no beliefs in L. The anchors should be non-knowledge L (efficacy, anxiety, SM:237) and, for value, S (relational). The row erases the "not a learner field" commitment (SM:128-132, 549-550). |
| State that day ↔ L fast | Partly right. SM's fast state includes m_li (item memory), which OV puts in Knowledge. |
| Traits, home, growth ↔ X₀ | Wrong in part. Growth and age are Φ and θ_l. Parental help is E_t (SM:83), not X₀. |
| Action ↔ A, π | Outdated. SM replaced A with O^A and π_t with Π_A over 𝒜 (SM:124). Peers and discussion are E_t. |
| Observation ↔ Y, H | Right, but it omits that the three-layer graded H is missing. |
| Estimation ↔ X̂ | Right, but it should flag that X̂ is outside the loop. |
| Design and policy: "none" | **Wrong.** There is a fixed mastery policy, curriculum pacing and randomised branches (`world.py:43-45, 1905`). The correct entry is "present, unregistered, not driven by X̂". |
| Context: "none" | **Wrong.** Classes, teachers, climate and the school move (`world.py:167-211, 294-302, 2395`). |
| Missing rows | E (other actors); Φ and θ_l (transitions as their own layer); S; 𝒜 / O^A; w and v. |

## 6. Five most consequential drifts, none settled by a decision

1. **The loop is open.** E3 is not wired into world.py, and the policy reads raw accuracy. A decision must settle whether the simulator runs E3 inside the loop, with policy provenance and propensities, so that SM §1's identification consequences can be tested at all. If it does not, flights cannot speak to adaptive platforms.
2. **Significance became trait-like motivation.** Value, goals and self-concept are learner scalars that drive learning rate. A decision must settle whether SM's relational S (actor ↔ goal, a mediator, not do-able) is adopted, and whether mattering candidate is that S or a separate trait. Effort-state's untested situated-value rival is the obvious test.
3. **Grey-box parsimony is not applied to the generator.** g dynamics, learner-level rates, the sitting shift and item memory were NOT JUSTIFIED (S3), and transfer is UNCALIBRATED (S7). The simulator has all of them, and coupling asserts near transfer. A decision must settle which grey-box and S7 verdicts bind the simulator, and say explicitly that a generator may be richer than an identifiable forecaster, with its rivals carried.
4. **Graded H (S4) is absent.** Rater noise only; the many-facet rival is untested. A decision must settle whether rich tasks and any AI-graded flight use S4's ordinal, rater and testlet H, or whether it stays deferred with a named blocker.
5. **The §7.1 attribution gate is gone.** There are no randomised completion, non-monotonicity or pooled-bound targets. A decision must settle whether these become targets before any intervention claim from the holistic model, or whether intervention claims are declared out of scope.

Also open: OV Q2 (adopt SM as the official map, or archive it). Adopting it would mean correcting the Design, Context, Action and Beliefs rows and adding E, S and Φ.

Bears on: item significance-candidate; none of the others
