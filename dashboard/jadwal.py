"""Menyusun jadwal.json untuk tab Jadwal di dashboard Rapor YouTube Kantong Kiri.

    python3 -I jadwal.py <folder repo kantong-kiri-narasi> <log job "tulis" dari aksi=daftar video_id=semua> <jadwal.json> [log run tiktok.yml aksi=status]

Hanya membaca. Published hanya kalau YouTube bilang public, atau Buffer bilang sent.
"""
import glob, json, os, re, sys
from datetime import datetime, timedelta

repo, log, keluar = sys.argv[1:4]
log_tt = sys.argv[4] if len(sys.argv) > 4 else None
sini = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(sini, "rencana.json"), encoding="utf-8"))
SAMPUL = json.load(open(os.path.join(sini, "sampul.json"), encoding="utf-8"))
SAMPAI = "2026-12-31 23:59"  # video lama TikTok sesudah ini hanya tampil kalau sudah disetujui
wib = lambda z: (datetime.fromisoformat(z.replace("Z", "+00:00")).replace(tzinfo=None) + timedelta(hours=7)).strftime("%Y-%m-%d %H:%M")
baris = lambda p: [json.loads(x) for x in open(os.path.join(repo, p), encoding="utf-8") if x.strip()]

# Post TikTok yang sudah disetujui: baris di tiktok/antrean.txt, ditambah isian tangan.
diizinkan = set(R["tiktok_sudah_diizinkan"])
if os.path.exists(os.path.join(repo, "tiktok/antrean.txt")):
    diizinkan |= {l.split()[0] for l in open(os.path.join(repo, "tiktok/antrean.txt"), encoding="utf-8") if l.strip() and not l.startswith("#")}

folder = dict(R["id_awal"])
for u in baris("youtube/status-unggahan.jsonl"):
    if u["folder"].startswith("unggah/"):
        folder[u["id"]] = u["folder"].split("/", 1)[1]
slot = {(p, s["waktu"]): s for s in R["slot"] for p in s["platform"]}


def nama(k, platform="", waktu=""):
    """Nama dan genre: dari daftar, atau dari slot rencana di jam yang sama."""
    s = slot.get((platform, waktu))
    return R["nama"].get(k) or ([s["video"], s["genre"]] if s else [k, ""])


hasil, dibaca_yt, kini = [], None, None
for l in open(log, encoding="utf-8", errors="replace"):
    m = re.match(r"\ufeff?(\S+Z) (.*)", l.rstrip("\n"))
    if not m:
        continue
    t, s = m.groups()
    a = re.match(r"([\w-]{11})  (.+)$", s)
    if a:
        kini = {"id": a[1], "judul": a[2]}
    elif kini and "privacyStatus=" in s:
        kini["p"] = re.search(r"privacyStatus=(\w+)", s)[1]
        kini["at"] = re.search(r"publishAt=(.+?) WIB", s)[1]
    elif kini and "views=" in s:
        dibaca_yt = wib(t[:19] + "Z")
        k = folder.get(kini["id"])
        terbit = re.search(r"publishedAt=(.+?) WIB", s)[1]
        if kini["p"] == "public":
            st, w = "Published", terbit
        elif kini["at"] != "-":
            st, w = "Terjadwal", kini["at"]
        else:
            st = None
        if st:
            v, g = nama(k or kini["judul"].replace(" #shorts", ""), "YouTube", w)
            hasil.append({"platform": "YouTube", "video": v, "genre": g, "waktu": w, "status": st, "catatan": "", "url": "https://www.youtube.com/watch?v=" + kini["id"]})
        kini = None
if not dibaca_yt:
    sys.exit("BERHENTI: log tidak berisi daftar video")

akhir, dibaca_tt = {}, None
for b in baris("tiktok/status-tiktok.jsonl"):
    akhir[b["nama"]] = b
    dibaca_tt = b["waktu"][:16].replace("T", " ")
# Catatan di repo hanya bertambah kalau ada perubahan, jadi waktu baca diambil dari log run kalau ada.
if log_tt:
    for l in open(log_tt, encoding="utf-8", errors="replace"):
        m = re.match(r"\ufeff?(\S+?)(?:\.\d+)?Z ([\w-]+): (sent|scheduled|sending|error|tidak ada di Buffer), ", l)
        if m and m[2] in akhir:
            dibaca_tt = max(dibaca_tt, wib(m[1] + "Z"))
for k, b in akhir.items():
    st = {"sent": "Published", "scheduled": "Terjadwal", "sending": "Terjadwal"}.get(b["status"], "Siap")
    ct = R["catatan_tiktok"].get(k, "") if st != "Siap" else "Tidak ada lagi di Buffer, perlu dicek" if b["status"] == "tidak ada di Buffer" else "Gagal terkirim lewat Buffer, perlu dicek"
    v, g = nama(k, "TikTok", wib(b["dueAt"][:19] + "Z"))
    hasil.append({"platform": "TikTok", "video": v, "genre": g, "waktu": wib(b["dueAt"][:19] + "Z"), "status": st, "catatan": ct, "url": b.get("url") or ""})
for f in sorted(os.listdir(os.path.join(repo, "tiktok/post"))):
    k = f[:-3]
    m = re.search(r"^Jadwal: (\S+ \S+)", open(os.path.join(repo, "tiktok/post", f), encoding="utf-8").read(), re.M)
    if k in akhir or not m or (m[1] > SAMPAI and k not in diizinkan):
        continue
    v, g = nama(k, "TikTok", m[1])
    if ("TikTok", m[1]) in slot:
        continue  # masih video baru, statusnya mengikuti slot rencana
    ct = "Menunggu antrean TikTok" if k in diizinkan else "Menunggu izinmu"
    hasil.append({"platform": "TikTok", "video": v, "genre": g, "waktu": m[1], "status": "Siap", "catatan": ct, "url": ""})

isi = {(h["platform"], h["waktu"]) for h in hasil}
# Satu berkas video untuk semua platform, jadi "Produksi" harus sama di tiap tab.
# Begitu berkasnya jadi (status Siap di rencana, ada *final*.mp4, atau sudah terpasang di platform lain), kartunya pindah ke Siap.
terpasang = {h["video"] for h in hasil if h["status"] in ("Terjadwal", "Published")}
sudah = {(h["platform"], h["video"]) for h in hasil}


def sudah_jadi(s):
    if s["status"] == "Siap" or s["video"] in terpasang:
        return True
    return bool(s.get("nomor") and glob.glob(os.path.join(repo, R["folder_slot"], f"short-{s['nomor']}-*", "*final*.mp4")))


for s in R["slot"]:
    for p in s["platform"]:
        if (p, s["waktu"]) in isi or (p, s["video"]) in sudah:
            continue
        st, ct = s["status"], s["catatan"]
        if sudah_jadi(s):
            izin = s.get("izin") or s["video"] in terpasang
            ct = s["catatan"] if s["status"] == "Siap" and s["catatan"] else "Menunggu izinmu" if not izin else "Menunggu antrean TikTok" if p == "TikTok" else "Menunggu dijadwalkan"
            st = "Siap"
        hasil.append({"platform": p, "video": s["video"], "genre": s["genre"], "waktu": s["waktu"], "status": st, "catatan": ct, "url": ""})


def tanggal_draf():
    """Usulan tanggal per nomor Short: jadwal-usulan.json {"41": "2027-01-05 12:00"}, atau baris "Slot: Sel 5 Jan 12.00" sesudah "Short 41"."""
    bulan, ada = {"Des": "2026-12", "Jan": "2027-01", "Feb": "2027-02"}, {}
    for akar in (os.path.join(repo, a) for a in R.get("folder_draf", [])):
        for d, _, fs in os.walk(akar):
            for f in sorted(fs):
                if f == "jadwal-usulan.json":
                    for n, w in json.load(open(os.path.join(d, f), encoding="utf-8")).items():
                        if re.fullmatch(r"\d{4}-\d\d-\d\d \d\d:\d\d", str(w)):
                            ada[int(n)] = w
                elif f.endswith(".md"):
                    n = re.search(r"short-(\d+)", os.path.join(d, f)[len(akar):])
                    n = int(n[1]) if n else None
                    for l in open(os.path.join(d, f), encoding="utf-8"):
                        m = re.search(r"\bShort (\d+)\b", l) if l.startswith("#") else None
                        n = int(m[1]) if m else n
                        m = re.match(r"\W*Slot\b[^:]*:\W*(?:[A-Za-z]+,? )?(\d{1,2}) (Des|Jan|Feb)\w*(?: \d{4})?,?(?: jam)? (\d\d)[.:](\d\d)", l)
                        if m and n:
                            ada.setdefault(n, f"{bulan[m[2]]}-{int(m[1]):02d} {m[3]}:{m[4]}")
    return ada


usulan = tanggal_draf()
sudah = {(h["platform"], h["video"]) for h in hasil}
for s in R.get("draf", []):
    for p in s["platform"]:
        if (p, s["video"]) not in sudah:
            hasil.append({"platform": p, "video": s["video"], "genre": s["genre"], "waktu": usulan.get(s["nomor"], ""), "status": s["status"], "catatan": s["catatan"], "url": ""})
hasil.sort(key=lambda h: (h["waktu"] or "9", h["platform"] != "YouTube"))
for h in hasil:
    h["kunci"] = f'{h["platform"]} {h["waktu"]} {h["video"]}'
    h["gambar"] = SAMPUL.get(h["video"], {}).get("url", "")
    h["dibaca"] = dibaca_yt if h["platform"] == "YouTube" else dibaca_tt
assert len({h["kunci"] for h in hasil}) == len(hasil)
# Penjaga: video dua platform tidak boleh Produksi di satu tab saja.
dua = {s["video"] for s in R["slot"] if len(s["platform"]) == 2}
beda = {v for v in dua if len({h["status"] == "Produksi" for h in hasil if h["video"] == v}) > 1}
assert not beda, f"Produksi tidak sama di dua tab: {beda}"
json.dump({"rows": hasil, "meta": [
    {"label": "Sumber YouTube", "value": f"Daftar video dari YouTube, dibaca {dibaca_yt} WIB"},
    {"label": "Sumber TikTok", "value": f"Catatan Buffer di repo, dibaca {dibaca_tt} WIB"},
    {"label": "jadwal.py", "value": open(os.path.abspath(__file__), encoding="utf-8").read(), "type": "code", "lang": "python"}]},
    open(keluar, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
from collections import Counter
print(dibaca_yt, dibaca_tt, dict(Counter((h["platform"], h["status"]) for h in hasil)))
