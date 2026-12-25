# Can the help-ask rule be fixed without touching D0064's practice accuracy?

Plan: `preregistration.md` (committed alone, first); `amendment-1.md` (before any counted result was read) governs.
Code: `run.py`; switch `ASK_NO_ETA0` in `model/world.py` (off) and `checks/test_ask_no_eta0.py`. Results:
`out/stage1.json`, `out/runs/`. Fast world, 500 learners. No default, band, target or reference changes.

## Result: `NO CANDIDATE PASSES` (all 8 registered seeds: 2, 3, 4, 5, 6, 8, 9, 10)

| arm | isolates (SE) | mean named at 7 | peer requests a learner, year 2 | practice accuracy | first attempts | H1_bottom | H1_top |
|---|---|---|---|---|---|---|---|
| release | .158 (.007) | 1.54 | 38.3 | .773 | .733 | .33 | .42 |
| a: `ASK_NO_ETA0=1,ASK_DT=0` | .036 (.005) | 2.35 | 46.2 | .773 | .735 | .34 | .69 |
| b29: `ASK_DT=.29` | .063 (.003) | 2.23 | 61.4 | .773 | .734 | .41 | .56 |
| b40: `ASK_DT=.40` | .025 (.003) | 3.67 | 132.2 | .775 | .737 | .51 | 1.43 |
| b46: `ASK_DT=.46` | .025 (.003) | 3.69 | 143.2 | .776 | .738 | .54 | 1.55 |

Strings, as registered:

- every candidate c: `<c> ISOLATES IN BAND (expected where requests rise; not support for the mechanism)`,
  `<c> RAISES PEER REQUESTS`, `<c> KEEPS PRACTICE ACCURACY (paired, this study's definition)`,
  `<c> TAKES TARGETS OUT OF BAND: refit the settings they depend on`
- `a ON CALIBRATION`, `b29 ON CALIBRATION`, `b40 OFF CALIBRATION`, `b46 OFF CALIBRATION`
- `a FAILS: TAKES TARGETS OUT OF BAND`; `b29 FAILS: TAKES TARGETS OUT OF BAND`;
  `b40 FAILS: OFF CALIBRATION; TAKES TARGETS OUT OF BAND`; `b46 FAILS: OFF CALIBRATION; TAKES TARGETS OUT OF BAND`

Leaves its band (band [.03, .45] for both H1 targets): a and b29: H1_top. b40, b46: H1_bottom and H1_top. Enters:
M4N_isolates in all four; C4S_top under b46. None is lost. No gated fast target's arm mean is outside its band. Practice
accuracy moves by .003 at most. An interim reading at 6 seeds gave the same final strings; there `MF_longgap_drop` left
under a as well, by a hair, and on all 8 it does not.

## What it says

- M4N_isolates entering its band was expected and is not support for either rule.
- (a) is nearest the count rule's calibration with only 8 more requests a learner, but it moves who asks: help after
  an error for the stronger half of the class rises to .69, past .45. (b) is a refit and does no better; its two
  larger values have everyone asking at any confidence. H1_top above 1 is as `patterns.py` reports it; how that
  statistic passes 1 was not checked.
- On these outcomes the isolates and H1_top cannot both be in band by changing the ask threshold or what it judges.

## Limits

- The fast world only. Stage 2 (1,500 learners) is registered for candidates that pass or are not settled; all failed.
- Practice accuracy is this study's definition: D0064's harness is not in the repository. All logged attempts read
  .779 on release seed 0 (D0064 .789); first-attempt accuracy as defined here reads .739 against D0064's .576, so
  the plan's paired fall-back was used.
- The known-answer battery was not rerun. No held-out statistic was read, printed or stored.
- What (a) has to answer: two small studies (`contributing/papers/nelson-2019.yaml`, `shields-2024.yaml`)
  report that children asked less when surer of the item as
  posed, by judged and not true chance. Then an item made easier as posed should lower asking, and (a) says it does
  not for `ATT_ETA0`. (a) holds only if `ATT_ETA0` is about how answers are recorded, not how hard the item feels;
  D0064 applies it to the real chance. The H1_top result is what those sources would predict.
- Not tested: `HELP_PROP`, `PEER_SHARE`, a threshold refitted to today's volume.

Checks: `run.py floor` 48 of 48; run checks pass on all 40 counted runs; `checks/test_ask_no_eta0.py` passes (off
byte-identical, hand-worked chances, 8 planted faults).
