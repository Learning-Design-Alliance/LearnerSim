# Fresh-eyes audit, levels 1-4: AT4_r and P8_pre_post (v8h stage A misses)

Written 4 Nov 2026 (Denver; 5 Nov UTC) by an agent with no part in the v8h work (PROCESS 28). Read: CLAUDE.md,
PLAYBOOK §1 and §4.4, PROCESS 28, `reviews/2026-11-04-v8h-registration.md`, `out/v8h-go-stageA.md`, the two
`targets.yaml` records, `reviews/2026-11-04-at4-blind-target-review.md`, `reviews/structural/P8_pre_post.md`,
`patterns.main`, `patterns.v6b_end`, `world.test_score`, `world.build` (mindset), `world.attribute`.
Nothing under any of the programme's private research folders was opened. No corpus. Spent seeds only (stage-A outputs 0-4 on disk; a light
run of the main world on seeds 0 and 1, one core). Nothing was tuned, and no scored result changed.

Script: `traces/audit_AT4_P8.py` (`--planted`, `--spent`, `--world <arm> --seed <s>`); light-run outputs
`traces/audit_AT4_P8/{base,v8h}-seed{0,1}.json`. The light run steps the main world the way `patterns.main` changes `w`
(school days, the summer decay) and measures the instruments on branches with their own streams. It is not a scored
run. Its P8_pre_post (base .895/[sealed], v8h .824/[sealed] on seeds 0/1) matches the scored runs (.900/[sealed], .831/.830).

The misses (stage A, pooled seeds 0-4): AT4_r [sealed] (per seed [sealed] [sealed] [sealed] [sealed] [sealed]; base [sealed]) against the
re-derived [[sealed], [sealed]]. P8_pre_post [sealed] ([sealed] [sealed] [sealed] [sealed] [sealed]; base [sealed], also out of band, high) against [[sealed], .89].

## Level 1: target

**Rule (written first).** The source's statistic must be the same estimand as the band. That means the same
constructs, age and instrument type, the same contrast and time structure, and the same observed or latent status.
Any difference must be converted by a stated rule, or declared and kept out of the counted tests. A band copied from
a source interval is only as good as that match.

**AT4_r: a miss at level [sealed]** The band does not size the harness estimand.
- Constructs and age match. Sisk et al. 2018, MA1, children stratum: r .19 [.16, .23], self-reported mindset with
  achievement (mixed measures: grades, exams, standardised tests). The harness is r(mindset, maths test), ages 8.5-10.5.
- **The contrast and time structure do not match.** Sisk's r is a mostly concurrent, cross-sectional level r. It
  carries every year of accumulation before the measure and the reverse path (achievement shaping beliefs). The
  harness draws `w.mindset = rng.normal(size=n)` independent of attainment (`world.py` l.1018). Mindset never updates,
  and it acts only through attributions (`world.attribute`). So the harness r starts at about 0 and grows over the
  run's 360 school days. Light run, latent r(mindset, mean maths theta): day 0 .056/.012 (seeds 0/1, both
  arms: the same build), end of year 1 .064/.073 (base) and .070/.062 (v8h), end .081/.087 (base) and .058/.059 (v8h). Observed r at day 0 is .018/.014/.034/−.008.
  The record says "one simulated year". The run is actually two school years (days 0-359, with the summer at day 180).
- **Planted arithmetic (`--planted`).** Achievement A_t = a·A_{t−1} + b·M + e, stationary, with equilibrium
  corr(A, M) of .19 or .21. If the trait starts independent of A, then after T = 2 years corr(A_T, M) is .035-.078
  for a = .85-.90 and .019 at a = .95. The model's .05-.10 is what this estimand should read. The source's .19 is the
  equilibrium level and includes reverse effects the harness cannot produce.
- **Reliability cannot explain the gap, and it pushes the wrong way.** Turning .19 into .061 needs a reliability
  product of (.061/.19)² = .103, which is implausible for any pair of these instruments. The harness's mindset is
  latent (reliability 1), while Sisk's scales are about .70-.80. A matched conversion therefore *raises* the band:
  .19/√.75 × √(.91/.85) ≈ .23, or about [.18, .27] as the record's own note says. Disattenuating the model's side
  by its post-test reliability (.89, light run) gives v8h .053/.058, still far below.
- This was known before the re-derivation. The 4 Nov blind target review (§4) gave "REPORT-ONLY (keep a sign check)",
  because the band "is a cross-sectional estimand ... that a trait drawn independent of prior attainment and run for
  one year cannot produce". The record's `declared_mismatch` also says "no source sizes the design-matched ...
  estimand; sign check only". The band task (`band_task.note`) addressed only disattenuation and copied the
  interval. **The band re-derivation transplanted an interval onto an estimand its source does not measure.**
- **Fix (staged in `targets.STAGED_AUDIT_AT4P8`, not applied; the decision is the main session's, because and
  set roles).** AT4_r leaves the counted tests on [[sealed], [sealed]] and returns to its sign band (0, inf) as a fit band.
  It can become a test only through one of these:
  - (a) a design-matched source: a prospective, prior-controlled mindset-to-achievement association in children, with
    its interval mapped by a blind agent;
  - (b) a harness, after review, that seeds mindset correlated with prior attainment at the latent cross-sectional r
    and reads the level r against the disattenuated children interval. The reverse path would still be absent, and
    must be declared.

  Process note for PLAYBOOK §4.4: a blind band task should check the estimand match (contrast and timing), not only
  copy the printed interval.
- AT4 does fall from base to candidate (.098 to .061; latent .084 to .058), so the value stack weakens the
  mindset-to-achievement path. That is a level-5/6 question, and the source's estimand cannot judge it.

**P8_pre_post: the target itself is sound.** It is a fall-spring maths test-retest r for grades 3-8 (NWEA MAP Growth
2024-25, Table 7.10, .85-.89). The source and harness agree on age, the same subject and test family, and roughly the
same interval: about 180 school days, start to end of year 2, against fall-spring windows. They do not agree on
reliability, which is level 2.

## Level 2: harness

**Rule (written first).** The harness key must compute what the target record says: which key, sample, time points
and observation model. The instrument must also have the *source's* measurement properties (reliability, occasion
error), or a conversion must be applied. First question (PROCESS 28): are the observations treated as independent
actually independent?

**AT4_r: clean.** The key is `corr(w.mindset, post_maths)` in `patterns.v6b_end` (l.1164). `post_maths` is
`W.test_score(w, W.MATHS)` at the end of the run on all 1,500 learners (l.2241), the same draw P8 uses. The sample,
time point and key are as the record says. The record's harness line ("one simulated year") understates the span, as
noted at level 1.

**P8_pre_post: a miss at level 2 (reliability). It reverses the direction of the miss.**
- The key is as the record says: `corr(pre_maths, post_maths)`. Each side is a fresh 40-item random form per learner
  (`form=None`). Pre is taken at day 180 straight after the summer decay, and post at the end. The independence check
  is clean: the two sittings draw items, component offsets and noise separately. Within a sitting, the shared
  component offset is common to all learners, so it moves means, not r.
- **The band is MAP's observed r, from an instrument with marginal reliability .95-.98.** The record leaves the
  harness instrument's reliability "unspecified (not computed)". The light run measured it as two fresh forms in one
  sitting (parallel forms, no occasion error, like a marginal reliability):

  | Arm | Seed | rel pre | rel post | P8 observed | P8 / √(rel_pre·rel_post) |
  |---|---|---|---|---|---|
  | base | 0 | .900 | .953 | .895 | .966 |
  | base | 1 | .919 | .955 | .900 | .961 |
  | v8h | 0 | .829 | .888 | .824 | .960 |
  | v8h | 1 | .862 | .891 | .836 | .954 |

- **The source's latent band** is .85/.98 to .89/.95, which is [.867, .937]. **Both arms read above it**:
  base .961-.966, candidate .954-.960. Matched for reliability, the miss is *high* for both arms. The candidate's
  observed drop from .905 to .830 is nearly all instrument reliability (pre .91 to .85, post .95 to .89). True-score
  stability barely moves (.964 to .957). The registration's reading, "the value stack lowers pre-post stability by
  .07", is a measurement effect, not a stability effect.
- **`SIG_retest_r` is not a substitute.** It uses the same fixed form twice, two school days apart at day 300, so item
  effects count as true score. It reads .954 (base) and .913 (v8h), above the P8 instrument's own .83-.92.
  Disattenuating with it gives .948 and .909, which wrongly puts the candidate inside the latent band.
- **Residual mismatch (declared).** MAP's r also contains occasion error that its marginal reliability does not
  remove. So [.867, .937] is a floor for a latent stability with no occasion error, and the harness has none (RIVAL A
  off). That makes the high reading, if anything, an understatement.
- **Fix (staged, not applied).** `patterns.HARNESS_P8REL` (default 0; byte-identical off) adds `P8_rel_pre`,
  `P8_rel_post` (`patterns.parallel_rel`: two fresh forms in one sitting on a branch with its own stream
  [seed, 9960/9961, at], so the run's draws are unchanged) and `P8_pre_post_dis`. In
  `targets.STAGED_AUDIT_AT4P8`, P8 reads `P8_pre_post_dis` on [.85/[sealed], .89/[sealed]]. That band is a conversion of a firm
  band (a mapping decision). Under PLAYBOOK §4.4 a blind agent confirms it before it applies. It is not chosen to
  rescue the candidate, because under it both arms fail, high.

## Level 3: arithmetic

**Rule (written first).** Recompute each statistic and conversion on a planted case with a known answer, and recompute
the scorer's printed margin from unrounded values.

**Clean.** Planted cases (`--planted`, n 200,000):
- `patterns.corr` on a planted r of .19 reads .192.
- Attenuation: latent .21 against a test of reliability .91 reads .200 (expected .200).
- Pre-post: true stability .90 at reliability .91 reads .819 observed (expected .819). Parallel-form reliabilities
  read .910 and .910. The disattenuated value reads .901.

The scorer's margins reproduce:
- AT4_r: ([sealed] − [sealed])/[sealed] ≈ −[sealed] SD (printed −[sealed]).
- P8_pre_post: ([sealed] − [sealed])/SD [sealed] ≈ −27 SD (printed −[sealed]). The [sealed] SD across seeds is the reason a .02 miss
  reads as −27 SD.

The band [.16, .23] is the printed CI, unconverted and copied faithfully. Its problem is the estimand (level 1),
not the arithmetic.

## Level 4: code

**Rule (written first).** For each recent switch (OBS_2PL, HARNESS_1104, the value stack), establish whether it
changes what these keys read: their definition, sample, timing or observation model. Compare spent arms that differ
only in that switch.

**Clean as code. The value stack changes the instrument, which the band does not see (level 2).**
- **HARNESS_1104** touches only LC, Z1 and PH (`patterns.py` l.2247, 2338-2375). It does not touch pre, post, mindset
  or either key.
- **OBS_2PL** changes `test_score`'s observation model: item discrimination and the component spread. It does not
  move either key. On the same seeds, `c2-gh2-gb-6.25` (without OBS_2PL) reads AT4 .054, P8 .831 and retest .905;
  `c2-gb625-obs2pl` reads .060, .832 and .911.
- **The value stack** (V8F test effort `V8F_BI·f_m`, the V8E4 direct expectancy term, GAME_HARD/GAME_BASE) enters
  `test_score`'s eta. It moves every c2-stack arm on spent seeds to P8 .83-.84 and retest .90-.91, from base
  .905/.954. The key definitions are unchanged, and the code does what those switches' specs say. What changes is the
  reliability of the instrument these keys are read on (level 2 above).
- One unrelated slip found in passing, in this audit's own script: two `W.branch` copies share one stream, so a
  "retest" read on two branches is identical (r = 1). It was dropped from the script. `parallel_rel` draws both forms
  from a single branch with its own stream.

## Verdict, and where each miss goes next

- **AT4_r: a level-1 miss (target estimand).** It should not be triaged at the parameter, form or theory level
  against [.16, .23]. The staged fix needs a decision from the main session.
- **P8_pre_post: a level-2 miss (reliability).** Once reliability is matched, the miss persists with its sign
  reversed: latent stability .954-.966 against [.867, .937], both arms high. With the staged harness, the remaining
  miss is real at levels 1-4 and may move to parameter or form triage. The candidates there are why the model's
  true-score stability is too high (no occasion error; persistent learner-level test terms) and why the value stack
  lowers test reliability.

Bears on: AT4_r, P8_pre_post, registration-v8h
