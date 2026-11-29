# DF1 blind target review: "forgetting does not differ by ability"

Reviewer: claude/unspecified (subagent), 2026-11-03. Blind: I read only `out/audit/memory.md` lines 215–235 (the
statistic), `a literature note` (§1.5–1.8, §3.4–3.5 and the proposed
mechanism) and `H2-forgetting-literature.md` (§2.4, R1–R2). I opened no simulator output, STATUS, QUEUE,
PREREGISTRATION, TRIAGE-LOG or other review, and nothing under any of the programme's private research folders. Every DOI below was resolved
at `https://api.crossref.org/works/<doi>` on 2026-11-03 and its title, authors, year and pages checked.

**Proposed test.** Per learner, share retained above the floor over the summer,
S = Σ_k (θ_after − floor) / Σ_k (θ_before − floor) over components with θ_before > floor, correlated with latent
start-of-year-1 maths level. Pass |r| ≤ .15 and |r| below the comparator's, pooled over five seeds.

**Verdict: REPORT-ONLY.** No source supports a two-sided band around zero for this statistic, the sources that do
measure it point to a non-negative r of uncertain size, and the statistic is not the one the cited source's
conclusion was about. Report r (with its sign and a seed-level interval) beside the floor-inclusive share and the
absolute loss by thirds, as already planned; count nothing on it.

## Read levels

| Source | Read |
|---|---|
| Semb & Ellis 1994 | ABS (OpenAlex copy of the published abstract) |
| Cooper et al. 1996 | ABS |
| Gentile, Voelkl, Pleasant & Monaco 1995 | ABS |
| Rivera-Lares et al. 2022 | ABS |
| Zerr et al. 2018 | ABS |
| Atteberry & McEachin 2021 | ABS |
| Kyllonen & Tirre 1988 | SUM (search-engine summary of the DTIC report version; the PDF returned 403) |
| Slamecka & McElree 1983; Loftus 1985 | SUM (secondary accounts in Rivera-Lares et al. 2022 and later papers) |
| Kuhfeld 2019; Workman et al. 2023 | via K15 §1.6, §1.8 |
| Underwood 1954; Shuell & Keppel 1970; Gentile et al. 1982; Slamecka 1985; McDermott & Zerr 2019 | NOT READ: DOI verified, content from the reviewer's knowledge and the abstracts that cite them; treat as unverified |

## (1) What the sources show, and with what statistic

**Semb & Ellis (1994)** state a review conclusion, not a statistic: "(f) while higher ability students learn and
remember more than lower ability students, there is no evidence for differential forgetting". The same abstract says
"(c) increasing the level of original learning differentially affects retention performance". Read together, the
claim is conditional: *at equal original learning*, ability adds nothing to forgetting; level of learning itself does
change retention. "No evidence for" is an absence of a reliable group difference, not an estimate of zero.

**The fast/slow-learner literature behind it equates original learning, and compares groups.** Underwood (1954)
set out the methodological point: fast learners retain more only because they have learned more, so comparisons
must equate degree of learning, and the conclusion depends on how it is equated. Shuell & Keppel (1970) and Gentile et
al. (1982) brought slow learners to the same criterion (more trials) and found no reliable retention difference
(unverified, not read). Gentile et al. (1995, ABS) summarise it: "Rates of forgetting among fast and slow learners
have been shown to be equivalent if learners are equated for amount of original learning on a memorization task"; in
4th–5th graders learning a poem to 75–90%, recall at 7 days was "approximately the same"; but after relearning to
the same criterion, "fast learners recalled significantly more than slow learners at both 14-day and 28-day
intervals". The statistic is a group contrast (fast vs slow) of recall after a delay. Because initial level is
equated, absolute and proportional loss coincide; the proportional-versus-absolute question does not arise in these
designs, and none reports a correlation.

**Without equating, or with other equating, the answer changes.**
- Kyllonen & Tirre (1988, SUM): 710 adults, 13 name–number pairs, an item-dropout procedure to equate learning;
  faster item-specific learners *retained more* and relearned faster despite fewer study trials, across all
  forgetting conditions; the best path model had retention determined by item-specific learning speed, r² ≈ .14
  (r ≈ .37). The authors attribute the earlier null findings to the equating procedures.
- Zerr et al. (2018, ABS; N = 281 and 92): "quicker learners were also more durable learners (i.e., exhibited
  better retention across a delay), despite studying the material for less time"; McDermott & Zerr (2019) review the
  pattern. The abstract gives no correlation.
- Both concern learning *speed* on paired associates in adults, not school maths ability, but they are the only
  sources here that measure the person-level association the proposed statistic estimates, and both find it positive.

**The scale decides the answer.** Slamecka & McElree (1983) and Rivera-Lares et al. (2022, ABS: "the rate of
forgetting proved to be independent of initial acquisition") vary degree of learning and find *parallel* curves in
the raw recall metric: equal absolute loss at higher starting levels, which is a *higher* proportional retention for
the better-learned. Loftus (1985) showed that a monotone rescaling of the same data reverses the conclusion (slower
forgetting with more learning), and Slamecka (1985) replied. So "no differential forgetting" on one scale is
differential forgetting on another; a target on a ratio is only meaningful once the scale is fixed, and the simulator's
θ scale is not the recall-proportion scale of any of these studies.

**Summer-loss studies do not report proportional loss by achievement level.** Cooper et al. (1996, ABS) report
moderation by grade, subject and income and none by gender or race; no ability or prior-achievement moderator in the
abstract. Kuhfeld (2019, via K15 §1.6) reports that larger prior-year *gains* predict larger summer *losses*
(absolute, observed scores, R² .22–.39), which is partly a shared-spring-score artefact and says nothing about level
or proportion. Atteberry & McEachin (2021, ABS) document wide individual variation in summer loss without an ability
breakdown in the abstract; von Hippel & Hamrock (2019) and Workman et al. (2023) show that seasonal gap and variance
findings depend on test scaling, which is the Loftus point at field scale. Observed-score analyses of loss by spring
level are also contaminated by regression to the mean. None gives an r between latent level and share retained.

**Answer to (1).** No. The sources show no reliable *group* difference in forgetting between fast and slow learners
*when original learning is equated*, on absolute recall (which equals proportional at equated starts). Where learning
is not equated, or equated differently, able or fast learners retain the same or more, never less, in absolute and
usually in proportional terms. No source shows "no correlation between ability and proportional retention" in
unequated learners, and no source reports a correlation of that kind for school knowledge.

## (2) What bound the sources support

None, two-sided. Derivation of why the bound is a property of the simulator, not of the sources:

- Suppose absolute above-floor loss is equal across learners (the Slamecka–McElree reading), L per learner, and
  above-floor gain G varies. Then S = 1 − L/G, a monotone increasing function of G, so r(S, level) ≈ r(G, level)
  times a factor near 1. Semb & Ellis (f) and every source agree G rises with ability, so r is positive with a size
  set by the simulator's own spread of G and its correlation with level. With r(G, level) = .4 the "no differential
  forgetting" world gives r ≈ .4, failing |r| ≤ .15.
- Suppose proportional loss is equal (the reading H2 §2.4's verdict takes). Then E[r] = 0 and |r| ≤ .15 is a noise
  band whose width depends on the number of learners and seeds, not on any source; and absolute loss then rises with
  ability.
- Kyllonen & Tirre's equated-learning estimate (r ≈ .37 with learning speed) is the only magnitude in the set.

So the sources place r somewhere in roughly [0, +.4], with no source below zero. A one-sided sign check (r not
clearly negative, e.g. the pooled interval's upper bound > 0) is more defensible than |r| ≤ .15, but it is weak
(nearly any model with no ability term in decay passes it) and the field evidence for it is lab paired-associate
learning in adults. The second clause, "|r| smaller than the comparator's", has no source at all: the literature
cannot rank two models by how close to zero this r is, and if the true value is positive it rewards the wrong model.

## (3) Is the above-floor share a fair analogue?

Not of the cited claim.
- The source claim is about forgetting *at equal original learning*. S is computed on unequated learners whose
  above-floor gains, recency of last practice, spacing and retrieval-success history all differ with ability. The
  same sources (Semb & Ellis (c); H2 R2: degree of learning, spacing and successful retrieval lengthen retention;
  Gentile et al. 1995 after relearning) say those differences *should* change retention. A positive r from them is
  the literature's own prediction, not a failure of "no differential forgetting". K15 §3.4's verdict already puts it
  this way: loss should differ "through what they learned and how it was practised, not through a separate decay
  parameter".
- The equated analogue (components matched on above-floor gain, half-life state and time since last practice, compared
  across ability) tests whether the decay function takes an ability argument. That is a code property, checked by
  reading `decay_to()`, not a counted test.
- Practical: S is a ratio with small denominators for learners with little above-floor gain, so it is noisy and
  heavy-tailed at the low end of ability; a raw Pearson r will be driven by the bottom tail. If reported, weight by
  the denominator or use Spearman, and show r by thirds.

## Recommendation

REPORT-ONLY. Report pooled r(S, latent level) with sign and seed interval, the floor-inclusive share, and absolute
loss by thirds of start level, for both models, with the expectation written down beforehand as "r ≥ 0, size
unsourced". Drop the comparator clause. If a counted test on ability and forgetting is wanted, it needs a source
measuring retention by prior achievement on equated scales in school maths, which none of the sources reviewed here
provides.

## References

- Atteberry, A., & McEachin, A. (2021). School's out: The role of summers in understanding achievement disparities.
  *American Educational Research Journal, 58*(2), 239–282. https://doi.org/10.3102/0002831220937285
- Cooper, H., Nye, B., Charlton, K., Lindsay, J., & Greathouse, S. (1996). The effects of summer vacation on
  achievement test scores: A narrative and meta-analytic review. *Review of Educational Research, 66*(3), 227–268.
  https://doi.org/10.3102/00346543066003227
- Gentile, J. R., Monaco, N., Iheozor-Ejiofor, I. E., Ndu, A. N., & Ogbonaya, P. K. (1982). Retention by "fast" and
  "slow" learners. *Intelligence, 6*(2), 125–138. https://doi.org/10.1016/0160-2896(82)90010-1
- Gentile, J. R., Voelkl, K. E., Pleasant, J. M., & Monaco, N. M. (1995). Recall after relearning by fast and slow
  learners. *Journal of Experimental Education, 63*(3), 185–197. https://doi.org/10.1080/00220973.1995.9943808
- Kuhfeld, M. (2019). Surprising new evidence on summer learning loss. *Phi Delta Kappan, 101*(1), 25–29.
  https://doi.org/10.1177/0031721719871560
- Kyllonen, P. C., & Tirre, W. C. (1988). Individual differences in associative learning and forgetting.
  *Intelligence, 12*(4), 393–421. https://doi.org/10.1016/0160-2896(88)90004-9
- Loftus, G. R. (1985). Evaluating forgetting curves. *Journal of Experimental Psychology: Learning, Memory, and
  Cognition, 11*(2), 397–406. https://doi.org/10.1037/0278-7393.11.2.397
- McDermott, K. B., & Zerr, C. L. (2019). Individual differences in learning efficiency. *Current Directions in
  Psychological Science, 28*(6), 607–613. https://doi.org/10.1177/0963721419869005
- Rivera-Lares, K., Logie, R., Baddeley, A., & Della Sala, S. (2022). Rate of forgetting is independent of initial
  degree of learning. *Memory & Cognition, 50*(8), 1706–1718. https://doi.org/10.3758/s13421-021-01271-1
- Semb, G. B., & Ellis, J. A. (1994). Knowledge taught in school: What is remembered? *Review of Educational
  Research, 64*(2), 253–286. https://doi.org/10.3102/00346543064002253
- Shuell, T. J., & Keppel, G. (1970). Learning ability and retention. *Journal of Educational Psychology, 61*(1),
  59–65. https://doi.org/10.1037/h0028756
- Slamecka, N. J. (1985). On comparing rates of forgetting: Comment on Loftus (1985). *Journal of Experimental
  Psychology: Learning, Memory, and Cognition, 11*(4), 812–816. https://doi.org/10.1037/0278-7393.11.1-4.812
- Slamecka, N. J., & McElree, B. (1983). Normal forgetting of verbal lists as a function of their degree of
  learning. *Journal of Experimental Psychology: Learning, Memory, and Cognition, 9*(3), 384–397.
  https://doi.org/10.1037/0278-7393.9.3.384
- Underwood, B. J. (1954). Speed of learning and amount retained: A consideration of methodology. *Psychological
  Bulletin, 51*(3), 276–282. https://doi.org/10.1037/h0056741
- von Hippel, P. T., & Hamrock, C. (2019). Do test score gaps grow before, during, or between the school years?
  Measurement artifacts and what we can know in spite of them. *Sociological Science, 6*, 43–80.
  https://doi.org/10.15195/v6.a3
- Workman, J., von Hippel, P. T., & Merry, J. (2023). Findings on summer learning loss often fail to replicate, even
  in recent data. *Sociological Science, 10*, 251–285. https://doi.org/10.15195/v10.a8
- Zerr, C. L., Berg, J. J., Nelson, S. M., Fishell, A. K., Savalia, N. K., & McDermott, K. B. (2018). Learning
  efficiency: Identifying individual differences in learning rate and retention in healthy adults. *Psychological
  Science, 29*(9), 1436–1450. https://doi.org/10.1177/0956797618772540

Note: Crossref returns Slamecka (1985) under the DOI `10.1037/0278-7393.11.1-4.812`, not the `11.4.812` form.
