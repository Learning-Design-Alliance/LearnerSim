# Cross-family code check, confirmation round: Amendment 4 DRAFT fixes

Fresh excerpts: the earlier findings and the diff of the fixes only (..a3f056e58).

## openai/gpt-6-sol (provider Azure, cost 0.0190385)

F1: FIXED (batch size and float32 are checked for both AKT and simpleKT).
F2: NOT FIXED (set equality does not detect a duplicated parameter in the first optimiser group, so it does not verify exactly six entries).
F3: FIXED (HawkesKT uses the fixed L2 value and refuses a different configured value).
F4: FIXED (the self-test now covers IEKT).

New defect: The F2 check can pass despite that duplicate; the diff does not change another model, and no crash is established.

VERDICT: NOT CHECKED (F2 falls short).

## deepseek/deepseek-v4-pro-0813 (provider CoreWeave, cost 0.0496684)

(no reply)

