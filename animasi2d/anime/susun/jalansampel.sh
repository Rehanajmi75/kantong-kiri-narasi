cd /tmp/kerja; rm -rf gs0 gs1 gs2 oS; for k in 0 1 2 3; do node sampel.js $k 4 & done; wait; date; for k in 0 1 2 3; do python3 sampel.py oS $k 4 & done; wait; date; echo SELESAI
