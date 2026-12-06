"""Row 408 confirmation: is (NOTICE_K 8, SKIP_PAV .53, Q_RUN .74) admissible by the guard at 48 seeds?

WHY (David, 25 Nov: "Yes run the confirmation."). The joint re-score (diag/row408_joint_rescore.py, its report in
diag/out/row408-joint/) left (8, .53, .74) UNRESOLVED at 31 seeds. On the real data it passed the guard on every key
(P4_novice moved [sealed] SD [[sealed], [sealed]]); it was UNRESOLVED only because G3's plant check on P4_novice sat at the edge
(a planted +.5 SD move read [-.00, 1.00]). With the unresolved cells admitted (S7) it had posterior .354 against REL's
.003. This adds seeds so the guard can decide.

THIS IS CHOSEN AFTER READING. The cell was picked from the re-score's results, and adding seeds to one cell after
seeing it is optional stopping. It is reported as a confirmation of a proposal David asked to test, not as the
re-score's pre-registered rule, and the re-score's verdict line stands as written.

DESIGN (fixed before any run):
  Base, tree, readout, guard: exactly the re-score's (the lab clone at the re-score's pre-registration commit, the
    D0025/D0026 base; PAT = patterns.main at N 1500 with the fast tier's portable settings; guard() = A3 by test with
    G3 on the keys eligible for the cell or that decided it; keys recomputed by guarded_keys on REL's 48 seeds).
    D0027 (R5) is not in this base, as in the re-score.
  Seeds: the re-score's 31 (0-31 less 12) plus 41-57 (17), 48 in all. 41-61 are recorded as spent
    (score.IL1_SPENT_SEEDS; rival_coupling_cc); 32-36 are reserved for v8f and are not used; 37-40 are not used.
    The lab admits 41-61 only with LAB_SPENT_41_61=1, which this driver sets.
  Runs: PAT for REL and (8, .53, .74) on 41-57: 34 jobs, local, nothing rented.
  Floor (all must pass or the verdict is "NOT READ"):
    C1 every new PAT record's took holds the cell's NOTICE_K, SKIP_PAV, Q_RUN and REL's other keys;
    C2 G3's plants on every tested key read as expected (that is the guard's own resolution check; if it still fails,
       the verdict is UNRESOLVED, not a floor failure);
    C3 the lab is the re-score's (same commit), so REL's and the cell's records on 0-31 are the re-score's own files.
  Verdict strings:
    "ROW 408 CONFIRM (8, .53, .74): ADMISSIBLE AT 48 SEEDS"
    "ROW 408 CONFIRM (8, .53, .74): UNRESOLVED AT <keys> (48 SEEDS)"
    "ROW 408 CONFIRM (8, .53, .74): INADMISSIBLE AT <keys> (48 SEEDS)"
  If ADMISSIBLE: the re-score's likelihood (row 408's 15 targets, its values() and rival_score, its bootstrap seed)
    is read with REL and (8, .53, .74) the admissible set, and printed as
    "ROW 408 CONFIRM LIKELIHOOD: (8, .53, .74) p <p> v REL p <p>". The re-score's stage 4 (advice, E19 and E10 on 31
    seeds) is then run for (8, .53, .74) as that design states, by `advice`, and reported by `report`.
  Nothing is adopted. A default changes only by David's decision.

Run: LDA_SCRATCH_DIR=<scratch> python3 diag/row408_confirm.py go [hours] | report | advice [hours]
"""
import json
import os
import sys
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import row408_joint_rescore as M  # noqa: E402

os.environ["LAB_SPENT_41_61"] = "1"  # after the imports: only the lab's job checks read it

C = "N8S0p53Q0p74"
S_EXT = tuple(range(41, 58))
S48 = M.S31 + S_EXT
OUT = M.OUT / "confirm"


def go(hours=12):
    deadline = time.time() + float(hours) * 3600
    L = M.lab()
    jobs = M.J(L, "PAT", "REL", S_EXT) + M.J(L, "PAT", C, S_EXT)
    if not M._run(L, jobs, deadline, portable=True):
        return print("chunk ended; run go again", flush=True)
    print("confirm runs done; run report", flush=True)


def advice(hours=24):
    deadline = time.time() + float(hours) * 3600
    L = M.lab()
    assert json.loads((OUT / "confirm.json").read_text())["verdict"].endswith("ADMISSIBLE AT 48 SEEDS"), "not admissible"
    jobs = M.J(L, "E19", "REL", M.S31) + M.J(L, "E10", "REL", M.S31) + M.J(L, "E19", C, M.S31) \
        + M.J(L, "E10", C, M.S31) + M.J(L, "E19", "INERT", (0,))
    if not M._run(L, jobs, deadline):
        return print("chunk ended; run advice again", flush=True)
    print("advice runs done; run report", flush=True)


def report():
    L = M.lab()
    want = M.ALL_CELLS[C]
    bad = []
    for cell in ("REL", C):
        for r in M.recs(L, "PAT", cell, S_EXT):
            t = r["stats"]["took"]
            w = want if cell == C else M.CURRENT
            if any(abs(t[k] - w[k]) > 1e-12 for k in M.CONSTS) or any(t[k] != v for k, v in M.REL.items()):
                bad.append(f"{cell} seed {r['seed']}")
    old = json.loads((M.OUT / "report.json").read_text())
    c3 = old["commit"] == L.meta["commit"]
    floor = {"C1_took": not bad, "C1_bad": bad, "C3_same_lab_commit": c3}
    g = M.guard(L, ["REL", C], S48)
    x = g["cells"][C]
    v = x["verdict"]
    floor["C2_G3_pass"] = x.get("G3", {}).get("pass")
    if bad or not c3:
        verdict = "ROW 408 CONFIRM (8, .53, .74): NOT READ (FLOOR)"
    elif v == "ADMISSIBLE":
        verdict = "ROW 408 CONFIRM (8, .53, .74): ADMISSIBLE AT 48 SEEDS"
    else:
        keys = x["inadmissible_keys"] if v == "INADMISSIBLE" else x["unresolved_keys"]
        verdict = f"ROW 408 CONFIRM (8, .53, .74): {v} AT {', '.join(keys)} (48 SEEDS)"
    out = {"label": "DEVELOPMENT EVIDENCE ON SPENT SEEDS; chosen after reading; a proposal, nothing adopted",
           "lab_commit": L.meta["commit"], "seeds": list(S48), "floor": floor, "verdict": verdict,
           "a3_line": M.a3_line(C, x), "keys": {k: {q: r[q] for q in ("verdict", "away_sd", "ci_sd", "band", "rel_mean",
                                                                     "cell_mean", "eligible", "crossed")}
                                              for k, r in x["keys"].items() if r["eligible"] or k in x["unresolved_keys"]
                                              or k in x["inadmissible_keys"]},
           "G3": x.get("G3"), "why": x.get("why")}
    print(verdict, flush=True)
    if verdict.endswith("ADMISSIBLE AT 48 SEEDS"):
        V, _ = M.values(L, ["REL", C])
        T = M.R408.targets()
        r = M.RS.score({c: [c] for c in ("REL", C)}, {c: {t: V[c][t] for t in T} for c in ("REL", C)}, T,
                       n_boot=M.NBOOT, seed=M.BOOT_SEED)
        p = {c: r["families"][c]["posterior"] for c in ("REL", C)}
        out["likelihood"] = {"posterior": p, "top": r["top"]}
        out["likelihood_line"] = f"ROW 408 CONFIRM LIKELIHOOD: (8, .53, .74) p {p[C]:.3f} v REL p {p['REL']:.3f}"
        print(out["likelihood_line"], flush=True)
        if M.have(L, "E19", C, M.S31) and M.have(L, "E10", C, M.S31):
            af = M.advice_floor(L, C)
            out["advice_floor"] = af
            if all(af["ok"].values()):
                out["advice"] = M.advice(L, C)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "confirm.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
    md = ["# Row 408 confirmation: (8, .53, .74) at 48 seeds", "", out["label"] + ".", "", "## Verdict", "", verdict, ""]
    if "likelihood_line" in out:
        md += [out["likelihood_line"], ""]
    if "advice" in out:
        md += ["## Advice (E19; E10 beside)", "", out["advice"]["spec"]["verdict"], out["advice"]["spec"]["E10_line"], ""]
    md += ["## Guard", "", out["a3_line"], "", f"Why: {out['why']}", "", "## Floor", "", json.dumps(floor), ""]
    (OUT / "confirm.md").write_text("\n".join(md))
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    {"go": lambda: go(*a[1:2]), "report": report, "advice": lambda: advice(*a[1:2])}[a[0]]()
