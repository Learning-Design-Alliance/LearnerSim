# Flight 2 G5 floor fix: the rehearsal floor worlds ride in the half-A extract (2026-11-18)

Decided by (David, 13:15 UTC 18 Nov, "Fix the extract, re-run"), after: the first rented G5 (record
on this branch, launch in an earlier commit) read `FULL-PATH REHEARSAL: FAIL` with 26 integrity fails, `floor
world <family>:<name> missing`, one for every world in flight2_floor.all_worlds(). This changes R6 of the read-open
amendment (reviews/2026-11-17-flight2-readopen-amendment.md); R5 and R7 are unchanged. Prior:
out/ledger/prior-flight2-g5-floor-fix.json, committed alone before any edit or self-test. Drafted on branch
`flight2-readopen-amendment` by an agent with no part in the amendment, its review, its code check or the first rented
run. Nothing sealed was opened or listed: no file under $FLIGHT2_SCRATCH/algebra0607-B/, out/sealed/ or, and
no RESULT file.

## The cause

score_flight2.integrity() reads, on the rehearsal (through floor_world_integrity), the 26 floor worlds from `$FLIGHT2_SCRATCH/rehearse-algebra0607-A/
floor/` (flight2_floor.REHEARSE_FLOOR) and checks each against flight2_floor.planted() on the run cache. Those files
are written by `flight2_floor.py --rehearse-fit`, a G5 step that comes before `--run` (it fits Best-LR on the rehearsal
structure cache). R6's extract listed no floor/ file, and extract_check's exact file set covers the whole rehearse
root, so on the rented route the floor could not be fitted before `--run` (verify_extract would refuse the extra
files) and nothing fitted it after. The amendment, its review, its code check and the G5 plan all missed the step.

## The change (flight2.py only)

flight2_floor.py and score_flight2.py are in G6_FILES and stay byte-identical, so G6 and R8 are untouched. In
flight2.py:

1. `_floor_files()` lists `floor/world-<family>-<name>.npz` for every flight2_floor.all_worlds() (26), through
   flight2_floor.world_file, the function the scorer reads them by. `_extract_files()` adds them, so extract_check's
   exact file set, the extract record and verify_extract's hash comparison all cover them.
2. `extract_check` also requires each floor world to hold exactly the arrays a floor world holds (y, pred, p_true,
   iters; p_noforget for the phi and L worlds) and y, pred and p_true (and p_noforget) at the structure cache's row
   count. So a floor file can carry no learner id and no other array, and one fitted on another frame refuses. The
   scorer still checks y and p_true bit for bit against planted() on the run cache (unchanged).
3. `build_extract` refuses when a floor/ or a structure/ folder is present in the rehearse root (as it refuses run/,
   run/cache and run/integrity), so the structure cache is always built, and the floor always fitted on it, by this
   call, at the current code. (The structure/ refusal is the review's condition 1; before it, a structure/ left in the
   root was reused, a limit the 17 Nov code check named.) After the structure-only half-A
   cache and before load(), it runs the pinned `flight2_floor.py --rehearse-fit --workers 2` in a subprocess with
   $FLIGHT2_SCRATCH set to flight2's scratch root, the same command the 17 Nov G5 ran. A non-zero exit stops it.
4. The docstring's read-open paragraph says the extract carries the floor worlds.

verify_extract is unchanged in form: the record committed, taken at the code now, every listed file (now 41: 15 as
before and 26 floor worlds) at its recorded sha256. The extract grows by about 360 MB (the 17 Nov floor/ was 358 MB).
The floor fit is about 80 minutes here at two workers (about 360 s a world, 9 Nov log); a build stopped part-way is set
aside whole (--set-aside) and rebuilt, under.

## What it means for G5, and what it does not change

- G5 now rehearses the floor worlds fitted here, at the pinned flight2_floor.py, on the extract's own structure cache,
  instead of fitting them on the rented machine. The fit itself is the same code and the same command; only where it
  runs moves. The rented run still runs every job, structure equality, the manifest and the scorer.
- R5 (the gate path walk and the probe) and R7 (which run counts) are unchanged. The first rented record (  FAIL) stays committed and is reported beside the next. The next rented run's first written record counts.
- No verdict string, pin list, gate order, record format or scorer rule changes. G6's records are unaffected (R8 reads
  flight2.py at either pin; no other G6_FILES entry changes).
- Because flight2.py changes, everything taken "at the code now" is taken again before the run: a new G2 code check
  of record (the 17 Nov file moved by `git mv` and written over, so exactly one file matches
  reviews/*-flight2-code-check.md), the gate probe (--gate-modules), the score self-tests, and the extract and its
  record. The 18 Nov extract record is moved aside by `git mv`, not edited, so --extract can write anew.

## Self-test (flight2_readopen_selftest.py)

The mock extracts now carry the 26 floor worlds. New cases:
- F0: every floor world score_flight2.floor_world_integrity reads on the rehearsal (FL.REHEARSE_FLOOR, FL.all_worlds(), read from
  the scorer's source) is in the extract's file set. This is the check that would have caught the omission: it fails
  at an earlier commit's code.
- F1: a mock extract with no floor/ (the 18 Nov shape) refuses.
- F2: a floor world at another row count than the structure cache refuses.
- F3: a floor world carrying another array (a user_id array) refuses; F3b: one with p_noforget is accepted.
- F4: --extract with floor/ present and no run/ refuses, before run_open; F5: with structure/ present (no run/, no
  floor/) it refuses.
- D1c: the real build_extract on the decoy raw file runs the real `flight2_floor.py --rehearse-fit` and its extract
  carries the 26 worlds (D1's extract_check now covers them).

Noted, not changed: B1-c ("--extract with run/ present refuses") also passes when out/flight2-g5-extract.json exists,
because that refusal comes first; F4 points EXTRACT_FILE at a missing file so the floor refusal is the one tested.

## Review and amendment text

Reviewed under PROCESS 46: reviews/2026-11-18-flight2-g5-floor-fix-review.md (google/gemini-4-argon, REVIEW: APPROVED
WITH CONDITIONS). Condition 1 (refuse a pre-existing structure/) is applied in the code and tested (F5). Condition 2
(R6 and L1 of the amendment updated to match) is met by the dated addendum at the end of
reviews/2026-11-17-flight2-readopen-amendment.md; the 17 Nov text above it is unchanged.
