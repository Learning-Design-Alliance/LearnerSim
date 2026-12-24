# D0091 A delayed reading reads the delayed day

Recorded 24 Dec 2026. A code defect fixed on `dev`, for the release after 1.2.0. Made by an agent; the maintainers merge.

**The defect.** A delayed check branches the world and calls `decay_to(b, day)`. That moved forgetting to the delayed day
but not the clock, and every reading took its day from `calendar(b.day)`. So the item memory of an answer given after the
jump was still that of the practice day, and a delayed test drew the practice day's occasion state (`OCC_SD`), the same
one as the immediate test.

**What changes.** `world.today(w)` is the later of the school day's calendar day and the day forgetting has reached.
Answers, tests, rich tasks, restudy and lesson stamps read it, in `world.py` and the evaluator. In the school year the two
days are one number, so nothing but a delayed reading changes. No caller changes.

**The rival, not taken.** Move `w.day` itself. A school day cannot name a weekend, the summer or a year's delay, which
delayed readings use, and `w.day` also sets what is being taught.

**What moved** (release base, before and after, paired by seed). At 1,500 learners on eight spent seeds, 11 of 461
statistics changed, all delayed ones: interleaving's (`IL1_d1`, `IL1_d30`, `IL1_d30_minus_d1`, `IL3_high`, `IL3_low`) and long
retention's (`LB_*`). No mean moved by more than 2 standard errors, and none entered or left its band. `IL1_d30_minus_d1`
varies more between seeds (SD .033, was .026), since its two tests no longer share an occasion. In the evaluator's five
example designs, delayed scores moved by about .002 or less; one of 16 passed 2 standard errors (faded worked examples at 30 days,
+.0012). In the known-answer battery, "practice spread out" (B2) went from no
effect to pass and "problems before teaching" (B8) from pass to fail on seeds 0 to 5; on ten further seeds, run because of
that, no verdict differed. Both comparisons sit near the 2 standard error line.

**The state estimator's smoke reference** moves in one float, `W2/ece_minus_oracle`, .0538 to .0581: E3's 30-day claims are
scored against a delayed test, which now draws the delayed day's occasion state. E3 itself is unchanged. The stored recovery
results behind E3 (`estimator_recovery.py`) were made before this fix and are not re-run here.

**Not changed.** Working-memory capacity still grows with the count of school days, so a delayed answer is read at the
practice day's capacity (.007 low after a week). Streams keyed on the school day itself (`probe_u`, `LOW_STAKES`) stay so.
A jump still runs no school day: no lessons, daily state or weekly beliefs. No band, constant or default is re-tuned.

**Tests.** `checks/test_delayed_clock.py` (in CI). Band review: `model/reviews/2026-12-24-band-review-delayed-clock.md`.
