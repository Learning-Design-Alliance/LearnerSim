# Stages panel: theoretical lens

*2026-11-10. One of seven independent reviews. Written by Claude (claude-opus-5-5, the orchestrating session), in a
pass of its own, before any other lens file was read. Read: out/phase-selfcheck/RESULT.json and the README section
"Phase self-check"; phase_selfcheck.py's docstring; out/audit/cusp-literature-2026-11-10.md; data/ATLAS.md C29;
reviews/2026-11-10-p10-source-search.yaml. Not opened: out/ledger/model-map.json, out/discrimination.json,
[PREREGISTRATION.md](../../../PREREGISTRATION.md), traces/. Lens: every explanation still standing, including ones not yet falsifiable,
each with the experiment or data that would falsify it.*

## Reading

"Real learners change in stages and the simulator is smooth" is not one hypothesis. Eight explanations are standing,
and they make different predictions about where a step should appear: at which grain, aligned on what, and with or
without a populated middle. Most of them are already represented somewhere in the model (lesson split, threshold
readout, chunk route, error-run quitting). So the first theoretical question is which of them the model *lacks*, not
whether stages exist.

## The explanations standing

| # | Explanation | In the model now? | What it predicts | What would falsify it |
|---|---|---|---|---|
| T1 | **Grain.** Learners are smooth at component or KC grain; steps live at item or strategy grain | Partly: the chunk route (held out, P10) | Steps per learner x item, smooth per learner x KC; KC curves smooth whatever the items do | Item-level series (same question repeated) that are as smooth as KC series, under a floor that can see a step |
| T2 | **Rule-like components.** Some school-maths components are rule-governed (proportional reasoning, decimal comparison) and step at component grain | No | Component-grain steps concentrated on rule-like KCs; a hysteresis effect under cue order | A within-session hysteresis design (Jansen & van der Maas 2001) on decimal comparison showing no order effect; or no step excess on rule-like KCs against others in XES3G5M |
| T3 | **Readout.** A smooth latent read through a steep threshold (class R) | Yes (known state, KN_K 12) | Step-like correctness; graded latent under it, so savings for "unknown" items and graded RT or confidence | Not falsifiable from correctness alone. Falsified by savings or graded RT and confidence: none of these when correctness is low and steady before the step |
| T4 | **Artefact.** Alignment on a point chosen from the series; adaptive truncation; labels from the future (P(J)) | n/a | "Steps" that vanish when the alignment point is shuffled within series, or when length is conditioned on | The step share surviving alignment shuffling and length conditioning |
| T5 | **Input steps.** Steps are instruction or feedback events (lesson, one feedback trial: Opfer & Siegler 2007; procedural instruction: Alibali 1999) | Yes (lesson split, A1.1; 0-3 of 12 components bimodal) | Change points concentrated at instruction events, at the same calendar point for a class | Change points uniformly spread relative to instruction or first-exposure events |
| T6 | **Heterogeneity.** A minority of learners step, the rest grow smoothly (Ganger & Brent 2004: 5 of 38; van der Maas & Molenaar 1996: 24 of 101) | No (the self-check excludes a share of 20% or more, not less) | A step share between the floor and 20%; "stepper" status that may or may not be stable across KCs | Stepper status uncorrelated across a learner's KCs (then it is a property of learner x KC, not a learner trait); a share indistinguishable from the floor |
| T7 | **Downward tipping.** Disengagement steps down (quitting, boredom as a sticky state) | Partly (Q_RUN error-run quitting) | Sudden drops in attempts or accuracy, often after error runs, with hysteresis in effort | Drops that follow error runs in proportion to the smooth model's quitting rule, with no extra persistence |
| T8 | **Cusp in a latent conceptual state** with a control variable (a cue, or anxiety as a splitting factor) | No | Hysteresis and divergence under a manipulated control; inaccessible middle | Not falsifiable on any held corpus: needs a manipulated control variable. Lab design only |

Two of these are not yet falsifiable with data the programme can reach: T3 without graded measures, and T8 without
manipulation. That should be said plainly in any verdict.

## (a)

Mapped to the eight explanations:
- **Conception and misconception (1):** T8 and T2 are the stage stories. On-age evidence goes against T8 (populated
  intermediate profiles). T2 is open for a few rule-like maths concepts. Plausible only narrowly.
- **Growth and forgetting (2):** T1, T3 and T6 at item grain. Plausible for acquisition, not for forgetting (savings
  imply a graded trace).
- **Motivation (3):** T7. The theory is coherent (anxiety as a cusp splitting factor, boredom as an absorbing state).
  The evidence is weak. Plausible, unsupported at this age.
- **Chunking (4):** T1 at strategy grain. Most plausible, and already the chunk route's job.
- **Proficiency (5):** T2 and T6. Plausible on rule-governed tasks, not for proficiency as schools measure it.

## (b)

The test is informative about **T4 and T6 at KC grain**, partly about T5, and not about T3 or T8. Its key weakness
in theory is that **T3 (class R) and a latent step predict the same correctness series.** The self-check had the
same problem and named it READOUT-ONLY STEPS; it could only be resolved by switching the readout off (known0), which
a corpus does not allow. So a STEP finding on XES3G5M would mean "a step in correctness at KC grain". It would not
mean "a latent step". The registration must use those words.

What would make it mislead:
1. Reading STEP as latent stage dynamics (T3 not excluded).
2. Reading GRADUAL as "no stages" (T1: KC pooling hides item steps).
3. Reading a step share without the T5 control, when steps sit on instruction or first exposure.
4. Reading a share without T4 controls.

**GO-WITH-CHANGES.**
1. Pre-register the verdict vocabulary: STEP-IN-CORRECTNESS, GRADUAL, UNANSWERABLE (positivity), with "latent" never
   used.
2. Add a T5 control: the position of each change point relative to the learner's first exposure to the KC and to
   new question types.
3. Add a T6 test: is the step classification correlated across a learner's KCs (a learner trait) beyond what the
   floor's chance agreement gives?
4. Add T4 controls as proposed: shuffle the alignment point within series; condition on length.
5. State in advance what each result does to the programme. STEP above the floor means build the rival (c) and
   look for graded measures to separate T3. GRADUAL means no rival at KC grain, and no change at item grain.

## (c)

Build the rival **as a hypothesis with a registered prediction, not as a mechanism hunt**. The minimal form that
covers T1, T2 and T6 is one switch: each learner x unit (item or rule-like KC) holds a hidden binary state, with a
hazard of switching that rises with practice. While the state is 0, correctness sits near guess with no trend. At
the switch it jumps. A slip rate stays after the switch. A share pi of units carry it, and the rest follow the
current smooth law. This is a mixture of BKT (two-state Markov) and the current model. It is the least new structure
that makes a different prediction.

Discriminating it from the smooth model:
- On held targets: P10_spurt and P10_var_ratio are the only ones that bear on stagewise change. Their empirical
  sources are off-task (conservation, analogies), their bands are NOT-DERIVABLE, and the harness aligns on latent
  chunk formation. They are weak discriminators until a band exists. **No existing target discriminates the rival
  well.** That is the main theoretical reason not to wire it into world.py yet.
- On designs: the pooled step share at KC grain (XES3G5M); the cross-KC correlation of step status (T6); and, for T3,
  any corpus with RT or confidence before the step (`quop-l2`; Math Garden on request).

## Findings to check

1. T3 (class R) and a latent step predict the same correctness series at corpus density. Check: the self-check's
   own pipeline class R against stepR (both read separably only on the latent state).
2. No held or held-out target discriminates a stage rival with a derivable band. Check: the P10 source search
   (both bands NOT-DERIVABLE).
3. The self-check excludes a stagewise share of 20% or more at component grain, not a smaller minority (T6). Check:
   RESULT.json jump_lat power at pi .2 = 1.00 and inaccessibility 0.00; no class below .2 was run.
4. Steps aligned on instruction events are already modelled (lesson split). Check: lsplit fired on 0-3 of 12
   components per seed.

## Where I may be wrong

- I treat T8 as unfalsifiable on corpora. A corpus with a natural ramp of a cue (difficulty rising and then falling
  within a session) could approximate a hysteresis design. Adaptive systems produce exactly such ramps, but they are
  driven by performance, which confounds them.
- The rival's "hazard rising with practice" is one choice. A hazard driven by feedback events (T5) is another, and
  the two predict different alignment.
