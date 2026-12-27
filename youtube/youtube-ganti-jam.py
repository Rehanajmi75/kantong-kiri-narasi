"""Ganti jam tayang video yang masih privat dan terjadwal (videos.update, 50 unit kuota per video).

    python youtube/youtube-ganti-jam.py "17:00" <id> [<id> ...]              # tanggal tetap, hanya jamnya
    python youtube/youtube-ganti-jam.py "2027-01-05 17:00" <id>              # tanggal dan jam, satu video
    python youtube/youtube-ganti-jam.py --coba "17:00" <id> [<id> ...]       # hanya menampilkan, tidak mengubah

Hanya publishAt yang berubah. Tidak mengunggah ulang, tidak menghapus, dan tidak pernah menjadikan video publik.
Semua id diperiksa dulu; kalau ada satu yang tidak memenuhi syarat, tidak ada yang diubah.
Sesudah tiap perubahan, videonya dibaca ulang dari YouTube dan jam barunya dicatat di status-unggahan.
"""
import json
import os
import re
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_umum as yt  # noqa: E402

# Isian status yang boleh ditulis. videos.update mengganti seluruh bagian status, jadi semuanya dikirim lagi apa adanya.
DITULIS = ("selfDeclaredMadeForKids", "embeddable", "publicStatsViewable", "license")
# YouTube tidak menyebut label AI waktu videonya dibaca (dicek 27 Des 2026), jadi label itu dikirim lagi seperti waktu
# diunggah. Tanpa ini labelnya bisa hilang. Karena itu hanya video yang diunggah alat ini yang boleh diganti jamnya.
LABEL_AI = {"containsSyntheticMedia": True}


def folder_unggahan(vid):
    """Folder unggahan video ini di catatan, supaya TikTok dan Instagram membaca jam barunya."""
    folder = ""
    if os.path.exists(yt.BERKAS_JSONL):
        with open(yt.BERKAS_JSONL, encoding="utf-8") as f:
            for b in map(json.loads, filter(str.strip, f)):
                if b["id"] == vid and b.get("folder"):
                    folder = b["folder"]
    return folder


def rencanakan(akses, jam, ids):
    items = {v["id"]: v for v in yt.daftar_video(akses, ids)}
    hasil = []
    for vid in ids:
        st = items.get(vid, {}).get("status", {})
        if "privacyStatus" not in st or "selfDeclaredMadeForKids" not in st:
            raise yt.Gagal(f"{vid}: tidak ditemukan atau bukan video channel ini")
        if st["privacyStatus"] != "private" or not st.get("publishAt"):
            raise yt.Gagal(f"{vid}: bukan video privat yang terjadwal ({st['privacyStatus']})")
        if not folder_unggahan(vid):
            raise yt.Gagal(f"{vid}: tidak diunggah lewat alat ini, label AI-nya tidak diketahui. Tidak diubah")
        hilang = [k for k in DITULIS if k not in st]
        if hilang:
            raise yt.Gagal(f"{vid}: YouTube tidak menyebut {', '.join(hilang)}, jadi bisa ikut terhapus. Tidak diubah")
        lama = yt.ke_lokal(st["publishAt"])
        baru = yt.jadwal_ke_utc(jam if len(jam) > 5 else f"{lama[:10]} {jam}")
        hasil.append((vid, items[vid], lama, baru))
    return hasil


def ganti(akses, vid, v, lama, baru):
    judul, st = v["snippet"]["title"], v["status"]
    if lama == yt.ke_lokal(baru):
        print(f"{vid}  {judul}\n    sudah {lama} WIB")
        return True
    badan = {k: st[k] for k in DITULIS} | LABEL_AI | {"privacyStatus": "private", "publishAt": baru}
    jawab = yt.panggil("PUT", f"{yt.API}/videos", akses, badan={"id": vid, "status": badan}, params={"part": "status"}).get("status", {})
    print("    label AI di jawaban YouTube:", jawab.get("containsSyntheticMedia", "tidak disebut"))
    for _ in range(4):
        kini = (yt.daftar_video(akses, [vid]) or [{}])[0].get("status", {})
        if yt.ke_lokal(kini.get("publishAt")) == yt.ke_lokal(baru):
            break
        time.sleep(5)
    beda = [k for k in DITULIS + ("privacyStatus",) if kini.get(k) != st.get(k)]
    cocok = yt.ke_lokal(kini.get("publishAt")) == yt.ke_lokal(baru)
    print(f"{vid}  {judul}\n    {lama} -> {yt.ke_lokal(kini.get('publishAt'))} WIB, {kini.get('privacyStatus')}, dibaca ulang")
    if beda:
        print("    PERINGATAN: isian lain ikut berubah: " + ", ".join(beda))
    if not cocok:
        print("    PERINGATAN: jam yang terbaca bukan yang diminta")
    url = yt.url_video(vid, "#shorts" in (judul + v["snippet"].get("description", "")).lower())
    yt.catat("ganti-jam", judul, vid, url, kini.get("privacyStatus"), kini.get("publishAt"), kini.get("uploadStatus"),
             folder=folder_unggahan(vid))
    return cocok and not beda


def main():
    arg = sys.argv[1:]
    coba = "--coba" in arg
    arg = [x for x in arg if x != "--coba"]
    jam, ids = (arg[0].strip() if arg else ""), arg[1:]
    try:
        if not re.fullmatch(r"(\d{4}-\d\d-\d\d )?\d\d:\d\d", jam) or not ids:
            raise yt.Gagal('isi jam "HH:MM" atau "YYYY-MM-DD HH:MM" WIB, lalu id video')
        if len(jam) > 5 and len(ids) > 1:
            raise yt.Gagal("tanggal hanya boleh diisi untuk satu video")
        akses = yt.access_token()
        daftar = rencanakan(akses, jam, ids)
        for vid, v, lama, baru in daftar:
            print(f"Rencana {vid}: {lama} -> {yt.ke_lokal(baru)} WIB  {v['snippet']['title']}")
        if coba:
            print("Mode --coba: tidak ada yang diubah.")
            return
        for x in daftar:
            if not ganti(akses, *x):
                raise yt.Gagal(f"{x[0]} tidak tersimpan dengan benar, sisanya tidak diubah")
    except yt.Gagal as e:
        yt.berhenti(str(e))


if __name__ == "__main__":
    main()
