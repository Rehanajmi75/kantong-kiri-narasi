# siap.sh <vid>   siapkan runner: alat, huruf, lapisan latar, waktu kata, teks
set -e; H=$(cd $(dirname $0); pwd); export KERJA=${KERJA:-/tmp/kerja}; v=$1; mkdir -p $KERJA; sudo apt-get update -qq; sudo apt-get install -y -qq ffmpeg
pip install -q numpy scipy opencv-python-headless fonttools brotli; (cd $KERJA; npm init -y >/dev/null; npm i --silent @napi-rs/canvas@1)
python3 -c "from fontTools.ttLib import TTFont;f=TTFont('$H/../../baloo.woff2');f.flavor=None;f.save('$KERJA/baloo.ttf')"
if ! grep -q '^PK=1' $H/v$v.py; then
cp $H/../susun/kuw.py $KERJA/; node $H/masker.js $KERJA/mask; git fetch -q --depth 1 origin gambar-sementara; mkdir -p $KERJA/bg
for n in $(python3 -c "import sys;sys.path.insert(0,'$H');import v$v as C;print(*sorted({a[1].rstrip('-') for a in C.ADEGAN}))"); do r=$(grep "^$n " $H/latar.txt | cut -d' ' -f2); git show FETCH_HEAD:gambar/draf-akhir-tahun/$n-$r.png > $KERJA/bg/$n.png; python3 $H/potong.py $n $KERJA/bg/$n.png $KERJA/mask $KERJA/lap; done; fi
python3 $H/waktu.py $v; node $H/lapis.js $v teks
