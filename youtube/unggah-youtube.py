"""Unggah satu video (termasuk Shorts) ke channel Kantong Kiri lewat YouTube Data API v3.

    python youtube/unggah-youtube.py <folder-video> --coba
    python youtube/unggah-youtube.py <folder-video>                      # privat (bawaan)
    python youtube/unggah-youtube.py <folder-video> --jadwal "2026-12-16 18:00"
    python youtube/unggah-youtube.py <folder-video> --jadwal              # pakai "Jadwal:" di info.md
    python youtube/unggah-youtube.py <folder-video> --publik

Isi folder:
  - tepat satu berkas .mp4
  - info.md (atau *-upload.md) berisi baris "Judul:", "Tag:", opsional "Kategori:", "Jadwal:",
    "Deskripsi:" (deskripsi boleh beberapa baris sampai baris "Tag:")
  - caption.txt (opsional): kalau ada, dipakai sebagai deskripsi
Jam jadwal dibaca sebagai WIB (ubah dengan --zona).
"""
import argparse
import glob
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_umum as yt  # noqa: E402

KATEGORI_BAWAAN = "27"  # Education
POTONGAN = 8 * 1024 * 1024  # kelipatan 256 KiB


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("folder")
    p.add_argument("--coba", action="store_true", help="hanya tampilkan metadata, tidak mengunggah")
    mode = p.add_mutually_exclusive_group()
    mode.add_argument("--jadwal", nargs="?", const="info", metavar='"YYYY-MM-DD HH:MM"',
                      help="privat lalu tayang otomatis pada jam itu (tanpa nilai: ambil dari info.md)")
    mode.add_argument("--publik", action="store_true", help="langsung publik")
    p.add_argument("--zona", default=None, help="zona waktu jadwal, bawaan Asia/Jakarta (WIB)")
    p.add_argument("--bukan-shorts", action="store_true", help="video panjang: lewati cek 9:16 dan 3 menit")
    a = p.parse_args()
    try:
        jalankan(a)
    except yt.Gagal as e:
        yt.berhenti(str(e))


def baca_info(folder):
    kandidat = [os.path.join(folder, "info.md")] + sorted(glob.glob(os.path.join(folder, "*-upload.md")))
    berkas = next((k for k in kandidat if os.path.exists(k)), None)
    if not berkas:
        raise yt.Gagal("tidak ada info.md atau *-upload.md di folder")
    info, kunci, desk = {}, None, []
    with open(berkas, encoding="utf-8") as f:
        for baris in f.read().splitlines():
            m = re.match(r"^\s*(Judul|Title|Tag|Tags|Kategori|Category|Jadwal|Deskripsi|Description)\s*:\s*(.*)$",
                         baris, re.I)
            if m:
                kunci = m.group(1).lower()
                nilai = m.group(2).strip()
                if kunci in ("deskripsi", "description"):
                    kunci = "deskripsi"
                    if nilai:
                        desk.append(nilai)
                else:
                    info[{"title": "judul", "tags": "tag", "category": "kategori"}.get(kunci, kunci)] = nilai
                    kunci = None
            elif kunci == "deskripsi":
                desk.append(baris)
    info["deskripsi"] = "\n".join(desk).strip()
    caption = os.path.join(folder, "caption.txt")
    if os.path.exists(caption):
        with open(caption, encoding="utf-8") as f:
            info["deskripsi"] = f.read().strip()
    info["_berkas"] = os.path.basename(berkas)
    return info


def tag_terlarang():
    jalur = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tag-terlarang.txt")
    hasil = set()
    if os.path.exists(jalur):
        with open(jalur, encoding="utf-8") as f:
            for b in f:
                b = b.strip().lower()
                if b and not b.startswith("#"):
                    hasil.add(b)
    return hasil


def susun_metadata(a, info):
    judul = info.get("judul", "").strip()
    if not judul:
        raise yt.Gagal("judul kosong")
    if len(judul) > 100:
        raise yt.Gagal(f"judul {len(judul)} karakter, maksimal 100")
    desk = info.get("deskripsi", "")
    for teks, apa in ((judul, "judul"), (desk, "deskripsi")):
        if "<" in teks or ">" in teks:
            raise yt.Gagal(f"{apa} berisi tanda < atau >, YouTube menolaknya")
    if len(desk.encode("utf-8")) > 5000:
        raise yt.Gagal("deskripsi lebih dari 5000 byte")
    tags = [t.strip() for t in info.get("tag", "").split(",") if t.strip()]
    panjang = sum(len(t) + (2 if " " in t else 0) for t in tags) + max(len(tags) - 1, 0)
    if panjang > 500:
        raise yt.Gagal(f"total tag {panjang} karakter, maksimal 500")
    larang = tag_terlarang()
    kena = [t for t in tags if t.lower() in larang]
    kena += [h for h in re.findall(r"#(\w+)", judul + " " + desk) if h.lower() in larang]
    if kena:
        raise yt.Gagal("tag terlarang ditemukan: " + ", ".join(sorted(set(kena))) +
                       " (daftar di youtube/tag-terlarang.txt)")
    kat = re.search(r"\d+", info.get("kategori", ""))
    status = {
        "privacyStatus": "public" if a.publik else "private",
        "selfDeclaredMadeForKids": False,
        "containsSyntheticMedia": True,
        "embeddable": True,
        "publicStatsViewable": True,
        "license": "youtube",
    }
    if a.jadwal:
        teks = info.get("jadwal", "") if a.jadwal == "info" else a.jadwal
        if not teks:
            raise yt.Gagal("--jadwal tanpa nilai, tapi info.md tidak punya baris Jadwal:")
        status["publishAt"] = yt.jadwal_ke_utc(teks, a.zona)
    return {
        "snippet": {
            "title": judul,
            "description": desk,
            "tags": tags,
            "categoryId": kat.group(0) if kat else KATEGORI_BAWAAN,
            "defaultLanguage": "id",
            "defaultAudioLanguage": "id",
        },
        "status": status,
    }


def jalankan(a):
    folder = os.path.abspath(a.folder)
    if not os.path.isdir(folder):
        raise yt.Gagal(f"folder {a.folder} tidak ada")
    video = sorted(glob.glob(os.path.join(folder, "*.mp4")))
    if len(video) != 1:
        raise yt.Gagal(f"folder harus berisi tepat satu .mp4 (ada {len(video)})")
    video = video[0]
    lebar, tinggi, detik = yt.info_mp4(video)
    info = baca_info(folder)
    meta = susun_metadata(a, info)
    shorts = not a.bukan_shorts
    if shorts:
        if tinggi <= lebar:
            raise yt.Gagal(f"video {lebar}x{tinggi} tidak tegak; Shorts harus 9:16 (pakai --bukan-shorts untuk video panjang)")
        if detik and detik > 180:
            raise yt.Gagal(f"video {detik:.1f} detik; Shorts maksimal 3 menit")
    besar = os.path.getsize(video)
    st = meta["status"]
    print(f"Folder     : {a.folder}  (metadata dari {info['_berkas']})")
    print(f"Video      : {os.path.basename(video)}  {lebar}x{tinggi}, {detik:.1f} detik, {besar / 1e6:.1f} MB")
    print(f"Judul      : {meta['snippet']['title']}  ({len(meta['snippet']['title'])} karakter)")
    print(f"Tag        : {', '.join(meta['snippet']['tags'])}")
    print(f"Kategori   : {meta['snippet']['categoryId']}")
    print(f"Privasi    : {st['privacyStatus']}" + (f", tayang {yt.ke_lokal(st['publishAt'], a.zona)} WIB"
                                                    f" ({st['publishAt']})" if "publishAt" in st else ""))
    if "publishAt" not in st and info.get("jadwal"):
        utc = yt.jadwal_ke_utc(info["jadwal"], a.zona)
        print(f"Jadwal info: {info['jadwal']} WIB ({utc}), dipakai kalau aksi jadwal / --jadwal")
    print("Label      : bukan untuk anak, berisi konten sintetis/AI")
    print("Deskripsi  :\n" + "\n".join("  " + b for b in meta["snippet"]["description"].splitlines()))
    if a.coba:
        print("\nMode --coba: tidak ada yang diunggah.")
        return
    akses = yt.access_token()
    hasil = unggah(akses, video, besar, meta)
    vid = hasil["id"]
    hs = periksa_sesudah(akses, vid, st)
    url = yt.url_video(vid, shorts)
    aksi = "jadwal" if "publishAt" in st else st["privacyStatus"]
    print(f"\nID video     : {vid}")
    print(f"URL          : {url}")
    print(f"privacyStatus: {hs.get('privacyStatus')}")
    print(f"publishAt    : {yt.ke_lokal(hs.get('publishAt'), a.zona)} WIB" if hs.get("publishAt") else "publishAt    : -")
    print(f"uploadStatus : {hs.get('uploadStatus')}")
    pasang_thumbnail(akses, vid, folder)
    yt.catat(f"unggah-{aksi}", meta["snippet"]["title"], vid, url, hs.get("privacyStatus"),
             hs.get("publishAt"), hs.get("uploadStatus"), folder=a.folder.removeprefix("video/"))
    ringkas = os.environ.get("GITHUB_STEP_SUMMARY")
    if ringkas:
        with open(ringkas, "a", encoding="utf-8") as f:
            f.write(f"- **{meta['snippet']['title']}**: {url} ({hs.get('privacyStatus')}, "
                    f"publishAt {yt.ke_lokal(hs.get('publishAt'))} WIB, {hs.get('uploadStatus')})\n")


def pasang_thumbnail(akses, vid, folder):
    """thumbnail.jpg / thumbnail.png di folder dipasang sebagai thumbnail. Gagal = peringatan saja
    (thumbnail kustom butuh channel yang sudah verifikasi nomor HP)."""
    for nama, jenis in (("thumbnail.jpg", "image/jpeg"), ("thumbnail.png", "image/png")):
        jalur = os.path.join(folder, nama)
        if not os.path.exists(jalur):
            continue
        with open(jalur, "rb") as f:
            data = f.read()
        url = f"https://www.googleapis.com/upload/youtube/v3/thumbnails/set?videoId={vid}&uploadType=media"
        req = urllib.request.Request(url, data=data, method="POST", headers={
            "Authorization": f"Bearer {akses}", "Content-Type": jenis})
        try:
            with urllib.request.urlopen(req, timeout=120):
                print(f"Thumbnail    : {nama} terpasang")
        except urllib.error.HTTPError as e:
            print(f"PERINGATAN: thumbnail tidak terpasang ({yt.pesan_galat(e)}); pasang manual di YouTube Studio")
        return


def unggah(akses, video, besar, meta):
    url = f"{yt.UNGGAH}?uploadType=resumable&part=snippet,status"
    req = urllib.request.Request(url, data=json.dumps(meta).encode("utf-8"), method="POST", headers={
        "Authorization": f"Bearer {akses}",
        "Content-Type": "application/json; charset=UTF-8",
        "X-Upload-Content-Length": str(besar),
        "X-Upload-Content-Type": "video/mp4",
    })
    try:
        with urllib.request.urlopen(req, timeout=120) as r:
            sesi = r.headers["Location"]
    except urllib.error.HTTPError as e:
        raise yt.Gagal("gagal membuka sesi unggah: " + yt.pesan_galat(e))
    if not sesi:
        raise yt.Gagal("Google tidak memberi URL sesi unggah")
    posisi, gagal = 0, 0
    with open(video, "rb") as f:
        while True:
            f.seek(posisi)
            potong = f.read(POTONGAN)
            akhir = posisi + len(potong) - 1
            req = urllib.request.Request(sesi, data=potong, method="PUT", headers={
                "Authorization": f"Bearer {akses}",
                "Content-Type": "video/mp4",
                "Content-Range": f"bytes {posisi}-{akhir}/{besar}",
            })
            try:
                with urllib.request.urlopen(req, timeout=300) as r:
                    print(f"Terunggah {besar / 1e6:.1f} MB")
                    return json.load(r)
            except urllib.error.HTTPError as e:
                if e.code == 308:
                    posisi = _posisi_dari_range(e.headers.get("Range"))
                    print(f"  {posisi / besar * 100:5.1f}%")
                    gagal = 0
                    continue
                if e.code in (500, 502, 503, 504) and gagal < 6:
                    gagal += 1
                    time.sleep(2 ** gagal)
                    posisi = _tanya_posisi(akses, sesi, besar)
                    continue
                raise yt.Gagal("unggah gagal: " + yt.pesan_galat(e))
            except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
                if gagal < 6:
                    gagal += 1
                    time.sleep(2 ** gagal)
                    posisi = _tanya_posisi(akses, sesi, besar)
                    continue
                raise yt.Gagal(f"unggah gagal karena jaringan: {e}")


def _posisi_dari_range(teks):
    m = re.search(r"bytes=\d+-(\d+)", teks or "")
    return int(m.group(1)) + 1 if m else 0


def _tanya_posisi(akses, sesi, besar):
    req = urllib.request.Request(sesi, data=b"", method="PUT", headers={
        "Authorization": f"Bearer {akses}", "Content-Range": f"bytes */{besar}"})
    try:
        with urllib.request.urlopen(req, timeout=60):
            return besar
    except urllib.error.HTTPError as e:
        if e.code == 308:
            return _posisi_dari_range(e.headers.get("Range"))
        raise yt.Gagal("sesi unggah tidak bisa dilanjutkan: " + yt.pesan_galat(e))


def periksa_sesudah(akses, vid, diminta):
    """Tunggu sebentar sampai video diproses, lalu bandingkan dengan yang diminta."""
    status = {}
    for _ in range(12):
        items = yt.daftar_video(akses, [vid])
        if items:
            status = items[0].get("status", {})
            proses = items[0].get("processingDetails", {}).get("processingStatus")
            if status.get("uploadStatus") != "uploaded" or proses in ("succeeded", "failed", "terminated"):
                break
        time.sleep(15)
    if status.get("uploadStatus") in ("rejected", "failed"):
        print(f"PERINGATAN: video {status.get('uploadStatus')}: "
              f"{status.get('rejectionReason') or status.get('failureReason')}")
    if diminta.get("privacyStatus") == "public" and status.get("privacyStatus") == "private":
        print("PERINGATAN: diminta publik tapi tercatat privat. Kemungkinan dikunci privat karena proyek API "
              "belum diaudit. Cek di YouTube Studio; kalau terkunci, ajukan audit YouTube API Services.")
    if diminta.get("publishAt") and not status.get("publishAt"):
        print("PERINGATAN: jadwal tayang tidak tersimpan. Kemungkinan dikunci privat karena proyek API "
              "belum diaudit. Cek di YouTube Studio; kalau terkunci, ajukan audit YouTube API Services.")
    return status


if __name__ == "__main__":
    main()
