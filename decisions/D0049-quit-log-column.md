# D0049 A log column that tells a quit from a forced end

Recorded 4 Dec 2026. Proposed and tested by an agent for the maintainer; adopted on the evidence under the maintainer's
rule of 1 Dec 2026. A diagnostic switch, off by default: off, every output is byte-identical.

**Why.** A domain's sitting on a school day ends in one of two ways (`world.school_day`): the learner quits after a
failed attempt (the quit draw, `quit_chance`), or the day's planned slots run out (the school-day budget, a forced end).
The log (learner, day, domain, item, correct, ...) does not say which. A statistic that counts every error on a
sitting's last attempt as a stop (`PS_stop_*`, D0043) therefore counts an error on the planned last slot as a quit. On
classroom data, such forced ends (an error on the last problem of a completed assignment) are removed from the risk set
before stopping is read, and a synthetic world shows why: when forced ends fall more often after hard items, the literal
statistic reads a difficulty effect where there is none. To read the simulator like for like, the forced ends have to
be visible in its log.

**What changes.** A module switch `QUIT_LOG` (default 0), set through `OVERRIDE` like `EXPLAIN_LOG`. With `QUIT_LOG=1`
the log gains one boolean column, `quit`: True on a failed attempt whose quit draw ended the domain's sitting while
planned slots remained. A sitting's last attempt with `quit` False ended because the planned slots ran out. A failed
last slot whose quit draw fired is not a quit: the sitting was ending anyway, so its continuation is not observed, as an
error on a completed assignment's last problem. Every attempt logged outside the sitting loop is False. The column is
filled from the draw the loop already makes; nothing new is drawn. It is a simulator log field, not part of the
contributor data shape (`steward/schema.json` is unchanged). Registered in `model/constants.yaml` and
`model/mechanism_map.yaml` (owner `infra:harness`).

**Rival, not adopted: infer forced ends from the planned count.** The log could carry the day's planned slot count
instead, and a reader could call the last attempt forced when it filled the count. That needs a second column with the
same information, and the reader has to repeat the loop's slot arithmetic (two sittings a day under `SIT_SCHED`); a
quit flag set where the decision is made cannot drift from it.

**What does not change.** With `QUIT_LOG` 0 the log has no `quit` column and nothing else differs. With it 1 every
other log column, the learners' state and the world's random stream equal the off world's. No statistic, band, target,
fast target, plant or reference is edited, and no statistic reads the column yet.

**Test.** `checks/test_quit_log.py`, 9 of 9 (N 200, the school year): off, no column; on, every other log column, theta,
stability, quit and practice days and the random stream equal the off world's; `quit` is boolean on every row, only on
failed attempts, and always its learner x day x domain group's last logged attempt; both quits and forced failed ends
occur; quits never exceed the days the quit draw fired.

**Checks.** Fast tier: RULE, BASE, IDENTITY (407 scalars, all exact), PLANTS, TARGETS (17 of 20, the same 3 near misses)
pass; `constants_registry.py --check` and `mechanisms_registry.py --check` report 0 problems.
