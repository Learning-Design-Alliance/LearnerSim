# Judgement-parameter review: priors before any literature search (12 Nov 2026)

Written and committed before any literature search for the judgement-parameter review (phase 2), and before the
sensitivity screen (`judgement_screen.py`) had returned a perturbation. For each constant the screen covers (the 149
JUDGEMENT constants world.py reads at its defaults), the value or range I expect a published source to give for the
quantity the constant stands for, from memory only. "None expected" means I expect no source to measure the quantity
directly (a model-internal weight, scale or rule), so the review can at most find a source for its direction or form.
A prior is a forecast, not evidence; it is kept so that the review can be checked for having found what it expected.

Constants set to meet targets (fitted or hand-tuned) carry the target-side prior instead: whether a direct published
estimate of the same quantity exists.

## item-memory, memory-forgetting, spacing

| constant | value | prior (expected published value or range) |
|---|---|---|
| MEM_DUR | 0.3 logit | item-specific (repetition) advantage on a re-seen practice item in tutor logs, 0.1-0.5 logit |
| S0 | 1.0 day | FSRS initial stability after a first correct recall: about 0.4-6 days by first grade (FSRS-4.5 defaults) |
| G_STAB | 3.0 | FSRS stability-increase factor e^w8: about 3-5 |
| FAIL_FRAC | 0.5 | post-lapse stability as a share of pre-lapse stability: 0.1-0.4 (FSRS); ours may sit above it |
| FLOOR_FRAC | 0.5 | share of peak knowledge retained long-term (Bahrick's permastore): 0.3-0.6 |
| FAM_HALF_X | 3.0 | recognition forgets more slowly than recall: half-life ratio 2-5 |
| HALF_MAX | 2000 days | none expected (a numerical cap) |
| SP_G2 | 2.0 | half-life multiplier after a successful spaced retrieval: about x2 per success (Pimsleur; half-life regression) |
| SP_FAIL | 0.85 | half-life multiplier after a failed retrieval: 0.2-0.6; ours (0.85) probably milder than published |
| SUMMER_DAYS | 84 days | school summer break: 6 weeks (England) to 10-12 weeks (US); 42-84 days |

## response, within-task learning, observation

| constant | value | prior |
|---|---|---|
| G_PRACTICE | 0.04 | per-opportunity learning rate (AFM slope): 0.05-0.2 logit per opportunity; different construct (share-of-limit gain) |
| RATE_B | 0.3 | none expected (capacity on learning rate); direction from expertise studies |
| RATE_V | 0.3 | none expected (motivation on learning rate) |
| FAIL_LEARN | 0.5 | learning from an error with feedback relative to a success: 0.3-1.0 |
| RE_C | 1.0 | none expected (form only: harder successful retrievals teach more, Pyc & Rawson 2009) |
| ZETA | 0.4 | weight of the daily state: within-person day-to-day SD of performance 0.1-0.3 logit; different construct |
| IDIO_SD | 0.35 | person-by-item residual SD in IRT/AFM fits: 0.3-0.6 logit |
| RT_BASE, RT_PER_ELEM, RT_SPEED, RT_SD | 4 s, 3 s, 40, 0.3 | children's multi-step maths items: 5-20 s; log-RT SD 0.3-0.5 |
| RT_CHUNK | 3 s | retrieval route for arithmetic facts at ages 8-11: 1-3 s |
| RT_HINT | 15 s | time on a hint in a tutor: 10-30 s |
| SLIP | 0.05 | BKT slip: 0.05-0.15 |
| KN_K | 12 | none expected |
| CARELESS | 0.03 | slip on mastered skills: 0.05-0.15 (BKT); different construct |
| CARELESS_PAP | 0.3 | none expected |

## effort-state, chunking, cognitive load, lesson attachment, transfer, discrimination, familiarity

| constant | value | prior |
|---|---|---|
| STATE_SD, DAILY_SD | 0.45, 0.45 | within-person performance variability, about .3-.6 of the between-person SD (daily-diary and COGITO-type studies) |
| STATE_HALF_LIFE | 10 school days | lag-1 autocorrelation of daily states .2-.5, a half-life of 1-5 days; ours probably longer |
| ENGAGE_SD, ENGAGE_HALF_LIFE | 0.3, 8 weeks | none expected; engagement episodes of weeks to months |
| RG0, RG_K | -3.0, 4.0 | rapid-guessing rate on low-stakes tests: 1-10% of responses (sigmoid(-3) = 4.7%) |
| CHUNK_LEVEL, CHUNK_COUNT | 0.7, 25 | strategy shift to retrieval after 20-60 practice opportunities |
| DISC_H0, DISC_K, IMPASSE, TAKEOVER, PK0, PROF0, PROF_RATE | | none expected per attempt; strategy discovery over 10-30 trials (Siegler's microgenetic studies) |
| AUTOMATED | 0.75 | none expected |
| E_INNER, GAMMA_L, GAMMA_R | 3, 0.6, 0.5 | none expected (cognitive-load scales) |
| HINT_REMOVES | 2 | none expected (structural) |
| N_TASK_CLASSES, G_TASK | 12, 0 | none expected (structural) |
| G_LESSON | 0.35 | none expected |
| ENC_FLOOR, ENC_K, ENC_MID, G_UNANCHORED, ACT_DAYS, BETA_LAMBDA | | none expected; prior-knowledge effect on learning about d .5 (direction) |
| SPAN_G, SPAN_CASE, NOTICE_K, NOTICE_0 | | none expected; spontaneous far transfer rare (10-30% noticing without a hint, Gick & Holyoak) |
| DISC_G, DISC_ERR | 0.08, 2.0 | none expected; interleaving benefit d about .4-.6 for confusable categories |
| FAM_G, FAM_LESSON, FAM_REC | 0.15, 0.3, 0.6 | recognition exceeds recall by .2-.4 in proportion correct |

## misconceptions

| constant | value | prior |
|---|---|---|
| MIS_PER_DOMAIN | 3 | none expected (structural) |
| MIS_K, MIS_GROW, MIS_CORRECT | 4, 0.15, 0.15 | none expected |
| MIS_FLOOR | 0.3 | share of a misconception surviving instruction: 0.3-0.6 |
| REFUTE | 0.2 | refutation-text effect, d about .4-.6 |
| MIS_PASS | 0.1 | none expected |
| SPILL, SC_MAX, SC_REF, SC_ERR | | none expected |

## goals, help-seeking, gaming, peers, parents

| constant | value | prior |
|---|---|---|
| GOAL_SCALE | 0.3 | hand-tuned (G2_share, self-concept recovery); direct estimate: goal-behaviour correlations .1-.3 |
| GOAL_FAIL, GOAL_DECAY, GOAL_CLIMATE, WA_SPREAD | | goal stability r about .5-.6 over a school year; climate-goal r about .3 |
| GAME_BASE | -5.5 | fitted to G2_share; direct estimate: gaming 3-10% of actions in middle-school tutors (Baker 2004) |
| GAME_VALUE, GAME_FRUST, GAME_PRIOR | | none expected |
| GAME_BURST | 4.5 attempts | gaming episodes of a few actions (clips of 5 actions in the coding protocol) |
| SKIP_BASE, SKIP_WA, SKIP_PAV, SKIP_MAP | | homework not done: 10-30% of assignments |
| HARV_BASE, HARV_WA, HARV_PAP, HARV_MAP | | none expected (answer harvesting is rare) |
| HELP_PROP, HELP_MAP, HELP_PAV | | goal-help-seeking correlations: mastery +.2-.4, avoidance -.2-.3 |
| HINT_GEN, HINT_BOOST | 0.8, 1.0 | none expected (assistance dilemma: hints reduce learning somewhat) |
| ANSWER_AI_P | 0.95 | accuracy of a current AI model on grade-school maths items: .90-.99 |
| PEER_SHARE | 0.4 | share of help sought from peers rather than the teacher: .4-.6 |
| EXPLAIN_GAIN | 0.3 | learning by explaining (tutor learning), d about .3-.4 |
| HELP_SEL | 4.0 | none expected |
| PARENT_HELP | 0.5 | primary-school parents who help with homework: 50-70% |

## attribution-persistence and quitting

| constant | value | prior |
|---|---|---|
| AB0, EF0, EX0, MS_W, STAB_W, TASK_W, CLIM_W | | ability attributions for failure 15-30% of attributions in children |
| SSB | 0.5 | self-serving bias, d about 1 (Mezulis et al. 2004) |
| AB_BETA, AB_PAV, EXT_VAL | | none expected |
| HELP_TAU, EFF_TAU, HELP_DECAY | | none expected (learned-helplessness induction lasts hours to a day) |
| Q0 | -4.0 | quit hazard after an error in a tutor: 1-5% per problem (sigmoid(-4) = 1.8%) |
| Q_RUN, Q_AB, Q_PI, Q_MAP, Q_CLIM | | none expected; consecutive errors raise dropout |

## self-concept, value, belonging and identity

| constant | value | prior |
|---|---|---|
| RHO_SELF, RHO_VALUE | 0.1, 0.05 per week | none expected; self-concept stability r .5-.7 over a year at age 10 |
| KAPPA_SELF, KAPPA_NEAR | 0.15, 0.05 | I/E model cross paths about -.2 (Möller et al. 2009) and near assimilation +.05-.15 |
| SC_LAMBDA, SC_A, SC_C, SC_SIGMA, SC_SCALE, SC_RESID_TAU | | SC_A and SC_C hand-set by algebra from target centres; none expected for the rest |
| RHO_APP, BS_TEACH, BS_PEER, BS_REC, BS_STEREO, RHO_ID, ID_REC, IDC, BEL_SKIP, RHO_TS, TS_AE, PROT_BASE, PROT_K | | none expected; belonging-achievement r about .2 |

## coupling

| constant | value | prior |
|---|---|---|
| R_INTRINSIC | 0.002 per day | none expected (mutualism growth rate) |
