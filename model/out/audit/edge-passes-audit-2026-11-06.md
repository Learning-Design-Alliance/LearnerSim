# Fresh-eyes level 1-4 audit of two edge passes (6 Nov 2026)

Auditor: a fresh agent (claude/unspecified) with no part in the rig-1 work, briefed by the main session under PROCESS 28
and ("rungs recorded now, reverting if the audit does not stand"). Spent seeds only; one core at nice 19; nothing
under the programme's private research folder, `out/sealed/`, `out/reflight-integrity/` or any `reflight.PINNED` file was read or written. No
decision-log write and no `mechanisms.yaml` edit: the decision line at the end is a proposal.

## Order of work, and what was blind

1. Read PLAYBOOK §1, PROCESS 28/41/42 and decisions only.
2. **Priors committed before any harness or output was opened**: `out/audit/edge-passes-audit-2026-11-06-priors.md`
   (landed in an earlier commit, 23:19 UTC, an auto-commit that raced this agent's own commit of the same file; the file is
   unchanged since). P(pass stands) .27 (attribution-persistence) and .28 (belonging-identity).
3. Then read both harnesses, their READMEs and outputs, and the two rows of `targets.yaml`.
4. The level rules below were written after step 3 and before any reproduction number was read. Not blind to the
   recorded model values: those are stated in itself. The level-3 rule for B1 (the row choice) was worked out
   with the recorded .287 already known. That is unavoidable for an edge audit, and it is why the route back for each
   defect is a band derived by a **blind** agent, not by this auditor.

## Rules per level (written before the reproductions)

- **L1 plumbing.** Arms are the registered ones (constants as stated in the rules). Seeds are spent and are the
  registered set. The statistic is computed on the right rows (maths, end of run). Re-running the committed harness on
  the same seeds reproduces the recorded per-seed values to floating-point equality (|diff| < 1e-12). Fails otherwise.
- **L2 estimand.** The harness statistic equals `targets.yaml`'s `harness.statistic` and the function it names
  (`patterns.v6b_end` / `patterns.v5d_end`), including the sign convention of both variables and the direction of the
  band. Fails on any mismatch that is not declared in the row.
- **L3 target.** The verdict must hold when (a) the model value and the band are on the same reliability scale (  P8 precedent: latent against latent, or observed against observed, using the source's printed reliabilities, or
  a stated plausible range where the source prints none); (b) the band comes from the source row whose instrument and
  temporal scope match the harness estimand, built the way the current band is built. If the pass fails under (a) at
  the source's printed reliabilities, or fails under (b) on a row the source prints, level 3 fails. Provisional and
  off-age status are reported, but do not fail the level by themselves (already marks the rung provisional).
- **L4 floor.** A planted effect at about the target's size (and one at the distance from zero of the edge) is
  recovered (within 2 SE of truth) and separated from the null (at 3 SE or more), on the instrument as run.
- **Edge spread** (reported, not a level). Per-seed values of the deciding statistic on the registered seeds and on
  every other spent seed the budget allowed, and how many fall outside the band.

## attribution-persistence: AT3_quit alone [sealed] against [[sealed], [sealed]]

Harness `traces/attribution_rig.py`, rules `traces/attribution_rig.md` (rules, amendment 1),
outputs `traces/attribution_rig/{floor,floor-run1,rig1}.json`. Reproduction scripts and outputs are in the session
working copy (`repro_attr.py`, `quit_rel.py`; aggregates quoted here); nothing was written to `traces/`.

**L1 plumbing: CLEAR.** The worlds are as registered: N0 uses world.py's constants; N1 uses consolidate.py's
no_attribution set (AB_BETA, AB_PAV, HELP_TAU, EFF_TAU, EXT_VAL, Q_RUN, Q_AB = 0). Seeds 0-9 are spent, N = 1,500, 360
school days (= SCHOOL_DAYS, both years, as the row's declared timing says). The slot loop mirrors world.py's
`school_day` statement for statement (quit draw on the failed attempts, `quit_days`, `prac_days`, `HELP_DECAY` at day
close). `attribute()` and `quit_chance()` are world.py's own. The schedule stream is independent of mindset. Re-running
`run_world` from the committed harness (imported, so nothing was written) on seeds 0-9 reproduces every recorded
per-seed AT3_quit for N0 and N1 exactly (max |diff| [sealed]). N0 mean [sealed] (SD [sealed]), N1 [sealed] (SD .0146), as recorded.
Declared simplification, not a defect: every attempt is attributed, whereas in the live model only own, short,
non-gamed attempts are.

**L2 estimand: CLEAR.** The statistic is `corr(w.mindset, quit_days[:, MATHS] / max(prac_days[:, MATHS], 1))`,
identical to `patterns.v6b_end`'s AT3_quit and to the row's `harness.statistic`: latent mindset, cumulative over the
run. Sign: in `attribute()` mindset lowers the ability-attribution score (`- MS_W * ms`), and an ability attribution
raises the quit logit (`Q_AB`). So a high (incremental) mindset means less quitting, a negative r, in the direction of
Burnette's incremental-theory against helpless-strategies r of -.238. Band direction agrees.

**L3 target: DEFECT.** The row's source is Burnette et al. 2013, Table 2 "Helpless": observed r -.238 [-.293, -.182],
rc -.323, mean alpha .80 for implicit theories and .79 for the outcomes (all from `targets.yaml`). The harness
correlates a **latent** mindset (no measurement error) with a quit rate whose odd/even-day split-half reliability is
.984 (Spearman-Brown; seeds 0-9, range .983-.986, computed on the same runs, `quit_rel.py`). That is a doubly near-latent
correlation, compared against a band centred on the observed r. Matched either way, the block falls outside:
- observed scale: -.107 x sqrt(.80 x .79 / .984) = **-.086** (predictor only: -.107 x sqrt(.80) = -.095), above the
  top edge -.10;
- latent scale: the band's own offsets around -.238 (-.162 / +.138) moved to rc -.323 give about [-.49, -.19]; the block
  reads -.107, far above it.

The pass holds only in the mixed reading (a latent model against an observed band). That is the reading ruled out
for P8. The row's `declared_mismatch` says the band "holds both the observed r and rc", but that is about the band's
centre: neither scale admits the block at its top edge. The other level-3 items do not change this. The ages are pooled
5-42 (PART). The row is provisional. A behavioural quit count stands in for self-reported strategies (declared). The
timing is unspecified in the source (declared). For contrast, the whole model's -.161 (row's mc reference), attenuated
the same way, is about -.13 and stays inside. So the miss belongs to the block alone, not to the model.

**L4 floor: CLEAR** (it would stand if level 3 did). Floor run 2 (`floor.json`, after amendment 1, registered before
the run with the criteria unchanged; the run-1 failure was the k grid, not the instrument). Planted truths -.021 to
-.455 are each read within 2 SE. k = -.3 (truth -.265, about the target's -.238) reads -.279. The smallest separated
truth is .039, inside the .10 distance of the top edge from zero. The floor's readings on seeds 10-19 run .010-.019
more negative than truth (one seed-SE). This is a seed-set offset, and the spread below confirms it.

**Edge spread.** Seeds 0-9 (registered): -.116, -.129, -.103, -.097, -.141, -.099, -.081, -.096, -.112, -.092.
**5 of 10 outside the band** (above -.10). On every spent seed (0-31, same harness, N0): mean **-.1013** (SD .0233, SE
.0041), **16 of 32 outside**. Seeds 10-19 give -.100 (4/10 outside) and seeds 20-31 give -.098 (7/12 outside). The
null over 0-31 reads -.003. Even before the reliability match, the block sits on the edge itself, not just inside it.
The registered seed set happened to land .007 inside.

**Verdict: DEFECT AT LEVEL 3: the pass compares a latent mindset (with a quit-rate outcome of reliability .98) against
a band on the observed scale. Reliability-matched at the source's printed alphas (.80, .79), the block reads -.086 to
-.095 on the observed scale (top edge -.10), or -.107 against about [-.49, -.19] on the latent scale. On all 32 spent
seeds the unmatched mean is -.101 with 16 of 32 outside.** The isolated C2 (provisional) rung reverts.
Route back: none at this level by re-banding alone, since both scales exclude the block. Either a harness that
reads mindset through an instrument of the source's reliability, scored against a blind-derived band (the result would
still be at or above the edge), or triage of the block's weakness above level 4. The audit of levels 1-4 is now on record
, so that triage may start (PROCESS 28).

## belonging-identity: B1_test alone [sealed] against [[sealed], [sealed]]

Harness `traces/belonging_rig1/belonging_rig1.py`, rules in its `README.md`, outputs `traces/belonging_rig1/out/`.

**L1 plumbing: CLEAR.** The tunnels are as registered. `alone` uses world.py's block constants. `null` sets RHO_APP to 0.
The source world freezes the live block (RHO_APP = RHO_ID = RHO_TS = 0) and cuts belonging's achievement consumers
(IDC = BEL_SKIP = PROT_K = 0), so the post test carries no trace of belonging. `--check` confirms that the compiled block
is world.py's own `weekly_belonging()` source. Seeds 0-2 (rig) and 3 (floor) are spent, N = 1,500. The statistic reads
maths belonging against the live post test at `v5d_end`. Reproduction: the committed harness was re-run, unchanged, on
source seed 0 inside a scratch copy of the model directory (so `patterns.main` wrote its temporary
`out/patterns-*-seed0.json` there and not beside the running re-flight). The post test was byte-identical. Every
tunnel's B1 agreed with the recorded value to the last floating-point digit (alone .28739695884882455 against
...245, a 2e-16 difference from a different machine's BLAS; within the rule's 1e-12). identity_source was identical and
perturbed_source was detected. The recorded `rig1.json` aggregate equals the mean of its per-seed files.

**L2 estimand: CLEAR.** `corr(belonging(w)[:, MATHS], post)` with the tunnel's `app_state` matches `patterns.v5d_end`'s
B1_test and the row's `harness.statistic` ("r(latent maths belonging, end-of-year-2 maths test), end of run").
Belonging and the test both run positive-is-more, and the band is positive. The declared mismatches (maths against
school belonging, a 40-item test against pooled grades and tests, latent against observed, ages) are all in the row.

**L3 target: DEFECT** (a judgement on the row, with lower confidence than the attribution defect; see below).
- (a) Reliability. The source prints no reliability for belonging (row: "unspecified"). At the PSSM-typical range
  .80-.90, the observed-scale block value is .257-.273, inside [.05, .30] and further from the edge. The model's post
  test is itself observed, so it needs no correction. Under (a) alone the pass would stand.
- (b) Row. The band [.05, .30] is built around the pooled academic-achievement row, r .18 [.15, .21] (54 studies,
  Q 1628 on 53 df), which is dominated by school grades (.18 [.16, .20], 67 tests). The harness outcome is a test.
  Korpershoek et al. print the matching row: **standardised test scores .12 [.06, .19], 19 tests** (Table 3, per the
  row's locator). The current band's own construction (centre -.13 / +.12) moved to .12 gives about [-.01, .24]. The
  block reads .287, or .257-.273 reliability-matched: outside on every reading. The printed upper confidence bound for
  tests (.19) is .07-.10 below the block. Under (b) the pass does not stand. This is the shape: the right source
  with a row that does not match the harness estimand. found it on temporal scope; here it is the instrument.
- Why the confidence is lower. Two things could move a blind band back up. First, the source weights by inverse
  variance (fixed effect) despite I² of about 97% on the pooled row (blind grader B's note). So a random-effects
  interval or prediction interval for the tests row could be far wider than [.06, .19]. Second, the harness's maths
  belonging is domain-matched to a maths test, which would plausibly raise the correlation over school belonging. The
  row is also off-age (grades 6/7-12 against model ages 8-11; middle school .19 and high school .17 show no gradient to
  extrapolate from) and provisional. None of this licenses the pooled grades-dominated row as the band for a
  test, but a blind agent re-deriving from the tests row could restore the pass.

**L4 floor: CLEAR.** Seed 3, recomputed with the harness's own read-only `--floor`: planted_up minus alone +.152
(SE .006, 27 SE) and alone minus planted_zero +.238 (SE .012, 20 SE), both larger steps than the target's .12-.18. The
null, .020 (seeds 0-2), is separated from alone by about .27, at many SE. The statistic is computed directly, with no
estimator to recover, so the floor's question is only whether it moves with the mechanism in the right direction, and it
does.

**Edge spread.** Registered seeds 0-2: .287, .290, .283 (between-seed SD .004). Floor seed 3: .257. The extra spent
seeds, run with the committed harness unchanged (source runs; identity_source identical and perturbed_source detected
on every one), gave seed 4 **.353**, seed 5 .298, seed 6 **.308**, seed 7 .260, seed 8 .279 and seed 9 .275. Over
seeds 0-9 the mean is **.289** (between-seed SD **.028**) and **2 of 10 lie outside** [.05, .30], both above. The null
reads .017 (range -.012 to .049, all outside). The registered three seeds understated the spread about sevenfold:
their SD of .004 was luck, and the 10-seed SD agrees with the row's mc_se of .024. So the block sits within half a
seed-SD of the top edge, and the reliability match (about .266 at alpha .85) is what keeps its mean inside.
Earlier in this session the discovery ledger was told that no spent seed fell outside; that was written before seeds
7-9 had finished and before seeds 4 and 6 were read, and a correcting entry follows it.

**Verdict: DEFECT AT LEVEL 3: the band's top edge (.30) is built from the source's pooled, grades-dominated achievement
row, while the harness reads a test, for which the source prints .12 [.06, .19]. Built the same way on that row, the
band is about [-.01, .24], and the block reads .287 (.257-.273 reliability-matched), above it.** The isolated C2
(provisional) rung reverts. Route back: a blind agent (no model value read) re-derives B1_test's band from the tests row,
says how it treats the source's fixed-effect weighting and the maths-against-school belonging mismatch, and states the
reliability scale. If that band contains the reliability-matched block value, the rung returns at C2 provisional with no
re-run (the per-seed values are on record). Even then the edge stays close: 2 of 10 spent seeds
exceed .30 unmatched, so the blind band's top edge decides it, not seed noise alone.

## Priors against outcomes

| mechanism | P(pass stands), prior | outcome | surprise (bits) |
|---|---|---|---|
| attribution-persistence | .27 | defect at L3 (P .73 given to a defect) | 0.45 |
| belonging-identity | .28 | defect at L3 (P .72) | 0.47 |

Per level, attribution-persistence: L1 .85 (clear), L2 .70 (clear), L3 .60 (defect), L4 .75 (clear).
Belonging-identity: L1 .85 (clear), L2 .70 (clear), L3 .55 (defect), L4 .85 (clear). The priors named level 3 as the
likeliest failure for both. Of the reasons given, the one that held was reliability and estimand scope. The
amended floor (attribution) was not a defect.

## Cost

About 45 minutes of agent time. Attribution: 64 block runs to reproduce (N0 and N1, seeds 0-31) plus 10 for split-half
reliability, about 1.5 core-minutes. Belonging: 7 source runs (seed 0 reproduction and seeds 4-9 for spread; about 3-5
minutes each), about 30 core-minutes. All on one local core at nice 19, $0.

## Proposed decision line (for the main session; not written to the decision log)

*"two provisional isolated C2 rungs revert after the fresh-eyes level 1-4 audit
(out/audit/edge-passes-audit-2026-11-06.md). Both are defects at level 3. Attribution-persistence: the block reads
latent mindset (quit-rate reliability .98) against Burnette's observed-scale band; reliability-matched it reads -.086
to -.095 against the top edge -.10, and on all 32 spent seeds the unmatched mean is -.101 with 16 of 32 outside.
Belonging-identity: the band [.05, .30] comes from the pooled grades-dominated row, while the harness reads a test
(source tests row .12 [.06, .19]); built the same way, the band is about [-.01, .24] against the block's .287. Levels 1, 2
and 4 are clear for both (exact reproduction on the spent seeds). Spread on the spent seeds: attribution
16 of 32 outside, belonging 2 of 10 outside (SD .028; the registered three seeds read SD .004). attribution-persistence goes to triage above level 4
(audit on record). belonging-identity waits on a blind re-derivation of B1_test's band from the tests row; if
that band contains the reliability-matched value, the rung returns at C2 provisional with no re-run. Procedure (PLAYBOOK
4.4, extending): a band re-derivation also matches the harness's instrument row and reliability scale."*

Bears on: items attribution-persistence-rig1, belonging-identity-rig1.
