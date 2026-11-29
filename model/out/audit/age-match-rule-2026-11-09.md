# Age matching: the stratum rule (written 9 Nov 2026, before any stratum is chosen)

David (9 Nov): "let's focus on age matching". The PLAYBOOK 4.3 funnel today: 44 held-out -> 40 counted -> 40 credited
-> 2 age-matched (ON) -> 2 discriminating. 38 credited held-out targets fail at age (24 PART, 14 OFF). The model
simulates ages 8.5-10.5 (world.py:289, :2106); ON means the source sample lies inside ages 8-11 (out/audit/target-ages.md).

The model values of these held-out targets have already been read. So the choice of stratum must not depend on
them. The rule below is fixed before any agent opens a stratum, and every band under it is written by an agent that
has read no model value for the target.

1. **Which estimate.** In the target's own source, take the narrowest printed age or grade stratum that lies inside
   ages 8-11 (grades 3-5 in the US/UK, or the source's equivalent). If none lies inside, take the narrowest printed
   stratum that contains ages 8.5-10.5 and spans no more than ages 6-12 (for example "elementary", "primary"). Never
   choose between eligible strata by their values. If two strata tie on width, pool them by inverse variance when
   both print an interval, otherwise take the one with the larger N.
2. **Or another source.** If the target's source has no eligible stratum, an on-age source may replace it only if
   it measures the same estimand (same contrast, unit and instrument class). It is chosen by a search whose terms
   are written before searching, never from a set of candidates already compared on their values.
3. **The band** is that stratum's printed 95% interval (or one computed from printed SE and N), rounded once,
   outward, and away from the null for a direction band. With no interval the verdict is NOT-DERIVABLE, and the
   target stays PART or OFF.
4. **Recorded as staged.** age_status becomes ON (or stays PART with the stratum noted) from the registration that
   adopts the band. The live band and the past verdicts do not change. The clause's grade is re-checked blind, since
   an age stratum usually has a smaller k.
5. **Verdict strings** per target: AGE-MATCHED-STRATUM | AGE-MATCHED-SOURCE | NO-ON-AGE-ESTIMATE | NOT-DERIVABLE.
