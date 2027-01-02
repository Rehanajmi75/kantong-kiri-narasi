# siap.sh <vid>   siapkan runner: alat, huruf, lapisan latar (dari ../latar), waktu kata, teks
set -e; H=$(cd $(dirname $0); pwd); export KERJA=${KERJA:-/tmp/kerja}; v=$1; mkdir -p $KERJA; 
# unduhan kadang macet tanpa galat: dibatasi waktu lalu diulang
ulang(){ local i;for i in 1 2 3;do timeout -k 10 240 "$@" && return 0;echo "diulang ($i): $*";sleep 5;done;return 1;}
command -v ffmpeg >/dev/null || { ulang sudo apt-get update -qq; ulang sudo apt-get install -y -qq ffmpeg; }
ulang pip install -q numpy scipy opencv-python-headless fonttools brotli; (cd $KERJA; npm init -y >/dev/null; ulang npm i --silent @napi-rs/canvas@1)
python3 -c "from fontTools.ttLib import TTFont;f=TTFont('$H/../../baloo.woff2');f.flavor=None;f.save('$KERJA/baloo.ttf')"
if grep -q '^TIGAD=' $H/v$v.py; then # latar 3D: panduan/latar-3d.md
  [ -z "$GITHUB_ACTIONS" ] || ulang sudo apt-get install -y -qq libsm6 libxi6 libxfixes3 libxrender1 libxext6 libxkbcommon0 libgl1 # pustaka sistem yang dicari bpy
  ulang pip install -q bpy==5.3.1 pillow # hanya ada untuk Python 3.13
  python3 $H/waktu.py $v; node $H/lapis.js $v teks; python3 $H/../tiga-d/render3d.py $v info; exit; fi
if ! grep -q '^PK=1' $H/v$v.py; then
cp $H/../susun/kuw.py $KERJA/; node $H/masker.js $KERJA/mask; mkdir -p $KERJA/bg
for n in $(python3 -c "import sys;sys.path.insert(0,'$H');import v$v as C;print(*sorted({a[1].rstrip('-') for a in C.ADEGAN}))"); do r=$(grep "^$n " $H/latar.txt | cut -d' ' -f2); cp $H/../latar/$n-$r.png $KERJA/bg/$n.png; python3 $H/potong.py $n $KERJA/bg/$n.png $KERJA/mask $KERJA/lap; done; fi
python3 $H/waktu.py $v; node $H/lapis.js $v teks
