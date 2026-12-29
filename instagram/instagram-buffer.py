"""Kirim Reels ke Instagram @kantongkiriid lewat API Buffer (hanya pustaka standar Python).

    python instagram/instagram-buffer.py cek-akun                   # hanya membaca: channel dan kuota
    python instagram/instagram-buffer.py coba "<nama> <nama>"       # tanpa key, tanpa posting; mencetak kode
    python instagram/instagram-buffer.py uji-unggah <nama>          # unggah file ke Buffer saja, tidak dijadwalkan
    python instagram/instagram-buffer.py jadwal "<nama>" --kode XXXXXXXX     # tayang otomatis, PUBLIK
    python instagram/instagram-buffer.py geser "<nama> <nama>" [--kode X]    # pindah ke jam di berkas post; tanpa kode: cek saja
    python instagram/instagram-buffer.py antrean                    # isi tempat kosong dari instagram/antrean.txt, PUBLIK
    python instagram/instagram-buffer.py status                     # baca hasil tayang dari Buffer, perbarui catatan

<nama> = berkas instagram/post/<nama>.md. Video dan sampulnya diambil dari tiktok/post/<nama>.md yang bernama sama:

    Jadwal: YYYY-MM-DD HH:MM        opsional, WIB, dipakai kalau --jadwal kosong
    Caption:
    teks caption, boleh beberapa baris, sampai akhir berkas

Pengambilan video, unggahan, kode persetujuan, dan antrean memakai fungsi di tiktok/tiktok-buffer.py. Yang berbeda untuk
Instagram ditimpa di bawah, di bagian "yang khusus Instagram". Kalau nama fungsi di sana berubah, ubah juga di sini.
"""
import argparse
import difflib
import glob
import hashlib
import importlib.util
import json
import os
import re
import tempfile

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spek = importlib.util.spec_from_file_location("tiktok_buffer", os.path.join(AKAR, "tiktok", "tiktok-buffer.py"))
tb = importlib.util.module_from_spec(_spek)
_spek.loader.exec_module(tb)
yt = tb.yt

AKUN = "kantongkiriid"
LAYANAN = "instagram"  # facebook/facebook-buffer.py memakai modul ini juga dan mengganti LAYANAN, AKUN, META, POST, dan URAIAN
POST = os.path.join(AKAR, "instagram", "post")
URAIAN = "juga di grid profil, label AI menyala"
META = {"type": "reel", "shouldShareToFeed": True, "isAiGenerated": True}
SISAKAN = 1  # tempat di Buffer yang tidak diisi aksi antrean, supaya aksi jadwal selalu bisa menyusulkan satu Reel
MAKS_MBPS = 25  # batas bitrate video Reels lewat API Instagram
baca_post_tiktok, tempel_sampul_tiktok, perbarui_catatan_tiktok = tb.baca_post, tb.tempel_sampul, tb.perbarui_catatan


# ---------- yang khusus Instagram ----------

def cari_akun(cetak=False):
    """Kembalikan (id organisasi, channel Instagram yang benar, batas jadwal)."""
    cocok = []
    for o in tb.gql("query { account { organizations { id limits { scheduledPosts } } } }")["account"]["organizations"]:
        tb.sembunyikan(o["id"])
        for c in tb.gql("query($o: OrganizationId!) { channels(input: {organizationId: $o}) { id name service type "
                        "isDisconnected isLocked isQueuePaused externalLink } }", {"o": o["id"]})["channels"]:
            if c["service"] == "instagram" and str(c["name"] or "").lstrip("@").lower() == AKUN:
                cocok.append((o["id"], c, o["limits"]["scheduledPosts"]))
    if len(cocok) != 1:
        raise yt.Gagal(f"channel Instagram @{AKUN} " + ("ada lebih dari satu" if cocok else "tidak ditemukan") + " di Buffer")
    c = cocok[0][1]
    if c["isDisconnected"] or c["isLocked"]:
        raise yt.Gagal(f"channel @{AKUN} terputus atau terkunci di Buffer. Sambungkan ulang di buffer.com")
    if c["type"] not in ("business", "creator"):
        raise yt.Gagal(f"akun Instagram berjenis {c['type']}; tayang otomatis hanya untuk akun bisnis atau kreator")
    if cetak:
        print(f"  {c['name']} ({c['type']}) tersambung, antrean dijeda: {c['isQueuePaused']}, {c['externalLink']}")
    return cocok[0]


def baca_caption(berkas):
    """(kepala, caption) dari satu berkas instagram/post/."""
    with open(berkas, encoding="utf-8") as f:
        kepala, _, caption = ("\n" + f.read()).partition("\nCaption:")
    return kepala, caption.strip()


def baca_post(nama):
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,60}", nama or ""):
        raise yt.Gagal("nama hanya boleh huruf kecil, angka, dan tanda minus")
    berkas = os.path.join(POST, nama + ".md")
    if not os.path.exists(berkas):
        raise yt.Gagal(f"instagram/post/{nama}.md tidak ada")
    kepala, caption = baca_caption(berkas)
    if not caption:
        raise yt.Gagal("caption kosong")
    if len(caption) > 2200:
        raise yt.Gagal(f"caption {len(caption)} karakter, maksimal 2200")
    tagar = re.findall(r"#(\w+)", caption)
    if len(tagar) > 5:
        raise yt.Gagal(f"{len(tagar)} tagar, paling banyak 5")
    with open(os.path.join(AKAR, "youtube", "tag-terlarang.txt"), encoding="utf-8") as f:
        larang = {"shorts"} | {b.strip().lower() for b in f if b.strip() and not b.startswith("#")}
    kena = sorted({h for h in tagar if h.lower() in larang})
    if kena:
        raise yt.Gagal("tagar terlarang: " + ", ".join(kena))
    jadwal = re.search(r"^Jadwal:\s*(.+?)\s*$", kepala, re.M)
    dasar = baca_post_tiktok(nama)
    if dasar["sampul_tiktok"]:  # sampul itu hanya untuk TikTok
        dasar["sampul"] = dasar["gambar"] = None
    return {**dasar, "caption": caption, "jadwal": jadwal.group(1) if jadwal else None}


def siapkan(nama, jadwal, tujuan):
    post = baca_post(nama)
    jadwal = jadwal or post["jadwal"]
    post["dueAt"] = tb.jam_utc(jadwal) if jadwal else None
    yt_jam = tb.tayang_youtube(post)
    if yt_jam and post["dueAt"] and post["dueAt"] < yt_jam:
        raise yt.Gagal(f"{nama} baru tayang di YouTube {yt.ke_lokal(yt_jam)} WIB, {LAYANAN.title()} tidak boleh lebih dulu")
    if post["commit"] == "buffer":
        raise yt.Gagal("Sumber: buffer hanya untuk TikTok; pakai Sumber: r2")
    post["berkas"], post["sha256"] = tb.ambil_video(post, tujuan)
    info = tb.cek_video(post)
    if post["gambar"]:
        with open(post["gambar"], "rb") as f:
            post["sha256"] += "+" + hashlib.sha256(f.read()).hexdigest()
    bahan = [LAYANAN, AKUN, post["caption"], post["sha256"], post["sampul"], post["dueAt"]]
    post["kode"] = hashlib.sha256(json.dumps(bahan).encode()).hexdigest()[:8] if post["dueAt"] else None
    print(f"Post       : {nama}  (video {post['folder'][:60]} @ {post['commit'][:10]})")
    print(f"Video      : {info}")
    print("Sampul     : " + (f"gambar tiktok/sampul/{nama}.jpg" if post["gambar"] else
                             f"detik {post['sampul']}" if post["sampul"] is not None else "frame pertama"))
    print(f"YouTube    : tayang {yt.ke_lokal(yt_jam) + ' WIB' if yt_jam else 'tidak ada di catatan unggahan'}")
    print(f"Akun       : {LAYANAN.title()} {AKUN}, Reel PUBLIK, {URAIAN}")
    print(f"Tayang     : {jadwal or '-'} WIB ({post['dueAt'] or 'belum diisi'})")
    print("Caption    :\n" + "\n".join("  " + b for b in post["caption"].splitlines()))
    print(f"Kode       : {post['kode'] or '- (isi jadwal untuk mendapat kode)'}")
    return post


def tempel_sampul(post):
    berkas = tempel_sampul_tiktok(post)
    mbps = os.path.getsize(berkas) * 8 / yt.info_mp4(berkas)[2] / 1e6
    if mbps > MAKS_MBPS:
        raise yt.Gagal(f"{post['nama']}: {mbps:.0f} Mbps sesudah sampul ditempel, batas Instagram {MAKS_MBPS} Mbps")
    return berkas


def folder_catatan(post):
    """Folder unggahan YouTube-nya kalau ada; untuk Sumber: r2, "folder" cuma berisi sha256."""
    return post.get("youtube") or post["folder"]


def mirip(a, b):
    rapi = lambda t: re.sub(r"\W+", " ", t.lower()).strip()[:300]
    return difflib.SequenceMatcher(None, rapi(a), rapi(b), autojunk=False).ratio()


def buat_post(org, channel, post):
    # Jadwal lama di vidIQ juga menayangkan Reels ke akun ini, jadi cek lagi supaya video yang sama tidak tayang dua kali.
    for p in tb.post_di_buffer(org, channel):
        if p["status"] not in ("error", "draft") and mirip(p["text"], post["caption"]) > 0.7:
            raise yt.Gagal(f"{post['nama']} sudah ada di {LAYANAN.title()} atau di Buffer ({p['status']}, {p['externalLink'] or p['dueAt']})")
    r = tb.gql("mutation($i: CreatePostInput!) { createPost(input: $i) { __typename ... on PostActionSuccess { post "
               "{ id status dueAt schedulingType } } ... on MutationError { message } } }",
               {"i": {"channelId": channel, "text": post["caption"], "schedulingType": "automatic",
                      "mode": "customScheduled", "dueAt": post["dueAt"], "assets": [{"video": tb.aset_video(org, post)}],
                      "metadata": {LAYANAN: META}}}
               )["createPost"]
    if not r.get("post"):
        raise yt.Gagal(f"Buffer menolak post ({r['__typename']}): {r.get('message')}")
    p = r["post"]
    tb.catat(aksi="jadwal", nama=post["nama"], folder=folder_catatan(post), id=p["id"], status=p["status"], dueAt=p["dueAt"],
             url=None, galat=None, kode=post["kode"])
    print(f"Terjadwal di Buffer: {yt.ke_lokal(p['dueAt'])} WIB, {p['status']}, {p['schedulingType']}")
    if p["schedulingType"] != "automatic":
        print("PERINGATAN: Buffer tidak menyimpannya sebagai tayang otomatis")


def perbarui_catatan(kini, *lain):
    """Baris ber-id "dilihat-..." dicatat dari profil Instagram, bukan dari Buffer, jadi jangan dianggap hilang di Buffer."""
    tetap = {i: {"status": b["status"], "externalLink": b["url"], "dueAt": b["dueAt"], "error": None}
             for i, b in tb.keadaan_terakhir().items() if i.startswith("dilihat-")}
    return perbarui_catatan_tiktok({**kini, **tetap}, *lain)


tb.AKUN = AKUN
tb.CATATAN = os.path.join(AKAR, "instagram", "status-instagram.jsonl")
tb.ASET = os.path.join(AKAR, "instagram", "aset-buffer.jsonl")
tb.ANTREAN = os.path.join(AKAR, "instagram", "antrean.txt")
tb.cari_akun, tb.baca_post, tb.siapkan = cari_akun, baca_post, siapkan
tb.tempel_sampul, tb.buat_post, tb.perbarui_catatan = tempel_sampul, buat_post, perbarui_catatan


# ---------- aksi ----------

def cek_akun():
    org, c, batas = cari_akun(cetak=True)
    antre = [p for p in tb.post_di_buffer(org, c["id"]) if p["status"] not in ("sent", "error", "draft")]
    print(f"OK: Reels terjadwal {len(antre)} dari maksimal {batas}.")
    for p in sorted(antre, key=lambda p: p["dueAt"] or ""):
        print(f"  {yt.ke_lokal(p['dueAt'])} WIB  {p['status']}  {p['text'][:60]!r}")


def catat_dari_luar():
    """Reels yang tayang bukan dari alat ini (vidIQ, atau diunggah dari HP) ikut dicatat, kalau Buffer menampilkannya."""
    org, c, _ = cari_akun()
    kenal = {}
    for berkas in glob.glob(os.path.join(AKAR, "instagram", "post", "*.md")):
        kenal[os.path.basename(berkas)[:-3]] = baca_caption(berkas)[1]
    ada = tb.keadaan_terakhir()
    for p in sorted(tb.post_di_buffer(org, c["id"]), key=lambda p: p["sentAt"] or ""):
        if p["id"] in ada or p["status"] != "sent":
            continue
        nilai, nama = max(((mirip(p["text"], t), n) for n, t in kenal.items()), default=(0, None))
        nama = nama if nilai > 0.7 else None
        tb.catat(aksi="luar", nama=nama, folder=folder_catatan(baca_post_tiktok(nama)) if nama else None, id=p["id"], status="sent", dueAt=p["sentAt"] or p["dueAt"],
                 url=p["externalLink"], galat=None, kode=None)
        print(f"Tercatat dari luar: {nama or 'TIDAK DIKENAL'} {yt.ke_lokal(p['sentAt'])} WIB {p['externalLink']} {p['text'][:70]!r}")


def geser(nama, kode):
    """Pindahkan Reels yang masih terjadwal ke jam di baris Jadwal: berkas post. Video, sampul, dan caption tetap."""
    daftar = nama.split()
    if not daftar or len(set(daftar)) != len(daftar):
        raise yt.Gagal("nama kosong atau ada yang dobel")
    catatan = {b["nama"]: b for b in tb.keadaan_terakhir().values()}
    org, c, _ = cari_akun()
    kini = {p["id"]: p for p in tb.post_di_buffer(org, c["id"])}
    semua = []
    for n in daftar:
        post, b = baca_post(n), catatan.get(n)
        p = kini.get(b["id"]) if b else None
        if not p or p["status"] != "scheduled" or p["text"].strip() != post["caption"]:
            raise yt.Gagal(f"{n} tidak terjadwal di Buffer atau captionnya berbeda ({p and p['status']})")
        baru = tb.jam_utc(post["jadwal"])
        print(f"{n}: {yt.ke_lokal(p['dueAt'])} -> {yt.ke_lokal(baru)} WIB")
        semua.append((post, b, baru))
    benar = hashlib.sha256(json.dumps([AKUN, [[p["nama"], b["id"], p["caption"], j] for p, b, j in semua]]).encode()).hexdigest()[:8]
    print(f"Kode       : {benar}")
    if not kode:
        print("Belum ada yang dipindah. Jalankan lagi dengan kode ini.")
        return
    if kode.strip().lower() != benar:
        raise yt.Gagal("kode tidak cocok")
    for post, b, baru in semua:
        r = tb.gql("mutation($i: EditPostInput!) { editPost(input: $i) { __typename ... on PostActionSuccess { post "
                   "{ id status dueAt schedulingType text } } ... on MutationError { message } } }",
                   {"i": {"id": b["id"], "mode": "customScheduled", "dueAt": baru, "metadata": {LAYANAN: META}}})["editPost"]
        if not r.get("post"):
            raise yt.Gagal(f"Buffer menolak {post['nama']} ({r['__typename']}): {r.get('message')}")
        p = r["post"]
        tb.catat(aksi="geser", nama=post["nama"], folder=folder_catatan(post), id=p["id"], status=p["status"],
                 dueAt=p["dueAt"], url=None, galat=None, kode=benar)
        print(f"Dipindah: {post['nama']} {yt.ke_lokal(p['dueAt'])} WIB, {p['status']}, {p['schedulingType']}, "
              f"caption {'sama' if p['text'].strip() == post['caption'] else 'BERUBAH'}")


def baca_ulang(org, channel):
    """Baca ulang Reels yang masih terjadwal: jenis, grid, label AI, lalu video dan sampulnya. Hanya membaca."""
    d = tb.gql("query($o: OrganizationId!, $c: [ChannelId!]) { posts(first: 50, input: {organizationId: $o, filter: "
               "{channelIds: $c}}) { edges { node { status dueAt text metadata { ... on InstagramPostMetadata "
               "{ type shouldShareToFeed isAiGenerated } } } } } }", {"o": org, "c": [channel]})["posts"]["edges"]
    for p in sorted((e["node"] for e in d if e["node"]["status"] == "scheduled"), key=lambda p: p["dueAt"]):
        m = p["metadata"] or {}
        print(f"{yt.ke_lokal(p['dueAt'])} WIB: {m.get('type')}, grid {m.get('shouldShareToFeed')}, "
              f"label AI {m.get('isAiGenerated')}, {p['text'][:50]!r}")
    tb.rincian(org, channel)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("aksi", choices=["cek-akun", "coba", "uji-unggah", "jadwal", "geser", "antrean", "status"])
    a.add_argument("nama", nargs="?", default="")
    a.add_argument("--jadwal", default="", metavar='"YYYY-MM-DD HH:MM"')
    a.add_argument("--kode", default="")
    a = a.parse_args()
    try:
        if a.aksi == "cek-akun":
            cek_akun()
        elif a.aksi == "status":
            catat_dari_luar()
            org, c, _ = cari_akun()
            tb.perbarui_catatan({p["id"]: p for p in tb.post_di_buffer(org, c["id"])})
            baca_ulang(org, c["id"])
        elif a.aksi == "antrean":
            catat_dari_luar()
            tb.cari_akun = lambda: (lambda o, c, batas: (o, c, batas - SISAKAN))(*cari_akun())
            tb.antrean()
        elif a.aksi == "geser":
            geser(a.nama, a.kode)
        elif a.aksi == "jadwal":
            tb.jadwalkan(a.nama, a.jadwal, a.kode)
        else:
            with tempfile.TemporaryDirectory() as t:
                semua, _ = tb.siapkan_semua(a.nama, a.jadwal, t)
                if a.aksi == "uji-unggah":
                    org = cari_akun()[0]
                    for post in semua:
                        tb.aset_siap(org, post)
            print("\nTidak ada yang dijadwalkan atau diposting.")
    except yt.Gagal as e:
        yt.berhenti(str(e))


if __name__ == "__main__":
    main()
