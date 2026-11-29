"""Shape of a whole-class re-teach in the current model (N = 500, seed 0, no v8a code). At mid-unit days in
year 2, a branch re-runs the scheduled lesson body on the current component (the branch's day set back to
the unit start so lessons() fires; the main run is untouched). Records the maths gain per learner and
correlates it with the P8 pre and post scores and with the learner's class mean pre. Its TAG output is deleted."""
import os
os.environ["OMP_NUM_THREADS"] = "1"
import contextlib, io, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parents[3]
os.environ.setdefault("OVERRIDE", "N_LEARNERS=500")
os.environ["TAG"] = "tmp-v8areview2"
sys.path.insert(0, str(HERE)); os.chdir(HERE)
import numpy as np
import patterns as P
import world as W

MAIN, GAINS, cap = {}, [], {}
_build, _day, _v5b = W.build, W.school_day, P.v5b_patterns
def build(seed=0):
    w = _build(seed); MAIN.setdefault("w", w); return w
def school_day(w, extra=None):
    if w is MAIN.get("w") and w.day in (200, 245, 290, 335):
        b = W.branch(w); q = w.day // W.DAYS_PER_COMP; k = W.comp(W.MATHS, q)
        L = b.limit(); share = (b.theta[:, k] / L[:, k]).copy(); before = b.theta[:, k].copy()
        b.day = q * W.DAYS_PER_COMP
        W.lessons(b)
        GAINS.append((w.day, b.theta[:, k] - before, share))
    return _day(w, extra)
def v5b(lg, w, pre, post):
    cap.update(pre=pre.copy(), post=post.copy(), cls=w.cls.copy()); return _v5b(lg, w, pre, post)
W.build, W.school_day, P.v5b_patterns = build, school_day, v5b
sys.argv = ["patterns.py", "--seed", "0"]
with contextlib.redirect_stdout(io.StringIO()):
    P.main()
outp = Path("out", f"patterns-{P.VERSION}-seed0.json"); outp.unlink(missing_ok=True)
pre, post, cls = cap["pre"], cap["post"], cap["cls"]
np.savez(Path(__file__).with_name("gains.npz"), days=np.array([g[0] for g in GAINS]), gain=np.array([g[1] for g in GAINS]), share=np.array([g[2] for g in GAINS]), pre=pre, post=post, cls=cls)
c = lambda a, b: float(np.corrcoef(a, b)[0, 1])
cm = np.array([pre[cls == q].mean() for q in np.unique(cls)])[cls]
print("mid-unit whole-class re-teach (lesson body re-run), maths gain on the current component")
for day, g, s in GAINS:
    gm = np.array([g[cls == q].mean() for q in np.unique(cls)])[cls]
    print(f"  day {day}: r(gain, pre) {c(g, pre):+.3f}  r(gain, post) {c(g, post):+.3f}  within-class r(gain, pre) {c(g - gm, pre - cm):+.3f}"
          f"  r(class mean gain, class mean pre) {c(gm, cm):+.3f}  r(gain, share before) {c(g, s):+.3f}")
