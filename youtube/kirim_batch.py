"""Dipakai sesi Claude (bukan Actions): siapkan satu batch Shorts untuk diunggah lewat API.

    python3 youtube/kirim_batch.py \
        --item s12-esteh /path/short-12.mp4 /path/short-12-upload.md "2026-12-16 12:00" \
        --item s14-uang  /path/short-14.mp4 /path/short-14-upload.md "2026-12-16 18:00"

Langkahnya:
 1. Tiap item dicek dengan unggah-youtube.py --coba --jadwal (judul, tag terlarang, 9:16, durasi, jam).
 2. Semua item ditaruh di branch yatim baru video-yt-<waktu> (tanpa riwayat, tidak pernah di main),
    satu folder unggah/<nama>/ berisi mp4 + paket unggah dengan baris "Jadwal:" yang sudah diisi.
 3. Workflow youtube.yml dijalankan dengan aksi=coba (gratis, tanpa kunci) untuk cek ulang di runner.
 4. Mencetak URL raw tiap video (untuk vidIQ/Instagram) dan perintah aksi=jadwal.
    Perintah itu baru boleh dijalankan sesudah Raihan bilang ya untuk batch ini dengan judul tiap video
    disebut; lalu run menunggu persetujuannya di GitHub. Skrip ini tidak pernah mengunggah ke YouTube.
"""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime

REPO = "Rehanajmi75/kantong-kiri-narasi"
ALAT = os.path.dirname(os.path.abspath(__file__))


def jalankan(cmd, **kw):
    return subprocess.run(cmd, check=True, text=True, **kw)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--item", nargs=4, action="append", required=True,
                   metavar=("NAMA", "VIDEO_MP4", "PAKET_MD", "JADWAL_WIB"))
    p.add_argument("--cabang", default=None, help="nama branch, bawaan video-yt-<YYYYMMDD-HHMM>")
    p.add_argument("--tanpa-coba-actions", action="store_true", help="jangan jalankan aksi=coba di Actions")
    a = p.parse_args()

    cabang = a.cabang or "video-yt-" + datetime.now().strftime("%Y%m%d-%H%M")
    if not re.fullmatch(r"(video|tmp)-[A-Za-z0-9._-]+", cabang):
        sys.exit("BERHENTI: nama branch harus diawali video- atau tmp-")
    kerja = tempfile.mkdtemp(prefix="kirim-batch-")
    folders = []
    try:
        for nama, video, paket, jadwal in a.item:
            if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,60}", nama):
                sys.exit(f"BERHENTI: nama folder {nama} hanya boleh huruf kecil, angka dan tanda minus")
            tujuan = os.path.join(kerja, "unggah", nama)
            os.makedirs(tujuan)
            shutil.copy2(video, tujuan)
            with open(paket, encoding="utf-8") as f:
                isi = [b for b in f.read().splitlines() if not re.match(r"^\s*Jadwal\s*:", b, re.I)]
            isi.append(f"Jadwal: {jadwal}")
            with open(os.path.join(tujuan, "info.md"), "w", encoding="utf-8") as f:
                f.write("\n".join(isi) + "\n")
            print(f"== cek {nama}")
            cek = subprocess.run([sys.executable, os.path.join(ALAT, "unggah-youtube.py"), tujuan,
                                  "--coba", "--jadwal"], stdout=subprocess.DEVNULL)
            if cek.returncode:
                sys.exit(f"BERHENTI: cek {nama} gagal (alasan di atas); batch tidak dikirim")
            folders.append(f"unggah/{nama}")

        g = ["git", "-C", kerja, "-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com"]
        jalankan(["git", "init", "-q", kerja])
        jalankan(g + ["checkout", "-q", "--orphan", cabang])
        jalankan(g + ["add", "-f", "."])
        jalankan(g + ["commit", "-q", "-m", f"Batch video sementara {cabang} (dihapus setelah unggah)"])
        jalankan(g + ["push", "-q", f"https://github.com/{REPO}", f"HEAD:refs/heads/{cabang}"])
        sha = subprocess.run(g + ["rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        print(f"\nBranch {cabang} ({sha[:7]}) berisi {len(folders)} video.")
    finally:
        shutil.rmtree(kerja, ignore_errors=True)

    folder_str = " ".join(folders)
    if not a.tanpa_coba_actions:
        jalankan(["gh", "api", "-X", "POST", f"repos/{REPO}/actions/workflows/youtube.yml/dispatches",
                  "-f", "ref=main", "-f", "inputs[aksi]=coba", "-f", f"inputs[cabang]={cabang}",
                  "-f", f"inputs[folder]={folder_str}"])
        print("aksi=coba dijalankan di Actions (cek hasilnya di run terbaru youtube.yml).")

    print("\nURL raw tiap video (untuk vidiq_video_upload Instagram, sebelum unggah YouTube menghapus branch):")
    for (nama, video, _, _), fol in zip(a.item, folders):
        print(f"  {nama}: https://raw.githubusercontent.com/{REPO}/{sha}/{fol}/{os.path.basename(video)}")
    print("\nSESUDAH Raihan bilang ya untuk batch ini (judul tiap video disebut), jalankan:")
    print(json.dumps({"aksi": "jadwal", "cabang": cabang, "folder": folder_str, "hapus_cabang": True}))
    print(f"  gh api -X POST repos/{REPO}/actions/workflows/youtube.yml/dispatches -f ref=main "
          f"-f 'inputs[aksi]=jadwal' -f 'inputs[cabang]={cabang}' -f 'inputs[folder]={folder_str}'")
    print("Lalu Raihan menyetujui run itu di GitHub (Review deployments).")


if __name__ == "__main__":
    main()
