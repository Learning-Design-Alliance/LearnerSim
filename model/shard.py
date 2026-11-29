"""
Run one shard of a job list and push its outputs as it goes, so a reclaimed container loses minutes.

A job list has one `patterns.py` command per line with TAG=<tag> (as `sensitivity.py jobs` prints). Lines
are split by number: shard K of M takes lines with index % M == K. A job whose output JSON already exists
(in the checkout, or pushed earlier to the branch) is skipped, so a rerun resumes. Every PUSH_EVERY
finished jobs, the outputs are committed to BRANCH and pushed.

    python3 sensitivity.py jobs > /tmp/jobs.sh
    python3 shard.py /tmp/jobs.sh K M sens-shard-K

Launch it as a tracked background task (not `nohup ... &`): an untracked process dies when an idle
container is reclaimed.
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
PUSH_EVERY = 8
TRAILER = "\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"


def output(line: str) -> Path:
    tag = re.search(r"TAG=(\S+)", line).group(1)
    seed = re.search(r"--seed (\d+)", line).group(1)
    return OUT / f"patterns-v7k-ee-{tag}-seed{seed}.json"


def git(*args, check=True):
    return subprocess.run(["git", *args], cwd=HERE, check=check, capture_output=True, text=True)


GATE, BAD = os.environ.get("SHARD_GATE"), os.environ.get("SHARD_BAD")


def gate_open(wait: bool) -> bool:
    """PROCESS 38: with SHARD_GATE set (rent.py's overlapped self-check), nothing is pushed until the gate file exists;
    if SHARD_BAD appears the machine failed its self-check and no output is pushed at all."""
    if not GATE:
        return True
    while True:
        if BAD and (HERE / BAD).exists():
            return False
        if (HERE / GATE).exists():
            return True
        if not wait:
            return False
        time.sleep(10)


def push(branch: str, note: str, final: bool = False):
    """The final push always commits: its "complete" message is what watchers and `rent.py reap` read."""
    if not gate_open(wait=final):
        return
    files = [str(p.relative_to(HERE)) for p in OUT.glob("patterns-v7k-ee-*-seed*.json") if "-selfcheck-" not in p.name]
    git("add", "--", *files)
    if git("diff", "--cached", "--quiet", check=False).returncode == 0 and not final:
        return
    git("commit", "-q", "--allow-empty", "-m", f"{note} (outputs only){TRAILER}")
    for wait in (2, 4, 8, 16, 0):
        if git("push", "-q", "origin", f"HEAD:{branch}", check=False).returncode == 0:
            return
        time.sleep(wait)
    print("push failed; outputs stay committed locally", flush=True)


def main():
    jobs_file, k, m, branch = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    (OUT / "consolidate").mkdir(parents=True, exist_ok=True)
    if git("fetch", "-q", "origin", branch, check=False).returncode == 0:  # resume from an earlier push
        git("checkout", "-q", "-B", branch, "FETCH_HEAD")
    else:
        git("checkout", "-q", "-B", branch)
    lines = [l.strip() for l in Path(jobs_file).read_text().splitlines() if l.strip()]
    todo = [l for i, l in enumerate(lines) if i % m == k and not output(l).exists()]
    print(f"shard {k}/{m}: {len(todo)} to run", flush=True)
    done = failed = 0
    with ThreadPoolExecutor(int(os.environ.get("SHARD_WORKERS") or 0) or os.cpu_count() or 4) as pool:
        futs = {pool.submit(subprocess.run, l, shell=True, cwd=HERE): l for l in todo}
        for f in as_completed(futs):
            ok = output(futs[f]).exists()
            done += ok
            failed += not ok
            if not ok:
                print("FAILED", futs[f], flush=True)
            if done and done % PUSH_EVERY == 0 and ok:
                push(branch, f"Shard {k}/{m}: {done} of {len(todo)}")
    push(branch, f"Shard {k}/{m}: complete, {done} of {len(todo)}", final=True)
    print(f"shard {k}/{m}: {done} done, {failed} failed", flush=True)


if __name__ == "__main__":
    main()
