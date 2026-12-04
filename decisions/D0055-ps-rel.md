# D0055 PS_rel: error-run quitting at the model-relative cut, with forced ends out

Recorded 4 Dec 2026. Proposed and tested by an agent for the maintainer, porting the search programme's readout of
error-run quitting into the harness; adopted on the evidence under the maintainer's rule of 1 Dec 2026. Report-only keys
beside PS_stop_or_easy_hard, which is unchanged.

**Why.** PS_stop_or_easy_hard (D0043) reads error-run quitting at the source's cut (easy item p >= .8, hard <= .3), and
the release base has no item at p .8, so the odds ratio and the easy share are NaN: unanswerable at the source's cut. The
search programme read the same statistic at a model-relative cut (the 80th and 20th percentiles of item p over items)
outside the harness. Two things were wrong with reading it there: every error on a sitting's last attempt counted as a
stop, though most such errors in the simulator are forced ends (the day's planned slots ran out), which classroom data
remove from the risk set; and the pool was every taught domain, while the source's platform is a mathematics one. D0049
added the `quit` log column that tells the two apart.

**What changes.** `patterns.ps_rel` (after `ps_stop_easy_hard`, from the same log; `ps_prep` and `ps_or` are its steps,
each statement as `ps_stop_easy_hard` computes it):
- `PS_rel_or`, `PS_rel_stop_easy`, `PS_rel_stop_hard`: mathematics only, forced ends out (a forced error leaves the risk
  set; a stop is a sitting's last attempt that is not forced). NaN when the log has no `quit` column (QUIT_LOG 0);
- `PS_rel_cut_easy`, `PS_rel_cut_hard`, `PS_rel_n_easy_err`, `PS_rel_n_hard_err`, `PS_rel_n_forced_err`: the cuts and
  counts (the forced count only with the column);
- `PS_rel_*_literal`: mathematics only, every error on a last attempt a stop (the only reading without the column);
- `PS_rel_*_all`: every taught domain, forced ends out (the all-domain pool, a rival reading);
- `PS_rel_quit_log`: 1 when the log carried the column.

Nothing is drawn.

**Rival, not adopted as the registered reading: the all-domain pool and the literal reading.** Both are reported beside
the mathematics reading with forced ends out; neither matches the source's risk set.

**What does not change.** PS_stop_or_easy_hard and its keys keep their definitions. No band, target, fast target or
plant is edited, and no key is scored here: the rows' bands live with the search that registers them, each with its band
review. The fast tier (QUIT_LOG 0) gains the keys that exist without the column and changes none.

**Test.** `checks/test_ps_rel.py`, 11 of 11: every key equals an independent copy (the readout screen's statements,
unchanged) on two constructed logs and on built worlds (N 200, 120 days), with the quit column and without it; without
it the forced-out keys are NaN and the literal ones are not; the literal keys do not depend on the column; forced ends
shrink the risk set. Every existing key bit-identical on a second spent seed (seed 3, N 500), with QUIT_LOG 0 and 1.
