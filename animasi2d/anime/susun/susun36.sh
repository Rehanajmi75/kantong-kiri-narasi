cd /tmp/kerja; L=$(cat daftar36.txt); for k in 0 1 2 3; do node penuh.js $k 4 "$L" & done; wait; echo LAPISAN $(date)
mkdir -p o36; for k in 0 1 2 3; do python3 penuh.py o36 $k 4 & done; wait; echo SELESAI $(date)
