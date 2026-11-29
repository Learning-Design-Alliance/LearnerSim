#!/bin/sh
# Whole-model recordings (traces/effort_state_rig.md, whole-model section): f1occ switches, full size, spent seeds 0-1.
cd "$(dirname "$0")/../.." || exit 1
SW="V8E2=1,V8E4=1,VALUE_UNITS=1,V8E5=1,V8F=1,V8F_BV=0.0,V8F_BI=0.40,V8F_CA=0.30,GAME_HARD=2.0,GAME_BASE=-6.25,OBS_2PL=1,HARV_MAP=0.0,HARV_PAP=0.0,OCC_SD=0.32,V8E2_PSI=0.0"
for c in hl03:0.3 phi0:0.001 base:0; do n=${c%%:*}; v=${c##*:}
  for s in 0 1; do
    [ -f traces/effort_state_rig/whole-$n-seed$s.npy ] || OVERRIDE="$SW,STATE_HL_SHORT=$v" OMP_NUM_THREADS=1 python3 traces/effort_state_whole.py --record $s $n
  done
done
echo done
