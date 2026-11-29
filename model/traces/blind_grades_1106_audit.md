## Audit of the in-force clauses (prior first)

Prior (`out/ledger/prior-blind-grades-1106-audit.json`, committed in an earlier commit before the audit ran): P(at least one
in-force clause EXPOSED) .75; P(at least one DEMOTED) .30. `traces/blind_grades_1106_audit.py` ran
`blind_excerpts.py`'s filter over every literature-note passage either grader of an in-force clause cites.

- **EXPOSED: 17 of 94** in-force clauses cite a passage holding a line the broad filter removes (DC1_near dir and size;
  G3_value dir and size; LD_high, LE_d, M1_asymmetry, M2_ratio, M3_pairs, M4_downhill, P5_item_repeat dir, as citing
  a pre-registration (a record not in this repository) line; NWc_gap_sd, NWi_wicked, PH_intrusive, PH_supportive, TG_ratio, V8E_ach_to_value dir).
- **DEMOTED: 0.** Read line by line (by the reconciling agent, which grades nothing), no removed line states a
  simulator, model, run or base value for the clause's target. They are VERDICT lines saying what the simulator lacks
  or needs (K14 l.103, K2 l.145, K3 l.177, J2 l.388-407, I2 l.188, K54 l.90), first-person quotations from the papers
  (I2 l.181), the DC1 target row itself (K14 l.293, flagged for its `SC_d` identifier), and false references (the
  audit's parser read "G1" and "G2" in Garon-Carrier's grade labels as the G1 and G2 notes; "et al. 2017" as a line
  number). The pre-registration (a record not in this repository) lines batch 3 grader A and batch 4 grader B cite are pattern-table rows (l.122-124,
  l.182-183) holding bands and sources only, which the filter passes. So the 94 stand.
- The broad filter is right for building a grader's input and too broad to score blindness after the fact: 17
  exposures and 0 demotions. Blindness after the fact is a judgement of what a grader read, which is why the fix is the
  input, not a post-hoc scan.
