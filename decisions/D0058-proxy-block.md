# D0058 The `proxy:` block in the target registry, and KPb_strong as its first entry

Recorded 4 Dec 2026. Proposed for the maintainer by the research programme (1 Dec 2026: some targets need "a way of
saying 'we theorize this is important and this is the closest target we can find' and have a clear way of producing to
that target"); adopted by an agent under the maintainer's rule of 1 Dec 2026 (a tested change that makes nothing worse
is adopted). It changes no output, band or role.

**Why.** Some targets' sources measured something near the construct the simulator represents: KPb_strong's source,
Bao & Redish (2006), contrasts recitation formats, while the simulator's contrast is whether the class teacher knows the
misconception. Neither a new statistic nor a new source fixes that when no source measures the construct. Until now
such a target was either read as if it measured the construct or retired. A proxy keeps it, and says so.

**What changes.** `model/target_registry.py` reads an optional `proxy:` block on a target entry, beside `estimand` and
`harness`: `construct`, `stands_in_for`, `why_closest` (`searched`, `date`, `by`), `production`, `transport`,
`wanted`. The block is allowed only when every field is filled: `--check` refuses a missing field, `unspecified` in any
spelling, a TODO/TBD/FIXME placeholder, a field outside the schema, and a date that is unreadable or in the future
(`proxy_problems`). At T3 a complete block's `production` counts as the harness mapping (it carries
`harness.statistic`; the mismatches with the source are still compared), so a proxy can be mapped without the source's
own statistic. `--ladder` labels proxies, as a label and not a gate; a block on a retired key also covers the key it
was restated as (`proxy_keys`, through `targets.RESTATED`).

**KPb_strong.** Its block names the construct (TEACHER_KNOWS), what Bao & Redish measured, the search (the programme's
articles register, learning-wiki's claims as leads, four OpenAlex queries; Sadler et al. 2013 read in full and found
not to make this a new target), the production (KPbT_strong against KPbT_weak_e and KPbT_weak_n, read at the end of
each teaching term from the KP-b items, classes split by whether their teacher knows the component's misconception),
the transport argument and the study wanted. KPbT_strong already exists, so L9 needs no new code. KPb_strong stays
diagnostic and provisional, and no rung moves.

**Rival, not adopted: the block on KPbT_strong.** KPbT_strong is the live key, but its estimand is not yet filled,
while KPb_strong carries the blind source audit of Bao & Redish that `stands_in_for` restates. One block, on the
audited entry, covering the restated key through `targets.RESTATED`, keeps one copy; two would drift.

**What does not change.** No band, band edge, role, clause, fast target, plant or reference. The reading rules (a
transport variance; a proxy never the sole basis of a finding; a run with and without proxies) belong to the reading
and its band review, set in the research repository by a reader who has seen no simulated value of the KP-b keys.

**Test.** `checks/test_proxy_block.py`: the schema's refusals one by one; the registry's block complete; every code name
its production cites exists; the run reads at the KP_TERM_END days and pools with kp_term_pooled; and on a built world
(300 learners, seed 0, one term) the per-term values equal an independent computation of the model shares among
learners whose teacher knows the misconception and the rest, with the world left untouched. A mutation that swaps the
conditions fails it. The fast tier passes (IDENTITY exact), and every existing key is bit-identical on seeds 3 and 4
(500 learners), compared in code by key name only.

Band review: `model/reviews/2026-12-04-band-review-kpb-strong-proxy.md`.
