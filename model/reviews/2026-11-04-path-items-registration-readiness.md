# First-flight path items: registration readiness (4 Nov 2026)

Orchestrator's record (claude/unspecified, a sub-session of the main session), for the five items on flight 1's
shortest path (`python3 flight_readiness.py`): estimand-audit, LF_rt, LC_rho, IL1_d1, value-harness. A staged fix is
applied only at a registration (PLAYBOOK §3), so the goal is to make each one registration-ready. The check of every
fix, off and on, on spent seeds is `staged_check.py` (output `out/staged-check/STAGED-CHECK.md`). Calibration
decisions under PROCESS 19b are logged as -(decided_by agent). No corpus was read and nothing under
a private research file of the programme or `a separate study` was opened. Limits of this record: this session could not
launch sub-agents, so no repo-memory agent, data expert or blind target reviewer was consulted; the repo-memory
question was answered by reading the ledgers (decisions -, items.ndjson, the STAGED_* dicts) and K49/K3/I3,
and no data question arose. The cross-model adversary read this note (`reviews/2026-11-04-adversary-path-items-registration-readiness.md`).

## Shared checks (staged_check.py)

1. **Keys resolve.** Every key the five items stage exists in `targets.current()` or `V8F_CALIB`.
2. **The current code reproduces the spent seeds.** base-s2 seed 0 re-run on today's code (`stagecheck-off`): all 363
   stored keys identical; c2-gh2-gb-6.25 (the vpre base) seeds 0-1 re-run with the value-harness keys added
   (`stagecheck-vpre`): every stored key identical (section 2 of the check).
3. **On and off on spent seeds** (base-s2 and the vpre base, seeds 0-4): only the named keys change band or in-doubt
   status, and verdicts move only in the patterns those keys belong to. A replica of each touched pass rule is checked
   against every stored verdict first.

## 1. estimand-audit (STAGED_ESTIMAND_1): amended, ready

- **P8_pre_gain null check, run** (`traces/p8_pre_gain_null.md`, rule written first; closed form, no simulation). A
  pre-test-noise-only world reads r(pre, gain) **-.269** at the model pre-test's reliability .855 (-.22 to -.32 over
  [sealed]-[sealed]), inside the printed CI [[sealed], [sealed]]: **the null passes, so P8_pre_gain cannot be an acceptance test**
. It moves to source-description (tuned use only). P8 stays judged on P8_pre_post.
- **AT3_quit, AT5_d: their harness changes are not built.** At the next registration they go report-only
  unless the harness (mindset through a readout, year-2 window, non-practisers dropped; dose +0.33 SD observed,
  converted by reliability) is built and screened first. Their staged bands stay recorded for that day.
- **V8E_ach_to_value**: the staged (0.059, 0.158) is superseded by fit target (0.035, 0.094) (random-effects
  mean CI, TIMSS 2023 Longitudinal; one-system PI includes zero, so never acceptance). The staged dict now says so.
- Unchanged: Z3_increase and V8E_r_value_pre source-description; G4_map, P3_d10, KPa_intuitive, LA_r report-only.
- On spent seeds: Z3 flips to pass on 3/5 (base-s2) and 5/5 (vpre) under the source-description band. **That flip
  counts for nothing**: a source-description row is reported, not counted, and the registry must carry Z3_increase
  as diagnostic or tuned at that registration. Code gap for the registration to close: `score.passes` hard-codes
  `LA_r >= [sealed]`, so LA_r's report-only status does not reach LA's stored verdict; the registration must read LA by
  LA_diff alone.

## [sealed] LF_rt (held-out, mapping provisional): mapping settled, conditional

The source K3-i names is a framework (KLI, direction only). The estimand is settled from the empirical sources K3-i
cites (I3 §8.2-8.3, read at abstract level): Logan 1988 (power-function speed-up) and Rickard 1997 (retrieval
transition by about 60 exposures; the power law holds within each strategy). Unit: direction of latency change with
further practice; instrument: speeded item practice (alphabet arithmetic); timing: across exposures, no delay; contrast:
later vs earlier exposures within learner; controls none; estimator: power-function fit; observed. Two fields the
sources do not establish stay `unspecified: <reason>` with a PROCESS 24 assumption and its sensitivity:
population and age (the direction is assumed to hold at 8-11; if not, a correct model would fail, never a wrong one
pass) and reliability (noise that does not trend with practice cannot change a sign). With the staged sign band
(LF_rt < 0) the row is a full test **conditional on those two assumptions**; `target_registry.py --summary`
lists it so. Labelled a **conditional sign check** (adversary): it cannot tell a power law from a strategy
transition or a small imposed decline. LF passes 5/5 on both bases, on and off.

## [sealed] LC_rho (harness-level miss): fixed by the staged harness, ready

The miss is the default harness: `item_level = 0 where item_mc`, so LC_rho ([sealed]) measures format, not level. The fix
is staged and approved (HARNESS_1104 = 1; LC on LC_rho_cr_mid, midranks within constructed response) with the
sign band of (rho > 0, Ilhan et al. 2020 at Grade 4). On spent seeds LC_rho_cr_mid reads .04-.14 (vpre base,
5/5 pass on and off: that base already runs HARNESS_1104) and .087 on base-s2 seed 0 (pass; the other base-s2 runs
predate the midrank key). Down the ladder: target (sign band from a blind off-age review), harness (fixed),
arithmetic (midrank shrinkage of the jittered key, .79 at two levels, removed by the midrank key; lc-z1 review), code
(old keys byte-identical with the switch on, out/HARNESS-1104-RESULT.txt). The miss clears when the registration adopts
the base with HARNESS_1104 = 1.

## [sealed] IL1_d1 (harness-level miss, mapping provisional): explained at the target level, staged

IL1_d1 itself is in band on every seed of both bases ([sealed]-[sealed]). **IL1 fails on its pass rule's ordering clause
`IL1_d30 > IL1_d1`**: the model's 30-day d is [sealed]-[sealed] below its 1-day d on every seed. Ladder: level 1 (target) holds
it. Rohrer et al. 2015 (read FULL, K49): schedule x delay F(1, 124) = 2.84, p = .09, so the source does not establish
growth with delay, and the growth it shows mixes interleaving with spacing (the authors' own caveat; K49 DI6 already
ruled "the growth with delay is report-only" on 2 Nov). The harness runs one session with no spacing contrast, so it
could not show spacing-driven growth whatever the interleaving mechanism did. **Ruling: the clause goes
report-only at the next registration**; IL1 is judged on blocked > interleaved in practice and IL1_d1 > 0 (sign only,
). Disclosure: chosen knowing the base fails only that clause; the correction comes from the source's printed
interaction test and K49's earlier ruling, not from a candidate. On spent seeds IL1 moves 0/5 -> 5/5 on both bases.
Mapping: the one open field, the test's reliability, is not printed (abstract; K49 records none); assumption .6-.9 with
sensitivity bounded by the row's Monte Carlo SD. IL1_d1 is now a complete mapping conditional on that assumption: a
**conditional sign check**. The 0/5 -> 5/5 move on spent seeds is **not evidence** for the model (adversary): the
clause was removed after it was seen to be the only failing one, so IL1 counts only on unspent seeds from the next
registration, and the delayed-interleaving claim stays untested by this harness (it needs a schedule that separates
spacing from interleaving at both delays).

## 5. value-harness: built, ready

scoring the single value readout at its expected value, is now built as keys, not a draw:
`V8E_r_value_pre_exp` = sqrt(.80) x r(latent value, pre), and `V8E_r_value_pre_gc4` = sqrt(.78) x sqrt(.81/.855) x
r(latent value, pre), a **modelled projection** (classical test theory: independent errors, reliability the only
channel) to Garon-Carrier 2016 Grade 4's instruments (value alpha .78 quoted from Guay 2010,
not this sample; test .81), the source restated the band to. No random draw is added, so every other key and
stream is unchanged (verified on the vpre base seeds 0-1). for Lepper and TIMSS is moot: dropped them
from the band. Staged (STAGED_PATH_1): at the next registration V8E_r_value_pre is read from `_gc4` against
(0.168, 0.271), a source-description band. Conditional on the value alpha being Guay's. V8E_value_to_ach is
already computed (report-only).

On the vpre base's re-run seeds 0-1 (`STAGED-CHECK.md` §4): V8E_r_value_pre_gc4 reads .306 and .281 against
(.168, .271), so the value row still misses at the source's instruments (as foresaw), and V8E_ach_to_value
(.110, .104) leaves its fit band once (.035, .094) applies. Both are tuned rows: they move the value line's fit
targets, not a held-out verdict, and are disclosed here before any fit uses them.

## What remains

- AT3 and AT5 harness changes (estimand-audit): build them, or they register as report-only.
- All five clear only when a registration applies them; the flight-1 blockers listed under criterion (b) (rig 1 for
  every in-cone mechanism) and the PARKED state-estimator item (flight.yaml revision 3) stand regardless.
- A blind target review of (IL1 clause) and (the assumption route) was not possible in this session; the
  adversary's objections are answered below.

## Answers to the cross-model adversary (`reviews/2026-11-04-adversary-path-items-registration-readiness.md`)

1. *P8 demotion justified; the null does not characterise every reason for a negative r(pre, gain).* Agreed; the null
   is used only to reject the band as an acceptance test, which needs one passing null.
[sealed] *"Conditional full tests" overstates LF_rt and IL1_d1.* Accepted: both are labelled conditional sign checks, here and
   in targets.yaml.
3. *Reliability does change the chance of passing a finite noisy estimate.* Accepted; the sensitivity statements now
   bound it by each row's Monte Carlo SD (LF_rt about ten SD below zero; IL1_d1 [sealed] SD or more above).
4. *IL1's 5/5 after removing the only failing clause is weak evidence; p = .09 does not show no interaction.*
   Accepted: the clause is report-only because the source does not establish it and the harness cannot test it, not
   because it is false; IL1 counts only on unspent seeds, and the post-removal pass is not reported as confirmation.
5. *The _gc4 value is a projection fixed by positive multipliers.* Accepted and labelled so; it stays a
   source-description (tuned) row, never an acceptance test, as already requires.
6. *LC_rho_cr_mid > 0 can pass because level and difficulty come from the same item design.* Already declared in
   targets.yaml (instrument (level): true generating level vs faculty labels); the sign band is a check that applied
   items are harder, not a validation of children's level-dependent performance. Recorded, no change.
7. *Freeze an independently reviewed specification before the next unspent evaluation.* That is the registration's
   job: -are logged prospective, and a blind target review of is listed as remaining.
