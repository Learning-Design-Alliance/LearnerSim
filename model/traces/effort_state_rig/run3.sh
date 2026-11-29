#!/bin/sh
# Rig 3 (traces/effort_state_rig.md "Rig 3"): f1occ + STATE_HL_SHORT 0.3, full size, spent seeds 0-4, 2 cores.
# SEALED (PROCESS 38): outputs and logs go to out/sealed/rig3-stateshort/ and are not read until the audit is recorded.
# Resume-safe.
cd "$(dirname "$0")/../.." || exit 1
D=${D:-out/sealed/rig3-stateshort}; mkdir -p $D
H="patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1,patterns.HARNESS_P8REL=1,patterns.HARNESS_IAFM=1,patterns.HARNESS_OCCRT=1"
S="V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8F_CA=0.30,GAME_HARD=2.0,GAME_BASE=-6.25,OBS_2PL=1,HARV_MAP=0.0,HARV_PAP=0.0,OCC_SD=0.32,V8E2_PSI=0.0,STATE_HL_SHORT=${HL:-0.3}"
T=${T:-f1occ-stateshort}
for s in 0 1 2 3 4; do echo $s; done | xargs -P ${P:-2} -I{} sh -c '
F='"$D"'/patterns-v7k-ee-'"$T"'-seed{}.json
[ -f $F ] && exit 0
OVERRIDE="'"$S,$H"'" TAG='"$T"' OMP_NUM_THREADS=1 python3 patterns.py --seed {} > '"$D"'/'"$T"'-seed{}.log 2>&1
mv out/patterns-v7k-ee-'"$T"'-seed{}.json $F 2>/dev/null
echo "seed {}: tracebacks $(grep -c Traceback '"$D"'/'"$T"'-seed{}.log)"'
echo done
