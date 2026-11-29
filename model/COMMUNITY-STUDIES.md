# Studies the model would benefit from (for the research community)

Questions the whole-learner model cannot settle from open data, each with the study that would. These are not plans:
by PROCESS 27 the model carries each as a flagged uncertainty, and a new collection is considered only after
the model converges. A flag is not an end state (PLAYBOOK §12.0): each entry has a fix-queue row in
`a working note not in this repository` naming what else could settle it meanwhile (a target from open data, a discriminating
design on the simulator, or a measured advice spread). One paragraph each: research questions, inputs and outputs, population,
n needed, and why open data cannot answer it.

## Memory: how forgetting works between practice and a later return (4 Nov 2026)

**Questions.** After a skill is mastered and then not practised, does recall fall on a power curve with a floor set by
how much it was practised (the model's current form), on a curve with no floor, or on one where relearning is faster
the second time (storage vs retrieval strength)? Does a gap that spans the summer cost more than a term gap of the
same length (interference from new learning vs time alone)? **Inputs:** per-skill practice schedule (spread over 1-3
days vs 8+ days before mastery) and the gap before a check (1, 7, 28, 90 days in term; 90 across summer; 365),
randomised across skills within each learner. **Outputs:** one check item without feedback at the end of the gap, then
the answer shown and two fresh items (relearning speed), timestamped, with practice from other sources logged.
**Population:** learners aged 8-11 learning maths (adults on arbitrary material answer the mechanism, not the age).
**n:** with 24 skills each, about 600 learners separate the floor from no floor, about 3,900 separate time from
interference, and about 6,500 separate relearning savings (from 30 to 25,600 depending on an unsourced constant;
class clustering would raise it). One school year with no summer can answer all but the summer question.
**Why open data cannot:** no open corpus has controlled gaps; in EDM Cup and ASSISTments the separating contrasts reach
z of 2.5 or less, and only 72 learners span a summer (`traces/memory_discriminators.md`,
`a separate study`). Sizing: `traces/memory_design_sizing.py`.
Fuller notes: `reviews/2026-11-04-memory-study-design-proposal.md`.


## Latent versus mechanistic learner models (feasibility done 6 Nov 2026; full designs in a separate study)
Three studies the field could run on open logs, each shown feasible on rented CPUs for under a dollar at assist17's size: (1) a paired, time-aware neural comparator (DKT/AKT) beside mechanistic models on unassisted answers, calibrated on the rows it is scored on, as the latent ceiling a mechanistic model is measured against; (2) probing a neural model's hidden state for named mediators, which first needs a floor whose controls match exposure counts, schedule and day (ours failed: probes read exposure and schedule, not knowledge or memory); (3) a hybrid in which one mechanism is replaced by a learned, constrained link, read against a shuffled control, to ask what form the data support (on assist17 the forgetting link was a new-sitting step with no gap dose).
