# Target ages verified (the 34 "ext" keys of `target_ages.py --off`)

Checked 3 Nov 2026 by an agent with no part in compiling `target-ages.md`. Read-only: no code, target or
`target-ages.json` was changed. For each key the band's source was found from its `target-ages.md` row,
[`PREREGISTRATION.md`](../../PREREGISTRATION.md) (PR) and `a literature note/` (Lit). The sample's age or grade was then
read in the paper itself where it could be reached. Every DOI below was resolved at api.crossref.org on
3 Nov 2026, and title, first author and year matched; Baker et al. 2008 has no DOI. Downloaded copies are
kept in a working copy only, never in the repo.

**Read level.** FULL = the paper's method or sample section was read (publisher, repository, preprint
or PMC copy). ABSTRACT = only the abstract was read. SECONDARY = an index record or a repo file quoting a
secondary account.

**Match codes** as in `target-ages.md`: ON = sample inside ages 8–11; PART = overlaps 8–11 or is pooled;
OFF = entirely outside 8–11. The verdict column says whether the code in `target-ages.json` is right.

| Key(s) | Source, DOI | Confirmed age / grade, N | Where confirmed | Read | Code in json | Verdict |
|---|---|---|---|---|---|---|
| P3_d10 | Sala & Gobet 2017, 10.1177/0963721417712760 (with the chess meta-analysis Sala & Gobet 2016, 10.1016/j.edurev.2016.02.002) | Meta-analyses of "typically developing children and young adolescents". Gives no age range. Chess meta: 24 studies, 2,788 chess + 2,433 control "young people" in schools | PMC5724589 (Europe PMC full text); 2016 abstract via OpenAlex | FULL (2017); ABSTRACT (2016) | PART | right |
| P4_novice, P4_expert | Tetzlaff et al. 2025, 10.1016/j.learninstruc.2025.102142 | 60 studies, N = 5,924. Table 1 by educational status: primary 2 studies (4 effects), secondary 18, vocational 3, higher education 22, other 4, several 11. Primary stratum: novices d −0.29, experts −0.26, against the band's sign for novices | pedocs.de open copy (volltexte/2026/34113), Table 1 and §7.3 | FULL | PART | right ("mostly older learners" is confirmed). Note that the 2-study primary stratum runs the wrong way for novices |
| P5_rich_pt | Shavelson, Baxter & Gao 1993, 10.1111/j.1745-[sealed].tb00424.x | Science: 186 fifth- and sixth-graders. Math: 105 sixth-graders. CAP: 120 students from the California 1989–90 statewide science assessment; the report cites the CA Dept of Ed "Sixth-grade science" rubric, so grade 6 (inferred). Ages about 10–12 | CRESST CSE Tech. Report 361 (cresst.org/wp-content/uploads/TECH361.pdf), "Participants" sections | FULL | ON | **wrong, should be PART**. The 48–82% band spans all three data sets; two of them are grade 6 only (ages 11–12) |
| P10_spurt, P10_var_ratio | van der Maas & Molenaar 1992, 10.1037/0033-295X.99.3.395 | A theoretical paper with no sample of its own. The transition it models is preoperational → concrete operational. Its worked data example is Bentler (1970): 560 children aged 4–8. The catalogue's "about ages 6–10" is not in the paper | UvA repository scan (pure.uva.nl …116_maasmolenaarpsychrev92.pdf), pp. 395–404 | FULL (pp. 395–404 of 395–417) | PART | right (overlap only at age 8). Fix the age text to "theory; example data ages 4–8" |
| G3_pap, G3_value | Baker, Walonoski, Heffernan, Roll, Corbett & Koedinger 2008, JILR 19(2) 185–224, no DOI | Cognitive Tutor studies 1 and 2, Pittsburgh suburbs: "ages ranged from approximately 12 to 14", N 102 and 108. ASSISTments: 323 students at two urban schools in Worcester MA, grade not stated | Author PDF, ryanbaker.c3l.ai/ryanbaker/JILR1902Baker2.pdf, "Participants" sections | FULL | OFF | right |
| S1_harvesters | Alexandron et al. 2017, 10.1016/j.compedu.2017.01.015; Northcutt, Ho & Chuang 2016, 10.1016/j.compedu.2016.04.008 | Alexandron: 13,500 registrants, 502 certified; ages "roughly from 15 to 75", 45% under 26. Northcutt: 1.9 M participants in 115 MOOCs; median age 25 (CAMEO users) and 32 (other certified learners) | Alexandron postprint (dspace.networks.imdea.org …/339), §3.1.1; Northcutt arXiv 1508.05699, Table 2 | FULL (both) | OFF | right |
| N1_low, N1_high | Centola, Becker, Brackbill & Baronchelli 2018, 10.1126/science.aas8827 | 194 subjects "recruited from the World Wide Web", in 10 online groups. **No age or eligibility is reported** in the manuscript or in the supplement's "Subject Recruitment" | City repository manuscript (openaccess.city.ac.uk/id/eprint/20031); supplementary PDF (ndg.asc.upenn.edu) | FULL | OFF | **unconfirmed**: the source does not report age. An adult web panel is the likely reading |
| N2_overall, N2_bottom | Bursztyn & Jensen 2015, 10.1093/qje/qjv021 | The band comes from the leaderboard natural experiment: "computer-based high school courses" required of low-performing students. The companion SAT field experiment was 11th grade, 560 students, four Los Angeles high schools | QJE abstract; NBER WP w20714 text (§I, §II) | ABSTRACT + FULL (WP) | OFF | right |
| LA_r | Rodriguez 2003, 10.1111/j.1745-[sealed].tb01102.x | 29 studies, 56 correlations. **The abstract gives no ages**, and the full text was not reached | Crossref / OpenAlex abstract | ABSTRACT | PART | **unconfirmed**: PART fits a pooled synthesis, but the age mix is not known |
| LB_ratio_k | Conway, Cohen & Stanhope 1991, 10.1037/0096-3445.120.4.395 | N = 373 former students of a university cognitive-psychology course taught 1978–89, retention intervals 3–125 months | Abstract (OpenAlex); repo quote of the full scan, Lit `H2-forgetting-literature.md:125–127` | ABSTRACT + repo FULL | OFF | right |
| LC_rho | Kibble & Johnson 2011, 10.1152/advan.00062.2011 | 300 items from "an upper-level undergraduate human physiology course" (8 faculty). The catalogue's "medical students" is wrong | Crossref / OpenAlex abstract | ABSTRACT | OFF | right. Fix the age text to "upper-level undergraduates" |
| TF_ratio | Gentner, Loewenstein & Thompson 2003, 10.1037/0022-0663.95.2.393 | Exp. 2 (the 48% vs 19% contrast): "128 undergraduate students" (Northwestern; course requirement). Exp. 1: 48 undergraduates. MBA students appear only in prior work cited in the introduction | Gentner lab PDF (groups.psych.northwestern.edu/gentner/papers/GentnerLoewensteinThompson03.pdf), Method sections | FULL | OFF | right. Fix the age text to "undergraduates", not "management students" |
| TG_routine, TG_ratio | Schwartz, Chase, Oppezzo & Chin 2011, 10.1037/a0025140 | "adolescents", Exp. 1 N = 128, Exp. 2 N = 120; ERIC indexes the education level as "Grade 8; Middle Schools" | ERIC EJ952343 record (api.ies.ed.gov/eric); abstract. The full text (Northeastern mirror) failed TLS / 503 | SECONDARY | OFF | right |
| AT1_d | Mezulis, Abramson, Hyde & Hankin 2004, 10.1037/0033-2909.130.5.711 | 266 studies, 503 effects; "significant age differences, with children and older adults displaying the largest biases" | Crossref / OpenAlex abstract | ABSTRACT | PART | right |
| AT3_quit, AT3_beta | Burnette et al. 2013, 10.1037/a0029531 | k = 113, N = 28,217; "age range = 5–42"; ERIC: adult, elementary-secondary and postsecondary | Abstract; ERIC EJ1007093 | ABSTRACT | PART | right |
| RF1_d | Schroeder & Kucera 2022, 10.1007/s10648-021-09656-z | Learner-age moderator (effects): primary K–5, 2 (g .57); middle 6–8, 4 (.71); secondary 9–12, 4 (.49); post-secondary, 30 (.33); mixed adult 2; mixed ages 2. Q_between not significant | PMC8784251 (Europe PMC full text), moderator table | FULL | PART | right (mostly post-secondary) |
| NWa_r | Kim 2005, 10.4219/jsge-2005-473; Gerwig et al. 2021, 10.3390/jintelligence9020023 | Kim: 21 studies, 45,880 participants; age is the strongest moderator; no ages in the abstract. Gerwig: 112 studies, N 34,610, ages 4.0–72.9 (M 20.4, SD 12.2); 40.5% school students; r rises with sample age | Gerwig PMC8167550 Results; Kim abstract | FULL (Gerwig); ABSTRACT (Kim) | PART | right. Both say r is lower at younger ages, so at 8–11 the low end applies |
| NWc_gap_sd | Bilalić, McLeod & Gobet 2008a, 10.1016/j.cogpsych.2007.02.001 | Rated chess players (International Masters to Class C). **The age of the players was not reached**: the Brunel accepted version and the AAU copy reset or returned 503 | Abstract (PubMed 17418112); Lit `K2-creativity-novelty-wicked.md:136–140` (gives no ages) | ABSTRACT | OFF | **unconfirmed**: the age is not established |
| NWi_wicked | Silvia et al. 2008, 10.1037/1931-3896.2.2.68; Hass, Rivera & Silvia 2018, 10.3389/fpsyg.2018.01343 | Hass: re-rated responses of 80 of the 227 participants of Silvia 2008 Study 2, by 3 MTurk raters (M 47 years). **The participants' age is not stated in Hass**, and the Silvia full text failed (TLS error at libres.uncg.edu) | Hass full text (Frontiers PDF), §2.1; Silvia abstract | FULL (Hass); ABSTRACT (Silvia) | OFF | **unconfirmed**: "undergraduates" is not confirmed from the paper |
| KPa_intuitive | Steinberg & Sabella 1997, 10.1119/[sealed] | Physics 161, first-semester calculus-based physics at UMD, engineering students; a section of 28 (Redish). University only: the catalogue's "/ high school" is wrong | Lit `K16-target-sources.md:78–79` (quotes the authors' AAPT slides, Saul 1998, Redish 2003) | SECONDARY | OFF | right. Fix the age text to university only |
| KPb_before, KPbT_strong, KPbT_weak_e, KPbT_weak_n, KPc_l1, KPc_ratio | Bao & Redish 2006, 10.1103/PhysRevSTPER.2.010103 | FCI pre/post data from 14 introductory mechanics classes (Physics 161) at the University of Maryland, "mostly engineering" students, 778 students | arXiv physics/0207069, §"data" (l. 938–950 of the extracted text) | FULL | OFF | right |
| KPg_gap | diSessa, Gillespie & Esterly 2004, 10.1207/s15516709cog2806_1 | 30 interviewees: 9 preschool (mean 5;1), 9 elementary (7;8), 6 middle school (12;6), 6 high school (15;11); none had taken physics. **No college students**, so the catalogue's "older school / college" is wrong | Publisher PDF (course copy), §4.2 "Subjects and procedure" | FULL | OFF | **wrong, should be PART**. The sample spans ages about 5–16, across 8–11, though no subgroup's mean falls inside 8–11 |

## Keys whose match code should change

- **P5_rich_pt: ON → PART.** The science sample is grades 5–6, and the math and CAP samples are grade 6 (ages 11–12).
  The 48–82% band rests on all three.
- **KPg_gap: OFF → PART.** The sample is ages about 5–16, preschool to high school, not "older school / college".

## Codes kept, but the source-age text in `target-ages.md` / `target-ages.json` is wrong

- P10_spurt, P10_var_ratio: a theory paper; its example data are ages 4–8, not "about 6–10".
- G3_pap, G3_value: ages about 12–14 (Cognitive Tutor studies) plus an ASSISTments sample whose grade is not stated.
- LC_rho: upper-level undergraduates, not medical students.
- TF_ratio: undergraduates, not management students.
- KPa_intuitive: university engineering students only.
- P4_novice, P4_expert: [sealed] of 60 studies are primary. That stratum's novice effect is −[sealed], against the band.

## Still unconfirmed (5 keys)

- N1_low, N1_high: Centola et al. do not report age; the participants were web recruits.
- LA_r: Rodriguez 2003 was read at abstract only, and the abstract gives no ages.
- NWc_gap_sd: Bilalić et al. 2008a; the full text could not be reached and the abstract gives no ages.
- NWi_wicked: neither Silvia 2008's full text nor Hass 2018 states the participants' ages.
