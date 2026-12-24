# sampul.sh <vid> <detik...>  gambar bersih tanpa kartu dan teks, untuk bahan sampul -> $KERJA/smp/<vid>-<detik>.png
H=$(cd $(dirname $0); pwd); export KERJA=${KERJA:-/tmp/kerja} SAMPUL=1; v=$1; shift; cd $KERJA; mkdir -p smp/$v
F=$(python3 -c "import sys;print(','.join(str(round(float(x)*60)) for x in sys.argv[1:]))" "$@")
if grep -q '^PK=1' $H/v$v.py; then node $H/pk.js $v smp/$v 0 1 "$F"; else L=$(python3 $H/susun_video.py $v daftar "$@"); node $H/lapis.js $v 0 1 "$L"; python3 $H/susun_video.py $v smp/$v 0 1 "$F"; fi
