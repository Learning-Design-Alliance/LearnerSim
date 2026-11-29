# D0008 Fact memory

Recorded 23 Nov 2026 (adopted 21 Nov 2026). Decided by the maintainer (David).

**Decision.** `FACT_FIX = 1`, `FACT_FIX_GROWTH = 1`, `FACT_FIX_SHOWN = 1` in the release base. They change the fact
memory only (fact recall and its stability update); skill items are untouched.

1. A first study of a fact leaves stability `FACT_S_STUDY` (11 days): the value at which one study and one test
   retain, at 7 days, Roediger & Karpicke (2006) Experiment 1's study-test ratio 56/75 (p. 251).
2. A per-learner fact-memory term on the recall logit, N(0, `FACT_SD`), sized to Potkin & Bunney (2012), Table 1,
   p. 3.
3. Growth (`FACT_FIX_GROWTH`): first-study, success-growth and restudy constants set as close to Roediger & Karpicke
   (2006)'s one-week retained ratios (pp. 250-253) as the registered P9 band allows; the restudy share is 0 because
   their ratio falls with restudy. `FACT_G_STAB` (15) is set by this fit and has no source of its own; the registered
   P9 band excludes their Experiment 2's one-week d (1.26).
4. A failure with the answer shown (`FACT_FIX_SHOWN`) is one study from the stability before the attempt, capped at a
   success's; a first success is a first study then that success. Kornell, Hays & Bjork (2009), *Journal of
   Experimental Psychology: Learning, Memory, and Cognition*, 35(4), 989-998, pp. 991-995: a failed attempt then the
   answer does at least as well as reading it, and items answered correctly do better still. One study's worth
   matches their Experiment 2, not Experiments 1 and 3-6; the size after a first success has no source.

**Why.** Before the fix a failed retrieval with the answer shown could leave a fact above a success, and a first
study left a stability far below what the testing literature implies.
