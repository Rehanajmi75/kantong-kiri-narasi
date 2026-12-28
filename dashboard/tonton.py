"""Menyusun tonton.json untuk kartu "Berapa lama orang menonton", dari isi lengkap Buffer yang sudah dibuka kuncinya.

    python3 -I dashboard/tonton.py <isi.json> <folder kerja>    # folder kerja sudah berisi jadwal.json dan video.json

Lama tonton tidak terlihat umum, jadi isi.json dan tonton.json tidak pernah ditaruh di repo ini.
"""
import json, os, re, sys
from datetime import datetime, timedelta

isi, kerja = sys.argv[1:3]
baca = lambda p: json.load(open(p, encoding="utf-8"))
kode = lambda u: (re.search(r"/(?:video|reel)/([\w-]+)", u or "") or [0, ""])[1]
wib = lambda z: (datetime.fromisoformat(z[:19]) + timedelta(hours=7)).strftime("%Y-%m-%d %H:%M")
jadwal, video = baca(os.path.join(kerja, "jadwal.json"))["rows"], {v["id"]: v for v in baca(os.path.join(kerja, "video.json"))["rows"]}
durasi = {h["video"]: video[h["url"][-11:]]["detik"] for h in jadwal if h["platform"] == "YouTube" and h["url"][-11:] in video}
kartu = {kode(h["url"]): h for h in jadwal if h["platform"] != "YouTube" and h["url"]}
rows, akhir = [], ""
for p, post in baca(isi).items():
    for x in post:
        h, m = kartu.get(kode(x["externalLink"])), {a["type"]: a["value"] for a in x["metrics"] or []}
        if not h or not m.get("views") or not m.get("averageTimeWatched") or x["metricsUpdatedAt"] < x["sentAt"]:
            continue
        d = durasi.get(h["video"])
        rows.append({"kunci": h["kunci"], "platform": h["platform"], "video": h["video"], "tayang": h["waktu"], "durasi": d, "detik": round(m["averageTimeWatched"], 1),
                     "persen": round(100 * m["averageTimeWatched"] / d) if d else None, "views": int(m["views"]), "dibaca": wib(x["metricsUpdatedAt"])})
        akhir = max(akhir, rows[-1]["dibaca"])
rows.sort(key=lambda r: r["kunci"])
json.dump({"rows": rows, "meta": [{"label": "Sumber", "value": f"Statistik Buffer, dibaca sampai {akhir} WIB. Persen = rata-rata lama tonton dibagi durasi video."},
          {"label": "tonton.py", "value": open(os.path.abspath(__file__), encoding="utf-8").read(), "type": "code", "lang": "python"}]},
          open(os.path.join(kerja, "tonton.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(len(rows), "post, dibaca sampai", akhir, "| tanpa durasi:", [r["video"] for r in rows if not r["durasi"]])
