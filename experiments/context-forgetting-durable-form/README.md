# context-forgetting-durable-form: results

**Asked** (preregistration.md, section 1): does a durable forgetting form that falls faster in the first weeks and then
flattens do three things together?
- bring review material down with the gap, as school data do;
- keep taught material at long gaps;
- keep the targets it touches in band.

**Verdict, as the plan fixed it, for every arm (BASE, PW, TR, KCH):**

`FLOOR FAIL: REVIEW30 CANNOT SEE A HALVED HALF-LIFE`

So no arm's REVIEW part is read, and no arm is a candidate. The release base keeps its hyperbolic durable form.
`DUR_FORM` stays in `world.py`, off by default and byte-identical when off. It is a tested switch, not an adoption.

Aggregates: `out/durable-forms.json`. Settings: branch `context-forgetting-durable-form` at 6b1c4fbbea8e4502fbb387d35566938567c49f44; spent seeds only.

## The floor

The planted arm was KCH, which halves the half-life everywhere. KCH − BASE on REVIEW30 read **+.001**. The floor needed
a value below 0 and beyond 2 seed SDs (.013). The sign is wrong and the size is a tenth of the SD. Review material's
30-day drop in the simulator does not move when the durable half-life halves.

**Why, read from the long-gap records** (one lesson and 16 attempts, then `decay_to` alone):
- At the end of the session, the taught gain sits almost entirely in G9's labile trace. Seed 430 BASE: theta .421
  against .161 before, with a labile trace of .258. So durable theta is about where it started.
- The durable form acts on the durable term, so it acts on what was consolidated before the session, not on the
  lesson's gain.
- Review components in the stream are mostly consolidated, with long half-lives after spacing. Over 30 days their
  durable loss is small under any of the four forms.

So the instrument is not at fault: the simulator puts little of its forgetting where the durable form acts. That is a
question for the labile trace and consolidation, not for `DUR_FORM`.

## The readings, reported beside the verdicts (exploratory, since the floor failed)

**REVIEW30** is level 0's G_0(30d; 1d): mean over 4 seeds, with the seed SD. The corpus range was ASSISTments 2012's
interval [−.031, −.017]. It was the only corpus whose review cell had a readable 1d reference; Bridge 2006-07 and EDM
Cup 2023 are referenced at 7d and 3d.

| arm | REVIEW30 | band (1d-referenced pooled) | kept 7 / 30 / 90 / 180 / 365 d |
|---|---|---|---|
| BASE | +.002 (.004) | fails at 7d, 14d | .834 / .481 / .138 / .013 / −.015 |
| PW | −.006 (.003) | fails at 3d, 7d, 14d | .743 / .395 / .123 / .009 / −.016 |
| TR | −.009 (.004) | fails at 3d, 7d, 14d, 30d | .742 / .402 / .128 / .010 / −.017 |
| KCH | +.004 (.006) | fails at 7d, 14d | .808 / .438 / .125 / .007 / −.019 |

**What the readings show:**
- PW and TR move review material in the expected direction, by .009 and .011 against BASE. Neither reaches the corpus
  range.
- Every arm fails the pooled band at 7d and 14d, as the plan expected (curriculum composition). PW and TR also fail
  it at 3d, and TR at 30d.
- **The long-gap readout loses almost all of the taught gain by 180 days on every arm** (kept .007-.013). Semb &
  Ellis (1994) report 42-81% retained at 16-44 weeks. This miss is in the base, not in the rival forms: the gain is
  labile and decays with the trace's stability (median about 46 days).
- The being-taught share was .94 at 1d, .1 at 7d and 0 from 14d. So, as the plan disclosed, the moderator's Delta is
  unanswerable in the simulator.

**Targets** (fast world, N 500, 4 seeds; mean and seed SD; band from `targets.current()`):

| key | band | BASE | PW | TR | KCH |
|---|---|---|---|---|---|
| P13_summer_loss | .05-.35 | .340 (.032) | .201 (.040) | .268 (.033) | .339 (.038) |
| P1_gain | .02-.10 | .036 (.009) | .036 (.011) | .033 (.009) | .039 (.009) |
| P2_achievement | .58-.85 | .765 (.021) | .752 (.007) | .666 (.030) | .787 (.009) |
| P5_item_repeat | .02-.12 | .067 (.002) | .086 (.004) | .076 (.002) | .071 (.003) |
| IL1_d1 | .51-1.91 | .462 (.106) | .478 (.090) | .495 (.122) | .476 (.097) |
| IL1_d30 | no band in this tree | .357 | .331 | .323 | .354 |

**What the targets show:**
- No arm pushes an in-band target out of band.
- PW cuts summer loss from .34 to .20. TR lowers achievement from .77 to .67.
- IL1_d1 is below its band for BASE as well. IL1_d30 has no band in this tree, so it is shown and not judged.

## Band review

No band, target or check changes in this pull request. `DUR_FORM` is off by default, and the fast tier passes with
IDENTITY exact. The constants added to `constants.yaml` (`DUR_FORM`, `DUR_PW_C`, `DUR_PW_A`, `DUR_TR_PHI`,
`DUR_TR_TAU`, `DUR_TR_HX`) are inert at the default.

`KC_HALF`'s registry entry records the full-text read of Tatel & Ackerman (2025). It widens the judgement range to
[60, 400] days and keeps the value at 195 and the role as fitted.

## Disclosure

- The run code and the shared retention statistic are the programme's. They will be published with its research
  release.
- The corpus range is an aggregate of public corpora.
- Before the plan was committed, a crash test ran on seed 4 (preregistration section 4).
- No amendment: the verdicts were computed as section 7 states.
