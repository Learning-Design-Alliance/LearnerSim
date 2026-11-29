# Flight 2: the whole-registration cross-family review (Q5) (2026-11-13)

Reviewer: google/gemini-4-argon through shared/llm.py (served model None; provider Google). A model family other than the authors' (Claude); no part in the work; blind of the author's recommendation (sent no prior, no verdict string). Prompt sha256 9ed8953a8343de91; files sent: 2026-11-07-flight2-registration-DRAFT.md, 2026-11-13-flight2-amendment-12-DRAFT.md.
Usage: {"prompt_tokens": 88046, "completion_tokens": 3808, "total_tokens": 91854, "cost": 0.214172, "is_byok": false, "prompt_tokens_details": {"cached_tokens": 0, "cache_write_tokens": 0, "audio_tokens": 0, "video_tokens": 0}, "cost_details": {"upstream_inference_cost": 0.214172, "upstream_inference_prompt_cost": 0.176092, "upstream_inference_completions_cost": 0.03808}, "completion_tokens_details": {"reasoning_tokens": 0, "image_tokens": 0, "audio_tokens": 0}}

Bears on: Q5; flight 2 Amendment 12

---
Here is an independent review of the complete Flight 2 pre-registration (s1–s11, Amendments 1–11, and Amendment 12 revision 2), evaluated as a single governing document prior to opening held-out half B.

### 1. COHERENCE

Through twelve amendments, the document maintains a strict "last amendment governs" hierarchy and an explicit grammar for every string the scorer can emit. 
* **Primary and Retention Strings:** Governed cleanly by s4.2, s6, A1.9 (renaming `SHORT-GAP` to `OVER RETURNS`/`RETURN-GAP`), A1.11, A2.7, A5.5, A6.2, and A9.3. On a PASS, the mandatory suffix right after `RETENTION PASSED` is ` (RIVALS NOT EXCLUDED AS THE WHOLE DROP: <ids>; UNTESTED: R2, R3, R6, R8, R9, R10, R11)`, followed in strict order by the suffixes of A1.11 and A2.7.
* **Floors and Gates:** Best-LR's floor (s4.3a, G9) and E3's null rule v2 (s4.3b, G6, A12.2e) have unambiguous pass/fail strings and precedence rules.

**Findings on Coherence:**
* **MINOR (A9.4, A10.1, A12.3e — Compounded PASS Wording):** `pass_wording` has been patched across five amendments (A1.3b, A5.5, A6.2, A9.3, A9.4, A10.1, A12.3e). While the code (`score_flight2.py` and the A12 diff) defines the exact concatenation—A9.4/A10.1 lead $\rightarrow$ A9.3/A6.2 rival exclusions and mixing bounds $\rightarrow$ A1.3b 85%-under-28-days and $m_{50}$ line $\rightarrow$ A12.3e E3-change and three-misses paragraph—a human reading the registration text alone has to piece this paragraph together across four sections.

### 2. PRE-REGISTRATION INTEGRITY

The primary endpoint (pooled $T$ on all returns $\ge 1$ day, judged on $U$ and all rows via flight 1's 4-step rule and $[-.03, +.03]$ equivalence band) is fixed before half B is opened. However, major rules and the estimator itself were changed after spent-data results were known:
1. **(s4.2, A1.5):** Chosen after seeing half A's 1–28d failure on all rows and half A's per-bin residuals. Disclosed in the header and A1.5.
2. **G7 Acceptance (A12.1):** After Best-LR's floor failed on spent `assist17` (+.0152 bias due to multi-KC encoding mismatch), the gate was amended to accept the FAIL via `G7 assist17 accepted: ` rather than changing the statistic.
3. **G6 Version 2 (A12.2):** After E3 failed the original 20-world null rule on all three spent corpora, the rule was redesigned into a 35-world (30 judged) paired rule. Crucially, the 4.5$\times$ item-frequency family (where E3 clips and has a +.0074 positive bias) was demoted from judged to report-only ("stress family"), replaced by a paired test at half A's real gradient strength ($K=0.110$).
4. **The E3 Change `s30h1 + h1 + g2` (A12.3):** After the registered E3 failed G6 v2 on half A (slip asymptote $d$ hitting the .90 grid floor, causing >10% clipping), eight E3 variants across four trials were screened *directly on the G6 v2 worlds of half A and bridge06*. `s30h1` (profile $d$ separately on items with $\ge 30$ rows; unbind gap dose increments; refit ABNORMAL gap passes at `ftol=1e-10`) was selected because it was the first to pass those exact worlds.

**Findings on Pre-Registration Integrity:**
* **MAJOR (A12.2e, A12.3 — Easier PASS via Post-Screen Rule & Model Selection, Mitigated by Disclosure):** Demoting the item-frequency stress family to report-only and modifying E3 (`s30h1 + h1 + g2`) until it passed G6 v2 on half A and bridge06 undeniably makes `RETENTION NOT READ: FLOOR (E3)` less likely and a primary PASS easier to obtain than under the original registration. Specifically, `s30` prevents C7 clipping failures on frequent items, and `h1` removes the non-negativity constraint on gap dose increments (which reduced bridge06's plain-type bias from +.00251 to +.0015). Because half A is the twin random half of the exact same course as half B, tuning E3 on half A's structure and item-frequency distribution carries a high risk of overfitting to the corpus's nuisance properties. **Why this is MAJOR and not BLOCKING:** Half B's outcomes remain completely untouched; the in-flight 30-world null rule on half B (s4.3b) is still a binding gate before retention is read; and A12.3e forces the exact selection history, the +.0023 vs .0025 margin, and the directions of the remaining biases directly into `pass_wording` and `RESULT.md` where no reader of the result can miss them.

### 3. GATES (s8 G1–G13 as amended)

The gate architecture in `flight2.py` (`run_open` and `read_open`) is exceptionally thorough and backed by 50+ mutation self-tests (`--gate-selftest`). However, because Amendment 12 is still a DRAFT with unapplied diffs, several gates are currently unmet, and there is one structural gap regarding the new secondary comparators.

**Findings on Gates:**
* **BLOCKING (A12.0, A12.3f, A12.8, A12.9 — Unapplied Code, Unrun Gates, and Pending Maintainer Decisions):** As A12.0 and A12.8 state, Amendment 12's code (`estimator.py`, `preflight2.py`, `flight2_e3worlds.py`, `flight2.py`, `score_flight2.py`) is an unapplied diff. Applying it changes the hashes in `flight2.PINNED`, which voids G2 (code check), G5 (full-path rehearsal on half A), and G6 (175 E3 null fits per corpus on half A, bridge06, and assist17), as well as E3's simulator recovery records (H1–H5). Furthermore, David's required decisions in A12.9 (approving `s30h1 + h1 + g2`, and writing a *new* decision postdating the new pinned assist17 G6 FAIL record) do not yet exist. Half B cannot be opened until these are executed at the final pins.
* **MAJOR (s8 G11, A12.4, A12.11 item 7 — Order W Roster Amendment and Rented-Machine Controls Not Gated by Code):** Under Order W (decided in), Flight 2 waits for the state-estimator benchmark and scores the passing deep KT rivals in the same single opening of half B, potentially training them on temporary RunPod machines. However, A12.4 defers the "roster amendment" (and its code for the secondary manifest section, `READ-OPEN SECONDARIES`, and the code-enforced shipping/destruction checks) to a later amendment. As `flight2.py` stands (even with the A12 diff), `run_open` does not check that the roster amendment is registered or that the rented-machine safeguards are in place. If `run_open` were called once G2/G5/G6 finish, the primary could open half B before the Order W roster amendment exists. `run_open` (or a gate condition) must block opening half B until the roster amendment is reviewed, pinned, and code-checked.

### 4. THE RESULT'S WORDING

With the iterative tightenings from Amendments 1, 5, 6, 9, 10, and 12, the result's wording is remarkably honest and refuses to claim more than the design supports:
* **Causal/Mechanism Claims:** Because R1 (curriculum position) failed its floor and R4 (return-day effects) failed its size limit (-.0725 on half A, -.0651 on half B vs .025 limit), a PASS **can never print the word "forgetting"** as the cause of the drop (A6.4, A9.4). It prints that E3 with its gap term *"leaves no detected residual drop at a return out of fold"*, lists `R1, R4` (at minimum) as `RIVALS NOT EXCLUDED AS THE WHOLE DROP`, lists `R2, R3, R6, R8, R9, R10, R11` as `UNTESTED`, and prints the ~.70/.74 linear mixing bounds for SETTLING IN and R5 (A9.3, A10.1).
* **Long-Gap Sensitivity:** Any PASS prints that ~85% of gap rows are under 28 days, alongside the L-line's $m_{50}$ detectable long-gap miss (A1.3b).
* **E3 Selection & Known Misses:** A12.3e appends a mandatory disclosure to `pass_wording` and `RESULT.md` stating that E3's change was chosen on the spent G6 worlds that judge it (citing the +.0023 vs .0025 margin), and stating all three unfixed misses (sparse-item placement pushing toward a false PASS, combination slopes pushing toward a false FAIL, and simulator state-interval over-confidence) with their half-B numbers and CIs.

**Findings on Wording:**
* **MINOR (A1.2, A12.3e — Interplay of Positive Sparse-Item Offset and the Bias-Corrected Suffix):** Because E3's real-strength item-frequency bias is positive (+.0023 on half A), it pushes E3's null mean upward. If E3's real $T$ on half B is slightly negative (say, $-.004$ with CI $[-.009, +.001]$, covering 0 and passing), subtracting a positive null mean moves the bias-corrected CI downward, which can push it wholly below 0 and trigger the A1.2 suffix `(E3 BIAS-CORRECTED ALL ROWS: MISSES FORGETTING OVER RETURNS, ...)`. This works as designed and protects against a false PASS, though readers will need both A1.2 and A12.3e to see how they connect.

### 5. HALF-B LEAKAGE AND UNSECURED DEPENDENCIES

* **No Half-B Outcome Leakage:** Every pre-RUN-OPEN operation on half B (`out/reflight-halfb-structure-algebra0607.json`, G9's Best-LR floor and L-line in `out/flight2-floor.json`, rival/decomposition positivity counts, and `out/flight2-rival-size-B.json`) used only the 8 guarded non-outcome columns (`Anon Student Id`, `Problem Hierarchy`, `Problem Name`, `Problem View`, `Step Name`, `Step Start Time`, `First Transaction Time`, `KC(Default)`) with planted synthetic outcomes. The shell-level poison proof (A5.2) confirms no outcome byte passes the structure loader.
* **DataShop ds331–334 (A12.6):** Restated as a seal rule (not fetched before Flight 2 is scored), which is necessary because those files contain half B's learners.

**Findings on Dependencies:**
* **MINOR (A3.4, A4.2 n1, A12.0 — `out/flight2-sh1-model-sign.json` Not Yet Committed):** S-H1's model sign file must be committed as a strict ancestor of the non-DRAFT registration of record, or S-H1 will default to `S-H1: NOT READ (prediction)`. While A2.9 notes this is intentionally not a blocking gate in `run_open` (since a secondary never blocks), it must be committed before the final registration file is created if S-H1 is to be read.
* **MINOR (A12.6 — Procedural Gate Authentication):** Gate checks on `decided_by: "human:david"` in `decisions.ndjson` (G10, G7's line, G6's acceptance line) are text checks on a git-tracked file, not cryptographic signatures. This is explicitly acknowledged in A12.6 as a procedural safeguard.

---

### SUMMARY OF CONDITIONS FOR APPROVAL

As a pre-registration document, the methodology, disclosures, and self-testing architecture are rigorous, transparent about post-hoc adjustments on spent data, and clear about what a PASS can and cannot claim. However, because Amendment 12 is an unapplied draft and Order W is adopted, half B may not be opened until the following conditions are met:
1. **Apply A12 Code & Pass Cross-Family Code Check (G2):** Apply the Amendment 12 patches (`estimator.py`, `preflight2.py`, `flight2_e3worlds.py`, `flight2.py`, `score_flight2.py`, including the `_d_by_freq` field-name minor from A12.12), update `flight2.PINNED` (35 files), and record `Verdict: CODE CHECKED` at the final pins.
2. **Execute Voided Gates & Recovery at Final Pins (G5, G6, A12.3f):** With fresh priors committed strictly before each run, execute G5 (`FULL-PATH REHEARSAL: PASS`), G6 v2 on half A, bridge06, and assist17 (all 35 worlds / 175 fits each at the final pins, including the 5 stress-family worlds), and E3's simulator recovery (H1–H5 with `CAL_KW_A12`).
3. **Record Maintainer Decisions (A12.9):** Record David's `human:david` decisions in `decisions.ndjson` approving `s30h1 + h1 + g2` for Flight 2 and (if assist17 fails slopes-paired as screened) accepting the new pinned assist17 G6 v2 record by commit hash and postdating it.
4. **Secure Order W & Before Opening Half B (A12.4):** Either complete, review, pin, and code-check the Order W secondary-comparator roster amendment (including sealed per-row prediction hashing for and code-enforced rented-machine guards) before creating the non-DRAFT registration of record, or add a gate check in `flight2.run_open` that refuses to open half B until the roster amendment is registered.
5. **Commit `out/flight2-sh1-model-sign.json` and Create the Registration of Record (G11):** Commit the S-H1 sign file before the non-DRAFT registration file `reviews/<date>-flight2-registration.md` carrying `G7 assist17 accepted: `, `G6 assist17 accepted: <Rnnnn>`, `Review conditions met: ...`, and the open line.

VERDICT: APPROVED WITH CONDITIONS: (1) apply the Amendment 12 code diff and complete the G2 code check and self-tests at the final 35-file pins; (2) run G5, G6 v2 (all 35 worlds on half A, bridge06, and assist17), and E3 recovery H1-H5 at the final pins with fresh priors; (3) record human:david decisions adopting s30h1+h1+g2 and postdating/accepting any G6 v2 assist17 failure at the final pins; (4) register and code-check the Order W secondary-roster amendment (with rented-machine and prediction-hash safeguards) prior to RUN-OPEN, or gate run_open on it; and (5) commit out/flight2-sh1-model-sign.json prior to committing the non-DRAFT registration of record.
