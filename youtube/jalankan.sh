#!/usr/bin/env bash
# Dipanggil oleh .github/workflows/youtube.yml. Nilai input dibaca dari variabel
# lingkungan (bukan disisipkan ke skrip) supaya aman dari injeksi.
set -euo pipefail
ALAT="$(cd "$(dirname "$0")" && pwd)"
PY=python3
# "--" di depan id: id YouTube boleh diawali tanda minus (contoh: -VNMkWJsRVI), dan tanpa itu argparse mengiranya pilihan.
# youtube-ganti-jam.py dan youtube-deskripsi.py membaca sys.argv langsung, jadi tidak perlu dan tidak boleh diberi "--".

if [[ "$AKSI" == "daftar" ]]; then
  read -r -a ids <<< "$VIDEO_ID"
  exec $PY "$ALAT/youtube-daftar.py" -- "${ids[@]}"
fi
if [[ "$AKSI" == "jadikan-publik" ]]; then
  read -r -a ids <<< "$VIDEO_ID"
  [[ ${#ids[@]} -gt 0 ]] || { echo "BERHENTI: isi video_id"; exit 1; }
  exec $PY "$ALAT/youtube-publik.py" -- "${ids[@]}"
fi
if [[ "$AKSI" == "jadikan-privat" ]]; then
  read -r -a ids <<< "$VIDEO_ID"
  [[ ${#ids[@]} -gt 0 ]] || { echo "BERHENTI: isi video_id"; exit 1; }
  exec $PY "$ALAT/youtube-privat.py" -- "${ids[@]}"
fi
if [[ "$AKSI" == "ganti-jam" ]]; then
  read -r -a ids <<< "$VIDEO_ID"
  [[ ${#ids[@]} -gt 0 && -n "$JADWAL" ]] || { echo "BERHENTI: isi video_id dan jadwal"; exit 1; }
  exec $PY "$ALAT/youtube-ganti-jam.py" "$JADWAL" "${ids[@]}"
fi
if [[ "$AKSI" == "tambah-deskripsi" ]]; then
  read -r -a ids <<< "$VIDEO_ID"
  [[ ${#ids[@]} -eq 1 ]] || { echo "BERHENTI: isi tepat satu video_id"; exit 1; }
  exec $PY "$ALAT/youtube-deskripsi.py" "${ids[0]}" "$TEKS"
fi
if [[ "$AKSI" == "thumbnail" ]]; then
  read -r -a ids <<< "$VIDEO_ID"
  [[ ${#ids[@]} -gt 0 ]] || { echo "BERHENTI: isi video_id"; exit 1; }
  dir="video/${FOLDER:-sampul}"
  [[ "$FOLDER" != *..* && "$FOLDER" != /* ]] || { echo "BERHENTI: folder tidak sah"; exit 1; }
  exec $PY "$ALAT/youtube-thumbnail.py" -- "$dir" "${ids[@]}"
fi

case "$CABANG" in
  video-*|tmp-*) ;;
  *) echo "BERHENTI: cabang harus branch sementara yang diawali video- atau tmp-"; exit 1 ;;
esac
read -r -a folders <<< "$FOLDER"
[[ ${#folders[@]} -gt 0 ]] || { echo "BERHENTI: isi folder"; exit 1; }
if [[ -n "$JADWAL" && ${#folders[@]} -gt 1 ]]; then
  echo "BERHENTI: input jadwal hanya untuk satu folder; untuk batch tulis Jadwal: di info.md tiap video"; exit 1
fi

opsi=()
[[ "$BUKAN_SHORTS" == "true" ]] && opsi+=(--bukan-shorts)
case "$AKSI" in
  coba)   opsi+=(--coba) ;;
  privat) ;;
  jadwal) if [[ -n "$JADWAL" ]]; then opsi+=(--jadwal "$JADWAL"); else opsi+=(--jadwal); fi ;;
  publik) opsi+=(--publik) ;;
  *) echo "BERHENTI: aksi $AKSI tidak dikenal"; exit 1 ;;
esac

# Video besar (>100 MB, batas berkas GitHub) dikirim sebagai potongan NAMA.mp4.part-000, -001, ...
# Sambung lagi jadi satu .mp4 sebelum dicek.
for f in "${folders[@]}"; do
  [[ "$f" != *..* && "$f" != /* ]] || { echo "BERHENTI: folder $f tidak sah"; exit 1; }
  shopt -s nullglob
  potongan=("video/$f"/*.mp4.part-*)
  shopt -u nullglob
  if [[ ${#potongan[@]} -gt 0 ]]; then
    utuh="${potongan[0]%.part-*}"
    cat "${potongan[@]}" > "$utuh"
    rm -f "${potongan[@]}"
    echo "Potongan disambung: $(basename "$utuh") ($(stat -c %s "$utuh") byte)"
  fi
done

# Video privat: branch hanya berisi NAMA.mp4.r2 (satu baris sha256), videonya diambil dari R2.
for f in "${folders[@]}"; do
  shopt -s nullglob
  for p in "video/$f"/*.mp4.r2; do
    python3 "$ALAT/../r2/r2.py" ambil "$(tr -d '[:space:]' < "$p")" "${p%.r2}"
    rm -f "$p"
    echo "Diambil dari R2, sha256 cocok: $(basename "${p%.r2}") ($(stat -c %s "${p%.r2}") byte)"
  done
  shopt -u nullglob
done

# Cek semua folder dulu supaya batch tidak berhenti di tengah karena metadata salah.
for f in "${folders[@]}"; do
  [[ "$f" != *..* && "$f" != /* ]] || { echo "BERHENTI: folder $f tidak sah"; exit 1; }
  echo "::group::Cek $f"
  cek=(--coba)
  [[ "$BUKAN_SHORTS" == "true" ]] && cek+=(--bukan-shorts)
  [[ "$AKSI" == "jadwal" ]] && { if [[ -n "$JADWAL" ]]; then cek+=(--jadwal "$JADWAL"); else cek+=(--jadwal); fi; }
  [[ "$AKSI" == "publik" ]] && cek+=(--publik)
  $PY "$ALAT/unggah-youtube.py" "video/$f" "${cek[@]}"
  echo "::endgroup::"
done
[[ "$AKSI" == "coba" ]] && exit 0

for f in "${folders[@]}"; do
  echo "::group::Unggah $f"
  $PY "$ALAT/unggah-youtube.py" "video/$f" "${opsi[@]}"
  echo "::endgroup::"
done
