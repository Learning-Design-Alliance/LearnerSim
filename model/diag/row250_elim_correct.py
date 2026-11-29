"""
Fix-queue row 250 (20 Nov 2026): does an option-elimination error weaken the misconception fragment?
DEVELOPMENT EVIDENCE ON SPENT SEEDS: no constant is adopted and nothing here is a registration. This docstring
is the pass rule; it was committed before any run.

THE QUESTION. world.attempt calls correct_error on every `miserr` entry. Since v7e, `miserr` also holds the wrong MC
answers on trap items that option elimination put on the lure (USE_ELIM: `pick`, and FRAG's `land`; logged since row
226 as `miserr_elim`). correct_error is v7c's conceptual-change rule: "after a trap error with feedback: the fragment
weakens and the schema's cue rises in the error's framing, both more after a confident error" (Butterfield & Metcalfe
2001, hypercorrection). Its object is the fragment that produced the error. An elimination error is by construction one
the fragment did NOT produce (`pick` requires ~fired), and whether it counts depends on which wrong option the
elimination draw chose: two learners in the same state who both answer wrong are corrected or not according to whether
the draw landed on the lure (chance 1/3 + 2/3 frac) or on another wrong option. The record gives no source for
correcting on that draw: mechanisms.yaml misconceptions' equation says "after a trap error", the world.py v7e note says
the elimination error "counts as an intuitive error" (a statement about counting, which has since narrowed for the
statistics to the fragment's own errors), and the option-elimination C1 specification
(out/audit/c1-drafts-2026-11-06/option-elimination.md) states that elimination "changes only which wrong option is
chosen" and never names a learning consequence. Read as a defect of composition (v7e reused miserr, which v7c's
correction already read), not an intended mechanism.

THE SWITCH (edit/ only here; world.py gets the same edit, default off, once the null check passes):
  ELIM_NO_CORRECT (world.py, default 0 = HEAD): 1 runs correct_error only on the fragment's own errors,
  miserr & mis_read (mis_read: the readout's miserr before elimination set entries; row 226).

READOUTS (spent seeds 0-3, the same seeds for both arms, paired):
  MAIN  patterns.main in full (every statistic in its `stats`, every band check in `checks`), config C2 (emulator_v2.R5
        + H), N 1500: the readout row 251 used. Custom readout `readout_main` below.
  TGT   the 33 C2 targets (clone_lab Readout.targets(1500)).
  KA    the known-answer battery B1-B9 (clone_lab Readout.ka(), N 400).

PASS RULE (fixed here, before any run):
  P1 NULL. ELIM_NO_CORRECT 0 on edit/ against head/, seed 0: MAIN, TGT and KA digests identical. Else stop: nothing read.
  P2 EXPRESSES. ELIM_NO_CORRECT 1, seed 0: the MAIN digest differs from the base. Else the switch is inert: stop, and
     record IS THE BASE.
  P3 DIRECTION. Fewer corrections leave fragments stronger and cues lower, so the fragment's own error rates cannot fall.
     On MAIN, the paired change (switch on minus base, seeds 0-3) in each of C4t_bottom, C4t_top, C4m_bottom, C4m_top
     must not be below -3 paired SE. A change below -3 SE on any of them is FAIL (the switch does something other than
     intended). P3 PASS needs P1 and P2.
  The switch is a valid candidate fix if P1, P2 and P3 pass. Whether it is adopted is a separate decision.
  READ AND REPORTED (not criteria): every MAIN statistic and TGT target whose paired |change| exceeds 3 SE, with sign;
  every MAIN band check and TGT band verdict that flips; every KA contrast whose paired change exceeds 3 SE. Rounded
  once, from the unrounded means.

AMENDMENT 1 (20 Nov, before anything on the switch was read). The first run's P1 failed on MAIN only: head and edit
gave equal stats (414) and checks (11) on seed 0 but different digests, because TAG held the job's pid and patterns.py
puts TAG into VERSION, which the digest covered. The digest now drops `version` and TAG is fixed per seed. Nothing else
changes; the run restarts in a new lab. The switch-on job had not run.

    R250_SCRATCH=<scratch> python3 diag/row250_elim_correct.py run      # P1, P2, then all readouts (resumable)
    R250_SCRATCH=<scratch> python3 diag/row250_elim_correct.py report   # writes out/row250-elim-correct/result.json
"""
from __future__ import annotations

import json
import math
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
WM = HERE.parent
SEEDS = (0, 1, 2, 3)
OUT = WM / "out" / "row250-elim-correct"
K = 3.0
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
WMREL = layout.MODEL_REL

EDITS = [
    ("world.py",
     "USE_KNOWN, USE_ELIM, SPACE_RULE = 1, 1, \"v7h\"  # switches for ablation (consolidate.py)\n",
     "USE_KNOWN, USE_ELIM, SPACE_RULE = 1, 1, \"v7h\"  # switches for ablation (consolidate.py)\n"
     "# Fix-queue row 250 (diag/row250_elim_correct.py), default 0 = the code before it: 1 runs correct_error only on the\n"
     "# fragment's own errors (miserr & mis_read), not on a wrong MC answer that option elimination put on the lure.\n"
     "ELIM_NO_CORRECT = 0\n"),
    ("world.py",
     "            fix = miserr[is_short]\n            if fix.any():\n",
     "            fix = miserr[is_short]\n"
     "            if ELIM_NO_CORRECT:  # row 250: elimination errors are not the fragment's; they correct nothing\n"
     "                fix = fix & mis_read[is_short]\n"
     "            if fix.any():\n"),
]


def readout_main(root, spec, seed, params):
    """patterns.main at config C2, N params['n'], the spec's constants set; stats and band checks."""
    import contextlib
    os.environ.setdefault("EMU_SCRATCH", str(Path.cwd()))
    import emulator_v2 as V2
    n = int(params.get("n", 1500))
    ov = ([f"N_LEARNERS={n}"] if n != 1500 else []) + [V2.R5, V2.H] + list(spec.get("override", [])) \
        + [f"{k}={v!r}" for k, v in spec.get("set", {}).items()]
    os.environ["OVERRIDE"] = ",".join(ov)
    os.environ["TAG"] = f"row250-s{seed}"  # Amendment 1: no pid (it entered patterns.VERSION and so the digest)
    import world as W
    for k, v in spec.get("set", {}).items():
        assert getattr(W, k) == type(getattr(W, k))(v), f"{k} did not take"
    import patterns as P
    sys.argv = ["patterns.py", "--seed", str(seed)]
    with open(os.devnull, "w") as dn, contextlib.redirect_stdout(dn):
        P.main()
    f = Path(P.__file__).with_name("out") / f"patterns-{P.VERSION}-seed{seed}.json"
    d = json.loads(f.read_text())
    f.unlink()
    d.pop("seconds", None)
    d.pop("version", None)  # Amendment 1: carries the TAG
    stats = {k: float(v) for k, v in d["stats"].items() if isinstance(v, (int, float)) and not isinstance(v, bool)}
    checks = {k: bool(v) for k, v in d["checks"].items() if isinstance(v, bool)} if isinstance(d.get("checks"), dict) else {}
    import hashlib
    dig = hashlib.sha256(json.dumps(d, sort_keys=True, default=str).encode()).hexdigest()
    return {"stats": {"stats": stats, "checks": checks}, "digest": dig}


def _lab():
    sys.path.insert(0, str(WM))
    from lab.clone_lab import Lab, Readout
    scr = os.environ.get("R250_SCRATCH")
    assert scr, "set R250_SCRATCH"
    lab = Lab(Path(scr) / "lab")
    if not lab.meta_path.exists():
        lab.freeze(extra_files=[f"{WMREL}/diag/row250_elim_correct.py"])
        lab.apply_edits(EDITS, label="row250")
    lab.add_spec("base", {})
    lab.add_spec("on", {"set": {"ELIM_NO_CORRECT": 1}})
    return lab, Readout


def _readouts(Readout):
    return {"MAIN": Readout.custom("row250_elim_correct:readout_main", {"n": 1500}, name="main-c2-n1500"),
            "TGT": Readout.targets(1500), "KA": Readout.ka()}


def _pp(lab, tree):
    return [lab.dir / tree / WMREL / "diag"]


def _jobs(lab, rd, tree, spec, seeds):
    return [lab.job(rd, tree, spec, s, pythonpath=_pp(lab, tree)) for s in seeds]


def run():
    lab, Readout = _lab()
    R = _readouts(Readout)
    lab.run([j for rd in R.values() for t in ("head", "edit") for j in _jobs(lab, rd, t, "base", [0])], workers=2)
    p1 = {}
    for name, rd in R.items():
        h, e = (lab.load(rd, t, "base", [0], strict=True) for t in ("head", "edit"))
        p1[name] = bool(h and e and h[0]["digest"] == e[0]["digest"])
    print("P1", p1, flush=True)
    if not all(p1.values()):
        return {"P1": p1, "verdict": "P1 FAIL: nothing read"}
    lab.run(_jobs(lab, R["MAIN"], "edit", "on", [0]), workers=1)
    b, o = (lab.load(R["MAIN"], "edit", s, [0], strict=True)[0]["digest"] for s in ("base", "on"))
    print("P2", b != o, flush=True)
    if b == o:
        return {"P1": p1, "P2": False, "verdict": "P2 FAIL: IS THE BASE"}
    print(lab.run(_jobs(lab, R["MAIN"], "head", "base", SEEDS) + _jobs(lab, R["MAIN"], "edit", "on", SEEDS),
                  workers=2), flush=True)
    OUT.mkdir(parents=True, exist_ok=True)
    tgt = lab.target_side_effects("on", seeds=SEEDS, readout=R["TGT"], workers=2)
    (OUT / "tgt.json").write_text(json.dumps(tgt, indent=1, default=float))
    ka = lab.ka_side_effects("on", seeds=SEEDS, readout=R["KA"], preflight=False, workers=2)
    (OUT / "ka.json").write_text(json.dumps(ka, indent=1, default=float))


def _paired(h, e):
    seeds = sorted(set(h) & set(e))
    d = [e[s] - h[s] for s in seeds]
    m = sum(d) / len(d)
    sd = math.sqrt(sum((x - m) ** 2 for x in d) / (len(d) - 1)) if len(d) > 1 else float("nan")
    return {"base": sum(h[s] for s in seeds) / len(seeds), "on": sum(e[s] for s in seeds) / len(seeds),
            "change": m, "se": sd / math.sqrt(len(d)), "n": len(d)}


def report():
    lab, Readout = _lab()
    R = _readouts(Readout)
    p1 = {}
    for name, rd in R.items():
        h, e = (lab.load(rd, t, "base", [0], strict=True) for t in ("head", "edit"))
        p1[name] = {"head": h[0]["digest"], "edit": e[0]["digest"], "identical": h[0]["digest"] == e[0]["digest"]}
    b0 = lab.load(R["MAIN"], "edit", "base", [0], strict=True)[0]["digest"]
    o0 = lab.load(R["MAIN"], "edit", "on", [0], strict=True)[0]["digest"]
    res = {"P1": p1, "P2": {"base": b0, "on": o0, "differs": b0 != o0}}
    # MAIN
    H = {r["seed"]: r["stats"] for r in lab.load(R["MAIN"], "head", "base", SEEDS, strict=True)}
    E = {r["seed"]: r["stats"] for r in lab.load(R["MAIN"], "edit", "on", SEEDS, strict=True)}
    keys = sorted(set.intersection(*(set(H[s]["stats"]) for s in H), *(set(E[s]["stats"]) for s in E)))
    main = {}
    for k in keys:
        hv = {s: H[s]["stats"][k] for s in H}
        ev = {s: E[s]["stats"][k] for s in E}
        if any(math.isnan(v) for v in list(hv.values()) + list(ev.values())):
            continue
        main[k] = _paired(hv, ev)
    p3 = {}
    for k in ("C4t_bottom", "C4t_top", "C4m_bottom", "C4m_top"):
        x = main[k]
        p3[k] = {**x, "pass": not (x["change"] < -K * x["se"])}
    res["P3"] = {"by_key": p3, "pass": all(v["pass"] for v in p3.values())}
    res["main_moved"] = {k: v for k, v in main.items() if v["se"] > 0 and abs(v["change"]) > K * v["se"]
                         or (v["se"] == 0 and v["change"] != 0)}
    res["main_identical"] = sum(1 for v in main.values() if v["change"] == 0 and v["se"] == 0)
    res["main_n"] = len(main)
    ck = sorted(set.intersection(*(set(H[s]["checks"]) for s in H), *(set(E[s]["checks"]) for s in E)))
    flips = {}
    for c in ck:
        hb = sum(H[s]["checks"][c] for s in H)
        eb = sum(E[s]["checks"][c] for s in E)
        if hb != eb:
            flips[c] = {"base_pass_seeds": hb, "on_pass_seeds": eb, "of": len(SEEDS)}
    res["main_check_flips"] = flips
    for name in ("tgt", "ka"):  # written by run() through clone_lab's target_side_effects and ka_side_effects
        res[name] = json.loads((OUT / f"{name}.json").read_text())
    res["verdict"] = ("CANDIDATE FIX (P1, P2, P3 pass)" if all(v["identical"] for v in p1.values()) and b0 != o0
                      and res["P3"]["pass"] else "FAIL")
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "result.json").write_text(json.dumps(res, indent=1, default=float))
    print(res["verdict"])
    return res


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]]()
