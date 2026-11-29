"""Neutral recheck (call 2): the same packet as call 1, the first reading's findings 1, 2 and 4 verbatim, and three
runs made on the branch's code (scripts and outputs given verbatim). One call through shared/llm.py."""
import sys, json, hashlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2])); import layout; sys.path.pop(0)  # noqa: E402  (model/layout.py)
sys.path.insert(0, (str(layout.REPO) + '/shared'))
import llm
H = Path(__file__).resolve().parent
p1 = (H / "prompt.txt").read_text()
packet = p1[p1.index("===== THE DIFF"):]
reply = (H / "reply.txt").read_text()
def finding(n):
    s = reply.index(f"\n{n}. **"); e = reply.index(f"\n{n + 1}. **")
    return reply[s:e].strip()
runs = "\n\n".join(f"----- {n} -----\n{(H / n).read_text()}" for n in
                   ("pool_env_job.py", "pool_env_demo.py", "lpkt_env_demo.py", "resume_matrix.py"))
outs = "\n".join(f"----- output of {n} -----\n{(H / 'demo' / o).read_text().strip()}" for n, o in
                 (("pool_env_demo.py", "pool_env_demo.out"), ("lpkt_env_demo.py", "lpkt_env_demo.out"),
                  ("resume_matrix.py (last line)", "resume_matrix.last")))
prompt = f"""You are an independent code checker. A first reading of the change below (same code, same questions)
made, among others, the three findings quoted here. Re-examine each one against the code and the runs given, and say
for each: STANDS or DOES NOT STAND, its severity (blocker / major / minor), whether it fails open or closed, and the
fix if it stands. Then give one verdict line for the whole change: exactly one of "VERDICT: CHECKED",
"VERDICT: CHECKED WITH FIXES" or "VERDICT: NOT CHECKED", with the fixes listed. NOT CHECKED only for a blocker: a
resumed fit that can differ from an uninterrupted one on the same machine, a foreign checkpoint used, a write inside
the repository, or a wrapper that deletes a checkpoint a re-run needs. Name anything else you find.

The questions the change was checked against: (1) with BENCH_FIT_CKPT_DIR unset, behaviour exactly as before; (2) with
it set, a fit killed at any point and resumed gives predictions and history identical to an uninterrupted fit;
(3) no stale or foreign checkpoint used, no write inside the repository, no filled disk, no half-B data leaving the
container; (4) the wrapper never deletes a checkpoint a later re-run needs, nor keeps one that could be wrongly
resumed.

FIRST READING, FINDINGS 1, 2 AND 4 (verbatim):
{finding(1)}

{finding(2)}

{finding(4)}

RUNS MADE ON THE BRANCH'S CODE (a scratch clone at an earlier commit; synthetic worlds only; CPU, one thread). Scripts:
{runs}

Outputs:
{outs}

THE PACKET (as in the first reading):
{packet}"""
(H / "prompt2.txt").write_text(prompt)
print("prompt2 sha256", hashlib.sha256(prompt.encode()).hexdigest(), "chars", len(prompt))
if "--send" in sys.argv:
    llm.load_key()
    meta = {}
    out = llm.call("openai/gpt-6-sol", prompt, seed=2, max_tokens=16000, temperature=None, meta=meta, provider=False)
    (H / "reply2.txt").write_text(out)
    (H / "meta2.json").write_text(json.dumps(meta, indent=1, default=str))
    print("reply chars", len(out), "model", meta.get("model"), "provider", meta.get("provider"), "finish", meta.get("finish_reason"))
