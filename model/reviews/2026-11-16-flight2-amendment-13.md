# Flight 2 Amendment 13: G14 closes the outside code check's findings (2026-11-16)

Decided by, as a consequence of the outside code check of the final pins
([reviews/2026-11-16-flight2-final-pins-xfam-check.md](2026-11-16-flight2-final-pins-xfam-check.md)). Prior: out/ledger/prior-f2-amendment-13.json
(committed before any edit or run). HOLD respected: nothing sealed was opened or listed. Every run
below used decoy files reading `DECOY` in temporary folders, or the repository's committed state; no RUN-OPEN, no
sign-off, no registration of record, no G5.

**One file changes: `model/flight2_roster.py`** (in flight2.PINNED, not in G6_FILES).
`flight2.py`, `score_flight2.py`, `flight2_g6prior.py`, `flight2_secondaries.py`, `flight2_safeguards.py` and every gate
record are unchanged. Because the file is in PINNED, G2's code check and G5 must be redone at the new pins; no
G6 record or acceptance is affected.

## What changes and why

### (a) The read-open condition's isolation (BLOCKING 1 of the outside check)

The finding: ran the condition as root inside a mount namespace it controlled. I reproduced both of the
checker's escapes on a scratch folder before editing, with the old `_run_isolated` and a decoy file: (1) `umount2()`
of the mask from inside the condition, then a read, returned the decoy; (2) `open("/proc/<pid of a process outside>/root
/<masked path>")` returned the decoy. Also reproduced: (3) a condition reading the raw half-B export through
`$KDD_ALGEBRA0607` (here set to a decoy) read it, since neither the variable nor the file was masked; (4) a refusal's
reason built from data, (5) an exception's text and (6) text written to stderr before a crash all came back in the
reason that flight2.read_open passes on (and the scorer stores as `gate`).

The change:
- The masks are mounted by root in a new mount **and PID** namespace with a fresh /proc (`unshare --mount
  --propagation private --pid --kill-child --mount-proc`). Then the process drops to uid/gid 65534 with every capability
  set (inheritable, permitted, effective, bounding, ambient) empty and no_new_privs set (`setpriv`), with a fixed minimal
  environment (no data variable, no credential; git told the repository is a safe directory). It so holds no
  CAP_SYS_ADMIN over the masks, which belong to the initial user namespace; a user namespace it creates for itself
  receives the masks only as locked copies, which the kernel will not unmount separately. It cannot open
  /proc/<pid>/root of a root process, cannot see any process outside its namespace, cannot read `/dev/vda` (0600 root)
  and cannot write the repository. The brief named "a non-root uid in a user namespace with no CAP_SYS_ADMIN over the
  real mounts". This design keeps the process in the initial user namespace with every capability removed. I take
  that to be at least as strong: the property wanted is no capability over the masks' namespace, and here the process
  holds no capability in any namespace.
- The masks now also cover the whole flight-2 scratch root (`$FLIGHT2_SCRATCH`, default /tmp/flight2) and the raw
  half-B export. That export is `$KDD_ALGEBRA0607` if set and its registry default in any case (`shared/paths.py`'s own
  resolution), and the mask covers its folder, or the file alone when the folder holds the code or Python.
- Before it calls the condition, the child confirms that it is unprivileged, PID 1 of its own namespace, has no raw-export
  variable, and that every mask reads empty or cannot be reached at all.
- **The return carries no free text.** The condition's answer becomes (bool, reason). The reason survives only if it
  is one of the pinned condition file's own string literals, which are fixed text the code check reads; any other
  reason becomes a fixed "holds" or "refuses" sentence. Every failure (no isolation, a mask, a crash, an exception, a
  wrong shape) becomes one of the fixed reasons in `ISOLATION_WHY`. Stderr and the exit status are discarded. When the
  child reports a file that is not pinned, that file is no longer named in the reason. `flight2_secondaries.
  read_open_condition` at an earlier commit returns one of the six literals in `CONDITION_STATUSES`, so its status passes
  through unchanged.
- A self-test's scratch root that is not the repository (whose folder may be readable by root only) is staged as a
  world-readable copy of its .py files. The repository of record runs in place.

After the change, the same driver gives: escapes (1)-(3) and a further one (a user namespace of its own, then
`umount2`) all ran and saw nothing (`refuses: blocked`). The texts in (4)-(6) are gone: a fixed refusal sentence for (4),
"the condition did not run to a result" for (5), and "the isolated condition process failed" for (6). The decoy was
untouched outside.

### (b) G10's inputs committed (BLOCKING 2 of the outside check)

`flight2.g10_ok` reads `flight.yaml` and the decision log from the worktree. Changing flight2.py would void G6, so
the fix sits in G14: `roster_ok` refuses unless both files (`G10_FILES`, equal to `flight2.FLIGHT_YAML` and
`flight2.DECISIONS`) are committed unchanged, by the `committed_fn` that G14 already applies to the amendment's own
files (flight2.committed in production). Because run_open evaluates G1-G14 in order and opens only if G14 holds, a
G10 pass that rests on an uncommitted headline or decision line can no longer open half B. read_open also re-runs
run_open after the condition. This applies on a scratch root too, since G10 reads the repository's files.

### (c) A roster review's conditions, and the condition self-test's production branch (the two MAJOR items)

- Strict (the repository of record): a roster review reading `Verdict: APPROVED WITH CONDITIONS` holds only through
  `review_conditions`. That function calls G1's own check, `flight2.review_ok` (that is, `reflight.review_verdict`, with
  the review's adding commit from `flight2._added`), on the registration's last `Roster review conditions met: 1
  <commit>; 2 <commit> ...` line. This requires a `Conditions: <N>` line in the review and conditions 1..N, each met
  by a commit that is an ancestor of HEAD and descends from the review's commit. It adds rule: each
  condition's commit must come strictly before the commit that last changed the amendment (where its REGISTERED line
  goes in). G1's own `Review conditions met:` line does not stand in for it. A plain `Verdict: APPROVED` never asks for
  conditions. A check that cannot run refuses.
- Strict: G14's profiler now also watches the named condition during the condition self-test's ordinary call. It
  records each call's target, the keys of its P and its answer. G14 requires at least one half-B call whose P carries
  only keys that `flight2.paths("halfB")` gives (so neither `secondary_manifest` nor `read_after` is injected) that
  refuses, and one that holds. The checker's example, a condition correct only on injected fields and open otherwise,
  is now refused whether its self-test uses injected fields (no production call) or the production branch (its own
  checks then fail). Limit (review, finding 4): the rule accepts a P whose keys are any subset of
  flight2.paths' keys, an empty P included, and the watched call runs as root while production runs as uid 65534.
  So a condition correct only on an empty P, or only as root, would pass this rule; that it behaves the same in
  production rests on the code check, which confirms the condition does not branch on P, uid, PID or environment and
  that its default paths are flight's.
- On a self-test's scratch root (flight2.py's fixtures, which sit in G6_FILES) both parts of (c) keep 
  strict/scratch split: there, APPROVED WITH CONDITIONS opens as before. flight2.py's own `--gate-selftest` asserts
  that behaviour, and production always calls G14 with root = the repository.

## Which registered text it alters (G14's acceptance)

G14 now accepts less than its registered description says, in these places (flight2_roster.py's docstring and
roster_ok's docstring; flight2.py's G14 paragraph is unchanged and remains true as a lower bound):
1. The module docstring's "the review ... carries one Verdict line APPROVED or APPROVED WITH CONDITIONS". On the
   repository of record, APPROVED WITH CONDITIONS now also requires the conditions to be met as G1 requires, before
   the registering commit (made this a process rule; it is now code).
2. "the condition runs in a child process in its own mount namespace ... the child confirms the masks read
   empty first". The child now runs unprivileged in its own PID namespace, the masks cover the flight-2 scratch root and
   the raw export, and the condition's answer is limited to (bool, a string literal of its pinned file). A condition
   whose reason is computed still decides, but its reason is replaced.
3. the condition self-test's rule. It must now also reach the production branch both ways.
4. New: G14 refuses while flight.yaml or the decision log is not committed unchanged.
No verdict string, gate order, pin list or record format changes. The roster amendment text
([reviews/2026-11-16-flight2-roster-amendment.md](2026-11-16-flight2-roster-amendment.md)) needs one addition for the registration: a review with conditions is
met through a `Roster review conditions met:` line in the registration.

## Self-tests and planted failures

- `python3 flight2_roster.py --selftest` -> out/flight2-roster-selftest.json: **ROSTER GATE SELF-TEST (): PASS, 49 of 49** (the 17 earlier checks, all kept, plus 32 new). The new checks are: (a) the escapes
  (umount2, /proc/<pid>/root, own user namespace, the raw export through $KDD_ALGEBRA0607) refused on decoys in
  world-readable folders, so that only the isolation stops them; the condition unprivileged and alone in its PID
  namespace; a computed refusal or holding reason, an exception's text, stderr and the exit status not carried out.
  (b) flight.yaml or the decision log uncommitted refused, strict and on a scratch root; the files equal to flight2's.
  (c) WITH CONDITIONS with no line, with a refusing or raising check refused, and opening with a holding one; G1's own
  check on real repository commits (met after the review and before the registering commit holds; met in the
  registering commit, before the review, with a missing condition, with a commit that does not exist, or with only G1's
  line refused); a self-test reaching the condition only through injected P refused; a production-vacuous condition
  refused under either kind of self-test; the production self-test opening.
- **Planted failures (the old file).** The same self-test run against the previous flight2_roster.py (...) fails
  19 of the 27 new checks that run on it (the six on G1's own check collapse into one there, since the old file has no
  review_conditions; that one fails). The eight it passes are positive controls (the paths that should open, and the
  scratch-root split). It passes all 17 earlier checks. So every new refusal check detects its defect on the old code.
- **G14 strict at the repository root** (driver as in [reviews/2026-11-16-flight2-roster-amendment-code-check.md](2026-11-16-flight2-roster-amendment-code-check.md): a
  temporary, uncommitted registration; a REGISTERED copy of the amendment at an earlier commit; a temporary review and a code
  check pinning every tracked .py file; all in a scratch folder, deleted afterwards). With flight2_secondaries.py at
  the safeguards' ordinary calls fail one check only, "every roster placeholder filled", because the
  amendment's PREDICTIONS are not yet filled (content, not G14's code). With that one check counted as true by a
  scratch shim on every call (planted calls included, which makes detection harder, not easier), `roster_ok` strict
  **opens**. All six self-tests pass and exercise their guarded code. **14 of 14 planted failures are detected**: the
  11 of the earlier code check, plus late_refusal, write_manifest and secondary_read_order, which the revised amendment
  now guards. The new production-branch requirement holds on the fixer's rewritten condition_selftest. G10's files
  are committed. The isolated condition at the repository returns a status: `refuses: NO COMMITTED RUN-OPEN RECORD`,
  the correct answer before RUN-OPEN, with the decoy untouched. A strict WITH CONDITIONS review with no conditions line
  is refused.
- `python3 flight2.py --gate-selftest`: **PASS (exit 0, 155 checks, none false)**. This needed two corrections to my
  first draft. (i) flight2.py's G14 fixtures keep their temporary folder under the flight-2 scratch root, which is now
  masked, so a mask holding the code root itself no longer stops that root's code from being staged. (ii) The child
  first failed when a mask sat below a folder that uid 65534 cannot enter (a working copy is 0700). Such a
  mask now counts as hidden: that process cannot read it either. The roster fixer saw the second case on its scratch
  driver, which led to the fix.

## Diff summary

flight2_roster.py: +543 -87 (git diff --numstat against). The parts:
- `_call` takes `watch` and records the watched function's calls and answers (profiler `return` events).
- `read_open_condition`: reduced answers only; unpinned files are not named.
- The isolation section is replaced: `UNSHARE` (adds a PID namespace, --kill-child and --mount-proc), `COND_UID`,
  `DROP`, `RAW_ENV`, `COND_HELD`/`COND_REFUSED`, `ISOLATION_WHY`, `_scr2`, `raw_exports`, `sealed_masks` (adds the
  scratch root), `_mask_plan`, `_literals`, `_reduce`, `_run_isolated`, `_isolated_here` and `_child`.
- G14: `G10_FILES`, `ROSTER_COND_LINE`, `_flight2`, `_git_repo`, `review_conditions`, `_default_review_check`, and
  `roster_ok` (new keywords `review_fn`, `prod_keys` and `g10_files` for the self-test; production calls it unchanged
  through flight2.roster_ok).
- `selftest` is extended as above. The module docstring gains an Amendment 13 paragraph.

New sha256 of flight2_roster.py: a35958c2412bcedf19cdd00561727c96eb514d02c383f632f305627a93d79afb (was...).

## What remains (not fixed here, by)

- The minor items of the outside check (errored jobs' outputs omitted from the manifest; FLIGHT2_SCRATCH not refused
  inside the repository; a mid-read refusal labelled SCORER ERROR) are recorded, not fixed; each fails closed.
- The safeguard self-tests AND the read-open condition's own self-test still run unisolated as root in G14's process
  (corrected 16 Nov after the review, finding 3; the earlier text said "not the read-open condition", which
  was wrong). roster_ok runs condition_selftest in-process, and it calls read_open_condition directly; G14 runs in
  every run_open, inside read_open and at each sealed read by the scorer, so that code runs as root while half B's
  outputs are on disk. A malicious condition could tell the two calls apart by uid. The isolation therefore protects
  against a buggy condition on the read-open call, and the defence against a malicious one is the pin on
  flight2_secondaries.py together with its code check, not the kernel. The committed condition is benign.
  Isolating the self-test as well was considered and not done: it would change flight2_roster.py again.
- The child's report of the files it ran is self-reported; a condition could falsify it. The guarantee is the
  isolation, together with the pin on the condition file, not that list.
- Then: a fresh cross-family code check of this amendment, a fresh review (it changes what G14 accepts), and G5 re-run
  at the new pins, with its prior committed first.
