"""Tambahkan satu baris di awal deskripsi video channel Kantong Kiri (videos.update, 50 unit kuota).

    python youtube/youtube-deskripsi.py <id> "baris teks"

Judul, tag, kategori dan bahasa dipertahankan. Kalau baris itu sudah ada, tidak diubah.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_umum as yt  # noqa: E402


def main():
    if len(sys.argv) != 3:
        yt.berhenti("pakai: youtube-deskripsi.py <id> \"baris teks\"")
    vid, baris = sys.argv[1], sys.argv[2].strip()
    if not re.fullmatch(r"[A-Za-z0-9_-]{11}", vid):
        yt.berhenti("id video tidak sah")
    if not baris or len(baris) > 300 or "<" in baris or ">" in baris:
        yt.berhenti("teks kosong, terlalu panjang, atau berisi < >")
    akses = yt.access_token()
    v = yt.daftar_video(akses, [vid])
    if not v:
        yt.berhenti(f"{vid}: bukan video channel ini")
    sn = v[0]["snippet"]
    des = sn.get("description", "")
    if baris in des:
        print(f"{vid}: baris sudah ada, tidak diubah"); return
    baru = {k: sn[k] for k in ("title", "categoryId", "tags", "defaultLanguage", "defaultAudioLanguage") if k in sn}
    baru["description"] = baris + "\n\n" + des
    yt.panggil("PUT", f"{yt.API}/videos", akses, badan={"id": vid, "snippet": baru}, params={"part": "snippet"})
    print(f"{vid}: deskripsi ditambah baris baru di awal")


if __name__ == "__main__":
    try:
        main()
    except yt.Gagal as e:
        yt.berhenti(str(e))
