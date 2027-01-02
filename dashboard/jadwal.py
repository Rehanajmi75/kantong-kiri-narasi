"""Menyusun jadwal.json untuk tab Jadwal di dashboard Rapor YouTube Kantong Kiri.

    python3 -I dashboard/jadwal.py . - <jadwal.json> [--publik id,id]      # dari isi repo saja, tanpa akses GitHub
    python3 -I dashboard/jadwal.py . --catat-publik                        # dipakai papan.yml: mencatat video yang sudah publik
    python3 -I dashboard/jadwal.py <repo> <log job "tulis" aksi=daftar video_id=semua> <jadwal.json> [log tiktok.yml aksi=status]

Hanya membaca. Published hanya kalau YouTube bilang public, atau Buffer bilang sent.
Cara pertama memakai catatan unggahan. Video yang jamnya sudah lewat dicek ke YouTube tanpa kunci; kalau tidak bisa,
muncul baris "CEK YOUTUBE": buka alamatnya, lalu ulangi dengan --publik kalau videonya memang publik.
"""
import glob, json, os, re, sys, urllib.error, urllib.request
from datetime import datetime, timedelta, timezone

arg = sys.argv[1:]
publik_manual = set()
if "--publik" in arg:
    i = arg.index("--publik")
    publik_manual = set(arg[i + 1].split(","))
    del arg[i:i + 2]
repo, log = arg[:2]
keluar = arg[2] if len(arg) > 2 else None
log_tt = arg[3] if len(arg) > 3 else None
sini = os.path.dirname(os.path.abspath(__file__))
R = json.load(open(os.path.join(sini, "rencana.json"), encoding="utf-8"))
SAMPUL = json.load(open(os.path.join(sini, "sampul.json"), encoding="utf-8"))
SAMPAI = "2026-12-31 23:59"  # video lama TikTok sesudah ini hanya tampil kalau sudah disetujui
wib = lambda z: (datetime.fromisoformat(z.replace("Z", "+00:00")).replace(tzinfo=None) + timedelta(hours=7)).strftime("%Y-%m-%d %H:%M")
sekarang = (datetime.now(timezone.utc) + timedelta(hours=7)).strftime("%Y-%m-%d %H:%M")
baris = lambda p: [json.loads(x) for x in open(os.path.join(repo, p), encoding="utf-8") if x.strip()]

# Post TikTok yang sudah disetujui: baris di tiktok/antrean.txt, ditambah isian tangan.
diizinkan = set(R["tiktok_sudah_diizinkan"])
if os.path.exists(os.path.join(repo, "tiktok/antrean.txt")):
    diizinkan |= {l.split()[0] for l in open(os.path.join(repo, "tiktok/antrean.txt"), encoding="utf-8") if l.strip() and not l.startswith("#")}

folder = dict(R["id_awal"])
jam_lama = []  # (id, jam) sebelum jadwalnya diganti: Reels dari jadwal lama masih tayang di jam itu
unggahan = {x["id"]: x["tayang"] for x in json.load(open(os.path.join(repo, "youtube/tayang-awal.json"), encoding="utf-8"))}
for u in baris("youtube/status-unggahan.jsonl"):
    if u["folder"].startswith("unggah/"):
        folder[u["id"]] = u["folder"].split("/", 1)[1]
    if u.get("publishAt"):
        if unggahan.get(u["id"], wib(u["publishAt"])) != wib(u["publishAt"]):
            jam_lama.append((u["id"], unggahan[u["id"]]))
        unggahan[u["id"]] = wib(u["publishAt"])
    elif u.get("privacyStatus") == "private":
        unggahan.pop(u["id"], None)  # dijadikan privat, bukan bagian papan

F_PUBLIK = os.path.join(sini, "publik.json")
publik = set(json.load(open(F_PUBLIK, encoding="utf-8"))) | publik_manual


def sudah_publik(i):
    """True/False dari YouTube tanpa kunci, None kalau YouTube tidak bisa dihubungi dari sini."""
    try:
        with urllib.request.urlopen(f"https://www.youtube.com/oembed?format=json&url=https://www.youtube.com/watch?v={i}", timeout=15) as r:
            return bool(json.load(r).get("title"))
    except urllib.error.HTTPError as e:
        return False if e.code in (400, 401, 404) else None
    except Exception:
        return None


def periksa_publik():
    for i, w in sorted(unggahan.items(), key=lambda x: x[1]):
        if w <= sekarang and i not in publik:
            h = sudah_publik(i)
            if h:
                publik.add(i)
            else:
                print("CEK YOUTUBE", w, f"https://www.youtube.com/watch?v={i}", "belum publik" if h is False else "tidak bisa dicek dari sini")


if log == "--catat-publik":
    lama = set(publik)
    periksa_publik()
    if publik != lama:
        json.dump(sorted(publik), open(F_PUBLIK, "w", encoding="utf-8"), indent=0)
    print("publik:", len(publik), "baru:", len(publik - lama))
    sys.exit()

slot = {(p, s["waktu"]): s for s in R["slot"] for p in s["platform"]}


GENRE = {"Merek jadul dan nostalgia": "Merek jadul", "Bikin sendiri di rumah": "Bikin sendiri"}


def dari_paket(no):
    """Nama dan genre video baru dari paket-unggah/short-NN-topik, supaya sama di semua tab."""
    for d in sorted(glob.glob(os.path.join(repo, "paket-unggah", f"short-{no}-*"))):
        h = os.path.join(d, "hook.md")
        m = re.search(r"^Genre: (.+?)(?: \(|$)", open(h, encoding="utf-8").read(), re.M) if os.path.exists(h) else None
        return [os.path.basename(d).split("-", 2)[2].replace("-", " ").capitalize(), GENRE.get(m[1], m[1]) if m else ""]


def nama(k, platform="", waktu=""):
    """Nama dan genre: dari daftar, dari nomor Short, atau dari slot rencana di jam yang sama."""
    s = slot.get((platform, waktu))
    n = re.match(r"s(\d+)-", k)
    mirip = next((v for x, v in R["nama"].items() if n and x.startswith(f"s{n[1]}-")), None)
    return R["nama"].get(k) or mirip or (n and dari_paket(n[1])) or ([s["video"], s["genre"]] if s else [k, ""])


hasil, dibaca_yt, kini = [], None, None
if log == "-":
    dibaca_yt = sekarang
    periksa_publik()
    for i, w in unggahan.items():
        v, g = nama(folder.get(i, i), "YouTube", w)
        hasil.append({"platform": "YouTube", "video": v, "genre": g, "waktu": w, "status": "Published" if i in publik else "Terjadwal", "catatan": "", "url": "https://www.youtube.com/watch?v=" + i})
for l in ([] if log == "-" else open(log, encoding="utf-8", errors="replace")):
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


# Video yang belum dijadwalkan: rencana.txt, "tanggal jam | short-NN-topik | keadaan". Keadaannya menentukan kolom.
sudah = {(h["platform"], h["video"]) for h in hasil}
for l in open(os.path.join(repo, "rencana.txt"), encoding="utf-8"):
    m = re.match(r"(\d{4}-\d\d-\d\d \d\d:\d\d) \| (short-(\d+)-(\S+)) \| (.+)", l.strip())
    if not m:
        continue
    w, berkas, no, topik, keadaan = m.groups()
    v, g = nama(f"s{no}-{topik}")
    if v == f"s{no}-{topik}":
        v = topik.replace("-", " ").capitalize()
    st = "Siap" if keadaan.startswith("video jadi") else "Produksi" if "video sedang" in keadaan else "Draft"  # gambar disetujui saja masih Draft (Raihan, 24 Des)
    for p in ("YouTube", "TikTok"):
        if (p, v) not in sudah:
            ct = keadaan[0].upper() + keadaan[1:]
            if st == "Siap":
                ct = "Menunggu izinmu" if "diizinkan" not in keadaan or "belum diizinkan" in keadaan else "Menunggu antrean TikTok" if p == "TikTok" else "Menunggu dijadwalkan"
            hasil.append({"platform": p, "video": v, "genre": g, "waktu": w, "status": st, "catatan": ct, "url": ""})

usulan = tanggal_draf()
sudah = {(h["platform"], h["video"]) for h in hasil}
for s in R.get("draf", []):
    for p in s["platform"]:
        if (p, s["video"]) not in sudah:
            hasil.append({"platform": p, "video": s["video"], "genre": s["genre"], "waktu": usulan.get(s["nomor"], ""), "status": s["status"], "catatan": s["catatan"], "url": ""})
# Instagram. Catatannya instagram/status-instagram.jsonl, bentuknya sama dengan catatan TikTok; 25 Reels pertama ada di
# instagram-awal.jsonl. Video lain mengikuti kartu YouTube: Draft dan Produksi sama, sisanya Siap sampai catatan bilang terjadwal.
akhir_ig, dibaca_ig, kode_url = {}, "", {}
menit = lambda w: datetime.strptime(w, "%Y-%m-%d %H:%M")


def kode_reels(b):
    """Reels yang dipasang di luar alat kita tidak punya nama: dikenali dari link, atau dari jam tayang YouTube yang sama."""
    if b.get("nama"):
        return b["nama"], ""
    if b.get("url") in kode_url:
        return kode_url[b["url"]], ""
    dekat = [(abs((menit(w) - menit(b["jam"])).total_seconds()), folder[i]) for i, w in [*unggahan.items(), *jam_lama] if i in folder]
    if dekat and min(dekat)[0] <= 1200:
        return min(dekat)[1], "Dicocokkan dari jam tayangnya"
    return "Reels tanpa nama " + b["jam"], "Dipasang di luar alat kita, perlu dicek"


for p in (os.path.join(sini, "instagram-awal.jsonl"), os.path.join(repo, "instagram/status-instagram.jsonl")):
    for l in open(p, encoding="utf-8") if os.path.exists(p) else []:
        try:
            b = json.loads(l)
            b["jam"] = wib(re.sub(r"\.\d+", "", b["dueAt"]))
            b["nama"], b["ket"] = kode_reels(b)
            if b.get("url"):
                kode_url[b["url"]] = b["nama"]
            akhir_ig[b["nama"]] = b
            dibaca_ig = max(dibaca_ig, b["waktu"][:16].replace("T", " "))
        except (ValueError, KeyError, TypeError):
            if l.strip():
                print("LEWATI baris Instagram yang tidak terbaca:", l.strip()[:80])
for k, b in akhir_ig.items():
    st = {"sent": "Published", "scheduled": "Terjadwal", "sending": "Terjadwal"}.get(b.get("status"), "Siap")
    v, g = nama(k)
    hasil.append({"platform": "Instagram", "video": v, "genre": g, "waktu": b["jam"], "status": st, "catatan": "Perlu dicek di Buffer" if st == "Siap" else b["ket"], "url": b.get("url") or ""})
sudah = {h["video"] for h in hasil if h["platform"] == "Instagram"}
for h in [h for h in hasil if h["platform"] == "YouTube"]:
    if h["video"] in sudah or (h["status"] == "Published" and h["waktu"] <= "2026-12-24 18:00"):
        continue
    sama = h["status"] in ("Draft", "Produksi")
    hasil.append({**h, "platform": "Instagram", "status": h["status"] if sama else "Siap", "catatan": h["catatan"] if sama else "Belum masuk jadwal Instagram", "url": ""})
# Halaman Facebook. Catatannya facebook/status-facebook.jsonl, izinnya facebook/antrean.txt, jamnya dari facebook/post atau instagram/post.
# Halamannya mulai 29 Des 2026 jam 21.00. Video yang tayang di YouTube sebelum itu hanya muncul kalau memang dipilih untuk Facebook.
akhir_fb, dibaca_fb = {}, ""
for b in baris("facebook/status-facebook.jsonl"):
    akhir_fb[b["nama"]] = b
    dibaca_fb = b["waktu"][:16].replace("T", " ")
F_FB = os.path.join(repo, "facebook/antrean.txt")
antre_fb = {l.split()[0] for l in open(F_FB, encoding="utf-8") if l.strip() and not l.startswith("#")} if os.path.exists(F_FB) else set()


def jam_fb(k):
    for d in ("facebook", "instagram"):
        p = os.path.join(repo, d, "post", k + ".md")
        m = re.search(r"^Jadwal: (\d{4}-\d\d-\d\d \d\d:\d\d)", open(p, encoding="utf-8").read(), re.M) if os.path.exists(p) else None
        if m:
            return m[1]
    return ""


for k in {**akhir_fb, **dict.fromkeys(sorted(antre_fb - set(akhir_fb)))}:
    b = akhir_fb.get(k)
    w = wib(re.sub(r"\.\d+", "", b["dueAt"])) if b else jam_fb(k)
    st = {"sent": "Published", "scheduled": "Terjadwal", "sending": "Terjadwal"}.get(b["status"], "Siap") if b else "Siap"
    ct = "" if b and st != "Siap" else "Perlu dicek di Buffer" if b else "Menunggu antrean Facebook"
    if st == "Terjadwal" and w <= sekarang <= (datetime.strptime(w, "%Y-%m-%d %H:%M") + timedelta(hours=24)).strftime("%Y-%m-%d %H:%M"):
        ct = "Jamnya sudah lewat, catatan Facebook menyusul"  # dicatat facebook.yml siang atau sore berikutnya, jadi yang 21.00 baru besoknya
    v, g = nama(k)
    hasil.append({"platform": "Facebook", "video": v, "genre": g, "waktu": w, "status": st, "catatan": ct, "url": (b or {}).get("url") or ""})
sudah = {h["video"] for h in hasil if h["platform"] == "Facebook"}
for h in [h for h in hasil if h["platform"] == "YouTube"]:
    if h["video"] in sudah or (h["waktu"] and h["waktu"] < "2026-12-29 21:00"):
        continue
    sama = h["status"] in ("Draft", "Produksi")
    hasil.append({**h, "platform": "Facebook", "status": h["status"] if sama else "Siap", "catatan": h["catatan"] if sama else "Menunggu izinmu", "url": ""})
# Satu video untuk semua platform: kalau di satu tab sudah jadi, di tab lain tidak boleh masih Draft atau Produksi.
jadi = {h["video"] for h in hasil if h["status"] in ("Siap", "Terjadwal", "Published")}
TUNGGU = {"YouTube": "Menunggu dijadwalkan", "TikTok": "Menunggu antrean TikTok", "Instagram": "Belum masuk jadwal Instagram", "Facebook": "Menunggu izinmu"}
for h in hasil:
    if h["status"] in ("Draft", "Produksi") and h["video"] in jadi:
        h.update(status="Siap", catatan=TUNGGU[h["platform"]])
# Jam dan izin Reels yang belum terpasang: instagram/post/<nama>.md dan instagram/antrean.txt, sama seperti TikTok.
F_IG = os.path.join(repo, "instagram/antrean.txt")
antre_ig = {l.split()[0] for l in open(F_IG, encoding="utf-8") if l.strip() and not l.startswith("#")} if os.path.exists(F_IG) else set()
rencana_ig = {}
for f in glob.glob(os.path.join(repo, "instagram/post/*.md")):
    k = os.path.basename(f)[:-3]
    m = re.search(r"^Jadwal: (\d{4}-\d\d-\d\d \d\d:\d\d)", open(f, encoding="utf-8").read(), re.M)
    rencana_ig[nama(k)[0]] = (m[1] if m else "", k in antre_ig)
for h in hasil:
    if h["platform"] == "Instagram" and h["catatan"] == TUNGGU["Instagram"] and h["video"] in rencana_ig:
        w, izin = rencana_ig[h["video"]]
        h.update(waktu=w or h["waktu"], catatan="Menunggu antrean Instagram" if izin else "Menunggu izinmu")
URUT = {"YouTube": 0, "TikTok": 1, "Instagram": 2, "Facebook": 3}
hasil.sort(key=lambda h: (h["waktu"] or "9", URUT[h["platform"]]))
# Pemakaian R2, ditulis workflow R2 di r2/pemakaian.json. Ditaruh di tiap baris supaya ikut pembaruan papan yang sama.
try:
    r2 = json.load(open(os.path.join(repo, "r2/pemakaian.json"), encoding="utf-8"))
    r2 = {"r2_byte": int(r2["total_byte"]), "r2_waktu": datetime.fromisoformat(r2["waktu"]).astimezone(timezone(timedelta(hours=7))).strftime("%Y-%m-%d %H:%M")}
except (OSError, ValueError, KeyError, TypeError) as e:
    print("LEWATI pemakaian R2, tidak terbaca:", e)
    r2 = {"r2_byte": 0, "r2_waktu": ""}
for h in hasil:
    h.update(r2)
    h["kunci"] = f'{h["platform"]} {h["waktu"]} {h["video"]}'
    h["gambar"] = SAMPUL.get(h["video"], {}).get("url", "")
    h["dibaca"] = {"YouTube": dibaca_yt, "TikTok": dibaca_tt, "Instagram": dibaca_ig, "Facebook": dibaca_fb}[h["platform"]]
# Views, like, dan komentar TikTok, Instagram, dan Facebook, dicatat angka-buffer.yml. Yang belum terbaca dibiarkan kosong.
# Untuk Facebook, "views" adalah berapa kali videonya muncul di layar (impressions).
angka = {}
F_ANGKA = os.path.join(sini, "bacaan-buffer.jsonl")
for l in open(F_ANGKA, encoding="utf-8") if os.path.exists(F_ANGKA) else []:
    try:
        for k, x in json.loads(l)["post"].items():
            angka[k] = {"views": x["views"], "likes": x["likes"], "komentar": x["komentar"], "angka_dibaca": wib(x["dibaca"])}
    except (ValueError, KeyError, TypeError, AttributeError):
        if l.strip():
            print("LEWATI baris angka TikTok, Instagram, atau Facebook yang rusak:", l.strip()[:60])
for h in hasil:
    k = re.search(r"/(?:video|reel)/([\w-]+)", h["url"])
    h.update(angka.get(k[1] if k else "", {"views": None, "likes": None, "komentar": None, "angka_dibaca": ""}))
assert len({h["kunci"] for h in hasil}) == len(hasil)
json.dump({"rows": hasil, "meta": [
    {"label": "Sumber YouTube", "value": ("Catatan unggahan di repo dan cek publik ke YouTube" if log == "-" else "Daftar video dari YouTube") + f", dibaca {dibaca_yt} WIB"},
    {"label": "Sumber TikTok", "value": f"Catatan Buffer di repo, dibaca {dibaca_tt} WIB"},
    {"label": "Sumber Instagram", "value": f"Catatan Buffer di repo, dibaca {dibaca_ig} WIB"},
    {"label": "Sumber Facebook", "value": f"Catatan Buffer di repo, dibaca {dibaca_fb} WIB"},
    {"label": "Sumber angka TikTok, Instagram, dan Facebook", "value": "Statistik Buffer, dicatat di dashboard/bacaan-buffer.jsonl. Facebook: berapa kali muncul di layar, bukan views"},
    {"label": "Sumber penyimpanan R2", "value": f"r2/pemakaian.json di repo, dibaca {r2['r2_waktu'] or '-'} WIB"},
    {"label": "jadwal.py", "value": open(os.path.abspath(__file__), encoding="utf-8").read(), "type": "code", "lang": "python"}]},
    open(keluar, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
from collections import Counter
print(dibaca_yt, dibaca_tt, dict(Counter((h["platform"], h["status"]) for h in hasil)))
