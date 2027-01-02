# cek.sh <vid> <keluar.jpg> <kolom> t1 t2 ...   lembar contoh frame
set -e; H=$(cd $(dirname $0); pwd); export KERJA=${KERJA:-/tmp/kerja}; v=$1 o=$2 k=$3; shift 3; cd $KERJA; rm -rf v$v/gp v$v/cek; node $H/lapis.js $v teks
if grep -q '^TIGAD=' $H/v$v.py; then F=$(python3 -c "import sys;print(','.join(str(round(float(x)*60)) for x in sys.argv[1:]))" "$@"); bash $H/../tiga-d/frame.sh $v v$v/cek "$F"; elif grep -q '^PK=1' $H/v$v.py; then F=$(python3 -c "import sys;print(','.join(str(round(float(x)*60)) for x in sys.argv[1:]))" "$@"); for i in 0 1 2 3; do node $H/pk.js $v v$v/cek $i 4 "$F" & done; wait; else
L=$(python3 $H/susun_video.py $v daftar "$@"); F=$(python3 -c "import sys;print(','.join(str(round(float(x)*60)) for x in sys.argv[1:]))" "$@")
for i in 0 1 2 3; do node $H/lapis.js $v $i 4 "$L" & done; wait; for i in 0 1 2 3; do python3 $H/susun_video.py $v v$v/cek $i 4 "$F" & done; wait; fi
python3 - $v $o $k $F <<'P'
import cv2,sys,numpy as np
v,o,k,F=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4].split(',');I=[]
for f in F:
    q=cv2.resize(cv2.imread((lambda q:q if __import__('os').path.exists(q) else q[:-3]+'jpg')(f'v{v}/cek/{int(f):05d}.png')),(396,704),interpolation=cv2.INTER_AREA);cv2.putText(q,f'{int(f)/60:.1f}',(8,696),0,.7,(255,255,255),2);I.append(q)
while len(I)%k:I.append(np.zeros_like(I[0]))
cv2.imwrite(o,cv2.vconcat([cv2.hconcat(I[i:i+k]) for i in range(0,len(I),k)]),[1,88])
P
