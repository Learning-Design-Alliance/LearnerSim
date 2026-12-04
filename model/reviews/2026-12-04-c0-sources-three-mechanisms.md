# C0 sources for three mechanisms, second pass (2026-12-04)

A reading of sources for the terms that `reviews/2026-12-04-c0-sources-four-mechanisms.md` left without one in three
mechanism records (`mechanisms.yaml`: effort-state, response-and-within-task-learning, carry-over), and each record
re-rated by PLAYBOOK 5b: C0 is "the equation is written, with a source for each term". No model code, constant, band,
target or check changed with this note, and no number the model produces moved.

**How a term is counted.** A term is sourced when a published source's form or value was read at the location given.
Each term below carries one of three verdicts:

- **SOURCED**: the source states the term's form or direction for the same construct.
- **ANALOGUE**: the source states the form for a neighbouring construct; the record says how the two differ. An
  analogue counts toward C0, as the lag-1 sources counted for the day state's AR(1) in the first pass. It does not
  count toward any later rung: C3 has to test the term itself.
- **NO SOURCE**: nothing found. No term below ended there.

A constant inside a sourced term may stay fitted, judgement or structural (C3 fits it). Where a source's value differs
from the model's, the difference is reported here and left for a calibration decision; nothing was changed to meet it.

## effort-state: C0

The equation (effort(), world.py): tau = motive + .4 pi + class incentive + state + engagement + GOAL_SCALE goals + IDC
identity x difficulty - helplessness + N(0, DAILY_SD); rapid guess when tau < -1.8 or with probability
sigmoid(RG0 + RG_K (.4 - judged)) on self-directed practice.

**Class incentive** (a per-class intercept drawn once, N(0, .3)): ANALOGUE. Blazar & Kraft (2017), Educ. Eval. Policy
Anal. 39(1), 146-170, doi 10.3102/0162373716670260 (ERIC EJ1128763). Upper-elementary maths classrooms in East-coast US
districts. Teacher-level random effects, SD of the teacher-level variance (Table 4, p. 156):

| Outcome | Teachers | Students | SD |
|---|---|---|---|
| High-stakes maths test | 310 | 10,575 | .18 |
| Low-stakes maths test | 310 | 10,575 | .17 |
| Self-Efficacy in Math | 108 | 1,433 | .14 |
| Happiness in Class | 51 | 548 | .31 |
| Behavior in Class | 111 | 1,529 | .15 |

How it differs: the source's intercept is on self-reported attitudes and teacher-rated behaviour, not effort, and it
belongs to a teacher, not to an incentive. The model's .3 is in tau units; comparing it with these SDs needs tau's own
spread from a run (C3).

**Goal weights on effort** (GOAL_SCALE x GOAL_SCALE_GB x (.2 MAP + .1 PAP - .15 WA - .05 PAV)): SOURCED for the sign
of three of the four goals; the weights are judgement.

- Putwain, Symes, Nicholson & Becker (2018), Learn. Individ. Differ. 68, 12-19, doi 10.1016/j.lindif.2018.09.006
  (accepted manuscript, Liverpool John Moores University repository). 1,057 pupils aged 9-11, 25 English primary
  schools. Mastery-approach at T3 predicts behavioural engagement at T4, beta .38 (p < .001), over prior engagement;
  performance-approach does not, beta .03 (p .79) (Results, manuscript p. 14). Latent correlations with engagement: .57
  mastery-approach, .43 performance-approach (Table 3).
- Mendoza & King (2022), Eur. J. Psychol. Educ. 37(2), 325-340, doi 10.1007/s10212-020-00521-1 (PubMed Central
  PMC7786341). 1,524 students in 50 classes, two secondary schools in Metro Manila. Work avoidance predicts behavioural
  disengagement, beta .398 (p < .001) (Results, the replicated model).
- Senko, Hulleman & Harackiewicz (2011), Educ. Psychol. 46(1), 26-47, doi 10.1080/00461520.2011.538646 (review):
  performance-avoidance goals go with disorganised study, self-handicapping, help avoidance and low achievement;
  performance-approach goals with effort and persistence; mastery goals with persistence when facing difficulty.

Disagreement reported, not resolved: the model gives performance-approach a positive weight (+.1). In Putwain et al.
its unique effect on engagement is about zero, though it correlates .43 with it; Senko et al. report a positive
association. Performance-avoidance's sign (-.05) rests on the review's description, not a measured coefficient.

**Daily noise** (N(0, DAILY_SD), drawn fresh on every call of effort(), so once per attempt; DAILY_SD .45): ANALOGUE.
Martin, Mansour & Malmberg (2020), Educ. Psychol. 40(9), 1113-1135, doi 10.1080/01443410.2018.1545997. Experience
sampling of high-school students by mobile phone. Variance by level (Table 2): persistence, lesson (within day) .34
(32%), day .01 (1%), week .01 (1%), student .69 (66%); disengagement, lesson .40 (37%). Across the measures the lesson
level holds 17-41% (mean 29%; Results). It sources a large occasion-level share with almost nothing at the day level,
which agrees with a term drawn per occasion and no extra day term. How it differs: the source's occasion is a lesson
and its measure self-report; the model's occasion is an attempt. The share the model's DAILY_SD gives of tau's variance
needs a run (C3).

**Rapid-guess rule**: ANALOGUE, two sources.

- The response under a rapid guess (accuracy at chance) and the two-state switch: Wise & DeMars (2006), J. Educ. Meas.
  43(1), 19-38, doi 10.1111/j.1745-3984.2006.00002.x, read in its conference version (Wise, DeMars & Kong, AERA 2005;
  ERIC ED490201). Solution behaviour is a dichotomy set by a response-time threshold (Eq. 1, p. 6); under rapid
  guessing the probability of a correct answer is 1/d, d the number of options, whatever the ability (Eqs. 3-4,
  pp. 7-8), citing Wise (2004): 25.5% of rapid guesses correct against 25.1% expected by chance (p. 7).
- What triggers it: Lindner, Lüdtke & Nagy (2019), Front. Psychol. 10, 1533, doi 10.3389/fpsyg.2019.01533. A logit
  model of rapid guessing (Eq. 1, p. 5), framed by expectancy-value models: low expectancy when items are too hard
  (p. 2); lower working memory and cognitive ability go with more and earlier rapid guessing (Table 3, Figure 3, p. 9).

How it differs: the sources switch on response time; the model switches on latent effort (tau < -1.8) or with a
logistic in the judged chance of success. The sources give the logit form and the expectancy route, not the threshold
-1.8, RG0 or RG_K (judgement and fitted).

**Rating.** Every term of the equation now names a source: C0. Five earlier terms (value motive, conscientiousness,
identity x difficulty, helplessness, test stamina) name a source whose read level the record still gives as
unspecified; they were counted as named in the first pass and are not re-read here.

## response-and-within-task-learning: C0

The gain (attempt step, world.py): gain = G_PRACTICE rate sigmoid(1.5 + tau) exp(-GAMMA_L over) x not-a-guess x
retrieved, with retrieved = (1 + RE_C (1 - p)) / (1 + RE_C / 2) after a successful short recall and FAIL_LEARN after a
failed one; the level then moves by gain x max(0, 1 - theta / L).

**Form, a constant rate relative to what is left** (gain x (1 - theta / L)): ANALOGUE. Heathcote, Brown & Mewhort
(2000), Psychon. Bull. Rev. 7(2), 185-207, doi 10.3758/BF03212979 (authors' final manuscript): "an exponential function
implies a constant learning rate relative to the amount left to be learned" (manuscript p. 4); the relative learning
rate and its constancy under the exponential (Eqs. 2 and 4, pp. 6-7). How it differs: the source fits response-time
practice curves; the model's level is latent.

**Size per opportunity** (G_PRACTICE x rate): SOURCED. Koedinger, Carvalho, Liu & McLaughlin (2023), PNAS 120(13),
doi 10.1073/pnas.2221311120: median gain .09 log odds per opportunity, little variation in rate across students (Results; the range
for G_PRACTICE in constants.yaml rests on it). The rate as an aptitude: Carroll (1963), Teachers College Record 64(8),
723-733, "Time allowed for learning": "differences in learning rates (for that is what differences in aptitude are)".
G_PRACTICE is on the level scale, not log odds; the comparison through A = 1.6 log(theta / .6) is a C3 item.

**Effort factor and the guess gate** (sigmoid(1.5 + tau); no gain on a rapid guess): ANALOGUE. Carroll (1963),
"Perseverance": only time actively engaged in learning counts, and the degree of learning falls in proportion (two
hours needed, one allowed, half of it persevered: 25%); "The complete model": degree of learning = f(time spent / time
needed). A rapid guess is not engaged with the item (Wise & DeMars, above). How it differs: Carroll's factor is a ratio
of engaged time; the model's is a logistic in effort per attempt, with its centre 1.5 a judgement.

**Failure weight** (FAIL_LEARN .5 after a failed recall): form SOURCED. Performance Factors Analysis, Pavlik, Cen &
Koedinger (2009), Artificial Intelligence in Education (IOS Press), 531-538, doi 10.3233/978-1-60750-028-5-531: separate
weights for successes and failures (Eq. 3, p. 532), with the note that correct responses "may simply lead to more
learning than incorrect responses". Value disagreement reported: the range in constants.yaml is .5-1.3, centre .9
(Kornell, Hays & Bjork 2009, Exp. 5, test .47 against read-only .35); the model's .5 is at its lower edge.

**Retrieval-effort bonus** (RE_C 1.0): direction SOURCED. Pyc & Rawson (2009), J. Mem. Lang. 60(4), 437-447, doi
10.1016/j.jml.2009.01.004: the retrieval effort hypothesis, difficult but successful retrievals are better for memory
(abstract, p. 437); Experiment 2, final test .87 after long lags against .62 after short (p. 443). How it differs:
difficulty there is set by the lag; here by the predicted p. The linear form and RE_C are judgement.

**Overload** (exp(-GAMMA_L over)) belongs to the cognitive-load record, which sources it.

**Rating.** Every term now names a source: C0.

## carry-over (off): C0

**Rate route** (rate x exp(RATE_B eff)): ANALOGUE. Carroll (1963), "Quality of instruction" and "The complete
model": the time a learner needs is a function of aptitude and, when instruction is less than optimal, of its quality;
both act on the time needed, that is on the rate, where the model puts b and eff in the same exponent. Disagreement
reported: Carroll's model has an interaction (poor instruction costs most for learners low in ability to understand
instruction); the model's effect is the same for every learner. RATE_B shared with b is judgement.

**Capacity route** (capacity + 0.8 eff): ANALOGUE. Ritchie & Tucker-Drob (2018), Psychol. Sci. 29(8), 1358-1369, doi
10.1177/0956797618774253 (preprint, PsyArXiv, doi 10.31234/osf.io/kymhp). One more year of education raises
intelligence test scores by 1.197 IQ points (designs controlling prior intelligence), 2.056 (policy changes) and 5.229
(school-age cutoffs), 3.394 (SE .503) across all designs (preprint p. 9); the effects last across the lifespan
(abstract). How it differs: the source varies the quantity of schooling, not the quality of conditions, and measures
general cognitive ability, not working capacity. The 0.8, shared with b, is judgement.

**Rating.** With the persistence profile and the event sourced in the first pass, every term names a source: C0. The
mechanism stays off.

## Optional primary sources not obtained

No open copy was found for these; none is needed for the ratings above.

- Elliot, McGregor & Gable (1999), J. Educ. Psychol. 91(3), 549-563, doi 10.1037/0022-0663.91.3.549 (goals and study
  strategies; a primary for the goal weights).
- Bush & Mosteller (1951), Psychol. Rev. 58(5), 313-323, doi 10.1037/h0054388 (the linear-operator learning model; a
  primary for the relative-rate form).
- Goldhammer, Martens & Lüdtke (2017), Large-scale Assessments in Education 5, 18, doi 10.1186/s40536-017-0051-9
  (response-time effort in PIAAC; the open copy could not be fetched from this environment).
