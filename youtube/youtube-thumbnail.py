"""Pasang thumbnail kustom pada video channel Kantong Kiri (thumbnails.set, 50 unit kuota).

    python youtube/youtube-thumbnail.py <folder> <id> [<id> ...]

Gambar dibaca dari <folder>/<id>.jpg atau <folder>/<id>.png (maks 2 MB).
Dipakai supaya thumbnail Short YouTube sama dengan sampul Reel IG-nya.
"""
import argparse
import os
import re
import sys
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_umum as yt  # noqa: E402


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("folder")
    p.add_argument("id", nargs="+")
    a = p.parse_args()
    akses = yt.access_token()
    milik = {v["id"] for v in yt.daftar_video(akses, a.id) if "status" in v}
    gagal = False
    for vid in a.id:
        if not re.fullmatch(r"[A-Za-z0-9_-]{11}", vid):
            print(f"{vid}: id tidak sah, dilewati"); gagal = True; continue
        if vid not in milik:
            print(f"{vid}: bukan video channel ini, dilewati"); gagal = True; continue
        jalur = jenis = None
        for ext, j in ((".jpg", "image/jpeg"), (".png", "image/png")):
            c = os.path.join(a.folder, vid + ext)
            if os.path.exists(c):
                jalur, jenis = c, j
                break
        if not jalur:
            print(f"{vid}: gambar tidak ada di {a.folder}"); gagal = True; continue
        data = open(jalur, "rb").read()
        if len(data) > 2 * 1024 * 1024:
            print(f"{vid}: gambar lebih dari 2 MB"); gagal = True; continue
        req = urllib.request.Request(
            f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}&uploadType=media",
            data=data, method="POST", headers={"Authorization": f"Bearer {akses}", "Content-Type": jenis})
        try:
            with urllib.request.urlopen(req, timeout=120):
                print(f"{vid}: thumbnail terpasang ({os.path.basename(jalur)})")
        except urllib.error.HTTPError as e:
            print(f"{vid}: GAGAL ({yt.pesan_galat(e)})"); gagal = True
    sys.exit(1 if gagal else 0)


if __name__ == "__main__":
    main()
