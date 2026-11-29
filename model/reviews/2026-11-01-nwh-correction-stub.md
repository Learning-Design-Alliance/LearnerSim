# NW-h harness correction: "not behind at round 30 on K = 0" read against the rugged task's deficit (stub, committed alone)

Prompted by the right-reason audit, which was run the day the C4 veto blocked the value series; v8e5 and the
v8f screen each recorded an NW-h harm. Disclosed: those harms came from the check corrected here. Nothing below has
been computed at this commit.

**Source and registered row** (PREREGISTRATION l. 273; K2-h: Lazer & Friedman 2007, Derex & Boyd 2016): fully
connected copying is ahead at round 5 and behind at round 30 on a rugged (wicked) task, and **not behind at round 30 on
a K = 0 task**, where every network reaches the single optimum.

**Defect.** The check `NWh_flat_late >= 0` asks for an exact non-negative difference on a task where both networks
converge to the same optimum, so the difference is zero plus seed noise: base values −.0013 to .0008 over seeds 0–4
(the audit's reading of the committed files). Pass or fail is a coin flip, and so is any "harm".

**Correction (no constant).** "Not behind" is read relative to the effect the row is about: the K = 0 deficit at round
30 must be less than half the wicked task's: `NWh_flat_late > NWh_wicked_late / 2` (with `NWh_wicked_late < 0` already
required). The other two checks are unchanged. Rationale: the source's contrast is that the late deficit is specific
to rugged tasks; a K = 0 difference smaller than half the rugged one is not that deficit.

**Evidence (from stored keys; no run).** Recompute NW-h under the old and the new check for: the base (0–4), every
ablation (0–1), the v8e5 and v8f screen arms and the v8e5 test arms (23–27, spent), and report every change in
pass/fail, symmetric over arms. **Decision:** adopted iff a single combined blind review (PROCESS "Review scaled to
risk") finds the rule sourced and the evidence symmetric; prospective; earlier verdicts stand as recorded.
