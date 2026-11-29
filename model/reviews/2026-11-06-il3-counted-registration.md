# IL3 counted registration (item il3-null; reviewed APPROVED WITH CONDITIONS, conditions met)

Drafted 6 Nov 2026 (claude/unspecified, il3-null blocker owner). **Not in force until an independent review approves it
and the orchestrator reserves its seeds in a working note not in this repository.** No counted seed has been run or read for it.

## What is tested
IL3 (the similarity moderator: interleaving helps more for similar components). Statistic: `IL3q_D = IL3q_high -
IL3q_low`, the within-position similarity split (`patterns.HARNESS_IL3Q=1`). Rule (David, 6 Nov):
credited when the 5-seed mean of `IL3q_D` is above +.04 (the .05 false-pass threshold of the 5-seed mean in the
inert-similarity null worlds, conditional on those worlds). Scorer: `python3 il3_credit.py <tag> <5 seeds>`, whose
verdict lines are the strings: "IL3 CREDITED: 5-seed mean IL3q_D <m> > +.04 on seeds <s>" or "IL3 NOT CREDITED
: 5-seed mean IL3q_D <m> <= +.04 on seeds <s>" (or "IL3 NOT SCORED: ..." if a seed is missing or undefined).
Printed beside it, deciding nothing: the old sign rule per seed (`IL3_high > IL3_low`), the median-split D, and the
chess - typing contrast per seed.

## Gate before it (must hold first)
README.md, "IL3: the staged within-position split": the rig 3 check on spent seeds 0-4 reads "IL3 STAGED ...". If
it reads anything else, this draft is void.

## Arm and seeds (two routes; the review picks one)
- **Route A (preferred, no extra compute).** The next registration that already runs the base arm (`ov1b-base`, or the
  base that registration names) on fresh seeds adds `patterns.HARNESS_IL3Q=1` to that arm's flags. The flag adds three
  keys and moves no draw (rig 3 R1), so nothing else in that registration changes. IL3 is scored on that arm's five
  counted seeds with `il3_credit.py`.
- **Route B (standalone, about 6 min of one core).** Five truncated runs (`traces/il3_rig3.py`, `IL3_NULL=off`,
  `ov1b-base` flags + `patterns.HARNESS_IL3Q=1`) on five fresh seeds reserved for IL3 alone; proposed 87-91 (82-86 are
  named by the S pre-stage draft). The driver stops after `il_interleaving` and stubs the patterns before it, so only the
  six IL keys and the three IL3q keys exist on those seeds; they are spent for IL1 and IL3 and recorded as such.
  Route B tests the base model's IL3, not a candidate's.

## Prior (written now, before any counted run)
Spent seeds 0-4 gave a base mean of +.214 (sd .024 over seeds); the threshold is +.04. P(IL3 CREDITED) .95; the
residual is a world-draw spread wider than the five spent seeds showed, or a route A base that differs from
`ov1b-base` in the IL harness.

## What the reviewer checks (paste these inputs into the brief; do not point at the ledgers, PROCESS 36)
1. The rule and threshold above against wording ("a registration credits IL3 when the 5-seed mean of the fixed
   statistic is above +.04").
2. `il3_credit.py` and the `HARNESS_IL3Q` block in `patterns.il_interleaving`: the split, the tie rule, the refusal of
   spent seeds (below 82) and of `out/sealed/`.
3. That the chosen seeds are unspent and reserved, and that no output for them exists before the run.
4. The rig 3 result (README section) and its verdict line.

## Route chosen, seeds and run (filled 6 Nov 2026, before any counted run; claude/unspecified)
- **Route B.** Route A has no host yet: the only drafted registration that runs `ov1b-base` on fresh seeds (the S
  pre-stage, seeds 82-86) is unreviewed and unreserved, and waiting on it would leave the blocker behind a run (PROCESS
  37). Route B costs five truncated runs of about 50 s each.
- **Seeds 87, 88, 89, 90, 91**, reserved for IL3 alone in a working note not in this repository's seeds line in the commit that adds this section
  (82-86 left to the S pre-stage; 77-81 to the bundle pre-flight). No output for any of them exists in `out/` or
  `traces/` at reservation.
- **Arm.** `TAG=il3c-base`, `OVERRIDE=patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1,
  patterns.HARNESS_P8REL=1,patterns.HARNESS_IAFM=1,patterns.HARNESS_OCCRT=1,patterns.HARNESS_IAFM_EXACT=1,
  patterns.HARNESS_IL3Q=1` (`preflight2.SIM_HARNESS`, the `ov1b-base` harness flags, plus the IL3 flag), inert null off.
  Driver `traces/il3_counted.py` (the rig 3 driver with mode and output directory fixed in code; it refuses any other
  seed, tag or flag string and any seed whose output exists). These seeds are spent for IL1 and IL3 only; the truncated
  run stubs every pattern before `il_interleaving` and stops after it.
- **Sealed (PROCESS 38).** Runs go to the shared pool with `--sealed il3-counted`; outputs land under
  `out/sealed/il3-counted/` and are read only by `python3 il3_credit.py --sealed il3-counted`, which opens the directory
  only when `reviews/2026-11-06-il3-counted-REVIEW.md` holds exactly one verdict line reading `Verdict: APPROVED` (or
  `Verdict: APPROVED WITH CONDITIONS`, with the standalone conditions-met line of the section below), and scores once
  (two steps, review condition 4: see the section below). If the review changes the
  simulation (arm, flags, driver, seeds), the sealed runs are discarded unread and rerun on newly reserved seeds; if it
  changes only reading rules, they stand.
- **Printed beside the verdict, deciding nothing:** the old sign rule per seed (`IL3_high > IL3_low`) and the old
  median-split D (`IL3_high - IL3_low`) per seed. (The chess - typing contrast named above is not in the truncated
  record and is dropped.)

## Review and conditions (review: reviews/2026-11-06-il3-counted-REVIEW.md, APPROVED WITH CONDITIONS, 9 conditions)
None changes the arm, flags, driver or seeds, so the sealed runs stand (the reviewer says so; they are reading rules).
1. **Gate line.** `il3_credit.approved()` now needs a line equal to the conditions-met string with nothing else on it;
   the Sealed paragraph above no longer contains the string.
2. **Credit only from the sealed path.** `verdict()` prints CREDITED / NOT CREDITED only when `score_sealed()` passes
   the registered arm; every other call prints "IL3 WOULD (NOT) CREDIT (not a registered counted run, no credit)", with
   no spent/unspent split (findings 2 and 7; `FIRST_UNSPENT` removed). Checked: `--rig` now prints that line for both
   spent-seed rows.
3. **Verdict names what was tested.** The counted verdict strings are now: "IL3 CREDITED (base model il3c-base,
   route B truncated run): 5-seed mean IL3q_D <m> > +0.04 (decided on the unrounded mean) on seeds 87,88,89,90,91" or
   "IL3 NOT CREDITED (base model il3c-base, route B truncated run): 5-seed mean IL3q_D <m> <= +0.04 (decided on
   the unrounded mean) on seeds 87,88,89,90,91" or "IL3 NOT SCORED: ...". After (below) is reworded.
4. **Opened once, on record before parsing.** Step 1 (`il3_credit.py --sealed il3-counted`) writes
   `out/il3-counted-OPENED.json` (approval reason, time, SHA-256 of each file's bytes; nothing parsed) and refuses if it
   or the result exists; it is committed and pushed. Step 2 (`--score`) refuses unless the marker is committed and
   unchanged, the hashes still match and no result exists; it writes `out/il3-counted-RESULT.json` as "reading" before
   parsing, so a crash leaves a record and refuses a second reading; the result is committed at once. Tested on
   synthetic files in a scratch repository (refusals in the wrong order, one scoring, second scoring refused).
5. **Side keys.** `IL3_high` and `IL3_low` are in `traces/il3_harness_fix.IL_KEYS` (the six: IL1_d1, IL1_d30,
   IL1_prac_blocked, IL1_prac_interleaved, IL3_high, IL3_low); they are read with `.get` and print "absent" if missing,
   and any read error becomes a recorded "IL3 NOT SCORED".
6. **Undefined message.** "IL3q_D undefined on seed(s) <s> (a tie in similarity at a position, an empty group or zero
   variance)". Ties are tested with exact float equality; a near-tie is scored as it falls.
7. **Matched null.** The +.04 (step 4 of traces/il3_harness_fix.md: .95 point of the 5-seed mean of the within-q
   statistic, 20,000 exact regroupings per null seed, conditional on spent seeds 0-4) came from the same truncated
   driver (`il3_harness_fix.install()`/`run()`, same stubs, stop after `il_interleaving`), mode inert, full size, with
   the `base-f1` flags. The counted arm uses the `ov1b-base` flags plus `HARNESS_IL3Q`; rig 3 R2 showed those flags give
   IL keys and per-component dumps identical to the screen's on every null and base seed (the extra flag
   `HARNESS_IAFM_EXACT` does not reach `il_interleaving`), so the null is the same pipeline. Same statistic, same
   5-seed mean. Matched: scored.
8. **Provenance.** Produced in an earlier commit (pool jobs
   20261106T192117-whole-model-0000..0004, exit 0, outputs-only in an earlier commit,
   on a working branch). SHA-256 at production and now, identical:
   `patterns.py` dd0c82f46f6aac75f11f629c47d8f516b6d2bd7109e21ec67a7c197c879a2bab, `traces/il3_harness_fix.py`
   c5fcc5c01c73df61861514b8c9fd029cd77d43db1d169e4a2a03b9519d1e550c, `traces/il3_counted.py`
   02959cf98ffbf8ab91ff60c2db4e87277f9a8af2d3bbd9a8a2b28e874a2f3def; `il3_credit.py` (reading code, changed by these
   conditions) 8c3a84acf4eea4c1f164fd74e1515aed3cf3582bbed591ace3d4b329d3245792. Pool logs for the five jobs sit under
   the sealed directory and are 0 bytes each; the queue's done records carry metadata only (no statistic key). The five
   output files were copied byte for byte out of those commits (`git show`, unparsed) into `out/il3-counted/`, where
   the scorer reads them, so no `out/sealed/` directory is opened in this checkout.
9. **Rounding.** The mean prints to 4 decimals with "(decided on the unrounded mean)".

All review conditions met: yes

## After
On "IL3 CREDITED": the base model's IL3 (il3c-base, route B truncated run) is credited under, and the item
il3-null moves to APPLIED (the harness fix is applied; its counted test passed). This credits the base model only: a
candidate registration still scores IL3 on its own counted seeds with the flag on. On "IL3 NOT CREDITED": IL3 is
failing on the base, and the miss goes to triage with a fresh-eyes level 1-4 audit first (PROCESS 28).
