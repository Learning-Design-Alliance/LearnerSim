# Cross-family code check, confirmation round: Amendment 4 DRAFT fixes

Fresh excerpts: the earlier findings and the diff of the fixes only (..b77546253).

## openai/gpt-6-sol (provider Azure, cost 0.006701)

F1: FIXED (checks batch size and every parameter’s float32 dtype for AKT and simpleKT).
F2: FIXED (checks decay against literal `1e-5` and verifies the six named tensors are the non-bias group).
F3: FIXED (uses fixed L2 and refuses a conflicting config value).
F4: NOT FIXED (checks IEKT’s batch size, but not its dtype or optimiser).

New defect: `others_untouched` can pass even if IEKT’s dtype or optimiser differs. No change to another model or crash is evident from the diff.

VERDICT: NOT CHECKED (F4 falls short).

## deepseek/deepseek-v4-pro-0813 (provider Wafer, cost 0.029486484)

F1: FIXED  
F2: FIXED  
F3: FIXED  
F4: NOT FIXED (only IEKT batch size is checked; float32/optimizer untouched are not verified)  

The fixes introduce no new defect beyond F4’s incomplete coverage; the F3 refusal is intentional.  
VERDICT: NOT CHECKED (F4 falls short)

