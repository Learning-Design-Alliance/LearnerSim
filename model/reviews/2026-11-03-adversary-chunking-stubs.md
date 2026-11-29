# Cross-model adversarial review: chunking-stubs

Reviewer: openai/gpt-6-sol (asked for openai/gpt-6-sol), ; excerpts: out/audit/chunking.md.
Advisory: objections to weigh, not a verdict; each is checked against the code and sources before anything changes.

## 1. Unstated structural assumptions

- **The modeller decides which relations can exist.** `HYPER` (world.py l.486) lists five fixed component sets per domain. A learner who combines components in an unlisted grouping cannot acquire that chunk, however much evidence they show for it.
- **Knowing a procedure is reduced to knowing its parts.** Chunk-route accuracy is `mean(θ) · prof` (l.1324). Two learners with the same component skills and `prof` must have the same predicted accuracy, even if one knows to find a common denominator first and the other adds across denominators.
- **Attempting a composite is treated as evidence toward discovery, regardless of what was learned about the relation.** Readiness uses minimum component mastery and a joint-attempt count (l.1333–1336); it contains no measure of correct ordering or binding. Repeatedly practising an incorrect procedure can therefore increase readiness.
- **A chunk is always a cheap, fast route.** It has one automated element, no unautomated elements, drops `item_ext`, and uses `RT_CHUNK` (l.1328–29, 1367, 1530). This rules out a newly acquired but slow schema, or a familiar shortcut that fails when the problem is rearranged.

## 2. Mathematical restrictions

Discovery, route selection, and proficiency are **scalars per learner × fixed edge** (`disc`, `pK`, `prof`). They cannot represent *which* step is wrong or which alternative relation the learner applies. `mean(θ) · prof` is a nonnegative multiplier on an average: stronger relational knowledge cannot compensate for a specifically weak required step except through that average, and errors have no predicted type.

The updates `pK += TAKEOVER pK(1 − pK)` (l.1590–1592) and `prof += PROF_RATE(1 − prof)` (l.1593–1594) make takeover and proficiency monotone after discovery. Unlearning, competition between procedures, and a reversal after misleading practice are not available states. Under the current update, reaching the “formed” threshold is fixed at 19 post-discovery composite attempts, not learned from observations. The audit also says **none** of the ten listed chunk constants is sourced. Consequently, a simulated transition time largely reflects chosen constants and the definition `pK ≥ .5` (l.1704), not an independently established phenomenon.

Finally, `rich_score` (l.2308–2316) treats a formed chunk differently from `elements()`: it averages component levels but still counts elements per component, ignores `prof`, and makes overlapping-edge results depend on `HYPER` order. The same learner can thus have incompatible effective chunk states across task readouts.

## 3. Tests that mislead

The strongest claimed behavioural dependence is P4: `no_chunks` changes expert assistance from −.013 to +.364. But that ablation also removes a route **defined** to have no unautomated elements, while assistance removes unautomated load (l.1385), and changes practice gains (l.1573). P4 can therefore show “expertise reversal” because of bookkeeping choices, not because learners formed chunks. It is also not a clean isolation of chunking’s effect: altered answers and gains change subsequent trajectories.

T1’s pass share is reportedly built into response-time constants; its dip share approximates the no-change null. D1 regresses on component count, which the chunk mechanism does not change. P10’s proposed bands lack a source number and its daily readout is dominated by sparse binary attempts. These are weak opportunities to falsify chunk formation even if a statistic meets its band. The proposed takeover test additionally selects only *detected transitions with at least 50 later attempts* (§4.i); detection and continued observation can select unusually clear or early cases. The 2,425 conjunctive triples support interactions in performance, **not** discovery, takeover, or the particular fixed hyperedges.

## 4. Most important change

**Make relational knowledge separately representable and externally test it before tuning takeover.** Compare the current model with a learner-level relation state, distinct from component mastery and item retrieval, using held-out learners and items. Randomise matched-time practice on fixed examples versus explicit relational instruction or varied examples; then test familiar items, **novel recombinations**, and **reordered-step** problems with timed answers and error types. If the current `mean(θ) · prof` route predicts transfer, order sensitivity, and characteristic errors as well as the separate-relation model out of sample, the added state is unnecessary. If it cannot, fixing the `pK` update merely improves the timing of a structurally wrong mechanism.
