# Test flight 2: what each review stage caught (10 Nov 2026)

[OVERVIEW.md](../OVERVIEW.md) §10 candidate 9, "review depth scaled to risk": test flight 2 took 11 amendments and 8 code-check stages
before it was stopped. Which stages caught real errors, and which only re-checked small fixes? Read-only analysis of
the decision log (–) and the process ledger. Nothing was run.

## What each stage found

| Stage | Decision | What it found | Severity | Changed the flight? |
|---|---|---|---|---|
| Registration review | | five conditions; M1: four subsystems BLOCKING without a scope decision | major | yes: the three tiers |
| Code check 1 | | B1: the spread runner would overwrite tracked simulator outputs; M1–M4 | blocking | yes: Amendment 3 |
| Code check 2 | | N1: after RUN-OPEN, documented commands could fit half B outside the run's gates | blocking (integrity) | yes: Amendment 4 |
| Code check 3 | | CODE CHECKED; two residual minors | minor | no |
| Rival sweep | –| 14 rival explanations, 8 answerable | substantive | yes, but see below |
| Code check 4 | | minors on Amendments 5–7 | minor | no |
| Code check 5 | | re-check of stage 4's minors | minor | no |
| Amendments 2–8 review | | five conditions, none blocking | major/minor | wording and guards |
| Amendments 8–9 review (PROCESS 46) | | one condition: a step label's wording | minor | wording |
| Code check 6 | | minor fixes | minor | no |
| Code check 7 | | one minor (n1) | minor | no |
| Code check 8 | | n1 met | none | no |

## What the additions yielded

Each addition below cost an amendment, a review condition or two, and at least one code-check stage:

| Addition | Decisions | Outcome on spent data |
|---|---|---|
| Rival readouts (9) | | 2 of 9 passed their floor; R1 failed three versions; R4 NOT READ (size) |
| Decomposition readout | | v1 and v2 floors failed: NOT READ (floor) |
| Best-LR+ comparator | | floor failed: NOT READ (floor), reworked after the flight |

## What found the substantive problems

The instrument gates on spent data, not the reviews: the Best-LR floor on ASSISTments 2017 (G7 FAIL) and
E3's null rule on three spent datasets (G6 FAIL). They exposed real model problems: E3 places
items with little calibration data badly when difficulty depends on how often an item is seen, and underfits
item-by-learner slopes.

## Reading

- The **first** independent review and the **first two** code checks caught the errors that mattered: a scope gap, a
  file-overwrite bug and an integrity hole that would have let half B be read outside the gates.
- Stages 4–8 caught only minor issues, mostly in readouts that then ended NOT READ.
- Additions made after the registration (rivals, decomposition, Best-LR+) were written, reviewed and code-checked
  before their floors were run, and most failed their floors.
- The gates on spent data found what the reviews could not: problems in the model itself.

## Proposals (not adopted)

1. **Floor first, then amend.** Run an addition's detection floor on spent data before writing its amendment. Only an
   addition whose floor passes enters the registration and its review and code-check cycle.
2. **Batch minor fixes.** Fold minor fixes into the next substantive amendment and its code check, instead of a
   separate re-check stage for minors alone (stages 5, 7 and 8).
3. **Keep the expensive checks where they paid:** the independent registration review, the first full code check and
   its re-check, and the instrument gates on spent data.
4. **Log each review's findings and cost.** The process ledger holds 9 entries for flight 2 against dozens of review
   events, and no per-stage cost. Recording severity (blocking, major, minor) and agent hours for each stage would let
   the next retrospective measure this instead of reading it from decision text.
