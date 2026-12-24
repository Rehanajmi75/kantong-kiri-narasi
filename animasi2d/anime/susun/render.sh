# render.sh <adegan> <grup> <keluar> <n>
cd /tmp/kerja; N=$4
for k in 0 1 2 3; do node grup.js $2 60 $k $N 4 & done; wait
for k in 0 1 2 3; do python3 susun.py $1 $2 $3 60 $k $N 4 & done; wait
ffmpeg -y -loglevel error -framerate 60 -i $3/%04d.png -c:v libx264 -crf 16 -preset medium -pix_fmt yuv420p -movflags +faststart $3.mp4; echo SELESAI
