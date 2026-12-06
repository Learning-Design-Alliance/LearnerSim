# TG_routine excerpt recheck after the blind_excerpts.py source-line fix (6 Nov 2026)

Brief: the discovery entry of 6 Nov (line 267 of out/ledger/discoveries.ndjson, decision) records that
`blind_excerpts.py` printed "none named: say so, and grade QUAL / ungradable" whenever its author-year pattern missed a
full APA citation, even with the source's DOI listed beneath it, and kept a trailing `**` on DOIs taken from bold note
headings. `blind_excerpts/2026-11-06c/TG_routine.md` had both faults. This note rebuilds that excerpt, finds the grades
made from the faulty one, and checks whether a trailing `**` misled any grader. No clause was graded here. No model
output, literature note, [PREREGISTRATION.md](../../PREREGISTRATION.md) or file unpublished was read.

## 1. The rebuilt excerpt

`python3 blind_excerpts.py --selftest` passes. `python3 blind_excerpts.py --keys TG_routine --date 2026-11-06d --out
blind_excerpts/2026-11-06d` exited 0 and the rescan found no flagged lines. It wrote `blind_excerpts/2026-11-06d/TG_routine.md`
and `INDEX.md`, with the removal log in `out/audit/blind-excerpts-2026-11-06d-removed.tsv` (3 record fields and 2 K3 note
lines removed). `blind_excerpts/2026-11-06c/` was left as it was.

The primary-papers section now reads only `- doi:10.1037/a0025140`. The "none named ... QUAL / ungradable" line is gone,
and so are the duplicate DOI and its trailing `**`. The source is named correctly: Schwartz, Chase, Oppezzo & Chin
(2011), J. Educ. Psychol. 103(4), 759-775, which is also the record's `source.citation`. The author-year pattern still
misses the APA form, so the paper is listed by DOI only. That is enough to find it.

The new excerpt differs from 06c in two more ways, and a regrader should know about both:

- **The record's source side changed between the builds.** The full-text pass (out/audit/fulltext-2026-11-06/APPLIED.md,
  row TG_routine) filled in `source.locator`, `source.read_level` (now FULL), `estimand.instrument`, `estimand.estimator`
  and `uncertainty.source_se` from the batch-4 graders' reading of the paper: Table 1, the F tests, the SDs and d = .04.
  These are values from the source, not from the simulator. They do mean the excerpt now carries an earlier grader's
  reading of the paper.
- **No literature-note passage survives.** The filter now removes K3 lines 169 and 177, so the section reads "(none
  clean, or none cited: grade from the primary papers)".

**A second builder fault was found while checking.** In both `TG_routine.md` and `TG_ratio.md`, in 06c and in 06d, the
section "The pattern's source (citation only)" reads just `- diff\`. `_cells()` (blind_excerpts.py, line 136) splits a
table row on every `|` without honouring a `\|` escape. A cell that ends in a backslash is what that split produces when
the Source cell holds an escaped pipe (for example `|diff\|`), so the builder takes the wrong cell. I inferred this from
the code and did not check it against [PREREGISTRATION.md](../../PREREGISTRATION.md), which this brief forbids. It hides no DOI from the grader, but it
prints a line that is not a citation. Proposed fix: split on `(?<!\\)\|` in `_cells()`, and add a selftest row containing
`\|`.

## [sealed] TG_routine grades and the faulty excerpt

The 06c excerpt was committed at 2026-11-06 19:12:57Z and has not changed since. TG_routine has one clause,
`no-effect` ("invent-first vs tell-first makes no difference on routine problems (|diff| <= .08)").

| grader | graded_at | excerpt | read_level | grade | codes | in force |
|---|---|---|---|---|---|---|
| full-text blind grader A, batch 4 (out/audit/fulltext-2026-11-06/grades-b4-A.yaml) | 2026-11-06T19:46:40Z | blind_excerpts/2026-11-06c | FULL | hazy | CI0, N, ID | yes |
| full-text blind grader B, batch 4 (out/audit/fulltext-2026-11-06/grades-b4-B.yaml) | 2026-11-06T19:49:57Z | blind_excerpts/2026-11-06c | FULL | hazy | CI0, N, AGE | yes |

Reconciled: hazy (agree), band adequacy null-clause, role report-only, status in-force. The superseded grades (the pilot
of 5 Nov and graders A and B of 5 Nov, from the grade-free list) came before any excerpt existed, so the fault cannot
have reached them.

**Neither grade is QUAL or ungradable.** Both graders ignored the "none named" line, read the paper in full (A: "Schwartz
2011 (Practicing vs inventing, authors' manuscript)"; B: "Schwartz et al. 2011 (full, local preprint)"), and graded the
clause on printed statistics: F(1,124) = 1.7, p = .20 and F(1,111) = 0.21, p = .65, d = .04, with derived intervals for
the difference that run past ±.08. Neither grade file mentions the "none named" line, QUAL or a missing source. The fault
did not change this grade.

## 3. Regrade preparation

Not needed: no TG_routine grade is QUAL or ungradable. For the record:

- Source paper: Schwartz, D. L., Chase, C. C., Oppezzo, M. A., & Chin, D. B. (2011). Practicing versus inventing with
  contrasting cases: The effects of telling first on learning and transfer. J. Educ. Psychol., 103(4), 759-775.
  doi:10.1037/a0025140.
- In the papers folder: `-Practicing_versus_inventing.pdf`, listed in the working copy papers/INDEX.txt under its
  running head ("COMPARING USES OF CONTRASTING CASES ... PRACTICING VERSUS INVENTING WITH CONTRASTING CASES"), not under
  the authors' names. It is the authors' in-press manuscript, the copy both batch-4 graders read.
- If a regrade is ever wanted, give the grader `blind_excerpts/2026-11-06d/TG_routine.md`.

## 4. The other excerpts with a trailing `**` on a DOI

Across the three earlier folders, 11 excerpt files carry a `doi:...**` line. TG_routine is one of them, which leaves 10
others, not 11:

| excerpt | DOI(s) with `**` | graded from it by | DOI reported missing or unresolvable? |
|---|---|---|---|
| 2026-11-06/AT2_r | 10.1037/0022-0663.99.4.715 | re-grade r1 A, B | no. Both used Goetz et al. 2007 "as quoted in the excerpt"; B "not re-fetched" |
| 2026-11-06/V8E_r_effort_pre | 10.2224/sbp.7054 | re-grade r4 A, B | no. Lei 2018 SBP read as PDF by both |
| 2026-11-06/V8E_r_value_pre | 10.1111/cdev.12458 | re-grade r4 A, B (superseded) | no. Garon-Carrier 2016 read |
| 2026-11-06b/P9_testing | 10.1111/j.1467-9280.2006.01693.x | second grader s2 (superseded) | no. Roediger & Karpicke 2006 read in full |
| 2026-11-06c/BF2_ratio | 10.1016/j.learninstruc.2014.08.005; 10.3102/0034654309337522; 10.3102/0034654320919354 | full-text b1 A, B | no. Möller 2009 and 2020 read in full; Jansen 2015 "not available" |
| 2026-11-06c/IL1_d1 | 10.1037/bul0000209 | full-text b2 A, B | no. Brunmair & Richter 2019 not read: "not in folder" (A), "not in papers/, web blocked or paywalled" (B) |
| 2026-11-06c/LF_rt | 10.1037/0033-295X.95.4.492; 10.1037/0096-3445.126.3.288; 10.1111/j.1551-6709.2012.01245.x; 10.3758/BF03197111 | full-text b2 A, B | no. Logan 1988, Rickard 1997 and KLI 2012 not read: "not in folder, paywalled" |
| 2026-11-06c/P2_self_concept | 10.1037/bul0000340 | full-text b3 A, B | no |
| 2026-11-06c/P9_testing | 10.1111/j.1467-9280.2006.01693.x | full-text b3 A, B | no. Roediger & Karpicke 2006 read |
| 2026-11-06c/V8E_r_value_pre | 10.1111/cdev.12458 | full-text b4 A, B | no. Garon-Carrier 2016 read |

How this was checked:

- Every grade basis, locator and read level for these keys in targets.yaml, in force and superseded, was searched for
  DOI, "resolv", "unreach", "not found", 404, "invalid", "malformed", "broken" and `**`.
- So were all the grader files: reviews/2026-11-05*/2026-11-06* blind grades, re-grades and second grades, and
  out/audit/fulltext-2026-11-06/grades-*.yaml.
- No grader wrote that a DOI was missing, malformed or unresolvable. The only `**` hits were significance stars
  ("CAT5 Math .28**").

Some papers behind the `**` DOIs were not read: Goetz 2007; Brunmair & Richter 2019; Logan 1988, Rickard 1997 and KLI
2012. In each case the grader gave the reason as a paywall, a blocked fetch or "not in the papers folder". Nobody named a
bad DOI, so on the record the `**` misled no grader. Those clauses were graded at EXCERPT_ONLY or PARTIAL level for that
reason, and a full-text pass for them would still be worth doing.

Of the other excerpts that print "none named", none lists a DOI (06: BF2_ratio and the six C4/C4S files; 06b:
P7_item_ratio). TG_routine was the only excerpt that contradicted itself.

## Proposed decision line (not written to the decision log)

> R01xx (proposed): TG_routine.no-effect stays hazy/report-only. Both in-force grades, by full-text graders A and B of
> batch 4 (2026-11-06T19:46:40Z, 19:49:57Z), were made from the faulty 06c excerpt, but both read Schwartz et al. 2011 in
> full and coded CI0/N/ID and CI0/N/AGE, not QUAL or ungradable, so no regrade is needed. The fixed excerpt is at
> blind_excerpts/2026-11-06d/TG_routine.md. No grader reported a DOI missing or unresolvable in the 10 other excerpts with
> a trailing `**`. The pattern-source cell "diff\" (an escaped `|` split by `_cells()`) is a second builder fault to fix,
> with a selftest row.
