"""Jadikan video milik channel Kantong Kiri privat dan batalkan jadwal tayangnya (videos.update, 50 unit kuota).

    python youtube/youtube-privat.py <id> [<id> ...]

Dipakai bila video terjadwal diganti versi lain: publishAt dihapus, jadi video tetap privat
dan tidak tayang otomatis. Video tidak dihapus.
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
            baru = {k: lama[k] for k in DIPERTAHANKAN if k in lama}
            baru["selfDeclaredMadeForKids"] = False
            baru["privacyStatus"] = "private"
            hasil = yt.panggil("PUT", f"{yt.API}/videos", akses, badan={"id": vid, "status": baru},
                               params={"part": "status"})
            st = hasil.get("status", {})
            judul = v["snippet"]["title"]
            shorts = "#shorts" in judul.lower() or "#shorts" in v["snippet"].get("description", "").lower()
            url = yt.url_video(vid, shorts)
            print(f"{vid}  {judul}\n    privacyStatus={st.get('privacyStatus')}  publishAt={st.get('publishAt')}  {url}")
            if st.get("privacyStatus") != "private" or st.get("publishAt"):
                print("    PERINGATAN: belum privat tanpa jadwal")
                gagal = True
            yt.catat("jadikan-privat", judul, vid, url, st.get("privacyStatus"), st.get("publishAt"),
                     st.get("uploadStatus") or lama.get("uploadStatus"))
        if gagal:
            sys.exit(1)
    except yt.Gagal as e:
        yt.berhenti(str(e))


if __name__ == "__main__":
    main()
