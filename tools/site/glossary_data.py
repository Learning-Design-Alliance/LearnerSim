"""The glossary: (id, term, plain definition, technical note or None), grouped. Every [[id|text]] on a page links here."""
GROUPS = [
 ("The idea", [
  ("learning-simulator", "Learning simulator",
   "A computer model of learners, in which each way people learn (remembering, forgetting, getting discouraged, asking "
   "for help) follows a rule taken from research. Like a flight simulator, it lets people try designs safely before trying "
   "them for real; like a weather forecast, it combines many processes to predict what happens next.",
   "LearnerSim is a bottom-up, mechanistic simulator: every process is an explicit equation with sources and rivals, and "
   "the whole is judged by whether it reproduces the findings of research."),
  ("process-model", "Process model",
   "The model of one learning process, such as forgetting, spacing or self-concept: a rule written as an equation, with "
   "the research behind it and the other explanations that could replace it. LearnerSim 1.2.0 has 29.",
   "In the code a process model is called a mechanism. Each has one entry in a checked registry holding its claim, "
   "equation, sources, rivals, null, falsification signature, conditions and tests."),
  ("knowledge-component", "Knowledge component",
   "A unit of what is learned, such as one skill or a set of facts. Each simulated learner has a level on 48 of them, in "
   "six domains (subjects) of eight.",
   "Four domains are taught (mathematics, science, verbal, history); two are used only to test transfer. Components in "
   "different domains overlap through shared membership, and their growth is coupled."),
  ("layer", "Layer",
   "The part of the learner a process model describes: what they know; what they believe and value; their state that "
   "day; their traits, home and growth; how they act; how they are observed; and the estimate of what they know.",
   "Layers are a way of sorting the process models for readers; the model itself does not record them."),
  ("subsystem", "Subsystem",
   "A group of process models that work together to produce one kind of behavior and are tested together. This version has "
   "ten.", None),
  ("setting", "Setting",
   "A number in the model, such as how fast memory fades. Some come from published research, some are fitted to findings, "
   "and some are the modelers' best judgment.",
   "Each setting has one of four roles: sourced (a published value), fitted (calibrated to targets), judgment, or "
   "structural (it fixes the model's form or units). The <a href=\"progress.html#settings\">Progress page</a> counts "
   "them by role."),
  ("base", "Release base",
   "The model as a version releases it: its default settings and forms, the way it runs when nothing is changed.", None),
 ]),
 ("Judging the model", [
  ("target", "Target",
   "A research finding the model must reproduce, such as how much learners forget over a summer break from school. Version 1.2.0 "
   "is checked against 161: most are published, and the programme computed 27 from public datasets.",
   "Each target records its source, what the study measured, how the simulator's statistic maps onto it, the ages it "
   "applies to, a band, an evidence grade for each clause, and a role set before any fit (tuned, held out or diagnostic)."),
  ("band", "Band",
   "The range of values within which the model counts as reproducing a finding. It is taken from the research itself, "
   "usually the study's own margin of uncertainty, and set before the model's answer is looked at.",
   "Usually the source's 95% confidence interval, sometimes restated for the simulated ages or widened where the source "
   "is weak; one-sided where the source establishes only a direction."),
  ("tuned-target", "Tuned target",
   "A finding used to adjust the model's settings. Matching it is expected, so it is weak evidence.", None),
  ("held-out", "Held-out finding",
   "A finding the model never saw while it was being tuned. Only these can really test the model, the way a student is "
   "tested on questions they have not practiced.",
   "The registry pinned with version 1.2.0 holds 45 held-out targets. Their clauses and bands are kept outside the "
   "public repository, so that no choice that shapes the model can depend on them."),
  ("evidence-grade", "Evidence grade",
   "How firmly a source supports a finding: firm, soft, hazy, or contested (the evidence disagrees with itself).",
   "Each clause of a target is graded from the source alone, by two AI graders from different model families, blind to "
   "the model's output, and reconciled by a fixed rule. No human reference sample has been graded."),
  ("calibration", "Calibration",
   "Adjusting the model's settings until it reproduces the findings it is tuned to, like tuning an instrument against a "
   "reference note.",
   "This version is calibrated jointly, against the tuned targets only, by a rule written before any run; every target is "
   "read after every change, and moving one out of its band counts as harm."),
  ("history-matching", "History matching",
   "A way of calibrating that, instead of picking one best setting, rules out the settings that cannot reproduce the "
   "evidence and keeps all the rest.",
   "A setting is ruled out when its implausibility (the distance from a finding, divided by the combined uncertainty of "
   "the finding, the model's structural error and the emulator) exceeds 3 (Vernon, Goldstein &amp; Bower, 2010)."),
  ("emulator", "Emulator",
   "A fast statistical stand-in for the slow simulator, fitted to a set of its runs, that predicts what it would output "
   "and how sure that prediction is.",
   "This version uses Gaussian processes (Kennedy &amp; O'Hagan, 2001)."),
  ("seed", "Seed",
   "The number that starts the simulator's random draws. The same settings with the same seed always give the same "
   "result; different seeds show how much a result varies by chance.",
   "A spent seed is one whose runs have already been seen during development, so a result on it cannot test the model. "
   "Seeds kept for registered tests are never used for calibration."),
  ("detection-floor", "Detection floor",
   "A check that a test can see what it is looking for: a known effect is planted in made-up data shaped like the real "
   "data, and the test must find it, and find nothing where nothing was planted. A test that fails this is not read.",
   None),
  ("registered", "Registered in advance",
   "Writing down a test's data, measure, threshold and verdict before any result exists, so the result cannot be "
   "explained away afterward.", None),
  ("known-answer", "Known answer",
   "A comparison of two teaching designs whose real result research has established, run through the model to see "
   "whether it gives the published answer.", None),
  ("effect-size", "Effect size (g)",
   "How big a difference is, in a common unit: the difference between two groups' average scores divided by how spread "
   "out the scores are (their standard deviation). Because it is measured in that common unit, a difference in one study "
   "can be compared with a difference in another; zero means no difference, and the larger g is, the bigger the gap.",
   "The simulator's g is a standardized mean difference without Hedges' small-sample correction; published sizes are "
   "Cohen's d or Hedges' g."),
 ]),
 ("Rival explanations and comparisons", [
  ("rival", "Rival explanation",
   "Another way the same learning process might work, which could explain the same evidence. Each process model records "
   "its rivals, and the prediction that would tell each one apart.",
   "A rival is screened on paper (can the two forms produce the same data?), on public data (a registered test), or in "
   "the simulator (built as a switch and run against the same targets)."),
  ("null-model", "Null model",
   "The simplest rival: the process switched off entirely.", None),
  ("switch", "Switch",
   "An on-off setting that adds or removes one process or rival form, so its effect can be seen alone.",
   "A new process joins behind a switch that is off by default, and the output with it off must be identical to the "
   "output before it was added."),
  ("ablation", "Ablation",
   "Running the model with one process switched off, to see what changes.", None),
  ("fingerprint", "Fingerprint",
   "The findings that clearly move when one process model is switched off. A process model with no fingerprint cannot "
   "be checked against findings, because removing it changes nothing they can see.", None),
  ("ensemble", "World ensemble",
   "Running the model in every version that the evidence has not ruled out, the way weather forecasters run many "
   "forecasts, and trusting advice only where all of them agree.",
   "Each combination of kept rival forms is a configuration; this version has three rival forms, so eight configurations, "
   "each history-matched on its own. Advice is judged without weights."),
  ("design-advice", "Design comparison",
   "Two ways of teaching given to the same simulated learners, to see which one the model predicts will come out ahead. "
   "It is a prediction to test with real learners, not advice; guidance on teaching designs is in the learning-design "
   "wiki.", None),
 ]),
 ("Learning research", [
  ("retrieval-practice", "Retrieval practice",
   "Learning by recalling something from memory, such as answering a quiz question, rather than rereading it.", None),
  ("spacing", "Spacing",
   "Spreading practice over several days or weeks rather than doing it all at once (massed practice).", None),
  ("interleaving", "Interleaving",
   "Mixing different kinds of problems in one practice session, rather than practicing one kind at a time (blocked "
   "practice).", None),
  ("worked-examples", "Worked example",
   "A problem shown fully solved, step by step, for the learner to study before or instead of solving one themselves.",
   None),
  ("expertise-reversal", "Expertise reversal",
   "Support that helps beginners, such as worked examples, helping more knowledgeable learners less or even hindering "
   "them.", None),
  ("misconception", "Misconception",
   "A wrong idea that competes with the right one, such as thinking a longer decimal is always larger.", None),
  ("self-concept", "Self-concept",
   "What a learner believes about their own ability in a subject.", None),
  ("gaming", "Gaming the system",
   "Getting through a tutoring program without learning, for example by clicking through hints or guessing quickly.",
   None),
 ]),
 ("Knowing what a learner knows", [
  ("knowledge-tracing", "Knowledge tracing",
   "Estimating what a learner knows from their record of right and wrong answers, updating the estimate after each one.",
   None),
  ("e3", "E3",
   "LearnerSim's estimator of what a learner knows: its knowledge-tracing model. It reads only what a practice platform "
   "records, never the simulator's hidden state.",
   "A one-factor state per learner and knowledge component, a four-parameter logistic item model, an assumed-density "
   "filter, a discount of old evidence and a term for the drop after a break."),
  ("mastery-claim", "Mastery claim",
   "A statement that a learner has mastered a stated set of tasks, in a stated context, over a stated time horizon, "
   "issued when the estimator is sure enough.",
   "The claim names the tasks and their weights, the context, the horizon, a cut on the domain score and an issuing "
   "threshold τ; see <a href=\"proofs.html\">What is proved</a>."),
  ("posterior-mass", "Posterior mass",
   "The estimator's probability, after reading a learner's answers, that something is true of them, such as their "
   "domain score being at or above the cut.",
   "LearnerSim's estimator keeps a probability distribution over each learner's state; the mass of an event is the "
   "share of that distribution inside it."),
  ("claim-precision", "Precision of a claim",
   "Of the learners a claim was issued to, the share for whom it was true.", None),
  ("flight", "Test flight",
   "A prediction registered in advance and scored once on real data that no part of the model has been tuned to, named "
   "after an aircraft's test flights.",
   "Its pipeline is rehearsed on spent data, its detection floors run, its code checksummed by an independent agent, and "
   "its outputs sealed until the scorer opens them once."),
  ("auc", "AUC",
   "A score for how well a model ranks answers: the chance that it gives a randomly chosen right answer a higher "
   "predicted chance than a randomly chosen wrong one. 0.5 is guessing; 1 is perfect.",
   "The area under the receiver operating characteristic curve (Hanley &amp; McNeil, 1982)."),
  ("retention-t", "T, the unpredicted drop after a break",
   "How much worse learners did on their first answers after a break of a day or more than a model expected, compared "
   "with their answers within the same sitting. Zero means the model expected the drop correctly.",
   "Below zero means the model expected learners to do better after the break than they did. Intervals resample "
   "learners."),
  ("calibration-error", "Calibration error",
   "How far a model's predicted chances are from what happens: if it says 70% for a set of answers, about 70% should be "
   "right. Zero is perfect.", None),
  ("best-lr", "Best-LR",
   "A well-known logistic model for predicting a learner's next answer from the item, the skill and their past successes "
   "and failures. It matched or beat deep-learning models in a comparison across datasets (Gervet et al., 2020).", None),
  ("irt", "IRT (item response theory)",
   "A standard testing model that predicts each answer from a learner's fixed ability and the item's difficulty.", None),
 ]),
 ("How certain a part is", [
  ("certainty-level", "Certainty level",
   "How far a process model has been checked, on a ladder from stated with a source, through rivals named, code checked, "
   "settings fitted and told apart from rivals, to tested on new data and on a second dataset. Each level needs the ones "
   "below it.",
   "The repository calls the levels rungs: none, C0 stated, C1 specified, C2 verified, C3 calibrated, C4 discriminated, "
   "C5 tested, C6 robust. See the <a href=\"progress.html#process-models\">Progress page</a>."),
 ]),
]
IDS = {t[0] for g in GROUPS for t in g[1]}
