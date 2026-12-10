"""README §20 run (development seeds 0-2, N 1500, 541 days). TREP strata on a short simulator log: base, no_item_memory, no_item_memory + IDIO_SD 0. Usage: run.py SPEC SEED N END"""
import json, os, sys
spec, seed, n, end = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
ov = {"base": "", "nomem": "MEM_FAST=0.0,MEM_DUR=0.0", "nomem_noidio": "MEM_FAST=0.0,MEM_DUR=0.0,IDIO_SD=0.0",
      "noidio": "IDIO_SD=0.0"}[spec]
if ov:
    os.environ["OVERRIDE"] = ov
from pathlib import Path
M = str(Path(__file__).resolve().parents[3] / "model")
sys.path.insert(0, M); sys.path.insert(0, M + "/diag")
import numpy as np, pandas as pd
import world as W
for o in filter(None, ov.split(",")):
    k, v = o.split("=");  assert float(getattr(W, k)) == float(v), k
import row28_data as RD
W.N_LEARNERS = n
w = W.build(seed)
while w.day < end:
    W.school_day(w)
lg = {k: np.concatenate(w.log[k]) for k in ("learner", "item", "comp", "correct", "day")}
m = (lg["comp"] >= 0) & (lg["comp"] // W.PER_DOMAIN == W.MATHS)
d = pd.DataFrame({"user_id": lg["learner"][m].astype(np.int64), "combo": lg["comp"][m].astype(np.int64),
                  "item_raw": lg["item"][m].astype(np.int64), "correct": lg["correct"][m].astype(np.int64),
                  "day": lg["day"][m].astype(np.int64)})
d = d.sort_values("user_id", kind="stable").reset_index(drop=True)
d["item_id"] = pd.factorize(d.item_raw)[0]; d["combo"] = pd.factorize(d.combo)[0]
rd = pd.DataFrame({"learner": d.user_id.values, "t": d.day.values, "item": d.item_id.values, "comp": d.combo.values, "bundle": -1})
d2, ev, ef, pe, pr = RD.repeat_events(rd, 0)
st = RD.trep(d2, d.correct.values.astype(np.int8), ev, ef, pe, pr)
print(json.dumps({"spec": spec, "seed": seed, "n": n, "end": end, "trep": st}))
