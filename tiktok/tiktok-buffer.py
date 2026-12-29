"""Kirim video Kantong Kiri ke TikTok @kantongceritaid lewat API Buffer (hanya pustaka standar Python).

    python tiktok/tiktok-buffer.py cek-akun                         # hanya membaca: key, channel, kuota
    python tiktok/tiktok-buffer.py coba <nama> [--jadwal "YYYY-MM-DD HH:MM"]        # tanpa key, tanpa posting
    python tiktok/tiktok-buffer.py uji-unggah <nama>                # unggah file ke Buffer saja, tidak dijadwalkan
    python tiktok/tiktok-buffer.py unggah-tertutup <nama>           # sama, tapi dari berkas terenkripsi (lihat README)
    python tiktok/tiktok-buffer.py jadwal <nama> --jadwal "..." --kode XXXXXXXX     # tayang otomatis, PUBLIK
    python tiktok/tiktok-buffer.py ganti <nama> --kode XXXXXXXX     # ganti video dan sampul post yang masih terjadwal
    python tiktok/tiktok-buffer.py geser "<nama> <nama>" --jadwal "..."              # tanpa kode: cek dan cetak kode; tanpa --jadwal: jam di tiap berkas
    python tiktok/tiktok-buffer.py geser "<nama> <nama>" --jadwal "..." --kode XXXXXXXX   # pindahkan jam tayangnya
    python tiktok/tiktok-buffer.py antrean                          # isi tempat kosong dari tiktok/antrean.txt, PUBLIK
    python tiktok/tiktok-buffer.py status                           # baca hasil tayang dari Buffer, perbarui catatan

<nama> = berkas tiktok/post/<nama>.md:

    Sumber: <commit> <folder>       folder video di commit branch sementara (branch-nya boleh sudah terhapus),
                                    atau langsung alamat berkas .mp4-nya
    Sumber: drive <id berkas>       video di Google Drive yang aksesnya "siapa saja yang punya link"
    Sumber: buffer <sha256>         video yang belum boleh terlihat di repo; salinannya sudah diunggah ke Buffer
    Sumber: r2 <sha256>             video di R2 (privat): titipan, atau arsip yang ada di r2/arsip.tsv. Lihat r2/README.md
    YouTube: <folder>               opsional, untuk Sumber: r2: folder unggahan YouTube-nya, supaya TikTok tidak mendahului
    Jadwal: YYYY-MM-DD HH:MM        opsional, WIB, dipakai kalau --jadwal kosong
    Sampul: 0.1                     opsional, detik untuk gambar sampul, atau
    Sampul: gambar                  tiktok/sampul/<nama>.jpg ditempel di 0,1 detik pertama video dan dipakai sebagai sampul
    Sampul TikTok: gambar           sama, tapi hanya untuk TikTok; post Instagram dan Facebook dengan nama itu tidak berubah
    Caption:
    teks caption, boleh beberapa baris, sampai akhir berkas; atau satu baris "r2 <sha256>" kalau captionnya belum boleh
    terlihat di repo (teksnya titipan di R2, dan tidak pernah dicetak di log)

Beberapa nama boleh dipisah spasi (satu batch, satu kode). Jamnya lalu diambil dari baris Jadwal: tiap berkas.
Kode dicetak oleh "coba". Kode berubah kalau video, caption, akun, atau jamnya berubah, jadi "jadwal" hanya
bisa mengirim persis yang sudah dicek dan disetujui Raihan. Key dibaca dari BUFFER_API_KEY, tidak pernah dicetak.
"""
import argparse
import base64
import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(AKAR, "youtube"))
import yt_umum as yt  # noqa: E402
sys.path.insert(0, os.path.join(AKAR, "r2"))
import r2  # noqa: E402

REPO = "Rehanajmi75/kantong-kiri-narasi"
AKUN = "kantongceritaid"
API = "https://api.buffer.com"
UNGGAH = "https://uploads.buffer.com/uploads"
ASET = os.path.join(AKAR, "tiktok", "aset-buffer.jsonl")  # file yang sudah diunggah tapi mungkin belum dipakai
ANTREAN = os.path.join(AKAR, "tiktok", "antrean.txt")  # hanya post yang sudah disetujui Raihan
CATATAN = os.path.join(AKAR, "tiktok", "status-tiktok.jsonl")
POTONGAN = 20 * 1000 * 1000
UA = "kantong-kiri-tiktok/1.0"


# ---------- Buffer ----------

def kunci():
    k = (os.environ.get("BUFFER_API_KEY") or "").strip()
    if not k:
        raise yt.Gagal("secret BUFFER_API_KEY kosong atau belum ada di Settings > Secrets and variables > Actions")
    sembunyikan(k)
    return k


def sembunyikan(nilai):
    if nilai and os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::add-mask::{nilai}", flush=True)


def kirim(req, batas=120):
    """Kembalikan (kode HTTP, isi JSON, header). Galat HTTP dijadikan pesan yang aman."""
    try:
        with urllib.request.urlopen(req, timeout=batas) as r:
            teks = r.read().decode("utf-8")
            return r.status, (json.loads(teks) if teks.strip() else {}), r.headers
    except urllib.error.HTTPError as e:
        isi = e.read().decode("utf-8", "replace")[:400]
        if e.code == 401:
            raise yt.Gagal("Buffer menolak key (401). Buat key baru di Buffer, lalu perbarui secret BUFFER_API_KEY.")
        if e.code == 403:
            raise yt.Gagal(f"key tidak punya izin untuk ini (403). Buat key baru dengan semua izin tercentang. {isi}")
        if e.code == 429:
            raise yt.Gagal(f"batas permintaan Buffer habis, coba lagi {e.headers.get('Retry-After', '?')} detik lagi")
        raise yt.Gagal(f"Buffer menjawab HTTP {e.code}: {isi}")
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        raise yt.Gagal(f"jaringan ke Buffer gagal: {e}")


def gql(kueri, variabel=None):
    req = urllib.request.Request(API, method="POST",
                                 data=json.dumps({"query": kueri, "variables": variabel or {}}).encode("utf-8"),
                                 headers={"Authorization": f"Bearer {kunci()}", "Content-Type": "application/json",
                                          "Accept": "application/json", "User-Agent": UA})
    _, isi, _ = kirim(req)
    if isi.get("errors"):
        raise yt.Gagal("Buffer: " + "; ".join(
            f"{g.get('message')} [{(g.get('extensions') or {}).get('code', '')}]" for g in isi["errors"]))
    return isi["data"]


def cari_akun(cetak=False):
    """Kembalikan (id organisasi, channel TikTok yang benar, batas jadwal)."""
    orgs = gql("query { account { organizations { id name limits { channels scheduledPosts } } } }"
               )["account"]["organizations"]
    cocok, tiktok = [], []
    for o in orgs:
        sembunyikan(o["id"])
        for c in gql("query($o: OrganizationId!) { channels(input: {organizationId: $o}) "
                     "{ id name displayName service isDisconnected isLocked isQueuePaused externalLink } }",
                     {"o": o["id"]})["channels"]:
            if cetak:
                keadaan = [t for t, x in (("TERPUTUS", c["isDisconnected"]), ("TERKUNCI", c["isLocked"]),
                                          ("antrean dijeda", c["isQueuePaused"])) if x] or ["tersambung"]
                print(f"  {c['service']:10} {c['name']} ({c['displayName']}): {', '.join(keadaan)} "
                      f"{c['externalLink'] or ''}")
            if c["service"] == "tiktok":
                tiktok.append(c["name"])
                if AKUN in {str(c[k] or "").lstrip("@").lower() for k in ("name", "displayName")}:
                    cocok.append((o["id"], c, o["limits"]["scheduledPosts"]))
    if len(cocok) != 1:
        raise yt.Gagal(f"channel TikTok @{AKUN} " + ("ada lebih dari satu" if cocok else "tidak ditemukan") +
                       f" di Buffer. TikTok yang tersambung: {', '.join(tiktok) or 'tidak ada'}")
    c = cocok[0][1]
    if c["isDisconnected"] or c["isLocked"]:
        raise yt.Gagal(f"channel @{AKUN} terputus atau terkunci di Buffer. Sambungkan ulang di buffer.com")
    return cocok[0]


def post_di_buffer(org, channel):
    """Semua post channel ini di Buffer, apa pun statusnya."""
    hasil, setelah = [], None
    while True:
        d = gql("query($o: OrganizationId!, $c: [ChannelId!], $a: String) { posts(first: 50, after: $a, "
                "input: {organizationId: $o, filter: {channelIds: $c}}) { edges { node { id status text dueAt "
                "sentAt externalLink error { message } } } pageInfo { hasNextPage endCursor } } }",
                {"o": org, "c": [channel], "a": setelah})["posts"]
        hasil += [e["node"] for e in d["edges"] or []]
        if not d["pageInfo"]["hasNextPage"]:
            return hasil
        setelah = d["pageInfo"]["endCursor"]


def unggah(org, berkas):
    """Unggah file ke Buffer dan tunggu sampai siap. Belum menjadwalkan apa pun."""
    besar = os.path.getsize(berkas)
    b64 = lambda t: base64.b64encode(t.encode()).decode()
    kepala = {"Authorization": f"Bearer {kunci()}", "Tus-Resumable": "1.0.0", "User-Agent": UA}
    awal = {**kepala, "Upload-Length": str(besar),
            "Upload-Metadata": f"filename {b64(os.path.basename(berkas))},organizationId {b64(org)}"}
    print(f"Mengunggah {besar / 1e6:.1f} MB ke Buffer...", flush=True)
    with open(berkas, "rb") as f:
        # Protokol tus: buka sesi, lalu kirim per potongan. Berlaku untuk video di atas 100 MB juga.
        _, _, h = kirim(urllib.request.Request(UNGGAH, data=b"", method="POST", headers=awal))
        tempat = urllib.parse.urljoin(UNGGAH, h["Location"] or "")
        if urllib.parse.urlsplit(tempat).hostname != "uploads.buffer.com":
            raise yt.Gagal("alamat sesi unggah bukan milik Buffer")
        posisi, aset = 0, {}
        while posisi < besar:
            f.seek(posisi)
            _, aset, h = kirim(urllib.request.Request(tempat, data=f.read(POTONGAN), method="PATCH", headers={
                **kepala, "Upload-Offset": str(posisi), "Content-Type": "application/offset+octet-stream"}), 600)
            baru = int(h["Upload-Offset"] or 0)
            if baru <= posisi:
                raise yt.Gagal("unggahan ke Buffer tidak maju")
            posisi = baru
            print(f"  {posisi / besar:.0%}", flush=True)
    if not aset.get("id"):
        raise yt.Gagal("Buffer tidak memberi id aset sesudah unggah")
    jeda = 5
    while aset.get("status") == "processing":
        if jeda > 600:
            raise yt.Gagal("Buffer belum selesai memproses video")
        time.sleep(min(jeda, 60))
        jeda *= 2
        d = gql("query($o: OrganizationId!, $i: [AssetId!]!) { assets(input: {organizationId: $o, ids: $i}) "
                "{ edges { node { id status } } } }", {"o": org, "i": [aset["id"]]})
        aset = {**aset, **d["assets"]["edges"][0]["node"]}
    if aset.get("status") != "ready":
        raise yt.Gagal(f"Buffer gagal memproses video (status {aset.get('status')})")
    v = aset.get("video") or {}
    print(f"Diterima Buffer: {v.get('width')}x{v.get('height')}, {(v.get('durationMs') or 0) / 1000:.1f} detik, "
          f"{v.get('frameRate')} fps, {v.get('videoCodec')}/{v.get('audioCodec')}")
    return aset["id"]


# ---------- isi post ----------

def jam_utc(teks):
    """'YYYY-MM-DD HH:MM' WIB -> UTC. Buffer hanya butuh beberapa menit, tidak 15 menit seperti YouTube."""
    try:
        t = datetime.strptime(teks.strip(), "%Y-%m-%d %H:%M").replace(tzinfo=yt.zona()).astimezone(timezone.utc)
    except ValueError:
        raise yt.Gagal(f'format jadwal harus "YYYY-MM-DD HH:MM", bukan "{teks}"')
    if t < datetime.now(timezone.utc) + timedelta(minutes=1):
        raise yt.Gagal(f"jadwal {teks} sudah lewat atau kurang dari 1 menit lagi")
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def baca_post(nama):
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,60}", nama or ""):
        raise yt.Gagal("nama hanya boleh huruf kecil, angka, dan tanda minus")
    berkas = os.path.join(AKAR, "tiktok", "post", nama + ".md")
    if not os.path.exists(berkas):
        raise yt.Gagal(f"tiktok/post/{nama}.md tidak ada")
    with open(berkas, encoding="utf-8") as f:
        kepala, ada, caption = f.read().partition("\nCaption:")
    caption = caption.strip()
    rahasia = re.fullmatch(r"r2\s+([0-9a-f]{64})", caption)
    if rahasia:
        with tempfile.TemporaryDirectory() as t:
            with open(r2.ambil(rahasia.group(1), os.path.join(t, "caption.txt")), encoding="utf-8") as f:
                caption = f.read().strip()
    sumber = re.search(r"^Sumber:\s*([0-9a-f]{40})\s+([\w./-]+?)/?\s*$", kepala, re.M)
    jadwal = re.search(r"^Jadwal:\s*(.+?)\s*$", kepala, re.M)
    sampul = re.search(r"^Sampul:\s*([\d.]+)\s*$", kepala, re.M)
    drive = re.search(r"^Sumber:\s*drive\s+([\w-]{20,})\s*$", kepala, re.M)
    buffer = re.search(r"^Sumber:\s*buffer\s+([0-9a-f]{64})\s*$", kepala, re.M)
    titipan = re.search(r"^Sumber:\s*r2\s+([0-9a-f]{64})\s*$", kepala, re.M)
    folder_yt = re.search(r"^YouTube:\s*([\w./-]+?)/?\s*$", kepala, re.M)
    gambar = os.path.join(AKAR, "tiktok", "sampul", nama + ".jpg") if re.search(
        r"^Sampul(?: TikTok)?:\s*gambar\s*$", kepala, re.M) else None
    if gambar and not os.path.exists(gambar):
        raise yt.Gagal(f"tiktok/sampul/{nama}.jpg tidak ada")
    if buffer and gambar:
        raise yt.Gagal("untuk Sumber: buffer, sampulnya harus sudah ditempel di videonya (pakai Sampul: 0.05)")
    if not drive and not buffer and not titipan and (not sumber or ".." in sumber.group(2)):
        raise yt.Gagal('baris "Sumber: <commit 40 huruf> <folder>" atau "Sumber: drive <id>", "Sumber: buffer <sha256>", '
                       '"Sumber: r2 <sha256>" tidak ada atau salah')
    if folder_yt and not titipan:
        raise yt.Gagal('baris "YouTube:" hanya untuk "Sumber: r2"')
    if not ada or not caption:
        raise yt.Gagal("caption kosong")
    if len(caption) > 2200:
        raise yt.Gagal(f"caption {len(caption)} karakter, maksimal 2200")
    larang = {"shorts"}
    with open(os.path.join(AKAR, "youtube", "tag-terlarang.txt"), encoding="utf-8") as f:
        larang |= {b.strip().lower() for b in f if b.strip() and not b.startswith("#")}
    kena = sorted({h for h in re.findall(r"#(\w+)", caption) if h.lower() in larang})
    if kena:
        raise yt.Gagal("tagar terlarang: " + ", ".join(kena))
    luar = drive or buffer or titipan
    return {"nama": nama, "rahasia": bool(rahasia), "commit": "drive" if drive else "buffer" if buffer else "r2" if titipan else sumber.group(1),
            "folder": luar.group(1) if luar else sumber.group(2), "caption": caption,
            "youtube": folder_yt.group(1) if folder_yt else None,
            "jadwal": jadwal.group(1) if jadwal else None,
            "sampul": 0.05 if gambar else float(sampul.group(1)) if sampul else None, "gambar": gambar,
            "sampul_tiktok": bool(re.search(r"^Sampul TikTok:", kepala, re.M))}


def github(path, terima):
    kepala = {"Accept": terima, "User-Agent": UA}
    if os.environ.get("GITHUB_TOKEN"):
        kepala["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    req = urllib.request.Request(f"https://api.github.com/repos/{REPO}/{path}", headers=kepala)
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.read()
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        raise yt.Gagal(f"gagal mengambil video dari GitHub ({e}). Commit lama mungkin sudah dibersihkan GitHub.")


def ambil_drive(post, berkas):
    """Unduh dari Drive tanpa login. Berkas yang tidak dibagikan lewat link dijawab dengan halaman web, bukan video."""
    url = f"https://drive.usercontent.google.com/download?id={post['folder']}&export=download&confirm=t"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA}), timeout=300) as r:
            isi = r.read()
    except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
        raise yt.Gagal(f"gagal mengambil video dari Drive ({e}). Pastikan aksesnya siapa saja yang punya link")
    if isi[4:8] != b"ftyp":
        raise yt.Gagal("Drive tidak memberi berkas MP4. Pastikan aksesnya siapa saja yang punya link")
    with open(berkas, "wb") as f:
        f.write(isi)
    return berkas, hashlib.sha256(isi).hexdigest()


def ambil_video(post, tujuan):
    if post["commit"] == "drive":
        return ambil_drive(post, os.path.join(tujuan, post["nama"] + ".mp4"))
    if post["commit"] == "r2":
        return r2.ambil(post["folder"], os.path.join(tujuan, post["nama"] + ".mp4")), post["folder"]
    pohon = json.loads(github(f"git/trees/{post['commit']}?recursive=1", "application/vnd.github+json"))["tree"]
    pola = re.escape(post["folder"]) + (r"" if post["folder"].endswith(".mp4") else r"/[^/]+\.mp4") + r"(\.part-\d+)?"
    bagian = sorted((x["path"], x["sha"]) for x in pohon if x["type"] == "blob"
                    and re.fullmatch(pola, x["path"]))
    utuh = {re.sub(r"\.part-\d+$", "", p) for p, _ in bagian}
    if len(utuh) != 1:
        raise yt.Gagal(f"folder {post['folder']} harus berisi tepat satu video (ada {len(utuh)})")
    berkas = os.path.join(tujuan, post["nama"] + ".mp4")
    sidik = hashlib.sha256()
    with open(berkas, "wb") as f:
        for _, sha in bagian:
            isi = github(f"git/blobs/{sha}", "application/vnd.github.raw")
            sidik.update(isi)
            f.write(isi)
    return berkas, sidik.hexdigest()


def tayang_youtube(post):
    """Jam tayang YouTube untuk video ini (UTC ISO), atau None kalau tidak tercatat."""
    folder, jam = post["youtube"] or post["folder"], None
    with open(yt.BERKAS_JSONL, encoding="utf-8") as f:
        for b in map(json.loads, filter(str.strip, f)):
            if b.get("folder") == folder and b.get("publishAt"):
                jam = b["publishAt"]
    if post["youtube"] and not jam:
        raise yt.Gagal(f"{folder} belum ada di catatan unggahan YouTube")
    return jam


def cek_video(post):
    lebar, tinggi, detik = yt.info_mp4(post["berkas"])
    if tinggi <= lebar:
        raise yt.Gagal(f"video {lebar}x{tinggi} tidak tegak")
    if not detik or not 3 <= detik <= 600:
        raise yt.Gagal(f"durasi {detik} detik, TikTok lewat Buffer hanya 3 detik sampai 10 menit")
    if post["sampul"] is not None and post["sampul"] >= detik:
        raise yt.Gagal("Sampul lebih besar dari durasi video")
    return f"{lebar}x{tinggi}, {detik:.1f} detik, {os.path.getsize(post['berkas']) / 1e6:.1f} MB"


def siapkan(nama, jadwal, tujuan):
    post = baca_post(nama)
    jadwal = jadwal or post["jadwal"]
    post["dueAt"] = jam_utc(jadwal) if jadwal else None
    yt_jam = tayang_youtube(post)
    if yt_jam and post["dueAt"] and post["dueAt"] < yt_jam:
        raise yt.Gagal(f"video ini baru tayang di YouTube {yt.ke_lokal(yt_jam)} WIB, TikTok tidak boleh lebih dulu")
    if post["commit"] == "buffer":
        post["berkas"], post["sha256"] = None, post["folder"]  # sudah dicek waktu unggah-tertutup
        info = "salinan yang sudah ada di Buffer"
    else:
        post["berkas"], post["sha256"] = ambil_video(post, tujuan)
        info = cek_video(post)
    if post["gambar"]:
        with open(post["gambar"], "rb") as f:
            post["sha256"] += "+" + hashlib.sha256(f.read()).hexdigest()
    bahan = [AKUN, post["caption"], post["sha256"], post["sampul"], post["dueAt"]]
    post["kode"] = hashlib.sha256(json.dumps(bahan).encode()).hexdigest()[:8] if post["dueAt"] else None
    print(f"Post       : {nama}  (video {post['folder']} @ {post['commit'][:10]})")
    print(f"Video      : {info}")
    print(f"Sampul     : " + ("gambar tiktok/sampul/" + nama + ".jpg" if post["gambar"] else
                              f"detik {post['sampul']}" if post["sampul"] is not None else "frame pertama"))
    print(f"YouTube    : tayang {yt.ke_lokal(yt_jam) + ' WIB' if yt_jam else 'tidak ada di catatan unggahan'}")
    print(f"Akun       : TikTok @{AKUN}, PUBLIK, label AI menyala")
    print(f"Tayang     : {jadwal or '-'} WIB ({post['dueAt'] or 'belum diisi'})")
    print("Caption    : tersimpan di R2, tidak dicetak" if post["rahasia"] else
          "Caption    :\n" + "\n".join("  " + b for b in post["caption"].splitlines()))
    print(f"Kode       : {post['kode'] or '- (isi jadwal untuk mendapat kode)'}")
    return post


def tempel_sampul(post):
    """Tempel gambar sampul di 0,1 detik pertama. Suara dan panjang video tidak berubah."""
    keluar = post["berkas"][:-4] + "-sampul.mp4"
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", post["berkas"], "-i", post["gambar"], "-filter_complex",
                        "[1:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[s];"
                        "[0:v][s]overlay=0:0:enable='lt(t,0.099)'[v]", "-map", "[v]", "-map", "0:a?", "-c:v", "libx264",
                        "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "copy",
                        "-movflags", "+faststart", keluar], capture_output=True, text=True)
    if r.returncode:
        raise yt.Gagal("ffmpeg gagal menempel sampul: " + r.stderr[-300:])
    if abs(yt.info_mp4(keluar)[2] - yt.info_mp4(post["berkas"])[2]) > 0.2:
        raise yt.Gagal("durasi berubah sesudah sampul ditempel")
    return keluar


def aset_siap(org, post):
    """Id aset Buffer untuk video ini. Yang sudah diunggah kurang dari 6 hari lalu dan belum terpakai, dipakai lagi."""
    if os.path.exists(ASET):
        batas = datetime.now(timezone.utc) - timedelta(days=6)
        with open(ASET, encoding="utf-8") as f:
            lama = [b for b in map(json.loads, filter(str.strip, f))
                    if b["isi"] == post["sha256"] and datetime.fromisoformat(b["waktu"]) > batas]
        if lama:
            d = gql("query($o: OrganizationId!, $i: [AssetId!]!) { assets(input: {organizationId: $o, ids: $i}) "
                    "{ edges { node { id status } } } }", {"o": org, "i": [lama[-1]["aset"]]})["assets"]["edges"]
            if d and d[0]["node"]["status"] == "ready":
                print(f"{post['nama']}: memakai file yang sudah ada di Buffer")
                return lama[-1]["aset"]
    if post["commit"] == "buffer":
        raise yt.Gagal(f"salinan {post['nama']} tidak ada lagi di Buffer, jalankan unggah-tertutup lagi")
    aset = unggah(org, tempel_sampul(post) if post["gambar"] else post["berkas"])
    catat_aset(post, aset)
    return aset


def catat_aset(post, aset):
    with open(ASET, "a", encoding="utf-8") as f:
        f.write(json.dumps({"waktu": datetime.now(yt.zona()).isoformat(timespec="seconds"), "nama": post["nama"],
                            "isi": post["sha256"], "aset": aset}) + "\n")


def unggah_tertutup(nama):
    """Unggah video dari <nama>.enc di branch tertutup-<nama> ke Buffer. Belum menjadwalkan apa pun.

    Kuncinya hanya ada di isian `kunci` waktu workflow dijalankan. Isian itu dibaca dari berkas event, supaya
    tidak ikut tercetak di log. Isi video harus sama dengan sha256 di baris Sumber: berkas post.
    """
    post = baca_post(nama)
    if post["commit"] != "buffer":
        raise yt.Gagal('berkas post harus memakai "Sumber: buffer <sha256>"')
    with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as f:
        kunci_berkas = ((json.load(f).get("inputs") or {}).get("kunci") or "").strip()
    if len(kunci_berkas) < 32:
        raise yt.Gagal("isian kunci kosong atau terlalu pendek")
    sembunyikan(kunci_berkas)
    pohon = json.loads(github(f"git/trees/tertutup-{nama}", "application/vnd.github+json"))["tree"]
    sha = [x["sha"] for x in pohon if x["path"] == nama + ".enc"]
    if not sha:
        raise yt.Gagal(f"{nama}.enc tidak ada di branch tertutup-{nama}")
    with tempfile.TemporaryDirectory() as t:
        enc, post["berkas"] = os.path.join(t, "isi.enc"), os.path.join(t, nama + ".mp4")
        with open(enc, "wb") as f:
            f.write(github(f"git/blobs/{sha[0]}", "application/vnd.github.raw"))
        r = subprocess.run(["openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-pass", "stdin", "-in", enc,
                            "-out", post["berkas"]], input=kunci_berkas.encode(), capture_output=True)
        if r.returncode:
            raise yt.Gagal("berkas tidak bisa dibuka, kuncinya salah")
        with open(post["berkas"], "rb") as f:
            post["sha256"] = hashlib.sha256(f.read()).hexdigest()
        if post["sha256"] != post["folder"]:
            raise yt.Gagal("isi video berbeda dari sha256 di berkas post")
        print(f"Video      : {cek_video(post)}, sha256 cocok")
        catat_aset(post, unggah(cari_akun()[0], post["berkas"]))


# ---------- catatan ----------

def baca_catatan():
    if not os.path.exists(CATATAN):
        return []
    with open(CATATAN, encoding="utf-8") as f:
        return [json.loads(b) for b in f if b.strip()]


def catat(**isi):
    with open(CATATAN, "a", encoding="utf-8") as f:
        f.write(json.dumps({"waktu": datetime.now(yt.zona()).isoformat(timespec="seconds"), **isi,
                            "run": os.environ.get("GITHUB_RUN_ID", "")}, ensure_ascii=False) + "\n")


def keadaan_terakhir():
    """{id post Buffer: baris catatan terakhir}"""
    return {b["id"]: b for b in baca_catatan()}


# ---------- aksi ----------

def cek_akun():
    print("Channel di Buffer:")
    org, c, batas = cari_akun(cetak=True)
    antre = [p for p in post_di_buffer(org, c["id"]) if p["status"] not in ("sent", "error", "draft")]
    print(f"OK: @{AKUN} tersambung. Post terjadwal {len(antre)} dari maksimal {batas}.")
    nama = {i: b["nama"] for i, b in keadaan_terakhir().items()}
    for p in sorted(antre, key=lambda p: p["dueAt"] or ""):
        print(f"  {yt.ke_lokal(p['dueAt'])} WIB  {p['status']}  {nama.get(p['id'], 'tidak tercatat di repo')}")


def siapkan_semua(nama, jadwal, tujuan):
    """Cek semua post dulu, supaya batch tidak berhenti di tengah karena isinya salah."""
    daftar = nama.split()
    if not daftar or len(set(daftar)) != len(daftar):
        raise yt.Gagal("nama kosong atau ada yang dobel")
    if jadwal and len(daftar) > 1:
        raise yt.Gagal("isian jadwal hanya untuk satu nama; untuk batch tulis baris Jadwal: di tiap berkas")
    semua = []
    for n in daftar:
        semua.append(siapkan(n, jadwal, tujuan))
        print()
    if len({p["dueAt"] for p in semua}) != len(semua) and len(semua) > 1:
        raise yt.Gagal("ada post tanpa jadwal atau dengan jam yang sama")
    if len(semua) == 1:
        return semua, semua[0]["kode"]
    kode = hashlib.sha256(" ".join(p["kode"] for p in semua).encode()).hexdigest()[:8]
    print(f"Kode batch : {kode}  ({len(semua)} post)")
    return semua, kode


def jadwalkan(nama, jadwal, kode):
    if not kode:
        raise yt.Gagal("aksi jadwal butuh kode dari aksi coba")
    ada = [b for b in keadaan_terakhir().values() if b["nama"] in nama.split() and b["status"] != "error"]
    if ada:
        raise yt.Gagal("sudah pernah dikirim: " + ", ".join(f"{b['nama']} ({b['status']})" for b in ada))
    with tempfile.TemporaryDirectory() as t:
        semua, benar = siapkan_semua(nama, jadwal, t)
        if not benar or kode.strip().lower() != benar:
            raise yt.Gagal("kode tidak cocok: video, caption, atau jam berbeda dari yang disetujui. "
                           "Jalankan coba lagi dan minta persetujuan ulang")
        org, c, batas = cari_akun()
        di_buffer = post_di_buffer(org, c["id"])
        teks = {p["text"].strip() for p in di_buffer if p["status"] not in ("error", "draft")}
        dobel = [p["nama"] for p in semua if p["caption"] in teks]
        if dobel:
            raise yt.Gagal("caption yang sama sudah ada di Buffer: " + ", ".join(dobel))
        antre = sum(p["status"] not in ("sent", "error", "draft") for p in di_buffer)
        if antre + len(semua) > batas:
            raise yt.Gagal(f"antrean Buffer tidak cukup: terisi {antre} dari {batas}, mau menambah {len(semua)}")
        for post in semua:
            print(f"== {post['nama']}")
            buat_post(org, c["id"], post)


def antrean():
    """Catat post yang baru tayang, lalu isi tempat kosong di Buffer dari antrean.txt, jam tayang terdekat dulu.

    Tiap baris: <nama> <kode dari coba>. Kode mengikat baris itu ke video, sampul, caption, dan jam yang disetujui,
    jadi post yang berubah sesudah disetujui ditolak. Post yang sudah pernah dikirim dilewati, juga yang gagal tayang.
    """
    with open(ANTREAN, encoding="utf-8") as f:
        baris = [b.split("#")[0].split() for b in f]
    baris = [b for b in baris if b]
    if any(len(b) != 2 for b in baris) or len({b[0] for b in baris}) != len(baris):
        raise yt.Gagal("antrean.txt: tiap baris harus berisi satu nama dan satu kode, tanpa nama dobel")
    pernah = {b["nama"] for b in keadaan_terakhir().values()}
    org, c, batas = cari_akun()
    di_buffer = post_di_buffer(org, c["id"])
    perbarui_catatan({p["id"]: p for p in di_buffer}, lambda b, beda: beda)  # yang baru tayang langsung tercatat
    tunggu = sorted((baca_post(n)["jadwal"] or "", n, k) for n, k in baris if n not in pernah)
    if not tunggu:
        print("Antrean kosong, semua post sudah dikirim ke Buffer.")
        return
    kosong = batas - sum(p["status"] not in ("sent", "error", "draft") for p in di_buffer)
    print(f"Menunggu {len(tunggu)} post, tempat kosong di Buffer {kosong}.")
    gagal = []
    for jam, n, k in tunggu:
        if kosong <= 0:
            print(f"  menunggu tempat: {n} ({jam or 'tanpa jadwal'})")
            continue
        try:
            jadwalkan(n, "", k)
            kosong -= 1
        except yt.Gagal as e:
            print(f"GAGAL {n}: {e}")
            gagal.append(n)
    if gagal:
        raise yt.Gagal("tidak terkirim: " + ", ".join(gagal))


def aset_video(org, post):
    aset = {"id": aset_siap(org, post)}
    if post["sampul"] is not None:
        aset["metadata"] = {"thumbnailOffset": int(post["sampul"] * 1000)}
    return aset


def ganti(nama, kode):
    """Ganti video dan sampul post yang masih terjadwal. Caption, jam, dan akunnya tidak berubah, post tidak dihapus."""
    catatan = {b["nama"]: b for b in keadaan_terakhir().values()}
    with tempfile.TemporaryDirectory() as t:
        semua, benar = siapkan_semua(nama, "", t)
        if not benar or kode.strip().lower() != benar:
            raise yt.Gagal("kode tidak cocok. Jalankan coba lagi dan minta persetujuan ulang")
        org, c, _ = cari_akun()
        kini = {p["id"]: p for p in post_di_buffer(org, c["id"])}
        for post in semua:
            p = kini.get(catatan.get(post["nama"], {}).get("id"))
            if not p or p["status"] != "scheduled":
                raise yt.Gagal(f"{post['nama']} tidak sedang terjadwal di Buffer ({p and p['status']})")
            if p["text"].strip() != post["caption"] or p["dueAt"][:16] != post["dueAt"][:16]:
                raise yt.Gagal(f"caption atau jam {post['nama']} di Buffer berbeda dari berkas post")
        for post in semua:
            print(f"== {post['nama']}")
            i = catatan[post["nama"]]["id"]
            aset = aset_video(org, post)
            if datetime.fromisoformat(post["dueAt"].replace("Z", "+00:00")) < datetime.now(timezone.utc) + timedelta(minutes=4):
                raise yt.Gagal(f"{post['nama']} tayang kurang dari 4 menit lagi, tidak diganti")
            r = gql("mutation($i: EditPostInput!) { editPost(input: $i) { __typename ... on PostActionSuccess { post "
                    "{ id status dueAt schedulingType text } } ... on MutationError { message } } }",
                    {"i": {"id": i, "assets": [{"video": aset}],
                           "metadata": {"tiktok": {"isAiGenerated": True}}}})["editPost"]
            if not r.get("post"):
                raise yt.Gagal(f"Buffer menolak perubahan ({r['__typename']}): {r.get('message')}")
            p = r["post"]
            catat(aksi="ganti", nama=post["nama"], folder=post["folder"], id=p["id"], status=p["status"],
                  dueAt=p["dueAt"], url=None, galat=None, kode=post["kode"])
            print(f"Diganti di Buffer: {yt.ke_lokal(p['dueAt'])} WIB, {p['status']}, {p['schedulingType']}, "
                  f"caption {'sama' if p['text'].strip() == post['caption'] else 'BERUBAH'}")


def geser(nama, jadwal, kode):
    """Pindahkan jam tayang post yang masih terjadwal. Video, sampul, dan caption tetap.

    Jam barunya isian jadwal (satu jam untuk semua nama), atau baris Jadwal: di tiap berkas kalau isian itu kosong.
    """
    daftar = nama.split()
    if not daftar or len(set(daftar)) != len(daftar):
        raise yt.Gagal("geser butuh nama (tanpa dobel)")
    catatan = {b["nama"]: b for b in keadaan_terakhir().values()}
    semua = []
    for n in daftar:
        post, b = baca_post(n), catatan.get(n)
        if not b:
            raise yt.Gagal(f"{n} belum pernah dijadwalkan")
        if not jadwal and not post["jadwal"]:
            raise yt.Gagal(f"{n} tidak punya baris Jadwal:")
        baru = post["dueAt"] = jam_utc(jadwal or post["jadwal"])
        yt_jam = tayang_youtube(post)
        if yt_jam and baru < yt_jam:
            raise yt.Gagal(f"{n} baru tayang di YouTube {yt.ke_lokal(yt_jam)} WIB, TikTok tidak boleh lebih dulu")
        semua.append((post, b))
    bahan = [AKUN, [[p["nama"], b["id"], p["caption"], p["dueAt"]] for p, b in semua]]
    benar = hashlib.sha256(json.dumps(bahan).encode()).hexdigest()[:8]
    org, c, _ = cari_akun()
    kini = {p["id"]: p for p in post_di_buffer(org, c["id"])}
    for post, b in semua:
        p = kini.get(b["id"])
        if not p or p["status"] != "scheduled" or p["text"].strip() != post["caption"]:
            raise yt.Gagal(f"{post['nama']} tidak terjadwal di Buffer atau captionnya berbeda ({p and p['status']})")
        print(f"{post['nama']}: {yt.ke_lokal(p['dueAt'])} -> {yt.ke_lokal(post['dueAt'])} WIB")
    print(f"Kode       : {benar}")
    if not kode:
        d = gql('{ __type(name: "EditPostInput") { inputFields { name description type { kind name ofType { name } } } } }')
        for f in (d["__type"] or {}).get("inputFields") or []:
            print("  ", f["name"], (f["type"]["name"] or (f["type"]["ofType"] or {}).get("name")), "-", (f["description"] or "")[:160])
        print("\nBelum ada yang dipindah. Jalankan lagi dengan kode ini sesudah disetujui.")
        return
    if kode.strip().lower() != benar:
        raise yt.Gagal("kode tidak cocok")
    for post, b in semua:
        r = gql("mutation($i: EditPostInput!) { editPost(input: $i) { __typename ... on PostActionSuccess { post "
                "{ id status dueAt schedulingType text } } ... on MutationError { message } } }",
                {"i": {"id": b["id"], "mode": "customScheduled", "dueAt": post["dueAt"],
                       "metadata": {"tiktok": {"isAiGenerated": True}}}})["editPost"]
        if not r.get("post"):
            raise yt.Gagal(f"Buffer menolak {post['nama']} ({r['__typename']}): {r.get('message')}")
        p = r["post"]
        catat(aksi="geser", nama=post["nama"], folder=post["folder"], id=p["id"], status=p["status"],
              dueAt=p["dueAt"], url=None, galat=None, kode=benar)
        print(f"Dipindah di Buffer: {post['nama']} {yt.ke_lokal(p['dueAt'])} WIB, {p['status']}, {p['schedulingType']}, "
              f"caption {'sama' if p['text'].strip() == post['caption'] else 'BERUBAH'}")


def buat_post(org, channel, post):
    aset = aset_video(org, post)
    r = gql("mutation($i: CreatePostInput!) { createPost(input: $i) { __typename ... on PostActionSuccess { post "
            "{ id status dueAt schedulingType } } ... on MutationError { message } } }",
            {"i": {"channelId": channel, "text": post["caption"], "schedulingType": "automatic",
                   "mode": "customScheduled", "dueAt": post["dueAt"], "assets": [{"video": aset}],
                   "metadata": {"tiktok": {"isAiGenerated": True}}}})["createPost"]
    if not r.get("post"):
        raise yt.Gagal(f"Buffer menolak post ({r['__typename']}): {r.get('message')}")
    p = r["post"]
    catat(aksi="jadwal", nama=post["nama"], folder=post["folder"], id=p["id"], status=p["status"], dueAt=p["dueAt"],
          url=None, galat=None, kode=post["kode"])
    print(f"Terjadwal di Buffer: {yt.ke_lokal(p['dueAt'])} WIB, {p['status']}, {p['schedulingType']}")
    if p["schedulingType"] != "automatic":
        print("PERINGATAN: Buffer tidak menyimpannya sebagai tayang otomatis")


def pilihan(tipe, dalam=2):
    """Susun isian GraphQL untuk satu tipe: semua kolom sederhana, dan kolom objek sampai `dalam` tingkat."""
    d = gql("query($n: String!) { __type(name: $n) { fields { name args { type { kind } } type { kind name ofType "
            "{ kind name ofType { kind name ofType { kind name } } } } } } }", {"n": tipe})["__type"]
    keluar = ["__typename"]
    for f in (d or {}).get("fields") or []:
        if any(a["type"]["kind"] == "NON_NULL" for a in f["args"]):
            continue
        t = f["type"]
        while t.get("ofType"):
            t = t["ofType"]
        if t["kind"] in ("SCALAR", "ENUM"):
            keluar.append(f["name"])
        elif t["kind"] == "OBJECT" and dalam > 1:
            keluar.append(f"{f['name']} {{ {pilihan(t['name'], dalam - 1)} }}")
    return " ".join(keluar)


def beda_sampul(alamat, gambar):
    """Selisih rata-rata (0-255) antara gambar kecil di Buffer dan berkas sampul di repo. Di bawah 10 berarti sama."""
    def abu(sumber):
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", sumber, "-frames:v", "1", "-vf", "scale=54:96,format=gray",
                            "-f", "rawvideo", "-"], capture_output=True)
        return r.stdout if len(r.stdout) == 54 * 96 else None
    with tempfile.TemporaryDirectory() as t:
        kecil = os.path.join(t, "kecil")
        with urllib.request.urlopen(urllib.request.Request(alamat, headers={"User-Agent": UA}), timeout=60) as r, \
                open(kecil, "wb") as f:
            f.write(r.read())
        a, b = abu(kecil), abu(gambar)
    return round(sum(abs(x - y) for x, y in zip(a, b)) / len(a), 1) if a and b else None


def rincian(org, channel):
    """Baca ulang isi post yang masih terjadwal: caption, label AI, video, dan sampulnya. Hanya membaca."""
    tanya = ("query($o: OrganizationId!, $c: [ChannelId!]) { posts(first: 50, input: {organizationId: $o, filter: "
             "{channelIds: $c}}) { edges { node { id status text dueAt schedulingType shareMode createdAt updatedAt "
             "metadata { %s } assets { %s } } } } }")
    v = {"o": org, "c": [channel]}
    n = [e["node"] for e in gql(tanya % ("__typename", "__typename id"), v)["posts"]["edges"]]
    jenis = lambda daftar: " ".join(f"... on {t} {{ {pilihan(t)} }}" for t in sorted(daftar)) or "__typename"
    q = tanya % (jenis({p["metadata"]["__typename"] for p in n if p["metadata"]}),
                 jenis({a["__typename"] for p in n for a in p["assets"]}))
    n = [e["node"] for e in gql(q, v)["posts"]["edges"]]
    nama = {i: b["nama"] for i, b in keadaan_terakhir().items()}
    n = sorted((p for p in n if p["status"] == "scheduled"), key=lambda p: p["dueAt"])
    print(f"\nRincian {len(n)} post terjadwal:")
    for p in n:
        b = nama.get(p["id"])
        cocok = "tidak tercatat di repo"
        if b:
            post = baca_post(b)
            cocok = "sama" if p["text"].strip() == post["caption"] else "BERBEDA"
        print(f"== {b or '?'} {p['id']} {yt.ke_lokal(p['dueAt'])} WIB, {p['schedulingType']}, {p['shareMode']}, "
              f"diubah {p['updatedAt']}, caption {cocok}")
        m, v = p["metadata"] or {}, [(a.get("video") or {}, a) for a in p["assets"]]
        print(f"   label AI {m.get('isAiGenerated')}, iklan {m.get('isBrandedContent')}; " + "; ".join(
            f"video {a['id']} {a.get('status')} {x.get('width')}x{x.get('height')} {(x.get('durationMs') or 0) / 1000} detik "
            f"{x.get('fileSize')} byte, sampul di {x.get('thumbnailOffset')} ms" for x, a in v))
        g = os.path.join(AKAR, "tiktok", "sampul", f"{b}.jpg")
        if b and os.path.exists(g) and v and v[0][1].get("thumbnail"):
            try:
                print(f"   selisih gambar sampul di Buffer dengan {b}.jpg: {beda_sampul(v[0][1]['thumbnail'], g)}")
            except Exception as e:
                print(f"   gambar sampul di Buffer tidak terbaca: {type(e).__name__}")


def perbarui_catatan(kini, cetak=lambda b, baru: True):
    """Cocokkan catatan dengan Buffer. kini = {id: post di Buffer}. Hanya perubahan yang ditulis."""
    for i, b in keadaan_terakhir().items():
        p = kini.get(i)
        baru = {"status": p["status"], "url": p["externalLink"], "dueAt": p["dueAt"],
                "galat": (p["error"] or {}).get("message")} if p else {"status": "tidak ada di Buffer"}
        beda = any(b.get(k) != v for k, v in baru.items())
        if beda:
            catat(**{**{k: v for k, v in b.items() if k not in ("waktu", "run")}, **baru, "aksi": "status"})
        if cetak(b, beda):
            print(f"{b['nama']}: {baru['status']}, {yt.ke_lokal(baru.get('dueAt') or b.get('dueAt'))} WIB, "
                  f"{baru.get('url') or '-'} {baru.get('galat') or ''}")


def status():
    if not keadaan_terakhir():
        print("Belum ada post TikTok yang tercatat.")
        return
    org, c, _ = cari_akun()
    perbarui_catatan({p["id"]: p for p in post_di_buffer(org, c["id"])})
    try:
        rincian(org, c["id"])
    except Exception as e:
        print(f"Rincian tidak terbaca: {str(e)[:300]}")


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("aksi", choices=["cek-akun", "coba", "uji-unggah", "unggah-tertutup", "jadwal", "ganti", "geser", "antrean", "status"])
    a.add_argument("nama", nargs="?", default="")
    a.add_argument("--jadwal", default="", metavar='"YYYY-MM-DD HH:MM"')
    a.add_argument("--kode", default="")
    a = a.parse_args()
    try:
        if a.aksi == "cek-akun":
            cek_akun()
        elif a.aksi == "status":
            status()
        elif a.aksi == "unggah-tertutup":
            unggah_tertutup(a.nama)
        elif a.aksi == "antrean":
            antrean()
        elif a.aksi == "jadwal":
            jadwalkan(a.nama, a.jadwal, a.kode)
        elif a.aksi == "geser":
            geser(a.nama, a.jadwal, a.kode)
        elif a.aksi == "ganti":
            ganti(a.nama, a.kode)
        else:
            with tempfile.TemporaryDirectory() as t:
                semua, _ = siapkan_semua(a.nama, a.jadwal, t)
                if a.aksi == "uji-unggah":
                    org = cari_akun()[0]
                    for post in semua:
                        aset_siap(org, post)
            print("\nTidak ada yang dijadwalkan atau diposting.")
    except yt.Gagal as e:
        yt.berhenti(str(e))


if __name__ == "__main__":
    main()
