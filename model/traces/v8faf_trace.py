"""V8F_AF fit and rival runs (traces/v8faf_fit.md; spent seeds 0-4; exploration, not counted; 2026-11-04).

One run = patterns.main() unchanged, at full size, on the base arm c2 + GAME_HARD 2 + GAME_BASE -6.25 (the `vpre`
block's C2 in a working note not in this repository) plus an arm's overrides. The patterns JSON is written to out/ as usual
(TAG c2-gb625-<tag>), so the score/harm tools read it like any run. In-memory hooks only, as traces/value_to_ach_latent.py:
world.build (keeps the main world), world.school_day (on the main world at the snapshot days, before that day's events:
latent maths theta, maths value and self-concept; and a default maths test on a BRANCH at days 0, 85, 255 and 340, so the
main stream is not drawn; day 180 uses the harness pre-test itself) and patterns.v8e_stats (pre, post and the stored
statistic, which must reproduce). Nothing in world.py or patterns.py is edited by this script.

--age-shift A adds A years to world.age() for this run (the start-age implementation check of Amendment 1 A1.4). age()
is read only by the value stack (V8F_AF 1 and 4) and by adolescence code, which is off in these runs (w.adol False), so
the shift moves nothing else. It is a check of the implementation, not evidence about children.

Per seed it writes out/v8faf/<tag>-seed<s>.json (aggregate statistics only; per-learner arrays are synthetic and stay in
the working copy):
  scored_r_<d>   r(value readout at reliability .80, maths test) at day d, at its expected value sqrt(.80) r(value, test)
                 (no readout draw; noise removal). d 180 uses the harness pre-test.
  latent_r_<d>   r(value, latent maths): mean theta over the maths components (patterns' level_y2 definition)
  sc_r_<d>       r(self-concept beta, maths test), the R3 discriminator (rises with age under R3, flat under P)
  age_slope_scored, age_slope_latent, age_slope_sc   (day 340 - day 180) / (160/180) a year: V8F_AGE_SLOPE's form
  q_end          r(value_end, pre) / r(value_end, post): the lag ratio (design note section 5)
  lag2_ratio     r(value_end, day-0 test) / r(value_end, post): two years against none (Garon-Carrier .15 / .22)
  v2a_85_255, v2a_180_end   the source-estimand value -> later maths path (latent outcome | latent prior + b, value),
                 standardised, as traces/value_to_ach_latent.py's "latent | latent prior + b" (guard)
  stored_r_value_pre, stored_ach_to_value   the patterns rows, read back to confirm the hooks changed nothing

Run:  OMP_NUM_THREADS=1 python3 traces/v8faf_trace.py --seed 0 --tag afP-ca0.150 --extra V8F_AF=1,V8F_CA95=0.150,...
"""
import argparse
import io
import json
import os
import sys
from contextlib import redirect_stdout
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
H = "patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1"
R = "V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.25"
C2 = R + ",V8E2_PSI=0.0,V8F_CA=0.30,V8F_BI=0.40,GAME_HARD=2.0,GAME_BASE=-6.25"
SNAP = (0, 85, 180, 255, 340)
WAVES = (0, 85, 255, 340)  # a maths test on a branch (day 180 uses the harness pre-test)
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
DIR = Path(os.environ.get("V8FAF_DIR", str(layout.scratch('v8faf'))))
OUT = HERE / "out" / "v8faf"

ap = argparse.ArgumentParser()
ap.add_argument("--seed", type=int, required=True)
ap.add_argument("--tag", required=True)
ap.add_argument("--extra", default="")
ap.add_argument("--age-shift", type=float, default=0.0)
args = ap.parse_args()

os.environ["OVERRIDE"] = ",".join(x for x in (C2, args.extra, H) if x)
os.environ["TAG"] = f"c2-gb625-{args.tag}"
sys.path.insert(0, str(HERE))
sys.argv = ["patterns.py", "--seed", str(args.seed)]
import numpy as np  # noqa: E402
import world as W  # noqa: E402
import patterns as P  # noqa: E402

if args.age_shift:
    _age0 = W.age
    W.age = lambda w: _age0(w) + args.age_shift

rec = {"main": None, "snap": {}}
build0, day0, v8e0 = W.build, W.school_day, P.v8e_stats
M = W.MATHS
mc = slice(W.comp(M, 0), W.comp(M, 0) + W.PER_DOMAIN)


def snap(w, with_test):
    s = {"theta": w.theta[:, mc].mean(1).copy(), "value": w.value[:, M].copy(), "beta": w.beta[:, M].copy()}
    if with_test:
        s["test"] = W.test_score(W.branch(w), M)
    return s


def build(*a, **k):
    w = build0(*a, **k)
    if rec["main"] is None:
        rec["main"] = w
    return w


def school_day(w, *a, **k):
    if w is rec["main"] and w.day in SNAP and w.day not in rec["snap"]:
        rec["snap"][w.day] = snap(w, w.day in WAVES)
    return day0(w, *a, **k)


def v8e(v8, pre, post, start_full):
    out = v8e0(v8, pre, post, start_full)
    rec["stat"] = {k: out[k] for k in ("V8E_r_value_pre", "V8E_ach_to_value", "V8E_value_to_ach")}
    rec["pre"], rec["post"] = np.asarray(pre, float), np.asarray(post, float)
    rec["value_y2"], rec["level_y2"] = v8["value_y2"].copy(), v8["level_y2"].copy()
    rec["value_end"] = v8["value_end"].copy()
    rec["theta_end"] = rec["main"].theta[:, mc].mean(1).copy()
    return out


W.build, W.school_day, P.v8e_stats = build, school_day, v8e
with redirect_stdout(io.StringIO()):
    P.main()
w = rec["main"]
sn = rec["snap"]
sn[180]["test"] = rec["pre"]
corr = lambda a, b: float(np.corrcoef(a, b)[0, 1])
s_ = lambda x: (x - x.mean()) / x.std()


def coef(y, *xs):
    X = np.column_stack([np.ones(len(y))] + [s_(x) for x in xs])
    return np.linalg.lstsq(X, s_(y), rcond=None)[0][1:]


o = {"tag": args.tag, "seed": args.seed, "extra": args.extra, "age_shift": args.age_shift}
for d in (85, 180, 255, 340):
    o[f"scored_r_{d}"] = float(np.sqrt(0.80)) * corr(sn[d]["value"], sn[d]["test"])
    o[f"latent_r_{d}"] = corr(sn[d]["value"], sn[d]["theta"])
    o[f"sc_r_{d}"] = corr(sn[d]["beta"], sn[d]["test"])
yr = 160 / 180
for k in ("scored", "latent", "sc"):
    o[f"age_slope_{k}"] = (o[f"{k}_r_340"] - o[f"{k}_r_180"]) / yr
o["q_end"] = corr(rec["value_end"], rec["pre"]) / corr(rec["value_end"], rec["post"])
o["lag2_ratio"] = corr(rec["value_end"], sn[0]["test"]) / corr(rec["value_end"], rec["post"])
o["v2a_85_255"] = float(coef(sn[255]["theta"], sn[85]["theta"], w.b, sn[85]["value"])[2])
o["v2a_180_end"] = float(coef(rec["theta_end"], sn[180]["theta"], w.b, sn[180]["value"])[2])
o["stored_r_value_pre"] = float(rec["stat"]["V8E_r_value_pre"])
o["stored_ach_to_value"] = float(rec["stat"]["V8E_ach_to_value"])
o["check_day180_snapshot_vs_v8"] = [float(np.abs(sn[180]["value"] - rec["value_y2"]).max()),
                                    float(np.abs(sn[180]["theta"] - rec["level_y2"]).max())]
OUT.mkdir(parents=True, exist_ok=True)
DIR.mkdir(parents=True, exist_ok=True)
(OUT / f"{args.tag}-seed{args.seed}.json").write_text(json.dumps(o, indent=1))
np.savez(DIR / f"{args.tag}-seed{args.seed}.npz", pre=rec["pre"], post=rec["post"], value_end=rec["value_end"],
         **{f"d{d}_{k}": v for d, s in sn.items() for k, v in s.items()})
print(json.dumps({k: (round(v, 4) if isinstance(v, float) else v) for k, v in o.items()}))
