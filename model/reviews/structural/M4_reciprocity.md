# M4_reciprocity: design-match check before calling it structural

History matching never put it in band: band .30–.60, base .942, observed .668–.999 over 360 runs (out/HISTORY.md:41), listed as structural (:48).

## 1. Target
- Band: patterns.py:50 (`M4_reciprocity` .30–.60; with density .03–.29, isolates .02–.10, downhill ≥ .60).
- Registered: [PREREGISTRATION.md](../../PREREGISTRATION.md):125, "Year-2 peer help within classes ... share of ties reciprocated", source van Rijsewijk et al. 2016, 2018.
- Literature: J1-multiagent-models.md:314-323, :493. The 2018 paper: 54 classrooms, 1,144 Dutch secondary pupils. The instrument is a one-time peer **nomination**: "Who helps you with problems?" Density was .12 (range .03–.29) and isolates 5.4%. The **reciprocity figure is not from that paper.** "Earlier work found 45–49% of help nominations mutual (cited, secondary)" (:319). The band was widened from that figure.
- Not recorded in the note: the earlier study, its nomination limit or roster, its time frame, and whether 45–49% counts arcs (reciprocated nominations ÷ nominations) or dyads (mutual pairs ÷ connected pairs). Converted, dyadic .45–.49 would be about .62–.66 in arcs.

## 2. Harness
- `m4_help_network` (patterns.py:476-491) runs once, after the year (:1385). It concatenates every logged help event, np.unique's the (helper, asker) pairs into ties, and drops self-pairs (:479-480). Reciprocity is the share of tie arcs whose reverse arc exists, pooled over classes (:483-484). Downhill is the share of tie arcs whose helper has the higher end-of-year level (:491).
- Events come from world.py:1164-1168. Each one is a peer request answered, and it is logged only on days ≥ SUMMER_AT = 180 (world.py:371). The window is the whole second school year, 180 days.
- Who can be asked: only friends (no friends → teacher, world.py:1139-1141). The helper is a friend chosen with weight exp(HELP_SEL · share of limit) on the component asked about (world.py:1147; HELP_SEL = 4, world.py:429). The friendship graph is symmetric by construction (`tie |= tie.T`, world.py:746, :1641; N_FRIENDS = 4, world.py:426).

## 3. Design differences
Checked on a small world (N = 500, seed 0, one year with the summer decay; stdout only, nothing written). It reproduces the base: reciprocity .943, density .138, downhill .525.

| Difference | Direction and size |
|---|---|
| **Tie = any single help event over 180 days (union), against one nomination of the people a pupil relies on** | **Up, large; this is the whole gap.** Help events run 32,755 over 1,658 ties: a median of 13 per tie, 10th percentile 2. 94.6% of friend arcs carry help, so the help graph saturates the symmetric friendship graph. Re-tying the same events: ≥ 2 events gives .885, ≥ 5 .739, ≥ 10 .496. Each asker naming the top 1/2/3 helpers by frequency gives .291/.480/.660. A one-week window gives .464, four weeks .739. |
| Arc vs dyad estimator (unknown in the source) | Either way. Dyadic .45–.49 is .62–.66 in arcs, so it moves the band, not the verdict: .94 fails both. |
| Unlimited events vs a possible nomination cap | Up, if the source capped nominations. Same direction as row 1. |
| Within-class only, end-of-year level for downhill | Matches the source (classroom networks). Negligible. |
| Pooled over classes vs a per-class mean | Small. |

Sensitivity agrees: the only moves that lower reciprocity cut the volume of help events (HELP_PROP×0.5 → .890, PEER_SHARE×0.5 → .888; out/SENSITIVITY.md:25). HELP_PROP is in the history box (out/HISTORY.md:3); PEER_SHARE is not.

## [sealed] Bearing on M4_downhill and the M1_asymmetry clash
- At the tie level, downhill can be at most 1 − r/2, because a mutual pair contributes one downhill arc and one uphill arc. Over the 360 runs, M4_downhill sits exactly on that ceiling (max excess 0), and corr(reciprocity, downhill) = −.98. At r = .94 the ceiling is .53.
- Help events do flow downhill: event-weighted, the share is .712. Under the nomination-like re-tyings, downhill is .64 (top 2) and .70 (≥ 10 events), with density .07–.08 and isolates .044–.066. That puts **all four M4 statistics in band at base constants.**
- So "M4_downhill vs M1_asymmetry" (out/HISTORY.md:52) is the reciprocity ceiling showing through another statistic. Pushing constants to escape that ceiling is what clashed with M1. Over the runs, downhill and asymmetry correlate +.48. Under a corrected harness, downhill needs no constant moved, and the clash should be re-assessed; it likely dissolves.
- README.md:806 and :1148 ("ties are all one-way or all mutual") read this as a model property: v5c's most-able-friend rule gave .13, and v5c2's weighted choice gave .94. Part of that reading is the harness, which turns any non-trivial exchange between friends into a mutual tie.

## 5. If the design matched
It need not match for the verdict. Even so: with a nomination-type statistic, the model's help is already lopsided within pairs (event-weighted downhill .71), which is what the target describes. No missing mechanism is indicated.

## Verdict: TARGET/HARNESS MISMATCH
- **Correction.** Score M4 on a nomination-type network: each asker's most frequent helpers in year 2. Use the source's own nomination format, either a cap of k helpers or a minimum frequency standing for "who helps you".
- **Before fixing k,** read the source: the reciprocity study van Rijsewijk 2018 cites, its nomination limit, and arc vs dyad. **k must not be chosen from the numbers above**, because k = 1–3 spans .29–.66.
- **Disclosure.** This correction was prompted by the failure. Disclose it under the correction rule (PROCESS.md:280-285): a literature strand that checks the source's design, applied from then on, with earlier verdicts left as recorded.
- **Consequence.** Re-check M4_downhill and its M1_asymmetry clash under the corrected harness.
