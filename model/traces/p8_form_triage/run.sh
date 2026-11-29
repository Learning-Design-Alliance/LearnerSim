#!/bin/sh
# Rig 2 screen (traces/p8_form_triage.md): arms f1, f1+K1, f1+K2 on spent seeds 0 and 1, N = 500, at most 3 cores.
cd "$(dirname "$0")/../.." || exit 1
S="V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8F_CA=0.30,GAME_HARD=2.0,GAME_BASE=-6.25,OBS_2PL=1,HARV_MAP=0.0,HARV_PAP=0.0,V8E2_PSI=0.0,N_LEARNERS=500,patterns.HARNESS_P8REL=1"
for s in 0 1; do for a in f1 k1 k2; do echo "$a $s"; done; done | xargs -P 3 -L 1 sh -c '
case $0 in f1) X="";; k1) X=",OCC_SD=0.3";; k2) X=",CURRIC_LESSON=1,RATE_COMMON=1";; esac
F=traces/p8_form_triage/$0-seed$1.json; [ -f $F ] || OVERRIDE="'"$S"'$X" OMP_NUM_THREADS=1 python3 traces/p8_form_triage.py --world $0 --seed $1 > traces/p8_form_triage/$0-seed$1.log 2>&1'
echo done
