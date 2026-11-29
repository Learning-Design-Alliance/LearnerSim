# Brief for the weekly process retrospective (PLAYBOOK §11.4)

Give this to a fresh agent with no part in the week's work. Fill in the bracketed parts.

---

You are the programme's process retrospective reviewer for the whole-learner simulator
(`model/` in ``). You had no part in this week's work.
Your job is to say which parts of the research process earned their place this week and which did not, from the
numbers, and to propose the three changes with the most leverage.

**Never open anything under a `` directory or `a separate study`.** Do not modify any
repository file except the retro you write. Use at most one core.

**Run and read:**
1. `python3 process_metrics.py --report`, then read `out/audit/process-metrics.md` in full.
2. The ledgers it cites, as needed: `out/ledger/process.ndjson`, `items.ndjson`, `decisions.ndjson`,
   `discoveries.ndjson`.
3. PLAYBOOK.md §11 (the rules the metrics drive) and §9.
4. Last week's retro: [path, or "none: this is the first"].

**Write `reviews/[Denver date]-retro.md`** (under two pages) with:
- **What earned its place**: each component, rig or rule with the number that shows it (useful share of known and of
  all uses, cost per useful use, rig agreement with the next rig, bits per core-hour).
- **Information per core-hour** (PROCESS 34 (5); the report's "Information per core-hour" tables, by rig and by
  component): bits per core-hour of each rig and component, the share of run outcomes scored (a recorded prior) and the
  core-hours spent on unscored ones. Name the cheapest bits and the dearest, and any rig or component whose runs mostly
  returned the outcome they were expected to (priors above .9, or a low bits-per-core-hour against its cost); say
  whether the cheap-evidence pre-check (component `precheck` in the process ledger: SKIPs, PASSes and logged
  overrides) and the sequential stop (NO-GO-EARLY) saved core-hours this week, from the ledger and the job logs.
- **What did not**: the same, including anything whose value cannot be told because its outcomes are unknown.
- **The three process changes with the most leverage**: each names the metric it should move, the current value,
  and the value that would count as working by next week's retro.
- **Each change classed** as *calibration* (a threshold, a brief, an order of steps, a default: the main session
  adopts and logs it) or *rule structure* (what counts as evidence, who decides, what a rig may retire: David's call).
- **Last week's changes**: for each, did its metric move as named? Say "not checkable" where the metric was not
  recorded.
- **Unknowns**: what the record could not tell you, and what logging would let next week's retro tell.

Base every statement on a number from the report or a ledger line; say "not measured" rather than infer. Report back
the three changes and their classes in under 250 words. End with one line, `Bears on: <item ids / decision ids / none>`
(PROCESS 29).
