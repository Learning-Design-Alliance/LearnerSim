#!/bin/bash
# S2 review: base / stamina-only / state-off-only / candidate on SPENT seeds 0-4, full size, copy of HEAD code.
cd "$(dirname "$0")/../wm"
export H="patterns.HARNESS_1101=1,patterns.HARNESS_1101B=1,patterns.HARNESS_STAMINA=1"
run() { tag=$1; ov=$2; [ "$ov" = "-" ] && ov=""; s=$3; f=out/patterns-v7k-ee-$tag-seed$s.json; [ -f $f ] && return; OVERRIDE="$H$ov" TAG=$tag OMP_NUM_THREADS=1 python3 patterns.py --seed $s > out/$tag-$s.log 2>&1; }
export -f run
for s in 0 1 2 3 4; do
  echo "rv-base - $s"; echo "rv-stam ,STAMINA=0.2 $s"; echo "rv-cand ,STAMINA=0.2,STATE_SD=0.0,ENGAGE_SD=0.0 $s"; echo "rv-state ,STATE_SD=0.0,ENGAGE_SD=0.0 $s"
done | xargs -P 4 -L 1 bash -c 'run "$0" "$1" "$2"'
echo done
