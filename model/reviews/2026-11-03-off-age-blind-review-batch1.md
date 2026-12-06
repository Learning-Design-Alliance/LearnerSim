# OFF-age blind target review, batch 1 (2026-11-03, Denver)

Rows: every statistic below is coded `match: OFF` in `target-ages.json`, so each band comes from learners who
are entirely outside the simulator's ages (8.5 to 10.5; the harnesses read year 2, ages about 9.5 to 10.5,
unless stated). For each row the question is: at ages 8 to 11, on this instrument, what band does the evidence
support?

**Blindness.** Not opened: `out/` (except `out/audit/target-ages.md` and `target-ages-verified.md`), STATUS,
QUEUE, PREREGISTRATION, any RESULT file, anything under any of the programme's private research folders or
`a separate study`. Read: `patterns.py` (bands, and the code for each statistic),
`targets.py`, `target-ages.json`, `out/audit/target-ages-verified.md`, the `a literature note`
strands K14, K17, J2, K36 and K42, and the earlier blind reviews (for style). Every DOI was resolved at
api.crossref.org, with title and first author matched. Read levels: FULL (full text), ABS (abstract),
SECONDARY (a summary of the abstract), REPO (a strand's quote of the source). A number marked "derived" is
computed here from source numbers. Nothing about the simulator was sent outside.

## Verdict table (strongest support first)

| # | Row(s) | Band now | Verdict | Age-appropriate basis |
|---|---|---|---|---|
| 1 | `LC_rho` | −[sealed] to [sealed] | **RE-STATE to [sealed] to [sealed]** | İlhan et al. 2020, TIMSS 2015 Grade 4 (FULL); TIMSS 2007 report (FULL) |
| 2 | `N2_overall`, `N2_bottom` | −[sealed] to −[sealed]; ≥ −[sealed] | **REPORT-ONLY** | Juvonen & Murdock 1995, Grades 4, 6 and 8 (SECONDARY): the norm the band relies on is reversed at Grade 4 |
| 3 | `M4_density` | [sealed] to [sealed] | **STANDS** | Shin 2023, Grades 5–6 academic help network, density .07 / .06 (FULL) |
| 4 | `KPb_before`, `KPbT_*`, `KPc_l1`, `KPc_ratio` | Bao & Redish model densities | **REPORT-ONLY** | no FCI model analysis below university; diSessa et al. 2004 (REPO, FULL in audit) |
| 5 | `H1_bottom/top` and `_1101b` | .05–.20; .18–.40 | **RE-STATE to the sign only (top > bottom); levels report-only** | Puustinen 1998, Grades 2 and 4 (ABS); Marchand & Skinner 2007, Grades 3–6 (REPO, ABS) |
| 6 | `RE4_r` | .55 to .80 (latent) | **STANDS** (lower half expected) | Niemivirta et al. 2024, Grades 1–3 (FULL); Trzesniewski et al. 2003 (ABS); Wigfield et al. 1997 (ABS) |
| 7 | `V8F_TE1_r_effort_score` | .05 to .30 | **STANDS** (age transfer, disclosed) | no self-report source below age 14 (K42); age trend from Kuhfeld & Soland 2019 (REPO, FULL) |
| 8 | `V8F_TE3_effort_given_sc` | .015 to .21 | **REPORT-ONLY** | no source below 14; at age 10 self-concept and value are more collinear (K42 citing K39 EY1), which shrinks a given-self-concept slope by an amount no source sizes |
| 9 | `RE4_coef` | .35 to .65 | **REPORT-ONLY** | one derived figure at ages 11–12 (K14); the floor is a judgement (K14 l. 330) |
| 10 | `M4_isolates` | .02 to .10 | **REPORT-ONLY** | no age source reports isolates; the harness counts any help event, not nominations |
| 11 | `G3_pap` | −[sealed] to [sealed] | **STANDS** (weak) | null band; no age source either way |
| 12 | `G3_value` | −.35 to −.12 | **REPORT-ONLY** | no gaming study below 12 found; restricted range of liking at ages 7–9 points to a weaker r |
| 13 | `Z1_answer_test`, `Z1_hint_test` | −[sealed] to −[sealed]; −[sealed] to [sealed] | **REPORT-ONLY** | no generative-AI or answer-tool trial at ages 8–11 found; forces of opposite sign (K36) |

## Row by row

### [sealed] LC_rho: RE-STATE from (−[sealed], [sealed]) to ([sealed], [sealed])

**Harness.** `lc_levels`: each item's first-attempt logit difficulty, −log((c + .5)/(n − c + .5)), over items with
n ≥ 30 attempts. The statistic is the Spearman correlation with `item_level`, so a positive value means
higher-level items are harder. Under HARNESS_1104 the verdict reads `LC_rho_cr_mid`: constructed-response
levels 1–2 only (level 0 is the MC format), with midranks. All years, all domains.

**Current source.** Kibble & Johnson 2011, 10.1152/advan.00062.2011 (ABS): 300 MCQ items from an upper-level
undergraduate physiology course, with Bloom levels assigned by faculty. Level vs score ρ = −0.09, P = 0.14.

**Age-appropriate source.** İlhan, Boztunç Öztürk & Şahin 2020, *Participatory Educational Research* 7(2),
47–59, 10.17275/per.20.19.7.2 (FULL). TIMSS 2015 mathematics, Turkey, Grade 4: 6,456 students and 178 items
(93 MC, 85 open-ended), with the TIMSS cognitive domains (knowing, applying, reasoning; "parallel to the
cognitive levels in Bloom's taxonomy"). Table 3, Grade 4: r(cognitive level, difficulty index) = −.35,
p < .001. The index is proportion correct, so this is +.35 in the harness's direction. r(type, level) = −.08,
and Table 4 step 2, which controls for item type, gives Beta −.33. Mean p by level: .53, .42 and .36,
F(2, 175) = 12.79. The paper finds "the effect of cognitive level on the difficulty index was higher in the
fourth-grade items compared to the eighth grade items" (Grade 8 Beta −.19 given type). For direction across
countries, TIMSS 2007 International Mathematics Report, ch. 3 (Mullis, Martin & Foy 2008, no DOI; FULL):
"At both grades, the items in the reasoning cognitive domain were more difficult for students, on average,
than those in the applying domain, which were in turn more difficult than the items in the knowing domain."

**Band.** Fisher 95% interval on r = .35, n = 178 items: .21 to .47 (derived; given type, .33 gives .19 to
.46). The sign is the point. At Grade 4 a designed test's higher-level items are harder, and more so than
at Grade 8. Kibble's null came from one university course whose levels were assigned by its own item
writers, and the grade trend runs away from it. The fit is not exact: İlhan's is a Pearson r on p over
three levels in one country, while the harness's is a Spearman ρ on logits, and under 1104 it uses two
CR levels. The Beta given type (−.33) is the nearest analogue of a within-format statistic. This is a
prospective restatement, and past verdicts stand.

### 2. N2: REPORT-ONLY

**Harness.** `n2_board`: two branches over 20 school days, leaderboard off and on. The statistic is the
relative change in optimal-correct work, (on/off − 1), in classes above the median `hide` norm, overall and in
the bottom pre-test quartile.

**Source.** Bursztyn & Jensen 2015, 10.1093/qje/qjv021 (ABS; WP FULL in audit): a leaderboard in US
high-school online courses brought "a 24 percent performance decline", 40% for top performers, while "poor
performing students improved slightly". The mechanism is social penalty for visible effort.

**Age.** Juvonen & Murdock 1995, *Child Development* 66(6), 1694–1705, 10.2307/1131904 (SECONDARY, a summary
of the abstract): "fourth- and sixth-grade students desired to portray themselves as effortful to teachers
and peers", whereas eighth graders were reluctant with popular peers. Fourth graders "perceived high effort to
increase ... popularity among peers". At 9–10 the norm the band needs, that peers penalise visible effort,
is reversed in the only age-graded source found. A leaderboard at Grade 4 then has no sourced sign, and a
gain is as plausible as the −.10 to −.40 drop. No leaderboard experiment at ages 8–11 was found. Keep the
values as report-only. A band would need a primary-school leaderboard or public-effort experiment.

### [sealed] M4_density: STANDS

**Harness.** `m4_help_network`: year-2 help edges (helper, asker), deduplicated. Density per class is
ties / (n(n − 1)), averaged over classes. Any help event counts as a tie.

**Source** (van Rijsewijk 2016, 2018; REPO, K16): Dutch ages 12–14, general help, unlimited nominations,
density 11.8–13%.

**Age.** Shin 2023, *Scientific Reports* 13, 15974, 10.1038/s41598-023-43346-w (FULL, Table 2): South Korean
Grades 5–6, mean age 11.46, 20 classrooms, average class size 27. The prompt was "who do you most often ask for help
with your academic difficulties?", with unlimited nominations. Help-network density was .07 and .06 at the two
waves. Both age points sit inside .03–.29, and the younger one sits in its lower part. The band stands. One
caution is the instrument, not the age: the harness counts events, so its density is bounded above by the
nominations' density only if every helper used would be named.

### 4. KP-b, KP-c: REPORT-ONLY

**Harness.** `kp_before` (day 220) and `kp_end` / `kp_term_end`: the Bao–Redish model density on five trap
items per misconception component. The rows are the diagonal (intuitive or expert share), the first eigenvalue
`KPc_l1` and the eigenvalue ratio `KPc_ratio`.

**Source.** Bao & Redish 2006, 10.1103/PhysRevSTPER.2.010103 (FULL in audit): FCI data from 778 introductory
university mechanics students. No model analysis of children was found, and the FCI is not given at ages 8–11.
The age difference is contested in direction. diSessa, Gillespie & Esterly 2004,
10.1207/s15516709cog2806_1 (audit FULL; ages 5–16), argue that children's force ideas are fragmented, which
would mean a lower dominant eigenvalue and a lower ratio. Framework-theory accounts expect coherence.
Pre-instruction intuitive shares (`KPb_before`) could also be higher at 10, before any teaching. With no
instrument and no sign, there is no defensible band.

### 5. H1: RE-STATE to the sign (top > bottom); levels report-only

**Harness.** v5b `H1_*`: help requests per error in the pre-test thirds. `_1101b`: per learner, the chance an
engaged error is followed by a helped next attempt on the same unit and day, median split. Year 2, maths.

**Source.** Wood & Wood 1999, 10.1016/S0360-1315(99)00030-5 (REPO FULL, J2 1.5): 42 pupils aged 14–15, help
after an error .27 (high prior knowledge) against .11 (low).

**Age.** Puustinen 1998, *Eur J Psychol Educ* 13, 271–282, 10.1007/BF03173093 (SECONDARY): 80 2nd- and
87 4th-graders, help from an experimenter. Self-regulated help seeking "depended on both age and academic
achievement, and only high-achieving 4th-graders showed advanced self-regulation". The gradient's direction
holds at age 9–10. Levels: Marchand & Skinner 2007, 10.1037/0022-0663.99.1.65 (REPO ABS), Grades 3–6:
"help-seeking generally declines across early adolescence". At 9–10 both rates are probably higher than
Wood & Wood's 14–15-year-olds, by an amount no source gives, and the levels come from one 42-pupil tutor
log. Keep top > bottom as the counted test and report the levels.

### 6. RE4_r: STANDS (expect the lower half)

**Harness.** `explore_selfconcept`: latent self-concept (no readout error) at the end of year 1 and of year 2.
`RE4_r` = r(SC₁, SC₂), averaged over domains. It is scored from `reciprocal_latent`.

**Source.** Marsh et al. 2024 (REPO, K14 2.7): latent lag-1 r .66–.78, ages 11–12 to 15–16.

**Age.** Niemivirta, Tapola, Tuominen & Viljaranta 2024, *BJEP* 94, 441–459, 10.1111/bjep.12655 (FULL,
Table 2): 285 Finnish children, one item ("How good you think you are in mathematics?"), each spring of Grades
1–3. One-year observed r .38 (Grade 1 to 2) and .51 (Grade 2 to 3). A single item's error lowers these, so the
latent stability at 8–9 is above .51. Direction: Trzesniewski, Donnellan & Robins 2003, 10.1037/0022-3514.84.1.205
(ABS): self-esteem "stability was low during childhood, increased throughout adolescence", and the trend is
"not ... explained by age differences in the reliability". Wigfield et al. 1997, 10.1037/0022-0663.89.3.451
(ABS): "moderate to strong stability ..., especially older children's competence beliefs". At 9.5–10.5 the
latent value should lie between about .51 and Marsh's .66. That sits in the lower half of .55–.80, and
nothing contradicts the band. RE4_coef (row 9) has no young figure, and its .35 floor is K14's judgement.

### 7–8. TE1 STANDS; TE3 REPORT-ONLY

**Harness.** `v8f_stats`: a test-effort readout (α .80 on the model's motive) at the year-end sitting. TE1 is
r(readout, post). TE3 is the coefficient of z(readout) in z(post) ~ z(readout) + z(SC readout, α .85).

**Sources** (K42 FULL): Eklöf 2008 (Sweden Grade 8), Butler & Adams 2007 (PISA age 15), O'Neil 2004 (US Grade 12);
Penk 2014 (German Grade 9). K42's search found "Ages 8–12: no self-report r", and this review's search found
none either. Age direction: Kuhfeld & Soland 2019, 10.1080/19345747.2019.1636437 (REPO FULL, K42 3.1): the
share of disengaged test-takers is .05–.07 at Grades 4–5 against .10–.20 at Grades 6–8. Effort varies less
at 10, and children's self-reports are less reliable (Marsh, Craven & Debus 1998,
10.1111/j.1467-8624.1998.tb06159.x, ABS). Both lower r. TE1's wide .05–.30 already covers that, so it stands
as a disclosed age transfer. TE3 is conditional on self-concept, and at ages 8–11 self-concept and value are
latently r .59–.85 (K39 EY1, cited by K42), with test effort tracking importance (K42). The given-self-concept
slope therefore shrinks by an unsized amount, possibly below .015. Report it only.

### 10–13. Report-only and weak rows, briefly

- **M4_isolates** (share of a class in no help event): no age source (Shin 2023 does not report isolates). The
  only age signal is help seeking falling across Grades 3–6 (Marchand & Skinner), which implies fewer
  isolates at 10, size unknown.
- **G3** (`G3_pap`, `G3_value`: r(gaming rate, goal or latent value), year 2). Baker et al. 2008 (audit FULL,
  ages 12–14) is the only source; no gaming study below 12 was found. The null `G3_pap` band stands for want
  of contrary evidence. For `G3_value`, liking of maths at 7–9 sits near the top of the scale (Niemivirta:
  M 3.49 of 4 in Grade 1, 3.08 in Grade 3). A restricted range points to a weaker r, so the .12 floor is not
  supported. Report only, with a sign check if one is wanted.
- **Z1** (answer and hint arms, test difference): Bastani et al. 2025 (K36 FULL) is Grades 9–11. No trial at
  ages 8–11 was found. K36 gives forces of opposite sign: copying is common and falls with prior knowledge,
  while a studied answer works as a worked example and helps novices most. The age shift therefore has no
  sourced sign. Report only.

## Where age moves the band most

[sealed] **LC_rho**: from a null to a clearly positive band ([sealed] to [sealed]) at Grade [sealed]
2. **N2**: the band's negative sign rests on an adolescent norm that the Grade 4 evidence reverses.
3. **H1**: the levels probably rise at 9–10 (help seeking declines from Grade 3 to 6). Only the gradient
   carries over.
