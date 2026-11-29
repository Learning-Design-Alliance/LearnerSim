#!/bin/sh
# No-carry harm check: rig 2 (3 runs, N 500) then rig 3 sealed (5 runs, full size), one core.
cd "$(dirname "$0")/../.." || exit 1
ARMS=cand0 sh traces/effort_state_rig/run2.sh
D=out/sealed/rig3-nocarry HL=0.001 T=f1occ-nocarry P=1 sh traces/effort_state_rig/run3.sh
echo alldone
