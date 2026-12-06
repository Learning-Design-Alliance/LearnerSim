# Cognitive-load candidate forms F1 and F2: rig 0, then a rig-1 rerun (6 Nov 2026)

Item `cognitive-load-rig1` (EXPLAINED, level form). found a form miss: with its inputs held, cognitive-load gives
P4_expert **[sealed]** against the band [[sealed], [sealed]]. It sent two candidate forms to rig 0 and then to a rig-1 rerun.
- **F1**: a graded cost of assistance on learning.
- **F2**: the support carries its own load.

My role was forms agent. I had no part in the rig-1 run, the level 1-4 audit or the level 5-6 triage.

**Result: F1 passes rig 1, at RHO = 1 only. F2 does not pass.** A pass makes F1 a **candidate for staging**. Adoption
is not decided here.

## What was done, and what was not

**Rules and priors came first.** They are in `out/ledger/prior-cogload-forms-1106.json`, committed in ****
(22:20:15 UTC) with the driver. The rig-0 arithmetic ran at 22:21 and the first rig-1 run started at 22:22.

**The rig-1 run was restarted once.** The container restarted during the first run and killed it during F2's KAPPA 1
setting. That run's log is kept as `traces/cogload_rig1/forms/rig1-killed-run.log`, and its partial JSON was deleted.
The whole rig 1 was then run again from the start (22:26 UTC). The rerun is deterministic: all 13 lines of the killed run's log
match it exactly, and every number below comes from the complete rerun.

**Driver.** `traces/cogload_rig1/cogload_forms.py`. Outputs are in `traces/cogload_rig1/forms/`: `rig0.json`,
`rig1.json` and `rig1.log`.
- The driver imports the committed harness `cogload_rig1.run_world` unchanged. The block, schedule, held state,
  statistic and bands are the same as before.
- It points the harness at an in-memory scratch copy of world.py, as `cogload_triage.py` does. The copy carries four
  substitutions, each asserted to match exactly once:
  - the composite redundancy line (F1);
  - a capture of the inner-element and covered-component counts (F2);
  - the assisted branch of the overload (F2);
  - a read-only trace of each practice attempt's overload.

**What was left alone.**
- world.py, `mechanisms.yaml`, `constants.yaml`, the harness and the decision log are unchanged.
- No pinned file was touched, nothing under the programme's private research folder was read, and `a separate study` was not
  touched.

**Seeds and cost.**
- Spent seeds 0-9 only, `nice 19`, 3 workers.
- The complete run is 320 block runs, and the killed run spent about 200 before it stopped. Each took about 4 minutes of
  wall time, about 0.4 core-hours for the two together.

**Scope of the forms.** The harness exercises only composite practice. So F1 is written on the composite update only,
and F2's hint and chunk branches are inactive. A staged version would have to decide three things the harness does not
reach:
- whether the short-item halving changes too;
- what F2 does on the hint branch;
- what F2 does on the chunk branch.

## Identity check (the no-op at each form's zero value)

| Patched module | P4_novice | P4_expert | Difference from rig1.json N0 |
|---|---|---|---|
| F1 at RHO = 0 | .8572 | .0588 | 0 on both keys (< 1e-12) |
| F2 switched off | .8572 | .0588 | 0 on both keys |

Both patches are no-ops at their zero values.
- **F1** multiplies the existing redundancy step by (1 - RHO frac). That is wording, "multiplied by", and it
  has an identity point.
- **F2** has no KAPPA value that equals world.py's "-2". So the form has a switch, and switched off it is world.py.
- **F1r** is a descriptive variant only. It is the triage write-up's literal reading, "replace the step": the .5 step
  is dropped and the factor stands alone. It has no identity point.

## Rig 0

**The balsa graph cannot read P4.** `balsa.py` lists P4_expert and P4_novice under NOT_REPRESENTED. The reason it gives
is heterogeneity: the sign of assistance is set by state. That is a listed failure region of rig 0. Per PLAYBOOK §5d, a
form whose behaviour lies there skips the graph screen and goes to rig 1. The graph screen was not run, and it decides
nothing here.

**The arithmetic screen.** No learner is simulated. The screen computes the one-step log ratio of assisted to
unassisted gain on the unit:

R = GAMMA_L (over_u - over_a) + ln(multiplier)

It is taken over the harness's planted knowledge, capacity and extraneous-element distributions, with terciles by
frac0 (200,000 draws).

| Setting | E[R] bottom third | E[R] top third | Mean gain ratio, top third | Rig 0 |
|---|---|---|---|---|
| current form | +1.197 | -.178 | 1.059 | (fails rig 1) |
| F1 RHO .25 / .5 / .75 / 1 | +1.16 / 1.13 / 1.09 / 1.04 | -.39 / -.67 / -1.07 / -1.87 | .87 / .68 / .49 / .30 | all pass |
| F1r RHO .25 / .5 / .75 / 1 | as F1 | +.004 / -.28 / -.68 / -1.49 | 1.11 / .86 / .60 / .34 | .25 fails; the rest pass |
| F2 KAPPA .5 / 1 / 2 | +2.57 / 2.50 / 1.87 | -.18 / -.29 / -1.06 | 1.14 / 1.01 / .49 | all pass |

Rig-0 verdicts: **F1 `PASS (go to rig 1)`**, **F2 `PASS (go to rig 1)`**. No setting was retired by the bound (no
stronger than the current form at every draw).

**Two arithmetic readings that rig 1 then confirmed.**
- **F2 relieves novices far more than the current form does.** Per component, the relief is own load minus KAPPA. On
  low-knowledge learners the intrinsic load is about 6.8, which F2 removes almost entirely. This is far more relief
  than the current -2, so the novice key was predicted to rise.
- **F2's pivots.** The relief turns negative past frac = 1 - (KAPPA - 1)/E_INNER. That is 1.17, 1.0 and .67 for KAPPA
  .5, 1 and 2, so only KAPPA 2 can harm unautomated top-third components.

**Rival.** The rival is "extraneous load as task design (paid by experts too)". Encoded as one more extraneous element
in both arms, it **raises** the top third's E[R] by **+.174**, which is the wrong direction for a reversal. That fits
the level-5 grid, where the heavy extraneous mix raised P4_expert (mean [sealed] against [sealed]). As a task-design term the
rival cannot produce the reversal. It produces F2's direction only when the extraneous load is attached to the
support, and then it is F2. So no P4 target separates "the support's own extraneous load" from F2.

**Rig 0 predicted rig 1 poorly.** The one-step R gives the current form a negative top-third E[R] (-.178), yet rig 1
reads +.059 for it. Rig 0 passed all 11 settings. Rig 1 put 2 of them in both bands: F1 and F1r at RHO 1. For this
contrast the one-step arithmetic is a sign screen only, and it is too lenient to rank settings. That is a calibration
point for the weekly retro (PLAYBOOK §5e).

## Rig 1 (spent seeds 0-9, N = 1,500; 10-seed mean, between-seed SD in brackets)

Bands: P4_novice [[sealed], [sealed]], P4_expert [[sealed], [sealed]].

Shared worlds:
- N0 (current form): .857 (.075) / +.059 (.081).
- N1 null (GAMMA_L = GAMMA_R = 0, form off): -.055 (.064) / -.079 (.091).
- Top-third assisted overload in N0: share .030, mean .020. Unassisted mean .298.

**F1, the deciding form (step x (1 - RHO frac))**

| RHO | P4_novice | P4_expert | Null with the form on | Setting reading | Novice rule |
|---|---|---|---|---|---|
| [sealed] | [sealed] ([sealed]) | [sealed] ([sealed]) | [sealed] / [sealed] | P4_expert above band | NOVICE HOLDS (clean) |
| [sealed] | [sealed] ([sealed]) | [sealed] ([sealed]) | [sealed] / [sealed] | P4_expert above band | NOVICE HOLDS (clean) |
| [sealed] | [sealed] ([sealed]) | [sealed] ([sealed]) | [sealed] / [sealed] | P4_expert above band ([sealed] short) | NOVICE HOLDS (clean) |
| **1.0** | **.463 (.074)** | **-.207 (.079)** | -.348 / -.272 | **IN BOTH BANDS (clean)** | NOVICE HOLDS (clean) |

**Verdict: `F1 SUPPORTED: CANDIDATE FOR STAGING (at RHO=1.0)`.**
- P4_expert sits [sealed] inside the band's top edge, against an SD of [sealed].
- P4_novice sits [sealed] inside the lower edge, against an SD of [sealed].
- Both null arms are outside the novice band.
- Assisted minus unassisted gain is -.090 for the top third and +.123 for the bottom third.

**F1r (descriptive: the step replaced by (1 - RHO frac))**

| RHO | P4_novice | P4_expert | Reading |
|---|---|---|---|
| [sealed] | [sealed] ([sealed]) | [sealed] ([sealed]) | P4_expert above band |
| [sealed] | [sealed] ([sealed]) | [sealed] ([sealed]) | P4_expert above band |
| [sealed] | [sealed] ([sealed]) | [sealed] ([sealed]) | P4_expert above band |
| 1.0 | .464 (.074) | -.185 (.081) | IN BOTH BANDS (clean) |

The verdict is in the same class as F1's: `F1r SUPPORTED ... (at RHO=1.0)`. The .5 step on automated components adds
about -.02 to -.06 to the expert key, depending on RHO.

**F2 (support carries KAPPA elements per covered component)**

| KAPPA | P4_novice | P4_expert | Top-third assisted overload: share / mean | N2 (GAMMA_R = 0) | N3 (GAMMA_L = 0) | Reading |
|---|---|---|---|---|---|---|
| .5 | **1.592 (.120)** | +.060 (.082) | .076 / .038 | 1.177 / +.078 | -.022 / -.055 | both keys out (novice above, expert above) |
| 1 | **1.487 (.099)** | +.052 (.081) | .280 / .200 | 1.143 / +.068 | -.022 / -.055 | both keys out (novice above, expert above) |
| 2 | [sealed] ([sealed]) | [sealed] ([sealed]) | [sealed] / [sealed] | [sealed] / [sealed] | [sealed] / [sealed] | P4_expert above band; NOVICE HOLDS (clean) |

**Verdict: `F2 NOT SUPPORTED: assisted overload reaches the top third but no KAPPA puts both keys in band`.**
- The refutation rule did not fire: at KAPPA 2, 90% of the top third's assisted practice cells carry overload.
- But that load reaches the expert key only weakly. At KAPPA 2 the key reads -.070, against the top third's assisted
  overload of 1.395 and an unassisted overload of .298.
- At KAPPA ≤ 1 the support removes nearly all of a novice's intrinsic load. That pushes P4_novice far above the band
  (d about 1.5).
- F2's N3 split equals the base N3 exactly (-.0216 / -.0549), as rig 0 predicted. With GAMMA_L at 0, F2 changes nothing
  the harness keeps.

## Reading

- **F1 at RHO = 1 is the only setting that reverses cleanly.**
  - It is the end of grid, but also the form's natural bound. At RHO 1 assisted gain is (1 - frac) times the
    step, and above 1 assisted practice would unlearn.
  - The expert key falls about linearly in RHO, roughly -.26 per unit, and reaches -.1 at RHO .75.
  - So the pass carries one PLAYBOOK §1 caution. The margin exists only at the bound: RHO .75 misses by .002, and a
    knob confined to [0, 1] has no room past it.
  - The novice key holds clean at every RHO (.77 down to .46), so the cost is selective by prior knowledge, as the
    form intends.
- **F1's cost acts without any load term.**
  - With GAMMA_L = GAMMA_R = 0 and RHO 1, both keys go negative (-.348 / -.272).
  - So the reversal at RHO 1 is cognitive-load's overload relief for novices plus a load-free cost of assistance on
    generation.
  - Two questions for staging are not settled here: whether this belongs in cognitive-load at all, or in a
    generation/assistance mechanism, and whether its null should switch it off.
  - The rule as written uses both null arms. Both fail, so the setting discriminates.
- **F2, as worded, fails.** Load-side redundancy acts only where assisted load exceeds capacity, and the "own load
  replaced" wording over-relieves novices. A KAPPA above 2 might pull the novice key back into band and push the expert
  key further, but that is a new grid, not this test. It is noted, not run.
- **What KAPPA and RHO would rest on.** Neither source gives a number for RHO or KAPPA (J3 F3; Kalyuga et al. 2003), so
  RHO = 1 would be a judgement or structural constant. F2's KAPPA enters with GAMMA_L as a product (GAMMA_L x KAPPA)
  wherever the overload is not clipped.

## Priors against outcomes (`prior-cogload-forms-1106.json`)

| Prior | p | Outcome | Surprise |
|---|---|---|---|
| identity holds on both patches | .95 | yes | .07 bits |
| rig 0: F1 passes | .85 | yes | .23 bits |
| rig 0: F2 passes | .65 | yes | .62 bits |
| rig 0: F2 KAPPA .5 retired | .60 | no | 1.32 bits |
| rival (task design) raises the expert benefit | .75 | yes (+.174) | .42 bits |
| F1 SUPPORTED | .50 | **yes (RHO 1)** | 1.0 bit |
| F1 novice holds clean at every RHO | .55 | yes | .86 bits |
| F1 expert falls monotonically in RHO | .85 | yes | .23 bits |
| F1r verdict in the same class as F1 | .70 | yes | .51 bits |
| F2 NOT SUPPORTED (other) | .60 | **yes** | .74 bits |
| F2 novice above band at some KAPPA | .45 | yes (KAPPA .5 and 1) | 1.15 bits |
| F2 N3 equals base N3 | .85 | yes | .23 bits |
| every null arm outside at least one band | .90 | yes | .15 bits |

## Proposed decision line (for the main session; not written to the decision log)

*"Cognitive-load candidate forms at rig 0 and rig 1 (out/audit/cogload-forms-rig1-2026-11-06.md; rules and
priors in out/ledger/prior-cogload-forms-1106.json, committed in an earlier commit before any run; spent seeds 0-9, in-memory
patched world.py, world.py unchanged; identity at each zero value exact):*
- *F1 (assisted composite gain x (1 - RHO frac), on top of the redundancy step) is SUPPORTED at RHO = 1 only:
  P4_novice [sealed] (SD [sealed]), P4_expert [sealed] (SD [sealed]), nulls outside. It is a candidate for staging, not adopted.
  Cautions: the pass is at the grid end, which is the form's natural bound (RHO .75 gives -.098). The cost acts without
  any load term (null with the form on: -.35/-.27), so where it lives and its null are staging decisions. The
  short-item, hint and chunk branches are undecided.*
- *F2 (support carries KAPPA elements per covered component) is NOT SUPPORTED. At KAPPA ≤ 1 it removes novices'
  intrinsic load (P4_novice [sealed]-[sealed]); at KAPPA 2, P4_expert reads [sealed] with the top third overloaded on [sealed] of
  assisted cells.*
- *Rig 0: balsa cannot represent P4 (heterogeneity), so the forms skip its graph screen. The one-step gain arithmetic
  passed all 11 settings and rig 1 two, so it is a sign screen only on this contrast (retro calibration point). The
  task-design rival raises the expert benefit, so it cannot carry the reversal.*
- *Cognitive-load keeps flying flagged, and its isolated rung stays none until a form is in world.py."*

Bears on: item cognitive-load-rig1.
