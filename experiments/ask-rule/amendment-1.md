# Amendment 1 to `ask-rule` (before any counted result was read)

Written 2026-12-25, about 05:00 UTC, while stage 1 was running. Five of 40 runs were saved; none had been opened, and
no outcome of any counted run had been read, printed or summarised. Where this file and `preregistration.md` differ,
this file governs.

**Why.** The plan allowed about 2.4 processor-minutes a run. The machine is shared and its load is about 10 on 4
cores, so a run takes about twice that with two processes. At that rate the registered minimum of 6 complete seeds
is not reached before the time allowed ends (06:50 UTC).

**What changes.**

- The minimum for a stage-1 reading is **4 complete seeds** (all five arms), in the registered order 2, 3, 4, 5, ...
  With fewer the verdict stays `NOT RUN TO THE REGISTERED MINIMUM`.
- t is read at the seeds in hand: 3.182 at 4 seeds, 2.776 at 5 (2.571, 2.447, 2.365 at 6, 7, 8 as before). The leave
  rule's `least` is the number of seeds in hand when that is under 6, so one unread value loses a target.
- A reading on fewer than 8 seeds is marked `INTERIM (n of 8 seeds)` before the overall string. The remaining seeds
  stay registered; the runner resumes them and the same reading is made again on all 8. The 8-seed reading governs
  when it exists.
- Floor 2 also plants the leave rule at 4 seeds with at least 4.

**What it costs.** With 4 seeds the standard error of M4N_isolates is about .011 and the interval about +-.035: a
candidate reads "in band" only if its mean is at or under about .065, and "still above" only at or over about .135.
More readings will be NOT SETTLED. The paired practice rule (margin .01) needs a paired SE under about .003 to say
KEEPS. Nothing else changes: arms, values, seeds, order, measures and strings are as registered.
