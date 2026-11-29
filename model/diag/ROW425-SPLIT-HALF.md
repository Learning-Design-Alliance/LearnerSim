# Row 425: every advice comparison searched on a split half of the 31 spent seeds (25 Nov 2026)

**Asked.** Row 417 searched E1, E2, E3, E6, E8 and E9 on 8 seeds, which missed coupling/no-intrinsic-growth's E3
(-.073, SE .009 on 31 seeds) and spacing/v7f's E3 (-.051, SE .009). Search every comparison on 16 seeds and confirm on
the other 15, as row 417 did for E7. No new run: row 417's records, re-read.

**Design.** `diag/row425_split_half.py`; its docstring is the pre-registration. **Order:** its first commit was refused by
the namecheck hook and the refusal went unnoticed, so the re-read ran once before the file was committed; the rule,
floor and verdict strings are as run (the docstring says so). The 31-seed values were also public (row 417's report)
before the rule was written. Development evidence on spent seeds; no default changed. Output:
`diag/out/row425/report.json`.

## Result

```
ROW 425: FLOOR PASS
ROW 425: THE SPLIT-HALF SEARCH CHANGES 3 RIVALS' CLASSES (coupling/no-intrinsic-growth (a) -> (c), spacing/m1f-failure-as-study (a) -> (b), item-memory/persistent-recall-state (b) -> (a))
```

Floors: the plant reads CHANGES at E6/E7 with D < 0; the deranged REL-against-REL control gives no candidate on any of
the seven comparisons; row 417's identity and took checks carry.

| rival | comparison | status | D, search 16 (SE) | D, confirm 15 (SE) | D, 31 (SE) |
|---|---|---|---|---|---|
| coupling/no-intrinsic-growth | E3 | CHANGES | -.065 (.013) | -.081 (.012) | -.073 (.009) |
| spacing/v7f-deficient-processing | E2 | NOT SETTLED | +.066 (.007) | +.037 (.009) | +.052 (.006) |
| spacing/v7f-deficient-processing | E3 | NOT SETTLED | -.046 (.013) | -.056 (.012) | -.051 (.009) |
| spacing/m1f-failure-as-study | E1 | NOT SETTLED | +.052 (.011) | +.027 (.013) | +.040 (.009) |
| item-memory/persistent-recall-state | E3 | NO CHANGE | +.030 (.009) | +.016 (.012) | +.024 (.007) |

- **coupling/no-intrinsic-growth is class (c):** it changes E3's size by about -.07 SD and no target separates it. The
  label does not flip (SETTLED FOR ADVICE: REFERENCE AHEAD under both). By row 400's route it goes to a
  discriminating-design search.
- **v7f** stays (b) but its advice is now NOT SETTLED at E2 and E3 (the E2 change does not confirm at |D| >= .05 on the
  confirmation half; the E3 search falls short of .05). **m1f** is (b), NOT SETTLED at E1, for the same reason.
- **common-rate** and **curriculum-ceiling** still change E1 and E2 (+.074/+.092 and +.142/+.137 on the search half),
  labels unchanged.
- **persistent-recall-state** reads (a): its E9 resolves on 31 seeds.
- Classes: 27 (a), 6 (b), 1 (c), 3 (c?), 2 inert.
