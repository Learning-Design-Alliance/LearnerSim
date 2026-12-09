# Band review: the post-error target split by item type (#458)

Written 9 Dec 2026 for the pull request that registers `experiments/post-error-split`. It redefines a target, so it
carries a band review even though no guarded file changes. **No band was set or changed.** No band, band edge,
`band_from`, type, role or clause in `model/targets.py`, `model/targets*.yaml` or `model/target-ages*.json` was touched,
and no fast target, seed SD, plant or reference.

| record | change | band effect |
|---|---|---|
| `contributing/issue-pruning.yaml` | the pooled target `target-new/attribution-persistence/post-error-accuracy` (issue #458) becomes `...-trap` and `...-other` | none: neither has a band |
| `model/mechanisms.yaml`, rival `post-error-adjustment` | `discriminating_prediction` and `falsification_signature` name the cell that separates the rival (other items, cued practice) | none |
| `experiments/post-error-split/preregistration.md` | the two targets, their expected signs, positivity by corpus and the verdicts | none |

What the review checked:

1. **Each sign follows from the code, not from a source figure.** Target B's sign (at most zero for the current form)
   rests on `SchoolDay.taus_fixed`, the failure gain `FAIL_LEARN` below one, state selection, and the attribution
   channels read in `attribute()` and `attempt` at this commit (the plan's section 3 lists each). Target A's (either
   sign) rests on `SchoolDay.postError_within_sitting_positive` and `postError_hyp_met`. No band was derived, so no
   source figure entered.
2. **The split leaves no cell whose sign is fixed by assumption alone.** Other items in uncued practice are left out
   because the release base's discrimination update (`IL_D1`, `DISC_ERR` above zero) trains more after a confusion
   than after a correct choice, so the gap there has no fixed sign; a target there would repeat the pooled target's
   fault.
3. **The sign stated for B is a fixed-state claim.** Two population channels can still raise the harness value: who
   stops the sitting after an error, and who remains once attempts with a hint are dropped. The plan's verdict table
   gives the held-out scorer a verdict string for that case (`SIGN CLAIM FAILED`), and a property test on the real
   code path is owed before any floor is run.
4. **Positivity.** Neither target is selectable on any corpus held or open (no corpus tags misconception-trap items in
   learner sequences), so both read `UNANSWERABLE` until one does. Untagged skill-builder items are not assumed
   trap-free: the contamination would push the gap the way that sinks the form.

Written without reading any simulated or observed value of either statistic. The rival is held out, so the world's
value of either target is read only by the held-out scorer. The reviewer had read the rival's source figures as they
already stand in this repository (`model/mechanisms.yaml`, issue #458) and set nothing from them; a band for either
target, when one is sourced, goes to an agent that has not read them.
