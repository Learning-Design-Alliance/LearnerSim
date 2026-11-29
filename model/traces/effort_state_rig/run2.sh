#!/bin/sh
# Rig 2 screen (traces/effort_state_rig.md "Rig 2"): f1occ and f1occ + STATE_HL_SHORT 0.3, N = 500, spent seeds 0-2,
# one core. Resume-safe: a run whose output exists is skipped.
cd "$(dirname "$0")/../.." || exit 1
H="patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_1104=1,patterns.HARNESS_P8REL=1,patterns.HARNESS_IAFM=1,patterns.HARNESS_OCCRT=1"
S="V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8F_CA=0.30,GAME_HARD=2.0,GAME_BASE=-6.25,OBS_2PL=1,HARV_MAP=0.0,HARV_PAP=0.0,OCC_SD=0.32,V8E2_PSI=0.0,N_LEARNERS=500"
ARMS=${ARMS:-"f1 cand"}  # 6 Nov: f1 seed 0 matched the 5 Nov f1occ-hc500 run on all 440 statistics, so ARMS=cand
for s in 0 1 2; do
  for a in $ARMS; do
    case $a in f1) T=esr2-f1occ500; X="";; cand) T=esr2-f1occ500-hl03; X=",STATE_HL_SHORT=0.3";; cand0) T=esr2-f1occ500-nocarry; X=",STATE_HL_SHORT=0.001";; esac
    F=out/patterns-v7k-ee-$T-seed$s.json
    [ -f $F ] || OVERRIDE="$S$X,$H" TAG=$T OMP_NUM_THREADS=1 python3 patterns.py --seed $s > traces/effort_state_rig/$T-seed$s.log 2>&1
    grep -l Traceback traces/effort_state_rig/$T-seed$s.log
  done
done
echo done
