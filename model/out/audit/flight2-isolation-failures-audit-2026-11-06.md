# Fresh-eyes audit, levels 1-4: the two flight-2 isolation failures in (6 Nov 2026)

Role: fresh auditor (PROCESS 28). I had no part in the flight-2 rig-1 work. Scope: the PLAYBOOK §1 ladder levels 1-4
only, for the two rig-1 FAILs that records. I did no parameter, form or theory triage. I did not edit model code,
`targets.yaml`, `mechanisms.yaml`, the items ledger or the decision log. I used spent seeds 0-9 only, in one process
(`nice 19`, pinned to one core), for about 20 core-seconds in all. Nothing under any of the programme's private research folders was read, and
`a separate study` was not touched.

**Prior, written before anything beyond text was read:** `out/ledger/prior-isolation-audit-1106.json`, committed
in an earlier commit. A heartbeat commit picked up the file I had written, unchanged, before I opened any harness. It records
P(the failure survives levels 1-4): cognitive-load **.45**, coupling **.35**, and P(at least one defect found) **.75**.

**Ladder numbering.** The brief numbers the levels (1) harness and plumbing, (2) estimand, (3) target, (4) detection
floor. PLAYBOOK §1 numbers them 1 target, 2 harness (estimand), 3 arithmetic, 4 code. Below I use the brief's numbers and
give PLAYBOOK's in brackets.

**Rule per level, written before reading the harnesses** (PROCESS 28):
1. *Plumbing.* The harness's arms, seeds, rows, terciles and readouts are the ones its README and target name, and the
   recorded number can be reproduced from the committed code.
2. *Estimand.* The computed statistic matches the target's definition field by field (contrast, subgroup, outcome,
   sign). Where the target's own row declares a mismatch, I test whether that mismatch could move the verdict.
3. *Target.* The band comes from a read source, at the model's age and temporal scope and with the reliability matched
. The row is registered and graded (PLAYBOOK 4.4). I check whether it is provisional or one-sided.
4. *Floor.* A planted effect the size of the target is found, with the right sign.

The evidence cites (`traces/`) comes down to `traces/cogload_rig1/` (README.md, cogload_rig1.py, floor.json,
floor-run1.json, floor-run2.json, rig1.json) and `traces/coupling_rig1/` (README.md, coupling_rig1.py, floor.json,
rig1.json). My scratch scripts are in a working copy and are not committed. Their numbers are quoted below.

---

## Cognitive-load (P4_expert above band): LEVELS 1-4 CLEAR: triage may move to level 5+

**1. Plumbing: clear.**
- I re-ran the committed `run_world` on seeds 0-9 with world.py's constants. P4_expert came out at **[sealed]** (SD [sealed]),
  the same as `rig1.json` and the README's +.059.
- The assistance arm is drawn from the schedule stream `[seed, 7301]` after the planted state. I rebuilt it
  independently and it matched exactly. Terciles are taken within seed on the pre-probe, over both arms. The probes
  are unassisted and non-learning.
- The probe format matches `patterns.p4_assistance`. That harness passes `fmt="cr"` (INSTRUMENT P4 = CR) where the rig
  passes None. With `COMPOSITE_CR = 1` a composite item is never multiple choice in either case, so the two are
  identical.
- Only spent seeds were used (`assert seed in SPENT`). The held-state assertion passed on every run.

**2. Estimand: clear.**
- Sign: the statistic is assisted minus unassisted, and Tetzlaff et al. (2025) code high minus low assistance (d =
  -.428 for high prior knowledge). The band is negative on both sides, so the signs agree.
- Contrast, subgroup (top third of the pre-probe) and outcome (post-test d, pooled SD) match `targets.yaml`
  `harness.statistic` word for word.
- The row declares one mismatch that could have mattered: high prior knowledge is a top-third split on a composite
  pre-probe with mean accuracy .26. I tested whether it moves the verdict, on the same runs:

| Expert group (seeds 0-9) | P4_expert d (SD) |
|---|---|
| top third of the observed pre-probe (the harness) | +.059 (.081) |
| top third of the planted latent knowledge frac0 | -.034 (.089) |
| top tenth of frac0 | -.106 (.080) |
| world S1-like, loc +1.5 (top third's frac0 .87), observed top third | -.030 (.095) |

- The pre-probe is reliable: Spearman-Brown split-half reliability is **.84**, and it correlates .80 with frac0. The
  observed top third have mean frac0 .72 and pre-probe accuracy .59, so they are not novices mislabelled as experts.
- Perfect classification moves the expert key by about -.09. That is still above the band's top edge of -.10. Only the
  top tenth reaches the edge, and the top tenth is not the target's estimand.
- Reliability attenuation cannot reverse a sign. The mismatch is real but does not explain the failure.

**3. Target: clear, with one caveat on the record.**
- The band [-.8, -.1] holds the source's pooled d of -.428 and its CI [-.647, -.209] (grader B, FULL read, Table 1). Both
  blind graders grade both clauses soft.
- At the model's ages the primary stratum is only 2 studies, but it has the same sign: experts -.26, inside the band.
  The novice key's on-age stratum has the opposite sign. That bears on P4_novice, which passed at EDGE, not on this
  failure.
- The source's timing is "any outcome after instruction", which does not conflict with an immediate post-probe. The
  source gives no outcome reliability. That cannot affect a sign.
- The band is two-sided, not one-sided.
- Caveat: the row is `provisional: true`. It is held open only by the source-silent reliability and timing fields, not
  by any doubt about the band, so it does not make the failure soft.

**4. Detection floor: clear.**
- Floor run 3 passed after two disclosed amendments. Both were committed before their runs:
  - amendment 1 fixed the planted sign;
  - amendment 2 added the k = .3 grid point.
- The planted expert shifts are found with the right sign. The smallest separated shift on the expert key is .082,
  against a limit of .15. The target's own size (-.428, about .35 from the null's -.079) lies well inside what the
  instrument resolves.
- Every reading on the reading seeds sits about one SE (.02-.03) above its pooled truth, P_0 included. Applied to N0,
  that offset would give about +.03, still about 5 SE above the band's top edge (10-seed SE .026).

**What triage inherits (not acted on here).**
- With its inputs held, the mechanism produces no expertise reversal. The redundancy cost (gain halved on automated
  components) is too weak to outweigh the overload relief even for learners with frac0 around .87.
- One observation for level 6: unassisted post-probe accuracy is the same for the top third and the top tenth (.68 and
  .68). The composite response may be saturating, which would compress any expert contrast. That is a form question,
  not a level 1-4 defect.

---

## Coupling (K55-a far below band): DEFECT AT LEVEL 2: the harness reads latent frac_A, while the source measured tasks that use B as a part; and at level 3 the K55 targets are unregistered, ungraded and carry a mismatched band denominator

**1. Plumbing: clear.**
- I re-ran the committed `run_world` on seeds 0-2. K55-a came out at -.0094 (frac) and +.00018 (theta), matching
  `rig1.json`.
- The three arms (control, teach B, teach A) start from the same warmed state and receive the same dose. A = maths q5,
  B = maths q4 and A2 = verbal q5, as the README states.
- The closed-form cases pass, and so do the four statements run from world.py's own text.

**2. Estimand: defect (PLAYBOOK level 2, harness).**
- K55-a's numerator in the source is the effect of number-combination tutoring on a *procedural-calculation test*
  (Fuchs et al. 2009, Table 5, +.27). That test exercises number combinations as a part. The literature note says so
  itself: "an untaught neighbour that uses B as a part".
- Fuchs et al. (2024) is the same kind of case. Its transfer arms taught a shared element (text structure) plus explicit
  transfer instruction, and the outcome tasks used that element.
- The harness reads **frac of component A alone**, a latent quantity that no source outcome corresponds to. The README
  declares the mismatch as "a monotone map". That is not true here: a test of a task that uses B depends on frac_B as
  well as frac_A.
- On the harness's own arrays (seeds 0-2), I read the outcome as world.py's composite level over (A, B), 0.5 min + 0.5
  mean (world.py 1598, 2632). K55-a then reads **1.00**, against -.009 for frac_A. This readout is an illustration, not
  a proposed estimand.
- The statistic therefore swings from "far below band" to "above band" on the readout choice alone, with coupling
  unchanged.
- So K55-a as written does not isolate coupling. The source's effect can arise in the item and response layer (a task
  that contains B gets easier when B is taught) with no latent transfer at all.

**3. Target: defect (PLAYBOOK level 1).**
- K55-a and K55-b are **not in `targets.yaml`** (0 matches) and have no clause grades (PLAYBOOK 4.4). The rig author
  disclosed reading model K55-a values before writing the rules, so cannot grade them blind.
- Neither key is among coupling's mapped held-out targets in `mechanisms.yaml`. The construct-coverage facet "near
  transfer (K55-a)" lists `observed_by: []`.
- The band's derivation also does not match the harness's denominator:
  - Fuchs 2009's .53 is word-problem tutoring that gave *brief* direct teaching of procedural calculation (one lesson,
    about 2 minutes a session).
  - The harness's denominator teaches A at the full dose, where frac_A rises by .83 and the note says it "saturates".
  - Fuchs 2009's numerator CI, [-.15, .68], includes 0.
- The band rests on two primary studies (Hebert et al. 2016 is secondary).
- The temporal scope matches (a 16-week course, immediate post-test), and the band is two-sided.

**4. Detection floor: clear.**
- Planted direct transfer is found with the right sign and rises strictly with tau: .000, .470, .777, .942 and 1.000 at
  tau 0, .1, .25, .5 and 1. Tau .1 is separated from 0 at z 579.
- The distant-topic plant reads .831 against its truth of .831. A K55-a of the band's size would have been seen.

**What stands and what does not.**
- *Stands:* with every input held, coupling as written moves an untaught component's latent level by almost nothing in
  80 school days. The theta ratio is .0002, and a component that starts at zero gets exactly nothing. That is a correct,
  reproduced fact about the form. It is the same reading `mechanisms.yaml` already records ("K55-a: level form, no
  counted target").
- *Does not stand:* that this is a FAIL of coupling against a target. The comparison scored has neither a registered,
  graded target nor an estimand that isolates coupling.
- *What comes first:* before level 5+ triage, K55-a needs two things:
  - a K55 row in `targets.yaml`, blind-graded, with the band re-derived for a dose-matched denominator;
  - a declared mapping of the source's outcome to model items, saying which components the procedural-calculation
    test exercises.
- My expectation, not a finding: once the readout excludes the B-as-a-part route, latent transfer will still be near
  zero, so a corrected test probably still fails. If the mapping keeps that route, the near-transfer facet may belong
  to the item layer rather than to coupling.

---

## Priors against outcomes

| Prior | Value | Outcome |
|---|---|---|
| cognitive-load failure survives levels 1-4 | .45 | **yes** (surprise 1.15 bits) |
| coupling failure survives levels 1-4 | .35 | **no** (P(no) = .65, surprise .62 bits) |
| at least one defect found | .75 | yes |

## Proposed decision line (for the main session; not written to the decision log)

*"Fresh-eyes level 1-4 audit of two isolation failures (out/audit/flight2-isolation-failures-audit-2026-11-06.md,
spent seeds 0-9, about 20 core-seconds):*
- *cognitive-load: P4_expert [sealed] above [[sealed], [sealed]] survives levels 1-[sealed] The value reproduces exactly and the sign
  agrees with the source. Expert misclassification is tested: latent top third -.034, pre-probe reliability .84. The
  target holds at the model's ages (primary stratum -.26), and the floor resolves .082. The miss may be triaged at level
  5+ (items.py move with `audit:` this file).*
- *coupling: K55-a -.009 does not count as a failure. There is a level-2 defect: the harness reads latent frac_A, while
  the source measured tasks that use B as a part (a composite (A, B) readout gives 1.00 on the same runs). There is also
  a level-1 defect: K55-a/b are not in targets.yaml, are ungraded, and the band's denominator is brief direct teaching
  against full-dose teaching in the harness.*
- *coupling's 'tested alone' rung stays none. Its result is recorded as a form fact (no latent transfer into an untaught
  component), not as a target failure. K55-a goes to target registration, blind grading and an outcome-to-item mapping
  before any form triage.*
- *flight 2's coupling question to David is unchanged in kind (fly flagged), but the stated reason becomes 'no
  registered test', not 'failed its test'."*

Bears on: items cognitive-load-rig1, coupling-rig1.
