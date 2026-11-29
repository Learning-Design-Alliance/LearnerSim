# Six source flags checked against the primary sources (27 Nov 2026)

The wiki's source report flagged six sources the simulator uses. Each flag was a lead, not a finding. Each source was
read here from the primary text (publisher copy, PMC, an authors' copy or the preprint server), and every number the
simulator takes from it was located. No value, band, target, setting or calibration input was changed. Where one
needs changing, it is listed under "Changes needed", for the main session to decide. PDFs are not committed.

Read by: claude/unspecified (sub-agent, source audit). Not blind: the reader saw the simulator's values before
reading each source.

| # | source | flag | verdict | change needed |
|---|---|---|---|---|
| 1 | Rau, Aleven & Rummel 2010 | .27 from the wrong column | **confirmed: wrong column**. Interleaved is .29, not .27 | claim value -.24 to -.22 (direction unchanged) |
| 2 | Starch & Elliott 1912, 1913 | 4.0/4.8 only in 1913; 138 vs 128 | **values right**. 128 is right; "138" is a misprint in the 1913 paper | none (one wording note) |
| 3 | Miller & Brownell 1974/1975 | 52 of 60 is our sum | **right**: a sum of printed counts that matches the printed 8 losses | none |
| 4 | Marinelli et al. 2021 | power-law equation garbled | **the published equation is mis-typeset at source**; the simulator does not use it | none |
| 5 | Kievit, Hofman & Nation 2019 | erratum unread | **erratum read: figure panels swapped, no number changed** | none (one note to clarify) |
| 6 | Johansson et al. 2024 | preprint withdrawn Jan 2026 | **numbers right; version 1 stands**. A version 2 was withdrawn by the server's moderators for a missing email address | disclosure wording; registry citation (see section 6) |

## 1. Rau, Aleven & Rummel (2010)

Rau, M. A., Aleven, V., & Rummel, N. (2010). Blocked versus interleaved practice with multiple representations in an
intelligent tutoring system for fractions. In *Intelligent Tutoring Systems* (LNCS 6094, pp. 413-422). Springer.
https://doi.org/10.1007/978-3-642-13388-6_45. Read in full from the first author's copy
(cs.cmu.edu/~marau/RauAlevenRummel2010_ITS.pdf), whose pages carry the printed page numbers.

**Table 1, p. 418** (relative means, SDs in brackets), delayed representational knowledge:

| prior knowledge | blocked | moderate | interleaved | increased |
|---|---|---|---|---|
| low | .51 (.25) | **.27 (.30)** | **.29 (.27)** | .50 (.26) |
| high | .72 (.19) | .58 (.32) | .53 (.34) | .67 (.25) |

- **The flag is right.** The ".27 interleaved" the simulator recorded on 18 Nov is the *moderate* column. Interleaved
  is .29. The low-prior-knowledge difference, interleaved minus blocked, is .29 - .51 = **-.22**, not -.24.
- **The interaction statistic is mislabelled.** F(6, 422) = 5.54 (p. 419) is the test-time x condition interaction over
  all students, not a prior-knowledge x condition interaction. The condition x prior-knowledge interaction at the
  delayed test is F(4, 202) = 6.08, p < .01 (p. 419).
- **The sample.** The abstract says 296 students. The Method (p. 417) and the chi-square N say 269. 215 were analysed
  (p. 418). The simulator had 296.
- **What depends on it.** One ontology claim,
  `blocked-vs-interleaved-representations-low-prior-rau-aleven-rummel-2010`, used only by row 231. There, X4 reads the
  *direction* (interleaving helps less at low prior knowledge), not the size. The direction holds. Blocked minus
  interleaved is .14 (low) and .06 (high) at the immediate test, where only the low group's difference is significant.
  At the delayed test it is .22 (low) and .19 (high), significant for both groups (p. 419). So the delayed-test
  moderation is weak. In this study, interleaving does not help at either prior-knowledge level. The claim is not a
  known answer and sets no band.
- **Corrected here (text only).** In the claim entry: `printed`, `location` and the population note. In
  `diag/SOURCE-CHECKS.md`: a dated correction under the original entry.
- **Change needed (main session).** Set the claim's `size.value` from -0.24 to -0.22. Nothing reads the number, so
  nothing moves.

## 2. Starch & Elliott (1912, 1913)

Starch, D., & Elliott, E. C. (1912). Reliability of the grading of high-school work in English. *The School Review,
20*(7), 442-457. https://doi.org/10.1086/435971. Starch, D., & Elliott, E. C. (1913). Reliability of grading work in
mathematics. *The School Review, 21*(4), 254-259. https://doi.org/10.1086/436086. Both read in full from the
public-domain scans (Internet Archive's pre-1923 Crossref collection).

- **English (1912).** 152 of 200 papers returned. Five were discarded for missing data, and five for passing marks of 60
  or 80. Of the remaining **142**, 51 schools had a passing mark of 70 and 91 had 75 (p. 449). "The probable error of
  grades calculated on the basis of the data in Figs. 5 and 6 is approximately **4.5**" (p. 456). The 1912 paper prints
  no separate probable error for paper A or paper B.
- **Per-paper English values.** The 1913 paper prints them: "the probable error of the English papers was **4.0 and
  4.8** respectively" (p. 257). The simulator's citation already sends A and B to 1913, p. 257. **Right.**
- **Geometry (1913).** 140 papers returned and 12 discarded (p. 256), leaving 128. The text then says "Of the
  remaining **138**, 43 came from schools whose passing grade is 70, 75 from schools whose passing grade is 75, and 10
  from schools whose passing grade is 80" (p. 256). 140 - 12 = 43 + 75 + 10 = 128, so **"138" is the paper's misprint,
  and the simulator's 128 is right**. Probable error **7.5** (Fig. 3 caption, p. 256; restated p. 257). **Right.**
- **One wording point.** By its caption and the text (pp. 256-257), Fig. 3 combines the passing-grade-70 and -75
  groups, 43 + 75 = 118 teachers (70 shifted by 3 points). The 10 marks from the passing-grade-80 schools are listed
  only in the text (p. 257). So the 7.5 rests on 118 of the 128 graders. The dots in Fig. 3 were not counted.
  `grading.py`'s "128 mathematics teachers grading one geometry final-examination paper" is true of who graded, but
  the probable error comes from 118 of them. Optional wording: "128 usable returns; Fig. 3's probable error from the
  118 in the 70 and 75 passing-grade groups". The value is unaffected.
- **What depends on it.** `grading.py` `human_paper_grading_english` and `human_paper_grading_geometry` (the grading
  noise of rows 424 and 427; `diag/ROW424-GRADING-NOISE.md`). **No change needed.**

## 3. Miller & Brownell (1974 report; 1975 article)

Miller, S. A., & Brownell, C. A. (1975). Peers, persuasion, and Piaget: Dyadic interaction between conservers and
nonconservers. *Child Development, 46*(4), 992-997. https://doi.org/10.2307/1128411 (read in full, from a copy the
maintainer supplied). And the same authors' 1974 Developmental Program Report No. 44, University of Michigan, ERIC
ED105975 (read in full, ERIC full text).

- **1975, p. 994.** Length: conservers won 27 times, nonconservers 3 times, 3 stalemates. Weight: conservers 25,
  nonconservers 5, 6 stalemates. **1975, p. 996:** "the nonconserver prevailed on only eight trials".
- **1974 report, p. 8.** The same counts, and by sex: "Male conservers prevailed on 34 of 36 trials on which there was
  eventual agreement; for females the figure was 18 of 24". That is 52 of 60 again, by a second route. Control questions
  (both): 90 usable trials, conservers 41, nonconservers 38, 11 stalemates.
- **Verdict: right.** "52 of 60" (52:8, about 6.5:1) is a sum of printed counts (27 + 25 of 30 + 30). It agrees with the
  printed eight losses and with the report's 34/36 + 18/24. It counts trials that ended in agreement, two tasks across 50
  pairs (19 pairs did both), not pairs. The simulator already says so (`mechanisms.yaml`, discussion-persuasion
  falsification signature). With the 9 stalemates, conservers won 52 of 69 conservation trials. The 1975 article
  analyses 68.
- **One wording point.** "7-year-olds": the paper says second graders and prints no age.
- **What depends on it.** `PREREGISTRATION.md` "Corrections to M1 and M2" (M1's asymmetry band read against 52:8, M1
  reported as target in doubt), the M1 source note in `targets-2.yaml`, and the C1 draft. **No change needed.**

## 4. Marinelli, Angelelli, Martelli, Trenta & Zoccolotti (2021)

Marinelli, C. V., Angelelli, P., Martelli, M., Trenta, M., & Zoccolotti, P. (2021). Ability to consolidate instances
as a proxy for the association among reading, spelling, and math learning skill. *Frontiers in Psychology, 12*,
761696. https://doi.org/10.3389/fpsyg.2021.761696. Read in full: the publisher PDF and the Europe PMC XML (PMC8564173).

- **The equation is garbled in the published article itself, not only in our text.** Eq. 1 (p. 7) is T = a + bN^(-c).
  The global fit is typeset in the XML (MathML) as "T = 45 + 95.6^(-0.86)", with the N missing (p. 8, Results "Learning
  Effects in the Experimental Task"). Read through Eq. 1, the fit is **a = 45, b = 95.6, c = 0.86**, R2 = .95, fitted to
  the median of the 125 children (Fig. 3, right). A check: at N = 1 it gives 140.6 s against the printed A1 mean of
  141 s.
- **What the simulator uses, all confirmed (p. 8 and Methods pp. 4-5).** A1 141 s (SD 40), A20 47 s (SD 12),
  B1 118 (SD 32), n = 125 of 137 (12 excluded for individual R2 < .30), mean age 10.34 (SD .61), F(19, 2,356) =
  361.21, errors 2.52% at A1 and 1.61% at A20.
- **What depends on it.** The staged age-matched band for the latency-practice target in `targets-2.yaml`
  (`age_match_staged`, interval [-.69, -.64] from A1 and A20, effective at the next registration). The equation is not
  used. **No change needed.** If the equation is ever recorded, record it as above, with "N missing in the published
  typesetting; read through Eq. 1".

## 5. Kievit, Hofman & Nation (2019) and its erratum

Kievit, R. A., Hofman, A. D., & Nation, K. (2019). Mutualistic coupling between vocabulary and reasoning in young
children: A replication and extension of the study by Kievit et al. (2017). *Psychological Science, 30*(8), 1245-1252.
https://doi.org/10.1177/0956797619841265 (read in full, PMC6691592). Erratum: *Psychological Science, 30*(8), 1253.
https://doi.org/10.1177/0956797619860523 (read in full, PMC6859592).

- **Erratum.** "In the OnlineFirst version of this article, the graphs in Figures 1a and 1b were inadvertently reversed
  during the publication process (the labels remained correct)." No number, model or conclusion is changed.
- **Numbers (Results, coupling paragraph; Fig. 2).** N = 227, ages 6-8 (waves at 4.8, 6.22, 7.22 and 8.22 years).
  Standardised coupling, reasoning to vocabulary change: .218 and .276 (waves 2, 3). Vocabulary to reasoning change:
  .329 and .449. The same paper gives the adolescent (2017) sample .155 and .203. The 2017 paper itself prints .144
  (reasoning to vocabulary) and .203 (vocabulary to reasoning).
- **Simulator.** `out/audit/coupling.md`'s "Kievit 2019 .22-.45" is **right**. `rival_coupling_cc.py`'s "ages 6-8,
  N 227" is **right**. `mechanisms.yaml`'s source line for the coupling mechanism, "Kievit et al. 2017 ... and Kievit,
  Hofman & Nation 2019 ...: additive bivariate coupling on standardised scores (.14-.28)", is **incomplete**. .14-.28
  covers the reasoning-to-vocabulary direction across both papers (.144-.276). The vocabulary-to-reasoning direction
  reaches .449 in the children. This is a source note on a mechanism with no counted target (the claim says so). No
  value, band or target reads it. Suggested text: ".14-.45 (reasoning to vocabulary .14-.28, vocabulary to reasoning
  .20-.45; children's values the larger)". It is left for the main session, because the note's intended scope is not
  recorded.
- **What depends on it.** Descriptive source notes for the mutualism mechanism and the coupling rival. **No value
  change.**

## 6. Johansson, Savi, van der Maas & Hofman (2024)

Johansson, A. M., Savi, A. O., van der Maas, H. L. J., & Hofman, A. D. (2024, June 6). *Three strikes and who is out?
Individual differences in error-induced quitting* [Preprint, version 1]. PsyArXiv.
https://doi.org/10.31234/osf.io/6tduv. Read in full: version 1's PDF on OSF (`threestrikes06062024.pdf`, OSF file
8gpw3), and the OSF preprint records for both versions (OSF API, read 27 Nov 2026).

**The withdrawal.** It is version 2 that was withdrawn, and the server's moderators withdrew it, not the authors.
- Version 2 was posted 16 January 2026 at 18:14 UTC and withdrawn at 18:18 UTC, four minutes later.
- The withdrawal justification on the record reads: "Please resubmit. A contact email address should be provided on
  the title page of the paper. For more information on PsyArXiv requirements, see our full policies...". It is a
  formatting rejection, not a retraction or a content concern.
- Version 2 has no file attached on the record, and its title and abstract are unchanged.
- **Version 1 (6 June 2024) is still accepted and public.** The DOI 10.31234/osf.io/6tduv resolves to the version 1
  page. Only 10.31234/osf.io/6tduv_v2 resolves to the withdrawn version.
- No peer-reviewed version was found (Crossref and OpenAlex title search, 27 Nov 2026).

**Numbers (version 1).**
- p. 8: addition game, sequential errors **beta = 0.81** (SE .001; Table C2 prints .01), "an odds ratio (OR) of about
  2.25". Random slope variance .14 (SD .37), p. 9; .13 (SD .36) in the test data, Table C2.
- **p. 10** (not p. 9 as our notes had it): subtraction game **beta = 0.74** (SE .007), random slope SD .35. Random
  slopes correlate **r = .64** across the two games (Figure 4).
- Samples: 3,998 users in the training data (p. 8) and 4,091 in the test data (p. 9), grades 3-8, Math Garden (Prowise
  Learn).
- The simulator's .81, .74 and .64 are **right**. The page for .74 and .64 is wrong (corrected in
  `diag/SOURCE-CHECKS.md` and the disclosures draft).

**Everything that rests on it.**
1. **`Q_RUN = .74` in the release base** (D0029; `release_base.REL`; `world.py` default, line 771). This is the
   weight of an error run in quitting, adopted from row 408's constant rival test.
2. **Row 408's QRUN target** (`diag/row408_constant_rivals.py`, `own_targets`: a band centred on .74-.81, read as +-2
   sigma plus widening W). It is one of the five own-constant targets in the row 408 joint re-score
   (`ROW408-JOINT-RESCORE.md`: the base misses QRUN by -2.71 SD before the change; .74 v .81 is a tie). It is also in
   the final re-scores of 25 Nov (`diag/out/final-rescores/`), which kept row 408's constants.
3. **Row 423** reads the row 408 targets, QRUN among them (`diag/row423_start_rho.py`). There it decides nothing on
   its own ("QRUN ... which no cell moves").
4. **Row 26's constant reads** (`diag/row26b_constant_reads.py`, part B1) and the disclosures draft's "Q_RUN ...
   sourced range .74-.81" paragraph.
5. **The .64 cross-game correlation and the slope SD (.35-.37)** are recorded in `SOURCE-CHECKS.md` only. The
   disclosures say the per-learner slope cannot be represented. Nothing reads them.
6. **Stale registry entry.** `constants.yaml`'s `Q_RUN` entry still says `role: judgement`, `citation: NONE`. It was
   generated before D0029 and was not changed here, because its wording depends on the choice below.

**Options.**
- **(a) Keep, with a disclosure.** Q_RUN .74 and the QRUN band stay. The citation names version 1 explicitly, as an
  unreviewed preprint. It notes that a later version was withdrawn by the server's moderators for a missing contact
  email, and that version 1 stands. Cost: none to the model. One disclosure line, and a citation change in
  `constants.yaml` (role sourced, read level FULL, locator pp. 8 and 10) and in the article register.
- **(b) Replace with another source.** No other printed per-error quitting slope at these ages is in the programme's
  notes. The nearest is the ASSISTments error-run odds ratio that the harness's withheld-source entry uses (log OR .18,
  a different model and quantity). Replacing would mean a new search and a re-run of row 408's constant test.
- **(c) Retire.** Return Q_RUN to the judgement value .5 and drop the QRUN target. The base then misses the sourced
  quitting slope by about 2.7 SD (row 408). A change to the release base after D0029 needs the fast tier's references
  regenerated.

**Recommendation: (a), keep with a disclosure.** The withdrawal was administrative and applies to version 2 only. The
numbers come from version 1, which the server still lists as accepted and which the DOI resolves to. Nothing in the
record suggests a problem with the data or the analysis. The real weakness is the one already disclosed: it is an
unreviewed preprint from one platform's heavy users. Suggested disclosure line: "Johansson et al. (2024) is cited as
its version 1 (PsyArXiv, 6 June 2024), not peer reviewed. A version 2 posted on 16 January 2026 was withdrawn by the
server's moderators the same day for a missing contact email; version 1 remains posted." If the authors publish a
reviewed version, re-read the two slopes against it.

## Corrections made in this commit (text only)

- `model/ontology/claims.yaml`, Rau claim: `printed`, `location`, population note, and a CORRECTION PENDING note.
  `size.value` is left at -0.24.
- `model/diag/SOURCE-CHECKS.md`: dated corrections under the Rau and Johansson entries.
- `model/out/release/disclosures-draft.md`: Johansson pages "pp. 8-9" to "pp. 8 and 10".

## Changes needed (main session)

1. Rau claim `size.value` -0.24 to -0.22. No effect: row 231 reads the direction only.
2. Johansson: choose (a), (b) or (c). If (a), add the disclosure line and update `constants.yaml`'s `Q_RUN` source
   entry (it reads `citation: NONE`).
3. Optional wording: `grading.py` geometry (118 of 128 behind Fig. 3), and `mechanisms.yaml`'s Kievit range (.14-.28
   to .14-.45 with directions).

Seen in passing: `ontology/check.py --strict` stops on a missing `model/rival_audit.yaml`, which is not in the
repository at HEAD. The failure is unrelated to these edits. `claims.yaml` still parses.
