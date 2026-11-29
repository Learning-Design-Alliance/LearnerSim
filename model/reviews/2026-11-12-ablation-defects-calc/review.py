import sys, json
sys.path.insert(0, "/dev/shm/wt-abldef")
from shared import llm
S, model, out = sys.argv[1], sys.argv[2], sys.argv[3]
llm.load_key()
r = lambda f: open(f"{S}/{f}").read()
prev = r("previous.txt") if len(sys.argv) > 4 else ""
prompt = f"""You are an independent code reviewer from a different model family than the author; you took no part in this work.
Review a change to a research simulator of school learners (world.py, numpy). Be adversarial and specific.

TASK THE CHANGE SERVES. Six "ablation arms" each claim to remove exactly one named mechanism from the simulator, so
that a statistic moved by an arm can be credited to that mechanism. An audit found six defective arms:
(1) no_misconceptions (was MIS_PREV 0) left every fragment at priority 0, but fires() still fires on a trap item with
chance sigmoid(MIS_K (0 - frac sc)) (about .5 at low mastery), and peers/discussion create fragments from 0;
(2) no_task_class (was G_TASK 0) is a no-op, since G_TASK is already 0; the task-class term psi is still read by rich_score;
(3) no_attribution also zeroed Q_RUN (quitting after a run of errors), which is not attribution;
(4) no_belonging left identity moving (and feeding goals, effort and a conformity game) and BS_STEREO (stereotype x low
standing) in appraisal;
(5) no_peers (PEER_SHARE 0) left friendship ties feeding appraisal;
(6) no_goals (GOAL_SCALE_GB 0) left the explain gate (a friend explains only if her mastery goal > 0) and agentic
engagement's goal term.
The fix adds default-off module switches ABL_MIS, ABL_TASK_CLASS, ABL_BELONGING, ABL_PEERS, ABL_GOALS (OVERRIDE env sets
module constants at import) and redefines the arms in clean_switches.SWITCHES. Requirements: (a) with every switch at 0
the simulator must be byte-identical to before (same values and same random-number streams); (b) each arm removes only
its own mechanism's path and must not remove or alter another mechanism's code path; (c) the switch must not add or
remove draws from the main random stream w.rng beyond what the removal itself implies; (d) the tests must be able to
fail.

Answer under these headings, each finding naming the line or expression:
BLOCKING: defects that break (a)-(d), a removal that is incomplete for the named defect, a switch that reaches into
another mechanism, a test that cannot fail or does not test what it says.
NON-BLOCKING: improvements, and judgement calls you would make differently (say why).
VERDICT: one line, 'no blocking findings' or 'N blocking findings'.
Under 900 words. Plain language.
{prev}
=== BOUNDARIES (what each arm says it removes and keeps) ===
{r("boundaries.txt")}
=== DIFF (world.py, clean_switches.py) ===
{r("diff.txt")}
=== CONTEXT (current world.py excerpts) ===
{r("context.txt")}
=== TESTS (traces/ablation_defect_tests.py) ===
{r("tests.py")}
"""
meta = {}
txt = llm.call(model, prompt, seed=0, max_tokens=6000, temperature=0.2, meta=meta)
json.dump({"meta": meta, "calls": dict(llm.CALLS)}, open(out + ".meta.json", "w"), indent=1, default=str)
open(out, "w").write(txt)
print(len(txt), meta.get("model"), meta.get("provider"), (meta.get("usage") or {}).get("cost"))
