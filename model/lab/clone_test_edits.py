"""The clone edits lab/test_clone_lab.py applies, written for this repository's first commit.

The test first used the edits of diag/row30_restudy.py and diag/g9_F1.patch. Both are in the simulator since before 1.0.0,
so they apply to no commit of this repository. These are the same two kinds of edit under names of their own, for BASE,
which never changes, so the test does not depend on what the current code looks like.

FADE    row 30's kind: an edit of three files whose flags are off by default. CLT_FADE_DAYS > 0: restudy's component gain
        fades with this e-folding (calendar days) unless a recalled success makes it lasting. CLT_STUDY multiplies
        restudy's gain. CLT_CHECK and CLT_NO_QUIT are flags of the evaluator.
LEVEL   G9's kind: an edit of world.py that the every-day path runs through (attempt, decay_to) and that wraps every study
        function. Held as a patch only (clone-test-level.patch); CLT_LEVEL 1 counts events and changes no answer.

clone-test-fade.patch is FADE as a patch. The test checks that both give the same clone.
"""
from __future__ import annotations

BASE = "f95eea9c9273cd1f43048bd72b66fe2c353238ef"  # LearnerSim 1.0.0, this repository's first commit

FADE = [
    ("world.py",
     "R30_FLOOR_GAIN, R30_LAB_DAYS, R30_RET_HALF = 0, 0.0, 0.0\n",
     "R30_FLOOR_GAIN, R30_LAB_DAYS, R30_RET_HALF = 0, 0.0, 0.0\n"
     "CLT_FADE_DAYS, CLT_STUDY = 0.0, 1.0  # the clone lab's test edit (lab/clone_test_edits.py); off at these values\n"),
    ("world.py",
     "        factor = (1 + t_prev / w.half) / (1 + t_now / w.half)\n"
     "        if R30_FLOOR_GAIN:\n",
     "        if CLT_FADE_DAYS > 0 and getattr(w, \"clt_fade\", None) is not None:\n"
     "            kept = w.clt_fade * np.exp(-(cal - w.decay_cal) / CLT_FADE_DAYS)\n"
     "            w.theta = w.theta - (w.clt_fade - kept)\n"
     "            w.clt_fade = kept\n"
     "        factor = (1 + t_prev / w.half) / (1 + t_now / w.half)\n"
     "        if R30_FLOOR_GAIN:\n"),
    ("world.py",
     "            w.day_tried[ir, kr] = True\n"
     "            w.day_succ[ir[yr], kr[yr]] = True\n",
     "            if CLT_FADE_DAYS > 0 and getattr(w, \"clt_fade\", None) is not None:\n"
     "                rec = via_recall[is_short][r]\n"
     "                w.clt_fade[ir[rec], kr[rec]] = 0.0\n"
     "            w.day_tried[ir, kr] = True\n"
     "            w.day_succ[ir[yr], kr[yr]] = True\n"),
    ("world.py",
     "    w.theta[idx, k] += gain\n"
     "    if R30_LAB_DAYS > 0:\n",
     "    if CLT_STUDY != 1:\n"
     "        gain = gain * CLT_STUDY\n"
     "    w.theta[idx, k] += gain\n"
     "    if CLT_FADE_DAYS > 0:\n"
     "        if getattr(w, \"clt_fade\", None) is None:\n"
     "            w.clt_fade = np.zeros_like(w.theta)\n"
     "        w.clt_fade[idx, k] += gain\n"
     "    if R30_LAB_DAYS > 0:\n"),
    ("evaluator/workarounds.py",
     "    if R30_CHECK_MEM:  # row 30 candidate S1: the check reads item memory as attempt() does (eta + mem)\n",
     "    if CLT_CHECK:  # the clone lab's test edit: every check item half a logit harder\n"
     "        delta = delta + 0.5\n"
     "    if R30_CHECK_MEM:  # row 30 candidate S1: the check reads item memory as attempt() does (eta + mem)\n"),
    ("evaluator/workarounds.py",
     "def test_score_items(",
     "CLT_CHECK = False  # the clone lab's test edit (off)\n\n\n"
     "def test_score_items("),
    ("evaluator/evaluate.py",
     "            if len(failed) and not R30_NO_QUIT:  # row 30 candidate E1 skips the quit rule\n",
     "            if len(failed) and not R30_NO_QUIT and not CLT_NO_QUIT:  # row 30 candidate E1 skips the quit rule\n"),
    ("evaluator/evaluate.py",
     "OUTPUT_KEYS = (",
     "CLT_NO_QUIT = False  # the clone lab's test edit: no quitting inside the design's blocks (off)\n"
     "OUTPUT_KEYS = ("),
]
