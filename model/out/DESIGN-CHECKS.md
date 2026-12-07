# Design checks (QUEUE 3b): KP-b, LB, G4 measured the sources' way

Exploration, seed 0, N = 500 (`OVERRIDE=N_LEARNERS=500 OMP_NUM_THREADS=1 python3 design_checks.py --seed 0`, about 2 min).
patterns.main() runs in-process with hooks, so registered and variant values come from the same learners (the
registered ones equal the stored wt500 base seed-0 run). Base after step 2; these harnesses never call
`answer_short`, and the output is identical with step 2 off. Nothing here is registered.

| Check | Registered | Variant (source's design) | Band | Mismatch? |
|---|---|---|---|---|
| KPb_strong / weak_e / weak_n | .327 / .288 / .494 | end of own teaching block: .455 / .416 / .406 | .55–.75 / .40–.60 / .40–.60 | yes (timing): weak arms pass, strong still fails |
| LB_ratio | 1.83 (12 mo) | mean 3–120 mo 1.86; guess-corrected 1.28; facts 1.16–3.28 | ≥ 2 | interval yes but immaterial; scoring, content inconclusive |
| G4_skip | −[sealed] | self-report proxy −[sealed] (start of year 2: −[sealed]) | −[sealed] to −[sealed] | construct yes; the proxy moves it further out |

## KP-b
**Source** (K1 §3.2; Bao & Redish 2006, Table 2; arXiv preprint read in full): 14 introductory mechanics classes,
778 students; FCI pre and post on five force–motion multiple-choice items coded expert / naive / null; class model
density; arms are recitation methods. Pre .69 naive; post .66 expert (tutorial), .46 / .50 (traditional). The file
says only "pre/post", a post-test closing the course; "immediate" is the panel's word (conceptual.md §1).
**Harness.** `kp_end` reads all misconception components (q = 1, 3, 5; lessons on days 45, 135, 225) at day 360,
135–315 days after the lesson and across the summer for q = 1, 3. `kp_before` (day 220) matches the pre-test (.654, in band).
**Variant** (`kp_components`): the same statistic per lesson group, the day after its lesson and at the end of its
45-day block (days 90, 180 before the summer, 270), pooled by component as `kp_end` pools.

| Read at | strong | weak_e | weak_n |
|---|---|---|---|
| day after lesson | .157 | .148 | .648 |
| end of own block (post-test analogue) | .455 | .416 | .406 |
| day 360, same groups (registered design) | .332 | .286 | .494 |

Each group loses .12–.13 expert weight between block end and day 360. Expert states are built by the block's
practice, not the lesson, so the day chosen as "post-test" matters; block end is my analogue.
**Mismatch: yes.** The harness reads retention; the source read the end of instruction. Proposed correction (under
the rule, through review): read the three post statistics for each component at the end of its own teaching block,
pooled. On seed 0 both weak statistics enter their band and KPb_strong stays .10 short, so the strong-course
clash is not a timing artefact.

## LB
**Source** (H2 §2.3; Conway, Cohen & Stanhope 1991, full text; no page or table in the file): 373 former Open
University cognitive-psychology students, intervals 3–125 months; concepts recognised 71%, recalled 32.3% (names
68.5% / 30.2%), means over all intervals; both "declined over the first 36 months and then stabilized at above-chance
levels". Scores are raw against chance, so 71% is not guess-corrected; the option count is not in the file.
**Harness.** `lb_year`: maths q 0–7, one 40-item form, MC vs CR, 365 days after year end.
**Variants** (`lb_at`, `lb_facts`): intervals 0–120 months; MC corrected as p − (1 − p)/3; facts.py items studied, then
recalled with feedback 9 times over a 240-day course, tested at the same intervals (expected values; facts' MC
familiarity does not decay). Fact difficulty is free, so it is a grid (−1 to +2).

| Interval (months) | 0 | 3 | 12 (registered) | 36 | 120 | mean 3–120 |
|---|---|---|---|---|---|---|
| MC / CR | .570 / .333 | .544 / .306 | .528 / .288 | .518 / .279 | .512 / .273 | .519 / .279 |
| ratio / guess-corrected | 1.71 / 1.28 | 1.78 / 1.28 | 1.83 / 1.29 | 1.86 / 1.28 | 1.88 / 1.28 | 1.86 / 1.28 |

Facts, mean 3–120 months, difficulty −1 / 0 / +1 / +2: recall .71 / .51 / .30 / .14; ratio 1.16 / 1.38 / 1.91 / 3.28
(corrected 1.08 / 1.18 / 1.42 / 2.07). At the source's recall level (about .30) facts give 1.91, as the skills do.
**Reading.** The interval adds .03; most of the ratio is there at 0 months. Corrected, it is flat at 1.28: beyond
guessing the model has no differential forgetting of recognition, and recognition rescues 11% of unrecalled items
(a 4-option source would imply 43%). Facts reach ≥ 2 only with recall far below the source's 32%.
**Mismatch.** Interval: yes in design, immaterial on seed 0. Scoring: none if the source had four options (both raw;
correcting only the model would itself mismatch); otherwise raw ratios are not comparable (a 4-option reading of
the source corrects to 1.90). Inconclusive until Conway's format is read; content inconclusive (free fact
difficulty). Proposed: LB as mean MC over mean CR across 3–125 months, and Conway's option count added to H2 §2.3;
if not four, compare guess-corrected ratios, each at its own chance. No band change follows from these results.

## G4
**Source.** Schwinger et al. 2014 (I2 §2.5, abstract only): 36 field studies, 49 effects, N = 25,550, r = −.23 (−.46
to .02); self-handicapping is an excuse made in advance, "such as not studying". The file names neither instrument
nor achievement measure; self-report is the panel's reading (conceptual.md §2); PALS self-handicapping α .84
(G1_reporting.md). Fritz et al. 2023 (I2 §2.6, full text): work avoidance r = .190 (3 studies, CI .015–.354),
mastery-approach −.169 (24); self-reported goals; dishonesty behavioural or self-reported.
**Harness.** G4_skip = r(share of assigned maths work skipped, end test); G4_wa / map = r(true end goals, harvest rate).
**Proxy.** No self-report exists in the model. Closest defensible: the disposition that drives skipping, the logit
of p_skip in `school_day` (work avoidance, performance-avoidance, mastery, belonging), read as a scale score with
noise at α .84 (own stream, mean of 200 draws), at year end or the start of year 2.
r with end test: −.479 true, −.440 at α .84, −.403 also with achievement ρ .80 (assumed); start of year 2 −.465 /
−.428 / −.391. r(disposition, skip share) = .91: the behaviour is already a noisy reading of the same quantity, so
its self-report correlates more strongly with achievement, not less. G4_wa [sealed] → [sealed] (α [sealed] assumed), G4_map
−.087 → −.082 (−.092 at year-2 start): in band either way.
**Mismatch: construct yes, no harness correction to make.** The proxy moves G4_skip away from the band. If
self-handicapping is a distinct threat-driven quantity only partly expressed in skipped work, the model lacks it
(a mechanism question). Source side inconclusive until Schwinger's instruments are read (only the abstract was).
