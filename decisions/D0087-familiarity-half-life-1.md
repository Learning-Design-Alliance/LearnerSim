# D0087 Familiarity fades at the same speed as recall (FAM_HALF_X 3 to 1)

Recorded 23 Dec 2026. The maintainer's decision: asked whether familiarity should fade at the same speed as recall in the
development version, the maintainer said yes. Carried out by an agent. A minor change under VERSIONING.md: it goes to `dev` and
ships in a release after 1.2.0. `main` and 1.2.0 keep 3 and are not touched.

**It replaces** the maintainer's two earlier decisions to keep 3: on the simulator's own defaults and on the release base of
the time (21 Nov 2026, `model/out/release/disclosures-draft.md` section 14), and after the re-read on the base of 24 Nov
(D0026, "Row 262").

**What changes.** `FAM_HALF_X` in `model/world.py` moves from 3 to 1. Familiarity is what lets a learner recognise a right
answer among options. While a component is unused, familiarity falls toward half its highest value on the same curve as
recall strength, with a half-life of `FAM_HALF_X` times the component's. At 3 it faded three times more slowly than recall;
at 1 it fades at the same speed. No formula changes, and 3 stays reachable with `OVERRIDE=FAM_HALF_X=3`. The constant is not in
the release base's switch set (`model/release_base.py`), as with `V8E_PHI_U` (D0076), so the base digest,
155fbc8a8add00ba, does not move although the model does.

**Why.**

- **The 3 had no source.** It was a judgement.
- **The source cited for it supports 1 at the delays it can speak to.** Yonelinas (2002, *Journal of Memory and Language*
  46(3), 441-517, https://doi.org/10.1006/jmla.2002.2864, pp. 462-464) reports comparable forgetting of familiarity and
  recollection for delays up to about a week.
- **Over months the source is contested.** Remember/know data lean toward slower fading of familiarity, which may be a floor
  effect; one study over five weeks points the other way. The source prints no rates, so 1 is a reading of "comparable".
- **The simulator's scored results do not tell the two apart.** They are no evidence for 1, and the decision does not claim any.

**The rival.** 3 is kept as a labelled rival (`model/constants.yaml`, `rival_values`). What would tell them apart is a
measure of recognition against recall on the same material after weeks or months without use. No stored target reads that.

**What was read before adopting it** (`model/diag/fam_half_1.py`, its rule committed before it ran; paired spent seeds;
`model/out/fam-half-1/`). The rule could stop the change, not argue for it.

- **No target leaves its band** (1,500 learners, seeds 0-7, 61 banded targets). `P13_summer_loss`, a near miss in the fast world at
  one seed (.352 against an upper edge of .35), is .316 at 3 and .317 at 1 at full size: in band.
- **Fourteen targets move by more than 2 standard errors; about three would by chance.** Most are small. The largest in seed SDs
  is `LB_ratio_k`, 1.246 to 1.214, away from its band (1.69 or more), which it misses at both values. `KPc_ratio` (2.50 to 2.43),
  `KPc_l1` (.694 to .689), `KPb_strong` (.691 to .684) and `KPb_weak_e` (.572 to .567) fall slightly, in band at both. `G1R_pav`
  comes into its band by a hair (-.294 to -.289, edge -.29).
- **The known-answer battery: two passes were lost on the first seeds and not on more.** On seeds 0-5, B2 (spacing at equal
  dose) and B6's reversal (worked examples for advanced learners) read PASS at 3 and "no effect" at 1, and B8 went from FAIL to
  PASS. On ten further seeds, added after seeing that, every verdict is the same at 1 as at 3 (B2 and the reversal PASS, B8 FAIL).
  B2 and the reversal are small effects that a few seeds can miss at either value.
- **The evaluator's example designs, base world.** The advantage of worked examples over problem solving falls by about half
  (immediate check .029 to .015 on seeds 0-2). On seeds 3-8 it falls again (.024 to .013) but that change is within 2 standard
  errors (.011 each way). It may be real. The only comparison
  between arms that shows a change on both sets is belonging in the same design, by .0001 to .0003. The word-list design,
  which reads no familiarity, is unchanged.

**What is now out of date on `dev`.** `model/evaluator/out/`, `model/evaluator/HOLES.md`, `model/out/row404-reread/` and the
stored discrimination results in `model/out/discrimination-v2/` were made on earlier bases (before D0063 for the evaluator).
They were already out of date and are not refreshed here. `contributing/open-issues.*` is also behind the registries, for other
reasons as well.

**Tests.**

- `model/checks.py` `FamiliarityClosedForm`: the value is asserted, and forgetting is worked by hand at 1 (.5375 where it was
  .625) and still at 3. At 1 alone, code that ignored the constant would pass, so the check runs at both.
- `checks/test_spec_properties.py` `test_familiarity_decay_law` draws the constant at 1 and at 3 for the same reason.
- Ten tests compare today's code with code from before a switch, which has 3 as its default. They give that code today's value
  (`checks/earlier_defaults.py`, `take_d0087`), so each still compares only its own switch. No comparison or tolerance changes.
- The state-estimator smoke runs on the 1.0 base, so `FORMS_OFF` (`checks/fast_tier.py`) now sets 3 there, as it does for
  D0064's constants. Its reference is unchanged and still matches exactly: the estimator did not change.
- The Lean specification holds the constant as a symbol (`famX`), so its theorems cover 1 and 3 alike and nothing in it changes.

**What the change does to one planned test.** The registry's design S1 for `familiarity-recognition` (a state trace after
disuse) took its direction from familiarity fading more slowly than strength. At 1 it has no such direction. S1 was not a
counted test, and the registry says so now (`model/mechanisms.yaml`).
