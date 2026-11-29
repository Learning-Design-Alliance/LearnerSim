#!/usr/bin/env python3
"""A small job runner for contributors: it measures, checkpoints and reaps by default.

The lessons behind it are in contributing/TEST-TIERS.md ("Compute"). In short: measure a job before you place it;
record the machine on every job; run independent jobs as separate processes; write each finished job to disk at once
so a crash or a restart loses only what was running; never leave a process running when the runner stops.

    python3 contributing/runner.py measure --out m.json -- python3 model/patterns.py --seed 0
        one command, timed: wall seconds, peak memory (MB), exit code, and the machine record, appended to m.json
        (one JSON object per line). Use it on one small real unit before placing a long job.

    python3 contributing/runner.py placement m.json [--limit-mb N]
        the placement table from the measurements: job, device, seconds, peak MB, the limit it must fit under
        (default: this machine's memory limit as the cgroup reports it, which can be lower than `free` says).

    python3 contributing/runner.py run jobs.json --state DIR [--parallel 2] [--timeout-min 60] [--deadline-h 6]
                                                             [--retries 0] [--mem-per-job-mb N]
        every job in jobs.json (a list of {"id", "cmd": [...], "cwd"?, "env"?}), at most --parallel at a time. Each
        finished job is written to DIR/jobs/<id>.json at once (atomic rename); on a restart, jobs already finished are
        skipped, so rerunning the same command resumes. Each job gets RUNNER_CHECKPOINT_DIR=DIR/ckpt/<id>, kept across
        retries, for its own checkpoints. A file DIR/STOP stops new launches (running jobs finish). A job past
        --timeout-min is killed; at --deadline-h, or on Ctrl-C, SIGTERM or an error, every running job is killed and
        recorded as reaped. With --mem-per-job-mb, a plan whose parallel jobs would pass the memory limit is refused.
        The first finished result of a job is the one that counts; a retry is recorded beside it, never over it.

    python3 contributing/runner.py status --state DIR
        finished, failed, reaped and not started, per job.

Each job runs in its own process group, so killing it kills its children too. Every job gets OMP_NUM_THREADS=1 unless
its env says otherwise (the simulator's convention). Standard library only; Linux and macOS.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import signal
import subprocess
import sys
import time
from pathlib import Path


def say(*args) -> None:
    """print, except that a closed output pipe never stops the runner from reaping its jobs."""
    try:
        print(*args, flush=True)
    except (BrokenPipeError, OSError):
        pass


def machine() -> dict:
    """What a result depends on: CPU model, cores, Python, and the numerical libraries if present."""
    cpu = platform.processor() or ""
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                cpu = line.split(":", 1)[1].strip()
                break
    except OSError:
        pass
    rec = {"cpu": cpu, "cores": os.cpu_count(), "python": platform.python_version(), "system": platform.system()}
    for mod in ("numpy", "scipy", "yaml"):
        try:
            rec[mod] = __import__(mod).__version__
        except Exception:
            rec[mod] = None
    return rec


def memory_limit_mb() -> float | None:
    """This process's memory limit: the cgroup's (v2, then v1) where one is set, else physical memory."""
    for p in ("/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory/memory.limit_in_bytes"):
        try:
            v = Path(p).read_text().strip()
            if v != "max" and int(v) < 1 << 60:
                return int(v) / 2**20
        except (OSError, ValueError):
            pass
    try:
        return os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES") / 2**20
    except (ValueError, OSError, AttributeError):
        return None


def child_env(extra: dict | None) -> dict:
    env = dict(os.environ)
    env.setdefault("OMP_NUM_THREADS", "1")
    env.update({k: str(v) for k, v in (extra or {}).items()})
    return env


def start(cmd, cwd, env) -> subprocess.Popen:
    return subprocess.Popen(cmd, cwd=cwd, env=env, start_new_session=True)


def kill_group(p: subprocess.Popen) -> None:
    try:
        os.killpg(p.pid, signal.SIGTERM)
        time.sleep(2)
        os.killpg(p.pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        pass


def wait_rusage(p: subprocess.Popen, block: bool) -> tuple[int, float] | None:
    """(exit code, peak MB) once the child has ended, else None. Peak memory is the child's own maximum RSS."""
    pid, status, ru = os.wait4(p.pid, 0 if block else os.WNOHANG)
    if pid == 0:
        return None
    p.returncode = os.waitstatus_to_exitcode(status)
    peak = ru.ru_maxrss / (2**20 if sys.platform == "darwin" else 2**10)
    return p.returncode, round(peak, 1)


def write_atomic(path: Path, obj) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(obj, indent=1, sort_keys=True) + "\n")
    os.replace(tmp, path)


def cmd_measure(a) -> int:
    t = time.time()
    p = start(a.cmd, None, child_env(None))
    try:
        rc, peak = wait_rusage(p, block=True)
    except KeyboardInterrupt:
        kill_group(p)
        raise
    rec = {"job": a.name or " ".join(a.cmd), "device": a.device, "seconds": round(time.time() - t, 2),
           "peak_mb": peak, "exit": rc, "machine": machine(), "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    if a.out:
        with open(a.out, "a") as f:
            f.write(json.dumps(rec, sort_keys=True) + "\n")
    print(json.dumps(rec, indent=1))
    return rc


def cmd_placement(a) -> int:
    rows = [json.loads(l) for l in Path(a.measurements).read_text().splitlines() if l.strip()]
    limit = a.limit_mb or memory_limit_mb()
    print("| job | device | seconds per unit | peak MB | measured on | measurement file | limit MB | fits |")
    print("|---|---|---:|---:|---|---|---:|---|")
    for r in rows:
        fits = "yes" if limit and r["peak_mb"] <= limit else ("no" if limit else "unknown")
        print(f"| {r['job']} | {r['device']} | {r['seconds']} | {r['peak_mb']} | {r['machine']['cpu']} | "
              f"{a.measurements} | {round(limit) if limit else '?'} | {fits} |")
    return 0


def cmd_run(a) -> int:
    jobs = json.loads(Path(a.jobs).read_text())
    state = Path(a.state)
    (state / "jobs").mkdir(parents=True, exist_ok=True)
    limit = memory_limit_mb()
    if a.mem_per_job_mb and limit and a.mem_per_job_mb * a.parallel > limit:
        say(f"refused: {a.parallel} jobs x {a.mem_per_job_mb} MB passes the memory limit of {limit:.0f} MB")
        return 2
    done = lambda j: (state / "jobs" / f"{j['id']}.json").exists()  # noqa: E731
    todo = [j for j in jobs if not done(j)]
    attempts = {j["id"]: 0 for j in todo}
    say(f"runner: {len(jobs)} jobs, {len(jobs) - len(todo)} already finished, {len(todo)} to run, "
          f"parallel {a.parallel}, memory limit {f'{limit:.0f} MB' if limit else 'unknown'}")
    running: dict[str, tuple] = {}
    deadline = time.time() + a.deadline_h * 3600
    mach = machine()

    def reap(reason: str):
        for jid, (p, t0, j) in list(running.items()):
            kill_group(p)
            write_atomic(state / "reaped" / f"{jid}-{int(t0)}.json",
                         {"id": jid, "reaped": reason, "seconds": round(time.time() - t0, 1), "machine": mach})
            say(f"reaped {jid} ({reason})")
        running.clear()

    def on_signal(sig, _):
        raise KeyboardInterrupt(f"signal {sig}")

    signal.signal(signal.SIGTERM, on_signal)
    try:
        while todo or running:
            if time.time() > deadline:
                reap("deadline")
                say("runner: deadline reached; unfinished jobs stay unfinished and resume on the next run")
                return 1
            stop = (state / "STOP").exists()
            while todo and len(running) < a.parallel and not stop:
                j = todo.pop(0)
                attempts[j["id"]] += 1
                ck = state / "ckpt" / j["id"]
                ck.mkdir(parents=True, exist_ok=True)
                env = child_env({**(j.get("env") or {}), "RUNNER_CHECKPOINT_DIR": str(ck.resolve())})
                running[j["id"]] = (start(j["cmd"], j.get("cwd"), env), time.time(), j)
                say(f"start {j['id']} (attempt {attempts[j['id']]})")
            if stop and not running:
                say("runner: STOP file found; no new jobs launched")
                return 0
            for jid, (p, t0, j) in list(running.items()):
                res = wait_rusage(p, block=False)
                if res is None and time.time() - t0 > a.timeout_min * 60:
                    kill_group(p)
                    res = (wait_rusage(p, block=True) or (None, None))
                    res = ("timeout", res[1])
                if res is None:
                    continue
                rc, peak = res
                del running[jid]
                rec = {"id": jid, "exit": rc, "seconds": round(time.time() - t0, 1), "peak_mb": peak,
                       "attempt": attempts[jid], "machine": mach, "cmd": j["cmd"]}
                if rc == 0:
                    write_atomic(state / "jobs" / f"{jid}.json", rec)
                    say(f"done  {jid} in {rec['seconds']} s, peak {peak} MB")
                else:
                    write_atomic(state / "failed" / f"{jid}-attempt{attempts[jid]}.json", rec)
                    say(f"FAIL  {jid} ({rc}) after {rec['seconds']} s")
                    if attempts[jid] <= a.retries:
                        todo.append(j)
            time.sleep(0.5)
    except BaseException as e:
        reap(f"runner stopped: {e!r}")
        raise
    finally:
        reap("runner exit")
    n = sum(1 for j in jobs if done(j))
    say(f"runner: {n} of {len(jobs)} jobs finished")
    return 0 if n == len(jobs) else 1


def cmd_status(a) -> int:
    state = Path(a.state)
    for sub in ("jobs", "failed", "reaped"):
        files = sorted((state / sub).glob("*.json")) if (state / sub).exists() else []
        print(f"{sub:7s} {len(files)}" + "".join(f"\n  {f.stem}" for f in files[:50]))
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="what", required=True)
    m = sub.add_parser("measure")
    m.add_argument("--out")
    m.add_argument("--name")
    m.add_argument("--device", default="cpu")
    m.add_argument("cmd", nargs=argparse.REMAINDER)
    pl = sub.add_parser("placement")
    pl.add_argument("measurements")
    pl.add_argument("--limit-mb", type=float)
    r = sub.add_parser("run")
    r.add_argument("jobs")
    r.add_argument("--state", required=True)
    r.add_argument("--parallel", type=int, default=1)
    r.add_argument("--timeout-min", type=float, default=60)
    r.add_argument("--deadline-h", type=float, default=6)
    r.add_argument("--retries", type=int, default=0)
    r.add_argument("--mem-per-job-mb", type=float)
    s = sub.add_parser("status")
    s.add_argument("--state", required=True)
    a = ap.parse_args()
    if a.what == "measure":
        a.cmd = a.cmd[1:] if a.cmd[:1] == ["--"] else a.cmd
        if not a.cmd:
            ap.error("measure needs a command after --")
    return {"measure": cmd_measure, "placement": cmd_placement, "run": cmd_run, "status": cmd_status}[a.what](a)


if __name__ == "__main__":
    sys.exit(main())
