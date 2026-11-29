# Row 222: the targets that could separate the rivals

19 Nov 2026, claude/unspecified. Companion to `diag/_row222.py` (the switches and their pre-registered reads) and
`mechanisms.yaml` (the rivals, under belonging-identity and peer-help-networks). asks for the rivals to be
carried with probabilities, so what matters is which published statistics would shift weight between them, and how
far each is from being a target the model can be scored on.

## What exists now

- **No target in `targets.yaml` reads agentic engagement or who explains.** `A1_partial` (engagement and the next
  week's change in support, `patterns.v5d_end`) is a plumbing check (`> 0`), with no band and no source record.
- **No corpus in `data/data-sources.json` logs agentic engagement, or a helper explaining rather than answering.** Every
  statistic below is a published survey or experiment value, not a corpus test.
- The simulator statistics exist only in this study's readout (`rivals_readout`: `r_ae_map`, `r_ae_pap`, `r_ae_val`,
  `r_ae_beta`, `r_ae_tsup`, `gap_map`, `r_expl_pap`), not in `patterns.py`.

## Candidates

Intervals for zero-order correlations are Fisher-z 95% intervals from the printed r and n, computed here, unrounded
inputs. "Provisional grade" is this session's reading of the source against PLAYBOOK 4.4's codes. **It is not a blind
grade:** this session has read model values for these statistics (the briefing's .67, this study's base reads), so
under 4.4 each needs two blind grades, one from another model family (`cross_family_grade.py`), from a clean excerpt,
before any is scored.

| Candidate | Separates | Source value (location) | Interval | Provisional grade, codes | Distance to usable |
|---|---|---|---|---|---|
| AE_r_map: r(agentic engagement, mastery-approach) | ae-goal-at-source-size against the base form (r .66) | r .28, 632 Chinese undergraduates (Jiang & Zhang 2021, Table 1) | [.21, .35] | hazy: N (one study), AGE (undergraduates against the model's ages 8.5-10.5) | far: needs a `patterns.py` statistic, a target record, blind grades; Hidiroglu & Sungur 2015 (153 7th-graders, beta .43, Table 6) is closer in age but prints a beta among goals, not r |
| AE_r_pap: r(agentic engagement, performance-approach) | ae-goal-general against mastery-only forms | r .31, same sample (Jiang & Zhang 2021, Table 1) | [.24, .38] | hazy: N, AGE; contradicted in direction of significance by Hidiroglu & Sungur (n.s.) | far, as above; the two sources disagree, so a second age-matched source comes first |
| AE_r_auto: r(agentic engagement, autonomous motivation) | ae-interest | r .44, 248 Korean university students (Reeve 2013 Study 2, Table 5) | [.33, .53] | hazy: N, AGE; ID (autonomous motivation is interest plus identified regulation; the model's value state is interest and utility) | far; and inside the model (world defaults, spent seed 1) value and self-concept correlate about .94, so this and AE_r_eff cannot separate ae-interest from ae-efficacy until the model's two states are less collinear |
| AE_r_eff: r(agentic engagement, academic efficacy) | ae-efficacy | item-level r .32-.63 for the five retained items, 271 university students (Reeve 2013 Study 1, Table 1, p. 583); competence r .43, 365 high-school students (Reeve & Tseng 2011, Table 2) | item range only | hazy: ID (item-level, not scale-level), AGE | far; needs a scale-level r at the model's ages |
| AE_xlag: support -> later agentic engagement, within person | ae-autonomy-support against no direct path | .12 RI-CLPM, .14 CLPM, 2,908 Korean secondary students over four waves (Jang, Basarkod, Reeve et al. 2024, Results); beta .09 n.s., 302 middle-school students (Reeve 2013 Study 3, pp. 588-589) | not printed in what was read | soft: two studies agree on a small positive path; AGE (secondary) and the preprint's interval not read | nearest: the model has the weekly panel (`weekly_ae`); a statistic matching an RI-CLPM within-person lag over the model's weekly steps needs a conversion argued from the estimand (PLAYBOOK 4.4, temporal scope) |
| A1 companion: engagement -> later support | none of row 222's rivals directly; constrains TS_AE, which sets how much any rival's engagement reaches support | beta .30 and .23 (Reeve 2013 Study 3, p. 588-589); .18 and .11 (Jang et al. 2024) | not printed in what was read | soft: replicated in direction, AGE | near: `A1_partial` already computes a version; needs a band, a record and the same lag conversion |
| EX_map_null: mastery goal does not change openness to a partner | explain-competence-rate against explain-goal-gate | etap2 .00, mastery against no goal, both experiments, 74 and 125 Dutch university students (Poortvliet et al. 2007, pp. 1440, 1442); self-explanation F(2, 101) = .01 by manipulated goal, 140 undergraduates (Belenky & Nokes-Malach 2013, p. 1884) | not printed | hazy: ID (openness of information exchange, and self-explanation, are not a helper explaining rather than answering), AGE, N | far: no corpus or published study measures who explains to a peer by goal; the model statistic (`gap_map`) is latent-only |
| EX_pap: performance goals reduce openness | explain-competence-rate's slope | etap2 .04-.07 (Poortvliet et al. 2007, pp. 1440, 1442); distortion etap2 .04 (Poortvliet et al. 2009, Experiment 1) | not printed | hazy: ID, AGE, N | far, as above |

## Reading

- The engagement rivals have published correlates; none is at the model's ages and each rests on one or two samples,
  so as targets they would be report-only or fit bands, shifting the rivals' weights a little each. The firmest
  separating evidence is the size of the goal correlation itself (.28 against the model's .66): that alone moves weight
  away from the base form toward ae-goal-at-source-size, whichever other drivers are on.
- The cross-lagged path (AE_xlag) and its reverse (the A1 companion) are the nearest to usable, because the model
  already logs the weekly panel they need.
- Who explains has no usable target: the sources measure neighbouring behaviours in adults. Its rivals stay OPEN:
  NEEDS A TARGET (PLAYBOOK 12.2), and a study that logs peer help as explain or answer by the helper's goal would settle
  it (a COMMUNITY-STUDIES.md paragraph is the next step if David wants one).
- Inside the model at world defaults (spent seed 1), ae-interest and ae-efficacy are near-equifinal because value and self-concept correlate about .94;
  that is a property of the model's belief states, not of the sources, which separate them.
