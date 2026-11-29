# Flight 2 G5 floor fix: cross-family code check (2026-11-18)

Checked: the floor fix on branch `flight2-readopen-amendment` at an earlier commit (flight2.py and flight2_readopen_selftest.py,
diff against; reviews/2026-11-18-flight2-g5-floor-fix.md), then the change made for its finding 1 (to). Checker: openai/gpt-6-sol through shared/llm.py, two calls. Call 1: served openai/gpt-6-sol,
provider Azure, generation gen-1795009971-eJoGk9jP7pLlfsooJQ90, seed 519, prompt sha256 0ccd38ad050d0ce5; sent the first FAIL
record's summary, the fix document, the diff and the code at the head (flight2.py's extract functions and load,
flight2_floor.py's fit path, score_flight2.py's integrity and rehearse), no prior, review or verdict. Call 2 (confirm):
served openai/gpt-6-sol, provider Azure, generation gen-1795010457-zMEaUaq2RpSe0O3hFM2y, seed 520, prompt
sha256 b7d874ab5d1b988f; sent its own reply, the diff..194c3bacc and extract_check, planted and job at an earlier commit.
Priors: out/ledger/prior-flight2-g5-floor-fix-codecheck.json and -codecheck-confirm.json,
each committed alone before its call. Checker of record, adjudication and runs: the fix's author (Claude); the
independent review is reviews/2026-11-18-flight2-g5-floor-fix-review.md.

Verdict: CODE CHECKED (both calls)

## Adjudication

- Call 1, finding 1 (minor; the floor arrays' schema allowed p_noforget on any world and did not require it on the phi
  and L worlds). Holds. Applied in an earlier commit: each floor world must hold exactly FLOOR_KEYS, plus p_noforget for the
  families in FLOOR_NOFORGET (phi, long); self-test F3c, F3d.
- Call 2 confirms the fix and notes it could not see that the key set matches what flight2_floor.job writes for every
  world. Checked here: all_worlds() names the phi worlds exactly PHIS (phi0.15, phi0.3, phi0.6), for which planted()
  returns p_noforget; long_world always returns one; every other world (null-a/b/c, s1001-s1007, slopes, itemfreq) is
  not in PHIS and gets None, so job writes no key. And the self-test's D1 runs the real `flight2_floor.py --rehearse-fit`
  on the decoy, whose 26 worlds pass the exact check.
- Call 1's "could not determine" items: flight2.SCR2 and flight2_floor.SCR2 both read $FLIGHT2_SCRATCH at import
  (flight2.py line 136; flight2_floor.py), and build_extract passes FLIGHT2_SCRATCH=str(SCR2) to the fit subprocess, so
  in the self-test's D1 (which patches flight2's SCR2 only) the child still fits into the decoy root; D1c checks the 26
  files there. floor_world_integrity (score_flight2.py lines 384-420) reads only FL.world_file(fam, name,
  FL.REHEARSE_FLOOR) over FL.all_worlds(), which F0 ties to the extract's file set. A malformed npz raises inside
  extract_check, which stops --extract or --verify-extract (and so --run) with a traceback: it fails closed.

## Runs at an earlier commit (clone, nice 19)

- flight2_readopen_selftest.py: SELF-TEST: PASS, 72 of 72 (the 62 earlier checks, F0-F5, F3b-F3d, D1c).
- flight2.py --closure-selftest: PASS, unpinned [].
- flight2.py --gate-selftest: PASS, 156 of 156.
- F0 evaluated against 's flight2.py: false, all 26 floor worlds missing from the extract's file set.

The code check of record is [reviews/2026-11-18-flight2-code-check.md](2026-11-18-flight2-code-check.md) (the 17 Nov one moved by git mv and written over).

## Call 1, verbatim

VERDICT: CODE CHECKED

**A.** The build rejects an existing run, floor, or structure directory before proceeding (flight2.py:1282–1289). It then builds the structure cache and invokes the unchanged floor fitter with `FLIGHT2_SCRATCH` set to flight2’s `SCR2`; a nonzero fitter exit stops the build (1293–1300). The fitter’s rehearsal path uses `REHEARSE_STRUCT` and `REHEARSE_FLOOR`, and fits every missing world from `all_worlds()` (flight2_floor.py:253–269). `extract_check` subsequently requires all 26 files (flight2.py:1212–1215, 1301–1304). Thus a successful build cannot simply reuse a pre-placed floor or structure directory. The supplied lines do not show the definitions of flight2’s `SCR2`, `_env(P)`, or the self-test’s SCR2 patch, so I could not independently verify their absolute-path equivalence.

**B.** `_floor_files()` derives the 26 filenames from the fitter’s `all_worlds()` and `world_file()` (flight2.py:1204–1209; flight2_floor.py:197–204). The supplied scorer excerpt shows that rehearsal integrity calls `floor_world_integrity`, but not that function’s body; its exact read set therefore cannot be independently checked here (score_flight2.py:374). A separate `user_id` array, or any key other than the five permitted names, is rejected (flight2.py:1263–1269). See finding 1 for the family-specific exception. Malformed NPZ files can raise during `np.load`, key access, or `len()` rather than return `(False, ...)`; that stops verification rather than accepting the extract (1261–1269).

**C.** Yes. The recorded file map includes `_floor_files()`, and verification compares the current file hashes and sizes with that map after checking that the record is committed and at the current code (flight2.py:1212–1215, 1270–1271, 1330–1343).

**D.** F1–F3 and F4 exercise the stated missing-file, row-count, extra-key, and pre-placed-floor refusals; F3b exercises acceptance of an optional key. F0 compares generated filenames with `_extract_files()`, so that comparison would be false with the pre-fix file list. It is not a direct execution of scorer integrity: its connection to scorer reads rests on source-text substring checks. D1c checks that the resulting 26 filenames exist; the successful real `build_extract()` and its `extract_check` supply the stronger build-path test. The self-test’s SCR2 patch was not included in the supplied excerpt, so its path behavior could not be independently checked.

**E.** No demonstrated blocker leaves this route unable to reach a rehearsal verdict. The one schema gap below does not bypass the committed hashes or explain missing worlds.

1. **Minor — flight2.py:1265–1269 — fails open on the stated family-specific array schema.** The check permits `p_noforget` for *every* world and does not require it for phi or long worlds. Consequently it does not establish the claimed exact per-family array sets, although it does reject a `user_id` key and all other unlisted keys.

## Call 2 (confirm), verbatim

VERDICT: CODE CHECKED

1. **Finding 1’s permissive check is fixed, but an exact match to every writer output is not established by the supplied lines.** `extract_check` now requires `p_noforget` for every `phi` and `long` world and forbids it for every other family (flight2.py:1264–1270). That closes the previously reported acceptance of the key on a plain world. But `job` writes the key according to whether `pn is None` (flight2_floor.py:214, 218–219), while `planted` determines `pn` using the **world name** and, for long worlds, `long_world`’s result (164–173). The supplied lines do not show that every `phi` name is in `PHIS`, that no other family uses such a name, or that every long-world result has non-`None` `pn`. Thus I cannot confirm the claimed exact per-family match or rule out a rejection of a file that `job` actually writes. No concrete mismatching world is demonstrated by these lines.
