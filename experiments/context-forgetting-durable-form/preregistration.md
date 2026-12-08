# Pre-registration: a durable forgetting form that falls faster in the first weeks

- **Study id:** `context-forgetting-durable-form`
- **Issue:** none. The question comes from the programme's context-dependent forgetting item.
- **Authors and coders:** an agent (Claude) working for the maintainer. No construct is coded. Every statistic is computed
  from the simulator's own answer log or state.
- **Date written:** 6 Dec 2026

## 1. Question

Does a durable forgetting form that falls faster in the first weeks and flattens later do three things together?
- bring the simulator's review material down with the gap, as real school data do;
- keep taught material at long gaps where it is now;
- keep the targets it touches in band.

The mechanism is `memory-forgetting` (`decay_to`). The constants are `KC_HALF`, `FLOOR_FRAC` and the new `DUR_FORM` family.
A pass would support C3 (calibration) for a rival form. It is not a release decision.

## 2. Why it is open

- **The data.** On real school data, after conditioning on who returns, correctness falls gradually from 7 to 60
  days. The 1d-referenced pooled band from four public corpora (EDM Cup 2023, ASSISTments 2012, Bridge to Algebra
  2006-07, XES3G5M) is: 3d [−.026, −.003], 7d [−.052, −.009], 14d [−.088, −.015], 30d [−.111, −.012], 60d [−.171, −.009].
- **The release base fails this band at 7d and 14d.** Its curve drops between 3d and 7d and is then flat.
  - The drop is curriculum composition. Short gaps are the component being taught; long gaps are review.
  - Review material does not decline with the gap (.74-.76 from 1 to 20 school days).
  - A snapshot of review components (spent seed 0, N 300) showed a median half-life of 170-223 days. At the median,
    the share of the above-floor gain kept is .967 at 7 d, .872 at 30 d and .773 at 60 d.
- **KC_HALF's source does not support its use.** The source is Tatel & Ackerman (2025, *Psychological Bulletin* 151(6),
  696-736, doi:10.1037/bul0000481), read in the authors' manuscript (pp. 18, 29-37, 48-49, 54).
  - Their 6.5 months is the time at which a linear random-effects meta-regression of SD-unit loss on months (0-24)
    reaches half the acquisition gain (d 1.49; slope −.08 SD a month). It is not the base half-life of a hyperbolic curve.
  - Their samples are adults (17 and up) learning procedural skills with a motor component.
  - So the registry keeps KC_HALF as fitted, with this source as an off-population check only.
- **What else bears on the form.**
  - Wixted & Ebbesen (1991) and Radvansky et al. (2022) find forgetting that is faster early and flatter later.
  - Radvansky et al. find forgetting slower from 12 h to 7 d than after a week.
  - Semb & Ellis (1994) report course retention of 81-92% at 1-4 weeks (Fig. 3, p. 271), 53-89% at about 12 weeks and
    42-81% at 16-44 weeks (Table 2, p. 265).
- **What would change the model.** A form that matches review material's 30-day drop without losing the long gap
  would replace a calibration that the in-stream data now contradict.

## 3. Hypotheses and rivals

`k(t)` is the share of the above-floor durable gain kept t calendar days after last practice. `h` is the component's
half-life (KC_HALF 195 d, rescaled at lessons, by spacing and by failure).

| arm | OVERRIDE | k(t) | k at 7 / 30 / 90 / 365 d (h 195) |
|---|---|---|---|
| BASE | none | 1 / (1 + t/h) | .965 / .867 / .684 / .348 |
| PW | `DUR_FORM=1` | (1 + t/(.05 h))^−.29 | .855 / .665 / .509 / .347 |
| TR | `DUR_FORM=2` | .3 exp(−t/10) + .7 / (1 + t/2h) | .837 / .665 / .569 / .362 |
| KCH | `KC_HALF=97.5` | 1 / (1 + t/h), h halved | .933 / .765 / .520 / .211 |

What each arm predicts:
- **PW and TR** lose about 2.5 times as much of the above-floor gain by 30 d as BASE, and the same share at a year.
- **KCH** loses more at 30 d too, but also far more at a year. That is the known risk of this arm: a shorter KC_HALF
  alone breaks the long gap.

The rival test's two questions:
- **Q1: is the default rejected?** Yes, if BASE fails REVIEW (section 7) and some arm passes all three parts.
- **Q2: which alternative leads?** The arm that passes all three parts. If PW and TR both pass, the one whose
  REVIEW30 is nearer the centre of the corpus range. If they are within each other's seed SD, both are reported as
  leading, not separated.

## 4. Design

- **Unit.** The simulated world, one per (arm, seed).
- **Settings.** The release base (`world.py` defaults, release base c6e49e9e1f3fa037) plus each arm's OVERRIDE above.
  This is branch `context-forgetting-durable-form` at 6b1c4fbbea8e4502fbb387d35566938567c49f44. `DUR_FORM` is off by default and byte-identical
  when off: the fast tier passes, IDENTITY is exact, and `checks/test_dur_form.py` checks it.
- **Seeds.** All are spent development seeds:
  - stream, seeds 0-3;
  - long gap, seeds 430-433;
  - targets, seeds 0-3.
- **Reading 1, the stream.**
  - Each world runs a school year at the default size. Rows are short-item answers. Time is calendar day × 86,400 plus
    the within-day clock.
  - **The band reading:** the programme's shared retention statistic. It is a linear probability model of
    correctness on gap bins with a learner fixed effect, conditioning on pre-gap state, component difficulty and
    learner experience, with a 200-resample learner bootstrap. It reads D1(b) = D(b) − D(1d) against the pooled band.
  - **The moderator reading:** the same statistic with a two-level moderator.
    - Level 1: the component is the one being taught (its index equals `day // DAYS_PER_COMP` in its domain) at both
      the previous encounter and the re-encounter.
    - Level 0: otherwise.
    - This is the simulator's analogue of "the same unit or assignment as the previous encounter", as measured in the
      four corpora.
    - **REVIEW30** is level 0's gap effect at 30 d referenced to 1 d: G_0(30d; 1d), the mean over seeds.
- **Reading 2, long gap.** One lesson and 16 attempts on maths components 5 and 6 at school day 91 (N 400), then
  `decay_to` alone. Taught gain is read as kept at 1, 7, 30, 90, 180 and 365 d: (theta(t) − pre) / (theta(end) − pre).
- **Reading 3, targets.** `patterns.py` in the fast world (N 500), each arm's OVERRIDE, seeds 0-3. Read IL1_d1 and
  IL1_d30 (Rohrer & Taylor's interleaving at 1 and 30 days), P13_summer_loss, P1_gain, P2_achievement and
  P5_item_repeat against `targets.current()` bands. No held-out key is read or written.
- **Data.** Simulation only. The corpus range in section 7 is the programme's own reading of the being-taught/review
  moderator on the four public corpora (aggregates).

**Disclosure.** Before this file was committed, the code was crash-tested once.
- The run: PW, spent seed 4, N 80, a full year.
- Its numbers were seen. Level 1's share was .94 at 1 d, .08 at 7 d and 0 from 14 d. PW's REVIEW30 read −.001 at N 80.
- Seed 4 is not one of this study's seeds, and nothing was changed after it.
- It showed the simulator has no being-taught re-encounters beyond 7 d. So the moderator's Delta (level 1 against
  level 0 at long gaps) is UNANSWERABLE in the simulator, and only level 0 (REVIEW30) is read.

## 5. Detection floor and positivity

- **Floor.** KCH is the plant: half the half-life everywhere, about +.10 more of the above-floor gain lost by 30 d than
  BASE (section 3 table). The review reading must see it: REVIEW30(KCH) − REVIEW30(BASE) < 0, and beyond 2 × the
  larger arm's seed SD. If not, `FLOOR FAIL`, and no arm's REVIEW part is read.
  - The floor can fail. It fails on the crash test's indication: a review curve that does not move when the durable
    form changes.
- **Positivity.** REVIEW30 needs level 0's 1d and 30d cells readable on every seed (300 rows and the statistic's
  learner rule). Otherwise `UNANSWERABLE: REVIEW30 <arm>`.
- **Power.** Seed SDs of the band statistic at the base size were .001-.005 (four memory arms, eight seeds). The
  closed-form difference between PW and BASE (about .2 of the gain by 30 d) is expected to be several points of
  correctness on review material. The floor check above is the power check.

## 6. Measures and analysis

- **Sign.** Every drop is signed: more negative is more forgetting. A form "falls more" when its REVIEW30 is more
  negative.
- **Ceiling.** The simulator's correctness is drawn from its own response model. It has no grader noise. The corpus
  range carries the corpora's sampling intervals.
- **Controls.** Arms are paired by seed (the same learners and schedule draws up to the forgetting form). KCH is the
  control the size of the effect: it moves the 30-day loss about half as far as PW and TR do.

## 7. Verdicts (fixed now)

**The corpus range for REVIEW.** The hull of the 95% intervals of level 0's G_0(30d; 1d) in the corpora where that cell
and its 1d reference are readable. It comes from the programme's moderator study (being-taught/review), read on
ASSISTments 2012, Bridge 2006-07 and EDM Cup 2023 (XES3G5M does not record a unit). If no corpus has both cells
readable, every REVIEW part is UNANSWERABLE. This range was not known when this file was written: the corpora's
moderator reading had not run.

Each part per arm:

| part | condition (signed) | result |
|---|---|---|
| REVIEW | REVIEW30(arm) inside the corpus range | pass |
| LONG | for L in 90, 180, 365 d: kept(arm, L) ≥ kept(BASE, L) − .05, or inside Semb & Ellis's range at that lag (90 d: .53-.89; 180 d: .42-.81) | pass |
| TARGETS | no listed target inside its band for BASE is outside it for the arm by more than 2 seed SDs | pass |

The verdicts:

| condition | verdict string |
|---|---|
| the floor check fails | `FLOOR FAIL: REVIEW30 CANNOT SEE A HALVED HALF-LIFE` |
| REVIEW30 unreadable | `UNANSWERABLE: REVIEW30 <arm>` |
| all three parts pass | `DURABLE FORM CANDIDATE: <arm>` |
| otherwise | `NOT A CANDIDATE: <arm> (<failed parts>)` |

Reported beside the verdicts, without verdicts of their own:
- each arm's band verdict on the pooled 1d-referenced band. **Every arm is expected to fail at 7d and 14d through
  curriculum composition.**
- the moderator's level 1 share by bin.

**Feasibility, from the closed forms in section 3.**
- **REVIEW.** By 30 d, PW and TR lose about .2 more of the above-floor gain than BASE. In the release base the
  above-floor gain is about half the acquisition gain on review material, so that is several points of correctness.
  The corpora's 30d drops run from −.01 to −.10. So PW and TR can reach the range. BASE can reach it only if the range
  includes values near zero.
- **LONG.** By construction PW and TR keep within .02 of BASE at 365 d. PW keeps .17 less at 90 d; TR keeps .12 less.
  The long-gap readout also carries G9's labile trace, so its kept shares are below the durable k(t). For PW, LONG may
  therefore rest on the Semb & Ellis clause.
- **Expected results.** KCH is expected to fail LONG at 365 d (.21 against .35 of the durable gain). Its expected
  verdict is `NOT A CANDIDATE: KCH (LONG)`.
- **The floor** passes if the response model passes durable loss through to correctness on review material. It fails
  if it does not.

## 8. Compute

| job | measured | device | limit |
|---|---|---|---|
| stream, one (arm, seed), default size | about 7 min, peak about 1.3 GB (the same world run by the programme's retention-arm reading) | local, 3 workers | 30 min a job; restart safe, one record per job |
| long gap, one (arm, seed), N 400 | about 1-2 min | local | same |
| targets, one (arm, seed), N 500 | about 1-2 min (fast tier's run) | local | same |

There are 48 jobs, about 2 hours of core time and under an hour on 3 workers. Each job writes its own record, and a
relaunch skips what is on disk.

## 9. What is returned

`out/durable-forms.json`, which holds:
- per arm, D1 by bin, with seed SD;
- the band verdict;
- REVIEW30 and the level shares;
- kept by lag;
- the listed targets, with seed SD;
- the verdicts.

No row-level data.

## 10. Ethics and consent

Simulation only, no participants. The corpus range is an aggregate of public corpora under their own terms, read by the
programme. No learner row enters this repository.

## Amendment 1 (8 Dec 2026): wording only

Two lines were reworded after the runs so the file passes the repository's name check. Nothing else changed: no
prediction, threshold, arm, seed, statistic or verdict string.
- Section 3, the KCH prediction: it pointed to a note readers of this repository cannot open. It now states the risk
  that note described: a shorter KC_HALF alone breaks the long gap.
- Section 4, settings: the commit was given as a short hash, which the check refuses. It is now the full hash of the
  same commit, 6b1c4fbbea8e4502fbb387d35566938567c49f44.

The text as registered before any run is in this file's history at 615646a40be5271bfe3732bd9becbd2457671555.
