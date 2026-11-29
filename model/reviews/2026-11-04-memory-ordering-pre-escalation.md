# Pre-escalation review: the memory line's ordering question (4 Nov 2026; PROCESS §13 rule 9)

Reviewer: an independent agent of the same model family with no part in the work (read-only). Inputs: memory.md §7–13,
PREREGISTRATION "Stub M1F" and "Stub M1G", summer-use.md, K15, H2 §R1, world.py, patterns.py, the traces and outputs.

**Verdict: not ready for David. Two cheap checks first; one option is already excluded.**

1. **Evidence.** P13 ÷ P13r ≈ 3 SD on M1G is right (.402/.123 = 3.3; .362/.129 = 2.8), but the same ratio on the r5
   comparator is .201/.167 = 1.2 SD, against NWEA grades 3–4 ≈ .90–1.15 spring SD (K15 §1.5). The comparator's year gain
   is about right; M1G triples it because longer half-lives keep more of what was taught. P13r is in band under M1G. The
   expected-score helper is a common-random-numbers average over 10 sittings, not an exact expected score (averaging the
   response probability inside test_score would be cleaner).
2. **Order.** Not the floor (K15 §3.5: the sourced decay rate already reproduces NWEA's loss share; raising the floor
   lowers P13 only by moving P13r away). Not a new P13 band (P13 fails through its denominator). Not P8b as named
   (P8_pre_gain is in band on both arms). First: a harness-versus-source audit of the scale (form 1301 tests only this
   year's components, so its spring SD is mostly this year's gain; NWEA is cumulative), then a blind target review of
   P13's denominator. Second: recompute the half-life target as the source defines it (time to lose half the gain from
   the pre-instruction level, no floor); with a floor at .5 of the peak the model's `half` understates that by several
   times. Tatel & Ackerman is procedural lab skill read at abstract level; school knowledge decays more slowly (Semb &
   Ellis), so 6.5 months is nearer a lower bound.
3. **David only if the audit leaves the year gain ≈ 3 SD on a fair scale.** The decision then: may a memory stub
   re-fit the year's learning rate to a sourced year-gain row (≈ .9–1.15 spring SD) in the same stub? (A) memory plus
   re-fit in one stub (fast; muddier harm attribution); (B) redesign the growth block first (K21 stage 1), then memory
   (clean; slowest; calibrates growth against a known-wrong memory rule); (C) keep SP_FAIL as a disclosed compensating
   constant (no cost now; known-wrong form keeps P13).
4. **Missed:** the comparator's 1.2 SD year gain; SU4 .106 / .107 under M1G, above ≤ .10 and missing from M1G's guards;
   the gain-SD ratio is the same in both arms (.90 vs .93), so the fan cannot explain the difference; FAN-ABLATION shows
   the forgetting half-life also carries the fan; a longer (school-knowledge) half-life would make P13 worse.

**Orchestrator response.** All accepted. SU4 added to M1G's guards. The two checks run as traces/m1_scale_check.py
(spent seeds 0–1): the year gain in spring-SD units on form 1301 and on a cumulative form (all 8 components), and the
model's half-life in the source's definition, for the comparator and M1G.
