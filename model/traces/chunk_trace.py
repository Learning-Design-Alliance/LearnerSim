# Chunking audit trace (exploration, spent seeds only, N 500). Arms via env: CHUNK_FIX ("", use, use_success),
# OVERRIDE (e.g. DISC_H0=0.0 for no_chunks), RICH_FIX. Prints chunk-state statistics and P10, T1, D1, LF, P4.
import os, sys, json, time
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, str(__import__('pathlib').Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
STUDY = str(layout.MODEL)
sys.path.insert(0, STUDY)
if os.environ.get("ALT", "1") == "1":
    sys.path.insert(0, os.path.join(HERE, "alt"))
import numpy as np
import world as W
seed = int(os.environ.get("SEED", "0")); assert seed in (0, 1, 2, 3, 4, 9)
W.N_LEARNERS = int(os.environ.get("N", "500"))
import patterns as P
t0 = time.time()
w = W.build(seed)
r = {}
for day in range(W.SCHOOL_DAYS):
    if day == 270:
        r.update(P.p4_assistance(w))
    W.school_day(w)
lg = W.logs(w)
r.update(P.p10_chunks(lg, w)); r.update(P.t1_transitions(lg, w)); r.update(P.d1_item_difficulty(lg, w)); r.update(P.lf_fluency(lg))
m = lg["hyper"] >= 0
i, e, route, y, day = (lg[k][m].astype(int) for k in ("learner", "hyper", "route", "correct", "day"))
key = i * 64 + e
# per learner-edge: composite attempts after discovery, and route uses
after = np.zeros((W.N_LEARNERS, 64)); uses = np.zeros((W.N_LEARNERS, 64)); att = np.zeros((W.N_LEARNERS, 64))
order = np.lexsort((np.arange(len(y)), e, i))
i2, e2, ro2 = i[order], e[order], route[order]
np.add.at(att, (i2, e2), 1); np.add.at(uses, (i2, e2), ro2)
ne = len(w.hyper)
disc = w.disc[:, :ne]
dn = w.disc_n[:, :ne]
pk = w.pK[:, :ne]
tog = w.together[:, :ne]
post = np.where(disc, tog - dn, 0)
used = uses[:, :ne]
r.update({
    "edges": ne, "attempts_composite": int(m.sum()),
    "share_discovered": float(disc.mean()), "share_chunked": float(w.chunked.mean()),
    "mean_together_end": float(tog.mean()),
    "median_disc_at_together": float(np.median(dn[disc])) if disc.any() else float("nan"),
    "share_disc_together_lt5": float((dn[disc] < 5).mean()) if disc.any() else float("nan"),
    "mean_pK_end_disc": float(pk[disc].mean()) if disc.any() else float("nan"),
    "post_disc_attempts_mean": float(post[disc].mean()) if disc.any() else float("nan"),
    "route_uses_mean_disc": float(used[disc].mean()) if disc.any() else float("nan"),
    "share_pK_growth_not_from_use": float(1 - used[disc].sum() / max(1, post[disc].sum())) if disc.any() else float("nan"),
    "route_share_all_composite": float(route.mean()),
    "acc_composite_route": float(y[route == 1].mean()) if (route == 1).any() else float("nan"),
    "acc_composite_alg": float(y[route == 0].mean()),
    "chunk_day_median": float(np.median(w.chunk_day[w.chunked])) if w.chunked.any() else float("nan"),
    "secs": round(time.time() - t0),
})
if os.environ.get("RICH", "0") == "1":
    for flag in ("0", "1"):
        os.environ["RICH_FIX"] = flag
        b = W.branch(w)
        rr = P.p5_p6_rich(b)
        r.update({f"{k}_richfix{flag}": v for k, v in rr.items()})
    os.environ["RICH_FIX"] = "0"
# readiness at discovery is not stored; low-readiness discoveries: discovered before 25 joint attempts
print(json.dumps({"seed": seed, "fix": os.environ.get("CHUNK_FIX", ""), "override": os.environ.get("OVERRIDE", ""), **r}), flush=True)
