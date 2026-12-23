cd /tmp/kerja; rm -rf gp o33; for k in 0 1 2 3; do node penuh.js $k 4 & done; wait; date; for k in 0 1 2 3; do python3 penuh.py o33 $k 4 & done; wait; date; echo SELESAI
