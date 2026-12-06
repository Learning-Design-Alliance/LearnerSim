# belonging-identity rig-1 miss: triage at levels 5-6 (7 Nov 2026)

Triage agent (claude/unspecified, sub-agent of an earlier session). I had no part in the rig-1 run, the
6 Nov audit or the band re-derivation. Item `belonging-identity-rig1`. Spent seeds 0-9 only, at most 3 cores, nice 19.
**Screens only: nothing here adopts a constant.** No edit to world.py, targets.yaml, mechanisms.yaml or the
decision log. Nothing under the programme's private research folder and no corpus was read.

**Verdict: PARAMETER FIX: BS_REC = 0.15 (screen only)**: the standing weight in the weekly appraisal, halved from 0.30.
Block alone at that setting: B1_test **[sealed]** (between-seed SD [sealed], seeds 0-9), [sealed] SD inside the blind band
[.05, .25]. Its null reads .017, outside the band. No other statistic the block feeds leaves its band.

## Order of work

1. I read the inputs: PLAYBOOK §1 and §5e, PROCESS 19b and 28, the 6 Nov audit, the band
   re-derivation, the rig-1 harness, README and outputs, the constants.yaml entries and the cogload triage pattern.
2. I committed the prior, the rules, the grid and the verdict strings **before any run**:
   `out/ledger/prior-belonging-triage-1107.json`. Values I had already seen are listed there: the rig-1
   numbers and the audit's per-seed spread.
3. I ran seeds 0-2 and checked identity before reading any grid value. Then I ran seeds 3-9 and applied the rules.

## Harness

`traces/belonging_rig1/triage/belonging_triage.py` uses the committed rig-1 machinery unchanged:
`belonging_rig1.compile_block` compiles world.py's own `weekly_belonging()` source with the tunnel's constants,
`belonging_rig1.Shim` supplies the stores and `belonging_rig1.Tunnel` runs the identity_source check. Each seed has one
**source** live run, exactly as rig 1 registered it: the block is frozen (RHO_APP = RHO_ID = RHO_TS = 0) and the
consumers are cut (IDC = BEL_SKIP = PROT_K = 0). That run carries 403 grid tunnels and 10 null tunnels. They share the
stream `default_rng([seed, 7311])`, the common random numbers rig 1 used.

Build-time constants (APP_SD, APP_MEAN, AFF_SD, AFF_MEAN) are applied per tunnel. The tunnel rescales the live world's
own draws into its own app_trait and afford, and never writes the live world.

The runs were made in a scratch copy of the model directory. Its world.py SHA-1 equals the repository's. One
source run with all tunnels took about 15 minutes on one core.

**Identity check: holds.** On seeds 0-3, the world.py-constants tunnel and the RHO_APP = 0 tunnel reproduce rig 1's
recorded `alone` and `null` values. The largest difference is 1.3e-17, well inside the 1e-12 rule. On seeds 4-9 they
match the audit's printed values to their rounding. identity_source reproduced the frozen live block on every seed, and
there were no outside writes. Per seed, world.py constants (alone):
.287 .290 .283 .257 .353 .298 .308 .260 .279 .275 (mean .289, SD .027). Null: .013 .033 .013 -.008 .047 .019 .049 .003
.018 -.012 (mean .017).

## Grid (ranges are this agent's; constants.yaml registers none: all 17 are judgement, unsourced)

The main grid crosses four constants, 384 points, with world.py's value at an interior level of each:

- BS_REC {.05, .10, .15, .20, .30, .45}
- BS_PEER {0, .15, .30, .60}
- BS_STEREO {0, .25, .50, 1.0}
- APP_SD {.6, .8, 1.2, 1.6}

Side lines hold the other constants at world.py's values:

- RHO_APP {.05, .10, .30, .60}
- BS_TEACH {0, .25, 1.0}
- RHO_TS {0, .10, .60}
- TS_AE {0, .25, 1.0}
- AFF_SD {.5, 1.5}
- AFF_MEAN {.5, 2.5}
- APP_MEAN {0, 2}

Two constants were not gridded:

- RHO_ID and ID_REC: identity feeds nothing B1_test reads in isolation.
- STEREO_SHARE: its draws cannot be rebuilt in a tunnel; BS_STEREO spans its effect.

### What moves B1_test (single-constant changes, 10-seed means; world.py [sealed])

| constant | values -> B1_test |
|---|---|
| BS_REC (standing -> appraisal) | .05 **.128**, .10 **.162**, .15 **.196**, .20 **.228**, .30 .289, .45 .372 |
| APP_SD (trait noise) | .6 .324, 1.2 .229, 1.6 .185 |
| BS_STEREO (low standing, stereotype-exposed) | 0 .247, .25 .269, 1.0 .325 |
| AFF_SD / AFF_MEAN (class affordance) | AFF_SD .5 .334, 1.5 .244; AFF_MEAN .5 .232, 2.5 .332 |
| APP_MEAN | 0 .329, 2 .210 |
| BS_PEER | 0 .287, .15 .290, .60 .281 (flat) |
| BS_TEACH | 0 .274, .25 .284, 1.0 .287 (flat) |
| RHO_APP | .05 .279, .10 .288, .30 .289, .60 .290 (flat: the state is at equilibrium within weeks) |
| RHO_TS / TS_AE | RHO_TS 0 .265; TS_AE 0 .265, .25 .277, 1.0 .310 |

The excess runs through the standing weight. B1_test moves almost linearly with BS_REC, about [sealed] per [sealed] in the
interior, so the knob is far from the "barely moves the row" form sign. The peer and teacher weights and the appraisal
rate hardly matter. A trait with more variance, or a class affordance that varies more, dilutes the link. Those are the
alternative levers, but no single-constant change of theirs is clean.

### Rule outcomes

- 403 settings (nulls excluded) were scored. 287 qualify (B1_test inside [[sealed], [sealed]], null outside, no fed statistic
  leaving its band). **24 are clean** (at least 1 between-seed SD inside both edges, no constant at a grid end).
- Every clean setting has BS_REC at .10-.20, except two with APP_SD 1.2 and BS_STEREO .25 at BS_REC .30.
- Single-constant clean qualifiers: **BS_REC .10** (.162, 3.2 SD) and **BS_REC .15** (.196, 2.0 SD). BS_REC .20 qualifies
  but is not clean (.228, 0.8 SD). BS_REC .05 is a grid end.
- Selected by the pre-stated order: fewest constants changed, then the smallest log change. That is **BS_REC = .15**
  (a factor of 2). Its per-seed values: .193 .200 .187 .166 .257 .205 .219 .170 .186 .172. One of 10 is above .25
  (seed 4, which reads .353 at world.py's constants).
- The nulls are outside the band at every build-time setting.

### The other statistics the block feeds (10-seed means, in the tunnel)

| statistic (band) | world.py | BS_REC .15 |
|---|---|---|
| B1_map - B1_test (> 0, score.ORDERINGS) | **[sealed]** (outside) | [sealed] (inside, at its edge) |
| B2r_teacher (> 0) | .462 | .451 |
| B2r_peer (> 0) | .202 | .191 |
| B2r_teacher - B2r_peer (> 0) | .260 | .260 |
| B2_teacher (> 0) | .462 | .451 |
| B2_peer (> 0) | **-.164** (outside) | -.092 (outside) |
| B2_teacher - B2_peer (> 0) | .626 | .543 |
| A1_partial (report only) | .714 | n/a (kept on the base tunnel only) |

At no grid point does a statistic that is inside at world.py's constants leave its band. Two statistics are already
outside at world.py's constants in isolation, so by the rule they report and do not disqualify.

- **B2_peer is negative.** Help received correlates negatively with belonging, because the learners who receive help are
  the low-standing ones. It is a separate finding for whoever owns B2.
- **The B1 ordering (B1_map > B1_test) fails.** The selected setting brings it back just inside. A setting that lowers the
  test link without touching the goal link is the direction the ordering wants.

## What this does not decide

- **Screen only.** Adopting BS_REC .15 needs the next gate: the full model on spent seeds (rig 3), with an
  independent reviewer under PROCESS 19b (3), and a constants.yaml fit record in the same commit as any change.
- **Integrated B1_test is not settled by this.** At world.py's constants the whole model reads [sealed] against the block's
  .289. About .07 comes from belonging's consumers outside the block (skipping, protest, identity-congruent effort, the
  goal pull, teacher support -> value). Halving BS_REC also weakens what those consumers carry, so the integrated value
  should fall by at least the block's .09. Whether it lands inside [.05, .25] is not known. If it sits near .26-.27, the
  consumer feedback is the next suspect, and that is a form question for the consumers, not for this block.
- **The rival "belonging is standing in class" gains ground.** BS_REC and BS_STEREO carry nearly all of B1_test in
  isolation, so a smaller BS_REC leaves the block's B1 mostly standing-driven at a lower weight. A setting does not
  separate the rival from the mechanism.
- **The edge is narrower than it looks.** The band's top (.25) is set by the most favourable reliability factor (1.258).
  At the central factor (1.09) the band is [.06, .21], and BS_REC .15 (.196) would be only 0.5 SD inside its top.
  BS_REC .10 (.162) is the more robust choice under that reading. Both are clean under the registered band.

## Level 6

Not run. The pre-stated rule calls for level 6 only if no clean setting exists. No form sign holds: there is a broad
interior region, the knob moves the row strongly, and no fed statistic breaks. For the record, what the form makes too
strong is the weekly appraisal's pull toward current class standing (BS_REC · z, half-life about 4 weeks), which makes
belonging a near-concurrent readout of standing. If rig 3 shows that the parameter fix cannot hold the integrated row,
the first candidate form to test at rig 1 is an adversity-only standing term (standing lowers the appraisal mainly
through belonging uncertainty after setbacks, Walton & Cohen 2007). It is not proposed now, because the rule did not
reach it.

## Priors against outcomes (prior committed in an earlier commit)

| prior | p | outcome |
|---|---|---|
| identity check holds | .90 | yes |
| a setting qualifies cleanly | .72 | **yes** (24 clean) |
| qualifies only at an edge or grid end | .10 | no |
| form miss | .13 | no |
| undecided | .05 | no |
| BS_REC alone at an interior level (.10-.20) qualifies cleanly | .70 | yes (.10 and .15; .20 qualifies, not clean) |
| APP_SD alone at 1.2 qualifies (any margin) | .45 | yes (.229, 0.9 SD) |
| a fed threshold already outside at world.py's constants | .35 | yes (B1 ordering, B2_peer) |
| a fed threshold leaves its band at the selected setting | .15 | no |

Surprise on the verdict: -log2(.72) = 0.47 bits. Predicted BS_REC .15 at about .16-.18; read .196 (higher: the help-given
and teacher-support loop carry less than I expected, and standing more).

## Cost

13 source runs at N = 1,500: 3 for identity, then 7 for the grid on seeds 3-9, with all tunnels riding each run (the
seed 0-2 runs carried the grid too). About 2.5 core-hours locally at nice 19, $0. About 90 minutes of agent time.

## Proposed decision line (for the main session; not written to the decision log)

*"belonging-identity rig-1 miss, triage levels 5-6 (out/audit/belonging-triage-2026-11-07.md; prior and rules committed
first): PARAMETER FIX (screen only): BS_REC [sealed] -> [sealed]. Block alone B1_test [sealed] (SD [sealed], spent seeds 0-9)
against the blind band [.05, .25], 2.0 SD inside, null .017, no fed statistic leaving its band; 24 of 403 grid settings
clean, all but two with BS_REC .10-.20; BS_PEER, BS_TEACH and RHO_APP barely move B1. Not adopted: it goes to rig 3
(full model, spent seeds) with an independent check (PROCESS 19b), where the integrated B1_test ([sealed] at world.py's
constants, about .07 above the block) decides. Report only: in isolation B2_peer (-.164) and the B1 ordering
(B1_map - B1_test, [sealed]) are already outside at world.py's constants."*

Bears on: belonging-identity-rig1.
