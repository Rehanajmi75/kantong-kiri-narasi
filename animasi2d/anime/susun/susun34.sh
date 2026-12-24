cd /tmp/kerja; while pgrep -f "penuh.js [0-3] 4" >/dev/null; do sleep 1; done
rm -rf /tmp/kerja/o34; mkdir o34; for i in $(seq -f %04g 0 1055); do ln o33/$i.png o34/$i.png; done
F=$(seq -s, 1056 3023); for k in 0 1 2 3; do python3 penuh.py o34 $k 4 $F & done; wait; echo SELESAI
