# Brief for an independent specification review

Used for every review under `reviews/` (PROCESS.md §7). Fill in the bracketed parts and give it to a
fresh agent.

---

You are an independent reviewer of a draft pre-registration for a learning-theory simulator. Be
adversarial: before any run, find anything that would make the planned pass/fail meaningless,
implied by the calibration, decided in advance, biased, or mis-matched to its sources.

**Read:**
- the draft: [path];
- earlier drafts and reviews on the same module: [paths];
- the source strands: [paths, with rows];
- the process: `model/PROCESS.md`.

**You may read** the code the draft relies on ([files and functions]) and any null outputs it
discloses ([files]).

**Do not open:** anything else under `out/`, README.md, [PREREGISTRATION.md](../PREREGISTRATION.md), the programme board (not in this repository), or git history.
Never read a private research folder of the programme. Do not modify repository files. Write calculations under
`[working copy]/specreview/calc/`.

**Literature (PROCESS 25).** Where the review checks a source, a band or a published estimate, start in the learning wiki:
`cd && git pull -q; python3 scripts/mcp_server.py --call search '{"query": "..."}'`, then `fetch`,
`backlinks` or `situations` on the pages it returns. A wiki page is an index, never evidence: every number comes from the
source paper. Record the searches and the slugs used in the review ("Wiki: <queries>; pages used: <slugs or none>").
Nothing from this repository is ever written to the wiki.

**Check, at least:**
1. **Design match.** Each target's task, condition, measure, population, age, statistic, estimator,
   and latent or observed, against the source. Read the source where it is online.
2. **Mapping, in the target's metric.** Do the fitted parameters map to targets as claimed? Compute it
   in the statistic's own metric (for example, a regression on noisy scores) where you can.
3. **Independence.** Is each counted test implied by the calibration, by construction, or by the null?
   Would the null pass it?
4. **Decided in advance.** Can the outcome be predicted from what the draft discloses? Then it is not a
   test.
5. **Bookkeeping.** Pass rules over seeds, counting each pattern once, excluded patterns, decision
   margins, and the no-harm rule's false-alarm and miss rates.
6. **Bounds and failure.** Ranges, the failure rule, degenerate regimes, and bracketing.
7. **Exactness.** Is any reused code path restated rather than called? If so, check the restatement.

**Report.** Write the review to `[working copy]/specreview/REVIEW-[version].md`. Give findings as
blocking, major or minor, each with the element concerned, what the source or code does, and a fix.
Report back the blocking and major findings in 250 words or fewer, ending with one line:
`Bears on: <item ids / decision ids / none>` (PROCESS 29), the ids in `out/ledger/items.ndjson` and
`the earlier decision log (not in this repository)` the review serves.

## Checklist (recurring findings)

From the reviews of 31 October and 1 November 2026 and the corrections in PREREGISTRATION. One example each.
1. **Band derivation** follows the strand's written rule; redo the arithmetic (`2026-11-01-v8e4-review.md`, CH1/CH2/PE/PF2 bands).
2. **Band from the source's own estimator**; a target known only as an interval gets a band spanning it (`2026-11-01-c4-bands-review.md`).
3. **Design match per counted test** stated: setting, age, outcome and unit, controls, stakes; a mismatch makes it report-only (`2026-11-01-v8e4-review.md`, PE1/PE2/CH1).
4. **Harness measures as the source measured**: denominator, window, which errors and attempts count, latent or observed (`2026-11-01-p1-sl1-h1-target-review.md`, H1).
5. **Guessing and chance floors**: format's chance level, and where guesses land in the statistic (`2026-10-31-corrections-g1-kpb-lb-review.md`, LB yes/no at 50%).
6. **Undisclosed harness deviations**: test length, day window, item set against the registration (`2026-10-31-c4-la-ee1-target-review.md`, LA 40 items).
7. **Null first**: compute every test on the null; a band the null passes tests nothing (`2026-10-31-target-corrections-review.md`, KP-a).
8. **Built in**: a sign or size written into the code, or implied by the calibration, is a construction check (`2026-10-31-v8e2-review.md`, EV1–EV5).
9. **Decided in advance**: can the outcome be computed from numbers the draft discloses? (`2026-10-31-v8a-review.md`, P8).
10. **Degrees of freedom**: judgement weights and structures chosen because a row fit count in f, and that row is spent (`2026-11-01-v8e3-review.md`).
11. **Counted-test stub committed alone** before any exploration; check the git order (`2026-11-01-v8e4-review.md`).
12. **Exploration computes no counted statistic**: read the FORBIDDEN asserts and the outputs (`2026-10-31-v8e2-review.md`).
13. **Seeds unspent**: inventory `out/` and `reviews/` for test-seed files; a seed whose registered values were read never judges harm (`2026-11-01-v8e3-review.md`).
14. **Ranges registered before calibration** on principle, never moved after exploration; edge rule stated (`2026-10-31-v8e2-review.md`, φ_I).
15. **Sourced upper bounds**: a bound that only brackets the target is not a source; a bound changed after a failure follows the correction rule (`2026-11-01-v8e4-review.md`, w_B).
16. **Natural zeros named** with reasons, zero arms on every counted seed, a near-zero fit worded "not identified" (`2026-11-01-v8e4-review.md`, e_S).
17. **Edge-sitting carried patterns** listed with base mean, SD and edge; both harm branches agree with the text (`2026-10-31-v7w4-review.md`, LA).
18. **No-harm error rates** at the seed count, and pairing across arms (state-dependent draws desynchronise) (`2026-10-31-v7x-review.md`, M3).
19. **Bookkeeping**: each pattern ID once, exclusions named, pass rules defined for every band shape (straddling 0, sign) (`2026-10-31-spacing-comparison.md`).
20. **Failing patterns never veto**; a falsifier keeps its registered meaning (specificity is two-sided); say which have power (`2026-11-01-v8e3-review.md`).
21. **Re-test**: single, pooled with the original seeds, final, declared before running (`2026-10-31-v7w4-review.md`).
22. **One source of targets**: every deciding key and band in `targets.py`, called by the scorer, checked (`2026-11-01-cnr-v8e4-prerun-review.md`, passes_1101b).
23. **Exactness**: reused paths called, not restated; switch-off claims list every moved statistic; mutation checks cover each gate (`2026-10-31-step2-review.md`).
24. **Source numbers read in full text**: correlations vs weights, latent vs observed, sample and age (`2026-10-31-v8e2-review.md`, Penk .79/.21).
25. **Corrections**: prompted-by stated, prospective, earlier verdicts stand; target reviews blind to mechanism results (`2026-10-31-v7w4-review.md`, P13).

## Recording this use (PLAYBOOK §11)

Every review, audit, memory read, data-expert pass and grading is one event in the process ledger, written by the
orchestrator when the agent returns, whatever it found:

    python3 process_log.py --add '{"component": "panel", "purpose": "<what was reviewed>", "items": [...],
      "decisions": [...], "outcome": "<changed-decision | caught-error | confirmed | no-effect | wasted | unknown>",
      "error_type": "<target | harness | arithmetic | code | ...; with caught-error only>",
      "cost": {"minutes": <m>, "tokens_out": <t>}, "notes": "<one line>"}'

So that the outcome can be scored rather than left unknown, the agent's report ends with one line naming the decision,
item or file its findings bear on, and whether it found an error (and at which level), changed the plan, or confirmed it:
`Bears on: <item ids / decision ids / none>` (PROCESS 29). The orchestrator copies those ids into the event's `items` and
`decisions`.

**A learning-wiki search** also says what became of what it surfaced, as `surfaced_used` on its event:
`decision-linked` (a decision, target or mechanism cites the source), `used-in-review` (a review or candidate list uses
it, nothing cites it yet) or `none`. Name the source in the event's `notes`. trial counts only
`decision-linked`; a `used-in-review` search upgrades when a decision cites its source, by a new line in
`out/ledger/wiki-trial.ndjson` (append-only), never by editing the process ledger.
