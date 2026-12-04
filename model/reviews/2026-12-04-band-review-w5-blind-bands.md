# Band review: wave-5 bands for M3_qw, DC4 per reading, V8_lag_Q_angle, N1_low_mean, PS_rel and KPbT_strong (D0059)

Written 4 Dec 2026 for the pull request that records D0059. This file is the band record for six rows that the readout
pull requests D0050, D0051, D0053, D0054, D0055 and D0058 added without a band. Each of those reviews said the band
would be set later by a reader who had seen no simulated value of the row; this is that reader's record. **It contains
no model value**: no band here was set, moved or checked against a simulated reading. **No file the band-review check
guards is edited**: `model/targets*.yaml`, `model/targets.py`, the fast targets, plants and references are untouched,
and every row stays report-only in this repository. The bands are read by the search programme's wave-5 reading,
which scores a row only with this record and its own feasibility check.

## Blindness

The reader had seen no simulated value of any of the six rows, their companion keys (M3_p_mixed, M3_coconstruct,
SC_r_ms, SC_r_vh, V8_lag_r1, V8_lag_r0, N1_low_games, the PS_rel cut and count keys), or of any KP-b key, and read no
KP-b band. It opened no run output, emulator output, fast-tier reference or base value. Disclosed, because they could
anchor a reader: the registered bands of rows that are not these keys (M3_pairs, M1_switch_rw, DC4_near_minus_far), the
earlier band of V8_lag_Q on its ratio and the PS_rel bands (both of which this record restates, so reading them was the
task), and, in N1_low's registry entry, its per-seed SD (a noise level, not a value). Nothing here was compared with
any of them.

## The rule each band follows

Each band states its `interval_type` (ci-mean, prediction, asymmetric, sign-only, after the inference stance of the
search programme) and what its variance already holds: **sampling**, **heterogeneity** (between studies, populations or
settings), **instrument and representation** (how the source's count is read as the row's statistic), and
**transport** (age, setting, construct). Where between-study variance cannot be estimated from the source, the band
says so; for a correlation-type row the field default tau² = .01 is added and the edges are also given at 0 and at
twice it. For shares and ratios the field default is 0, so nothing is added and the band says what stands in for it.
An asymmetric band is carried as two variances centred on the stated centre, not the interval's midpoint. Every number
is rounded once, at print, from unrounded inputs.

## Bands

| row | centre | low | high | interval_type | variance holds |
|---|---|---|---|---|---|
| M3_qw | .77 | .39 | .95 | asymmetric (envelope of readings' 95% intervals) | sampling (clustered), representation; heterogeneity not estimable (one study), field default for shares 0 |
| DC4_vh_near (observed, year 1) | .055 | -.19 | .30 | prediction | between-country heterogeneity (printed), representation, history transport, field tau² .01 |
| DC4_vh_far (observed, year 1) | -.10 | -.33 | .12 | prediction | as DC4_vh_near |
| DC4_vh_out (observed, year 1) | -.069 | -.30 | .16 | prediction | as DC4_vh_near |
| V8_lag_Q_angle (radians) | .765 | .464 | .986 | prediction (one system's true value), asymmetric | sampling, between-system heterogeneity, the unknown error covariance |
| N1_low_mean | .060 | 0 | .144 | ci-mean, truncated at 0 (asymmetric) | sampling and between-trial spread; between-study not estimable; age transport added at reading (off-age row) |
| PS_rel_or | .49 | .31 | .54 | asymmetric (envelope of 95% ci-means) | sampling (learner bootstrap), instrument variants; heterogeneity not estimable, a population sensitivity given |
| PS_rel_stop_easy | .024 | .015 | .040 | asymmetric (as PS_rel_or) | as PS_rel_or |
| PS_rel_stop_hard | .050 | .049 | .094 | asymmetric (as PS_rel_or) | as PS_rel_or |
| KPbT_strong (proxy) | .66 | .38 | .94 | prediction, with a transport variance | sampling (bound), construct transport, population transport |

Grades: every row here is hazy except V8_lag_Q_angle (soft, as its ratio band was) and the PS_rel rows (hazy, as
registered). KPbT_strong is a proxy: it never supports a finding alone, and every reading is run with and without it.
Rows whose band admits zero at the cut (all three DC4 readings) are reported beside their verdict as uninformative about
the effect at the cut.

### M3_qw: the share of mixed pairs on trap items that settle on the wrong answer

**Source.** Levin, I., & Druyan, S. (1993). When sociocognitive transaction among peers fails: The case of
misconceptions in science. *Child Development, 64*(5), 1571-1591. https://doi.org/10.2307/1131553. Grades 6, 8 and 10
(mean ages 11;9, 13;9, 15;10; p. 1574), Israel, 360 pupils; groups of four discussed two speed problems to consensus.
The misconception item is the common carrier problem (two dogs on a carousel; "same speed because one object carries
them"); the misconception did not weaken with grade (single-object answers 72%, 63%, 63%; p. 1576), which is the
reason the source transports to younger pupils at all.

**What the source counts.** Table 4 (p. 1580), common carrier, response during the transaction: of 26 pupils right at
pretest, 8 ended on the wrong answer, 11 mixed and 7 held; of 94 wrong at pretest, 6 ended on the right answer, 24
mixed and 64 held. Group compositions (Method, pp. 1574-1575; Results, p. 1578): 12 groups all wrong, 10 with three
wrong and one right, 8 with two and two, so 46 of the 94 wrong pupils had a right peer (in some all-wrong groups the
experimenter proposed the right answer, so the exposed number lies between 46 and 94). Table 3 (p. 1579), the balanced
2:2 groups, at the posttests: right pupils 8 consistent, 2 inconsistent, 0 no regression; wrong pupils 0 consistent,
3 inconsistent, 7 no progress.

**Derivation.** A mixed pair settles wrong when the right member yields, right when the wrong member yields; the
simulator's mixed pairs always settle, so M3_qw (= M3_qw_settled) is y_r / (y_r + y_w), with y_r and y_w the yield
rates. Primary (end of discussion, Table 4): y_r = 8/26; y_w = 6/46 gives .702, y_w = 6/94 gives .828; centre their
mean, .765. Reading R (Table 3, balanced groups, posttests): 10/10 against 3/10 gives .769. Each rate's interval is a
beta interval (half a count added to each side) with effective n halved (pupils sit in 18 mixed groups and no intraclass correlation is printed: a stated
design effect of 2); 400,000 draws. 95% intervals: .702 [.387, .904]; .828 [.553, .951]; .769 [.547, .946]. **Band:
the envelope, [.77; .39, .95]**, asymmetric. Rival reported, not in the band: counting the pupils left mixed as half a
switch each gives .570 [.378, .731]; it is refused for the band because the simulator's pairs never stay mixed.

**Transport, stated.** Groups of four against pairs: in 3:1 groups the right member faced a wrong majority, which
raises y_r against a pair; the balanced 2:2 reading, which has no majority, gives the same value (.77), so the effect is
not visible at this sample size. Ages 11-16 against about 10. One study, so between-study variance cannot be estimated
and the field default for shares is 0; the envelope over readings is what stands in for it.

### DC4 per pair reading (DC4_vh_near, DC4_vh_far, DC4_vh_out), on observed self-concept at year 1

**Sources.** Guo, J., Marsh, H. W., Parker, P. D., & Dicke, T. (2018). Cross-cultural generalizability of social and
dimensional comparison effects on reading, math, and science self-concepts for primary school students using the
combined PIRLS and TIMSS data. *Learning and Instruction, 58*, 210-219. https://doi.org/10.1016/j.learninstruc.2018.07.007:
Table 2 (accepted manuscript p. 37), grade 4, 15 OECD countries, 67,386 pupils, mean (SD across countries) of the
self-concept correlations: reading-maths .256 (.064), reading-science .374 (.070), maths-science .249 (.061); alphas
.76, .83, .80 (p. 14). Ehm, J.-H., Lindberg, S., & Hasselhorn, M. (2013). Reading, writing, and math self-concept in
elementary school children: Influence of dimensional comparison processes. *European Journal of Psychology of
Education, 29*(2), 277-294. https://doi.org/10.1007/s10212-013-0198-x: Table 1, reading-writing self-concept r .52, .46,
.45 in grades 1-3 (alphas .83/.80, .85/.83, .90/.90).

**Derivation.** The simulator's four taught domains map to maths, science, verbal (reading) and history, which no
on-age source reads. Latent correlations: maths-science, maths-verbal and science-verbal from Guo et al.'s Table 2,
drawn jointly for a new country from its between-country SDs (pair correlation .5 between the three); whether Table 2 is
latent or manifest is not stated beside the table, so half the draws disattenuate it with the printed alphas. History
pairs: maths-history as maths-verbal and science-history as science-verbal, each with an N(0, .10) departure (history is
unread; a stated judgement). Verbal-history: reading-writing from Ehm et al., disattenuated (.50 to .64 across grades),
uniform over that range, plus an N(0, .10) departure (history is not writing). Each reading is then computed as the
simulator computes it and multiplied by .85, the simulator's observed self-concept reliability (both members of a pair
at .85). Field tau² = .01 added to each reading (Guo et al. and Ehm et al. disagree on maths-verbal at grades 3-4: .256
latent against .03 to .19). 400,000 draws; centre the median, edges the 2.5th and 97.5th percentiles.

| reading | near pairs | centre | band at tau² .01 | at tau² 0 | at tau² .02 |
|---|---|---|---|---|---|
| DC4_vh_near | maths-science, verbal-history | .055 | [-.19, .30] | [-.096, .20] | [-.26, .37] |
| DC4_vh_far | maths-science | -.10 | [-.33, .12] | [-.22, .0075] | [-.40, .20] |
| DC4_vh_out | maths-science (verbal-history in neither) | -.069 | [-.30, .16] | [-.19, .050] | [-.37, .23] |

Companions, reported only: SC_r_ms .24 [.0058, .47], SC_r_vh .48 [.22, .75] (tau² .01). **What the source says about the
near pair:** on-age, maths and science self-concepts correlate no more than maths and reading (.249 against .256) and
less than science and reading (.374), so the maths-science pair is near only in the readings that add verbal-history.
All three bands admit zero: each reading is uninformative about the effect at the cut, and says so beside its verdict.

### V8_lag_Q_angle: atan2(r1, r0), r1 = r(value a year later, test), r0 = r(value now, test)

**Source.** TIMSS 2023 Longitudinal, grade 4 (2023) to grade 5 (2024), nine systems (mean ages 9.8-10.8 at grade 4),
seven common "Students Like Learning Mathematics" items, a two-wave ordinal factor model per system, grade-4 maths
plausible values, total student weight, 150 jackknife replicates, five plausible values pooled. Per system r0 and r1
(SE): Georgia .152 (.031), .110 (.029); Italy .155 (.025), .228 (.029); Jordan .144 (.043), .125 (.034); Korea .284
(.021), .300 (.022); Kosovo .152 (.033), .105 (.037); Montenegro .110 (.030), .103 (.024); North Macedonia .064 (.031),
.040 (.027); Slovenia .178 (.024), .194 (.025); Sweden .140 (.026), .122 (.031). (IEA, TIMSS 2023 Longitudinal; the
per-system values are the search programme's computation from the public files.)

**Derivation.** The ratio band (centre .96, low .50, high 1.51; a prediction interval for one system's true ratio,
the union over error-covariance assumptions and the ratio and log scales) carries over wherever r0 > 0, which holds in
every system: angle = atan(ratio). **Band [.765; .464, .986] radians**, asymmetric. Check on the angle itself, with no
pole: per-system angles, delta-method variances, DerSimonian-Laird random effects, prediction interval for one system's
true angle with t on 7 df: [.595, .977] with the error correlation .55 (tau² .0050, Q 13.9 on 8 df), [.538, .998] at .8,
[.723, .893] at 0; centre atan2 of the mean r1 and mean r0, .766. Both sit inside the mapped band, so the mapped band
stands. The simulator's own seed noise enters through the reading's seed term, not the band.

### N1_low_mean: the mean final share of uncommitted members adopting the minority practice below the tipping point

**Source.** Centola, D., Becker, J., Brackbill, D., & Baronchelli, A. (2018). Experimental evidence for tipping points
in social convention. *Science, 360*(6393), 1116-1119. https://doi.org/10.1126/science.aas8827 (accepted manuscript,
City, University of London repository). Text (p. 1118): below 25%, "on average only 6% of the non-committed population
adopted the alternative behavior by the final round". Fig. 3 (manuscript p. 11), the five below-threshold trials read
off the figure as (committed share, final adoption): (.167, 0), (.192, .056), (.200, .165), (.200, 0), (.207, .078);
their mean, .060, reproduces the printed 6%.

**Derivation.** N1_low_mean averages many games (27) at committed shares .08, .16 and .20, so its estimand is the mean
adoption of a below-threshold game, not one game: interval type ci-mean over the five trials, t on 4 df. Mean .0598, SD
.068, interval [-.025, .144], truncated at 0: **band [.060; 0, .144]**, asymmetric. A maximum over three games
(N1_low) sits above a mean, so N1_low's one-sided band (below .2) does not carry over. Two of the simulator's committed
shares (.08, .16) lie below the source's lowest (.167); adoption falls with the committed share in the source's own
model, so they pull the mean toward the low edge, which the band holds. One study: between-study variance cannot be
estimated (shares: default 0). The row stays off-age (adults online), so the reading adds its age-transport widening on
top of this band, as for N1_low.

### PS_rel_or, PS_rel_stop_easy, PS_rel_stop_hard: stopping after an error, by item difficulty, mathematics

**Source.** EDM Cup 2023 (ASSISTments action logs; ASSISTments Data Terms of Use: analysis only, no redistribution;
aggregates public), learners whose median skill-code grade is 3-5 (about ages 8-11). A stop is an error that is the
last attempt of a learner's maths on a day; an error on the final problem of a completed assignment is forced and
leaves the risk set; easy and hard are the top and bottom fifths of item p (items with at least 10 first encounters);
PS_rel_or is the Mantel-Haenszel odds ratio of stopping, easy against hard, over learner by error-run strata; learner
bootstrap, 1,000 draws. Detection floor passed (planted odds ratios 1, 2 and 0.5 recovered on three seeds; forced ends
alone read 1.0 on the separated statistic and 0.56 on the literal one); the deranged-difficulty control read 0.97.

**Checked against the ported readout (D0055).** Mathematics only: EDM Cup is all mathematics, so the sitting is
learner by day, as the simulator's learner by domain by day. Forced ends out: QUIT_LOG 1 leaves the day-budget ends out
of the risk set, as the source leaves completed assignments' ends out. A stop is a chosen quit in both. The bands
therefore stand as registered: **PS_rel_or [.49; .31, .54], PS_rel_stop_easy [.024; .015, .040], PS_rel_stop_hard
[.050; .049, .094]**, each the primary estimate with the envelope of the 95% learner-bootstrap intervals of the primary
and its instrument variants (tie rules, day cut, a 30-minute session cut, item p over every item).

**Interval type: asymmetric**, carried as two variances about the primary. For PS_rel_or the lower side's SD is .091
and the upper side's .027; PS_rel_stop_hard's lower edge sits .0017 below its centre, so its lower side holds sampling
alone, and its upper side the session-cut variant (shorter sittings stop more often, and the simulator's sittings, two
to six attempts, are shorter than either). The variance holds sampling and the instrument; one corpus, so between-study
variance cannot be estimated and the default for shares and ratios is 0. Sensitivity for the reading, not in the band:
all learners (another population, reported, never unioned) read .43 [.39, .47], .026 [.024, .028] and .059 [.058,
.060]; as a between-population term for PS_rel_or, tau on the log scale .145 (the log of the two populations' ratio).
The literal reading (every last-attempt error a stop) is reported and refused, as D0055 records.

We acknowledge the ASSISTments TestBed, which provided the data (Heffernan, N. T., & Heffernan, C. L. (2014). The
ASSISTments ecosystem. *International Journal of Artificial Intelligence in Education, 24*(4), 470-497.
https://doi.org/10.1007/s40593-014-0024-x). No data or per-learner value is in this repository.

### KPbT_strong (proxy, D0058): expert weight among learners whose teacher knows the misconception, end of term

**Source.** Bao, L., & Redish, E. F. (2006). Model analysis: Representing and assessing the dynamics of student
learning. *Physical Review Special Topics - Physics Education Research, 2*(1), 010103.
https://doi.org/10.1103/PhysRevSTPER.2.010103, Table II (p. 010103-11; the same numbers as Table 2, p. 18, of the
2002 preprint, arXiv physics/0207069): class model-density matrices on the five FCI force-motion items, 778 students in
14 University of Maryland mechanics classes, half with Tutorial recitations. Expert diagonal: Tutorial pre .27, post
.66; traditional pre .27, post .46.

**Why it qualifies as a proxy.** The outcome is measured as the simulator measures it: the diagonal of D = U'U / n is
the class mean of each learner's share of expert answers over the items, which is how `patterns.density` computes
KPbT_strong. Only the contrast differs (recitation format against whether the teacher knows the misconception), and the
population.

**Derivation.** Centre: Tutorial post, .66. Sampling: about 389 Tutorial students in 7 classes; a share's SD at .66 is
at most sqrt(.66 x .34) = .47 and no class-level variance is printed, so a design effect of 2: SE .034 (an upper
bound). Transport, construct: the measured contrast (Tutorial .66 against traditional .46) could arise wholly through
routes other than teacher knowledge (group work, time on the concept), so the traditional value is placed at 2 SD below:
SD .10. Transport, population: university engineering students against pupils of about 10, whose level after a term no
source gives; one term of ordinary instruction moved the expert weight .19 (.27 to .46), placed at 2 SD: SD .095. Total
SD .142: **band [.66; .38, .94]**, interval type prediction with a transport variance (without the transport terms the
interval would be [.59, .73]). Between-class heterogeneity is not printed (classes pooled); the population term is what
stands in for it. Both transport sizes are judgements anchored on the source's own differences, stated so a later
reader can replace them; the study that would remove them is the block's `wanted` field.

## Not done here

- No registry edit: each row stays report-only in `model/targets*.yaml` until a registration scores it with this
  record. An entry for any of them here would come with its own band review.
- M1_prevail_share and M1_prevail_logratio (D0052) are not in this record: the row is report-only and its review was of
  the definition.
