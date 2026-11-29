set -u
# usage: bash run.sh <whole-model dir> <dir holding ident2.py and world_before.py (the pre-amendment world.py)>
WM=$1; D=$2; PF=$(cd "$WM" && python3 -c "import age_runs as A; print(A.MODEL_SWITCHES)")
cd $D
echo "== T1 amended defaults vs before (60 days)"; OMP_NUM_THREADS=1 python3 -I ident2.py $WM $WM/world.py "" $D/world_before.py "" 0 60
echo "== T2 amended pf2 vs before pf2 (60 days)"; OMP_NUM_THREADS=1 python3 -I ident2.py $WM $WM/world.py "$PF" $D/world_before.py "$PF" 0 60
echo "== T3 amended pf2+V8_ADOL=1, AGE_CYCLES 0 vs before (60 days)"; OMP_NUM_THREADS=1 python3 -I ident2.py $WM $WM/world.py "$PF,V8_ADOL=1" $D/world_before.py "$PF,V8_ADOL=1" 0 60
echo "== NEG counted config (pf2+V8_ADOL=1+AGE_CYCLES=1), amended vs before, all fields (5 days; must differ: the three logs)"; OMP_NUM_THREADS=1 python3 -I ident2.py $WM $WM/world.py "$PF,V8_ADOL=1,AGE_CYCLES=1" $D/world_before.py "$PF,V8_ADOL=1,AGE_CYCLES=1" 0 5
echo "== T5 counted config, amended vs before, every field but assigned, skipped, attr_counts (5 days)"; OMP_NUM_THREADS=1 python3 -I ident2.py $WM $WM/world.py "$PF,V8_ADOL=1,AGE_CYCLES=1" $D/world_before.py "$PF,V8_ADOL=1,AGE_CYCLES=1" 0 5 assigned,skipped,attr_counts
echo IDENTDONE
