"""Ubah video milik channel Kantong Kiri menjadi publik sekarang (videos.update, 50 unit kuota).

    python youtube/youtube-publik.py <id> [<id> ...]

Jadwal tayang (publishAt) yang masih ada dihapus, karena videonya langsung publik.
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_umum as yt  # noqa: E402

DIPERTAHANKAN = ("selfDeclaredMadeForKids", "containsSyntheticMedia", "embeddable",
                 "publicStatsViewable", "license")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("id", nargs="+")
    a = p.parse_args()
    try:
        akses = yt.access_token()
        items = {v["id"]: v for v in yt.daftar_video(akses, a.id)}
        gagal = False
        for vid in a.id:
            v = items.get(vid)
            if not v or "status" not in v or "privacyStatus" not in v.get("status", {}):
                print(f"{vid}: tidak ditemukan atau bukan video channel ini, dilewati")
                gagal = True
                continue
            lama = v["status"]
            if lama.get("privacyStatus") == "public":
                print(f"{vid}: sudah publik")
                continue
            baru = {k: lama[k] for k in DIPERTAHANKAN if k in lama}
            baru["selfDeclaredMadeForKids"] = False
            baru["privacyStatus"] = "public"
            hasil = yt.panggil("PUT", f"{yt.API}/videos", akses, badan={"id": vid, "status": baru},
                               params={"part": "status"})
            st = hasil.get("status", {})
            judul = v["snippet"]["title"]
            shorts = "#shorts" in judul.lower() or "#shorts" in v["snippet"].get("description", "").lower()
            url = yt.url_video(vid, shorts)
            print(f"{vid}  {judul}\n    privacyStatus={st.get('privacyStatus')}  {url}")
            if st.get("privacyStatus") != "public":
                print("    PERINGATAN: masih privat. Kemungkinan terkunci karena proyek API belum diaudit.")
                gagal = True
            yt.catat("jadikan-publik", judul, vid, url, st.get("privacyStatus"), st.get("publishAt"),
                     st.get("uploadStatus") or lama.get("uploadStatus"))
        if gagal:
            sys.exit(1)
    except yt.Gagal as e:
        yt.berhenti(str(e))


if __name__ == "__main__":
    main()
