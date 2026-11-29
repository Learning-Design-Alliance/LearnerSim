# M4 harness review: which nomination rule turns help events into a survey answer

**Outcome, stated first.** Freeze the **count rule**: an asker names helper j when j gave **at least 7** of the asker's year-2 peer help events (`M4_C = 7`, calibrated on seed 0 to the source mean of 2.47 only).
- It moves naming-nobody into the source band (.173 / .182 against .185–.219). The share rule gives .04.
- It raises named SD from 1.1 to 1.8, and makes skew positive in 80–93% of classes.
- **No rule reaches the source's spread** (SD 2.73, skew ≈ 1.09, maximum 14). The remaining gap is a **model finding, not a harness one**: help events stay inside a friend set of about 3.8 (SD 2.3, capped at 12). Even naming every actual helper gives SD 2.2, and maximum 12.
- Reciprocity is reported only: .567 / .553 under the count rule, with the count-matched random-friend null at .672 / .668.

## Question and source
- **Source.** van Rijsewijk et al. 2016 and the SNARE samples (K16 §1.1–1.3; K17 §1.1, §2.1).
  - Item: "who helps you with problems"; unlimited nominations within class; no reference period ("whom do you generally turn to").
  - Named per pupil: mean 2.47, SD 2.73 (2.6–2.95), 18.5–21.9% naming nobody, maximum 14. Skew is positive in every class (M 1.09).
  - In-degree: SD 1.64–1.75 (per class); 8.1–10.0% never named. Reciprocity 43.5–49.1%.
- **Model.** Year-2 peer help events in `w.help_edges` (helper, asker), all routed to union friends (`world.py`, `attempt`).
- **The registered harness** (`patterns.m4_nominations`) names j when j gave a share ≥ q of the asker's events. The share ignores volume, and at q = .134 it can never name more than ⌊1/q⌋ = 7.

## Method
- **Runs.** Base model, seeds 0 and 1, N = 1,500. Each ran in-process through `patterns.main()` with `TAG=tmp-m4h`; the `out/` JSON was deleted. Scripts: `v7y-calc/m4_events.py` saves each event with its day (180–359), the class and `w.friends`; `v7y-calc/m4_rules.py` scores the rules.
- **Validation.** On seed 0 the share rule reproduces the v7y registration exactly (q .1343, SD 1.08, none .038, reciprocity .620, null .643).
- **Calibration.** One parameter per rule, bisected to a mean of exactly 2.47 per seed. Integer scores get a fixed uniform boundary jitter (seed 91), which makes the parameter continuous.
- **Statistics.**
  - SD and none are pooled over learners. Skew is per class: the mean, and the share of classes above 0.
  - In-degree SD is per class, averaged.
  - Reciprocity and its null are computed as in `m4_nominations`: per class, averaged; the null names the same number of union friends at random (stream 4747).
- **Rules.**
  - (a) **share** ≥ q, the current rule.
  - (b) **count**: at least c events from j.
  - (c) **top-k**: the asker's k most frequent helpers, with k ~ Poisson(λ). A negative binomial fitted to the source needs its SD, which is a judged statistic, so it is excluded. A Poisson fits the mean alone, and its shape is an assumption.
  - (d1) **recency**: j helped in the last W school days before the end of year 2 (the survey moment).
  - (d2) **persistence**: j helped on at least c distinct days ("generally turn to").

## Results (seed 0 / seed 1, N = 1,500)
| Rule (parameter s0 / s1) | SD | None | Max | Skew; classes > 0 | In-SD | Never | Recip. (null) |
|---|---|---|---|---|---|---|---|
| Source | 2.73 | .185–.219 | 14 | 1.09; 1.00 | 1.64–1.75 | .081–.100 | .435–.491 |
| (a) share, q .134 / .130 | 1.08 / 1.11 | .038 / .040 | 7 / 5 | −.18 / −.06; .30 / .38 | 1.95 / 1.91 | .131 / .127 | .620 / .648 (.643 / .664) |
| (b) count, c 6.87 / 6.28 | 1.80 / 1.84 | .170 / .170 | 10 / 10 | .34 / .42; .83 / .90 | 1.78 / 1.79 | .121 / .115 | .572 / .590 (.669 / .678) |
| (b) count, frozen c = 7 (mean 2.45 / 2.37) | 1.79 / 1.80 | .173 / .182 | 10 / 9 | .32 / .40; .80 / .93 | 1.77 / 1.76 | .121 / .131 | .567 / .553 (.672 / .668) |
| (c) top-k, λ 3.56 / 3.62 | 1.45 / 1.46 | .064 / .065 | 8 / 8 | .42 / .41; .88 / .92 | 1.84 / 1.81 | .114 / .113 | .624 / .649 (.641 / .660) |
| (d1) recency, W 29 / 36 days | 1.79 / 1.80 | .147 / .147 | 9 / 11 | .46 / .44; .92 / .87 | 1.77 / 1.77 | .121 / .107 | .592 / .606 (.660 / .670) |
| (d2) persistence, c 6.70 / 6.15 days | 1.79 / 1.84 | .170 / .170 | 9 / 10 | .32 / .41; .80 / .88 | 1.79 / 1.80 | .121 / .116 | .577 / .589 (.672 / .691) |
| Every helper (no parameter; mean 3.62 / 3.52) | 2.24 / 2.16 | .038 / .040 | 12 / 12 | .62 / .59; .95 / .95 | 2.13 / 2.09 | .037 / .038 | .940 / .938 |

## Choice (on SD, none-share and skew; not on reciprocity)
- **The three volume-sensitive rules, (b), (d1) and (d2), tie on SD** at 1.79–1.84. The share rule (1.1) and Poisson top-k (1.45) are clearly worse.
- **None-share decides.**
  - Count and persistence give .17–.18, inside or at the edge of the source's .185–.219, and inside HN4's band (.15–.25).
  - Recency gives .147, below that band on both seeds.
  - The share rule (.04) and top-k (.06) miss.
- **Skew.** Recency is a little higher (.45 against .38 for count), but every rule is far from ≈ 1. It does not outweigh the zeros.
- **Count against persistence.** They are the same rule in practice: a helper rarely helps the same asker twice in one day. Count is the simpler one.
- **Why the rule matters.** The source's spread sits on the asking side (K17 §2.1). The share rule discards asking volume, and with it every low-volume asker who should name nobody. The count rule keeps volume.
- **Frozen parameter.** The integer c = 7: seed 0 at mean 2.454 (the jittered fit was 6.87), with no jitter draw. Seed 1 at c = 7 gives mean 2.37, a check rather than a refit.

## Is the remaining gap the harness or the model? The model.
- **The candidate set is narrow and even.**
  - Friend union: mean 3.83 / 3.74, SD 2.30 / 2.26, capped at F_MAX = 12, so the source's maximum of 14 is unreachable by construction.
  - Distinct actual helpers: 3.62 / 3.52 (SD 2.24 / 2.16).
  - Asking volume is mildly spread: CV .70 and skew .45; only 3.8–4.0% have no peer event.
- **Naming every actual helper**, the widest any rule over these events can be without favouring arbitrary askers, gives SD 2.2 at a mean of 3.6 and a skew of .6.
- **Diagnostic only.** Adding a Gamma asking trait to the events (shape 1.2, mean 1, by Poisson thinning) and re-fitting c gives SD 1.97–2.02, none .17–.19 and skew .55–.62. That shape was derived from HN4 itself, so this is not a test.
  - Even strong asking heterogeneity stays below 2.2: the friend-set cap binds.
  - **Reaching SD 2.7 needs a broader or more unequal candidate set**, e.g. v7y's "who knows" ties, or the source's broader friendship (5.1 named). That is a mechanism question for a registration, not for the harness.

## Reported, never used to choose: reciprocity
- **The count rule gives .567 / .553**, inside M4's .30–.60 but above the source's .435–.491.
- **Its count-matched random-friend null is .672 / .668**, so reciprocity now sits about .11 **below** its null, where the share rule sat on it (−.02).
- **The shift is the instrument's.** A low-volume asker names nobody, yet can still be named by a friend; this cuts the returns. It is not a return-help mechanism, and it must not be read as HN8 passing.
- **v7y's A2/A4 predictions were written under the share rule**, so they need re-deriving under c = 7 before v7y is registered.

## Recommendation for the registered harness
- `M4_RULE = "count"`, `M4_C = 7`: an asker names j when j gave at least 7 of the asker's year-2 peer help events. Frozen from seed 0, N = 1,500.
- **Report every run:** `M4N_named_mean` as a check (no refit; flag it if it leaves 2.0–3.0), named SD, none-share, maximum, per-class skew (mean and share > 0), in-degree SD, never named, and reciprocity with its null.
- **Keep the share rule as a reported column** for comparison with earlier runs.
- **Caveat.** A count threshold is tied to the model's event rate (median about 63 peer events per asker per year). A change that moves ask volume moves the named mean; under this rule that is a real effect, as in a survey, so c stays frozen. HN4 (SD) and HN5a (skew) stay failing under every rule; they belong to the candidate-set mechanism.
- **Not kept:** the per-seed event files (working copy) and the `tmp-m4h` out files (deleted).
