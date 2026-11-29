# Knowledge-tracing rivals: literature check, 2019-2026 (10 Nov 2026)

Asked by: fix the roster of state-estimator rivals for flight 2 (secondary comparators) and for the
state-estimator benchmark (the state-estimator benchmark, draft). Web reading only. No model
was run and no data was read. Prior: `out/ledger/prior-kt-rivals-literature.json` (in an earlier commit, before any
source was read). Source cards: `out/ledger/source-cards.ndjson`, 15 new keys, listed in §7.

Every number below was read from the source named beside it. A number marked UNVERIFIED was not read. AUC
differences are computed from the unrounded table values and rounded once.

## 1. Verdict

`ROSTER: IRT, BKT, PFA, Best-LR, DKT, AKT, simpleKT, HawkesKT, IEKT (an unpublished comparator, left out)`

Each addition, in one line:
- **HawkesKT** (Wang et al., WSDM 2021). It is the cheapest maintained deep model that reads clock time. It applies
  a Hawkes-style decay to real gaps between timestamps. AKT's decay counts steps, not time, so AKT cannot tell a
  10-second gap from a 10-day gap. HawkesKT is in pyKT, and its official code is MIT.
- **IEKT** (Long et al., SIGIR 2021). It is the strongest model on KDD Cup Algebra 2005-06 under the pyKT protocol
  (AUC 0.8416 against AKT's 0.8306). That is the public file closest to the flight's Algebra I tutor data. It also
  leads on XES3G5M. It needs question and KC ids, no text, and it is in pyKT.

Not added:
- **SAINT+.** It was tested on one dataset (EdNet), and no logistic baseline or AKT was compared there. In
  Schmucker et al. (2022), SAINT+ fell below DKT on all three datasets that carry timing. No official code exists,
  and pyKT has no SAINT+ class (UNVERIFIED beyond the models page).
- **Post-2023 models** (sparseKT, DTransformer, stableKT, extraKT, LefoKT, FlucKT, UKT and the others). Their
  reported gains over AKT on the KDD files are under 0.005 AUC, from the same group's papers. That is a quarter of
  the benchmark's 0.02 margin, so none can change a verdict. stableKT is the reserve if simpleKT has to be scored
  on contexts longer than it was trained on (§4, pitfall 5).
- **LLM-based and pretrained models.** None that was read runs without text or without other corpora, and none
  has been shown under a common protocol (§3, Q3).

## 2. Table

| model | year, venue | what it adds | strongest reported comparison (source) | needs text? | open implementation, licence | recommendation |
|---|---|---|---|---|---|---|
| IRT, PFA, Best-LR | Gervet 2020 JEDM (Best-LR) | logistic models; Best-LR adds counts of prior attempts and correct answers per item, skill and total | bridge06: Best-LR 0.803 vs DKT 0.790, IRT 0.749, PFA 0.741; assist17: DKT 0.770 vs Best-LR 0.714 (Gervet Tables 4, 7) | no | Gervet's code (repository named in the paper; licence UNVERIFIED); ported in-house in `kt_check.py` | keep (base) |
| BKT | 1994 | Markov process per skill | BKT+ "too slow" on bridge06 and algebra05 (Gervet Tables 3-4) | no | in-house estimator arm | keep (base) |
| DKT | 2015 NeurIPS | LSTM over KC-response history | pyKT BD2006 0.8015, AL2005 0.8149 (pyKT Table 2) | no | pyKT, MIT | keep (base) |
| AKT | 2020 KDD | Rasch item embeddings plus monotonic attention that decays with step distance | best of 10 models on 6 of 7 pyKT datasets; AKT−DKT +0.0312 AS2009, +0.0157 AL2005, +0.0193 BD2006, +0.0344 NIPS34 (pyKT Table 2) | no | pyKT, MIT | keep (base) |
| simpleKT | 2023 ICLR | dot-product attention with Rasch item embeddings | below AKT on 6 of 7 datasets, mostly within 0.5%; simpleKT−DKT +0.0145 BD2006, +0.0105 AL2005 (simpleKT Table 2) | no | pyKT, MIT | keep (base); evaluate only on windows no longer than its training length |
| SAINT+ | 2021 LAK | SAINT plus elapsed-time and lag-time embeddings | EdNet 0.7914 vs SAINT 0.7816, DKT 0.7638 (Shin Table 2); in Schmucker Table 5, below DKT on ElemMath (78.15 vs 79.71), EdNet KT3 (73.94 vs 74.92) and Junyi15 (79.71 vs 80.62) | no | no official code; unofficial repositories only (search, not opened) | **not added** |
| DKT-Forget | 2019 WWW | DKT plus lag since last same-skill attempt, lag since last interaction, attempt count | AL2005 0.8147, BD2006 0.7985, both at or below DKT (LefoKT Table 3) | no | pyKT, MIT | not added (HawkesKT covers time better) |
| HawkesKT | 2021 WSDM | Hawkes-process cross-effects over real time gaps | AL2005 0.8210, BD2006 0.8068 vs DKT 0.8149, 0.8015 (LefoKT Table 3); README assist12: 0.7676 vs DKT-Forgetting 0.7462 | no; needs timestamps | official repository, MIT (LICENSE read); pyKT `hawkes.py` | **add** |
| LPKT | 2021 KDD | learning and forgetting gates driven by answer time and interval time | AL2005 0.8268, BD2006 0.8056 (LefoKT Table 3) | no; needs answer time, which pyKT's KDD preprocessing does not keep (`use_time` NA) | pyKT, MIT | reserve for the post-flight time-aware study |
| IEKT | 2021 SIGIR | estimates per-question cognition and acquisition sensitivity | AL2005 0.8416 vs AKT 0.8306; BD2006 0.8125 vs AKT 0.8208 (simpleKT Table 2); XES3G5M best at 0.8280 (XES3G5M Table 2) | no; needs question and KC ids | pyKT, MIT (`iekt_ce.py` carries a stray import that breaks without tkinter, `pykt_halfA.py` docstring) | **add** |
| DIMKT | 2022 SIGIR | question-difficulty levels in the representation | BD2006 0.8167, AL2005 0.8277 (LefoKT Table 3) | no | pyKT, MIT | not added (below AKT) |
| sparseKT | 2023 SIGIR | top-k / soft sparse attention | BD2006 0.8094 (LefoKT) | no | pyKT, MIT | not added |
| DTransformer | 2023 WWW | question- and knowledge-level diagnosis, contrastive training | BD2006 0.8093 (LefoKT) | no | pyKT, MIT | not added |
| FoLiBiKT | 2023 CIKM | linear forgetting bias added to AKT | AL2005 0.8310, BD2006 0.8199 (stableKT tables) | no | pyKT, MIT | not added (equal to AKT) |
| stableKT | 2024 IJCAI | linear biases for length generalisation | AL2005 0.8351, BD2006 0.8252 at length 200; flat to length 1000 (stableKT tables) | no | pyKT, MIT | reserve |
| extraKT | 2024 ECAI | context-window extension by length extrapolation | authors report gains on three datasets; numbers UNVERIFIED (full text not read) | no | pyKT (stated) | not added |
| LefoKT | 2025 AAAI | relative forgetting attention, decoupled from relevance | best variant AL2005 0.8317, BD2006 0.8247: under 0.004 over AKT (LefoKT Table 4) | no | pyKT, MIT | not added |
| LoReKT | 2024 arXiv | transformer pre-trained on several corpora, then fine-tuned | results not read | no, but pre-training uses BD2006, XES3G5M and EdNet | code UNVERIFIED | not added (EdNet's no-training rule; overlaps the spent bank) |
| CLST, LLM-KT, NTKT | 2024-25 | generative language models as tracers | LLM-KT's baseline table copies numbers from other papers (e.g. SAKT 0.8480) | CLST: KC names as text; NTKT: question text; LLM-KT: IDs plus text | various | not added |

## 3. Answers

**(1) Which attention models are reliably strongest, and by how much?**
- *Question-level data (ASSISTments 2009, NIPS34/Eedi).* AKT is the strongest of the original ten pyKT models. It
  leads DKT by 0.0312 AUC on AS2009 and 0.0344 on NIPS34 (pyKT Table 2). simpleKT leads DKT by 0.0203 and 0.0346
  (simpleKT Table 2). IEKT is about level with AKT (0.7861 vs 0.7853 on AS2009). On XES3G5M (ID features only),
  IEKT scores 0.8280, qDKT 0.8225, AKT 0.8207 and simpleKT 0.8163 (XES3G5M Table 2).
- *Step-level KDD Cup data (AL2005 = Algebra 2005-06, BD2006 = Bridge to Algebra 2006-07).* Under the pyKT
  protocol (question = problem plus step), AKT leads DKT by 0.0157 on AL2005 and 0.0193 on BD2006. simpleKT leads
  DKT by 0.0105 and 0.0145. IEKT leads AKT by 0.0110 on AL2005 but trails it by 0.0083 on BD2006 (simpleKT Table 2).
  Post-2023 models add at most 0.0045 over AKT (stableKT on AL2005; stableKT and LefoKT tables).
- *Margin over Best-LR: not established.* No paper read puts AKT or simpleKT beside Best-LR under one protocol:
  pyKT has no logistic baseline, and Gervet has no AKT. Cross-paper subtraction is not valid. On BD2006, DKT reads
  0.8015 in pyKT and 0.790 in Gervet, so the preprocessing alone moves DKT by about 0.01. On Gervet's pipeline,
  Best-LR beats DKT on bridge06 (+0.013) and algebra05 (+0.010), and loses on assist17 (−0.056, or −0.016 on first
  attempts). On four large datasets in Schmucker Table 5, DKT beats Best-LR by 1.27 to 4.42 AUC points. A
  feature-rich logistic model (AugmentedLR) matches or beats DKT everywhere except Eedi. A search for a 2024-26
  paper comparing AKT with Best-LR under one protocol found none. One 2026 preprint (arXiv 2609.28502) trains AKT,
  DKT, SAKT and simpleKT beside logistic regression, but its tables were not read. **So the benchmark's own
  scorer is the only place this margin can be measured.** That is a reason to keep Best-LR and AKT on identical
  rows.

**(2) Is SAINT+ the best test of forgetting, or is AKT's decayed attention enough?**
Neither one is.
- AKT's decay is defined over time-step indices: d(t,τ) = |t − τ| times an attention-weighted sum (Ghosh et al.,
  §3.2). XES3G5M Table 2 lists AKT as not using timestamps. AKT cannot see clock gaps at all.
- SAINT+ does see lag time, but its gain over SAINT was 0.0098 on EdNet, its authors' own platform. It falls below
  DKT on every timed dataset in Schmucker. Neither paper tests prediction after a long gap.
- Models built for forgetting with clock time:
  - DKT-Forget (2019; lag features on a log2 scale)
  - HawkesKT (2021; Hawkes decay over real gaps)
  - LPKT (2021; forgetting gate on interval time)
  - RKT (2020; exponential decay kernel)
  - MTKT and CDFKT (2025, per the pyKT models page; not read)
  - the time-window logistic family, DAS3H (Choffin et al. 2019, cited in Gervet) and Best-LR+
- Models whose forgetting is positional, not clock time: FoLiBiKT and LefoKT (step-index biases).
- No source read evaluates any KT model on answers after a gap of a day or more. LefoKT, stableKT and pyKT report
  pooled AUC only. So the flight's retention readout is a test no published KT paper has run, and each time-aware
  rival needs its own planted-decay floor (plan).
- HawkesKT is the recommended deep representative: it reads real timestamps (pyKT `hawkes.py` takes absolute times
  and forms pairwise gaps), it is in pyKT, its official code is MIT, and its README reports it as the fastest per
  iteration of five models (3.2 s/iter on a GPU).

**(3) What came after simpleKT, and which need no text?**
- *Attention models (all ID-only, all in pyKT):* sparseKT and DTransformer (2023), FoLiBiKT (2023), stableKT
  (IJCAI 2024), extraKT (ECAI 2024), reKT (2024), and in 2025-26 LefoKT, FlucKT, UKT, csKT, MTKT, RobustKT,
  DenoiseKT, MoC-KT and FA-KT (the last eight from the pyKT models page only; not read).
  - On the pyKT protocol they cluster within about 0.01 AUC of AKT on the KDD files (LefoKT Table 3, stableKT tables).
  - sparseKT (0.8094) and DTransformer (0.8093) sit *below* simpleKT on BD2006.
- *Pretrained models.* LoReKT (2024) pre-trains on BD2006, XES3G5M and EdNet. It is ID-based, but EdNet's terms
  plus the project rule ("no model training") rule it out, and its pre-training overlaps the spent bank.
- *LLM-based models.* All need text in practice:
  - CLST (2024) puts KC names into the prompt.
  - Next Token KT (2025) models question text.
  - LLM-KT (2025) can prompt with IDs, but it integrates text.
  - OPERA variants in pyKT add question-text embeddings (prepared offline).

  KDD Cup has only step names and KC labels, which are partly textual. An LLM could read those, but no
  evaluation of that set-up was found. A 2026 preprint reports that LLMs do no better with real item IDs than with
  format-matched fake IDs. It could not be read: ResearchGate returned HTTP 403, and that refusal is reported, not
  routed around. LLM-KT's comparison table mixes numbers copied from other papers (SAKT 0.8480, where Gervet could
  reproduce only about 0.73 on ASSISTments 2015). None of these is a defensible rival on our corpora.

**(4) Evaluation pitfalls and tuning budgets.** These are listed in §4.

**(5) Implementation and cost.**
- *pyKT.* pykt-toolkit 0.0.38 is on PyPI (uploaded 2022-10-16; no later release). The repository LICENSE is MIT.
  The models page lists about 40 models through 2026, so the repository is maintained beyond the wheel. Its last
  commit date is UNVERIFIED (the GitHub API is not enabled for this session). The 2024-26 models are in the
  repository, not in the 0.0.38 wheel (inferred from the dates; UNVERIFIED). Using one means a pinned commit, not
  the PyPI wheel.
- *HawkesKT.* Its official code is MIT.
- *Gervet's code.* Repository named in the paper; licence UNVERIFIED.
- *CPU cost.* No source reports CPU cost for about 1M interactions. All of them train on GPUs: pyKT and simpleKT on
  an RTX 3090, LefoKT on an RTX 4090, the HawkesKT README on a GTX 1080 Ti. Gervet says logistic regression and
  DKT train "under two minutes" (hardware not stated in the passage read) and BKT+ takes days.
- *In-house measurement* (repo memory, not literature, `pykt_halfA.py` docstring, 7 Nov). On half A (about 1.07M
  rows), AKT (d_model 256, 2 blocks) took 883 s for one epoch on one core, and the job was killed for memory with
  three workers.
- *Extrapolated budget (estimate, not measured).* For one deep model, 10 epochs × 5 folds is about 12 core-hours
  per corpus at AKT's rate. Any hyperparameter search multiplies that. HawkesKT's pairwise gap matrix is
  quadratic in window length, so its memory per window is the thing to measure first. IEKT's CPU cost is UNVERIFIED.

## 4. Evaluation pitfalls

1. **Label leakage from KC expansion.** Scoring a multi-KC step one KC row at a time, when the earlier rows of the
   same step carry its label, inflates AUC. pyKT measures a mean inflation of 13.09% on AL2005 (1.36 KCs per
   question) and 8.38% on AS2009, against 0.1-0.6% on BD2006 and NIPS34, where about 1.01 KCs per question (pyKT
   Table 3). Score at question (step) level, all-in-one, with early or late fusion over KCs. Badran & Preisach (2025)
   give a MASK-label fix. Algebra I 2006-07 has multi-KC steps (`~~`-joined, DATA.md), so this applies to half A and
   to Bridge06's minority of multi-KC rows.
2. **Future ground truth inside an implementation.** The original ATKT code used future labels, and its published
   results did not reproduce once this was fixed (pyKT §4.1). Each pyKT class used needs a check that the target
   row's label never enters its input. One check: shuffle the label of the target row and confirm the prediction
   does not change.
3. **Copied or irreproducible baseline numbers.** SAKT was reported at 0.85 on ASSISTments 2015 and reproduced at
   0.73 (Gervet §5). LLM-KT's table takes numbers from other papers. The benchmark's reproduction gate (DESIGN §4: ±0.010 against a
   published number on the same file) is the right defence.
4. **Repeated attempts.** On assist17, DKT's lead over Best-LR shrinks from +0.056 to +0.016 on first attempts only
   (Gervet §6.2). The benchmark's first-attempt row set covers this.
5. **Length extrapolation.** simpleKT, SAKT and SAINT, trained on windows of 200, degrade when scored on longer
   contexts. On BD2006, simpleKT falls from 0.8151 to 0.7724 at length 1000. AKT moves only from 0.8208 to 0.8144
   (stableKT tables). KDD learners have thousands of rows. Score with sliding windows no longer than the training
   window, as `pykt_halfA.py` does (length 200, stride 100), and record the rule in §4.1.
6. **Question identity on KDD.** pyKT builds a question as problem name plus step name, which gives 173,113
   questions for AL2005 and 129,263 for BD2006 (LefoKT Table 2). AKT, simpleKT and IEKT learn a difficulty for each
   one, so many items are seen once or never. The benchmark's item-support stratum (< 30 training rows) is where
   these models should be read.
7. **Preprocessing moves numbers across papers.** BD2006 DKT reads 0.8015 in pyKT and 0.790 in Gervet. simpleKT
   AL2005 reads 0.8254 in its own paper and 0.8210 in stableKT's table. Only same-row comparisons count.
8. **Seeds, hardware and metric choice** move deep-model rankings, and accuracy can favour trivial baselines (Sarsa
   et al. 2022, abstract). Report log loss and calibration beside AUC, as DESIGN §5 already does.
9. **Tuning budget.** pyKT and its successors run a Bayesian search over fixed grids: embedding {64, 256}, learning
   rate {1e-3, 1e-4, 1e-5}, dropout {0.05, 0.1, 0.3, 0.5}, blocks {1, 2, 4}, heads {4, 8}, two seeds {42, 3407},
   up to 200 epochs with early stopping, 5-fold CV with 20% of students held out (pyKT Appendix A.3, simpleKT §4.3).
   The number of search trials is not stated in the passages read (UNVERIFIED). On CPU, a budget of this size per
   corpus is unaffordable for three deep models. The defensible reduced budget is pyKT's published best
   configuration per dataset where one exists (AL2005 and BD2006 are pyKT datasets), plus a small stated grid
   (for example learning rate × dropout, 6 cells) on inner learners. Any model that stops at the epoch cap is
   reported as a floor.

## 5. Priors against outcomes

| prior (recorded before reading) | p | outcome |
|---|---|---|
| SAINT+ on final roster | 0.30 | not on it |
| any post-2023 model on final roster | 0.40 | none |
| LLM-based model on final roster | 0.05 | none |
| a time or forgetting model other than SAINT+ added | 0.60 | yes (HawkesKT) |
| AKT beats DKT on question-level data by ≥ 1 AUC point | 0.65 | yes (+3.1 and +3.4 points) |
| pyKT licence is MIT | 0.70 | yes |
| expected roster | — | base + one time-aware model, as expected; IEKT was not foreseen |

## 6. Proposed decision line (not written to the decision log)

```
{"kind": "decision", "subject": "state-estimator rival roster fixed after the KT literature check", "action": "set", "value": "ROSTER: IRT, BKT, PFA, Best-LR, DKT, AKT, simpleKT, HawkesKT, IEKT (an unpublished comparator, left out). SAINT+ not added (one dataset, below DKT on all three timed datasets in Schmucker 2022, no official code). No post-2023 or LLM model (gains over AKT < .005 on KDD; LLM models need text). Benchmark rules carried into DESIGN 4.1: question-level all-in-one scoring with KC fusion (pyKT label leakage), sliding windows no longer than the training window (simpleKT length degradation), pinned pyKT commit, published pyKT configuration plus a stated 6-cell grid on inner learners. AKT's decay is positional, so retention claims about clock-time forgetting rest on HawkesKT, Best-LR+ and E3, not AKT", "reason": "literature check out/audit/kt-rivals-literature-2026-11-10.md", "prompted_by": "agent", "decided_by": "human:david (pending)", "refs": ["", "", ""]}
```

## 7. Sources read (source-card keys)

`liu-2022-pykt`, `liu-2023-simplekt`, `gervet-2020-deep-kt`, `shin-2021-saintplus`, `schmucker-2022-online-students`,
`ghosh-2020-akt`, `bai-2025-lefokt`, `li-2024-stablekt`, `liu-2023-xes3g5m`, `sarsa-2022-dlkt-replicability`,
`badran-2025-leakage-free-kt`, `wang-2021-hawkeskt`, `zhang-2024-lorekt`, `jung-2024-clst`, `wang-2025-llmkt`.
Also read: the pyKT models page (readthedocs), PyPI metadata for pykt-toolkit, and pyKT source files `hawkes.py`,
`lpkt.py` and `preprocess/algebra2005_preprocess.py` (raw GitHub).

**Not read, with the reason:**
- The LPKT paper: the USTC server returned "Access denied".
- The HawkesKT paper PDF: the lab page returned 404, and the ACM copy was not tried.
- The "System-One LLM" preprint: ResearchGate returned HTTP 403.
- The XES3G5M OpenReview PDF: it returned an HTML page; the NeurIPS proceedings copy was read instead.
- extraKT's full text: not fetched.
- The GitHub API for pyKT's commit history: not enabled for this session.
