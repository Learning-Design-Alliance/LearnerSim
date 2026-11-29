# NW-i band: blind target review (2026-11-04)

Reviewer: Claude (subagent), blind. I did not open `out/`, STATUS, QUEUE, PREREGISTRATION, TRIAGE-LOG,
any other file in `reviews/`, any FAILING-TRIAGE file, or anything under a private research folder of the programme. I read
only the target code (`open_tasks.py` `raters_needed` and `run`, `patterns.py` band and NW-i condition)
and the sources: K2 §11.2, §12.1–12.3 and row K2-i, C-task §1.8–1.12, and K54 §2.

**Target.** `NWi_wicked` in (2, 4) **and** `NWi_structured < NWi_wicked`. The statistic is `4·MS_e/var_p`
from a learners × 10 raters matrix on one task: one facet, crossed, **relative** G (the rater means are
taken out of the residual, so rater leniency is not error), Spearman–Brown to .80. It is continuous.

## 1. What the sources support

The Spearman–Brown inversion for G = .80 from single-rater reliability ρ is n = 4(1 − ρ)/ρ.

| Source | Raters | Read | ρ (1 rater) | n for .80 |
|---|---|---|---|---|
| Hass, Rivera & Silvia 2018, alternative uses, relative, per item (derived in K54) | 3 MTurk laypeople, 1–5 scale | FULL | .746 | 4(.254)/.746 = **1.36** |
| same, consequences | same | FULL | .601 | 4(.399)/.601 = **2.66** |
| same, absolute (rater leniency as error); not what the model computes | same | FULL | .500 / .251 | 4.0 / 11.9 |
| Silvia et al. 2008, abstract: "dependable scores with only 2 or 3 raters" | trained judges (student raters, per K2) | ABS | not given | **2–3** (criterion unstated: Eρ² or Φ, .80 or not) |
| Silvia 2008 snippets ".84 with two raters", ".81 with three" | — | unverified, K54 forbids use | (.72, .59) | (1.5, 2.8) — shown only as a consistency check |

So the sourced range for the model's statistic (relative, per item, rater facet only) is about
**1.4 to 2.7**, with the 2008 abstract's 2–3 consistent with it. No source is teachers rating classroom
work. None is an open *design* problem: every number is a divergent-thinking prompt (unusual uses,
consequences, instances). The model's wicked task is a 10-choice, 3-goal NK product rated by raters who
weight the goals differently (Dirichlet α = 2), i.e. its rater disagreement is person × rater (criterion
weighting), whereas in Hass et al. person × rater is only 1–3% of variance and leniency dominates. The
model's mechanism is closer to K2 §12.3 (Aroyo & Welty: disagreement as a property of the item) and
C-task §1.11 (Scullen et al.: idiosyncratic rater effects 53–62% in workplace ratings, which would put n
far above 4). Those pull in opposite directions and neither gives a raters-needed number for this task type.

**Current band (2, 4).** The lower edge excludes the best-measured case (alternative uses, 1.36); the
upper edge 4 is supported only by the absolute coefficient, which the model does not compute. K2-i itself
says "2–3", and the 4 was added as slack with no source.

## 2. Structured < wicked

**Not sourced as a number.** No source reports raters needed on a well-structured task. What exists is
mechanism: Jonassen 2000 / Shin et al. 2003 (structuredness is a separate task dimension, ABS),
Jonsson & Svingby 2007 (rubrics raise agreement, CAUTION), Aroyo & Welty 2015 (several reasonable answers
produce rater spread). Within Hass et al. the more open consequences task needs more raters than
alternative uses (2.66 vs 1.36), a weak, two-task, same-family hint in the right direction. Note also that
in the code the structured condition (G = 1, every rater weight 1) leaves only `RATER_SD` noise between
raters, so the inequality is close to built in: it tests plumbing, not the simulator.

## 3. Verdict

**RE-STATE to (1.0, 3.0)**, with the contrast `NWi_structured < NWi_wicked` kept as a direction check
and labelled mechanism-sourced (built in by construction), not as evidence.

Reasoning: (1.0, 3.0) covers the two derived values (1.36, 2.66) and the 2008 abstract's 2–3 without
inventing slack above them. It is still a stretch target: every source is a divergent-thinking prompt,
the raters are laypeople (2018) or trained judges whose components are unread (2008), and the model's
rater disagreement is criterion weighting, which the sources show to be small. If the maintainer judges
that mismatch too large (an NK design product is not an unusual-uses prompt), the fallback is
**REPORT-ONLY**, not the current (2, 4). Closing the gap needs Silvia et al. 2008's G-study tables, or any
G-study of rubric-scored open design products with a structured comparison task.
