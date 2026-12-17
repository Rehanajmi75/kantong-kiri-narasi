"""Periksa status video di channel Kantong Kiri (videos.list, 1 unit kuota per 50 video).

    python youtube/youtube-daftar.py <id> [<id> ...]
    python youtube/youtube-daftar.py               # 10 video terakhir di status-unggahan.md
    python youtube/youtube-daftar.py --terakhir 20
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_umum as yt  # noqa: E402


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("id", nargs="*")
    p.add_argument("--terakhir", type=int, default=10)
    a = p.parse_args()
    try:
        if a.id == ["semua"]:
            akses = yt.access_token()
            ids, tok = [], None
            while True:
                q = {"part": "contentDetails", "playlistId": "UU9-hY57NOQcREweXsoeJDCQ", "maxResults": 50}
                if tok:
                    q["pageToken"] = tok
                r = yt.panggil("GET", f"{yt.API}/playlistItems", akses, params=q)
                ids += [i["contentDetails"]["videoId"] for i in r.get("items", [])]
                tok = r.get("nextPageToken")
                if not tok:
                    break
        ids = ids if a.id == ["semua"] else (a.id or yt.id_terakhir(a.terakhir))
        if not ids:
            yt.berhenti("tidak ada id video. Beri id, atau unggah dulu supaya tercatat.")
        akses = yt.access_token()
        items = {v["id"]: v for v in yt.daftar_video(akses, ids)}
        for vid in ids:
            v = items.get(vid)
            if not v:
                print(f"{vid}: tidak ditemukan (dihapus, atau bukan milik channel ini)")
                continue
            st = v.get("status", {})
            pr = v.get("processingDetails", {})
            alasan = st.get("rejectionReason") or st.get("failureReason") or pr.get("processingFailureReason")
            print(f"{vid}  {v['snippet']['title']}")
            print(f"    privacyStatus={st.get('privacyStatus')}  publishAt="
                  f"{yt.ke_lokal(st.get('publishAt'))} WIB  uploadStatus={st.get('uploadStatus')}"
                  f"  processed={pr.get('processingStatus', '-')}  durasi={v.get('contentDetails', {}).get('duration')}"
                  + (f"  alasan={alasan}" if alasan else ""))
            sx = v.get("statistics", {})
            print(f"    views={sx.get('viewCount', '-')}  likes={sx.get('likeCount', '-')}"
                  f"  komentar={sx.get('commentCount', '-')}  publishedAt={yt.ke_lokal(v['snippet'].get('publishedAt'))} WIB")
    except yt.Gagal as e:
        yt.berhenti(str(e))


if __name__ == "__main__":
    main()
