# Band review: KW_change and KW_change_same (D0094)

Written 24 Dec 2026 for the pull request that records D0094. It gives the bands two new report-only readings are to be read against. **No band
in the registry changed**: no band, type, role or clause in the target files, and no fast target, seed SD, plant or stored reference.

The bands were set by an AI reviewer that was given the published numbers below, no proposed band and no simulated value. No person has checked
them. The agent that wrote the reading checked the numbers against the papers. Values are changes in log odds of
the mean share right on new problems, later test less first; a loss is negative.

| Reading | Centre | 95% prediction interval | 95% interval of the mean | Age | Use |
|---|---|---|---|---|---|
| KW_change, learners tested once | -1.00 | -2.44 to .43 (t, 3 df; normal: -1.89 to -.12) | -1.77 to -.24 | PART | **report only** |
| the same, grade 7 study alone | -.62 | -1.77 to .53 | -1.18 to -.06 | ON | report only |
| KW_change_same, the same learners twice | .11 | -.79 to 1.00 | -.44 to .65 | ON | **report only** |

## KW_change

| Study | Read at | First test | Later | Mean of arms (SE) |
|---|---|---|---|---|
| Rohrer, Dedrick & Stershic 2015, https://doi.org/10.1037/edu0000001, grade 7, 63 a delay, 1 and 30 days | text beside Figure 4 | mixed 80%, blocked 64% | 74%, 42% | -.62 (.29) |
| Rohrer & Taylor 2006, https://doi.org/10.1002/acp.1266, students, experiment 1, 1 and 4 weeks | Figure 1B, p. 1215 | spaced 70%, massed 75% | 64%, 32% | -1.06 (.33) |
| the same, experiment 2 | Figure 1D, p. 1215 | nine problems 69%, three 67% | about 28%, 27% | -1.72 (.34) |
| Ebersbach & Barzagar Nazari 2020, https://doi.org/10.3389/fpsyg.2020.00811, students, 1 and 5 weeks | p. 4 | 2.53 of 5 | 1.63 of 5 | -.75 (.21) |

Random effects over four samples; variance between studies .146 (Paule-Mandel), whose own interval runs from 0 to 3.3.

## KW_change_same

Barzagar Nazari & Ebersbach 2019, https://doi.org/10.1002/acp.3485, 1 and 6 weeks, no feedback. Grade 7 (Table 2, p. 294): 44% then 45%, 51% then
51%; change .02 (SE .08). Grade 3 (Table 1, p. 293): 82% then 86%, 91% then 92%; change .21 (SE .20), near ceiling. The variance between studies
is the programme's default (.13), since one paper cannot show it. It makes nearly all of the interval's width.

## Do the two conflict?

They can both be true. The first is loss with no test in between. The second is loss plus whatever sitting the first test gave back, plus
ordinary schooling. So they are not pooled, and each is compared only with a simulated run of its own design.

## Weaknesses

- Only one of the four samples in KW_change is of school age, and its first test came after one day, not a week. From one week its loss could be nearer -.3.
- Three of the four use one narrow task (permutations), which is easily lost.
- The schedule of practice matters a great deal inside the studies (-.27 spaced, -1.85 massed), and averaging arms hides it.
- Log odds of a group's mean is not the mean of learners' log odds. The simulator computes it the same way as here.
- Class clustering is in none of the errors.
