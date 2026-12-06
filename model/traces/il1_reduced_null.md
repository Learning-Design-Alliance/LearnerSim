# IL1's reduced rule: null check and the same-family re-examination (5 Nov 2026)

David's makes IL1's "d30 > d1" clause report-only, with safeguards; this file holds two of them. Script:
`traces/il1_reduced_null.py`. It uses spent seeds only, and nothing here is counted.

**Rule.** The null world is the `no_discrimination` ablation (`pars-no_discrimination`, seeds 0-4): every pair of
components is equally similar, so interleaving has nothing to act on. The reduced rule passes the check if the null
fails it on at least 4 of 5 seeds and is not carried (fewer than 3 of 5) both:
- under today's band, IL1_d1 in ([sealed], [sealed]);
- under the staged sign band, IL1_d1 > [sealed]

**Disclosure.** This rule was written after the null's IL1 statistics had been printed while the ablation was being
located. The figures were seen first; they did not shape the threshold.

## Result

| world | full rule | reduced, current band | reduced, sign band | d30 - d1 |
|---|---|---|---|---|
| null (no_discrimination) | 0/5 | 0/5 | 0/5 | -.013 to +.011 |
| base-s2 (spent) | 0/5 | 4/5 | 5/5 | -.025 to -.010 |

**The null check passes.** The null fails the reduced rule on every seed under both bands. One weakness is stated
here, not hidden. Under the sign band each clause of the reduced rule is about a coin flip in a null world (practice
order and the sign of d1), so a null would be carried about **10%** of the time (at least 3 of 5 at p = .25). That is
the price of a sign-only band, and it is why IL1 counts only on unspent seeds.

## Same family: IL3 re-examined

IL3 (`IL3_high > IL3_low`, the similarity moderator) passes 5/5 on base-s2.
- **Null check.** It is undefined in this null: with every pair equally similar, the high-similarity group is empty
  (`IL3_high` is NaN), so IL3 "fails" for the wrong reason. A valid null needs similarity that varies but does not act.
  None exists yet, so IL3's null check is **open** (item `il3-null`).
- **Delay clause.** IL3 has none, so no clause of its rule rests on an unestablished delay contrast.
- **Credit.** IL3 stays carried on the spent seeds' record. Under "the same way", it is credited only on unspent
  seeds once its null check exists. This was recorded here and is not yet coded: it is IL3's pass rule, and changing it
  is David's call, as was IL1's.
