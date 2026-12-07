# Whole-model study record: versions v0 to v7k and the studies after them

> Moved here from README.md on 10 Nov 2026 (repository cleanup); section titles unchanged, so a citation of a README
> section resolves here. The current state is not in this file: start at [OVERVIEW.md](OVERVIEW.md) and a working note not in this repository.

## Phase 1: induction (the original title)

**Asked.** Can the whole learner model (every equation of the maintainer's specification of
the learner model, in one simulator) reproduce twelve known patterns at several scales at once? This is
pattern-oriented modelling (Grimm et al. 2005, https://doi.org/10.1126/science.1116681): a model that
fails a pattern is wrong somewhere, and the failure points to where, before any study is run. The
patterns, bands and verdict strings were committed before the first run (`PREREGISTRATION.md`,
 in an earlier commit). No corpus is read.

**Files.** `world.py` (the model, current version), `patterns.py` (the twelve checks),
`diagnostics.py` (checks on whether two failures are harness artefacts), `versions/` (earlier model
and harness), `out/` (one JSON per version and seed, run logs, diagnostics).

    python3 patterns.py --seed 0      # about 4 min in v5c; 1,500 learners, two school years, about 7M answers

## What came back

| Version | Seed 0 | Seed 1 | Built-in checks |
|---|---|---|---|
| v0 | REPRODUCES 3 OF 10 | REPRODUCES 4 OF 10 | PLUMBING FAILED (testing effect) |
| v1 | REPRODUCES 4 OF 10 | REPRODUCES 4 OF 10 | OK / FAILED |
| v2 | REPRODUCES 4 OF 10 | REPRODUCES 5 OF 10 | PLUMBING FAILED (testing effect) |
| v3 | REPRODUCES 4 OF 10 | REPRODUCES 4 OF 10 | PLUMBING FAILED (testing effect) |
| v4 | REPRODUCES 6 OF 10 | REPRODUCES 5 OF 10 | FAILED / OK (testing effect); SUMMER LOSS NOT REPRODUCED |
| v5a | 3 OF 10; V5A 1 OF 5 | 3 OF 10; V5A 1 OF 5 | PLUMBING FAILED; SUMMER LOSS NOT REPRODUCED |
| v5a2 | 4 OF 10; V5A 1 OF 5 | 4 OF 10; V5A 1 OF 5 | PLUMBING FAILED; SUMMER LOSS NOT REPRODUCED |
| v5b | 2 OF 10; V5B 1 OF 6 | 2 OF 10; V5B 0 OF 6 | FAILED / OK |
| v5b2 | 3 OF 10; V5B 0 OF 6 | 2 OF 10; V5B 1 OF 6 | PLUMBING OK; SUMMER LOSS NOT REPRODUCED |
| v5c | 4 OF 10; V5B 3 OF 6; V5C 2 OF 6 | 3 OF 10; V5B 3 OF 6; V5C 3 OF 6 | PLUMBING OK (after a harness fix to P9); SUMMER LOSS NOT REPRODUCED |
| v5c2 | 4 OF 10; V5C 1 OF 6 | 4 OF 10; V5C 2 OF 6 | OK / FAILED (P9 .18); SUMMER LOSS NOT REPRODUCED |
| v5c3 | 4 OF 10; V5C 1 OF 6 | 4 OF 10; V5C 1 OF 6 | OK / FAILED (P9 .18); SUMMER LOSS NOT REPRODUCED |
| v5d | 2 OF 10; V5B 3 OF 6; V5D 3 OF 5 | 3 OF 10; V5B 4 OF 6; V5D 1 OF 5 | PLUMBING OK; A1 OK; SUMMER LOSS NOT REPRODUCED |
| v6a | 3 OF 10; V6A 2 OF 10 | 2 OF 10; V6A 3 OF 10 | PLUMBING OK; SUMMER LOSS NOT REPRODUCED |
| v6a2 | 3 OF 10; V6A 4 OF 10 | 2 OF 10; V6A 5 OF 10 | FAILED (P9 .17) / OK; SUMMER LOSS NOT REPRODUCED |
| v6b | 3 OF 10; V6A 4 OF 10; V6B 4 OF 7 | 2 OF 10; V6A 6 OF 10; V6B 3 OF 7 | FAILED (P9 .17) / OK; AT1 FAILED; SUMMER LOSS NOT REPRODUCED / REPRODUCED (.195) |
| v6c | 2 OF 10; V6C 1 OF 4 | 2 OF 10; V6C 1 OF 4 | OK / FAILED; SUMMER LOSS NOT REPRODUCED |
| v6c2 | 3 OF 10; V6C 1 OF 4 | 3 OF 10; V6C 1 OF 4 | PLUMBING OK; SUMMER LOSS NOT REPRODUCED |
| v6d (year identical to v6c2) | V6D 2 OF 4 | V6D 1 OF 4 | as v6c2 |
| v7a rivals A, B, C; v7a2 (base unchanged: v6d) | see v7a section | | |
| v7b, v7b2 (adolescence; `adolescence.py`) | V7B 1 OF 5 | V7B 1 OF 5 | — |
| v7c | 3 OF 10; V7C 0 OF 4 | 4 OF 10; V7C 0 OF 4 | FAILED (P9) / OK; HC1 OK |
| v7d | 2 OF 10; V7D 0 OF 4 | 3 OF 10; V7D 1 OF 4 | FAILED (P9); SUMMER LOSS .33 |
| v7e | 2 OF 10; V7E 0 OF 3 | 3 OF 10; V7E 1 OF 3 | FAILED / OK; SUMMER LOSS .32–.33 |
| v7f | 3 OF 10; V7F 1 OF 3 | 3 OF 10; V7F 3 OF 3 | OK / FAILED; **SUMMER LOSS REPRODUCED (.055–.057)** |
| v7g | V7G 1 OF 2 | V7G 1 OF 2 | summer loss .05–.06 |
| v7h | 3 OF 10; V7H 0 OF 5 | 3 OF 10; V7H 2 OF 5 | summer loss .19–.21 |
| v7i (two stores) | 1 OF 10; V7I 0 OF 5 | 2 OF 10; V7I 1 OF 5 | summer loss .20–.21; not kept |
| v7j (current; two stores off from here) | V7J 2 OF 3 | V7J 2 OF 3 | |
| v7k (item memory with feedback; fact paradigms) | SP1f shape right, optimum 3 days | same | |

v2, both seeds:

| Pattern | Statistic (seed 0 / seed 1) | Band | Result |
|---|---|---|---|
| P1 general level carries coupling's gain on new components | share 1.01 / 1.01; gain 0.090 / 0.088 nats | 0.85–1.05; 0.02–0.10 | pass |
| P2 achievement correlates, self-concepts barely | .62 / .67; −.17 / −.02 | .55–.80; −.05–.25 | seed 1 only |
| P3 no far transfer | d = .02 / −.05 at 10 weeks (−.01 / −.02 at 26) | \|d\| ≤ .10 | pass |
| P4 expertise reversal | novices −.04 / .00; experts −.04 / −.10 | .20–.90; −.80 to −.10 | fail (see below) |
| P5 person × task large in rich tasks, small in items | rich .13 / .13; items .071 / .070 | .45–.85; .02–.12 | fail on rich tasks |
| P6 support (built in) | .65 / .65 | .20–1.20 | pass |
| P7 item memory fades, domain level persists | item ratio .28 / .32; level ratio 1.10 / 1.11 | ≤ .20; .55–.85 | fail |
| P8 prior knowledge predicts attainment, not gains | .76 / .74; −.07 / −.20 | .40–.70; −.25–.10 | fail (too stable) |
| P9 testing effect (built in) | −.21 / −.02 | .20–.90 | fail |
| P10 spurt and rising variability at a transition | spurt .034 / .038; ratio .97 / .97 | > .05; ≥ 1.15 | fail |
| P11 between ≠ within | ratio 5.0 / 5.1 | opposite signs or ≥ 3 | pass |
| P12 variance shares depend on design | quiz: learner .16 > item .01; self-paced: item .23 > learner .12 | as stated | pass |

## Flight readiness in three words, one source of truth (flight.yaml revision 8, 6 Nov)

Asked (David, 6 Nov): the pages disagreed on how many subsystems were ready and how many blockers there were, the
theory doc carried a progress update, and "0 of N ready" read as "cannot fly" while flights were being flown.
Cause: `flight_readiness.py` took the next flight as the first not `flown`, so after flight 1 failed the views
showed flight 2 (0 of 9 ready, 30 "blockers") while flight 1's re-flight was the real next flight; "ready" counted only
subsystems with no open item, so a subsystem cleared to fly flagged read as not ready; and one "blockers" count mixed
items that hold a flight back with gaps it flies with disclosed.
Came back: flight status is planned | flown-failed | flown-passed, and the next flight is the first not flown-passed
(flight 1's re-flight on Algebra I 2006-07 half A, `reflight_split.py`, with the bundle).
Each needed subsystem is READY, CLEARED-FLAGGED or BLOCKING (PLAYBOOK §5d, "Readiness words"); the flight CAN FLY or is
BLOCKED BY <n>; open items are blocking items or flagged gaps. The dashboard Overview is the only view with readiness
numbers; the model page points to it, the theory doc carries none, the daily line is `flight_readiness.py --headline`,
and `flight_readiness.py --views` (run by `refresh.py --check`) fails when any view disagrees. Disclosed: of flight 1's
9 flagged gaps, 2 sit on mechanisms no accepted flag names (`il3-null` on discrimination, `observation-model` on
observation-measurement); they count as flagged gaps because their subsystem flies flagged (the rule as instructed),
and `on_accepted_flag` in the flight dataset marks them.

## Chunking flies flagged: spread report and spurt-size trace (rule, 6 Nov, before any run)

Blocker `chunking-isolation` and the rig-1 action "rerun chunking's isolation test until it passes at C2". Level 1
(target) is settled: B07's two targets are hazy, so no B07 pass can count, and sends chunking down the
route as the flagged uncertainty `untested-chunking` (traces/chunking_B07_audit.md). No parameter, form or theory
step is taken here, and nothing is tuned toward P10. Simulator only, spent seeds 0 and 1; no corpus is read.

**1. Spread report (the rule unchanged, traces/windtunnel_rig1.md "Revision 4").** Null `DISC_H0=0.0`
(consolidate.py's `no_chunks` ablation: no chunk is ever discovered). patterns.py at N = 1,500, spent seeds 0 and 1,
under the null (TAG `utn-chunking`) and at base defaults (TAG `utn-base6nov`): the base is re-run because world.py has
moved since the 4 Nov rig-1 base the other 13 reports used, so the pair is same-code. For proxy k (LF_rt, LC_rho,
P5_item_repeat, IL1_d1): delta = mean over seeds of (null - base); SE = per_seed_sd (targets.yaml mc_se) x sqrt(1);
**DEPENDS** when |delta| > 2 SE, else **holds**; a failed run or NaN is DEPENDS. Output
traces/untested_spread/chunking.json (traces/untested_spread.py, chunking added to its null list). Then flight.yaml
carries `untested-chunking` (fly_flagged on flight 1, a flagged_uncertainties entry, decision) and the item
moves TRIAGED -> APPLIED. Priors: P(DEPENDS) LF_rt [sealed] (the chunked route answers at RT_CHUNK), LC_rho [sealed],
P5_item_repeat [sealed], IL1_d1 [sealed]; P(at least one DEPENDS) [sealed].

**2. Spurt-size trace (the audit's open level-3 check).** traces/chunk_spurt_trace.py, seed 0, N = 1,500, base
defaults: on P10's own events and windows it measures n (composite attempts per 10-day window), the route share before
and after (dr = mean r_a - r_b), the chunked-minus-worked accuracy gap g (pooled over both windows), and the remainder
spurt - dr g. Verdict strings (several may apply): **G SMALLER THAN ASSUMED** if g <= .25; **ROUTE SHARE MOVES LESS
THAN CLOSED FORM** if dr < .5 x .03(n_bar + 1); **NEITHER: SIZE UNEXPLAINED** if neither (a level-3 finding to report);
**ROUTE TERM DOES NOT CARRY THE SPURT** if |spurt - dr g| > [sealed]. The trace's P10_spurt is compared with the base run's
seed 0 value; if they differ, the trace's world is not patterns.py's and the result is labelled NOT COMPARABLE. Priors:
G SMALLER .60 (a new route starts at PROF0 = .60 of the components' level); ROUTE SHARE SHORT .40; NEITHER .15;
ROUTE TERM DOES NOT CARRY .30. Whatever it reads, it changes no verdict on P10 (hazy, report-only) and licenses no
tuning; it closes or reopens the audit's level-3 note.

Compute: one local core (four runs of about 10-13 min plus the trace); no rented machine.

**Result (6 Nov, 14:58 UTC; code at an earlier commit).** Runs took about 4 min each (0.3 core-hours in all).
[sealed] *Spread:* every proxy **holds**. LF_rt [sealed] (z [sealed]), LC_rho [sealed] (z [sealed]), P5_item_repeat [sealed] (z [sealed]), IL1_d1
   +.027 (z +.3); the null has no formation events (P10 NaN), and the base reproduces base-f1's seed-0 P10_spurt
   .012537 exactly. Prior P(any DEPENDS) was .50. flight.yaml revision 7 carries `untested-chunking`; item
   chunking-isolation -> APPLIED; flight 1's blockers 11 -> 9 (`flight_readiness.py`).
[sealed] *Trace:* **NOT COMPARABLE** by the rule (the trace's P10_spurt [sealed] against the base's [sealed]: its loop draws
   differently from patterns.py's), so it is read only as a description of the mechanism. Verdict strings **G
   SMALLER THAN ASSUMED; ROUTE TERM DOES NOT CARRY THE SPURT**. Over 2,889 events (n_bar 7.5 attempts per window) the
   route share rises .353 -> .600 (dr .247), as the closed form says (.255): takeover arithmetic is right. But the
   chunked route is no more accurate than the worked one (g -.002 pooled; -.032 before formation, +.016 after, as
   proficiency rises from PROF0), so the route term is -.0006 of a .015 spurt. The P10 "spurt" is ordinary
   within-route learning across the 20 days, not chunking; the audit's g .42 does not hold on this base. In this model
   a chunk changes speed and load, not accuracy, so no accuracy-spurt target can test it; a practice-to-automation
   (RT) curve can. Out: out/audit/chunk-spurt-trace-s0.json.

## IL3: the staged within-position split (item il3-null)

**Registered 6 Nov 2026 (claude/unspecified, blocker owner), before any run below.** Code: `patterns.HARNESS_IL3Q`
(default 0; 1 adds `IL3q_high`, `IL3q_low`, `IL3q_D` beside `IL3_high`/`IL3_low`, from values `il_interleaving` already
holds, so no stream moves), `il3_credit.py` (as a registration-level scorer: credit when the 5-seed mean of
`IL3q_D` is above +.04, only on seeds 82 and up, never from `out/sealed/`), driver `traces/il3_rig3.py` (reuses
`traces/il3_harness_fix.py` unchanged). Spent seeds 0-4 only, one local core; nothing is counted and IL3 is not credited.
score.py is pinned (bundle pre-flight) and is not edited: the per-run sign check stays as it is; rule is a
5-seed mean, which only a registration can score.

**Asked.** Does the coded within-position split reproduce the screen of `traces/il3_harness_fix.md` exactly, move
nothing else in a full run, and give rule a null it fails and a base it passes, on the current base
(`ov1b-base`: the deciding harnesses plus the exact iAFM fit)? This is the rig 3 gate a harness fix passes before it is
STAGED (PLAYBOOK 5e); the counted run is a later registration's.

**Runs.** (a) Full runs, seed 0, `ov1b-base` flags, this machine: flag off and flag on (`full-off`, `full-on`).
(b) Truncated driver runs, seeds 0-4, `ov1b-base` flags plus `patterns.HARNESS_IL3Q=1`: `IL3_NULL=off` (`off-b`) and
`IL3_NULL=inert` (`inert-b`, the inert-similarity null of `traces/il3_inert_null.md`, unchanged). (c) The same, off,
with the bundle candidate's switches (`preflight2.SIM_SWITCHES`; `off-pf2`), reported only. Outputs in
`traces/il3_rig3/`; report `python3 il3_credit.py --rig`.

**Rule (written now).**
- **R1 code.** `full-on` has exactly the keys of `full-off` plus the three `IL3q_*` keys; every other statistic and
  every top-level field (verdict strings) equal exactly (NaN equals NaN; `ES1_by_third`/`ES1_gap_thirds` printed if
  they differ, never decisive, as in rent.py's self-check); the three keys finite; and `full-on`'s `IL3q_*` equal
  `off-b` seed 0's exactly.
- **R2 reproduction.** On every seed and mode of (b): the six IL keys and the per-component dump equal the stored
  screen dumps (`traces/il3_harness_fix/il3fix-{off,inert}-seed*.json`; `ov1b-base`'s IL keys equal `base-f1`'s), and
  the coded `IL3q_high`/`IL3q_low` equal the screen's `split_within_q` recomputation exactly; `IL3q_D` = high - low.
- **R3 rule.** on `off-b` (mean > +.04) and on `inert-b` (mean <= +.04), read as counterfactuals (spent seeds).
- **R4** (deciding nothing): on `off-pf2`.

**Verdict strings (written now), first failing clause wins:**
- R1 fails: "HARNESS_IL3Q CODE CHECK FAILED: not staged; the code is fixed and the check re-run."
- R2 fails: "HARNESS_IL3Q DOES NOT REPRODUCE THE SCREEN: not staged; the code or the driver is wrong."
- inert null clears +.04: "RULE PASSES THE INERT NULL ON SPENT SEEDS: the rule does not separate here; not
  staged; back to David (rule structure)."
- base at or below +.04: "BASE BELOW ON SPENT SEEDS: HARNESS_IL3Q staged as a harness; IL3 is expected to fail
  its counted test; reported."
- otherwise: "IL3 STAGED (rig 3, spent seeds 0-4): HARNESS_IL3Q reproduces the screened within-position split
  exactly, moves no other statistic, the base clears +.04 and the inert null does not. Not credited: credit
  only from a reviewed registration on unspent seeds."

**Priors (before any run).** R1 passes .95 (risk: a key-order or verdict-string side effect); R2 passes .92 (risk: the
pairing of chess and typing components by position, or nanmean against mean on a learner with no item on a
component); given both, base > +.04 .99 (the screen read +.214 on these seeds) and null <= +.04 .97 (screen -.027).
Overall P(STAGED) .85. R4: P(pf2 mean > +.04) .80 (pf2's IL3 values differ from the base's; its split was never read).
Run reason (PROCESS 34(2), R3's priors above .9): R3 is not information about IL3; it is the check that the coded rule,
not the screen's analysis code, reads what the screen read, before any counted seed is spent on it.

**After this gate.** STAGED, not APPLIED: IL3 is credited only by a registration on unspent seeds that (i) runs its base
arm with `patterns.HARNESS_IL3Q=1`, (ii) names five unspent seeds (82+, reserved in a working note not in this repository), (iii) scores IL3 with
`il3_credit.py` beside the old sign rule, and (iv) is independently reviewed. Cheapest route: add the flag to
the next registration that already runs the base on fresh seeds (it adds three keys and no draw).

**Result (written after the runs; nothing above is edited).** Rule, verdicts, priors and code committed before any
run (swept unchanged into other sessions' in an earlier commit, 6 Nov 14:3x UTC). Runs 6 Nov 14:39-15:18
UTC, one local core, no droplet ($0): 15 truncated runs and 2 full runs (699 s each), no traceback; report
`traces/il3_rig3/report.txt`.
- **R1 PASS.** `full-on` has `full-off`'s 448 statistics plus exactly `IL3q_D`, `IL3q_high`, `IL3q_low`; 0 differ
  (fragile pair included); verdict strings identical; its `IL3q_*` equal the truncated run's. (Printed only: this
  machine's `full-off` differs from the stored rented `ov1b-base` seed 0 on 129 of 448 statistics, as `ov1bloc-base`
  already did: machine rounding, which is why R1 compares runs on one machine.)
- **R2 PASS.** On all 10 truncated runs the IL keys and dumps equal the screen's, and the coded split equals the
  screen's recomputation exactly: base `IL3q_D` +.190, +.255, +.204, +.212, +.209; null +.021, -.112, +.007, +.006,
  -.056.
- **R3.** Base 5-seed mean +.214 > +.04 (would credit; spent, not credited); inert null -.027 <= +.04 (fails the rule).
- **R4** (deciding nothing). pf2 arm +.224, +.273, +.335, +.314, +.297, mean +.289 (old median-split D +.085 to
  +.335).

**VERDICT (pre-stated string): "IL3 STAGED (rig 3, spent seeds 0-4): HARNESS_IL3Q reproduces the screened
within-position split exactly, moves no other statistic, the base clears +.04 and the inert null does not. Not
credited: credit only from a reviewed registration on unspent seeds."** Prior P(STAGED) .85; outcome STAGED; R4 prior
.80, outcome above. Counted registration drafted, not reviewed: `reviews/2026-11-06-il3-counted-registration.md`.

**Counted run (6 Nov 2026, after the result above; nothing above is edited).** Route B, seeds 87-91 reserved in
a working note not in this repository, truncated base `il3c-base` (`ov1b-base` flags + `patterns.HARNESS_IL3Q=1`), computed sealed on the pool
(5 jobs, about 2 min each, an already-running worker), independent review APPROVED WITH CONDITIONS (9, all met before
opening: reviews/2026-11-06-il3-counted-REVIEW.md), opened with a committed hash marker and scored once:
**"IL3 CREDITED (base model il3c-base, route B truncated run): 5-seed mean IL3q_D +0.2061 > +0.04 (decided on
the unrounded mean) on seeds 87,88,89,90,91"** (per seed +.030, +.086, +.387, +.448, +.081; old sign rule 5/5). Prior
P(CREDITED) .95; outcome CREDITED. The spread across fresh worlds (sd about .19) is far wider than spent seeds 0-4
showed (.024), the residual the prior named; one seed alone is under +.04. Credits the base model only.

## v7w3: a self-concept module that replicates, not adopted

**Background.** Two drafts that tried to fix P2 directly were withdrawn after review. With two free
quantities against two correlations, P2 can only calibrate the self-concept module, not test it.
Review K14 supplied tests that a calibration of P2 cannot reach:
- dimensional comparison (DC);
- big-fish-little-pond (BF);
- reciprocal effects (RE);
- development (DV).

The current module fails every one: comparisons too strong (near +.48, far −.40), purely class-relative
(BF2 −.91), too stable (RE4 .77).

**Exploration.** Five rounds on seed 0 (28 settings) found a structure that meets all of them in year 1:
- a frame half class-relative, half cohort-relative;
- a weaker far contrast and no near assimilation;
- a residual that is part general, part broad-group (maths/science, verbal/history; Shavelson's
  hierarchy) and part domain-specific, drifting over about 24 weeks;
- the whole update scaled, so value keeps its spread.

**Replication and adoption.** Registered as a calibration step, with predictions written down first:
- **Replication.** On four new seeds, 10 of 11 rows hold (one misses by .002), where the null fails all
  11. All 9 predictions held.
- **Not adopted.** Summer loss (P13), which sits at the top edge of its band in the base, moved from .18
  to .20 and failed on 3 of 5 seeds. The registered no-harm rule decides.
- **Next.** P13's level (about twice the real value) needs its own fix, and RE2 (.14, band .03–.13) points
  to the value → learning route.

## Consolidation: what each mechanism carries, and which patterns can tell them apart

The base (v7k) ran on five seeds and each of 18 mechanisms was removed in turn on two seeds
(`consolidate.py`; reports in `out/consolidate/`). The rules were registered before any run.

- **Most mechanisms carry nothing on their own.** Removing attribution loses four carried patterns
  (AT3, AT4, PS4, summer loss). Spacing and mutualism each carry summer loss; discrimination carries
  IL3; transfer span carries TG. Removing most other mechanisms loses no carried pattern on both seeds.
- **Nothing is pruned**, because every candidate was added for a registered pattern. But task-class
  knowledge now *opposes* P5, the pattern it was built for: P5 passes only without it.
  *(2 Nov: its weekly growth is removed, S1; task-class knowledge is fixed at entry; P5 carried, not credited.)*
- **The spacing rules on equal seeds.**
  - The registered sign test does not separate them (v7f ahead on 11 of 15 differing patterns,
    p = .118), so v7h stays by default.
  - Over 58 patterns, v7h scores 116 passes against 113 with no spacing at all. It earns its place
    through summer loss alone.
- **Few patterns are diagnostic.** Only 3 of 58 are moved by specific removals beyond what two seeds
  give by chance. Eight carried patterns pass whatever is removed: consistent with the model, but no
  evidence for any of its parts. 19 fail whatever is removed, including five of the original ten.
  - Those 19 are the map for what comes next: they need something the model does not have.
  - A count of "patterns reproduced" overstates the evidence. Later comparisons should weight
    patterns by how diagnostic they are.

## v7p–v7p5: judgements of learning, and recall that persists (`srl.py`)

This is the first step of self-regulated learning (review K8). It builds judgements of learning before
any choice reads them, on the fact harness, so `world.py` stays frozen during consolidation. Five
versions were registered; the first four missed.

- **The cause was item memory, not judgement.** Each recall attempt was a fresh coin flip. An item missed
  on one test came back minutes later about 20% of the time (Estes' RTT design gives about 9%). A
  delayed judgement, which rests on a covert attempt to recall, could then predict the later test no
  better than one test predicts the next: delayed gamma never passed .78 in a 300-draw fit.
- **v7p5 follows ACT-R.** Most of the noise in recall is a per-item state that persists for about a day,
  and each attempt adds only a little fresh noise (S_RET ≈ 0.3). A study re-encodes: the item keeps
  the better of its old state and a fresh draw, which gives learning curves within a session.
- **Fitted, then tested out of sample.** The seven parameters of the judgement layer were fitted on one
  seed. On two further seeds:
  - recall consistency is .85/.10–.12 (target .71/.09);
  - delayed judgements resolve far better than immediate ones (.74–.75 against .43–.47);
  - judgements are slightly overconfident on the first study cycle (+.06) and underconfident on the
    second (−.07 to −.08), as Koriat found.
- **What fails.** The quartile plot (weak learners judge themselves at about the 48th percentile, not
  the 61st) and the Glejser test (errors grow as ability falls, β ≈ −.3). Kruger & Dunning's low
  scorers do not know which answers are wrong, and the fact harness has no confidently wrong answers.
  Both patterns move to the main model, which has misconceptions and lures.
- `world.judged()`, whose monitoring accuracy rises with level, tracks scores far too closely (r .96)
  and fails the Glejser test (β .15–.48).

The fact patterns under the new noise: Rowland's moderator without feedback and Kornell's
attempt-before-answer effect (KF1) appear on some seeds. RM1 passes on all three. The spacing
ridgeline (SP2) is still flat.

## v7m–v7n: what a successful retrieval adds

| Pattern | v7l | v7m (study floor on successes) | v7n (base benefit of retrieving, RET0 = .5) | Band |
|---|---|---|---|---|
| TR1 testing − restudy, d: no feedback ≤ .5 success; > .75; feedback ≤ .5 | .15; .06; .16 | identical | .44; 1.03; .45 | −.15–.20; .30–.90; .40–1.30 |
| RM1 recall − MC practice with feedback | −.09 | identical | −.05 | ≤ .30 (**pass**) |
| SP2 best gap; ratio to no gap | 14; 1.33 | identical | 14; 1.01 | 7–21; ≥ 1.5 |
| KF1 related; unrelated | +.017; +.011 | identical | identical | +.03–.20; ≈ 0 |

- **v7m's floor never binds.** For existing memory, a success always grows stability more than a
  study, so the floor changes nothing. The flat testing effect came from somewhere else: right after
  study, recall succeeds about 98% of the time, and both arms gain almost nothing when the gain
  scales with 1 − p.
- **A base benefit of retrieving gives Rowland's direction but erases the spacing ridgeline.**
  - With RET0, the testing effect grows with initial success, as Rowland found, though too large.
  - The benefit is the same at every gap, so the advantage of the best gap disappears (1.01).
  - One growth rule cannot carry both findings. Spacing needs the value of a review to depend on
    how much has decayed since the last one, whether or not the review succeeds, as in ACT-R's
    spacing model (Pavlik & Anderson 2005) and Mozer et al.'s multiscale model (2009).
  - Success should then change what is learned, not when.
  - That is a different shape of rule, and the next thing to try for item memory, rather than
    further constants.

## v7l: item memory after review K7 (`facts.py`)

Review K7 found that v7k's feedback rule made a failed attempt worth more than a success, and
that the fact harness had no differences between learners, which inflated every d. v7l (registered
first) replaces the rule:
- a failure followed by the answer is a study boosted by relatedness, capped at a success;
- multiple-choice learning depends on whether the answer was recalled or recognised.

It also adds learner differences and Cepeda's train-to-criterion first session. Until the
consolidation pass ends, the rules live in `facts.py`, outside `world.py`.

| Pattern | Seed 0 (seed 1 the same verdict) | Band | Result |
|---|---|---|---|
| RM1 recall − MC practice with feedback, d (recall success .35–.60) | −.09 | \|d\| ≤ .30 | **pass** (v7k harness: 1.6–1.9) |
| SP2 best gap for 70-day retention; best ÷ no gap | 14 days; 1.33 | 7–21; ≥ 1.5 | fail on size; the gap is right |
| TR1 testing − restudy, d: no feedback at success ≤ .5; > .75; feedback at ≤ .5 | .15; .06; .16 | −.15 to .20; .30–.90; .40–1.30 | fail |
| KF1 attempt-then-answer − study: related; unrelated | +.017; +.011 | +.03 to +.20; ≈ 0 | fail |

- **Recall and recognition practice are equal once feedback is right.** v7k's artefact (d 1.6–1.9)
  came from two things: a failure-with-feedback rule worth five studies, and a harness with no
  learner differences. With the rules K7 proposes, recall and MC practice with feedback come out
  equal, as Smith & Karpicke found pooled over their experiments.
- **The spacing ridgeline's peak is right, its height is not.** The best gap for 70-day retention is
  14 days (real ≈ 12), but it beats no gap by 1.33 times, where Cepeda found about 2.
- **Desirable difficulty and Rowland's moderator conflict.**
  - The item-memory rule (from FSRS) makes an easy successful retrieval teach little.
  - Rowland's meta-analysis finds the testing effect largest when initial retrieval mostly succeeds
    (g .56 against .03).
  - The two are reconcilable only if failures, not easy successes, are what costs: without
    feedback, a failed test gives nothing, while restudy always gives something. The rule needs
    a floor for easy successes, at least a study's worth.
- **Errorful generation is too small to see** at π = .35. K7's range is .2–.5. This waits on the
  floor fix above, since both move the same comparison.

## EE: the model against the programme's own Eedi results

Three results from this programme's Eedi study (the difficulty-sources study, M2–M4) were
registered as patterns and measured on the v7k base at year end. Every learner answered every
multiple-choice trap item, with no learning.

| Pattern | Seed 0 / 1 | Eedi | Result |
|---|---|---|---|
| EE1 popular wrong option chosen, by ability decile (bottom → top) | .72 → .18 / .74 → .18; top ÷ bottom .25 / .24 | .27 → .04 | **pass** in shape; levels 2.7× too high |
| EE2 systematic share S by third | .61, .64, .71 / .63, .63, .71 | .30, .48, .61 | fail |
| EE3 centred confidence: right; popular-option errors; other errors | +3.8, −1.6, −1.8 / +3.5, −1.5, −1.7 | +4.2, −4.2, −9.7 | **pass** on order; the gap between error kinds is 0.2 points against 5.5 |
| C4S (practice logs) bottom; top | .33 / .31; .56 / .57 | .30; .61 | pass |

- **Everyday framing inflates misconception rates.**
  - The year-end check included everyday-framed trap items, which school practice never touches
    (v6c2), so intuitions answer most of them. That is why attraction runs at 2.7 times Eedi's level
    and every third's errors look systematic.
  - Eedi's questions are school practice. The practice logs (C4S) are the fair comparison, and they
    match.
  - EE2 was registered on every trap item, so it stands as failed.
- **Confidence comes from the answer, not only the learner.**
  - In Eedi, misconception errors are made with almost the confidence of correct answers. In the
    model, confidence is the learner's expectation before answering, the same whichever wrong option
    they then choose.
  - Koriat's self-consistency model (2012) says confidence reflects how readily and consistently an
    answer comes to mind. An intuitive fragment produces a fluent, consistent answer, and so a
    confident one.
  - That is the mechanism to add: confidence after answering, rising when the answer came from a
    fragment or a known component.

## v7k: feedback after retrieval in item memory

A failed attempt followed by the correct answer now leaves a trace at least as strong as a first study
(errorful generation; Kornell, Hays & Bjork 2009). School practice is unchanged, and the fact paradigms
show the answer, as their sources did (registered first; `out/v7k-facts.json`).

| Statistic | Seed 0 / 1 | Before (no feedback) | Band | Result |
|---|---|---|---|---|
| SP1f best gap; recall at test by gap 1, 3, 7, 14, 28 days | 3 / 3; .051, .054, .053, .052, .052 | 1; falling | 7 or 14 | fail, but the shape is right |
| LDf recall − recognition practice, d: hard; easy facts | 1.93 / 1.93; 1.59 / 1.59 | 1.6; 1.7 | ±.10; > 0 | fail; pass |

- **Feedback turns spacing into an inverted U.** Without it, the shortest gap was best. With it, recall
  peaks at a middle gap, as Cepeda et al. found, though at 3 days rather than about 12. The model's
  item stabilities start at about a day, so its optimal gap is short. Real facts studied in a lab
  last longer from the first session.
- **Errorful generation and the success condition conflict.**
  - Smith & Karpicke found recall practice no better than recognition practice when retrieval mostly
    fails.
  - Kornell et al. found that a failed retrieval followed by feedback beats studying.
  - With feedback in the model, failed recall helps, so recall practice wins in both regimes.
  - Whether a failed attempt with feedback beats an easy recognition with feedback is the condition
    that would decide between them. It is a Phase 2 design question.

## Harness correction run: SP1 and LD on the studied material

Following v7i, SP1 and LD were re-run as their sources ran them: on facts studied in the sessions, using
the world's item-memory rules (registered first; `out/harness-correction-facts.json`).

| Statistic | Seed 0 / 1 | Band | Result |
|---|---|---|---|
| SP1f best gap (recall 70 days after session 2: 1, 3, 7, 14, 28 days) | 1 / 1 (recall .02–.03) | 7 or 14 | fail |
| LDf recall − recognition practice, d: hard facts; easy facts | 1.6 / 1.6; 1.7 / 1.7 | ±.10; > 0 | fail; pass |

- **The item-memory rules are tuned for one paradigm.** They reproduce the testing effect P9 was built
  on, but used for spacing and practice format they give the wrong shape: the shortest gap is best,
  and recall practice wins by a huge margin even when it mostly fails.
- **Retrieval without feedback.** In the model, a failed retrieval halves stability and nothing is
  relearned. Cepeda's and Smith & Karpicke's learners saw the answer after each attempt. Item memory
  needs restudy after feedback, which strengthens a trace more after a failed attempt than plain
  study does (the pretesting effect), before these paradigms can be tested.
- **No paradigm of this kind has passed** in the model yet. That is the clearest next target for
  item memory.

## v7i–v7j: two stores per component; attributions from domain self-concept

**v7i** (registered first) gave each component a labile store beside the durable one:
- gains enter the labile store, which forgets in days;
- a share consolidates into the durable level each day;
- successful retrieval on a new day stabilises it.

**v7j** made an attribution's expectancy cue the learner's self-concept in the domain,
instead of the judged chance of success on the item.

| Pattern | Seed 0 / 1 | Band | Result |
|---|---|---|---|
| LD; LE; SP1; IL1 (v7i) | ≈ 0; −.03 / .08; gaps within .01; no delay growth | as registered | fail |
| P13; original ten (v7i) | .20 / .21; 1 / 2 of 10 | | worse |
| AT2 attribution consistency across domains (v7j) | .37 / .36 | ≤ .35 | fail by .01–.02 (v6b: .48–.50) |
| AT1 self-serving gap (v7j) | 1.60 / 1.67 | 0.6–1.3 | closer (v6b: 2.25–2.35) |
| AT3; AT4 (v7j) | −.16 / −.18 and .16; .09 / .11 | as registered | **pass** |

- **A second, faster store does not create session-scale effects.**
  - Retrieval against restudy and the optimal spacing gap still show nothing. A few practice attempts
    move a whole component by a few per cent of the remaining distance, whichever store the gain
    enters.
  - The lab studies these patterns come from teach specific new material in the session and test
    that same material. In the model that is item memory, which reproduces the testing effect (P9
    .27–.28).
  - LD, LE and SP1 measure fresh items of a whole component, so they test a different grain from
    their sources. The fix is in the harness, not the model: run them on the items studied.
  - The two stores also cost three of the original patterns, so they are switched off from v7j.
- **Attributions become domain-specific once they read the domain's self-concept.**
  - Consistency across domains falls from .48–.50 to .36–.37, and the self-serving gap from 2.3 to
    1.6–1.7.
  - Expectancy as a domain belief (Eccles) was the missing link: judged chance of success follows
    general ability, while self-concepts follow standing within each domain.
  - What remains is plausibly mindset, which the model holds as one value per learner across
    domains.

## v7g–v7h: peers as relationships; generation rate; difficulty-dependent spacing; rapid guessing

**v7g** (registered first) made two changes:
- belonging's peer term became relational (friends, and being asked for help) instead of help
  received;
- generation on open tasks scales with capacity.

**v7h** made two more:
- spacing that grows with retrieval difficulty, FSRS-style, replacing v7f's rule: a successful
  delayed retrieval lengthens the half-life, a failed one shortens it;
- rapid guessing when a learner expects to fail.

| Pattern | Seed 0 / 1 | Band | Result |
|---|---|---|---|
| B2r r(teacher support, belonging); r(friends + help given, belonging) (v7g) | .50 / .55; .17 / .17 | both > 0; teacher ≥ peer | **pass** |
| B2 (old statistic, help received) (v7g) | −.26 / −.24 | | as expected: remedial help marks struggle |
| NW-a r(capacity, ideas) (v7g) | .44 / .45 | .15–.35 | fail: too strong |
| P13 summer loss (v7h) | .21 / .19 | .03–.20 | seed 1 (v7f: .055–.057) |
| SP1 best gap (v7h) | 1 / 2 | 5 or 10 | fail |
| RG1 rapid guesses from the bottom third (v7h) | .50 / .51 | ≥ .50 | seed 1, at the edge; rate 3.4–3.6% of attempts |
| C4m bottom (v7h) | .57 / .55 | .20–.40 | fail |

- **Peers support belonging through relationships.** With friendships and being asked for help as the
  peer term, belonging relates to both teacher support (.50–.55) and peers (.17), teacher more, as
  Allen et al. found.
- **Processing speed explains too much of idea generation** (.44 against .15–.35). Fluency must also
  depend on knowledge of the domain, exploration and motivation, which v7g's rule ignores.
- **Making spacing depend on successful retrieval undoes v7f's summer protection.** Failed retrievals
  shorten half-lives. Components with mixed success then forget faster, and summer loss returns to
  about .2. The optimal gap still does not appear, because component half-lives (about 200 days)
  are far longer than the gaps tested (1–28 days). At that grain there is almost nothing forgotten
  for spacing to work on, so spacing needs a faster store. This is what v7i tests.
- **Rapid guessing at low expectancy is spread evenly**, not concentrated among low achievers. The
  model's confidence is poorly calibrated for everyone, so low expectancy is not specific to weak
  learners.

## v7f: spaced retrieval lengthens a component's half-life

Each component's forgetting half-life had been fixed when it was taught. v7f (registered first,
) lets a component's first practice on a new day lengthen its half-life, more after longer
gaps, up to a ceiling. Repetitions within a day add nothing.

| Pattern | v7f (seed 0 / 1) | v7e | Band | Result |
|---|---|---|---|---|
| P13 summer loss | **.055 / .057** | .32 / .33 | .03–.20 | **pass on both seeds, for the first time** |
| SP1 best gap (school days) | 2 / 10 | — | 5 or 10 | seed 1; the five gaps differ by ≤ .02 |
| IL1 interleaving d at 1 day; 30 days | .40 / .21; .38 / .21 | — | larger at 30 | seed 1 by .0001 |
| LB recall after a year; recognition | .62 / .59; .76 / .74 | .44–.47 | ratio ≥ 2 | further off, as predicted |

- **Spacing makes school knowledge durable over a break.** A component practised across many days of
  a term has a long half-life by the summer, so summer loss falls to about .06 SD. That is at the low
  end of real estimates (about .1; less on consistent test forms, von Hippel & Hamrock 2019). It also
  removes the cliff v7d created, where learners fell out of the known state over the break.
- **The registered spacing rule is too flat to produce an optimal gap.** Half-life grows by at most
  15% a session, so the five gaps end within .02 of each other. Real spacing effects are large
  (optimal gap against none, +64% recall; Cepeda et al. 2008). That needs a gain that grows with how
  hard the delayed retrieval was, as FSRS does for items.
- **Recall after a year now sits further from LB's target** (59–62% against 32%). The target came from
  facts learned once in a course; components here are practised across months. Forgetting differs by
  kind of knowledge and by how it was practised, and one rule cannot fit both.

## v7e: choosing among options by elimination

Eedi's systematic share counts which option a wrong learner chose. v7e (registered first) adds the
choice on multiple-choice trap items: a wrong answer not produced by the intuitive fragment picks the
misconception's option with chance 1/3 + 2/3 × the learner's share of limit, since partial knowledge
eliminates implausible options. C4m is C4 on multiple-choice trap items, Eedi's format.

| Pattern | v7e (seed 0 / 1) | Band | Result |
|---|---|---|---|
| C4m misconception option among MC trap errors: bottom; top third; gap | .50 / .51; .70 / .73; .20 / .22 | (option share, not Eedi's S) | — |
| C4S Eedi's systematic share S: bottom; top; gap (corrected) | .26 / .26; .55 / .59; .30 / .33 | .20–.40; .50–.75; ≥ .15 | **pass** |
| C4t (all trap items) bottom; top; gap | .41 / .44; .53 / .58; .12 / .14 | same | close |
| KP-a intuitive share of everyday errors | .61 / .69 | ≥ .60 | **in band** (the framing gap is still too small) |
| RF1; SL1 | .09 / .06; .13 / .11 | .20–.60; .03–.12 | as v7d |

- **Option choice by elimination reproduces the top of Eedi's curve.** Able learners' multiple-choice
  errors land on the misconception's option 70–73% of the time (real 61%).
- **Correction (2026-10-31): C4 reproduces.**
  - Eedi's 30% → 61% is the systematic share S = 1 − 3 × the least-chosen wrong option's share: errors
    beyond an even spread. It is not the share choosing the misconception's option.
  - Converted, the model's S is .26 / .26 in the weakest third and .55 / .59 in the strongest, inside
    every band. C4 has passed from v7e on.
  - The claim first made here, that Eedi's weakest learners answer at chance, came from that
    misreading and is withdrawn. A guesser has S = 0, and Eedi's weakest third show .30.

## v7d: a known state with a small slip

Learners near automation still missed 18% of ordinary items in v7c, so random errors swamped the
intuitive ones. v7d (registered first) mixes a known state into the response: a learner who
knows a component answers right except for a 5% slip.
- **Harness correction.** C4 is now computed on trap items (C4t), the analogue of Eedi's diagnostic
  questions.

| Pattern | v7d (seed 0 / 1) | v7c | Band | Result |
|---|---|---|---|---|
| SL1 error rate when the component is known (non-trap items) | .13 / .11 | ≈ .18 | .03–.12 | seed 1 |
| C4t intuitive share of trap errors: bottom; top third of level | .31 / .34; .34 / .40 | (falling with level) | .20–.40; .50–.75; gap ≥ .15 | fail: right direction, too weak |
| RF1 refutation lesson, d | .14 / .10 | .08 / .07 | .20–.60 | fail, closer |
| KP-a framing gap; intuitive share | .10 / .07; .47 / .50 | .10 / .07; .46 / .49 | .20–.45; ≥ .60 | fail |
| P13 summer loss | .34 / .33 | .22 | .03–.20 | worse |

- **The direction of C4 flips.** Once known components rarely slip, able learners' remaining errors on
  trap items are more often the intuitive answer than weak learners' are, as in Eedi, though not yet
  by as much (top third .34–.40 against .61).
- **Forgetting's shape now matters more.** A learner whose share of limit falls below automation over
  the summer drops out of the known state, so summer loss rises to .33. This sharpens gap 3: school
  knowledge needs a shape of forgetting that keeps what is known known over a break.

## v7c: conceptual change by prevalence

v6c's teaching only weakened the intuitive fragment, and only after it fired. Following the prevalence
model of conceptual change, the correct schema and the intuition now coexist and one prevails (Potvin
et al. 2015; Shtulman & Valcarcel 2012). v7c (four patterns registered first) gives each
learner a cueing strength for the correct schema per component and framing.
- **What raises it.** Teachers who know the misconception raise it weekly in both framings.
  Correction after a trap error raises it in that framing.
- **Hypercorrection.** Corrections are larger after confident errors.
- **Refutation lessons** raise it at once.

| Pattern | v7c (seed 0 / 1) | v6d | Band | Result |
|---|---|---|---|---|
| RF1 refutation vs standard lesson, trap items, d | .08 / .07 | — | .20–.60 | fail |
| KP-a accuracy, school − everyday; intuitive share of everyday errors | .10 / .07; .46 / .49 | .10 / .07; .57 / .59 | .20–.45; ≥ .60 | fail |
| KP-b expert weight where the teacher knows | .52 / .52 | .44 / .44 | .55–.75 | fail, closer |
| KP-c largest eigenvalue; ratio | .68 / .67; 3.7 / 3.3 | .64 / .62; 2.8 / 2.5 | .70–.85; 3–5 | ratio back in band |
| C4 intuitive share of errors, bottom; top third | .06 / .10; .06 / .11 | .07–.12; .11–.19 | .20–.40; .50–.75 | fail |
| TK teacher knows the misconception: trap gain | +.10 / +.11 | +.05 / +.06 | > 0, above non-trap | **pass**, doubled |
| HC1 (built in) corrected next day: confident; unconfident errors | .13 / .16; .01 / .01 | — | confident higher | plumbing OK |

- **Raising the schema's cue makes teaching about misconceptions work twice as well.** Teachers who
  know a misconception now raise accuracy on its traps by .10, and strong courses end 52% expert
  against 44%.
- **The limit is the response model.**
  - Refutation moves trap accuracy by only d = .07, because only 6–11% of errors on the model's
    trap items are the intuitive answer. The rest are the generic errors the logistic response
    produces at every level.
  - Real able learners make few such slips. When they err on a misconception item, 61% of the time
    it is the misconception (Eedi; C4).
  - The model's errors are too often random and too rarely systematic, so any change to
    misconceptions moves only a small share of errors.
  - This is the next structural target: the response model needs a low slip rate among learners
    who know the component, so that what remains of their error is systematic.

## v7b–v7b2: adolescence and the middle-school transition

The maintainer recalled a study in which students did well until puberty, when their motivations and
the roles of peers and teachers shifted. The review (K5) traces it to Eccles et al.'s stage–environment
fit (1993), with the puberty element from Simmons & Blyth (1987). It adds two corrections:
- motivation declines steadily from the early grades, not from puberty (Lepper et al. 2005; Jacobs et
  al. 2002);
- what reliably hurts is moving into a separate middle school (Schwerdt & West 2013; Rockoff &
  Lockwood 2010), not puberty itself.

**The design.** v7b (`adolescence.py`; five patterns registered first, 4580328) runs one cohort through
grades 3–8 as three two-grade cycles. Motivation, beliefs, goals, belonging, identity, attribution and
intuitions carry over; new curricula start from the last cycle's attainment.
- **Learners.** Each has a pubertal onset age. Peer pathways are weighted by pubertal status, with a
  resistance that rises after 14. The need for autonomy rises with puberty, and its gap from what the
  class offers lowers value and mastery goals. Teacher support feeds value, more for low achievers.
  Optimism in self-concept fades with age (the calibrated drift).
- **The branch.** At grade 7 the cohort splits:
  - K-8: classes stay together;
  - middle school: classes are re-formed by level, friendships re-formed, and teachers less warm,
    offering less autonomy, with a performance climate.
- **v7b2** re-forms middle-school classes at random instead.

| Pattern | v7b (seed 0 / 1) | v7b2 | Band | Result |
|---|---|---|---|---|
| AD1 middle school − K-8, maths d: end of grade 7; grade 8 | −.08 / −.04; −.07 / −.06 | −.06 / −.04; −.07 / −.06 | −.30 to −.10; < −.05 | fail: right sign and persistent, half the real size |
| AD2 drop below ÷ above the median | .35 / −.20 | .76 / .51 | ≥ 1.3 | fail: reversed, less so with random classes |
| AD3 linear share of the value decline; middle-school ÷ K-8 decline, grades 6–8 | .95 / .98; 2.1 / 1.8 | –; 2.1 / 1.8 | ≥ .80; ≤ 1.5 | fail on the second |
| AD4 r(teacher support, effort), grade 8 middle school − grade 4 | −.06 / −.05 | −.08 / −.05 | > 0 | fail |
| AD5 r(pubertal onset, grade-8 maths) | −.05 / .01 | same | \|r\| ≤ .10 | **pass** |

- **The transition costs achievement through motivation alone, at half the real size.** No direct
  penalty was given, so the −.04 to −.08 SD is what less warm teachers, less autonomy, a performance
  climate and new classmates do through value, goals and effort. The real −.12 to −.22 needs more:
  - weaker instruction or less time on task in the new school;
  - lost knowledge of individual students;
  - the cost of many changes at once (Simmons et al. 1987).
- **Re-forming classes by level protects low achievers' self-concept.** A low achiever among low
  achievers gains standing (the big-fish-little-pond effect), and the model's low achievers lost
  least. Random classes removed half of that reversal. In real data low achievers lose most, so
  low-level classes must carry costs the model lacks, such as instruction quality and peers' work
  avoidance.
- **Motivation declines linearly from grade 3** (R² .95–.98, as Lepper et al. found). The middle-school
  track loses about twice as much value over grades 6–8 as the K-8 track. That sides with Eccles's
  transition studies against Scherrer & Preckel's meta-analysis, which found transitions do not
  moderate the decline. The rate is a calibration, but the doubling is emergent.
- **Pubertal timing barely relates to achievement** (r −.05 to .01), as in the real data, because the
  model gives puberty no direct effect on learning.
- **Teacher support matters less for effort in grade 8 than in grade 4**, against Roorda et al. In the
  model, peers' weight rises with puberty and dilutes every other influence. In reality, support from
  teachers becomes more important for engagement in secondary school even as peers matter more.

## v7a–v7a2: are learners too predictable?

The end test has correlated with the mid-year test at .79–.85 in every version, against P8a's .40–.70.
v7a tested three rival structural fixes from the same base, with sizes set before running
(PREREGISTRATION.md v7a):
- **A. Test-day state.** A test sitting draws on the learner's state that day (practice already did;
  tests did not), plus a shock shared by the sitting's items, SD 0.8.
- **B. Practice–test mismatch.** Test items sit away from the taught context.
- **C. A drifting learning rate.**

Three signatures, reported but not scored, are the data that would tell the rivals apart.

| Statistic (seed 0 / 1) | base | A (0.8) | B | C | A (0.4), v7a2 | Real |
|---|---|---|---|---|---|---|
| P8a mid-year – end r | .82 / .84 | .73 / .74 | .81 / .83 | .82 / .84 | .79 / .79 | .53 (meta-analysis); MAP fall–spring .85–.89 |
| P8b prior – gain r | .17 / .18 | .01 / −.07 | .14 / .17 | .20 / .15 | .10 / .01 | −.06 |
| Two-day retest r | .91 / .91 | .83 / .83 | .90 / .90 | .91 / .91 | .88 / .89 | MAP winter–spring .88–.92 |
| Start – growth r | .14 / .13 | .01 / .03 | .12 / .12 | .12 / .13 | .08 / .08 | |
| P13 summer loss | .23 / .22 | .18 / .21 | .23 / .22 | .20 / .18 | .20 / .22 | ≈ .10 (band .03–.20) |

- **The gap was mostly in the target.** P8a's .53 is Simonsmeier et al.'s average pretest–posttest
  correlation across learning studies, many with short researcher-made tests. A standardised maths
  test given in fall and spring correlates .85–.89 in grades 3–8, and .88–.92 from winter to spring
  (NWEA, *MAP Growth Technical Report 2025*, Table 7.10). The model's .82–.85, and its two-day
  retest of .91, sit inside that. P8a is recorded as target in doubt (PREREGISTRATION.md, Correction
  to P8).
- **The real discrepancy is P8b.** In the model, prior level predicts gains (+.13 to +.18), where real
  gains are unrelated to prior level (−.06).
- **Only test-day state moves either statistic.**
  - Practice–test mismatch and a drifting learning rate leave both where they were.
  - Test-day state at SD 0.8 removes the prior–gain link, but drops the two-day retest to .83, below
    real short-interval stability.
  - At SD 0.4 (v7a2), the retest is .88–.89 (inside MAP's range) and the prior–gain link falls to
    +.10 / +.01.
  - v7a2 misses its registered fix on seed 0 by .004 and loses P1 there, so it is not adopted.
- **The lesson:** the state a learner is in on the day of a test is part of what the test measures.
  Leaving it out made the model's able learners look as if they gained more. Real retest data limit
  its size to about half the size first tried.

## v6d: open and wicked tasks

v6d added open tasks as year-end experiments on the learners the year produced (`open_tasks.py`;
V6-DESIGN.md parts N and W; review K2; four patterns registered first). The year itself is
unchanged from v6c2.
- **The task.** Ten design choices scored against goals on an NK landscape: one goal with no
  interactions for a well-structured task; three goals with three interactions each for a wicked one.
- **How learners search.**
  - They know a choice as well as they know the component it draws on; two choices draw on science.
  - They judge unknown choices with noise that falls with capacity.
  - They jump with a chance set by an exploration temperature (trait, mastery goals,
    performance-avoidance, entrenchment by a familiar route).
- **Scoring.** Raters weight the goals differently.
- **Harness decision.** This was taken after a smoke test and before any registered run. "Familiar
  route absent" starts from the same position as "present", without the familiarity. A random start
  confounded where a learner starts with whether they are entrenched.

| Pattern | v6d (seed 0 / 1) | Band | Result |
|---|---|---|---|
| NW-a r(capacity, distinct acceptable solutions) | −.15 / −.15 | .15–.35 | fail: wrong sign |
| NW-c familiar route present vs absent: level gap at which they match; find-rate ratio overall; top decile | 2.9 / 3.2 SD; .89 / .92; 1.07 / 1.49 | 2–4 SD; top decile nearer 1 | seed 0 only, and see below |
| NW-h fully connected − groups: wicked task at round 5; at 30; flat task at 30 | +.017 / +.018; −.014 / −.006; +.001 / −.000 | > 0; < 0; ≥ 0 | seed 0 (seed 1 flat task at −.0003) |
| NW-i raters for G ≥ .80: wicked; well-structured | 1.9 / 2.6; 0.7 / 0.3 | 2–4; fewer | seed 1 (seed 0 at 1.9) |

- **Well-connected classes are ahead early and behind late on wicked tasks**, and not on a flat task
  (Lazer & Friedman 2007). This is close to built in, since copying on networks is their model.
- **Wicked products need two or three raters, well-structured ones fewer than one**, once raters
  weight the goals differently. Here rater disagreement is information about which goals matter,
  not error.
- **Idea fluency is backwards.** Learners with more capacity judge candidate changes accurately and
  so accept fewer, visiting fewer distinct acceptable solutions. In real divergent thinking, capacity
  raises the number of candidates generated (speed of association). The model gives every learner the
  same number of tries, so generation rate has to be a learner property.
- **Entrenchment is too weak to count.** The registered gap falls in its band, but only because level
  barely predicts finding the best solution: the logistic slope is flat, so a small difference in
  find rates (.05 against .06) becomes three SD. Real experts with a familiar route find the better
  one at the rate of players three SD weaker, from a find rate near 50%. The model's tasks are too
  hard for anyone to find the optimum, so they cannot show it. NW-c is reported as not reproduced.

## v6c–v6c2: knowledge in pieces

v6c replaced one misconception per component with intuitive fragments (p-prims; V6-DESIGN.md part K;
review K1; four patterns registered first).
- **Fragments.** Each taught domain has two, cued by its three misconception components; two
  components share one fragment.
- **Context.** A fragment has a cueing priority for school framing and one for everyday framing, and
  everyday framing also cues the correct schema less.
- **Change.** Correction, peers and discussion change the priority in the framing where they happen,
  with 30% spilling over to the other framing. A teacher who knows the misconception refutes it in
  both framings.

v6c2 made two structural changes prompted by v6c:
- school practice uses school-framed items only;
- the intuitive answer is read out stably, through one threshold per learner, fragment and framing.

| Pattern | v6c (seed 0 / 1) | v6c2 | Band | Result (v6c2) |
|---|---|---|---|---|
| KP-a accuracy, school − everyday framing; share of everyday errors that are intuitive | .07 / .04; .53 / .54 | .10 / .07; .57 / .59 | .20–.45; ≥ .60 | fail: gap too small |
| KP-b intuitive weight before teaching; expert weight, teacher knows; expert and intuitive weights, teacher does not | .54 / .54; .44 / .44; .42 and .31 / .42 and .30 | .58 / .59; .44 / .44; .40 and .35 / .38 and .36 | .60–.80; .55–.75; both .40–.60 | fail |
| KP-c largest eigenvalue; ratio to the second | .74 / .74; 4.4 / 4.5 | .64 / .62; 2.8 / 2.5 | .70–.85; 3–5 | v6c pass; v6c2 fail |
| KP-g agreement within framing − across framings | .010 / .007 | **.38 / .39** | ≥ .15 | v6c2 pass |

- **Context-bound answers need a stable readout.**
  - When the intuitive answer was drawn afresh for every item, a learner's answers agreed as much
    across framings as within one.
  - With one threshold per learner, fragment and framing, answers are consistent within a framing and
    switch across framings, as diSessa et al. (2004) found.
  - But the class then splits into several consistent states, and one dominant state (Bao & Redish's
    eigenvalue ratio) is lost. Real classes show both, so the model's thresholds are too independent
    across learners and fragments. A shared class experience, or a learner-level tendency, should
    correlate them.
- **Conceptual instruction is too weak.**
  - After a year, classes whose teacher refutes the misconception are only 44% expert (real 66%).
  - The everyday framing costs only 7–10 points (real 36).
  - Correction in the model weakens an intuition only after it has fired on a practice item.
  - Refutation is gradual.
  - The schema's growth barely changes what everyday framing cues.
  - Strong real courses work on the intuition directly, and in school framing they replace it more
    completely than the model's practice does.
- **Earlier patterns:**
  - C4 fell further: misconceptions are 11–19% of able learners' errors (real 61%).
  - D1 fails, so V5A is 0 of 5.
  - TK holds.

## v6b: attribution and persistence

v6b added how learners explain outcomes, and quitting after errors (V6-DESIGN.md part A; review K4;
eight patterns registered first).
- **Attribution.** After self-directed practice, a learner puts the outcome down to ability, effort or
  strategy, or something external. The choice draws on:
  - a mostly domain-specific style, plus a general mindset;
  - their confidence beforehand;
  - the item's difficulty;
  - the class's error climate;
  - a self-serving bias.
- **What a failure put down to ability does.** It lowers self-concept, raises performance-avoidance and
  lowers effort for some days.
- **Quitting.** After an error, a learner may stop the domain for the day.

| Pattern | v6b (seed 0 / 1) | Band | Result |
|---|---|---|---|
| AT1 (built in) self-serving gap d | 2.35 / 2.25 | 0.6–1.3 | plumbing failed: twice the real gap |
| AT2 r(share of failures put down to ability), maths vs verbal | .48 / .50 | ≤ .35 | fail: too consistent across domains |
| AT3 r(mindset, quitting days); r(mindset, self-concept) | −.15 / −.19; .13 / .18 | −.40 to −.10; .05–.30 | **pass** |
| AT4 r(mindset, end test) | .09 / .16 | .05–.20 | **pass** |
| AT5 mindset intervention d; bottom third; top third | .06 / −.06; .10 / .03; .03 / .07 | −.02 to .15; bottom > top | seed 0 only |
| PS1 wheel-spinning share of learner–component pairs | .14 / .16 | .005–.12 | fail: slightly high |
| PS2 quit before 10 without mastery; quitters among early stoppers | .15 / .15; .18 / .19 | .04–.20; .30–.60 | fail: too few quit relative to those who master |
| PS4 accuracy change on a mastered component after four failures: ability-attributors; others | −.015 / −.020; +.014 / +.003 | < 0 and below others | **pass** |

- **Mindset reproduces at its real, small size.**
  - It goes with less quitting (r −.15 to −.19; real −.24) and higher self-concept (.13–.18; real .16).
  - It relates weakly to achievement (.09–.16; real .10).
  - Raising it by 1 SD at mid-year changes the end test by d −.06 to +.06 (real .08; .02–.05 in the
    best studies).
  - The same failure leaves learners who blamed their ability slightly worse on a component they had
    mastered, and the others not (Diener & Dweck's helpless and mastery-oriented responses).
- **Attributions are too consistent across domains** (r .48–.50). The style was given a small general
  part, but the cues are general:
  - confidence follows general ability;
  - mindset is one value per learner.
  Real attributions vary by domain (F3 4.1), so the cues that drive them must be domain-specific too.
- **The self-serving gap is twice its real size.** Expectation adds to the bias: an expected success is
  put down to ability, and an unexpected failure to luck or the task. The two compound.
- **Quitting needs a second source.** Learners who stop early mostly master (81–82%), while in
  ASSISTments 44% of early stoppers quit. The model's quitting rises only with errors in a row and
  ability causes. Real quitting also follows boredom, other demands and the end of class time, which
  are not errors.
- **Side effect: learners are even more predictable** (pre–post r .84–.85; real .53). Prior level
  raises confidence, which favours ability causes for success and persistence, so the able persist
  more and gain more (pre–gain r .15–.17, outside the registered band). Z3 is lost again. P13 enters
  its band on seed 1 (.195).

## v6a–v6a2: levels of mastery, transfer span, discrimination

v6a added three parts of V6-DESIGN.md (reviews K3 and L1; ten patterns registered first):
- **Familiarity beside strength.** Multiple-choice items can be answered by recognition when recall
  fails. Learning depends on whether retrieval succeeded.
- **A span per learner and component.** This is how far from the taught context the learner sees that
  the component applies. Comparison and invention widen it more than single cases.
- **Discrimination.** Review items and tests do not announce their component, so a learner may apply
  a similar neighbouring component instead. Discrimination grows only when that choice must be made.

v6a2 made three structural changes prompted by v6a:
- multiple-choice lures of varying strength;
- learning from a successful retrieval that grows with its difficulty;
- transfer gated by noticing that the component applies, in place of a graded penalty.

| Pattern | v6a (seed 0 / 1) | v6a2 | Band | Result (v6a2) |
|---|---|---|---|---|
| LA MC − CR (SD); disattenuated r | 1.40 / 1.45; .88 / .86 | .77 / .84; .98 / .98 | .4–.9; ≥ .90 | **pass** |
| LB recognition; recall, a year without use; ratio | .76 / .73; .47 / .44; 1.60 / 1.66 | .66 / .64; .46 / .43; 1.44 / 1.47 | ratio ≥ 2 (real 71% vs 32%) | fail: recall too durable |
| LC ρ(level, difficulty) | .63 / .57 | .57 / .52 | \|ρ\| ≤ .20 | fail: format sets difficulty |
| LD recall − recognition practice, d: low success; high success | −.10 / −.05; −.05 / +.03 | −.06 / −.06; −.05 / −.02 | ±.10; > 0 | fail |
| LE retrieval practice vs re-exposure on transfer items, d | .01 / .05 | .04 / .03 | .25–.55 | fail |
| LF change in median RT after accuracy > .9 | −.24 / −.23 | −.21 / −.20 | ≤ −.10 | **pass** |
| TF comparison ÷ separate, far transfer | 1.33 / 1.33 | 1.80 / 1.89 | 1.8–3.0 | seed 1 (seed 0 at 1.798) |
| TG routine difference; far-transfer ratio | .003 / −.001; 1.46 / 1.43 | .000 / .004; 2.18 / 2.22 | ±.08; ≥ 1.8 | **pass** |
| IL1 practice: blocked; interleaved. Test d at 1 day; at 30 days | .45 / .49; .37 / .40. .55 / .41; .51 / .40 | .44 / .49; .36 / .39. .56 / .39; .54 / .37 | blocked higher; .20–.70; larger at 30 | fail only on growth with delay |
| IL3 interleaving d: similar; dissimilar pairs | .54 / .64; .50 / .15 | .55 / .63; .53 / .13 | similar larger | **pass** |

- **Interleaving reproduces from discrimination alone.** It is worse during practice and better at
  test, by about the real size (d .39–.56; real maths .34–.42), and more so for similar components.
  The benefit does not grow over 30 days (real .42 → .79). That growth needs a spacing effect at the
  component level, which the model does not have: within a session, a repetition's gain does not
  depend on how long ago the component was last retrieved.
- **Transfer needs a noticing step.** With a graded penalty for distance, comparing cases or inventing
  raised far transfer only 1.3–1.5 times. When the learner must first notice that the knowledge
  applies (nearly all-or-none), comparison and invention give 1.8–2.2 times, the real size, with routine
  performance unchanged (Schwartz et al. 2011).
- **Recognition is right; recall is too durable.** After a year without use, the model's learners
  recognise 64–76% (real 71%) but still recall 43–47% (real 32%).
  - Together with P13 (summer loss .23–.25 against about .1), this says the shape of forgetting is
    wrong, not its size: too fast over twelve weeks, too slow over a year.
  - The floor of half the peak gain, set in v4 from evidence on trained skills, holds recall up in
    the long run. The front-loaded hyperbola takes too much early.
- **Lab-scale experiments are too small for the model's grain.** Retrieval practice against restudy,
  and recall against recognition practice, change a component by a few attempts. The component is a
  year-long construct, so the end-of-week effect is near zero (d ≤ .06). In the real studies the
  material is learned in the session itself. The model has items, which do not transfer, and
  components, which move slowly. It has no unit for one session's schema, the grain these
  experiments work at.
- **Level labels do not predict difficulty in real items, but format does in the model** (ρ .52–.63).
  Real item writers make multiple-choice items as hard as the content needs; the model's levels are
  defined by format.
- **Side effects:** Z3 now passes. Help counts add to correctness in predicting the end test (+.03 to
  +.05), because correctness in practice now predicts less (r .85–.88, was .89). The pre–post
  correlation is unchanged (.81–.82).

## v5d: belonging, identity and agency

v5d added belonging per domain as the class's affordance times the learner's appraisal. The appraisal
is moved by teacher support, help from friends, standing in class, and stereotype exposure for some
learners in maths and science. It also added:
- identity with the domain, which weights how far the class's goals pull a learner (and below zero,
  pushes them away), and which decides whether difficulty raises or lowers effort;
- protest wrong answers when belonging is low;
- teacher support that follows the learner's agentic engagement a week later;
- class practices adopted by memory-based conformity, weighted by identity;
- a peer norm against visible effort (V5-DESIGN.md part J).
Five patterns were registered first; A1 is built in.

| Pattern | v5d (seed 0 / 1) | Band | Result |
|---|---|---|---|
| B1 r(belonging, end test); r(belonging, mastery goal) | .25 / .30; .26 / .29 | .05–.30; larger than the first | seed 0 only, by .01 |
| B2 r(teacher support, belonging); r(peer help received, belonging) | .49 / .26; −.17 / −.21 | both > 0; teacher ≥ peer | fail: peer help goes with *lower* belonging |
| W1 end test d: high-affordance classes; low; doubters; confident | .14 / −.08; −.02 / −.05; −.08 / −.11; .09 / −.01 | high > 0 and ≥ 2× low; doubters > confident | fail |
| W1 (not registered) share of work done, d: high; low affordance | .21 / .26; .15 / .09 | | right shape |
| N1 adoption by the uncommitted at C = .10, .15, .20; .30, .35 | .00, .00, .02 / .00, .00, .01; .98, 1.00 / 1.00, 1.00 | ≤ .20; ≥ .60 | **pass** |
| N2 relative change in correct optional practice with a board: overall; top quartile; bottom | −.17 / −.19; −.23 / −.25; −.03 / −.08 | −.40 to −.10; below overall; ≥ −.05 | seed 0 only |
| A1 (built in) partial r, agentic engagement → next week's support change | .73 / .70 | > 0 | plumbing OK |
| R1 (exploratory) protest answers from the bottom third of belonging; misfit d | .75 / .72; −.13 / −.16 | ≥ .60; ≥ 1.0 | concentrated, but not detectable |

- **A committed minority tips a class practice between 20% and 30%** (Centola's 25%), with almost no
  uptake below and near-total uptake above. This is close to built in: memory-based majority
  conformity is the mechanism of Centola's own model. What the simulator adds is that identity
  weights conformity, and the threshold survives it.
- **Visibility lowers practice most among those likely to appear on the board** (−23% to −25% in the
  top quartile against −17% to −19% overall; real −40% and −24%). The board also lowers practice in
  classes whose norm barely penalises effort (−10%), and the bottom quartile does not gain, so the
  competition that lifts low performers in the real study is too weak.
- **Peer help as the model gives it is remedial, so it marks struggle, not belonging.** Learners who
  receive most help are those who fail most, and they belong less. Real "peer support" in belonging
  research is a relationship (being liked, being asked, working together), not help after an error.
  Belonging from peers needs a relational source, such as friends and being asked for help.
- **The belonging intervention raises completion where the class affords belonging, but not the end
  test.** Work done rises by d ≈ .21–.26 in affording classes against .09–.15 elsewhere, the shape
  Walton et al. (2023) report for completion; test effects are within noise (±.1, SE ≈ .07). The
  registered outcome was the test, so W1 fails. Doubters do not gain more: in the model, a raised
  appraisal changes belonging most where it was already near the middle, not at the bottom.
- **Belonging tracks achievement as strongly as motivation** (B1), for the same reason goals did in
  v5b: standing in class feeds the appraisal every week.
- **Side effects:**
  - H1 (help-seeking) now passes on both seeds: .19–.20 against .22–.23 requests per error.
  - Identity-weighted goal pull raised the mastery–achievement correlation (G1 .35–.42, real .13).
  - P2 failed on both seeds and P1 on seed 0.
  - Pre–post correlation rose to .81–.82 (real .53).
  - Learners are still too predictable, and every added feedback loop from standing to motivation
    makes them more so.

## v5c2–v5c3: reasons in discussion, mutual friendships

Two structural changes, each prompted by a v5c failure and tested against the same registered patterns:
- **v5c2** gave answers in discussion a reason as well as a confidence: an understanding a partner can
  follow, or a plausible misconception, weaker as a reason (Laughlin & Ellis 1986). A central source
  gives a bare answer. Friendships became mutual, with sociability varying. Help goes to a friend
  chosen by weight exp(4 × share of limit), not always to the most able friend.
- **v5c3** weighted a reason by how far the pair can follow it (their mean share of limit): novices
  are moved by confidence, and learners who partly understand are moved by reasons.

| Statistic (seed 0 / 1) | v5c | v5c2 | v5c3 | Band |
|---|---|---|---|---|
| M1 wrong→right ÷ right→wrong | 1.50 / 1.43 | **9.0 / 8.8** | 4.2 / 4.1 | ≥ 5 |
| M1 right→wrong share | .098 / .103 | **.024 / .025** | **.046 / .048** | .02–.12 |
| M1 gain: low; middle; high initial share | flat | .19; .20; .14 | .16; .16 / .15; .10 | middle largest |
| M2 balanced pairs: regress ÷ improve | **.81 / .80** | .14 / .14 | .28 / .29 | 0.6–1.6 |
| M3 pairs; wrong source; right source | **−.11**; +.78; **−.65** | −.46; **+.18**; **−.58** | −.36; **+.36**; **−.61** | −.30 to −.03; +.10 to +.60; < 0 |
| M4 isolates; reciprocity; downhill | .002; .13; **.67** | **.04 / .03**; .94 / .92; .53 | same as v5c2 | .02–.10; .30–.60; ≥ .60 |
| V5C | 2 / 3 of 6 | 1 / 2 of 6 | 1 / 1 of 6 | |

- **M1 and M2 trade off along one weight.** The more reasons count, the more often right answers win
  in random pairs (M1, real ≥ 5×), and the more often balanced pairs improve rather than regress
  (M2, real about 1×). With confidence alone (v5c), M2 passes and M1 fails; with reasons alone
  (v5c2), the reverse; v5c3 sits between and passes neither. No single weight passes both for one
  population. The two sources come from different populations: undergraduates in peer instruction
  (Crouch & Mazur 2001; Smith et al. 2009) and 5–9-year-olds on a balance beam (Tudge 1992). Whether
  one population shows both is an empirical question for Phase 2: observe both designs in the same
  learners.
- **A bare confident answer is less persuasive once reasons count**, and the wrong central source
  moves into its band (+18% to +36% wrong, real +19%, median +32%). Pairs now revise too well (−36% to
  −46% wrong, real −10%).
- **Mutual friendships produce isolates at the real rate (3–4%) but far too much reciprocity
  (.92).** One-way requests to the most able friend gave too little reciprocity (.13). Real help
  networks fall between: reciprocity needs a reason to help one friend and not another (liking,
  status, being asked before), which the model does not have.
- v5c3 is kept as the base for v5d; the v5c line is closed.

## v5c: other agents

v5c added friends within each class (chosen by similarity of level), peer help (an explanation, the
answer, or a misconception passed on), a teacher per class who may know each misconception and teaches
against it, parents whose homework help is supportive or intrusive, and class discussion of concept
questions (V5-DESIGN.md part H). It also carried two changes prompted by v5b: learners judge their own
chance of success with an accuracy that grows with their level, and stable dispositions to game and to
harvest answers. Six patterns were registered first; G2, H1 and S1 are re-reported as tests of the two
v5b changes.

| Pattern | v5c (seed 0 / 1) | Band | Result |
|---|---|---|---|
| M1 discussion gain by initial share right: below .35; .35–.70; above .70 | .053 / .052; .053 / .047; .029 / .025 | middle largest | fail: flat, not peaked |
| M1 right→wrong share; wrong→right ÷ right→wrong; isomorphic gain when neither was right | .098 / .103; 1.50 / 1.43; −.020 / +.021 | .02–.12; ≥ 5; > 0 | fail on asymmetry and gain |
| M2 balanced pairs: right→wrong ÷ wrong→right | .81 / .80 | 0.6–1.6 | **pass** |
| M3 relative change in share wrong: pairs; wrong central source; right central source | −.11 / −.11; +.78 / +.77; −.65 / −.65 | −.30 to −.03; +.10 to +.60; < 0 | fail: central source too persuasive |
| M4 help network: density; isolates; reciprocity; downhill | .11 / .11; .002 / .002; .13 / .13; .67 / .66 | .03–.29; .02–.10; .30–.60; ≥ .60 | fail on isolates and reciprocity |
| TK teacher knows the misconception: trap gain; non-trap gain | +.026 / +.023; +.003 / +.001 | > 0; smaller | **pass** |
| PH partial r with the end test: intrusive; supportive | +.003 / −.012; +.13 / +.06 | < 0; > 0 | seed 1 only |
| G2 (re-reported) gaming: share; heavy gamers; partial r | .051; .13 / .13; −.18 / −.20 | .01–.06; .05–.20; −.50 to −.15 | **pass** (v5b2: heavy .005–.008) |
| H1 (re-reported) requests per error: bottom; top third | .21 / .21; .25 / .25 | .05–.20; .18–.40 | fail narrowly; direction now right (v5b2: .34 vs .17) |
| S1 (re-reported) heavy harvesters | .024 / .025 | .01–.06 | **pass** (v5b2: .000) |

- **Two of v5b's diagnoses were right.** Stable dispositions held by a minority gave the real
  concentration of problem behaviour (13% heavy gamers against 11%; 2.4% heavy harvesters against
  1–3%) with the same total amount. Monitoring that improves with knowledge turned help-seeking the
  right way round: the weakest third now ask less per error than the strongest, though still too much
  (.21 against .11).
- **In discussion, the model's learners are persuaded by confidence alone, and that is not enough.**
  Right answers win only 1.5 times as often as wrong ones (real ≥ 5), and gains do not peak when half
  the class is right. Novices are poorly calibrated, so confidence barely separates right from wrong.
  Real peer discussion favours the right answer because it can be explained and checked
  (demonstrability: the correct answer comes with a reason a partner can follow). Discussion needs an
  argument term: the chance of being convinced should depend on the partner's understanding, not only
  their confidence. The same omission makes a confident central source far too persuasive (+78% wrong
  against a real +19% to +32%).
- **Help in the model flows one way.** Every request goes to the most able friend, so ties are rarely
  returned (13% against 30–60%), and nobody is left out (0.2% isolates against 2–10%). Real classroom
  help is exchanged across subjects and depends on liking and status, and some learners neither give
  nor ask. Downhill flow (66%) passes but is close to built in, since the helper is chosen as the most
  able friend.
- **What reproduces without tuning:** teachers who know a misconception raise accuracy on its trap
  items and not on the component's other items (Sadler 2013), and balanced pairs without feedback
  regress about as often as they improve.
- **Parents:** supportive help goes with higher achievement on both seeds; intrusive help shows no
  relation. It replaces only optional homework, which teaches little, so removing the struggle from it
  costs little. If real intrusive help is harmful, it must replace more than optional practice, or act
  through motivation (autonomy, value), which the model does not link to it.
- **Earlier patterns:** P4 (expertise reversal) returned on seed 0 for the first time since v5a. P2 sits
  at the top of its band (.80). Pre–post correlation stays at .79–.81 (real .53).
- **Harness fix (P9).** The testing-effect check used one assignment of 20 facts to the two arms for
  every learner, so which arm drew the easier facts swung d from .08 to .74 between seeds. The arms
  are now counterbalanced across learners (P9 = .27 / .22).

## v5b: goals behind behaviours

v5b added four achievement goals per domain (stable plus weekly state, moved by failure, class
climate and classmates' work avoidance) and behaviours driven by them: help requests, gaming bursts,
careless errors, skipped work and answer harvesting (V5-DESIGN.md parts F–G). Six patterns were
registered first. v5b2 multiplied every motivation-to-behaviour link by one factor (0.3), calibrated
on G1; G1 is a calibration target from then on.

| Pattern | v5b (seed 0 / 1) | v5b2 | Real |
|---|---|---|---|
| G1 goal–achievement r: mastery; performance-approach; performance-avoidance | .47 / .42; .02 / .05; −.39 / −.37 | .36 / .31; .02 / .01; −.28 / −.29 | .13; .10; −.14 |
| G2 gaming: share of attempts; heavy gamers; partial r with the end test | .14; .31 / .30; −.55 / −.62 | **.026; .008 / .005**; −.28 / −.29 | .03; .11; −.34 |
| G3 gaming r with performance-approach; with value | −.03 / −.06; −.88 | .01 / −.01; −.59 / −.58 | ≈0; −.21 to −.26 |
| G4 r: skipped work–test; work avoidance–harvest; mastery–harvest | −.38 / −.35; .52 / .56; −.42 / −.41 | −.20 / −.22; .30 / .27; −.33 / −.24 | −.23; .19; −.17 |
| H1 help requests per error: bottom vs top third of prior | .16 / .18 vs .18 / .18 | **.34 vs .17** | .11 vs .27 |
| S1 learners harvesting on ≥5% of attempts | .007 / .004 | **.000** | .01–.03 |

- **As first written, goals over-determined behaviour.** Every goal–behaviour relation came out two to
  four times its real size, and a loop between value, gaming and self-concept ran away: maths and
  verbal self-concepts fell to r = −.57. One factor of 0.3 on every link brought the amounts of gaming
  and harvesting near their real rates and restored self-concepts, but not the relations' sizes.
- **Real problem behaviours are concentrated in a minority; the model's are spread evenly.** With the
  right total (2.6% of attempts gamed), under 1% of learners game heavily (real 11%), and nobody
  harvests heavily (real 1–3%). Normally distributed goals with modest effects cannot produce a
  heavy-tailed minority: these behaviours need a stable disposition that a few learners hold strongly.
- **Help-seeking runs backwards because the model's learners know when they will fail.** Requests
  depend on the learner's true chance of success, so those who struggle ask more per error (.34
  against .17). Real novices ask less (.11 against .27): they cannot tell what they do not know. Help
  needs a monitoring accuracy that grows with knowledge.
- **The goal–achievement correlation is mostly achievement shaping goals.** A week of low standing
  lowers mastery-approach and raises performance-avoidance; with the behavioural links scaled down,
  the correlation (.31–.36) still comes from that feedback. For the real .13, failure must move goals
  less than the a-priori value.
- **Earlier patterns:** P2 achievement correlation stays at the top of its band (.77–.82); P1 holds on
  one seed; P4 and P12 remain lost since v5a.

## v5a: the cognitive core

v5a added response times, transitions as a second route (discovery, then takeover), attachment of
lessons to recently used anchors, misconceptions with trap items, a task profile (extraneous elements,
format, traps) and help: hints, bottom-out answers, and AI support for the registered experiment
(V5-DESIGN.md parts A–E). Its five patterns were registered first. v5a2 made one structural change:
a hint also supplies knowledge (1 logit), as well as removing load.

| Pattern | v5a (seed 0 / 1) | v5a2 | Band | Result |
|---|---|---|---|---|
| D1 trap; interactivity; multiple choice (logits per SD) | .25 / .26; .09 / .08; −.26 / −.24 | (same structure) | .10–.40; .00–.15 | **pass**, close to this programme's +.22, +.08, −.15 |
| Z1 answer AI: practice; unaided test | +.12 / +.13; −.015 / −.017 | +.12 / +.16; −.006 / −.006 | > 0; −.10 to −.02 | practice matches Bastani (+.137); harm too small |
| Z1 hint AI: practice; unaided test | +.00 / −.03; −.01 / −.01 | +.07 / +.08; −.01 / −.00 | above answer AI; ±.03 | practice too small (Bastani +.36) |
| C4 misconception share of errors, bottom; top | .19 / .18; .32 / .32 | .19 / .18; .32 / .32 | .20–.40; .50–.75 | right direction, too weak at the top (real .61) |
| T1 dip share; pass share | .32 / .33; .49 / .49 | same | .60–.90; ≥ .70 | fail |
| Z3 increase in r from help counts | .004 / .007 | .007 / .006 | .03–.15 | fail: correctness alone gives r ≈ .92 |

- **Item difficulty is reproduced from its parts.** With traps, extraneous elements and format as item
  features, the model's item difficulties decompose much as this programme's real items do. It is the
  first pattern built directly from the task profile.
- **Help in the model works only through load, and that is too little.** A hint that lowers load does
  nothing for a learner who is not overloaded; giving it a direct supply of knowledge (v5a2) raised
  hint-AI practice to +.07–.08, still below answer-giving AI. Real hint tutors raise practice far more
  (+.36) without hurting the unaided test, so a hint must supply much of what is missing while still
  leaving the learner to do the work. Answer-giving AI's practice gain is reproduced, but its harm to
  unaided performance (−.054) is not: in the model, giving answers removes learning but adds no
  dependence cost.
- **Simulated learners are far too predictable.** A learner's year-2 correctness predicts the end test
  at r ≈ .92 (real: .73), so help counts have nothing to add (Z3); pre–post correlation is .80 (real:
  .53). Every version has had this. Real learners' records carry much more that the test does not
  share: content and format mismatch between practice and test, state on the test day, and change
  over the year.
- **Able learners' errors are not systematic enough (C4).** The model's able learners still make many
  random errors, and shed misconceptions as their correct schema strengthens; in real data, 61% of
  able learners' errors are the misconception's answer.
- **Transitions are measured from the wrong point (T1).** As registered, T1 measures from discovery,
  when the new route is still rarely chosen; real studies detect the switch itself in performance. The
  new route also improves little on the old one once load is not binding, so it rarely passes it.
- **Some earlier patterns regressed:** P2 achievement correlation (.78–.81, at the band's top), P12 on
  one seed, P4 (expertise reversal) no longer shows. The added difficulty features change what
  "novice" and "expert" mean for the registered unit.

## v4: forgetting from evidence

v4 replaces every forgetting rule set by judgement with one drawn from the programme's own evidence
(`a literature note`) and a literature review
(`H2-forgetting-literature.md`): a short item boost plus a durable item stability on a power-law
curve that grows with effortful success; components that forget only while unused, front-loaded,
to a floor, half the learned gain in about 6.5 months (Tatel & Ackerman 2025); no separate decay of
the domain level; a 12-week summer break. P13 (summer loss) was registered before v4 ran.

| Pattern | v3 | v4 (seed 0 / 1) |
|---|---|---|
| P2 achievement; self-concept | .63 / .68; −.16 / −.08 | .75 / .78; .16 / .20 (pass both) |
| P4 novices; experts | −.09 / .00; −.08 / −.01 | .25 / .19; −.13 / −.11 (pass seed 0; seed 1 novices .19 against .20) |
| P5 rich person × task | .30 / .29 | .44 / .43 (band .45–.85) |
| P7a item ratio | .36 / .36 | .31 / .32 (real data give .15–.28) |
| P7b level ratio | 1.04 / 1.06 | 1.01 / 1.00 (target in doubt; the corrected reading expects about 1) |
| P8 pre–post | .74 / .75 | .77 / .78 |
| P9 testing effect (built in) | −.15 / .00 | .00 / .29; recall at a week 8–11% in both conditions |
| P13 summer loss | — | .28 / .28 SD (band .03–.20; about .1 expected) |

- **Training-research decay overstates school forgetting.** With half the learned gain lost in 6.5
  months of non-use, a 12-week summer costs 0.28 SD, about three times the 0.1 SD seen in school
  (Cooper et al. 1996). School knowledge must forget more slowly than the isolated procedural skills
  that meta-analysis covers, through a higher floor, a longer half-life for knowledge built over a
  year, or a summer that is not pure non-use. The review's domain-level evidence (67–75% retained at a
  year, then a permanent floor) points the same way.
- **Forgetting made the registered expertise-reversal test work.** Once older components decay while
  unused, the P4 unit's content is automated by some learners and not others, and the registered
  comparison shows the reversal on seed 0 and nearly on seed 1, as the v2 diagnostic predicted.
- **New facts are forgotten too fast for the testing effect to show.** With literature-default
  stability parameters, recall a week after one study session is 8–11% whether facts were tested or
  restudied; at that floor the comparison is noise (d = .00 and .29 on two seeds). Same-session
  retrievals add little stability under FSRS's own logic; the laboratory effect needs either higher
  initial encoding of studied facts or the threshold effect (Kornell et al. 2011), which this model
  does not have.
- **The first v4 run showed the test-form artefact.** Summer loss came out .32 and .08 on two seeds
  because each test drew a new random form; with one form before and after, both seeds give .28. Real
  summer-loss estimates carry the same risk (von Hippel & Hamrock 2019).

## v3: what moved and what did not

v3 added four structures, each aimed at a v2 failure (change log below). Statistics for seeds 0 / 1:

| Pattern | v2 | v3 | Moved? |
|---|---|---|---|
| P5 rich-task person × task | .13 / .13 | .30 / .29 | yes, not yet in band (.45–.85) |
| P10 spurt; variability ratio | .034 / .038; .97 / .97 | .032 / .030; .96 / .94 | no |
| P7a item ratio | .28 / .32 | .36 / .36 | worse |
| P9 testing effect (built in) | −.21 / −.02 | −.15 / .00 | no |
| P7b level ratio | 1.10 / 1.11 | 1.04 / 1.06 | barely |
| P8 pre–post | .76 / .74 | .74 / .75 | no |
| P1 share (must not break) | 1.01 / 1.01 | 1.00 / .96 | held |

- **Load is a person-level factor in complex tasks.** Decomposing a rich-task score at day 360: the
  overload penalty has SD 1.45 against 0.78 for component level, and 53% of learners are overloaded.
  Because overload depends on a learner's capacity and how much they have automated overall, it acts
  as a general ability for complex tasks and keeps persons dominant. Task-class knowledge added to the
  score directly (v3) left persons at 76%; acting through load, as a chunked schema for the whole task
  (v3b), it cut persons to 66% and doubled person × task. The rest of the gap is probably task-by-day
  variation, Shavelson's largest component (59%), which a single-occasion G-study cannot separate.
- **P10's statistic is too weak for this data's density.** With about one composite attempt a day,
  daily accuracy is 0 or 1, so a mixture of strategies cannot show as extra variance. A real test needs
  several attempts a day on the same kind of item, or a statistic built on strategies, not accuracy.
- **The model has no account of learning a new fact.** The testing-effect experiment uses new facts
  that learners recall only about 27% of the time right after studying, because item memory sits on top
  of skill level. Retrieval-effort traces did not rescue it, and made practice-log item memory more
  persistent. v4 rebuilds the item layer from the forgetting reviews.
- **Engagement episodes lasting weeks did not produce enough drift.** Something in real learners
  changes their standing over a month far more than motivation, persistent state or engagement do here.

## What the failures say about the theory

1. **Rich tasks need learner state that short items do not sample (P5).** A rich task draws on
   several components, so a learner's component profile averages out and the learner's level
   dominates: persons carry 81% of rich-task variance in the model, while real performance
   assessments put 48–82% in person × task (Shavelson et al. 1993). Giving every rich task its own setting, with each learner's own
   experience of 24 settings at an a-priori size, moved nothing. P1 (one level carries short-item
   forecasts) and P5 (task-specific variance dominates rich tasks) can both hold only if rich-task
   performance draws on knowledge of the whole task (its procedure, materials, integration) or on
   state that day that interacts with the task, at a size comparable to the domain level. This is
   the largest open question the model has, and it matches doctors' case specificity (Norman et al.
   1985).
2. **Learners' standing hardly drifts (P7b, P8).** Forecasting power does not fall with lag (the
   level estimated 21 school days back forecasts as well as one estimated a day back; diagnostics show
   a flat curve from lag 1 to 42) and pre–post correlation is .74–.76 against .53. Neither motivation
   that follows self-concept nor state that persists with a 10-day half-life produced enough drift.
   Real learners' rates of learning change over weeks for reasons the model does not hold.
3. **Item memory cannot be one durable trace (P7a against P9).** The durable part of item memory is
   already too persistent for practice logs (the advantage of a repeated item at 3 days is 28–32% of
   its advantage at 1 day, against at most 20%) yet far too weak for the testing effect. A durable
   trace that grows with the effort of retrieval would resolve both: spaced, effortful retrieval in the
   laboratory builds a lasting trace, massed repeats in logs build little (Pyc & Rawson 2009,
   https://doi.org/10.1016/j.jml.2009.01.004). Not yet built.
4. **Transitions are too smooth (P10).** Forming a chunk gives a small spurt and no rise in
   variability. The model has no mixture of strategies (Siegler & Crowley 1991), which is what makes
   performance vary before a change.
5. **Expertise reversal is a matter of who has automated the unit's content (P4).** The registered
   comparison used a unit (science components 3 and 4 at day 270) that almost every learner had
   already automated (median unautomated elements 0; 66% had chunked the pair), so assistance only
   displaced practice. Grouped by automation of a unit's own content instead, the model shows the
   reversal in true learning: d = +0.28 for learners facing three or more unautomated elements and
   −1.13 for those facing none (`out/diagnostics-v2.json`; a diagnostic, not a registered result).
   Any real test must choose content that is new to some learners and automated by others.
6. **The general factor here is mostly a common cause.** P1 and P2 passed only after v1 added
   learning from lessons that depends on capacity and on related knowledge. Cross-domain coupling in
   the model is weak (base coupling 0.08), and chess training raised chess levels by 0.55 without
   transfer even at 26 weeks. So v2 reproduces the general-factor patterns mainly through shared
   capacity, home and learning rate. A mutualism-heavy rival has not been run; it may pass the same
   patterns, and Phase 2 must find data that separates them.

## Change log

Every change after v0 is structural and was prompted by a named failure; numbers were not tuned to
pass a band.

| Version | Change | Prompted by |
|---|---|---|
| v0 (before any pattern) | Effective limit changed from (1 − c)·K + Mθ to the standard mutualism K + Mθ, with ability on a log scale: the first smoke test saturated taught components at 0.36 and gave 39% accuracy | smoke test, not a pattern |
| v0 harness | P7b's domain level adjusted for item difficulty, as the real study's level was model-based; raw accuracy is confounded with curriculum position (v0 ratio 4.75 → 3.27) | P7b |
| v1 | Lessons whose gain depends on capacity and related knowledge; learning rate from capacity and motivation; elements inside an unmastered component | P1, P2; P7b; P4 |
| v2 | Self-concept compared by domain distance; persistent state with a 10-day half-life; 24 settings for rich tasks | P2; P7b, P8; P5 |
| v2 harness | P4 unit changed to content some learners already know (components 3–4); the v0–v1 unit was introduced that day | P4 |
| v3 | Task-class knowledge and early wrong turns in rich tasks; mixed strategies before a chunk; retrieval-effort durable trace; engagement episodes (8-week half-life) moving effort and learning rate | P5; P10; P7a, P9; P7b, P8 |
| v3 fix | Task-class knowledge was sized from starting limits, far smaller than the stated claim (same spread as the realised level); rescaled | implementation error |
| v3b | Task-class knowledge acts through load (a schema for the whole task) instead of being added to the score | P5: decomposition showed load dominating |
| correction | P7's sources corrected in PREREGISTRATION.md: P7b's target was misattributed and measures skill-local staleness; P7b reported as target in doubt from v4 | repo forgetting survey |
| v4 | Item memory: short boost plus durable power-law stability grown by effortful success; components forget only while unused (hyperbolic, half in 195 days, floor); summer break; v0–v3 slow trace and flat decay removed | forgetting reviews; P7a, P9; P13 registered first |
| v4 harness | P9 rebuilt on the new item memory, with new facts as pure item memory; P13 uses one test form before and after the break | P9; P13 first run |
| v5a | Response times; transitions as discovery and takeover of a second route; attachment-gated lessons; misconceptions and trap items; item features; hints, bottom-out answers and AI support | V5-DESIGN.md A–E; T1, C4, D1, Z1, Z3 registered first |
| v5a2 | A hint supplies 1 logit of knowledge as well as removing load | Z1: hint AI did not raise practice |
| v5b | Four achievement goals per domain with weekly dynamics; help requests, gaming bursts, careless errors, skipped work and answer harvesting driven by goals, value, frustration and prior level | V5-DESIGN.md F–G; G1–G4, H1, S1 registered first |
| v5b2 | One scale (0.3) on every motivation-to-behaviour link, calibrated on G1 | v5b: relations 2–4 times real size; runaway self-concept loop |
| v5c | Friends, peer help, teachers who know misconceptions, parents' homework help, class discussion; monitoring accuracy rising with level; stable gaming and harvesting dispositions | V5-DESIGN.md H; M1–M4, TK, PH registered first; v5b's G2, H1, S1 |
| v5c harness | P9's retrieval and restudy arms counterbalanced across learners | P9: item draw swung d from .08 to .74 between seeds |
| v5c2 | Answers in discussion carry a reason (understanding, or a weaker misconception); bare answers from a central source; mutual friendships with varying sociability; help to a friend weighted by their level | M1 asymmetry, M3 central source, M4 reciprocity and isolates |
| v5c3 | A reason counts as far as the pair can follow it | M2: with reasons, balanced pairs never regressed |
| v7i | Labile and durable stores per component (switched off from v7j) | LD, LE, SP1 |
| v7j | Attribution expectancy from domain self-concept | AT2 |
| v7g | Relational peer support in belonging; generation rate scales with capacity on open tasks | B2; NW-a |
| v7h | Spacing gain grows with retrieval difficulty (success only); rapid guessing at low expectancy | SP1; C4m bottom |
| v7f | Spaced retrieval lengthens a component's half-life | P13, IL1, gap 3; SP1 registered first |
| v7e | Option choice by elimination on multiple-choice trap items; C4m | C4t; registered first |
| v7d | Known state with a 5% slip mixed into the short-item response; C4 harness on trap items | C4; SL1, C4t registered first |
| v7c | Schema cue per learner, component and framing raised by refutation, teachers who know the misconception and corrected errors; hypercorrection | KP-a, KP-b, C4; RF1 registered first |
| v7b | Adolescence: multi-year cohort, pubertal timing, peer weight, stage–environment fit, teacher support feeding value, fading optimism; K-8 vs middle-school branch | maintainer's question; K5; five patterns registered first |
| v7b2 | Middle-school classes re-formed at random | AD2 reversed |
| v7a | Rival fixes for over-predictable learners, behind a switch: test-day state, practice–test mismatch, drifting learning rate; signatures to separate them | P8; three rivals registered first |
| correction | P8a's target recorded as in doubt: the harness's analogue is a standardised test given twice (MAP .85–.89), not a meta-analytic average over instruments | v7a |
| v7a2 | Test-day state at SD 0.4, bounded by real retest stability | P8b; v7a's retest |
| v6d | Open and wicked tasks on an NK landscape, searched with knowledge, capacity-dependent judgement and an exploration temperature; raters with different goal weights (year unchanged) | V6-DESIGN.md N, W; four patterns registered first |
| v6c | Misconceptions as intuitive fragments shared across components, with separate cueing priority in school and everyday framing; everyday framing cues the schema less | V6-DESIGN.md K; four patterns registered first |
| v6c2 | School practice is school-framed; a stable readout threshold per learner, fragment and framing | KP-a; KP-g |
| v6b | Attribution of outcomes (style, mindset, confidence, difficulty, error climate, self-serving bias) moving self-concept, goals, effort and value; quitting after errors | V6-DESIGN.md A; eight patterns registered first |
| v6a | Familiarity beside strength; retrieval-dependent learning; transfer span; discrimination between neighbouring components; lesson kinds (case, comparison, invention) | V6-DESIGN.md L, T, D; ten patterns registered first |
| v6a2 | Multiple-choice lures; learning grows with retrieval difficulty; transfer gated by noticing | LA, LC; LD, LE; TF, TG |
| v5d | Belonging (affordance × appraisal), identity, identity-weighted goal pull and effort, protest, agentic engagement moving teacher support, class practices by conformity, a peer norm against visible effort | V5-DESIGN.md J; B1, B2, W1, N1, N2 registered first |

## Next

v6 has built every part of V6-DESIGN.md:
- levels of mastery;
- discrimination;
- transfer span;
- attribution and persistence;
- knowledge in pieces;
- novelty and wicked tasks.

The failures since v5 point to a short list of structural gaps, roughly in order of how many
patterns each blocks:

1. **Learners are too predictable** — resolved in v7a as mostly a target mismatch (MAP fall–spring .85–.89). What remains is that prior level predicts gains (+.13 to +.18 against −.06); test-day state of the size real retest data allow removes most of it. Each loop
   from standing to motivation (goals, belonging, attribution, persistence) has made it worse. The
   model needs variation that the end test does not share:
   - state on the test day;
   - a mismatch between what is practised and what is tested;
   - change in the learner that is not driven by standing.
2. **No unit at the grain of one session's schema.** Items do not transfer and components move slowly,
   so lab-scale experiments (retrieval practice, recall vs recognition practice) show nothing (LD, LE).
3. **No spacing effect at the component level, and the wrong shape of forgetting.**
   - The interleaving benefit does not grow with delay (IL1).
   - Summer loss is too large (P13).
   - Recall after a year is too high (LB).
4. **Conceptual instruction is too weak** — partly fixed in v7c (schema cue); the remaining limit is that the response model makes too many random errors among learners who know the component (C4). Strong courses end 44% expert (real 66%), everyday framing
   costs little (KP-a, KP-b), and able learners' errors are rarely systematic (C4).
5. **Motivation's cues are too general.**
   - Attributions are too consistent across domains (AT2).
   - The self-serving gap is doubled by expectation (AT1).
   - Quitting comes only from errors, when it also follows boredom and other demands (PS2).
6. **Peers are helpers, not relationships.**
   - Help received marks struggle, not belonging (B2).
   - Ties are all one-way or all mutual (M4).
   - Whether reasons or confidence persuade is a population question (M1 against M2), for real data
     to settle.
7. **Generation rate is not a learner property** (NW-a), and the open tasks are too hard to show
   entrenchment (NW-c).

**Phase 2:** for each of these, use the simulator to find the data that would separate the rival
fixes, before changing the model again.

Adolescence (v7b) adds: the middle-school drop needs costs beyond motivation (instruction, time on task, many changes at once), and low-level classes must carry costs that outweigh the comparison benefit.

## Coupling vs a refitted common cause: separability (rival_coupling_cc.py, 10 Nov 2026)

**Asked.** Can any statistic measurable in a realistic study of children aged 8-11 tell the coupling mechanism
(L = k_tilde + M theta) from a properly refitted common-cause rival? The pre-registration and Amendment 1, which takes
the cross-family review's fixes, are in the script's docstring. Verdicts: SEPARABLE / NOT-SEPARABLE-AT-REALISTIC-N /
RIVAL-NOT-FITTABLE.

**Found while pre-registering.** At exactly C_COUPLING 0, anchor_strength is 0/1e-9 = 0 for every learner. That
collapses lesson encoding to .358 and shortens every forgetting half-life to .74x. So the existing exact-0 arms
(traces/intervention_response.py common_cause_only, traces/c2_ablations.py coup0, a working note not in this repository coup0)
removed encoding as well as coupling. The experiment uses explicit switches instead: GROWTH_COUP 0 makes L equal to
k_tilde; ANCHOR 0 sets anchors to their cross-learner mean. All four switch tests (t1-t4) and the patterns.py
whitelist identity check pass (out/rival-coupling-cc/checks.json).

**Came back: the factorial stopped the study before the refit (Amendment 1's material-change rule (ii)).**
The design was 2 x 2 (growth coupling x anchor encoding) plus the exact-zero arm, learner factor unrefitted, spent seeds
10-19, worlds at the counted designs' sizes (N 405 and N 600). Aggregates: out/rival-coupling-cc/factorial.json.
- **S1 (tutor maths q4, measure the untaught neighbour q2) carries no coupling signal.** On latent theta, all learners,
  N 600, coupling minus strict common cause is -0.003 control-SD units (paired z -1.19, 10 worlds). The latent
  neighbour effect is between -0.001 and +0.007 SD in every cell.
- **The observed neighbour effect is about -.025 SD in every cell**, with or without coupling. A route all models
  share produces it. The theta/L readout's own contribution under coupling is -.0016. Nothing is manufactured or
  reversed by the coupling readout.
- **The observed-score RI-CLPM (S2, descriptive) is misspecified.** The maths-verbal within-person cross-lag reads
  +.38 to +.39 in every cell, including no coupling at all (latent .14-.22). It cannot be read as coupling.
- **Where the models do differ, descriptively, at N 600 with all learners.** These cells are unrefitted, and the
  refit may absorb any of the differences:

  | Statistic | Coupling | No growth coupling |
  |---|---|---|
  | Persistence of B's own tutoring gain at day 359 (latent) | .385-.401 | .317-.329 |
  | Direct tutoring effect d_AA, latent | .96-.98 | .78-.81 |
  | Direct tutoring effect d_AA, observed | .644-.662 | .676-.684 |
  | P13_summer_loss (N 500) | .18-.19 | .26-.27 |

  The theta/L readout reverses the sign of the d_AA difference on observed scores.
- **Anchor-only effect (pre-stated rule):** appreciable on S1 at C1 (observed -.095, .70 SD_n, z -2.3) and on F5_sd
  (+.0048 against a tolerance of .0040, z 5.1). So the rival would be "zero growth coupling with retained anchor
  encoding". The C1 hit rests on 10 noisy worlds (SD_n .14).
- **Deviation, disclosed:** patterns.py fails at N 500 seed 12 in every cell, the unpatched base included
  (es1_answers: np.stack of an empty list). This is a pre-existing harness fault. The patterns rows use spent seeds 10,
  11 and 13.

**Status.** No refit, floor or separation was run, and there is no verdict. Since growth coupling moves S1 by nothing
measurable even unrefitted, S1 cannot separate. Ages 8-11 have no counted panel design, so S2 is descriptive, and the
observed-score RI-CLPM is biased upward by about .2-.25 regardless. The decision is back with the coordinator. A
persistence (fade-out) statistic or the direct-effect size are the visible candidates, but either needs its own
registration and review.

## Fade-out separability: persistence of a tutoring gain (rival_coupling_fadeout.py, 10 Nov 2026)

**Asked.** Does the persistence of a tutored gain separate growth coupling from a refitted rival with no growth
coupling (GC0-AE1, anchor encoding kept), at the sample size of a published follow-up trial in ages 8-11?
- The pre-registration went through eight amendments, each taken from a cross-family review or an independent freeze
  check. Design-search file: reviews/2026-11-10-followup-designs.yaml.
- Primary design: Fuchs et al. 2023 (grades 4-5, 44 tutored vs 21 control at the one-year follow-up).
- Primary statistic: the delayed B contrast Delta_T1, with a matched-immediate-effect gate and both a random and an
  outcome-dependent attrition scenario.
- E1 (Powell et al. 2022) is secondary.
- The mapping, rules and code were frozen at an earlier commit by an independent checker.

**Came back: stopped before the floor. No counted run, no verdict.** The shared refit (rival_coupling_cc) passed its
6-hour stop before tier 2 could finish (out/rival-coupling-fadeout/STOP.json).
- Tier 1 found no setting reaching GO on the calibration rows.
  - Round 1 (246 runs) passed the emulator gate.
  - Direct full-size runs at the 3 best round-2 points missed. GEN_B was then extended once under the bound rule.
  - Direct runs at the 3 best post-extension points also missed. The best (e23) passes P13, P2, F3, F4 and F5 and
    misses only the two-year gain F6 (-2.9 tolerances).
- Tier 2 (KC_HALF free): round 1 (240 runs) passed the emulator gate. Round 2 stopped at 144 of 180 runs.
  Confirmation was not run.
- RIVAL-NOT-FITTABLE is not reached: Amendment 1 A6 (iii) needs tier 2's direct checks.
- The freeze hashes matched at the stop (recorded in STOP.json).

**Next.** Resuming needs a recorded decision past the 6-hour refit stop. The remaining tier-2 round-2 runs, its
confirmation, then the frozen order (E2 floor, then the decisive rig) would take about 2-3 h on 3 cores.

**Resumed under the recorded extension (reviews/2026-11-10-fadeout-extension.md), verdict: RIVAL-NOT-FITTABLE.**
- The refit resumed at 20:22 UTC and finished at 20:52, using 0.5 of its 4 h.
- Tier 2 (KC_HALF free): round 2 completed; then direct full-size runs at its 3 best points on seeds 0-4.
- None reached GO. Best worst-row misses: 2.6, 4.4 and 5.3 tolerances. The binding rows are the level, spread and
  gain rows F4, F5 and F6; P13 passes everywhere.
- The frozen report_rig wrote the verdict from t2confirm.json, so no floor, rig or persistence statistic was computed.
- Frozen hashes matched at the verdict (out/rival-coupling-fadeout/RESULT.json).

**How far the verdict reaches.** It means the bounded search failed, not that no rival exists.
- Each tier-2 best point has influential constants at box edges (GEN_B, K_EPS, KC_HALF), and A6 allows one bound
  extension only, already used in tier 1.
- The round-2 point that passed every row at N 500 (r23) missed level and spread at full size.
- The search also matched the rival to the coupling model's own marginal rows. Coupling's level, spread and gain
  pattern is what a learner factor plus retention could not reproduce here.

## Phase self-check: stagewise or smooth at the learner level (phase_selfcheck.py, 10 Nov 2026)

**Asked.** Does the whole model make individual learners change stagewise (catastrophe flags: sudden jumps,
bimodality, inaccessibility, anomalous variance, critical slowing, hysteresis, divergence), or is it smooth? Means and
correlations cannot tell; the answer decides whether distributional targets, a bimodal-persistence check and a
stage-model rival are worth building.
- Pre-registered in the script's docstring, with two amendments, each taken from a cross-family review
  (reviews/2026-11-10-adversary-phase-selfcheck.md and -amendment1.md).
- Every flag is computed on the latent theta/L and on observed short-item correctness.
- A synthetic floor sets each detector's threshold and power. A detector that fails the floor is not used.
- The whole verdict pipeline must also separate seven rival classes before it may speak.
- Base model at defaults, N 500, seeds 0-4. Followed: positions 0-2 of the four taught domains, through first
  learning, the summer and year-2 review. No held-out target statistic was computed; nothing is aligned on chunk
  formation.

**Came back: SMOOTH**, on all 5 seeds. No flag fired on the latent state or on observed scores.
- Matched noise: daily-increment CV 1.40 (generator cv 1.22), 1.9 attempts a day per component.
- Latent sudden jump (used: FPR ≤ .02, power 1.00 even at a 20% stagewise share): 0 to 0.6% of trajectories
  have one day carrying 40% of the rise. The threshold is 11%.
- Latent inaccessibility (used: power 1.00 at 50%, 0 at 20%): on average 28% of learners sit in the middle third of
  their own rise. The firing threshold is 19% or less, so the middle states are occupied.
- Lesson split (used): bimodal on 0-3 of 12 components per seed, mostly position 0 (day 0, lesson encoded or not).
  It never reaches 6 of 12.
- Path dependence (observed; used): relearning accuracy at matched theta/L is +0.02 (range −0.01 to +0.05).
  The latent version is not used (power .40).
- Detectors that failed the floor and were not used:
  - latent bimodality: no power, because steps at random times give unbalanced mixtures;
  - divergence: the two-rate smooth null fills every stratum;
  - latent anomalous variance;
  - latent critical slowing: power .78, just under .80;
  - every observed detector: weekly accuracy at about 1.9 attempts a day cannot see a latent step even with a linear
    readout.
- So the readout question (READOUT-ONLY STEPS) cannot be tested at this practice density: the threshold readout
  stays unexamined in observed data.
- Pipeline check: all 20 synthetic models in each smooth class (A, B, H, threshold-readout R, lesson split) read
  SMOOTH; all 20 in each stagewise class read STAGEWISE. So SMOOTH is issued without "low power".
- No ablation was run: the registration runs them only after a STAGEWISE or MIXED verdict.

**What it implies.**
- *Distributional and trajectory-shape targets* would discriminate. The model predicts unimodal, jump-free learner
  paths, so a stage-model rival makes a different prediction there. But they are only worth building on corpora far
  denser per learner and component than this practice schedule: at about 2 attempts a day, observed accuracy could
  not see a planted step.
- *Fade-out persistence* in this model is smooth decay toward a floor, not a split into learners who keep and
  learners who lose. A bimodal-persistence check would read unimodal here, so it tests a stage rival rather than this
  model's own mechanism.
- *A stage-model rival* is worth building as a real alternative (the base cannot produce it). Its separation from
  this model will have to come from dense within-learner series, not from means.

Files: `out/phase-selfcheck/floor-grid.json` (grid floor, run before the world; its latent path-dependence power of 0 came
from a bootstrap-count bug, fixed before the world run, so the matched floor's .40 is the one that counts),
`out/phase-selfcheck/floor-matched.json`, `out/phase-selfcheck/RESULT.json`. Per-run arrays are in
`out/phase-selfcheck/runs/` (gitignored; 27 s a run).

## Size invariance: does the simulator's output depend on world size? (size_invariance.py, 10 Nov 2026)

**Asked.** The rival_coupling_cc refit found full size (N 1,500, seeds 0-4) higher than N 500 (seeds 0-2) on F4-F6 and
P13 in 9 of 9 settings. Is that a size effect, and if so, is it in the statistic or in the dynamics? The
pre-registration, Amendment 1 (two cross-family reviews: reviews/2026-11-10-adversary-size-invariance*.md) and
Deviation 1 are in the script's docstring. Aggregate: out/size-invariance/result.json; per-world files in runs/.

**Code reading.** No step on the fit rows' path depends on N or on the number of classes in expectation.
- All six rows are learner-level moments: no percentile cut, no fixed-count selection, no within-world rank.
- The test forms are the same items in every world.
- What does scale with world size is variance. Classes draw their own incentive, climate, affordance, warmth and
  teacher knowledge, so a world mean of any of them has variance 1 / (number of classes). The class incentive enters
  every practice and test effort (world.py:1535, 2525).
- The 9 pairs were not 9 replicates. Every setting used the same seeds and nearly the same draws, and N 500 seed 1 is
  low on F4-F6 in all of them.
- One fixed-count step does exist, off the fit rows: patterns.py:1866 (p5_p6_rich) draws 400 learners, so patterns.py
  fails below N 400 (Deviation 1). P13 and P2 were tested over N 500-3,000, and their branch mirrors over 250-3,000.

**Came back. Verdict (written by the code): UNRESOLVED.** The design could not detect a 2-tolerance trend for 11 of
12 rows (FL1 power .15-.71 against the required .80), so those rows are INSTRUMENT FAILED. One row clears its floor:
base F3, SIZE-INVARIANT-2T (Delta -0.45 tol, SE 0.50). The attribution controls passed: FL2 (planted dynamics, E +4.3
tol, subsample shift 0) and FL3 (planted fixed-count statistic, share .90). No row was SIZE-DEPENDENT, so no
attribution or switch run was triggered.

What the worlds show, described but not counted:
- **No monotone size trend.** Base F4 by N 250, 500, 1,000, 1,500 and 3,000 reads .381, .368, .380, .379 and .372.
  N 500 is the low cell, and N 250 and N 1,000 match full size. The rival shows the same pattern (.405, .384, .403,
  .400, .391). Full-range slopes are -0.4 to -0.5 tol for F4 and F6.
- **Between-world SD falls steeply with N.** The slope of ln SD on ln N is about -0.7 to -0.9 for F4-F6 and P2.
- **The class-incentive world mean carries much of the world-to-world spread.** Across the 25 base worlds,
  corr(F4, mean incentive) is .69. Its world SD is .067 at 20 classes and .039 at 60, worth about 1.1 and 0.6 F4
  tolerances.
- **Class composition does not change with N.** The ICC of h is .50-.51 at every N. The class ICC of day-360 scores
  is .004-.013.
- **Secondary, not counted.** Adjusting for the three class-draw means turns the F4 slope to +1.9 tol and the F5 slope
  to +1.5 tol. A small genuine N effect is therefore not excluded.

**What follows.** The refit's shift is what one unlucky draw of three small worlds looks like under (c): larger
between-world variance at small N, shared by settings that use the same seeds. It is not a demonstrated bias.
No harness fix is indicated. The comparison rule should change:
- compare model values only at the same N and seeds (common random numbers);
- take tolerances and residual SDs at the N being compared, never full-size SDs for a small-world screen.
Bounding a bias below 2 tol needs more than 5 worlds per N, which means seeds outside 0-4: a decision for the
coordinator.

## Wide-box refit of the no-coupling rival (rival_coupling_widebox.py, 10-11 Nov 2026)

**Asked.** The fade-out study's RIVAL-NOT-FITTABLE was a bounded-search result: tier 2's best points sat at box edges.
With those edges widened by a stated rule, does a no-coupling rival (GC0-AE1, KC_HALF free) reach GO on the
calibration rows?
- Registration: three amendments, after a cross-family review and an independent freeze at an earlier commit.
- Wrapper: a thin layer over the frozen fade-out and cc code.
- Screen: a bias-corrected N 500 screen, then full-size round 2 and confirmation on unspent seeds 92-96.

**Came back: GO NOT FOUND (screen coverage failed). No floor or rig was run.**
- Run: round 1 (120 points) and three plants; round 2 at full size (30 points x seeds 0-2); confirmation of the best
  3 on seeds 92-96. Refit time 3.9 h of the 8 h stop, with one container restart and one tool-limit relaunch, both
  resumed from markers.
- Hash checks matched at round 1, at the resume and at the verdict (out/rival-coupling-widebox/hashcheck-*.json).
- Emulators: all six rows trusted (R^2 .90-.97). 0.6% of the box was not implausible.
- Bias correction: transferred at every plant (all |z| <= 2.5).
- Coverage: P_old and P_new were covered. The interior plant P_int was kept by the screen, but the nearest selected
  point was 0.515 from it against d* = 0.479. Its target region spans 18% of the box. This failure sets the verdict
  wording.
- No GO. Round 2's best full-size points missed by 2.75-3.0 tolerances. Confirmation's three points missed by 3.7,
  4.2 and 4.4. The binding rows are level, spread and gain (F4-F6), and for one point P2/F3; P13 passes everywhere.

**How far the verdict reaches.** This does not establish that no rival exists (Amendment 1 (1)), and the coverage
failure weakens the no-GO further. Across tier 1, tier 2 and the wide box, the same rows bind: a learner factor plus
free retention has not reproduced the coupling model's level, spread and gain together. Any GO would have matched the
calibration rows by construction. No persistence statistic exists for any rival.

## Discrimination re-run: are held-out targets moved by the mechanisms? (discrimination_v2.py, 11 Nov 2026)

**Asked.** Does each held-out target's `discriminating` value (moved at |z| >= 3 by some but not every ablation) still
hold on the current base, with more seeds, with the coupling ablation split into its two parts, and for the four IAFM
targets that were never computed? This is exploration on spent seeds, and the design was committed before any run
. Base: world defaults plus HARNESS_1101, 1101B and IAFM at full size, seeds 0-9. 20 ablations on seeds
0-4: consolidate's 18 non-coupling arms, plus `no_growth_coupling` (limit = k_tilde) and `no_anchor_encoding`
(per-learner anchor replaced by the cross-learner mean). Both switches come from rival_coupling_cc.install and are
asserted in every job. They replace `no_coupling`, which was C = .05, not 0: the old arm was not the exact-zero
confound, but it was not a clean switch either.

**Floor.** We planted shifts in base-only pseudo-ablations (all 252 splits of 10 seeds into 5 + 5, unpaired, so the
noise is the conservative case). All 44 held-out keys pass. False positives at zero shift were 0. A 4-SD shift was
detected .91-.95 of the time with the right sign, and a 3.5-SD shift .75-.80. The detectable shift is 4 base SDs at
5 paired seeds. With 2 seeds it was about 3.8 SD at 80% by the analytic argument. The 3-SD threshold is an effect size,
so the main gain from more seeds is a stable base SD (9 df against 4).

**Came back** (out/discrimination-v2/result.json; staged as `discriminating_staged` in targets.yaml, and
`target_registry.py --summary` prints the funnel with it). 7 of 44 held-out values change:
- **yes -> no:** G2_partial and P1_gain_1101b. G2_partial's largest move is no_goals [sealed], down from 1 ablation
  on 2 Nov. P1_gain_1101b's largest move is [sealed]. On 2 Nov it was moved by no_goals, no_attribution and no_peers;
  today all three read about 1.8-2.0 SD, which is reliable by paired t but under 3 SD.
- **no -> yes:** G4_wa. no_goals moves it by [sealed], a borderline result.
- **unspecified -> yes:** the four IAFM keys. They are moved by no_peers (theta -10.2, delta +8.1) and no_familiarity
  (theta -4.2, delta -6.5). The _below_mastery and _positive keys are the same numbers as theta and delta.
- The 13 other "no" keys stay "no" at adequate power: none comes near. The largest |z| is [sealed] (AT1_d), and most
  are below 1.7.
- Coupling split: `no_anchor_encoding` moves no held-out key (its largest move is P4_expert [sealed]).
  `no_growth_coupling` moves D1_interactivity, KPg_gap, LF_rt, NWa_r and P4_expert, the same keys as the old [sealed] arm.
  The exception is P8_pre_post, which drops to [sealed]. No value changes because of the split.
- Borderline moves (|z| 3-[sealed]), where a single ablation decides "yes": G4_map, G4_wa and IL1_d1.

**Funnel.** The live headline is unchanged at 4 age-matched -> 4 discriminating. Counted and credited at any age:
26 -> [sealed] With the staged age matches also adopted: 21 -> 14 discriminating (was 15; P1_gain_1101b drops out), and the
test-capable set loses P1_gain_1101b.

## AT4_r single-mechanism test with a reverse-causation rival (rival_attribution_rc.py, 11 Nov 2026; FROZEN, not run)

**Asked.** For attribution-persistence and its held-out target AT4_r (corr of mindset with the end-of-run maths test;
staged band [.16, .23] read as centre .195, sd .0179, cut 3): (Q1) does the full model fall in the band; (Q2) does
switching the attribution path off move AT4_r below it, signed; (Q3) does a reverse-causation rival, refitted on tuned
rows only, reproduce AT4_r as well?
- Rival R1 (the main session's decided rival, designed here because it had not been built): mindset has no effect
  (MS_W 0) and is formed from an exponentially weighted maths success index (half-lives inf, 180, 60, 20; inf is the
  entry common cause). R2: a home common cause (mindset from h; Claro et al. 2016). The loading is identified by no
  tuned row, so Q3 reports a reproduction set, never a fitted rival. The main session must confirm R1 is what it meant.
- Q2 arms are narrow switches installed from the file (Q_AB; AB_BETA/AB_PAV/HELP_TAU/EFF_TAU; EXT_VAL; MS_W), each
  checked to move only its constants; the registered no_attribution bundle (seven constants, Q_RUN among them) is
  reported as a bundle and, with MS_W 0, as a wiring check (mindset inert by construction).
- AT4_r is a concurrent correlation and is NOT direction-capable: the study can show equifinality, not causation.

**Came back (floor and checks only; spent seeds 20-27; out/rival-attribution-rc/floor.json).** Identity checks pass
(mindset inert under MS_W 0 and the bundle; hooks read-only). FL1 passes: a planted trait at r .180 lands in band at
10 seeds every time, a null trait (r -.024) falls below it every time. FL2: static formations (R1 H inf, R2) cannot
reach r [sealed] (max [sealed]); updating formations reach it at loading about [sealed], where the AT4_r statistic matches the
forward plant (paired z -0.1 to +0.9). Entry association, achievement-predicted mindset change and the prior-controlled
prospective correlation are none of them clean direction signatures; an intervention on mindset is.
Cross-family review (reviews/2026-11-11-adversary-rival-attribution-rc.md) and five freeze passes
(reviews/2026-11-11-freeze-rival-attribution-rc.md): Amendments 1-6. **Frozen at an earlier commit**, sha256
0a98d2dd2f7793d002587593cb8fdc1c5f65a74c3d89b7efdb81304b3f29bc9d. Seeds 148-177 reserved (148-157 counted). The counted
run (about 420-730 core-min) waits for the main session's registration (out/rival-attribution-rc/registration.json).
