"""The committed example reports are as new as the simulator (model/evaluator/out/).

The five example reports were once not simulated again for over a month while the simulator's defaults changed, and two of their answers came to be the other way round. Each report now holds the default world's scores
on its first seed (`first_seed`), and this check simulates them again.

  N1 every report's scores on its first seed are what the simulator gives today
  N2 every report ran the worlds that its design runs today, on the seeds and learners its design names
  PLANTED FAULT with one default moved in this check's own process (FAIL_LEARN .5 to .6), N1 says that the report is old

A switch that is added and left off changes no score, so it doesn't trip this. A change that moves only another world, or another seed, isn't seen.
When it fails: `python3 model/evaluator/evaluate.py run && python3 model/evaluator/evaluate.py aggregate` (about half an hour on two cores), then read what the reports now say, and mend model/evaluator/README.md's table.

Simulated learners on a spent seed only.
    python3 checks/test_examples_current.py          # under two minutes; exit 1 if any check fails
"""
import json
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EV = ROOT / "model" / "evaluator"
sys.path[:0] = [str(EV), str(ROOT / "model")]
PLANT = "e-single-pack-retrieval"
FAILED = []


def check(name, ok, more=""):
    print(f"{'passed' if ok else 'FAILED'}  {name}{'' if ok else '  ' + more}", flush=True)
    if not ok:
        FAILED.append(name)


def child(design, moved):
    import compile as C
    import evaluate as E
    levers = C.load_levers()
    if moved:
        levers["worlds"]["base"]["set"] = {"FAIL_LEARN": .6}
    plan = C.compile_design(C.load_spec(EV / "designs" / f"{design}.yaml"), levers)
    run = E.run_facts if plan["engine"] == "facts" else E.run_component
    print(json.dumps({"scores": E.first_seed(run(plan, "base", plan["run"]["seeds"][0], levers)), "worlds": plan["worlds"], "seeds": plan["run"]["seeds"], "n": plan["run"]["n_learners"]}))


def differ(old, new):
    """The scores that aren't the same, to a millionth: arithmetic in another order may move the last digits, and a changed default moves far more."""
    if {a: set(v) for a, v in old.items()} != {a: set(v) for a, v in new.items()}:
        return ["other arms or outputs"]
    return [f"{a} {o}: {old[a][o]} then, {new[a][o]} now" for a in old for o in old[a] if (old[a][o] is None) != (new[a][o] is None) or old[a][o] is not None and abs(old[a][o] - new[a][o]) > 1e-6]


def main():
    def go(job):
        p = subprocess.run([sys.executable, __file__, "--child", *job], capture_output=True, text=True)
        if p.returncode:
            raise SystemExit(f"{job}: {p.stderr[-1500:]}")
        return json.loads(p.stdout.splitlines()[-1])
    designs = sorted(p.stem for p in (EV / "designs").glob("*.yaml"))
    jobs = [(d,) for d in designs] + [(PLANT, "moved")]
    with ThreadPoolExecutor(3) as ex:
        got = dict(zip(jobs, ex.map(go, jobs)))
    for d in designs:
        old, now = json.loads((EV / "out" / f"{d}.json").read_text()), got[d,]
        diff = differ(old.get("first_seed") or {}, now["scores"])
        check(f"N1 {d}: its scores are today's", not diff, "; ".join(diff[:3]) + ". Run the examples again (this file's first lines say how)")
        check(f"N2 {d}: its worlds, seeds and learners are today's", list(old["worlds"]) == now["worlds"] and old["run"]["seeds"] == now["seeds"] and old["run"]["n_learners"] == now["n"], "Run the examples again")
    check("PLANTED FAULT a moved default shows", bool(differ(got[PLANT,]["scores"], got[PLANT, "moved"]["scores"])))
    return 1 if FAILED else 0


if __name__ == "__main__":
    if "--child" in sys.argv:
        i = sys.argv.index("--child")
        child(sys.argv[i + 1], "moved" in sys.argv)
    else:
        sys.exit(main())
