# Validation-core candidates: the four-condition table (UNCERTAINTY-DESIGN.md 7.1.1; 10 Nov 2026)

The design admits a target to the validation core only when a registered table shows all four conditions. This is that
table for the five candidates named in section 7. It records structural facts only: age status, source, which
mechanisms own the statistic, and which rival forms exist as code switches. It does not choose the core: that choice,
and the sealed assay's specification (7.1.2), are for David or an agent that has seen no model outcome.

**Disclosure.** Building this table, the main session ran a search over out/ledger/model-map.json that printed, for these
five keys, which mechanism records list them as currently passing or missing (`performance.passing_targets` / `misses`).
No magnitude was printed. Nothing in the table depends on that, but the session that built it is not blind to the
current pass/miss status, so it must not be the one that selects.

Sources: targets.yaml (age status, staged age matches, source records, reconciled grades), out/ledger/model-map.json
`mechanism_target_links` (owner mechanisms and ablation links, names only), out/discrimination.json `moved` (which
ablations move each statistic, no values), mechanisms.yaml `rivals`, world.py and constants.yaml (switches).

| Condition | AT4_r | P8_pre_post | P1_gain_1101b | G4_skip | NWa_r |
|---|---|---|---|---|---|
| **1. On-age measurement** | **No (12 Nov)**: on-age but not design-matched. Sisk 2018 MA1 children r .19 [.16, .23] is a cross-sectional level r; the simulator statistic accumulates forward for two years from a mindset independent of attainment (temporal-scope finding, restored). Sign band only | **Yes** (live ON: MAP Growth Technical Report, grade 4) | **Yes, staged** (Eedi ages 8-11 recompute, age_stratum.py) | **Yes, staged, with a caveat** (Schwinger 2014 elementary stratum; grade span undefined, could reach 5 or 12) | **Yes, staged, fallback rule** (Giancola et al. 2024, ages 6-10) |
| **2. Independent source** | Yes: a published meta-analysis no constant was fitted to (AT5_d uses the same paper's other meta-analysis; not a candidate) | Yes: a test publisher's technical report | **Doubtful**: Eedi ages 8-11 also informed the observation model's 2PL-over-1PL choice (mechanisms.yaml observation-measurement sources), so the same corpus and age band touched the model | Yes: a published meta-analysis | Yes: Kim 2005 meta-analysis plus an independent on-age study |
| **3. A statistic two implemented rivals predict differently** | Partly: moved by `no_attribution` (and the spacing ablations) | Yes: moved by `no_coupling` (and attribution, spacing) | **No**: moved only by ablations of mechanisms that do not own it (no_attribution, no_goals, no_peers, no_rapid); its owners' rivals are not implemented | Partly: moved by `no_goals` (and belonging, forgetting, spacing) | Yes: moved by `no_coupling` (and spacing) |
| **4. Both rivals implemented** | Partly: attribution-persistence vs error-run-only quitting (`no_attribution`: Q_AB off, Q_RUN kept). The mindset-mediator rival is named, not a switch | **Yes**: coupling vs the common-cause rival (`no_coupling`: C_COUPLING 0, the shared learner term kept; mechanisms.yaml coupling `common-cause`) | **No**: the rivals of response-and-within-task-learning (task-specific combination rule, process model) are proposed, not implemented | Partly: goals vs no-goals (`no_goals`, a null). value-common-cause is named, not a switch; no-goal-harvest-link is an override that bears on G4_map and G4_wa, not G4_skip | **Yes**: coupling vs common-cause, as P8_pre_post |
| Evidence form (target_uncertainty.py --staged) | direction (sign band; was interval before) | interval | interval | direction only (size contested) | interval |
| Shared instrument with another candidate (7.1.6) | none found | none found | none found | none found | none found |
| **Status (after review)** | **Withdrawn (12 Nov)**: condition 1 fails (no design-matched band); earlier: conditions 3 and 4 open (moving under `no_attribution` is sensitivity, not separation; the rival's credibility is undecided); condition 2 to check (AT5_d, from the same paper, informs fitting) | **Not shown**: conditions 1 and 2 met; 3 and 4 need the refitted-rival experiment | **Not admissible now** (2, 3, 4); repairable: a reserved, untouched Eedi sample could restore 2 | **Not admissible now**: only goals vs no-goals is implemented and discrimination is unshown (a sign statistic could qualify if credible rivals predict opposite signs) | **Not shown**: as P8, and condition 1 is weak (ages 6-10 is a mixed-age result under the fallback rule, not an estimate at the target age) |

## What follows

- **P8_pre_post and NWa_r** both test coupling against its common-cause rival, on independent on-age sources. Together
  they are a natural first sealed assay: two observables, one implemented rival pair. Next: the separability
  simulation (7.1.2) at each source's actual sample size, across plausible ranges of C_COUPLING and the common-cause
  term, before either is admitted.
- **AT4_r** needs a decision: is error-run-only quitting a credible rival (the review asked for credible rivals, not
  caricatures)? If not, the mindset-mediator rival has to be implemented first.
- **P1_gain_1101b** would need its owners' rivals implemented, and an on-age corpus that has not touched the model.
- **G4_skip** would need its size clause resolved and a substantive rival implemented.
- The separability simulations and the final choice of the core are made by someone who has not seen the current
  pass/miss status (see Disclosure).

## Revisions after the cross-family review (reviews/2026-11-10-adversary-core-candidates.md)

The review's corrections are taken as given (PROCESS 46 addendum: verbatim fixes need no further review):
- **"Moved by an ablation" is sensitivity, not separation.** Condition 3 needs a pre-stated statistic that separates
  two *refitted* rivals at the source's sample size. `no_coupling` may lose only because it is denied the chance to
  compensate through the shared learner term; coupling and common cause can predict the same P8_pre_post and NWa_r
  summaries. No candidate meets condition 3 yet, so **none is admissible now**; P8_pre_post and NWa_r remain the
  closest.
- **The decisive next step is a refitted-rival separability experiment.** Fit the coupling model and a separately
  fitted common-cause model to the same calibration targets. Simulate each at the real sample sizes, with parameter
  ranges bounded away from the region where the two coincide, and register a statistic that separates them,
  preferring a longitudinal or intervention statistic (a cross-task effect against a shared learner cause) to a
  marginal correlation. Only then is the empirical test run, once, on untouched data.
- **AT4_r:** check whether AT5_d's use of the same paper crossed the independence boundary; decide whether error-run
  quitting is a credible rival or implement the mindset-mediator rival.
- **NWa_r:** a mixed-age (6-10) result is not an on-age estimate; condition 1 needs an estimate at the target age.
- **G4_skip:** reason corrected (only a null rival; discrimination unshown), not its direction-only form.
- **P1_gain_1101b:** repairable for condition 2 with a prospectively reserved, untouched Eedi sample.


## Decision on AT4_r's rival (David delegated it to the main session, 10 Nov 2026)

The rival is **reverse causation / common cause**: a learner's mindset is formed from their own success history (prior
achievement and error runs feed mindset) and has no causal effect on attributions or persistence. Reasons: AT4_r's
source (Sisk et al. 2018, meta-analysis 1) is correlational, and reverse causation is the field's main alternative to a
causal mindset effect; error-run-only quitting (`no_attribution`) is weaker, because it keeps mindset in the model and
changes only how quitting is triggered. Error-run-only quitting is kept as a secondary comparison. The reverse-causation
rival is not implemented; it is simulator work for the main session (world.py), and AT4_r stays out of the core until it
exists and a refitted-rival experiment like the coupling one separates the two.

## AT4_r leaves the candidates (12 Nov 2026)

The fresh level 1-4 audit of the AT4_r miss (`out/audit/at4r-miss-audit-2026-11-12.md`) found the miss at level 1:
the band [.16, .23] is a cross-sectional children's level correlation carrying years of accumulation and the
achievement-to-belief path, while the simulator's mindset starts independent of attainment and its end test is almost all
in-run learning. (4 Nov) had returned AT4_r to a sign band for this reason; `target_uncertainty._staged_band`
dropped that decision by taking the clause's re-derived band, and this table's condition 1 read "Yes" from that view.
Restored: `target_uncertainty.py` now keeps the sign band (`staged_block`, `SIGN_BAND_DECISIONS`) and no longer lists
AT4_r in `CORE_CANDIDATES`. AT4_r returns only through routes: a design-matched source (prospective,
prior-controlled, children) with its interval mapped blind, or a simulator run that carries mindset over a pre-history and
declares the missing reverse path. Direction needs an AT5-type statistic. The other four columns are
unchanged. Edited by hand: no tool generates this table.

## The coupling vs common-cause experiment (rival_coupling_cc.py; stopped by its own rule, 10 Nov 2026)

A fresh agent that had not seen this table pre-registered the refitted-rival experiment, took the cross-family review's
fixes (Amendment 1), and ran the factorial first: growth coupling on/off x anchor encoding on/off, at the counted
designs' sizes. Its stop rule fired before any refit:
- **Growth coupling does not move the transfer statistic.** Tutoring maths q4 and measuring the untaught neighbour q2:
  latent effect -0.003 SD (z -1.19, 10 worlds) between coupling and the strict common cause. The coupling mechanism as
  implemented produces no measurable near-transfer to an untaught neighbour, which bears on its own claim
  (mechanisms.yaml, coupling).
- **The longitudinal panel statistic is not usable.** Observed-score RI-CLPM cross-lags read about .38 in every cell,
  with or without coupling (biased about +.2), and no panel design wholly inside ages 8-11 exists in the repo.
- **Where the unrefitted models do differ:** persistence of a taught gain at day 359 (.39-.40 with coupling,
  .32-.33 without), the size of the direct tutoring effect (latent .96-.98 vs .78-.81; on observed scores the θ/L
  readout reverses the sign of the difference), and summer loss (P13 .18-.19 vs .26-.27). A refit could absorb any of
  these.
- **The exact-zero confound is confirmed**, and anchor encoding alone matters, so any common-cause rival is "zero growth
  coupling with retained anchor encoding".

**Consequence for the core:** P8_pre_post and NWa_r cannot be admitted through a transfer or panel statistic. The
closest discriminating designs are a fade-out design (persistence of a taught gain) and the size of a direct tutoring
effect. Either needs a new registration and a new review, because it goes beyond the review's fixes. The refit, floor
and separation code is written but untested on real runs.
