# Amendment 1: some statistics define "knows the skill" by theta / L themselves

Written 2026-12-24, after the plan and the runner were committed and before any run of the study. Nothing has been read.

**What was missed.** The switch changes what `model/world.py` reads. Three statistics in `model/patterns.py` compute a
share of the limit in the harness, with L, and the switch does not reach them:

| where | what it selects by theta / L | statistics |
|---|---|---|
| `v7d_end` | practice answers on skills at the automation threshold of L or more | the slip statistics of v7d |
| `v5d_end` | answers on skills past that threshold of L (careless misses) | the careless-miss rate and what is derived from it |
| `ee_check` | learners ranked by their mean share of L (deciles, thirds) | the EE statistics |

Under KR1 and KR2 the model's known state reads another reference than these selections do. A skill at the threshold
of L is past the same share of k_tilde, so under KR1 the answers the slip statistic selects are a subset of those the
model treats as known, and the statistic can fall for that reason and not because slips changed.

**What changes.** The statistics are read as registered, in every arm; a registered definition is not edited to suit a
rival. The counts and verdicts of section 7 are unchanged. Added to the result: each target whose definition reads
theta / L in the harness (the three rows above, by the names the registry gives them) is marked `definition reads L`
wherever it is listed as MOVED, LEAVES or ENTERS, and the part B verdict is followed by the count of LEAVES with and
without the marked targets. A reader who wants those statistics under the rival's own reference needs a harness change
and a registration of its own.

Checked by name on the day this was written: none of the three is among the unsealed registry targets that part B
reads (the runner's `READS_L` lists their key prefixes; no key in that list starts with one), so the mark is expected to
fall on no row. Some of them are held out, and part B never reads a held-out statistic. It is
kept in case the registry changes before the run.

Nothing else in the plan changes.
