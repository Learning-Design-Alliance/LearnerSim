"""Flight 2's primary read (score_flight2.py --read), run with the full read-open gate memoised.

Why. score_flight2._sealed() and RunSrc.extra() re-run flight2.read_open(target) before every sealed file they open
. One full read_open('halfB') takes about 110 s (git history walks, and the roster's YAML read under its
tracer), and the read opens about 450 sealed files, so the gates alone took about 14 hours, with no checkpoint. The
scorer and flight2.py are pinned (code check, G5's code_sha256, G6's records), so they are not edited. This launcher
runs the pinned scorer unchanged and replaces only how often the full gate is re-run.

What it does. It imports score_flight2 (pinned, unedited) and wraps flight2.read_open, which _sealed(), RunSrc.extra()
and score() look up at call time:
  - FULL GATE: the real read_open, unchanged. While it runs, an audit hook records every file it opens and every
    directory it lists. A fingerprint is taken immediately before and immediately after it.
  - The result is reused only if the gate held AND the before and after fingerprints are equal (nothing moved while
    it ran).
  - Before every later call, the fingerprint is taken again (milliseconds). The cached answer is returned only when
    (a) the target is the same, (b) the fingerprint equals the one taken after the last full gate, and (c) that full
    gate is less than INTERVAL seconds old. Otherwise the full gate is re-run then and there, and its answer
    (refusal included) is what the scorer gets.
  - END GATE: score_flight2.strings() runs after the reading and before the result file is written. It is wrapped
    to force a full gate first, so a gate that does not hold at the end refuses: SystemExit, which score() records
    as FLIGHT 2 NOT READ: SCORER ERROR, as any _sealed() refusal would be.
The fingerprint:
  - git HEAD and `git status --porcelain=v1 -uall` of the repository (every tracked or untracked file);
  - (size, mtime_ns, ctime_ns, inode) of every file under the run's root (sealed files, cache, jobs, integrity);
  - the same stat for every file the last full gate opened, every directory it listed, and the parent directory of
    each (so a file added beside them changes the fingerprint);
  - the sha256 of MANIFEST.json and load.json.
Not seen by the cheap check, and bounded by the 30-minute full re-gate and the end gate:
  - files the gate only stat()s (no audit event) outside the repository and the run's root;
  - files read by the roster's isolated child process outside the repository.
The scorer's own per-file checks in _sealed() (1)-(4) are untouched and still run at every sealed open: the flag, the
committed load.json, the manifest's sha256 and commit state, and the file's own sha256 against the manifest.

The file must run from OUTSIDE the repository: flight2.closure() refuses a repo module that PINNED does not list. Its
committed copy is model/flight2_read_launcher.py. At start it refuses unless its own bytes
equal that committed copy, committed unchanged. Every gate decision is appended to $FLIGHT2_SCRATCH/read-launcher.jsonl
(times, kind, reason, duration, ok); the summary is printed at exit.

Usage (half-B environment sourced):
  python3 -u /path/outside/repo/flight2_read_launcher.py --read
  python3 -u /path/outside/repo/flight2_read_launcher.py --selftest   # gates only; opens no sealed file
"""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path
import layout  # noqa: E402  (model/layout.py: where things sit in this repository)

REPO = layout.REPO
WM = layout.MODEL
REL_COPY = (layout.MODEL_REL + '/flight2_read_launcher.py')
INTERVAL = 1800.0                         # seconds: a full gate at least this often, whatever the fingerprint says
EXCLUDE_PARTS = ("__pycache__",)

if Path(__file__).resolve().is_relative_to(REPO):
    raise SystemExit("refused: run the launcher from outside the repository (flight2.closure would list it)")
sys.path[:] = [str(WM)] + [p for p in sys.path[1:] if p]        # never the launcher's own folder
os.chdir(WM)


def _sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _git(*a) -> tuple:
    r = subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True,
                       env={**os.environ, "GIT_OPTIONAL_LOCKS": "0"})
    return r.returncode, r.stdout


def _self_check():
    me, copy = Path(__file__).resolve(), REPO / REL_COPY
    if sys.argv[1:] == ["--selftest"] and not copy.exists():      # the self-test runs before the copy is committed
        return _sha(me) + " (uncommitted: self-test only)"
    if not copy.is_file() or _sha(me) != _sha(copy):
        raise SystemExit(f"refused: this launcher differs from the committed copy {REL_COPY}")
    if _git("ls-files", "--error-unmatch", REL_COPY)[0] != 0 or _git("diff", "--quiet", "HEAD", "--", REL_COPY)[0] != 0:
        raise SystemExit(f"refused: {REL_COPY} is not committed unchanged")
    return _sha(me)


_self_sha = _self_check()

import flight2 as F2            # noqa: E402  (pinned, unedited)
import score_flight2 as SF      # noqa: E402  (pinned, unedited)

assert SF.F2 is F2, "the scorer's flight2 is not this flight2"
_REAL_READ_OPEN = F2.read_open
_REAL_STRINGS = SF.strings

# ---------------------------------------------------------------- what the full gate touched (audit hook)
_COLLECT = {"on": False, "files": set(), "dirs": set()}


def _audit(event, args):
    if not _COLLECT["on"]:
        return
    try:
        if event == "open":
            p = args[0]
            if isinstance(p, (str, bytes, os.PathLike)):
                _COLLECT["files"].add(os.path.abspath(os.fsdecode(p)))
        elif event in ("os.listdir", "os.scandir"):
            p = args[0]
            if isinstance(p, (str, bytes, os.PathLike)):
                _COLLECT["dirs"].add(os.path.abspath(os.fsdecode(p)))
        elif event == "glob.glob":
            _COLLECT["dirs"].add(os.path.abspath(os.path.dirname(os.fsdecode(args[0])) or "."))
    except Exception:  # noqa: BLE001  (an audit hook must never raise into the gate)
        pass


sys.addaudithook(_audit)


def _st(p: str):
    try:
        s = os.stat(p)
        return (s.st_size, s.st_mtime_ns, s.st_ctime_ns, s.st_ino)
    except OSError as e:
        return ("missing", e.errno)


SCRATCH_TOP = str(layout.scratch('')) + os.sep          # the session's scratch (half-B tree, caches) lives under /tmp: kept


def _keep(p: str) -> bool:
    """Leaves out bytecode caches, /proc /dev /sys, and the system temporary area (/tmp itself and anything under it
    outside the session's scratch): the gate and the running scorer create and delete their own temporary files
    there (the roster's isolated runs, git), which are not inputs to any gate and would force a full gate every time."""
    if p == "/tmp" or (p.startswith("/tmp/") and not p.startswith(SCRATCH_TOP)):
        return False
    return not any(x in p.split(os.sep) for x in EXCLUDE_PARTS) and not p.endswith(".pyc") \
        and not p.startswith(("/proc/", "/dev/", "/sys/"))


def fingerprint(target: str, touched: tuple) -> dict:
    P = F2.paths(target)
    root = Path(P["root"])
    tree = {}
    for d, _, fs in os.walk(root):
        tree[d] = _st(d)
        for f in fs:
            q = os.path.join(d, f)
            tree[q] = _st(q)
    files, dirs = touched
    seen = {p: _st(p) for p in sorted(files | dirs | {os.path.dirname(p) for p in files}) if _keep(p)}
    hashes = {}
    for k, fp in (("manifest", Path(P["manifests"]) / "MANIFEST.json"), ("load", Path(P["integ"]) / "load.json")):
        hashes[k] = _sha(fp) if fp.is_file() else None
    # code check c2 (blocker): git's exit codes and its own metadata are part of the fingerprint, so a git command
    # that fails (empty output) or a changed index, HEAD or ref never reads as "unchanged"
    head = _git("rev-parse", "HEAD")
    status = _git("status", "--porcelain=v1", "-uall")
    gd = REPO / ".git"
    sym = _git("symbolic-ref", "-q", "HEAD")
    # code checks c2-c5 (blockers, one class): git's whole state. Every file and folder under .git is stat-ed (the
    # index, HEAD, refs, packed-refs, shallow, config, info/grafts, objects/info/alternates, every pack and every
    # loose object), with git's global and system config files, so no change to anything git reads at a gate can
    # leave the fingerprint equal. ctime cannot be set back, so a change that is undone still differs. ~80,000
    # entries, ~0.3 s.
    meta = {}
    for d, dirs, fs in os.walk(gd):
        meta[d] = _st(d)
        for f in fs:
            q = os.path.join(d, f)
            meta[q] = _st(q)
    for q in (os.path.expanduser("~/.gitconfig"), os.path.expanduser("~/.config/git/config"), "/etc/gitconfig"):
        meta[q] = _st(q)
    return {"head": (head[0], head[1].strip()), "status": status, "git_meta": (sym[0], meta),
            "root_tree": tree, "gate_touched": seen, "hashes": hashes}


def _diff(a: dict, b: dict) -> str:
    for k in ("head", "status", "git_meta", "hashes", "root_tree", "gate_touched"):
        if a.get(k) != b.get(k):
            if isinstance(a.get(k), dict) and isinstance(b.get(k), dict):
                ks = sorted(set(a[k]) | set(b[k]))
                ch = [x for x in ks if a[k].get(x) != b[k].get(x)]
                return f"{k}: {ch[:3]}{' ...' if len(ch) > 3 else ''}"
            return k
    return ""


# ---------------------------------------------------------------- the memoised gate
STATE = {"target": None, "fp": None, "t": 0.0, "why": None, "touched": (set(), set())}
COUNTS = {"full": 0, "cheap": 0, "full_seconds": 0.0, "cheap_seconds": 0.0}
LOG = Path(os.environ.get("FLIGHT2_SCRATCH", "/tmp")) / "read-launcher.jsonl"


def _log(rec: dict):
    """Never raises (code check c1, minor): a logging failure must not mask a gate's answer or a scorer error; the
    same line always goes to stderr, which the run's log keeps."""
    rec["utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    line = json.dumps(rec, default=str)
    print("[launcher] " + line, file=sys.stderr, flush=True)
    try:
        LOG.parent.mkdir(parents=True, exist_ok=True)
        with open(LOG, "a") as fh:
            fh.write(line + "\n")
    except OSError as e:
        print(f"[launcher] log file not written ({type(e).__name__}); stderr above is the record", file=sys.stderr)


def _full(target: str, reason: str, attempts: int = 3):
    """The real read_open, with a fingerprint immediately before and after. Its answer is cached only when it held
    and nothing moved while it ran. If anything moved, the full gate is run again (up to `attempts` times); if the
    state keeps moving the answer is a REFUSAL (code check c1, blocker: a gate whose inputs moved under it is not
    passed on as holding, even once)."""
    for i in range(attempts):
        t0 = time.monotonic()
        before = fingerprint(target, STATE["touched"])
        _COLLECT.update(on=True, files=set(), dirs=set())
        try:
            ok, why = _REAL_READ_OPEN(target)
        finally:
            _COLLECT["on"] = False
        touched = (set(_COLLECT["files"]), set(_COLLECT["dirs"]))
        moved = _diff(before, fingerprint(target, STATE["touched"]))
        after = fingerprint(target, touched)
        dt = time.monotonic() - t0
        COUNTS["full"] += 1
        COUNTS["full_seconds"] += dt
        _log({"kind": "full", "reason": reason, "attempt": i + 1, "ok": bool(ok), "seconds": round(dt, 1),
              "moved_during_gate": moved, "files_touched": len(touched[0]), "dirs_touched": len(touched[1]),
              "why": (why if not ok else "held")[:300]})
        if not ok:
            STATE.update(target=None, fp=None, why=None)
            return ok, why
        if not moved:
            STATE.update(target=target, fp=after, t=time.monotonic(), why=why, touched=touched)
            return ok, why
        STATE.update(target=None, fp=None, why=None)
        reason = f"re-run: the state moved while the gate ran ({moved})"
    return False, f"launcher: the gate's inputs moved while it ran, {attempts} times in a row (last: {moved})"


def gated_read_open(target: str = "halfB"):
    if STATE["fp"] is None or STATE["target"] != target:
        return _full(target, "first" if COUNTS["full"] == 0 else "no cached gate")
    if time.monotonic() - STATE["t"] >= INTERVAL:
        return _full(target, "interval")
    t0 = time.monotonic()
    now = fingerprint(target, STATE["touched"])
    d = _diff(STATE["fp"], now)
    COUNTS["cheap_seconds"] += time.monotonic() - t0
    if d:
        return _full(target, f"changed: {d}")
    COUNTS["cheap"] += 1
    return True, STATE["why"]


def end_gated_strings(res):
    tgt = STATE["target"] or "halfB"
    ok, why = _full(tgt, "end, before the result is written")
    if not ok:
        raise SystemExit(f"refused (sealed, PROCESS 38): read-open does not hold at the end (launcher): {why}")
    return _REAL_STRINGS(res)


F2.read_open = gated_read_open
SF.strings = end_gated_strings


def _summary():
    s = {"launcher_sha256": _self_sha, "interval_s": INTERVAL, **{k: round(v, 1) if isinstance(v, float) else v
                                                                    for k, v in COUNTS.items()}}
    _log({"kind": "summary", **s})


def selftest():
    """Gates only (no sealed file opened, no scorer state): full, cheap, a change forces a full gate, the interval
    forces a full gate, a failing gate is not cached."""
    global INTERVAL
    r = []
    a = gated_read_open("halfB"); r.append(("1 first call runs the full gate and holds", a[0] and COUNTS["full"] >= 1))
    n = COUNTS["full"]                         # counts are relative: a gate that saw the state move ran again
    b = gated_read_open("halfB"); r.append(("2 an unchanged state is answered by the cheap check", b[0] and COUNTS["full"] == n and COUNTS["cheap"] == 1))
    global _git
    real_git = _git
    _git = lambda *a: (0, real_git(*a)[1] + ("?? planted-untracked-file\n" if a[:1] == ("status",) else ""))
    try:
        c = gated_read_open("halfB"); r.append(("3 a change in git status forces a full gate", COUNTS["full"] == n + 1))
    finally:
        _git = real_git
    d = gated_read_open("halfB"); r.append(("4 its reversal forces a full gate again", COUNTS["full"] == n + 2))
    _git = lambda *a: (128, "") if a[:1] == ("status",) else real_git(*a)       # git status fails, empty output
    try:
        n0 = COUNTS["full"]
        STATE["fp"]["status"] = (0, "")        # the cached state of a clean repository, as c2's scenario has it
        gated_read_open("halfB"); r.append(("4a a failing git command forces a full gate", COUNTS["full"] > n0))
    finally:
        _git = real_git
    gated_read_open("halfB")                  # back to a real cached state
    base = COUNTS["full"]
    probe = Path(__file__).resolve().parent / "selftest-probe.txt"      # outside the repository and the run's root
    probe.write_text("a")
    STATE["touched"][0].add(str(probe))
    STATE["fp"] = fingerprint("halfB", STATE["touched"])
    probe.write_text("ab")
    d2 = gated_read_open("halfB"); r.append(("4b a changed file the gate touched forces a full gate", COUNTS["full"] == base + 1))
    probe.unlink()
    old, INTERVAL = INTERVAL, 0.0
    e = gated_read_open("halfB"); r.append(("5 the interval forces a full gate", COUNTS["full"] == base + 2))
    INTERVAL = old
    real = globals()["_REAL_READ_OPEN"]
    globals()["_REAL_READ_OPEN"] = lambda t: (False, "planted refusal")
    STATE["t"] = 0.0
    f = gated_read_open("halfB"); r.append(("6 a refusing gate is returned and not cached", f == (False, "planted refusal") and STATE["fp"] is None))
    g = gated_read_open("halfB"); r.append(("7 after a refusal the next call runs the full gate again", g[0] is False and COUNTS["full"] == base + 4))
    n0 = COUNTS["full"]
    probe2 = Path(__file__).resolve().parent / "selftest-probe2.txt"
    probe2.write_text("0")
    STATE["touched"][0].add(str(probe2))
    STATE.update(fp=None)
    cnt = {"n": 0}
    def moving(t):
        cnt["n"] += 1
        probe2.write_text(str(cnt["n"]))           # every gate run moves a file the gate touched
        return True, "held"
    globals()["_REAL_READ_OPEN"] = moving
    h = gated_read_open("halfB")
    r.append(("8 a gate whose inputs keep moving is a refusal after 3 runs", h[0] is False and cnt["n"] == 3
              and COUNTS["full"] - n0 == 3 and STATE["fp"] is None))
    globals()["_REAL_READ_OPEN"] = real
    probe2.unlink()
    ok = all(x for _, x in r)
    print(json.dumps({"launcher_selftest": "PASS" if ok else "FAIL", "checks": r, **COUNTS}, indent=1, default=str))
    _log({"kind": "selftest", "verdict": "PASS" if ok else "FAIL", "checks": r})
    return 0 if ok else 1


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(selftest())
    if sys.argv[1:] != ["--read"]:
        raise SystemExit("usage: flight2_read_launcher.py --read | --selftest")
    try:
        rc = SF.main(["--read"])           # the scorer's own entry point for --read, unchanged
    finally:
        _summary()
    sys.exit(rc)
