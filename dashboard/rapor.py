"""Menyusun video.json dan pembacaan.json untuk tab Rapor views, dari isi repo saja.

    python3 -I dashboard/rapor.py . <folder kerja>      # jalankan sesudah jadwal.py; memakai <folder kerja>/jadwal.json

Angkanya dari dashboard/bacaan.jsonl: baris "feed" dicatat papan.yml (views dan like 15 video terbaru), baris "lengkap"
dari youtube.yml aksi=daftar (semua video, termasuk komentar). Analisa di halaman ditulis tangan dan tidak diubah skrip ini.
"""
import json, os, re, sys
from collections import Counter
from datetime import datetime, timedelta, timezone

repo, kerja = sys.argv[1:3]
D = os.path.join(repo, "dashboard")
baca = lambda p: json.load(open(p, encoding="utf-8"))
INFO = baca(os.path.join(D, "video-info.json"))["video"]
WIB = timezone(timedelta(hours=7))
waktu = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(WIB).replace(tzinfo=None)
PAPAN = {h["url"][-11:]: h for h in baca(os.path.join(kerja, "jadwal.json"))["rows"] if h["platform"] == "YouTube" and h["url"]}
GAYA = {"Bikin sendiri": "Pak Kantong 2.5D", "Rahasia di balik benda sehari-hari": "Pak Kantong 2.5D"}


def pola(j):
    return "Cara bikin" if j.startswith("Cara ") else "Ternyata segini" if "Ternyata" in j else "Pertanyaan" if j.endswith("?") else "Angka usaha" if "Rp" in j else "Lainnya"


deret, komentar, feed = {}, {}, {}
for p in baca(os.path.join(D, "pembacaan-awal.json"))["rows"]:
    deret.setdefault(p["id"], []).append((p["jam"], p["views"], p["likes"], None))
bacaan = []
for l in open(os.path.join(D, "bacaan.jsonl"), encoding="utf-8"):
    try:
        b = json.loads(l)
        bacaan.append((waktu(b["waktu"]), b["sumber"], b["video"]))
    except (ValueError, KeyError, TypeError):
        if l.strip():
            print("LEWATI baris bacaan yang rusak:", l.strip()[:60])
bacaan.sort(key=lambda b: b[0])
for w, _, video in bacaan:
    for i, x in video.items():
        feed.setdefault(i, {}).update({k: x[k] for k in ("judul", "tayang") if x.get(k)})
rows, titik = [], []
for i in {i for _, _, v in bacaan for i in v}:
    n, h = INFO.get(i, {}), PAPAN.get(i, {})
    judul = n.get("judul") or feed[i].get("judul", "").replace(" #shorts", "") or h.get("video", i)
    t = n.get("tayang") or (waktu(feed[i]["tayang"]).strftime("%Y-%m-%d %H:%M") if feed[i].get("tayang") else h.get("waktu"))
    if not t:
        print("LEWATI video tanpa jam tayang:", i)
        continue
    pub = datetime.strptime(t, "%Y-%m-%d %H:%M")
    a = list(deret.get(i, []))
    batas = max((x[0] for x in a), default=0)
    for w, _, video in bacaan:
        x, jam = video.get(i), round((w - pub).total_seconds() / 3600, 2)
        if x and jam > batas:
            a.append((jam, x["views"], x["likes"] or 0, w))
        if x and x.get("komentar") is not None:
            komentar[i] = (x["komentar"], w)
    if not a:
        continue
    jam, views, likes, w = a[-1]
    detik, genre = n.get("detik"), n.get("genre") or h.get("genre") or "Belum dikelompokkan"
    jenis = "Panjang" if (detik or 0) >= 200 else "Short"
    nama = n.get("nama") or h.get("video") or judul
    k = komentar.get(i)
    rows.append({"id": i, "nama": nama, "judul": judul, "genre": genre, "gaya": n.get("gaya") or GAYA.get(genre, "Anime 2.5D"), "pola": n.get("pola") or pola(judul),
                 "tayang": t, "detik": detik, "views": views, "likes": likes, "komentar": k[0] if k else None, "umur": round(jam, 1), "jenis": jenis,
                 "keadaan": "Panjang" if jenis == "Panjang" else "Tidak jalan" if jam >= 24 and views < 150 else "Masih bergerak" if jam < 48 else "Selesai",
                 "like_per_1000": round(1000 * likes / views, 1) if views >= 200 else None,
                 "dibaca": (pub + timedelta(hours=jam)).strftime("%Y-%m-%d %H:%M"), "komentar_dibaca": k[1].strftime("%Y-%m-%d %H:%M") if k else None})
    titik += [{"id": i, "nama": nama, "jam": x[0], "views": x[1], "likes": x[2]} for x in a]
rows.sort(key=lambda r: r["tayang"])
akhir = bacaan[-1][0]
sumber = [{"label": "Sumber", "value": f"dashboard/bacaan.jsonl di repo kantong-kiri-narasi, bacaan terakhir {akhir:%Y-%m-%d %H:%M} WIB. Genre, gaya, dan pola judul dikelompokkan Claude."},
          {"label": "rapor.py", "value": open(os.path.abspath(__file__), encoding="utf-8").read(), "type": "code", "lang": "python"}]
for f, r in (("video", rows), ("pembacaan", titik)):
    json.dump({"rows": r, "meta": sumber}, open(os.path.join(kerja, f + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
kini = datetime.now(WIB).replace(tzinfo=None)
if kini - akhir > timedelta(hours=30):
    print("ANGKA BASI: bacaan terakhir", akhir.strftime("%Y-%m-%d %H:%M"), "WIB")
hilang = [h["video"] for i, h in PAPAN.items() if h["status"] == "Published" and i not in {r["id"] for r in rows}]
if hilang:
    print("BELUM TERBACA:", ", ".join(hilang))
print(akhir.strftime("%Y-%m-%d %H:%M"), len(rows), "video", sum(r["views"] for r in rows), "views", sum(r["likes"] for r in rows), "like", dict(Counter(r["keadaan"] for r in rows)))
