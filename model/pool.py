"""
A pool of long-lived rented workers over one shared job queue (David, 6 Nov 2026).

Why: DigitalOcean bills a droplet by the started hour, so a machine created for a 15-minute job and destroyed pays a
full hour for 15 minutes of work, plus boot and clone every time. David: "Instead of spinning up a machine to do a 15
min task, we can queue up tasks that use as many of those cores for as much of the hour as possible." So workers boot
once (install the pins, clone, self-check) and then take job after job from a queue until it is empty, and an idle
worker leaves only just before its current billed hour ends.

The queue is the git branch `pool-queue` of this repository (an orphan branch: no code, only job files):

    queue/<job-id>.json             waiting
    claimed/<worker>/<job-id>.json  running on that worker
    done/<job-id>.json              finished, outputs pushed (the record names the commit and branch)
    failed/<job-id>.json            ran and failed, or its outputs were missing; never retried by itself
    workers/<worker>.json           each worker's record: cores, t0, deadline, running jobs, state
    selfcheck/<worker>.json         each worker's self-check result (host, CPU, differing stats, largest difference)

A claim is atomic because a push is: the claiming commit moves the job file from queue/ to claimed/<worker>/, and a
push rejected as non-fast-forward means another worker (or a submit) moved the branch first; the worker re-pulls and
picks again, so two workers can never both hold one job. Every queue write is such a transaction (fetch, reset to the
remote head, apply, commit, push, retry), so writes from submits, workers and the reaper never merge by hand.

A job file (written by `rent.py submit`):
    id, study (path from the repository root, the job's working directory), command (bash), outputs (paths or globs
    relative to the study), cores (1 = single-core, several run side by side; N = needs N cores; 0 = the whole
    machine), sealed (false, or a gate id: every output must then lie under out/sealed/<gate-id>/, the log is written
    there too, and no record or status line carries any of its output), branch (where outputs are pushed), ref and
    ref_branch (the commit the job runs at, and a branch holding it), sparse (folders to check out), pip (extra
    packages, installed under the pins as constraints), est_minutes (optional, for planning and the deadline),
    submitted_at, submitted_by.

Outputs are pushed the way shard.py pushes them, as an outputs-only commit on the job's branch, built with git plumbing
onto the branch's current head (or the job's ref when the branch is new) so jobs pushing to one branch never conflict.

Billing: a worker knows t0 (the launch time, taken just before the droplet is created, so its idea of elapsed time is
never short of DigitalOcean's) and its --hours deadline. When nothing runs and no job it can take is queued, it waits,
polling, until MARGIN seconds before the current billed hour ends, then records `exited` and powers off; `rent.py reap`
deletes it (a powered-off droplet bills until deleted, so run `rent.py reap --watch` beside a pool). Near the deadline
it stops claiming, and the boot script's `shutdown -h` is the hard ceiling.

PROCESS 38 (compute early, read late): jobs start at once beside the boot self-check, on all cores but one; no output
is pushed until SHARD_GATE exists, and if SHARD_BAD appears the running jobs are killed, every job the worker holds goes
back to the queue unread, and the worker exits.

    python3 pool.py work <worker> --queue DIR --jobs DIR --src-branch B [--t0 T] [--deadline T] [--poweroff]
    (run by the boot script that `rent.py pool up` writes; the clone URL comes from POOL_CLONE_URL)

Reads no corpus. A job that reads one says so in its own script.
"""
from __future__ import annotations

import datetime as dt
import glob
import json
import os
import random
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import time
from pathlib import Path

QUEUE_BRANCH = "pool-queue"
MARGIN = 300          # an idle worker leaves this many seconds before its billed hour ends
POLL = 30             # seconds between queue checks while something runs or the hour is young
TRAILER = "\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
IDENT = {"GIT_AUTHOR_NAME": "Claude", "GIT_AUTHOR_EMAIL": "noreply@anthropic.com",
         "GIT_COMMITTER_NAME": "Claude", "GIT_COMMITTER_EMAIL": "noreply@anthropic.com"}
# the pre-commit hook's credential patterns (PROCESS 41): no job file or record may carry one
CRED = re.compile(r"dop_v1_[0-9a-f]{20,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|"
                  r"sk-(or-|proj-)?[A-Za-z0-9_-]{30,}|hf_[A-Za-z0-9]{30,}|xox[bpas]-[A-Za-z0-9-]{20,}|AKIA[0-9A-Z]{16}|"
                  r"-----BEGIN [A-Z ]*PRIVATE KEY-----|rpa_[A-Za-z0-9]{30,}|x-access-token:[^@\s]+@")


def iso(t: float) -> str:
    return dt.datetime.fromtimestamp(t, dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def git(cwd, *args, check=True, env=None, input=None):
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, input=input,
                       env={**os.environ, **IDENT, **(env or {})})
    if check and r.returncode:
        raise RuntimeError(f"git {args[0]} failed: {scrub(r.stderr.strip())[:300]}")
    return r


def scrub(s: str) -> str:
    return CRED.sub("<redacted>", s)


def check_clean(obj) -> None:
    if CRED.search(json.dumps(obj)):
        raise SystemExit("refused: a job or record looks like it carries a credential (pattern match; nothing printed)")


def sealed_prefix(job) -> str | None:
    return f"out/sealed/{job['sealed']}/" if job.get("sealed") else None


def validate(job) -> None:
    for k in ("id", "study", "command", "outputs", "branch", "ref", "ref_branch"):
        if not job.get(k):
            raise SystemExit(f"job {job.get('id', '?')}: missing {k}")
    if not isinstance(job.get("cores", 1), int) or job.get("cores", 1) < 0:
        raise SystemExit(f"job {job['id']}: cores must be a whole number >= 0 (0 = the whole machine)")
    pre = sealed_prefix(job)
    for o in job["outputs"]:
        if o.startswith("/") or ".." in Path(o).parts:
            raise SystemExit(f"job {job['id']}: output {o} must be a path inside the study")
        if pre and not o.startswith(pre):
            raise SystemExit(f"job {job['id']}: sealed job's output {o} is not under {pre} (PROCESS 38)")
    check_clean(job)


class Queue:
    """A checkout of the queue branch. Every write is a transaction that a rejected push retries from the remote."""

    def __init__(self, dir, branch: str = QUEUE_BRANCH, remote: str = "origin"):
        self.dir, self.branch, self.remote = Path(dir), branch, remote

    # --- setup -------------------------------------------------------------------------------------------------
    @classmethod
    def worktree(cls, repo, dir, branch: str = QUEUE_BRANCH) -> "Queue":
        """A session's queue: a detached worktree of the session's own repository (its own index, so no lock on the
        session's index), kept outside the repository."""
        dir = Path(dir)
        if not (dir / ".git").exists():
            dir.parent.mkdir(parents=True, exist_ok=True)
            git(repo, "worktree", "prune", check=False)
            git(repo, "worktree", "add", "-q", "--no-checkout", "--detach", str(dir))
        return cls(dir, branch)

    @classmethod
    def clone(cls, url, dir, branch: str = QUEUE_BRANCH) -> "Queue":
        dir = Path(dir)
        if not (dir / ".git").exists():
            git(None, "init", "-q", str(dir))
            git(dir, "remote", "add", "origin", url)
        return cls(dir, branch)

    def fetch(self) -> bool:
        return git(self.dir, "fetch", "-q", *_depth(self.dir, 50), self.remote,
                   f"+refs/heads/{self.branch}", check=False).returncode == 0

    def sync(self) -> bool:
        """Reset the checkout to the remote head of the queue branch; False if the branch does not exist yet."""
        if not self.fetch():
            return False
        git(self.dir, "checkout", "-q", "-f", "--detach", "FETCH_HEAD")
        git(self.dir, "clean", "-q", "-fd")
        return True

    def _root(self):
        """An orphan root commit holding only a README, built with plumbing (no branch switch, no index of anyone's)."""
        readme = ("# Pool queue\n\nJob files for `rent.py pool` (model/pool.py). Written only by "
                  "rent.py and the pool workers; never edit by hand.\n")
        blob = git(self.dir, "hash-object", "-w", "--stdin", input=readme).stdout.strip()
        tree = git(self.dir, "mktree", input=f"100644 blob {blob}\tREADME.md\n").stdout.strip()
        c = git(self.dir, "commit-tree", tree, "-m", "Pool queue: start" + TRAILER).stdout.strip()
        git(self.dir, "checkout", "-q", "-f", "--detach", c)

    def ensure(self):
        """Create the branch on the remote if it does not exist (a racing creator just wins; we then sync)."""
        for _ in range(5):
            if self.sync():
                return
            self._root()
            if git(self.dir, "push", "-q", self.remote, f"HEAD:refs/heads/{self.branch}", check=False).returncode == 0:
                return
        raise RuntimeError("could not create or fetch the queue branch")

    # --- transactions ------------------------------------------------------------------------------------------
    def transact(self, fn, msg: str, tries: int = 12):
        """fn(dir) changes files and returns a result (None = nothing to write). Commit and push; on a rejected push
        re-pull from the remote and run fn again on the fresh state."""
        for attempt in range(tries):
            if not self.sync():
                self.ensure()
            result = fn(self.dir)
            if result is None:
                return None
            git(self.dir, "add", "-A", ".")
            if git(self.dir, "diff", "--cached", "--quiet", check=False).returncode == 0:
                return result
            git(self.dir, "commit", "-q", "--no-gpg-sign", "-m", msg + TRAILER)
            if git(self.dir, "push", "-q", self.remote, f"HEAD:refs/heads/{self.branch}", check=False).returncode == 0:
                return result
            time.sleep(min(8, 0.2 * 2 ** attempt) * random.random())  # someone else moved the branch: re-pull
        raise RuntimeError(f"queue write '{msg}' was rejected {tries} times")

    # --- reads (on the last synced state) ----------------------------------------------------------------------
    def jobs(self, where: str = "queue") -> list:
        return [json.loads(p.read_text()) for p in sorted((self.dir / where).glob("**/*.json"))]

    def workers(self) -> dict:
        return {p.stem: json.loads(p.read_text()) for p in sorted((self.dir / "workers").glob("*.json"))}

    # --- operations ---------------------------------------------------------------------------------------------
    def add(self, jobs: list):
        for j in jobs:
            validate(j)

        def fn(d):
            (d / "queue").mkdir(exist_ok=True)
            for j in jobs:
                (d / "queue" / f"{j['id']}.json").write_text(json.dumps(j, indent=1, sort_keys=True) + "\n")
            return [j["id"] for j in jobs]
        return self.transact(fn, f"Pool queue: submit {len(jobs)} job(s) for {jobs[0]['study']}")

    def claim(self, worker: str, free: int, total: int, idle: bool, time_left: float | None = None):
        """Move the oldest job this worker can run now into claimed/<worker>/; None if there is none."""
        def fn(d):
            for p in sorted((d / "queue").glob("*.json")):
                j = json.loads(p.read_text())
                need = j.get("cores", 1)
                if need > total:
                    continue                                     # too big for this machine; leave it for a bigger one
                if (need == 0 and not idle) or need > free:
                    continue
                if time_left is not None and j.get("est_minutes") and j["est_minutes"] * 60 > time_left:
                    continue                                     # would not finish before the --hours deadline
                j.update(claimed_by=worker, claimed_at=iso(time.time()))
                (d / "claimed" / worker).mkdir(parents=True, exist_ok=True)
                (d / "claimed" / worker / p.name).write_text(json.dumps(j, indent=1, sort_keys=True) + "\n")
                p.unlink()
                return j
            return None
        return self.transact(fn, f"Pool queue: {worker} claims a job")

    def finish(self, worker: str, job_id: str, result: dict):
        check_clean(result)

        def fn(d):
            src = d / "claimed" / worker / f"{job_id}.json"
            if not src.exists():
                return None                                      # requeued by the reaper meanwhile: nothing to record
            j = {**json.loads(src.read_text()), **result}
            dest = d / ("done" if result.get("status") == "done" else "failed") / f"{job_id}.json"
            dest.parent.mkdir(exist_ok=True)
            dest.write_text(json.dumps(j, indent=1, sort_keys=True) + "\n")
            src.unlink()
            return j
        return self.transact(fn, f"Pool queue: {worker} {result.get('status')} {job_id}")

    def requeue(self, worker: str, ids: list | None = None, why: str = ""):
        """Move a worker's claimed jobs (all, or these ids) back to queue/ unread."""
        def fn(d):
            moved = []
            for p in sorted((d / "claimed" / worker).glob("*.json")):
                if ids is not None and p.stem not in ids:
                    continue
                j = json.loads(p.read_text())
                for k in ("claimed_by", "claimed_at"):
                    j.pop(k, None)
                j["requeued"] = j.get("requeued", []) + [{"from": worker, "at": iso(time.time()), "why": why}]
                (d / "queue").mkdir(exist_ok=True)
                (d / "queue" / p.name).write_text(json.dumps(j, indent=1, sort_keys=True) + "\n")
                p.unlink()
                moved.append(p.stem)
            return moved or None
        return self.transact(fn, f"Pool queue: requeue {worker}'s jobs ({why})") or []

    def record(self, worker: str, rec: dict, where: str = "workers"):
        check_clean(rec)

        def fn(d):
            (d / where).mkdir(exist_ok=True)
            (d / where / f"{worker}.json").write_text(json.dumps(rec, indent=1, sort_keys=True) + "\n")
            return rec
        return self.transact(fn, f"Pool queue: {worker} {where} {rec.get('state', '')}".rstrip())


def _depth(repo, n: int) -> list:
    """["--depth", n] only when `repo` is already a shallow clone. A depth-limited fetch into a full clone writes
    .git/shallow and turns it shallow: on 12 Nov this happened four times to the shared checkout (10:38, 12:35, 13:21,
    14:38 UTC), which made return NOT JUDGED and broke target_registry's timing checks."""
    r = subprocess.run(["git", "-C", str(repo), "rev-parse", "--is-shallow-repository"], capture_output=True, text=True)
    return ["--depth", str(n)] if r.stdout.strip() == "true" else []


def commit_onto(repo, files: dict, msg: str, branch: str, base: str, tries: int = 8) -> str:
    """Push an outputs-only commit to `branch`: the files {path in repo: local file} added onto the branch's current
    head (or onto `base` when the branch is new), built in a private index so concurrent pushers never conflict."""
    for attempt in range(tries):
        parent = base
        if git(repo, "fetch", "-q", *_depth(repo, 1), "origin", f"+refs/heads/{branch}", check=False).returncode == 0:
            parent = git(repo, "rev-parse", "FETCH_HEAD").stdout.strip()
        with tempfile.TemporaryDirectory() as tmp:
            env = {"GIT_INDEX_FILE": str(Path(tmp) / "index")}
            git(repo, "read-tree", parent, env=env)
            for path, local in sorted(files.items()):
                blob = git(repo, "hash-object", "-w", str(local)).stdout.strip()
                git(repo, "update-index", "--add", "--cacheinfo", f"100644,{blob},{path}", env=env)
            tree = git(repo, "write-tree", env=env).stdout.strip()
        c = git(repo, "commit-tree", tree, "-p", parent, "-m", msg + TRAILER).stdout.strip()
        if git(repo, "push", "-q", "origin", f"{c}:refs/heads/{branch}", check=False).returncode == 0:
            return c
        time.sleep(min(8, 0.2 * 2 ** attempt) * random.random())
    raise RuntimeError(f"push to {branch} rejected {tries} times")


class Worker:
    def __init__(self, name: str, queue: Queue, clone_url: str, jobs_dir, cores: int | None = None,
                 t0: float | None = None, deadline: float | None = None, margin: float = MARGIN, poll: float = POLL,
                 clock=time.time, sleep=time.sleep, gate: str | None = None, bad: str | None = None,
                 partial_clone: bool = True, poweroff: bool = False, python: str = sys.executable,
                 constraints: str | None = None, selfcheck_json: str | None = None, beat_every: float | None = None):
        self.name, self.q, self.url, self.jobs_dir = name, queue, clone_url, Path(jobs_dir)
        self.cores = cores or os.cpu_count() or 1
        self.clock, self.sleep, self.margin, self.poll = clock, sleep, margin, poll
        self.t0 = clock() if t0 is None else t0
        self.deadline = deadline
        self.gate, self.bad = gate, bad
        self.partial, self.poweroff, self.python, self.constraints = partial_clone, poweroff, python, constraints
        self.selfcheck_json = selfcheck_json
        self.beat_every = beat_every   # seconds; None: no heartbeat (rent.py reaps on stale beats only when it is set)
        self.last_beat = None
        self.running = {}   # job id -> (job, Popen, dir, started)
        self.held = {}      # job id -> (job, exit code, dir, started, ended): finished before the gate opened
        self.ran = []       # ids this worker finished (for tests and the exit record)
        self.gate_reported = False

    # --- billing -----------------------------------------------------------------------------------------------
    def hour_left(self, t: float) -> float:
        """Seconds until the current billed hour (counted from t0) ends."""
        return 3600 - ((t - self.t0) % 3600)

    def billed_hours(self, t: float) -> int:
        return max(1, int((t - self.t0) // 3600) + 1)

    # --- the self-check gate (PROCESS 38) ----------------------------------------------------------------------
    def gate_state(self) -> str:
        if not self.gate:
            return "ok"
        if self.bad and Path(self.bad).exists():
            return "bad"
        return "ok" if Path(self.gate).exists() else "pending"

    def used(self) -> int:
        u = sum(self.cores if j.get("cores", 1) == 0 else j.get("cores", 1) for j, *_ in self.running.values())
        return u + (1 if self.gate_state() == "pending" else 0)  # the self-check holds one core while it runs

    def rec(self, state: str, **extra) -> dict:
        t = self.clock()
        return {"worker": self.name, "state": state, "cores": self.cores, "t0": iso(self.t0),
                "deadline": iso(self.deadline) if self.deadline else None, "billed_hours": self.billed_hours(t),
                "running": sorted(self.running), "held": sorted(self.held), "finished": len(self.ran),
                "updated": iso(t), **({"beat_every": self.beat_every} if self.beat_every else {}), **extra}

    # --- one job -----------------------------------------------------------------------------------------------
    def start(self, job: dict):
        d = self.jobs_dir / job["id"]
        shutil.rmtree(d, ignore_errors=True)
        args = ["clone", "-q", "--depth", "1", "--branch", job["ref_branch"]]
        if self.partial:
            args += ["--filter=blob:none", "--sparse"]
        log_rel = (sealed_prefix(job) or "out/") + f"pool-logs/{job['id']}.txt"
        study = d / job["study"]
        try:
            git(None, *args, self.url, str(d))
            if self.partial:
                git(d, "sparse-checkout", "set", *(job.get("sparse") or [job["study"]]))
            if git(d, "rev-parse", "HEAD").stdout.strip() != job["ref"]:
                git(d, "fetch", "-q", "--depth", "1", "origin", job["ref"])
                git(d, "checkout", "-q", "--detach", job["ref"])
            (study / log_rel).parent.mkdir(parents=True, exist_ok=True)
            log = open(study / log_rel, "w")
            if job.get("pip"):
                pip = [self.python, "-m", "pip", "install", "-q", *job["pip"]]
                if self.constraints:
                    pip[4:4] = ["-c", self.constraints]          # the pins stay the pins (SETUP 1)
                subprocess.run(pip, stdout=log, stderr=subprocess.STDOUT, check=True)
        except (RuntimeError, OSError, subprocess.CalledProcessError) as e:
            self.complete(job, d, None, self.clock(), self.clock(), error=f"setup failed: {scrub(str(e))[:300]}")
            return
        env = {**os.environ, "OMP_NUM_THREADS": "1", "OPENBLAS_NUM_THREADS": "1", "MKL_NUM_THREADS": "1",
               "POOL_CORES": str(self.cores - 1 if job.get("cores", 1) == 0 and self.gate_state() == "pending"
                                 else (self.cores if job.get("cores", 1) == 0 else job.get("cores", 1))),
               "POOL_JOB_ID": job["id"]}
        env.pop("POOL_CLONE_URL", None)                          # a job never sees the clone URL (it carries the token)
        p = subprocess.Popen(["bash", "-c", job["command"]], cwd=study, stdout=log, stderr=subprocess.STDOUT,
                             env=env, start_new_session=True)
        log.close()
        self.running[job["id"]] = (job, p, d, self.clock())
        print(f"{iso(self.clock())} start {job['id']} ({job.get('cores', 1)} core(s))", flush=True)

    def complete(self, job, d, code, started, ended, error: str | None = None):
        """Push the outputs (and the log) to the job's branch and record the job done or failed."""
        study, pre = d / job["study"], sealed_prefix(job)
        log_rel = (pre or "out/") + f"pool-logs/{job['id']}.txt"
        files, missing = {}, []
        for o in job["outputs"]:
            hits = sorted(glob.glob(str(study / o), recursive=True))
            hits = [h for h in hits if Path(h).is_file()]
            if not hits:
                missing.append(o)
            for h in hits:
                files[f"{job['study']}/{Path(h).relative_to(study)}"] = h
        if (study / log_rel).exists():
            files[f"{job['study']}/{log_rel}"] = str(study / log_rel)
        ok = error is None and code == 0 and not missing
        result = {"status": "done" if ok else "failed", "exit": code, "worker": self.name, "started": iso(started),
                  "ended": iso(ended), "minutes": round((ended - started) / 60, 2), "missing": missing,
                  "pushed": sorted(files)}
        if error:
            result["error"] = error
        if files and (d / ".git").exists():
            try:
                kind = "sealed outputs" if pre else "outputs"
                result["commit"] = commit_onto(d, files, f"Pool job {job['id']} ({job['study']}): {kind} only",
                                               job["branch"], job["ref"])
            except RuntimeError as e:
                result.update(status="failed", error=f"push failed: {scrub(str(e))[:300]}")
        if not pre and (study / log_rel).exists():           # a sealed job's log is never read into a record
            result["log_tail"] = scrub("\n".join((study / log_rel).read_text(errors="replace").splitlines()[-15:]))
        self.q.finish(self.name, job["id"], result)
        self.ran.append(job["id"])
        shutil.rmtree(d, ignore_errors=True)
        print(f"{iso(self.clock())} {result['status']} {job['id']}"
              f"{'' if ok else ' (exit %s, missing %s)' % (code, missing)}", flush=True)

    # --- the loop ----------------------------------------------------------------------------------------------
    def step(self) -> str | None:
        """One pass: collect finished jobs, push what the gate allows, claim what fits. Returns an exit reason or None."""
        for jid, (job, p, d, started) in list(self.running.items()):
            if p.poll() is not None:
                del self.running[jid]
                self.held[jid] = (job, p.returncode, d, started, self.clock())
        g = self.gate_state()
        if g == "bad":
            for job, p, d, _ in self.running.values():
                try:
                    os.killpg(p.pid, signal.SIGKILL)
                except (ProcessLookupError, PermissionError):
                    pass
            ids = sorted(set(self.running) | set(self.held))
            self.running, self.held = {}, {}
            self.q.requeue(self.name, ids, why="self-check differs; nothing of this worker's was pushed")
            self.report_selfcheck()
            return "self-check differs"
        if g == "ok":
            self.report_selfcheck()
            for jid, (job, code, d, started, ended) in list(self.held.items()):
                del self.held[jid]
                self.complete(job, d, code, started, ended)
        t = self.clock()
        stopping = self.deadline is not None and t >= self.deadline - self.margin
        if not stopping:
            while self.used() < self.cores:
                left = None if self.deadline is None else self.deadline - t
                idle = not self.running and not self.held
                j = self.q.claim(self.name, self.cores - self.used(), self.cores, idle, left)
                if not j:
                    break
                self.q.record(self.name, self.rec("working", current=j["id"]))
                self.start(j)
        if self.running or self.held:
            return None
        if stopping:
            return "deadline"
        if self.hour_left(t) <= self.margin:
            return f"queue empty at the end of billed hour {self.billed_hours(t)}"
        return None

    def report_selfcheck(self):
        if self.gate_reported or not self.selfcheck_json or not Path(self.selfcheck_json).exists():
            return
        try:
            self.q.record(self.name, json.loads(Path(self.selfcheck_json).read_text()), where="selfcheck")
            self.gate_reported = True
        except (ValueError, RuntimeError):
            pass

    def run(self) -> str:
        self.jobs_dir.mkdir(parents=True, exist_ok=True)
        self.q.ensure()
        self.q.record(self.name, self.rec("up"))
        idle_since = None
        while True:
            why = self.step()
            if why:
                break
            if not self.running and not self.held:
                if idle_since is None:
                    idle_since = self.clock()
                    self.q.record(self.name, self.rec("idle"))
            else:
                idle_since = None
            if self.beat_every and (self.last_beat is None or self.clock() - self.last_beat >= self.beat_every):
                try:   # the heartbeat: a record update; a failed push is retried on the next beat, never fatal
                    self.q.record(self.name, self.rec("working" if self.running or self.held else "idle"))
                except (RuntimeError, OSError):
                    pass
                self.last_beat = self.clock()
            # sleep the poll, but never past the moment an idle worker must leave
            nap = self.poll
            if not self.running and not self.held:
                nap = max(1.0, min(nap, self.hour_left(self.clock()) - self.margin))
            self.sleep(nap)
        self.q.record(self.name, self.rec("exited", reason=why, exited_at=iso(self.clock())))
        print(f"{iso(self.clock())} exit: {why}", flush=True)
        if self.poweroff:
            subprocess.run(["shutdown", "-h", "now"], check=False)
        return why


def main():
    a = sys.argv[1:]
    if not a or a[0] != "work":
        raise SystemExit(__doc__)
    opt = {a[i]: a[i + 1] for i in range(2, len(a) - 1) if a[i].startswith("--") and not a[i + 1].startswith("--")}
    url = os.environ.get("POOL_CLONE_URL")
    if not url:
        raise SystemExit("POOL_CLONE_URL is not set")
    q = Queue.clone(url, opt["--queue"])
    w = Worker(a[1], q, url, opt["--jobs"], t0=float(opt["--t0"]) if "--t0" in opt else None,
               deadline=float(opt["--deadline"]) if "--deadline" in opt else None,
               gate=os.environ.get("SHARD_GATE"), bad=os.environ.get("SHARD_BAD"), poweroff="--poweroff" in a,
               constraints=opt.get("--constraints"), selfcheck_json=opt.get("--selfcheck-json"),
               margin=float(opt.get("--margin", MARGIN)),
               beat_every=float(opt["--beat-every"]) if "--beat-every" in opt else None)
    w.run()


if __name__ == "__main__":
    main()
