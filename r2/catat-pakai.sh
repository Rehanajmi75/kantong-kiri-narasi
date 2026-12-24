#!/usr/bin/env bash
# Tulis r2/pemakaian.json ke main. Hanya jumlah byte per folder, tanpa nama berkas.
set -euo pipefail
cd "$(dirname "$0")/.."
git config user.name "github-actions[bot]"; git config user.email "41898283+github-actions[bot]@users.noreply.github.com"
for i in 1 2 3 4 5; do
  git fetch -q origin main && git checkout -q -f -B catat-pakai FETCH_HEAD
  python3 r2/r2.py pakai
  git add r2/pemakaian.json && git commit -qm "R2: pemakaian [skip ci]" && git push -q origin HEAD:main && exit 0
  sleep $((RANDOM % 8 + 3))
done
exit 1
