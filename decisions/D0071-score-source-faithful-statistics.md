# D0071 Score the source-faithful statistics: M4_isolates restated as M4N_isolates

Recorded 7 Dec 2026, on the maintainer's decision of 7 Dec 2026 (option A of the research programme's mismatch-fix
study). Made and merged by an agent, under the programme's rule for an agent's own pull request.

**The question.** Five statistics had a corrected key that measures what the source measured (two harness switches and
three key replacements). A study on main of 7 Dec 2026 (three arms, spent seeds 20-31, 1,500 learners) found that no correction
brings its statistic closer to the band, and that none moves any other scored statistic: each changes only how its
statistic is read. The current statistics agreed with their bands partly by measuring something else. The maintainer
chose to score the source-faithful statistics anyway and to read the remaining distance as a misfit of the model, to be
fixed in the model and not in the statistic.

**What the decision covers, and where each part stands.**

| part | statistic scored | state before this record |
|---|---|---|
| C4S thirds (HARNESS_1101) | leave-one-out 30/40/30 thirds | already the default (D0038) |
| Z1 on the unit's own test (HARNESS_1104) | Z1_hint_test | already the default (D0038) |
| KP-b at the end of the teaching term | KPbT_strong, KPbT_weak_e in place of KPb_strong, KPb_weak_e | already restated (`targets.RESTATED`, KP-b correction); the KP-b verdict reads KPbT_strong |
| C4 retired as a duplicate of C4S | C4S_bottom, C4S_top, C4S_gap in place of C4_* | already restated (`targets.RESTATED`, C4 correction); the C4 verdict reads them; C4m in doubt |
| M4 isolates as a nomination survey has them | M4N_isolates in place of M4_isolates | **changed here** |

**What changes.**
- `model/targets.py`: `RESTATED` gains `M4_isolates -> M4N_isolates`. M4N_isolates takes M4_isolates's band unchanged
  (`current()` copies the old name's band to the new), from the same source (van Rijsewijk et al. 2018, the classroom
  share of isolates). `bands()` now lists M4N_isolates and leaves M4_isolates out.
- `model/patterns.py`: the M4 verdict reads M4N_isolates, as G1 and LB read their restated keys. M4_isolates is still
  computed and reported.
- `model/targets-2.yaml`: an entry for M4N_isolates, its source, clauses, estimand and estimand audit copied from
  M4_isolates's (the same source record), its harness the D0042 count-rule statistic (`patterns.m4_nominations`),
  provisional, role diagnostic (M4_isolates's report-only staging, STAGED_OFF_AGE_1, carried over). M4_isolates's
  role basis reads retired. `model/target-ages.json`: M4N_isolates shares M4_isolates's age record (OFF).
- `model/mechanisms.yaml`: peer-help-networks lists M4N_isolates among the statistics it is read by.
- `checks/fast-targets.yaml`: M4_isolates leaves the gated fast targets (no longer a live band); M4N_isolates is
  confirmed out (.197 at full size, 0 of 12 spent seeds inside [.02, .10]), printed on every run and not gated
  (D0061). `checks/fast-targets-sd.json` remeasured: M4N_isolates added, M4_isolates removed, every other entry
  identical.

**Not changed.** No band edge, no other role, no simulator output: the fast tier's reference is unchanged (IDENTITY
exact). The D0064 fit records that name M4_isolates (G_PRACTICE, G_LESSON, ATT_ETA0, C4_ETA0, ASK_DT, and MEM_DUR's
note) record what those constants were fitted to and stay as written; a refit names M4N_isolates. `target_registry.py
--check` reports the same 52 problems as on main (the D0064 rows registered diagnostic are a known open item).

**Reading.** M4N_isolates sits well above its band: in the model, many more learners than in the source neither name nor
are named by a helper on the survey's count rule. The help network's density is the misfit, and so is C4S_gap's closed
gap between ability thirds. Both are recorded as confirmed out, not hidden by keeping the statistic that agreed.

**Rivals, not adopted.** *Keep the current statistics* (the study's NO GAIN verdicts): their agreement comes from
measuring something else, so it says nothing about the source's estimand. *Re-derive M4N_isolates's band*: the source
reports the classroom isolate share directly (M .06, SD .09), which is what M4N computes; the band stands.

Band review: `model/reviews/2026-12-07-band-review-d0071-m4n-isolates.md`.
