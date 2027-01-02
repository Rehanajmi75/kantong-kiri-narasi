# frame.sh <vid> <keluar> <frame,...> [persen] [spp]   frame jadi video berlatar 3D: tokoh, render, olahan akhir. Sesudah siap.sh <vid>. Dikerjakan per 60 frame supaya disk tidak penuh
set -e; H=$(cd $(dirname $0); pwd); export KERJA=${KERJA:-/tmp/kerja}; v=$1; o=$(mkdir -p $2; cd $2; pwd); O=$KERJA/v$v
python3 $H/render3d.py $v info
for F in $(python3 -c "import sys;f=sys.argv[1].split(',');print(*[','.join(f[i:i+60]) for i in range(0,len(f),60)])" "$3"); do
  rm -rf $O/gp3 $O/ly $O/mentah; for q in 0 1 2 3; do node $H/lapis3d.js $v $q 4 "$F" & done; wait
  python3 $H/render3d.py $v $O/mentah ${4:-100} ${5:-12} "$F" > $O/render3d.log 2>&1 || { tail -20 $O/render3d.log; exit 1; }; grep FRAME $O/render3d.log | tail -1
  for q in 0 1 2 3; do python3 $H/poles3d.py $v $O/mentah $o $q 4 & done; wait
done
