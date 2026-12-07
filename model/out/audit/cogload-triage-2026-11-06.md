# Cognitive-load rig-1 miss, triage at levels 5 and 6 (6 Nov 2026)

Item `cognitive-load-rig1` (TRIAGED, level form). The miss: with its inputs held, cognitive-load gives P4_expert
**+.059** against the band [-.8, -.1], so the mechanism produces no expertise reversal. The fresh level 1-4
audit cleared the lower ladder (`out/audit/flight2-isolation-failures-audit-2026-11-06.md`).

Role: triage agent. I had no part in the rig-1 run or the audit.

What I did and did not do:
- Spent seeds 0-9 only, `nice 19`, 2 workers, about 450 block runs in 4.5 minutes of wall time (about 9 core-minutes).
- Screens only: nothing here decides a rung, a constant or a form.
- world.py, the rig-1 harness, `mechanisms.yaml`, `constants.yaml` and the decision log are unchanged.
- Nothing under the programme's private research folder was read, and `a separate study` was not touched.

Driver: `traces/cogload_rig1/cogload_triage.py`. It imports the committed `cogload_rig1.run_world` unchanged. Outputs
are in `traces/cogload_rig1/triage/`: `grid.json` and `saturation.json`.

**Rules and priors came first.** They are in `out/ledger/prior-cogload-triage-1106.json`, committed at 22:02:37 UTC.
The first run started about 22:05. Another session's commit, picked up the file unchanged; it carries the
prior, alongside that session's TG_routine files.

**Identity check.** The level-6 bounds need one in-memory substitution on world.py's redundancy line. So the driver
first reran N0 on seeds 0-9 through the scratch module. It reproduced `rig1.json` exactly: P4_novice [sealed], P4_expert
.0588.

## Level 5, parameter: one setting reaches, only at the band edge and at two grid ends (a form sign)

**The grid had 74 worlds.** Every point used the rig-1 schedule and statistic unchanged.
- GAMMA_L {0.3, 0.6, 1.2, 2.4}
- E_INNER {1, 3, 6}
- ROLE_AUTO_LOAD {0.8, 1.0, 1.2}. This sets the automation threshold for load at .60, .75 or .90, and it moves both the
  element count and the redundancy step.
- EXT_PROBS: base [.6, .3, .1] or heavy [.2, .4, .4]
- GAMMA_R at .5 throughout, plus GAMMA_R 0 and 1.5 at the other constants' base values.

**Why these ranges.** `constants.yaml` records no ranges for any of cognitive-load's constants: all are judgement and
unsourced. So the ranges above are mine. HINT_REMOVES, EXT_ALL_ROUTES and SUPPORT are inactive in this harness, so they
were not gridded:
- `help_ok` is False, so no hints are given;
- no chunk route exists;
- the harness has no rich tasks.

**Procedure.** The screen ran on seeds 0-4. A point went on to confirmation on seeds 0-9 if, on the screen, its
P4_expert was at most [sealed] and its P4_novice was in [[sealed], [sealed]].

| Screen result (seeds 0-4) | count |
|---|---|
| points with P4_expert <= [sealed] | 4 of 74 |
| of those, with P4_novice also in [[sealed], [sealed]] | 2 |
| points with P4_novice in [[sealed], [sealed]] | 53 of 74 |

The confirmation run, on seeds 0-9 (between-seed SD in brackets):

| Point | P4_novice | P4_expert | Verdict |
|---|---|---|---|
| GAMMA_L 1.2, E_INNER **1**, ROLE_AUTO_LOAD **0.8**, ext base | .354 (.137) | **-.106 (.084)** | qualifies; **edge** (.006 inside -.10, SD .084) and **grid end** on two knobs |
| GAMMA_L **0.3**, E_INNER 3, ROLE_AUTO_LOAD **0.8**, ext base | .481 (.076) | -.084 (.072) | does not qualify |

**Verdict by the rule: `PARAMETER REACHES ONLY AT EDGE/GRID END: form sign`.** Three of the form signs in PLAYBOOK §1
hold:
- **The only qualifying setting is an edge fit at grid ends.** It sits .006 inside the edge, against a between-seed SD of
  .084, and two of its knobs are at the ends of the grid.
- **The knob that drives the novice effect moves the expert key the wrong way.** Averaged over the rest of the grid,
  P4_expert rises with GAMMA_L, from [sealed] at [sealed] to [sealed], [sealed] and [sealed] at [sealed]. Overload relief pays the top third too.
- **The expert key has a floor near the null's value.** The lowest P4_expert on the whole grid is [sealed], at GAMMA_L [sealed],
  E_INNER 1 and threshold [sealed], where P4_novice is [sealed]. That is the null's [sealed], the redundancy cost alone: removing load
  takes the novice effect away with it. Only ROLE_AUTO_LOAD moves the expert key down. Its means are .003 at 0.8, .138 at
  1.0 and .255 at 1.2: classing more components as automated both removes their load and extends the redundancy
  halving to them.
- GAMMA_R has little effect. At 0 the expert key reads .133 and at 1.5 it reads .067, against .059 at base.

**No clean setting exists.** The miss is not a constant that is off.

## Level 6, form: saturation is not the cause; the redundancy cost's reach is

All runs used base constants on seeds 0-9 (between-seed SD in brackets where given).

**(a) The response has a ceiling, and it does compress the top.**

Unassisted post-probe accuracy by decile of planted knowledge (frac0, the mean of the unit's two components):

| frac0 decile | .06-.09 | .2 | .3 | .4 | .5 | .6 | .63-.75 | .75-.86 | .86-1.0 |
|---|---|---|---|---|---|---|---|---|---|
| pre-probe accuracy | .00-.02 | .04 | .08 | .14 | .23 | .34 | .47 | .59 | .65 |
| post-probe accuracy, unassisted | .06-.10 | .16 | .25 | .33 | .45 | .57 | .62 | .66 | .68 |
| post-probe accuracy, assisted | .25-.33 | .41 | .47 | .53 | .58 | .61 | .64 | .64 | .66 |

- With planted knowledge at the limit (loc +8, frac0 about 1, seeds 0-2), accuracy is **.683 before practice and .677
  after**. So the composite item tops out near .68 whatever the knowledge state.
- The audit's observation holds: the top three deciles' post-probe accuracy runs .62, .66 and .68.
- The ceiling is not set by cognitive-load. At full knowledge an expert's overload is 0: no unautomated elements, .6
  from the automated ones and at most 2 extraneous, against a capacity of about 3.4. The ceiling sits in the item and
  response layer (item difficulty, effort, idiosyncratic terms). It is a harness and item question for P4, flagged here
  and not pursued.
- The prior "response ceiling below .90" (.50) came out yes.
- Selected by the pre-probe, the top third reads .677 unassisted and the top tenth .755. The top tenth exceeds the
  frac0 ceiling because the pre-probe also selects on learner terms that persist. The audit's ".68 and .68" is the
  frac0 reading.

**(b) Bound B0: assisted learners gain nothing on the unit.** This puts every possible gain-side assistance cost at its
maximum.

| Key | value |
|---|---|
| P4_expert | **[sealed] ([sealed])**, inside the band |
| P4_novice | [sealed] ([sealed]) |
| top third's gain, assisted minus not | -.172 |

**The room exists.** Despite the ceiling, a gain-side cost can move the expert key well into the band. So saturation
does not stop a reversal. The prior "B0 at or below -.10" (.65) came out yes.

**(c) Bound B1: the redundancy multiplier set to 0.** This takes world.py's `mult` literal from .5 to 0, so automated
components gain nothing when assisted.

| Key | value |
|---|---|
| P4_expert | **[sealed] ([sealed])**, still above [sealed] |
| P4_novice | [sealed] |
| top third's gain, assisted minus not | -.083 |

The prior "B1 at or below -.10" (.30) came out no.

**Reading by the rule: `REDUNDANCY REACH BINDS`.** Even at its strongest, the current redundancy cost cannot reverse the
expert key. It acts only on components above the automation step (frac > .75), where the room left, 1 - theta/L, is
under .25. And it leaves the overload relief free. The top third's mean frac0 is .72, so on most of their components
assistance is pure relief, with no cost. What prevents a reversal is the form:
- the assistance benefit has no cost term;
- the cost is a step confined to automated components.

The response ceiling compresses the contrast but does not cause the miss.

## Proposed form changes (for rig 0, then a rig-1 rerun; not implemented)

Both proposals keep world.py's other statements. Each is stated as a rig-1 rerun on the committed harness (same block,
schedule, statistic, bands and null), with its own pre-stated reading. Both rest on the support-quality rule that J3
already records (`a literature note`, table row F3):

> "A support s supplies element e. The learner then carries κ_s (the cost of attending to the support) instead of
> (1 − a_ie) … The benefit (1 − a_ie) − κ_s turns negative past a_ie = 1 − κ_s."

That rule is the expertise-reversal account of Kalyuga, Ayres, Chandler & Sweller (2003), *Educational Psychologist* 38,
23-31 (C-task §3.6, read at abstract level): "techniques that are highly effective with inexperienced learners can lose
their effectiveness and even have negative consequences when used with more experienced learners". It is also the
redundancy effect in Sweller, Ayres & Kalyuga (2011, J3): guidance an expert already holds must still be processed and
reconciled with the expert's schema. Neither source gives a number for κ, so any κ is a judgement constant until a
target constrains it.

**F1. A graded cost of assistance on learning (the generative or redundancy route).**
- *Change.* Replace the step `mult = 0.5 if assisted and frac > .75 else 1` on the composite update with
  `mult = 1 - RHO * frac_c` for every component the assistance covers (assisted learners only).
- *Effect.* The cost grows continuously with what the learner already knows, and it is paid on every component, not
  only automated ones. This is the "benefit minus κ" rule applied to the gain: assisted practice replaces generation,
  and generation matters more the more a learner can generate.
- *Why it can reach.* B0 (the cost at its maximum: no assisted gain at all) gives -.626, and B1 shows the step version cannot reach.
- *Rig-1 test.* RHO in {.25, .5, .75, 1.0}, seeds 0-9.
- *Pre-stated reading.*
  - Supports the form: some RHO with P4_novice in [[sealed], [sealed]] and P4_expert in [[sealed], [sealed]], both at least one SD inside.
  - Refutes it: P4_novice drops below [sealed] before P4_expert reaches [sealed] at every RHO. That would mean the cost is not
    selective enough by prior knowledge.
  - Null: RHO = 0 with GAMMA_L = 0 should read near 0 on both keys.

**F2. Support carries its own load (the extraneous or redundancy route, J3 F3 as written).**
- *Change.* Assistance no longer removes two elements for free. Each unit component the support covers costs
  `KAPPA` elements in place of that component's own load `1 + E_INNER (1 - frac)`. For an automated component, whose
  own load is 0 (with .3 from the automated count), the support adds `KAPPA` that the unassisted expert does not carry.
- *Effect.* Assisted overload becomes
  `max(0, KAPPA * (supported components) + unsupported load + item_ext + .3 n_auto - capacity)`; on this unit the
  support covers both components, so it is `max(0, 2 KAPPA + item_ext + .3 n_auto - capacity)`. The relief is now `own load - KAPPA`, which turns negative past `frac = 1 - (KAPPA - 1) / E_INNER`.
- *Rig-1 test.* KAPPA in {.5, 1, 2}, seeds 0-9. Report the share of the top third with assisted overload above 0.
- *Pre-stated reading.*
  - Supports the form: the same two-key rule as F1.
  - Refutes it: the top third's assisted overload stays at 0 at every KAPPA. Because the cost acts through
    `max(0, ... - capacity)`, F2 harms only learners near capacity. If that refutation holds, a load-side redundancy
    cost cannot produce a reversal for under-capacity experts, and the reversal has to come through the gain (F1).
- *Note.* F2 changes the response route as well (`-GAMMA_R overload`). Its first rig-1 run should be reported with the
  N2 and N3 route splits, as the rig-1 README does.

**Rival to keep in view.** The model's rival "extraneous load as task design (paid by experts too)" (`mechanisms.yaml`,
suspected cause for P4_expert) predicts the same direction as F2. A rig-1 rerun cannot separate the two. Rig 0 should
check whether any P4 target can.

## Priors against outcomes

| Prior (`prior-cogload-triage-1106.json`) | p | Outcome | Surprise |
|---|---|---|---|
| some grid setting qualifies, any margin | .25 | yes: one, at edge and grid end | 2.0 bits |
| a clean qualifier exists | .10 | no | .15 bits |
| novice in band at the lowest-expert point | .50 | no (.009) | 1.0 bit |
| B0 at or below -.10 (room for a gain-side form) | .65 | yes (-.626) | .62 bits |
| B1 at or below -.10 (the redundancy cost alone, at full strength, reaches) | .30 | no (-.086) | .51 bits |
| response ceiling below .90 | .50 | yes (.68) | 1.0 bit |

## Proposed decision line (for the main session; not written to the decision log)

*"Cognitive-load rig-1 P4_expert miss, triage levels 5-6 (out/audit/cogload-triage-2026-11-06.md; spent seeds 0-9,
about 450 block runs, about 9 core-minutes; screens only; rules and priors in
out/ledger/prior-cogload-triage-1106.json, committed before any run):*
- *Level 5: of 74 settings of cognitive-load's own constants, one qualifies, at the band edge and at two grid ends:
  GAMMA_L [sealed], E_INNER 1, threshold [sealed], P4_expert [sealed] (SD [sealed]), P4_novice [sealed]. GAMMA_L moves the expert key the
  wrong way. The miss is a form miss, not a constant, and no constant is changed.*
- *Level 6: the composite response saturates near .68 accuracy, but that is not the cause. Zeroing assisted gain
  reaches -.626, while zeroing the redundancy multiplier reaches only -.086. The binding defect is the form: assistance
  relief has no cost term, and the redundancy cost is a step confined to automated components.*
- *Two candidate forms go to rig 0, then a rig-1 rerun with pre-stated readings: F1, a graded assistance cost on gain
  (1 - RHO frac, all covered components); F2, support carrying its own load KAPPA (J3 F3; Kalyuga et al. 2003).*
- *The ~.68 composite ceiling is flagged as an item and harness question for P4.*
- *Cognitive-load keeps flying flagged and its isolated rung stays none."*

Bears on: item cognitive-load-rig1.
