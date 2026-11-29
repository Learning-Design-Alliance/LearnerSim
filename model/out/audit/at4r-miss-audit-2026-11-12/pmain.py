"""Registered-harness path (patterns.main, as rival_attribution_rc.job runs it) on a spent seed: AT4_r and the same
diagnostics as diag.py at the end, for a paired comparison with the lean loop. Spent seeds 0-9 only."""
import sys, os, json, contextlib, time
import numpy as np
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[3])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
sys.path.insert(0, ('/dev/shm/wt-at4audit/' + layout.MODEL_REL))
os.chdir("/dev/shm/at4audit")  # patterns writes its output under HERE/out; we delete it
import rival_attribution_rc as RC
seed = int(sys.argv[1]); assert seed in range(10)
os.environ["TAG"] = f"at4audit-{seed}"
W = RC.install("full", N=1500)
import patterns as P
stash = {}
_v6 = P.v6b_end
def v6b_end(w, post):
    stash["r"] = RC.corr(w.mindset, post); stash["beta_post"] = RC.corr(w.beta[:, W.MATHS], post)
    stash["quit"] = float(w.quit_days[:, W.MATHS].mean())
    return _v6(w, post)
P.v6b_end = v6b_end
sys.argv = ["patterns.py", "--seed", str(seed)]
t0 = time.time()
with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
    P.main()
from pathlib import Path
f = Path(P.__file__).with_name("out") / f"patterns-{P.VERSION}-seed{seed}.json"
st = json.loads(f.read_text())["stats"] if f and f.exists() else {}
res = {"seed": seed, "AT4_r_stash": stash.get("r"), "AT4_r_stats": st.get("AT4_r"), "AT3_quit": st.get("AT3_quit"),
       "quit_days_maths": stash.get("quit"), "r_beta_post": stash.get("beta_post"), "seconds": round(time.time() - t0)}
if f and f.exists():
    f.unlink()
open(f"/dev/shm/at4audit/pmain-{seed}.json", "w").write(json.dumps(res, indent=1))
print(json.dumps(res))
