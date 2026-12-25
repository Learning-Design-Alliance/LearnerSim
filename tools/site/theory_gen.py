"""The theory page body: the theory of learning, one entry per process model, grouped by layer."""
import pathlib, re, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
HERE = pathlib.Path(__file__).parent

def D(doi):
    return f'<a href="https://doi.org/{doi}">doi:{doi}</a>'

def C(text, doi=None, url=None):
    if doi:
        return f'{text} ({D(doi)})'
    if url:
        return f'{text} (<a href="{url}">link</a>)'
    return text

LAYERS = [
 ("knowledge", "Knowledge",
  "What the learner knows: how it grows, how it is forgotten, how it combines into larger units, and how it is "
  "misapplied.", [
  dict(id="coupling", name="Coupling between knowledge components",
   claim="Knowledge components support one another's growth. A learner's level on one component raises the limit toward "
         "which related components grow, more strongly within a domain. This is the mutualism account of why abilities "
         "correlate: achievement correlates across components and subjects without any single general ability behind it. "
         "It also predicts that a lasting difference in one domain raises later growth in the others, at lags of about a "
         "year. The entry does not claim quick transfer to an untaught neighboring skill within a term: the sources tie "
         "that kind of transfer to elements the two skills share, which is a rival's mechanism.",
   research=[C("van der Maas et al. (2006), the mutualism model of general intelligence", "10.1037/0033-295X.113.4.842"),
             C("Kievit et al. (2017), mutualism between vocabulary and reasoning in adolescents and young adults", "10.1177/0956797617710785")],
   rivals=["<b>No growth of its own.</b> The general level does not grow by itself; only teaching and practice move it.",
           "<b>Directed.</b> Prerequisites gate a dependent skill's growth, and the dependent does not feed back.",
           "<b>Signed.</b> Some coupling is negative: confusion between similar skills, misconceptions that spread to a neighbor, and practice on one skill taking time from another.",
           "<b>Conjunctive.</b> A skill grows only when all of its prerequisites are present, not by the sum of their contributions.",
           "<b>Common cause.</b> One learner factor raises growth everywhere, with no influence between skills: the one-ability reading of the correlations (Spearman, 1904).",
           "<b>Shared opportunity.</b> Skills move together because they share inputs: the same class, teacher, home, time and curriculum calendar.",
           "<b>Overlap.</b> Skills share elements, so training one moves another by the share of elements they have in common (Thomson's account).",
           "<b>Motivation.</b> Success on one skill raises self-concept, value or effort, and that raises practice and gains elsewhere.",
           "<b>Measurement overlap.</b> Tests sample shared components, so scores correlate and transfer appears with no change in what is known."],
   open="Its settings are judgment, and correlations measured at one time cannot separate coupling from a common cause, "
        "since both produce the same pattern. Only growth within learners over time, or randomized practice, can. Version "
        "1.2.0 shows the same for logs: in a small stated world, a log read one step apart cannot tell a factor common to "
        "two domains from one domain spilling over into the other, while a log read two steps apart can (proved in "
        "Lean). A study that could separate them on real learners has been designed for others to run, and has not been "
        "run."),
  dict(id="memory-forgetting", name="Forgetting",
   claim="What a learner has gained on a knowledge component fades while it is not used, quickly at first and then more "
         "slowly. In the theory it fades down to a floor that is kept for a very long time, and how high that floor sits "
         "depends on how many sessions the knowledge was practiced in and how they were spaced. A failed attempt followed "
         "by the answer does not shorten the memory. This version of the simulator does not yet do all of that. Its floor "
         "is a fixed share of the highest level reached, or the starting level if that is higher. It also has a second "
         "process, on by default, that fades a short-lived part of what was learned toward the starting level, and the "
         "floor does not hold that one back.",
   research=["Bahrick and Phelps (1987) and Bahrick et al. (1993), on knowledge retained for decades after study (the permanent store, or permastore)",
             "Tatel and Ackerman (2025), a meta-analysis of skill loss while unused",
             "Wixted and Ebbesen (1991) and Rubin and Wenzel (1996), on the shape of forgetting curves"],
   rivals=["<b>A power law with no floor.</b> One forgetting curve with no lasting floor (Wixted &amp; Ebbesen, 1991): what looks like a permanent store is the curve's long tail.",
           "<b>Storage and retrieval strength.</b> Bjork's new theory of disuse: retrieval strength decays while storage strength does not, and storage strength speeds relearning even after the knowledge seems lost.",
           "<b>Interference.</b> Forgetting is driven by new learning in the interval (Wixted, 2004), not by time passing.",
           "<b>A forgetting trait.</b> Each learner has a stable forgetting rate for each kind of material (Sense et al., 2016)."],
   open="The specified form of the floor is not yet built into the simulator. The sources are mostly studies of adults; "
        "for school ages there are only data on summer loss. The rival forms of memory were not separable on open data. On "
        "version 1.2.0's base the fall in accuracy after a long gap lies above its band, by .023."),
  dict(id="spacing", name="Spacing",
   claim="When a learner retrieves a knowledge component on a new day, its memory lasts longer afterward, and more so the "
         "less was retained at that moment: a harder successful retrieval builds more durable memory. A failed retrieval "
         "shortens it.",
   research=[C("Cepeda et al. (2008), the gap between study sessions that gives the best retention", "10.1111/j.1467-9280.2008.02209.x"),
             C("Pyc and Rawson (2009), the retrieval effort hypothesis", "10.1016/j.jml.2009.01.004"),
             "the open-source FSRS spaced-repetition scheduler, whose rule for how memory stability grows has the same direction",
             C("Rohrer and Taylor (2007), spaced practice in mathematics; one of this version's designs with a published answer", "10.1007/s11251-007-9015-8")],
   rivals=["<b>The gap alone.</b> How much longer the memory lasts depends only on the gap since the last practice (Cepeda et al., 2008), not on how much was retained.",
           "<b>A failure followed by the answer is a study.</b> A failed retrieval, once the answer is shown, lengthens the memory or leaves it unchanged, as several models of memory hold."],
   open="This is where the model falls furthest short of the research. The benefit of spacing is well established; "
        "the simulator reproduces its direction but predicts a far smaller benefit: [[effect-size|g]]&nbsp;=&nbsp;+0.036 "
        "[+0.018, +0.054] on version 1.2.0's base, against a published range of 0.4 to 1.5. On simulated adults built to "
        "match the college students of the source, the advantage at one week is +0.006 to +0.024, against the source's "
        ".617, and adults taught to the source's accuracy on the first problems still show almost none of it, so the "
        "cause of the miss is not shown. No setting of the model's mapping from practice to memory reaches the "
        "published size, so what needs work is the form of the model's memory account, not its settings. "
        "The sources are mostly laboratory studies of adults and flashcard users, and none read sizes the effect at the "
        "simulated ages. The code still needs a check against a case computed by hand."),
  dict(id="item-memory", name="Memory for individual items",
   claim="Besides a learner's level on a knowledge component, each item they have practiced leaves its own memory: a short "
         "boost that fades over days, and a more durable trace built by effortful, successful retrieval. This version adds a "
         "clock within the school day, a form in which a night's sleep acts on memory, and a rule for items repeated on the "
         "same day.",
   research=["the FSRS spaced-repetition scheduler's account of memory stability and retrievability",
             C("Pyc and Rawson (2009)", "10.1016/j.jml.2009.01.004"),
             C("the size and duration of the short boost were derived from public practice logs from a Chinese primary mathematics platform (XES3G5M; Liu et al., 2023)", "10.52202/075280-1429")],
   rivals=["<b>No item memory.</b> Answers depend only on the knowledge component's level; individual items leave no trace. This is one of the three rival forms carried through version 1.0.0's world ensemble.",
           "<b>A cascade of traces.</b> Memory is held in several traces that decay at different rates.",
           "<b>A persistent recall state</b> for each item, in place of the two traces."],
   open="The short boost fades more slowly in the simulator than in the corpus it was sized on. Durable memory for single "
        "items at school age lies outside the evidence: the sources for it are studies of adults. The code needs checks of "
        "its two memory rules against cases computed by hand. Sleep protecting memory against later learning is not "
        "modeled: the form that adds it was scored improbable, in line with two replications that found no protection "
        f"({C('Bailes et al., 2020', '10.1371/journal.pone.0220419')}; {C('Pöhlchen et al., 2021', '10.1111/jsr.13042')})."),
  dict(id="lesson-attachment", name="Lessons attach to prior knowledge",
   claim="A lesson teaches more when related knowledge is already in place, and what it teaches is kept with a chance that "
         "rises with how strongly it attaches to that knowledge. Knowledge anchored this way is forgotten more slowly.",
   research=["Ausubel's account of new learning anchored in existing knowledge",
             C("Stern (2017), intelligence as what sets how fast expertise is gained", "10.1038/s41539-016-0003-0"),
             C("Simonsmeier et al. (2022), a meta-analysis of prior knowledge and learning, which the model is judged against", "10.1080/00461520.2021.1939700")],
   rivals=["<b>A curriculum ceiling.</b> A lesson's gain is capped by how far the curriculum goes, with no role for preparation.",
           "<b>Rate only.</b> The learner's learning rate alone carries every effect of prior level."],
   open="An early version of the model with no way for prior knowledge to help a new lesson could not reproduce the link "
        "between prior attainment and later gain, which is why this process exists. It now overshoots: the correlation "
        "between prior knowledge and the gain from a lesson reads above the interval Simonsmeier et al. (2022) report. On "
        "simulated adults who know the prerequisites, a lesson form adopted in the programme's studies, outside "
        "LearnerSim, raises accuracy on the first problems after a lesson by +0.093 [+0.046, +0.139] over the release "
        "lesson; changing the base needs a review of its bands and a refit. The code needs checks against cases computed "
        "by hand."),
  dict(id="chunking", name="Chunking",
   claim="When a learner knows the knowledge components a task binds together and has practiced them together, they can "
         "discover a chunked way of doing the task, which then takes over. A chunked task poses one automated element "
         "instead of several, which lightens the load on working memory.",
   research=[C("Chase and Simon (1973), chess masters' memory for positions", "10.1016/0010-0285(73)90004-2"),
             C("Chi, Feltovich and Glaser (1981), how experts and novices categorize physics problems", "10.1207/s15516709cog0502_2"),
             C("Gobet et al. (2001), chunking mechanisms in human learning", "10.1016/S1364-6613(00)01662-4")],
   rivals=["<b>A relational state.</b> The relation among components is itself a learnable state, rather than a discrete chunk that appears.",
           "<b>No chunks.</b> Components never fuse."],
   open="Chunking is well documented, but the rule for when a chunk is discovered and how it takes over has no source. Its "
        "specification did not pass the review by a second model family after three revisions. A registered test on "
        "response times in public tutor logs could not be read, because its detection floor failed: the test could not "
        "reliably find a known effect planted in synthetic data."),
  dict(id="transfer-span", name="Transfer and noticing",
   claim="Outside the context in which something was taught, a learner must first notice that it applies. The reach of "
         "that noticing widens with success at a distance from the taught context, and with comparing cases or inventing "
         "a method for contrasting cases.",
   research=["Gentner and colleagues on comparing cases",
             "Schwartz and colleagues on invention with contrasting cases (Schwartz &amp; Martin, 2004)"],
   rivals=["<b>Transfer-appropriate processing.</b> What transfers depends on the match between how something was learned and how it is tested.",
           "<b>No barrier.</b> Knowledge applies wherever it is relevant.",
           "<b>Preparation for future learning</b> (Bransford &amp; Schwartz, 1999). Invention prepares a learner to learn from a resource when they meet a new problem, without widening what they can do unaided."],
   open="Seven of its settings are judgment, and its targets come from studies of older learners and are read only for "
        "direction."),
  dict(id="discrimination", name="Telling similar problems apart",
   claim="When an item does not announce which knowledge component it needs, a learner may choose a similar neighbor and "
         "answer wrong. The ability to tell neighbors apart grows when the learner has to make that choice, which is one "
         "account of why mixing problem types (interleaving) helps.",
   research=[C("Taylor and Rohrer (2010), interleaved mathematics practice in fourth grade", "10.1002/acp.1598"),
             "Rohrer (2012) and Rohrer et al. (2014), on interleaved mathematics practice",
             C("Brunmair and Richter (2019), a meta-analysis of interleaved learning and its moderators", "10.1037/bul0000209")],
   rivals=["<b>Spacing only.</b> Interleaving helps only because it spaces practice, not because learners learn to tell problem types apart. A form of this, in which learners do not improve at telling types apart, is one of the three rivals carried through version 1.0.0's world ensemble.",
           "<b>No confusion</b> between neighbors.",
           "<b>Recency intrusion.</b> The most recently practiced procedure intrudes for a while and the intrusion fades with delay; no discrimination skill is learned."],
   open="The benefit of interleaving is well established; the simulator reproduces its direction but predicts a far "
        "smaller benefit. On version 1.2.0's base it gives the published direction, and its advantage on the first test lies "
        "just below its band, by .005. Interleaving categories learned through words, where blocked practice wins in the meta-analysis, "
        "cannot be expressed in this version, because its memory for facts does not read the order in which items are "
        "practiced. The code needs a check against a case computed by hand."),
  dict(id="misconceptions", name="Misconceptions and conceptual change",
   claim="Intuitive fragments of knowledge, cued by the situation, answer trap items when they win out over the correct "
         "idea. Correction after an error, teaching and texts that refute the misconception strengthen the correct idea's "
         "hold in that context, rather than erasing the wrong one.",
   research=["diSessa, Gillespie and Esterly (2004), knowledge in pieces",
             "Potvin et al. (2015), conceptual change as the correct idea coming to prevail",
             "Butterfield and Metcalfe (2001), errors made with high confidence being corrected more readily"],
   rivals=["<b>A coherent theory.</b> One underlying presupposition per learner and domain sets all their intuitive answers together (Vosniadou; Chi).",
           "<b>A coherent rule.</b> In bounded procedural mathematics, learners hold a rule they apply consistently, such as a wrong rule for comparing decimals, and change by switching rules.",
           "<b>No misconceptions.</b> Errors on trap items are slips, guesses and elimination."],
   open="Direct tests favor fragments for conceptual knowledge of the natural world and coherent rules for bounded "
        "procedural tasks, so for school mathematics the fragment form is an extrapolation. The code needs a check against a case "
        "computed by hand."),
  dict(id="known-state", name="Knowing, but for a slip",
   claim="Once a knowledge component is automated, the learner is in a known state and answers right except for an "
         "occasional slip.",
   research=[C("Corbett and Anderson (1995), knowledge tracing with guess and slip", "10.1007/BF01099821")],
   rivals=["<b>No known state.</b> A single logistic curve gives every response. This is one of the three rival forms carried through version 1.0.0's world ensemble.",
           "<b>A slip for each skill</b>, fitted separately.",
           "<b>A slip for each learner.</b> Some learners slip more than others, persistently."],
   open="The sources are studies of older learners: middle-school fractions and a university programming tutor. The code "
        "needs checks against cases computed by hand."),
  dict(id="response-and-within-task-learning", name="Answering, and learning within an attempt",
   claim="Each attempt produces one response from the learner's levels on the knowledge components the task needs, "
         "combined partly like a chain limited by its weakest link and partly like an average, together with the item's "
         "difficulty, a lasting learner-by-item effect, overload and effort. Each attempt also teaches a little, scaled by "
         "effort and reduced by overload, with a fixed share of the gain after a failure.",
   research=[C("Cen, Koedinger and Junker (2008), additive and conjunctive factor models", "10.1007/978-3-540-69132-7_111"),
             C("Pavlik, Cen and Koedinger (2009), performance factors analysis", "10.3233/978-1-60750-028-5-531"),
             "Almond et al. (2001), on conjunctive and compensatory rules for combining skills"],
   rivals=["<b>One learning rate.</b> Every learner learns at the same rate.",
           "<b>A rule for each task.</b> Each task combines its components in its own way: the weakest for essential steps, an average or the best for alternatives.",
           "<b>Steps and repairs.</b> An attempt is a sequence of steps with impasses and repairs, and a failed attempt can teach more than a fluent success (productive failure, Kapur; impasse-driven learning, VanLehn)."],
   open="Every term names a published source, the first level of certainty. The second needs a stated result that would "
        "count against it, such as a gain per attempt outside the sourced range, and that is not yet written. One rule for combining components serves every task, "
        "and the weight in it is a judgment. Because a lesson adds a gain that does not grow with a learner's level, while "
        "ability is read on the logarithm of the level, cohorts that start apart end a school year much closer together "
        "on what they were taught: this version does not support comparisons of the average levels of cohorts, schools or "
        "groups."),
  dict(id="task-class-rich-tasks", name="Rich tasks",
   claim="A score on a rich task, such as a performance assessment, reflects the knowledge components it needs, the "
         "learner's familiarity with its setting, their knowledge of that class of task, overload, their state that day "
         "and the rater. A learner's fit to a particular task varies from one sitting to the next.",
   research=[C("Shavelson, Baxter and Gao (1993), sampling variability of performance assessments", "10.1111/j.1745-3984.1993.tb00424.x"),
             C("Shavelson, Ruiz-Primo and Wiley (1999)", "10.1111/j.1745-3984.1999.tb00546.x"),
             C("Ruiz-Primo, Baxter and Shavelson (1993), the stability of performance assessments", "10.1111/j.1745-3984.1993.tb00421.x")],
   rivals=["<b>Exposure.</b> Learners differ in how much they have met each class of task.",
           "<b>No task-class knowledge.</b>",
           "<b>Instability across occasions.</b> Much of what looks like a stable learner-by-task effect changes between sittings. This was absorbed into the default form."],
   open="The school-age evidence comes from a few generalizability studies. The code needs a check of the rich-task score "
        "against a case computed by hand."),
  dict(id="summer-break", name="The summer break",
   claim="Between school years comes a break with no school input, during which knowledge decays.",
   research=["Cooper et al. (1996), von Hippel et al. (2018) and Workman et al. (2023), on summer learning loss"],
   rivals=["<b>Summer use.</b> Some children use mathematics out of school over the summer, more in some homes than others.",
           "<b>A measurement artifact.</b> Apparent summer loss comes from test dates and scaling."],
   open="Its only target is the one its settings were fitted to, so it needs a target it was not tuned to. Data that "
        "would test it directly: a summer break with dated tests before and after it."),
 ]),
 ("beliefs", "Beliefs and value",
  "What the learner believes about their own ability, how much they value a subject, whether they feel they belong, "
  "and how they explain success and failure.", [
  dict(id="self-concept-comparison", name="Self-concept by comparison",
   claim="Each week a learner's self-concept in a domain follows their standing in their class and their cohort, and falls "
         "when their other subjects go better. So self-concepts in different subjects correlate weakly even though "
         "achievement in those subjects correlates strongly.",
   research=[C("Möller et al. (2009), a meta-analysis of the internal/external frame of reference model", "10.3102/0034654309337522"),
             "Möller and Marsh (2013), dimensional comparison theory",
             "Marsh and colleagues on the big-fish-little-pond effect: the same learner feels less able in a stronger class"],
   rivals=["<b>Individual differences.</b> Learners differ in whether and how strongly they compare.",
           "<b>Personal similarity.</b> Each learner has their own sense of which subjects are alike, and contrasts only across subjects they see as unlike (Helm et al., 2016).",
           "<b>A general anchor.</b> A stable general academic self-concept pulls every subject's self-concept toward it.",
           "<b>Feedback.</b> Self-concept follows grades and what teachers and parents say, not the learner's own comparisons.",
           "<b>A general factor plus noise</b>, with no comparison at all: the null.",
           "<b>A statistical artifact.</b> Negative paths between subjects arise from analyzing highly correlated achievements together (Arens &amp; Preckel, 2018).",
           "<b>Comparison develops with age</b> through the primary years."],
   open="Several of the findings it was meant to fit have evidence that disagrees with itself (it was graded contested), "
        "so they are reported and not scored: among them the correlation of mathematics self-concept with achievement at "
        "about age 10, and prior self-concept predicting later self-concept beyond achievement. Which subjects a child of "
        "these ages treats as near or far has no source. The code needs a check of the weekly update's resting point."),
  dict(id="value-achievement", name="Valuing mathematics",
   claim="How much a learner values a subject (in this version, mathematics) takes a direct input from their achievement, and the weight of that input "
         "rises with age, so that liking the subject and doing well in it move together and draw closer over the primary "
         "years.",
   research=[C("Garon-Carrier et al. (2016), intrinsic motivation and achievement in mathematics in elementary school", "10.1111/cdev.12458"),
             C("the TIMSS 2023 Longitudinal study of Grades 4 and 5, the second source for the target's band", "10.58150/iea_timss_2023_longitudinal_g5_data_edition_1"),
             C("Scherrer and Preckel (2019), the decline of motivation across the school career", "10.3102/0034654318819127")],
   rivals=["<b>Slow consolidation.</b> Value absorbs information about competence over a school year, not week by week.",
           "<b>Change against oneself.</b> Value follows a learner's change in accuracy against their own baseline.",
           "<b>Through self-concept.</b> The input is constant, self-concept grows more realistic with age, and value follows self-concept.",
           "<b>Reliability.</b> The link is constant, and the apparent rise with age comes from measures growing more reliable."],
   open="No setting of the form or of its rivals met its targets in three rounds of fitting. On version 1.2.0's "
        "base, after a corrected setting of the value stack (LearnerSim decision D0076), the correlation between valuing "
        "mathematics and the earlier test score reads +.278, just above its band's upper edge of .271 "
        f"({C('Garon-Carrier et al., 2016', '10.1111/cdev.12458')})."),
  dict(id="belonging-identity", name="Belonging and identity",
   claim="A learner's sense of belonging is what the setting affords, combined with their own appraisal of their place in "
         "it. The appraisal moves with teacher support, peers and recognition, and is lowered by exposure to stereotypes "
         "when standing is low. Identity with a subject follows belonging and standing, and a learner's agency draws more "
         "support from the teacher.",
   research=["Walton and Cohen (2007) and Walton et al. (2023), on belonging",
             "Good, Rattan and Dweck (2012), on sense of belonging in mathematics",
             "Reeve (2013), on agentic engagement"],
   rivals=["<b>Standing only.</b> Belonging is simply standing in class.",
           "<b>No belonging effects.</b>",
           "<b>Additive.</b> Appraisal and affordance add rather than combine.",
           "<b>Smaller, broader, or other links to agency.</b> Agentic engagement's link to mastery goals is smaller than the default assumes, is not specific to mastery goals, or is driven by interest (Hulleman et al., 2010), by efficacy, or by the teacher's support for autonomy."],
   open="The sources are studies of secondary-school and college students in the United States. Testing it needs practice "
        "logs of children aged 8 to 11 with belonging measured beside standing. The code needs checks against cases "
        "computed by hand."),
  dict(id="attribution-persistence", name="Explaining success and failure, and persisting",
   claim="Learners explain outcomes by ability, effort or outside causes, with a self-serving bias: success is credited "
         "to oneself more readily than failure. Putting failure down to ability lowers self-concept and effort. Runs of "
         "errors lead to quitting.",
   research=["Weiner's attribution theory; Mezulis et al. (2004), a meta-analysis of the self-serving bias",
             "Diener and Dweck (1978), mastery and helpless responses to failure in children",
             C("Johansson et al. (2024), runs of errors and quitting (a preprint)", "10.31234/osf.io/6tduv")],
   rivals=["<b>Content.</b> Learners quit because of the content in front of them, not mainly their explanations of failure.",
           "<b>Mindset through attributions.</b> A growth or fixed mindset acts by changing how failure is explained.",
           "<b>Mindset acting directly</b> on goals, effort beliefs and strategy (Burnette et al., 2013), or on nothing (Li &amp; Bates, 2019).",
           "<b>Adjustment after errors.</b> After an error, children slow down and the next answer is more accurate: errors bring control, not helplessness.",
           "<b>Error runs.</b> Quitting is set by runs of errors, not by attributions."],
   open="Learners stop according to a quitting curve measured on one corpus of older, middle-school learners, and it acts "
        "only after a failed attempt, although the same analysis finds that stopping after a correct answer rises about "
        "as much with time in a sitting. The code needs checks against cases computed by hand."),
 ]),
 ("today", "The state that day",
  "Effort, focus and the load on working memory during an attempt.", [
  dict(id="effort-state", name="Effort and the state that day",
   claim="One quantity for each attempt carries the learner's effort and focus. It drives accuracy, rapid guessing, "
         "response time and learning, and on a test it falls as the sitting goes on.",
   research=["Eccles's expectancy-value theory",
             "Oyserman et al. (2006), identity-based motivation",
             "Diener and Dweck (1978), on helplessness",
             C("Wise and Kong (2005), rapid guessing as a measure of test effort", "10.1207/s15324818ame1802_2"),
             "Debeer et al. (2014), on effort falling within a test sitting"],
   rivals=["<b>No drift</b> in the learning rate from day to day.",
           "<b>A short-lived day state</b> that carries little from one day to the next.",
           "<b>Effort and attention as two states</b> that vary separately: high effort with lapses of attention, or focus with little effort.",
           "<b>Value for each task.</b> Value and interest vary by task within a subject, and the subject's value is a slow summary of them (Eccles &amp; Wigfield, 2020).",
           "<b>Realized activity.</b> A design makes activity available, and the activity the learner actually organizes is what changes them; answers are traces of that activity, not the activity itself (activity theory).",
           "<b>More slips.</b> A tired or distracted day lowers the ceiling on accuracy rather than shifting ability."],
   open="Every term names a published source, the first level of certainty, though some of the sources have not been "
        "read. The second level needs a stated result that would count against it, and that is not yet written. Testing it needs effort measured week by week."),
  dict(id="cognitive-load", name="Working-memory load",
   claim="The elements a task poses that the learner has not automated, plus a smaller cost for those they have, can exceed "
         "working-memory capacity. The excess lowers both accuracy and learning. Support, hints and chunks reduce the "
         "count. This is meant to produce the expertise reversal (help that aids beginners hinders the more expert), split "
         "attention and overload.",
   research=["Sweller, Ayres and Kalyuga (2011), cognitive load theory",
             C("Kalyuga et al. (2001), when problem solving is superior to studying worked examples", "10.1037/0022-0663.93.3.579"),
             C("Kalyuga et al. (2003), the expertise reversal effect", "10.1207/S15326985EP3801_4"),
             C("Tetzlaff et al. (2025), a meta-analysis of the expertise reversal effect", "10.1016/j.learninstruc.2025.102142"),
             C("Halford et al. (2005), how many variables people can process at once", "10.1111/j.0956-7976.2005.00782.x")],
   rivals=["<b>Relational complexity.</b> Load is set by how many variables must be related at once, not by how many elements there are (Halford, Wilson &amp; Phillips, 1998).",
           "<b>Load as task design.</b> Each presentation carries its own extraneous load (split attention, visual search, inconsistent notation), paid by every learner and more by novices.",
           "<b>Context-dependent chunks.</b> A chunk is cued by surface context, so it helps only where the learner recognizes the situation.",
           "<b>Significance.</b> Whether a demand is productive depends on the learner's state, how the activity is organized and how much the result matters to them, as the idea of desirable difficulty implies."],
   open="There is a likely defect in the route a chunked task takes, and the code needs a check against a case computed by "
        "hand. The sources are mostly studies of secondary-school and university students. The worked-example account "
        "reproduces the expertise reversal in direction, but it trades the novices' benefit against the reversal, and no "
        "setting meets both parts of the target. Split attention is barely shown."),
 ]),
 ("traits", "Traits, home and growth",
  "What the learner brings that teaching does not change directly: capacity that grows with age, and home "
  "resources.", [
  dict(id="age-development", name="Growing up",
   claim="Working-memory capacity grows with age. Later, in adolescence, puberty, the fit between the school and the "
         "young person, the pull of peers and the move to middle school change motivation. Over the ages this version "
         "simulates, only the growth of capacity acts.",
   research=[C("Cowan (2014), working memory development", "10.1007/s10648-013-9246-y"),
             C("Kail (1991), developmental change in speed of processing", "10.1037/0033-2909.109.3.490"),
             C("Demetriou, Spanoudis and Mouyi (2011), the development of processing capacity", "10.1007/s10648-011-9178-3"),
             "Eccles and colleagues on stage-environment fit; Simmons and Blyth (1987) on puberty and the move between schools"],
   rivals=["<b>Grade, not puberty.</b> School grade and school change, not puberty, carry the changes in motivation.",
           "<b>No age input</b> beyond capacity."],
   open="All 18 of its settings are judgment: the sources give the direction and form of growth, not its size in the "
        "model's units. The code needs checks of capacity growth and puberty against cases computed by hand."),
  dict(id="parental-help", name="Help from parents with homework",
   claim="A parent helps with optional homework with a probability that rises with home resources. Help more often gives "
         "the answers (intrusive help) to children whose prior level is low, and is supportive otherwise.",
   research=["Barger et al. (2019), a meta-analysis of parents' involvement in children's schooling",
             "Moroni et al. (2015) and Dumont et al. (2012), on how much and what kind of homework help",
             "Patall et al. (2008), a synthesis that includes experiments training parents to help"],
   rivals=["<b>Selection.</b> Parents help more when, and because, the child struggles, so the negative link between help and achievement is reverse causation.",
           "<b>Frequency harms.</b> Help harms in proportion to its amount, whatever its kind.",
           "<b>No parental help</b>: the null."],
   open="Three of its settings are judgment, with no rule for fitting them, and the evidence at these ages is thin and "
        "mixed in sign."),
 ]),
 ("action", "Action",
  "What the learner does: the goals they pursue, asking for help or gaming the system, helping friends, and "
  "discussing answers.", [
  dict(id="goals-behaviour", name="Achievement goals",
   claim="Four achievement goals (mastering the material, outperforming others, avoiding looking worse than others, and "
         "avoiding work), each a stable trait with a weekly state, move effort, skipping assigned work, careless errors "
         "and gaming. One scale sets the strength of every link from motivation to behavior.",
   research=[C("Van Yperen, Blaga and Postmes (2014), a meta-analysis of achievement goals and performance", "10.1371/journal.pone.0093594"),
             "meta-analyses of achievement goals and behavior, among them Fritz et al. (2023)",
             "Baker, Walonoski et al. (2008), which found almost no relation between goal orientation and gaming the system"],
   rivals=["<b>Value as a common cause.</b> Valuing the subject drives both the goals and the behaviors.",
           "<b>No goal effects.</b>",
           "<b>No link to gaming.</b> Gaming does not depend on goals.",
           "<b>Goals as a readout.</b> Goals follow results (Senko &amp; Harackiewicz, 2005) and do not cause behavior."],
   open="On version 1.2.0's base, of the goal correlations with performance its calibration scores, only that of "
        "performance-avoidance goals lies outside its band: &minus;.291, against a lower edge of &minus;.29. The goal "
        "correlations all come from one meta-analysis. No source at the simulated ages "
        "relates a goal to logged behavior; testing it needs goals measured twice, beside logged behavior."),
  dict(id="help-seeking-gaming", name="Asking for help, and gaming the system",
   claim="Learners ask for a hint when success looks unlikely, and ask a friend or the teacher. Gaming the system (abusing "
         "hints or guessing to get through) comes in bursts started by low value, frustration and a low prior level, and "
         "more often on hard items.",
   research=[C("Wood and Wood (1999), help seeking and contingent tutoring", "10.1016/S0360-1315(99)00030-5"),
             "Aleven et al. (2006), help seeking in tutoring systems",
             "Baker, Walonoski et al. (2008), why students game the system",
             C("Muldner et al. (2011), predictors and impacts of gaming", "10.1007/s11257-010-9086-0"),
             "Ryan and Shin (2011), help seeking and self-efficacy"],
   rivals=["<b>Hard items.</b> Gaming concentrates on the least-known steps and the hardest problems.",
           "<b>Content.</b> Which lesson or problem it is predicts gaming as much as who the learner is (Baker, 2007).",
           "<b>Boredom.</b> Boredom and low challenge precede gaming, not frustration (Baker, D'Mello et al., 2010).",
           "<b>Threat.</b> At equal knowledge, low self-efficacy or perceived threat lowers help requests (Ryan &amp; Pintrich, 1997).",
           "<b>Errors.</b> An error is the signal of need, so help rises after an error (Nelson-Le Gall, 1985)."],
   open="The size of gaming on hard items can only be fitted, and the other settings are judgment. No study sizes gaming at the simulated ages."),
  dict(id="peer-help-networks", name="Friends and help between peers",
   claim="Learners form mutual friendships with similar classmates. A learner who needs help goes to a friend chosen for "
         "skill, and friends pass on misconceptions, explain, or simply give the answer. Practices spread through the "
         "network.",
   research=["van Rijsewijk et al. (2018), help-seeking networks among adolescents",
             "Centola et al. (2018), on how practices spread through networks"],
   rivals=["<b>Teacher only.</b> Help comes from the teacher.",
           "<b>Nominations.</b> Ties are friendship nominations, not help given.",
           "<b>Explaining gated by goals</b>: the default form, kept as a named rival.",
           "<b>Explaining set by competence.</b> How often a friend explains depends on their skill, not their goals.",
           "<b>Who knows.</b> Some help goes to competent classmates who are not friends (Kilday &amp; Ryan, 2022)."],
   open="No source sizes help networks at these ages or for mathematics help alone. Testing it needs data on who helps "
        "whom in a class. The code needs checks against cases computed by hand."),
  dict(id="discussion-persuasion", name="Discussion between partners",
   claim="Partners who disagree end on one answer, moved by confidence and by reasons the listener can follow.",
   research=["Laughlin and Ellis (1986), demonstrability in group problem solving",
             "Tudge (1992), peer collaboration among children"],
   rivals=["<b>Confidence only.</b> The more confident partner wins; reasons carry no weight.",
           "<b>Truth wins.</b> Whoever holds the right answer wins (Laughlin &amp; Ellis, 1986)."],
   open="Evidence at the simulated ages gives only the direction of the effect. The code needs a check of the switch of "
        "answers against a case computed by hand."),
 ]),
 ("observation", "Observation",
  "How what a learner does becomes the score that is seen. In LearnerSim only the instrument adds noise; everything "
  "else in a performance belongs to the learner, the task or the context.", [
  dict(id="observation-measurement", name="Observation and scoring",
   claim="An observed score is the response passed through the instrument: the item's difficulty, a lasting learner-by-item "
         "effect, noise from the test occasion and, on rich tasks, from the rater, and guessing and recognition on "
         "multiple-choice items.",
   research=["Hass, Rivera and Silvia (2018), on rater error",
             C("Shavelson, Baxter and Gao (1993), on how much a score depends on the task and occasion sampled", "10.1111/j.1745-3984.1993.tb00424.x")],
   rivals=["<b>Items differ in quality.</b> Each item has its own discrimination, so an item that scores low may be hard or simply noisy.",
           "<b>Raters differ.</b> Each rater has a severity and thresholds for each score category (Linacre's many-facet model), and may be swayed by other information."],
   open="The spreads of items, learners and raters on the default path are judgment. The published correlation of fall "
        "and spring scores comes from tests more reliable than the simulator's, so it is compared on a scale matched for "
        "reliability."),
  dict(id="familiarity-recognition", name="Recognizing a familiar answer",
   claim="Exposure makes an answer familiar. On a multiple-choice item, a learner who cannot recall the answer may still "
         "recognize it among weak alternatives.",
   research=[C("Yonelinas (2002), recollection and familiarity", "10.1006/jmla.2002.2864")],
   rivals=["<b>A single process.</b> One memory strength serves recall and recognition, read through different response curves for each format.",
           "<b>No familiarity route.</b>"],
   open="Familiarity fades at the same speed as recall. The research supports that for delays up to about a week; over months it is contested. The code needs a check of recognition on multiple "
        "choice against a case computed by hand."),
  dict(id="option-elimination", name="Eliminating options",
   claim="When a learner gets a multiple-choice trap item wrong, their answer lands on the misconception's option more "
         "often the more they know, because partial knowledge eliminates implausible options.",
   research=["Katz and colleagues (1996), on partial knowledge in multiple-choice answering"],
   rivals=["<b>The misconception alone</b> sets which wrong option is chosen.",
           "<b>Format.</b> Able learners re-solve the problem when their answer is not offered.",
           "<b>Ordered partial knowledge.</b> Options are ordered from naive to partial to correct, and weaker learners' errors go mainly to the naive option."],
   open="The partial-knowledge sources are mostly in science, while the simulator's items are mathematics. This version "
        "corrected one consequence: an error produced by eliminating options no longer corrects a misconception. The "
        "code needs a check against a case computed by hand."),
 ]),
 ("estimation", "Estimation",
  "The estimate of what the learner knows, made from their answers alone.", [
  dict(id="state-estimation", name="Estimating what a learner knows (E3)",
   claim="A learner's state is tracked by forecasting, observing and updating, as in weather forecasting. Before each "
         "answer the estimator predicts the chance of success; after it, it revises its belief about the learner and how "
         "uncertain that belief is. Claims about a learner are probabilities. The estimator reads only what a practice "
         "platform records, and includes a term for the drop in accuracy after a break.",
   research=[C("de la Torre and Douglas (2004), a general level beneath skill-specific states", "10.1007/bf02295640"),
             C("Barton and Lord (1981), an item model with a ceiling below certainty", "10.1002/j.2333-8504.1981.tb01255.x"),
             C("Minka (2001), the assumed-density update", "10.48550/arXiv.1301.2294"),
             C("Efron and Morris (1975), pooling estimates toward a group average", "10.1080/01621459.1975.10479864"),
             C("Qiu et al. (2011), knowledge tracing's overprediction after a day or more", url="http://educationaldatamining.org/EDM2011/wp-content/uploads/proc/edm2011_paper5_full_Qiu.pdf"),
             C("Pavlik and Anderson (2005), the activation law of forgetting that this version's estimator now uses to discount old evidence", "10.1207/s15516709cog0000_14")],
   rivals=["<b>A smaller state.</b> A few quantities (a domain level, a general factor, engagement) carry nearly all the forecasting information.",
           "<b>Steps within a task.</b> Steps, hints and repairs within an attempt are observed and update the estimate during the task.",
           "<b>Dynamics for each learner.</b> The learner's own trajectory updates their own rates of gain and forgetting.",
           "<b>A non-linear link</b> between the state and the response.",
           "<b>A class prior.</b> A new learner's starting level is drawn from their class rather than the whole population.",
           "<b>For the drop after a break</b>, explanations other than forgetting: the learner's position in the curriculum, the day and the time were excluded in the test flight only as the whole drop."],
   open="No target inside the simulator reads the estimate. Version 1.2.0 read its [[mastery-claim|mastery claims]] on "
        "simulated learners, whose true level is known: they promise more than the claimed learners deliver, by +0.069 "
        "[+0.064, +0.072], above the tolerance of .05; claims read through a model of lapses keep their promise but are "
        "issued for few learners. Its pairwise form can miss a skill that depends partly on the weaker of two others. It counts a "
        "learner's answers within a session as independent, so where those answers share error its intervals are "
        "narrower than the data support. The tests on real data used one subject, one tutor and one era of learners, and the form of "
        "forgetting this version adopted after those tests has not been flown. See <a href=\"methods.html#flights\">the test "
        "flights</a> and <a href=\"methods.html#mastery\">mastery claims</a>."),
 ]),
]

from theory_plain import PLAIN
import progress_gen
RUNG = {p[0]: progress_gen.R[p[3]] for p in progress_gen.PM}

def entry(e):
    r = "".join(f"<li>{x}</li>" for x in e["research"])
    v = "".join(f"<li>{x}</li>" for x in e["rivals"])
    names = [re.sub(r"<[^>]+>", "", m).rstrip(".") for m in re.findall(r"<b>(.*?)</b>", " ".join(e["rivals"]))]
    lv = RUNG[e["id"]]
    return f'''<article class="pm" id="pm-{e["id"]}" aria-labelledby="h-{e["id"]}">
  <h3 id="h-{e["id"]}">{e["name"]}</h3>
  <p class="plainsum">{PLAIN[e["id"]]}</p>
  <p class="small muted">How far it has been checked: <a href="progress.html#s-{e["id"]}">level {lv} of 7, {progress_gen.NAME[lv].lower()}</a>.
    Rival explanations recorded: {"; ".join(n.lower() if n[:2] != "No" else n.lower() for n in names)}.</p>
  <details class="depth"><summary><span class="tag">More detail</span>What it claims, and what is open</summary><div class="inner">
  <h4>What it claims</h4>
  <p>{e["claim"]}</p>
  <h4>What is open</h4>
  <p>{e["open"]}</p>
  </div></details>
  <details class="depth tech"><summary><span class="tag">For researchers and engineers</span>Sources and rival explanations</summary><div class="inner">
  <h4>The research behind it</h4>
  <ul>{r}</ul>
  <h4>Rival explanations recorded</h4>
  <ul>{v}</ul>
  <p class="small">Registry id <code>{e["id"]}</code>. Its full entry, with its equation as the code runs it, its settings
    and its tests, is in the <a href="explorer.html">model explorer</a>.</p>
  </div></details>
</article>'''

def theory_html():
    intro = (HERE / "src" / "theory_intro.html").read_text()
    outro = (HERE / "src" / "theory_outro.html").read_text()
    toc = []
    body = []
    for key, name, blurb, ents in LAYERS:
        toc.append(f'<li><a href="#layer-{key}">{name}</a>: ' + ", ".join(
            f'<a href="#pm-{e["id"]}">{e["name"]}</a>' for e in ents) + "</li>")
        body.append(f'<section aria-labelledby="layer-{key}">\n<h2 id="layer-{key}">{name}</h2>\n<p class="plain">{blurb}</p>\n'
                    + "\n".join(entry(e) for e in ents) + "\n</section>")
    n = sum(len(x[3]) for x in LAYERS)
    assert n == 29, n
    html = intro.replace("<!--TOC-->", '<ul class="toc">' + "\n".join(toc) + "</ul>") + "\n".join(body) + outro
    return html
