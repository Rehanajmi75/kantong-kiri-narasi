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
    disebut. Skrip ini tidak pernah mengunggah ke YouTube.

Video privat: isi VIDEO_MP4 dengan "r2:<sha256>:<byte>", persis seperti yang dicetak r2/render.py ambil.
Branch-nya lalu tidak berisi video. Judul, deskripsi, dan jadwalnya tetap terlihat di branch itu.

Video panjang: tambah --bukan-shorts. Berkas di atas 90 MB dipotong jadi NAMA.mp4.part-000 dst
(batas berkas GitHub 100 MB); jalankan.sh menyambungnya lagi di runner. --thumbnail NAMA GAMBAR
menaruh thumbnail.jpg di folder item; unggah-youtube.py memasangnya sesudah video terunggah.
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


BATAS_GITHUB = 90 * 1024 * 1024
sys.path.insert(0, os.path.join(os.path.dirname(ALAT), "scripts"))
import akun  # noqa: E402


def sudah_diunggah():
    """{folder: id} dari catatan terbaru di main, bukan dari salinan lokal."""
    akun.git("fetch", "-q", "origin", "main")
    baris = akun.git("show", "FETCH_HEAD:youtube/status-unggahan.jsonl").splitlines()
    return {x["folder"]: x["id"] for x in map(json.loads, filter(str.strip, baris)) if x.get("aksi") == "unggah-jadwal" and x.get("folder") and x.get("id")}


def jalankan(cmd, **kw):
    return subprocess.run(cmd, check=True, text=True, **kw)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--item", nargs=4, action="append", required=True,
                   metavar=("NAMA", "VIDEO_MP4", "PAKET_MD", "JADWAL_WIB"))
    p.add_argument("--cabang", default=None, help="nama branch, bawaan video-yt-<YYYYMMDD-HHMM>")
    p.add_argument("--tanpa-coba-actions", action="store_true", help="jangan jalankan aksi=coba di Actions")
    p.add_argument("--bukan-shorts", action="store_true", help="batch video panjang (16:9, lebih dari 3 menit)")
    p.add_argument("--thumbnail", nargs=2, action="append", default=[], metavar=("NAMA", "GAMBAR"),
                   help="thumbnail kustom untuk item NAMA (jpg/png, maks 2 MB)")
    p.add_argument("--ulang", action="store_true", help="hanya kalau video lamanya sudah dihapus Raihan dari YouTube")
    a = p.parse_args()
    akun.wajib()  # dua akun Claude bergantian, lihat scripts/akun.py
    ada = {} if a.ulang else sudah_diunggah()
    for nama, *_ in a.item:
        if f"unggah/{nama}" in ada:
            sys.exit(f"BERHENTI: {nama} sudah pernah diunggah ke YouTube, id {ada['unggah/' + nama]}. Jangan diunggah dua kali.")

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
            m = re.fullmatch(r"r2:([0-9a-f]{64}):(\d+)", video)
            if m:  # video privat di R2: branch hanya berisi sha256-nya, runner yang mengambil videonya
                with open(os.path.join(tujuan, nama + ".mp4.r2"), "w") as f:
                    f.write(m.group(1) + "\n")
            elif not os.path.isfile(video):
                sys.exit(f"BERHENTI: {video} tidak ada")
            else:
                shutil.copy2(video, tujuan)
            with open(paket, encoding="utf-8") as f:
                isi = [b for b in f.read().splitlines() if not re.match(r"^\s*Jadwal\s*:", b, re.I)]
            isi.append(f"Jadwal: {jadwal}")
            with open(os.path.join(tujuan, "info.md"), "w", encoding="utf-8") as f:
                f.write("\n".join(isi) + "\n")
            print(f"== cek {nama}" + (" (videonya di R2, jadi dicek di Actions dengan aksi=coba)" if m else ""))
            cek = m or subprocess.run([sys.executable, os.path.join(ALAT, "unggah-youtube.py"), tujuan,
                                  "--coba", "--jadwal"] + (["--bukan-shorts"] if a.bukan_shorts else []),
                                 stdout=subprocess.DEVNULL)
            if not m and cek.returncode:
                sys.exit(f"BERHENTI: cek {nama} gagal (alasan di atas); batch tidak dikirim")
            for tn, gambar in a.thumbnail:
                if tn == nama:
                    if os.path.getsize(gambar) > 2_000_000:
                        sys.exit(f"BERHENTI: thumbnail {gambar} lebih dari 2 MB")
                    shutil.copy2(gambar, os.path.join(tujuan, "thumbnail" + os.path.splitext(gambar)[1].lower()))
            mp4 = os.path.join(tujuan, os.path.basename(video))
            if not m and os.path.getsize(mp4) > BATAS_GITHUB:  # GitHub menolak berkas > 100 MB; jalankan.sh menyambungnya lagi
                with open(mp4, "rb") as f:
                    k = 0
                    while True:
                        blok = f.read(BATAS_GITHUB)
                        if not blok:
                            break
                        with open(f"{mp4}.part-{k:03d}", "wb") as o:
                            o.write(blok)
                        k += 1
                os.remove(mp4)
                print(f"   {os.path.basename(mp4)} dipotong jadi {k} bagian")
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
                  "-f", f"inputs[folder]={folder_str}"] + (["-f", "inputs[bukan_shorts]=true"] if a.bukan_shorts else []))
        print("aksi=coba dijalankan di Actions (cek hasilnya di run terbaru youtube.yml).")

    if a.bukan_shorts:
        print("\n(Video panjang dipotong per 90 MB di branch; URL raw di bawah hanya berlaku untuk video yang tidak dipotong.)")
    print("\nURL raw tiap video (untuk vidiq_video_upload Instagram, sebelum unggah YouTube menghapus branch):")
    for (nama, video, _, _), fol in zip(a.item, folders):
        if video.startswith("r2:"):
            print(f"  {nama}: tidak ada, videonya privat di R2")
            continue
        print(f"  {nama}: https://raw.githubusercontent.com/{REPO}/{sha}/{fol}/{os.path.basename(video)}")
    print("\nSESUDAH Raihan bilang ya untuk batch ini (judul tiap video disebut), jalankan:")
    print(json.dumps({"aksi": "jadwal", "cabang": cabang, "folder": folder_str, "hapus_cabang": True}))
    print(f"  gh api -X POST repos/{REPO}/actions/workflows/youtube.yml/dispatches -f ref=main "
          f"-f 'inputs[aksi]=jadwal' -f 'inputs[cabang]={cabang}' -f 'inputs[folder]={folder_str}'"
          + (" -f 'inputs[bukan_shorts]=true'" if a.bukan_shorts else ""))
    print("Lalu Raihan menyetujui run itu di GitHub (Review deployments).")


if __name__ == "__main__":
    main()
