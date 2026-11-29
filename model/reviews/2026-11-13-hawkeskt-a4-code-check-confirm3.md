# Cross-family code check, confirmation round: Amendment 4 DRAFT fixes

Fresh excerpts: the earlier findings and the diff of the fixes only (..7f74ec2d2).

## openai/gpt-6-sol (provider Azure, cost 0.0121735)

F1: FIXED (batch size and float32 are checked for both AKT and simpleKT).
F2: FIXED (decay is compared with the literal `1e-5`, and the group is checked against the six named tensors).
F3: FIXED (HawkesKT uses fixed L2 and refuses a conflicting config value).
F4: FIXED (the self-test now covers IEKT).

No new defect is apparent from the diff.

VERDICT: CHECKED

## deepseek/deepseek-v4-pro-0813 (provider CoreWeave, cost 0.04969591)

(no reply)

