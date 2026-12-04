# Band review: bands restricted to the simulator's context (D0046)

Written 4 Dec 2026 for the pull request that records D0046. D0044 (`2026-12-04-band-review-existing-rows.md`) widened
seven rows by taking the union of sources that differ from the simulator in age, measure or time order. A later
review, by a reviewer who had seen no simulated value of these rows, re-read each widening against one rule: **a band
is the band of the sources that share the simulator's context** (school mathematics, ages 8-11, the statistic's own
measure and time scale). Where none matches on all four, the nearest source on the dimension that the sources' own
evidence shows moves the number (a published measure moderator, an age stratum, time order) is kept. The union across
contexts is named as the rival and refused. That review is a separate study, to be reported in the next research
report; this file gives what a reader needs to check each band from the public sources. **It contains no model
value**: no band here was set, moved or checked against a simulated reading.

## Bands

| row | D0044 band (now the rival) | D0046 band (centre) | source and location | derivation |
|---|---|---|---|---|
| RE1 | [.12, .30] (.20) | [.12, .22] (.18) | Wu, Guo, Yang, Zhao & Guo 2021, *Educ. Psychol. Rev.* 33(4), https://doi.org/10.1007/s10648-021-09600-1, Tables 3-4, p. 1767 (childhood stratum) | The simulator reads a test. Wu's childhood stratum (mostly tests): .18 [.15, .22]; the high edge is its CI upper. The low edge keeps .12, because Wu's test-based estimate (.14, all ages) sits below the childhood CI. Dropped: Guay, Marsh & Boivin 2003 (teacher judgements, grades 3-5) and Weidinger, Steinmayr & Spinath 2019 (teacher grades), whose judgements include the teacher's view of the child and inflate the path (Wu's measure moderator: grades .16 against tests .14). |
| RE2 | [.03, .20] (.09) | [.03, .13] (.06) | Wu et al. 2021, as RE1 | Wu's childhood stratum: .06 [.04, .08]. The band is the one registered before D0044, with Wu's centre. The test-based conversions of the judgement cells (about .10 and .07) fall inside. The ordering clause RE2 ≤ RE1 + .03 holds on Wu (by .12) and stays hazy. |
| V8E_ach_to_value | [.02, .16] (.08) | [−.01, .15] (.06) | Lichtenfeld, Pekrun, Marsh, Nett & Reiss 2023, *J. Educ. Psychol.* 115(4), https://doi.org/10.1037/edu0000748, Table S5 | The simulator uses a test and a one-year lag. Lichtenfeld's test paths over one year (ages 8-10): .07 (SE .04) and .05 (SE .03); the edges are the two 95% CIs' extremes. Dropped: the grade paths (.12, .11; Table 4) and Garon-Carrier et al. 2016 (.14, a two-year lag). Construct caveat: enjoyment, not value. The band now holds zero. |
| V8E_stab_value | [.33, .78] (.55) | [.43, .80] (.62) | Lichtenfeld et al. 2023 (latent, .59-.65); Paschke, Steinmayr, Mertens, Neubauer & Spinath 2025, *Child Dev.* 96(6), https://doi.org/10.1111/cdev.70028 (.51, .75) | The simulator's statistic is latent. The latent on-age estimates sit inside the band registered before D0044, which is kept; the centre is the midpoint of the latent range .51-.75. Dropped: Wigfield et al. 1997's manifest interest stabilities (.29-.47, disattenuated .33-.54), which D0044's low edge rested on; disattenuation corrects for reliability and is not a latent model. |
| V8E_r_effort_pre | [.05, .45] (.24) | [−.02, .22] (.10) | Putwain, Nicholson, Pekrun, Becker & Symes 2019, *Learn. Instr.* 60, https://doi.org/10.1016/j.learninstruc.2018.11.005, Table 3 | The simulator's pre-test precedes effort. Putwain (Year 6, about 10; teacher-assessed level before engagement): .14 (T2-T1) and .06 (T4-T1) at the readout, each with its 95% sampling interval at n 586 (clustering ignored). Dropped: Furrer & Skinner 2003 (.34, marks concurrent with engagement, which partly reward effort and confound the direction the statistic reads). Putwain's engagement scale is skewed, which caps r, so if anything the band is low. The band now holds zero. Second rival: a lagged target (Putwain) and a concurrent target (Furrer), which needs a new key. |
| BF2_ratio (and BF2_angle) | ratio [−.90, −.25]; angle [−0.733, −0.245] (−0.489) | ratio [−.90, −.45] (−.68); angle [−0.733, −0.423] (−0.597) | Guo, Marsh, Parker & Dicke 2018, *Learn. Instr.* 58, https://doi.org/10.1016/j.learninstruc.2018.07.007 (grade 4) | Restricted to on-age Guo: ratio −.68 [−.90, −.45] (the metric conversion D0044 assumed). D0044's union with the registered cross-source derivation (ages pooled) is the rival. BF2_angle is the arctangent of the ratio on a positive denominator (D0041), so the angle band is that of the ratio band. `age_status` PART → ON. |

## Roles

- **TG_ratio: report-only** (`targets.STAT_IN_DOUBT`). The sources nearest on age disagree: Ashman, Kalyuga &
  Sweller 2019 (Year 5, https://doi.org/10.1007/s10648-019-09500-5), problem-solving first .70 [.55, .90] of
  instruction first; DeCaro & Rittle-Johnson 2012 (grades 2-4, https://doi.org/10.1016/j.jecp.2012.06.009),
  exploration first about 1. Each tests an ordering design other than the simulator's, and Schwartz, Chase, Oppezzo &
  Chin 2011 (https://doi.org/10.1037/a0025140), whose invention design the simulator follows, is grade 8. No source
  matches on age and design together. D0044's band [.5, 2.6] is kept on the entry and reported beside the row; it no
  longer counts. Rival: keep it as a counted target, refused. What would settle it: an on-age study with the
  simulator's teach/solve ordering and its far-transfer outcome. TG_ratio leaves `checks/fast-targets.yaml`, which
  lists live bands.

## Grades

No clause grade moves: a grade needs two blind grades by graders of two model families (PLAYBOOK 4.4, PROCESS 47).
Each clause's `band_adequacy` and `role` are recomputed for its new band. V8E_ach_to_value's and V8E_r_effort_pre's
bands now hold zero, so their clauses admit the null. V8E_ach_to_value's clauses are hazy and stay report-only.
V8E_r_effort_pre's direction clause is firm, so it becomes a fit band (no longer an acceptance test), with a
`band_task` that records why no on-context band clear of zero can be derived; its size clause stays report-only.

## Held back from this change

- No row of this change is in the stage-5 sealed set; none was held back for that reason.
- AE_r_tsup, AE_r_val and AE_r_beta, which the same review re-read, are bands of a research registration and have no
  registry entry here. M1_switch_rw and M3_pairs already carry their on-context bands (D0045).
