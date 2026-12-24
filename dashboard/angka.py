"""Mencatat views dan like video publik dari feed resmi YouTube (RSS), tanpa kunci. Dipakai papan.yml.

    python3 -I dashboard/angka.py .            # menambah satu baris ke dashboard/bacaan.jsonl
    python3 -I dashboard/angka.py . --coba     # hanya menampilkan isi feed

Feed hanya memuat 15 video terbaru dan tidak memuat komentar. Video yang lebih lama memakai bacaan lengkap terakhir.
"""
import json, os, re, sys, urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta, timezone

F = os.path.join(sys.argv[1], "dashboard/bacaan.jsonl")
UNGGAHAN = "9-hY57NOQcREweXsoeJDCQ"  # id kanal Kantong Kiri tanpa awalan UC
JEDA = timedelta(hours=2, minutes=30)  # tidak perlu mencatat lebih rapat dari ini
kini = datetime.now(timezone(timedelta(hours=7)))
N = {"a": "http://www.w3.org/2005/Atom", "y": "http://www.youtube.com/xml/schemas/2015", "m": "http://search.yahoo.com/mrss/"}


def feed(alamat):
    with urllib.request.urlopen("https://www.youtube.com/feeds/videos.xml?" + alamat, timeout=20) as r:
        akar = ET.fromstring(r.read())
    hasil = {}
    for e in akar.findall("a:entry", N):
        i = e.findtext("y:videoId", "", N)
        v = e.find(".//m:statistics", N)
        l = e.find(".//m:starRating", N)
        if re.fullmatch(r"[\w-]{11}", i) and v is not None:
            hasil[i] = {"views": int(v.get("views")), "likes": int(l.get("count")) if l is not None else None,
                        "judul": e.findtext("a:title", "", N), "tayang": e.findtext("a:published", "", N)}
    return hasil


if "--coba" in sys.argv:
    for a in ("channel_id=UC" + UNGGAHAN, "playlist_id=UU" + UNGGAHAN, "playlist_id=UUSH" + UNGGAHAN):
        try:
            h = feed(a)
            print(a[:15], len(h), [(i, x["views"], x["likes"], x["tayang"]) for i, x in h.items()])
        except Exception as e:
            print(a[:15], "GAGAL", repr(e)[:200])
    sys.exit()

lama = [json.loads(l) for l in open(F, encoding="utf-8") if l.strip()] if os.path.exists(F) else []
otomatis = [b["waktu"] for b in lama if b["sumber"] == "feed"]
if otomatis and kini - datetime.fromisoformat(max(otomatis)) < JEDA:
    print("Bacaan terakhir masih baru, tidak dicatat lagi")
    sys.exit()
h = feed("channel_id=UC" + UNGGAHAN)
if not h:
    sys.exit("Feed kosong, tidak dicatat")
kenal = {i for b in lama for i, x in b["video"].items() if x.get("judul")}
for i in kenal & h.keys():  # judul dan jam tayang cukup dicatat sekali
    h[i] = {k: h[i][k] for k in ("views", "likes")}
with open(F, "a", encoding="utf-8") as f:
    f.write(json.dumps({"waktu": kini.isoformat(timespec="seconds"), "sumber": "feed", "video": h}, ensure_ascii=False) + "\n")
print("Dicatat", len(h), "video")
