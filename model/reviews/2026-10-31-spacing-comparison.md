# Review: spacing-rule follow-up registration (draft)

Reviewed: `registration-spacing.md`. Sources read: `world.py` (`space`, SP_G/SP_T/HALF_MAX, SP_G2/SP_FAIL, SPACE_RULE, RG0/RG_K, OVERRIDE), `patterns.py` (`score`, `BUILT_IN`, the `checks` dicts in `main`, `sp1_spacing`), `consolidate.py` (`checks_of`, seeds), K11. Not read: `out/`, README, PREREGISTRATION, board, git log.

## Blocking

**B1. The count double-counts.** `consolidate.checks_of` flattens every `vX_checks` dict as `vX:ID`, giving 91 keys. Only 70 IDs are distinct (68 if the plumbing checks P6 and P9 are dropped). 21 keys are copies:
- IL1 ×4 (v6a, v7f, v7h, v7i); SP1 ×3; P13 ×3 (v7f, v7h, v7i);
- KP-a ×3; RF1 ×3; KP-b ×2; C4 ×2; C4m ×2; SL1 ×2; AT2, AT3, AT4 ×2 each; NW-a ×2; LD ×2; LE ×2.

v7i and v7j add no new pattern at all. The three spacing patterns alone carry 10 votes, so one flip on IL1 moves the count by 4.
*Fix:* count each pattern ID once. Also say how superseded variants are counted: B2 against B2r (v7g says B2r replaces B2), and C4, C4t, C4m (three measures scored against the same C4 bands). Either count one per family or list them as separate patterns, but decide before the run.

**B2. The decision is mostly noise at 5 seeds.** Under "held = ≥ 4/5":
- a pattern with a true pass rate of 0.7 under both rules is held with probability 0.53;
- the chance that the two rules disagree on it is 0.50 (0.47 at 0.75, 0.39 at 0.8, 0.45 at 0.6).

Every fragile pattern is close to a coin flip. With ~15 fragile patterns, about 6–7 will disagree by chance, so the net difference has an SD of about 2.5. "More held" with no margin will pick a winner on a difference of 1. Pairing on seed does not help: the trajectories diverge after the first spacing event, so the seeds are not common random numbers. The patterns are also correlated (C4 family, KP family), which makes this worse.
*Fix:* replace the threshold count with a threshold-free paired statistic, for example the sum over deduplicated patterns of (passes_v7f − passes_v7h), out of 5 each. Pre-register a zone of no difference: either |Δ| below a stated margin, or a sign test over the discordant patterns that does not reach a stated level. Inside that zone, report "not distinguished" and apply the tie rule (M2). If runs are cheap, use 10 seeds per rule. The probabilities above show how much 5 seeds cost.

**B3. The criterion was chosen with half the data known.** All of v7h's 5 seeds and v7f's seeds 0–1 have been seen, so v7h's held set under any threshold is already known. M3 and KP-g are already unheld by v7f under 4/5, because it failed both on seeds 0–1. Moving from "all 5" to "≥ 4/5" changes v7h's count by a number the drafter can work out now. The draft does not say this.
*Fix:*
- State in the registration what is already known: v7h complete, v7f 2 of 5 seeds, and the M3 and KP-g failures.
- Justify the criterion on grounds that do not depend on those results. A threshold-free statistic (B2) removes the forking path.
- Pre-commit to reporting the outcome under 3/5, 4/5, 5/5 and the summed statistic. If they disagree, say the decision is fragile.

## Major

**M1. The comparison favours the incumbent by calibration.** The base was extended after v7h (v7i–v7k, EE, FB_S, `VERSION = "v7k-ee"`) and possibly tuned with v7h's half-life dynamics in place. v7f arrives with its v7f-era SP_G = 0.15, and v7h's growth (up to ×3 a day) is far larger, so the two rules give very different typical half-lives. v7f's known failures are M3 (trap-item revision) and KP-g (misconceptions), neither of which is a spacing pattern. That suggests a shift in overall forgetting level against a model calibrated to v7h, not a spacing effect.
*Fix:*
- Say that "v7f" means the current base with v7f's rule dropped in.
- Report the count separately over the patterns registered or calibrated before v7h and after it (v7h's own, v7i, v7j, EE).
- Better: give each rule one rescale of its gain (SP_G or SP_G2) to a pre-specified target that is not scored, such as the median component half-life at a fixed day, or P13 if P13 is then left out of the count. Then compare.

**M2. The tie rule needs a definition and a better tiebreak.** "Tie" is undefined: exact equality, or within noise? Combined with B2 and M1, "v7h stays" turns most of the outcome space into a v7h result.
*Fix:*
- Define the tie as the zone of no difference from B2.
- Pre-register a tiebreak on a mechanism-chosen spacing subset, named now: SP1, P13, IL1, plus LB (year-long recall/recognition), LD and LE if they are judged spacing-sensitive.
- If that also ties, keep v7h and report it as "retained by default, not distinguished", never as v7h winning.

**M3. The excluded and counted sets are ambiguous.**
- "Target in doubt": the only such flag in `patterns.py` is `note_P7b`, and P7b is not a check key (P7 is). Name every excluded ID.
- P6 and P9 are `BUILT_IN` plumbing and should not count as patterns. A plumbing failure under either rule (P6, P9, or the A1, AT1 and HC1 plumbing lines) should invalidate that run, not count as a lost pattern.
- "v5a–v7j, EE" leaves out the P1–P12 dict's P13 (scored only inside v7f, v7h and v7i) and has no v7k dict.
- "Original ten patterns (P1–P12)" means the 10 emergent ones; say so.
- *Fix:* add an explicit frozen list of the deduplicated IDs, with the `patterns.py` commit hash.

**M4. Patterns that neither rule can affect.** Patterns that both rules hold, or both fail, cancel in the difference, so excluding them does not change the expected outcome. They still add noise, because the divergent trajectories can flip a borderline pattern. M3 failing under v7f is an example. Spacing changes `w.half`, which feeds θ and almost everything downstream, so excluding patterns by reading the code is not defensible, and excluding them on the results would be post hoc.
*Fix:* exclude nothing after the run. Use the mechanism-chosen subset from M2 as the pre-registered secondary analysis. Add `space_off` on all 5 seeds as a reference (it is already an ablation, but on 2 seeds only). A rule that holds no more spacing patterns than no spacing at all carries nothing, and then the choice is moot.

**M5. All 10 runs must come from one code state.** v7f seeds 0–1 and v7h seeds 0–4 already exist. `consolidate.run()` skips any output file that already exists, and its `ABLATION_SEEDS = [0, 1]` must be edited to add seeds 2–4. The stored JSONs carry check sets computed at run time, so any later edit to `patterns.py` or `world.py` silently mixes versions.
*Fix:* record the commit of every run used. If any of them differ, rerun all 10, or re-score all 10 from the stored `stats` with one frozen scorer. Say what happens if a run crashes.

## Minor

- **What the "v7h" label covers.** It also introduced rapid guessing (RG0, RG_K), which SPACE_RULE does not toggle. v7h's own RG1 and C4m are not spacing patterns, so name the comparison "spacing rule only".
- **HALF_MAX caps both rules.** HALF_MAX = 2000 was set for v7f, but it caps v7h too. Report the share of component half-lives at the cap under each rule. A rule that saturates stops forgetting, and that could drive level effects (M1).
- **Report pass counts, not only flags.** Give the per-pattern pass count (x/5) for both rules, the continuous statistic against its band for each discordant pattern, and the deduplicated count beside the raw 91-key count, to show what B1 changes.
- **SP1 is a weak discriminator.** It is an argmax over 5 gaps at a single RI of 50 days, passing if the best gap is 5 or 10. It cannot test the ridgeline, which needs the optimum to grow with the RI while its share of the RI falls. Do not treat it as strong evidence.
- **The literature (K11) favours neither rule as written.**
  - v7h's gain ∝ (1 − R) matches conclusion 1: the value of a review rises with what has been lost.
  - v7h's failure penalty (×0.85) runs against conclusion 3: no model there shrinks a trace on a failed retrieval when the answer follows.
  - v7f ignores retrievability and success.
  - Neither rule has several time scales (conclusion 2).
  - K11 also says `world.py` keeps component S only until a component-level cascade is registered.
  - So frame the outcome as an interim default. Mechanism fidelity could be a stated last tiebreak: v7h without SP_FAIL would be the K11-consistent variant, but adding it is out of scope for this registration.
- **Wording.** "Carried … favours the base" is right. Note also that patterns picked because v7h passed them 5/5 on the same seeds carry a winner's-curse selection. Counting all deduplicated patterns, as proposed, removes it, and the draft should say so.
