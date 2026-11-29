# Row 426: a variance-reduced E7 contrast for the five rivals row 417 left unresolved (25 Nov 2026)

**Asked.** Row 417 read E7 at all 31 spent seeds. Five rival cells still missed the .0167 SE bar: AEINT (.0167),
EXPR (.0178), NSPAN (.0177), SUSE (.0169) and VR1 (.0170). No spent seed is left. The task was to build a
variance-reduced E7 contrast that keeps E7's estimand and resolves these five without new seeds.

**Design.** `diag/row426_e7_variance.py`. Its docstring is the pre-registration, committed alone before any run that
computed a statistic. Before that commit, two timed units were run for the placement table, and only their seconds and
peak memory were read. There were no amendments.

**Estimand.** Unchanged from E7: D_r = E_s[g_r(s) - g_REL(s)]. Here g is design b's worked-then-faded arm against
problem solving, on the immediate check in the top tercile t3, standardised by the pooled SD.

**Method.** More learners per design-world run: 1,600 in place of design b's 400, and design b only. The docstring
records why the other options were rejected:
- Common random numbers across the arms are already in place, because both arms run on `W.branch` of one world.
- Common random numbers between REL and the rival are in place too (same seed), but they buy nothing. A rival's
  constants act over the whole pre-period, so the across-seed correlation is about 0.
- A pre-state control variate has no covariate with a known mean under the rival.

**Run.** Spent seeds only (0-31 less 12). No held-out target, no corpus and no reserved seed was read, and no model
file or constant changed. Development evidence.

**Compute.** 406 jobs, about 16,600 core-seconds, 1.55 h wall at 3 local workers, no failures. Peak memory was 538 MB
per job.

## Result

```
ROW 426: FLOOR PASS
ROW 426: E7 RESOLVES FOR AEINT (E7 paired SE 0.0067), EXPR (E7 paired SE 0.0067), NSPAN (E7 paired SE 0.0068), SUSE (E7 paired SE 0.0060), VR1 (E7 paired SE 0.0068); N 1600, 31 seeds
ROW 426 belonging-identity/ae-interest: E7 NO CHANGE (D -0.002, SE 0.0067; row 417: D +0.031, SE 0.0167); with row 417's other six comparisons: (a) DOES NOT CHANGE THE ADVICE; row 417: (b)
ROW 426 peer-help-networks/explain-competence-rate: E7 NO CHANGE (D -0.004, SE 0.0067; row 417: D +0.044, SE 0.0178); with row 417's other six comparisons: (a) DOES NOT CHANGE THE ADVICE; row 417: (c?)
ROW 426 transfer/no-span: E7 NO CHANGE (D +0.001, SE 0.0068; row 417: D +0.012, SE 0.0177); with row 417's other six comparisons: (a) DOES NOT CHANGE THE ADVICE; row 417: (c?)
ROW 426 summer/use: E7 NO CHANGE (D +0.003, SE 0.0060; row 417: D +0.014, SE 0.0169); with row 417's other six comparisons: (a) DOES NOT CHANGE THE ADVICE; row 417: (c?)
ROW 426 value/R1-slow-consolidation: E7 NO CHANGE (D +0.002, SE 0.0068; row 417: D +0.035, SE 0.0170); with row 417's other six comparisons: (a) DOES NOT CHANGE THE ADVICE; row 417: (b)
```

**Floors.**
- F0: the plant PL_ADV reads E7 CHANGES, with D -.145 (SE .0046, z -31.8) on 31 seeds. Row 417 read -.120 (SE .010).
- F1: the deranged REL-against-REL control gives no candidate. Its E7 SE on 31 seeds is .0097, against .0188 at N 400.
- F2: the new contrast agrees with row 417 within 3 combined SE on all six resolved cells and the plant, and its SE is
  smaller on every one. The joint chi-square is 11.35 on 7 df (p .12), and the median SE ratio is .55. See the table
  below.
- F3: every record ran on the base, and every rival constant took at every install, with none masked. N took (t3 is
  more than 500 learners).
- F4: at N 400 the readout reproduces row 417's E6 and E7 g exactly for REL and PL_ADV at seed 0. So N is the only
  change.
- FN: REL under a second name equals REL by digest.

| cell | D 426 (N 1600) | SE 426 | D 417 (N 400) | SE 417 | z diff | SE ratio |
|---|---:|---:|---:|---:|---:|---:|
| RCOM | +0.0784 | 0.0075 | +0.0809 | 0.0145 | -0.16 | 0.52 |
| NIG | +0.0210 | 0.0076 | +0.0541 | 0.0139 | -2.09 | 0.55 |
| CURR | +0.0324 | 0.0085 | +0.0416 | 0.0134 | -0.58 | 0.63 |
| M1F | +0.0285 | 0.0083 | +0.0342 | 0.0116 | -0.39 | 0.71 |
| GHARD | +0.0082 | 0.0074 | -0.0023 | 0.0117 | +0.76 | 0.63 |
| O2PL | +0.0118 | 0.0081 | -0.0044 | 0.0163 | +0.89 | 0.49 |
| PL_ADV | -0.1446 | 0.0046 | -0.1198 | 0.0100 | -2.26 | 0.45 |

**Reading.**
- **All five resolve.** Their SE is .0060-.0068, which is 40% of the bar. E7 reads NO CHANGE for each, with |D| at most
  .004.
- **With row 417's other six comparisons carried, all five read (a): none of them changes the advice.** AEINT and VR1
  were (b). EXPR, NSPAN and SUSE were (c?), and with them every (c?) on the agreed base is gone. This class is reported
  beside, as registered. Six of the seven comparisons are still row 417's at N 400.
- **Row 417's positive E7 Ds for these five (+.012 to +.044) were mostly REL's own draw.** At N 400, REL's mean E7 g
  was .016. At N 1600 it is .024. Because REL's draw enters every D, it shifts every rival's D the same way.

## For David (proposals, not made)

1. **Adopting the readout.** The registered advice test stays at N 400 unless the E7 readout moves to design b at
   N 1600. That move would halve E7's SE at about 35-45 s per job. Two cells sit near 2 combined SE in F2: NIG (.054 to
   .021) and the plant (-.120 to -.145). Both pass the registered 3-SE rule. If N had a small effect on g's level, it
   would show here first. A direct check would read REL alone at N 400, 800 and 1600 on the same seeds.
2. **Bring row 417's (b)/(c?) lists and the disclosures (section 36) up to these classes** once this branch is merged.
