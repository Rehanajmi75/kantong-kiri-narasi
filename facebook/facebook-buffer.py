"""Kirim Reels ke Halaman Facebook Kantong Cerita lewat API Buffer (hanya pustaka standar Python).

    python facebook/facebook-buffer.py cek-akun                   # hanya membaca: Halaman, tempat jadwal, sisa jatah API
    python facebook/facebook-buffer.py coba "<nama> <nama>"       # tanpa key Buffer, tanpa posting; mencetak kode
    python facebook/facebook-buffer.py uji-unggah <nama>          # unggah file ke Buffer saja, tidak dijadwalkan
    python facebook/facebook-buffer.py jadwal "<nama>" --kode XXXXXXXX     # tayang otomatis, PUBLIK
    python facebook/facebook-buffer.py geser "<nama> <nama>" [--kode X]    # pindah ke jam di berkas post; tanpa kode: cek saja
    python facebook/facebook-buffer.py antrean                    # isi tempat kosong dari facebook/antrean.txt, PUBLIK
    python facebook/facebook-buffer.py status                     # baca hasil tayang dari Buffer, perbarui catatan

<nama> = nama berkas di instagram/post/. Jam dan captionnya dari sana, video dan sampulnya dari tiktok/post/<nama>.md.
Kalau facebook/post/<nama>.md ada, jam dan caption dari situ yang dipakai: untuk video lama yang jam Facebook-nya berbeda.
Semua kerjanya memakai instagram/instagram-buffer.py dan tiktok/tiktok-buffer.py. Di sini hanya yang berbeda untuk Facebook.
"""
import argparse
import functools
import importlib.util
import os
import re
import tempfile
from datetime import datetime, timezone

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spek = importlib.util.spec_from_file_location("instagram_buffer", os.path.join(AKAR, "instagram", "instagram-buffer.py"))
ig = importlib.util.module_from_spec(_spek)
_spek.loader.exec_module(ig)
tb, yt = ig.tb, ig.yt

AKUN = "Kantong Cerita"
MAKS_DETIK = 90  # batas Reels lewat API Facebook dan Buffer
# Buffer tidak punya label AI untuk Facebook, jadi keterangannya ditulis di caption.
KETERANGAN_AI = "Gambar dan suara video ini dibuat dengan bantuan AI."
POST, POST_IG = os.path.join(AKAR, "facebook", "post"), ig.POST
baca_post_ig, cek_video_tb, kirim_tb = ig.baca_post, tb.cek_video, tb.kirim
jatah = {}


def kirim(*a):
    """Sama dengan aslinya, sambil mengingat sisa jatah API yang ditulis Buffer di header jawabannya."""
    hasil = kirim_tb(*a)
    for h in ("RateLimit-Policy", "RateLimit"):
        if hasil[2].get(h):
            jatah[h] = ", ".join(hasil[2].get_all(h))
    return hasil


def semua_channel():
    keluar = []
    for o in tb.gql("query { account { organizations { id limits { channels scheduledPosts } } } }")["account"]["organizations"]:
        tb.sembunyikan(o["id"])
        for c in tb.gql("query($o: OrganizationId!) { channels(input: {organizationId: $o}) { id name service type "
                        "isDisconnected isLocked isQueuePaused externalLink } }", {"o": o["id"]})["channels"]:
            keluar.append((o["id"], c, o["limits"]))
    return keluar


@functools.lru_cache(maxsize=None)  # sekali per run, supaya hemat jatah API
def cari_akun():
    """Kembalikan (id organisasi, Halaman Facebook yang benar, batas jadwal)."""
    fb = [x for x in semua_channel() if x[1]["service"] == "facebook"]
    cocok = [x for x in fb if str(x[1]["name"] or "").strip().lower() == AKUN.lower()]
    if len(cocok) != 1:
        raise yt.Gagal(f"Halaman Facebook {AKUN} " + ("ada lebih dari satu" if cocok else "tidak ditemukan") + " di Buffer. Facebook "
                       "yang tersambung: " + (", ".join(f"{c['name']} ({c['type']})" for _, c, _ in fb) or "tidak ada"))
    org, c, batas = cocok[0]
    if c["isDisconnected"] or c["isLocked"]:
        raise yt.Gagal(f"{AKUN} terputus atau terkunci di Buffer. Sambungkan ulang di buffer.com")
    if c["type"] != "page":
        raise yt.Gagal(f"{AKUN} berjenis {c['type']}; tayang otomatis hanya untuk Halaman (page)")
    return org, c, batas["scheduledPosts"]


def baca_post(nama):
    """facebook/post/<nama>.md atau berkas Instagram-nya, dengan keterangan AI di atas baris tagar."""
    ig.POST = next((p for p in (POST, POST_IG) if os.path.exists(os.path.join(p, f"{nama}.md"))), POST_IG)
    post = baca_post_ig(nama)
    isi, tagar = re.fullmatch(r"(.*?)\s*((?:#\w+\s*)*)", post["caption"], re.S).groups()
    return {**post, "caption": "\n\n".join(x.strip() for x in (isi, KETERANGAN_AI, tagar) if x.strip())}


def cek_video(post):
    info, detik = cek_video_tb(post), yt.info_mp4(post["berkas"])[2]
    if detik > MAKS_DETIK:
        raise yt.Gagal(f"{post['nama']} {detik:.0f} detik, Reels Facebook paling lama {MAKS_DETIK} detik")
    return info


def aset_video(org, post):
    """Tanpa thumbnailOffset: Buffer tidak mendukung pilihan sampul Facebook. Sampulnya tetap ada di 0,1 detik pertama video."""
    return {"id": tb.aset_siap(org, post)}


ig.AKUN, ig.LAYANAN, ig.META, ig.URAIAN = AKUN, "facebook", {"type": "reel"}, "keterangan AI di caption"
tb.AKUN = AKUN
tb.CATATAN = os.path.join(AKAR, "facebook", "status-facebook.jsonl")
tb.ASET = os.path.join(AKAR, "facebook", "aset-buffer.jsonl")
tb.ANTREAN = os.path.join(AKAR, "facebook", "antrean.txt")
ig.cari_akun = tb.cari_akun = cari_akun
ig.baca_post = tb.baca_post = baca_post
tb.cek_video, tb.aset_video, tb.kirim = cek_video, aset_video, kirim


# ---------- aksi ----------

def cek_akun():
    semua = semua_channel()
    print(f"Channel di Buffer: {len(semua)} dari {semua[0][2]['channels'] if semua else '?'}: "
          + ", ".join(sorted(f"{c['service']} ({c['type']})" for _, c, _ in semua)))
    d = tb.gql('{ __type(name: "FacebookPostMetadataInput") { inputFields { name } } }')["__type"]
    print("Isian Facebook di API Buffer: " + ", ".join(f["name"] for f in (d or {}).get("inputFields") or []))
    for h, nilai in jatah.items():
        print(f"{h}: {nilai}")
    org, c, batas = cari_akun()
    print(f"  {c['name']} ({c['type']}) tersambung, antrean dijeda: {c['isQueuePaused']}, {c['externalLink']}")
    antre = [p for p in tb.post_di_buffer(org, c["id"]) if p["status"] not in ("sent", "error", "draft")]
    print(f"OK: Reels terjadwal {len(antre)} dari maksimal {batas}.")
    for p in sorted(antre, key=lambda p: p["dueAt"] or ""):
        print(f"  {yt.ke_lokal(p['dueAt'])} WIB  {p['status']}  {p['text'][:60]!r}")


def antrean():
    """Catat yang baru tayang, lalu isi tempat kosong, jam terdekat dulu. Buffer tidak dihubungi kalau tidak ada kerja.

    Yang jamnya sudah lewat dilewati, tidak disusulkan. Kode di tiap baris dicek oleh jadwalkan().
    """
    with open(tb.ANTREAN, encoding="utf-8") as f:
        baris = [b for b in (x.split("#")[0].split() for x in f) if b]
    if any(len(b) != 2 for b in baris) or len({b[0] for b in baris}) != len(baris):
        raise yt.Gagal("antrean.txt: tiap baris harus berisi satu nama dan satu kode, tanpa nama dobel")
    catatan, kini = tb.keadaan_terakhir().values(), datetime.now(timezone.utc)
    pernah, tunggu = {b["nama"] for b in catatan}, []
    for n, k in baris:
        if n in pernah:
            continue
        jam = baca_post(n)["jadwal"]
        try:
            tunggu.append((tb.jam_utc(jam or ""), n, k))
        except yt.Gagal as e:
            print(f"DILEWATI {n}: {e}")
    lewat = [b for b in catatan if b["status"] not in ("sent", "error")
             and datetime.fromisoformat(b["dueAt"].replace("Z", "+00:00")) < kini]
    if not tunggu and not lewat:
        print("Tidak ada yang perlu dikirim atau dicatat.")
        return
    org, c, batas = cari_akun()
    di_buffer = tb.post_di_buffer(org, c["id"])
    tb.perbarui_catatan({p["id"]: p for p in di_buffer}, lambda b, beda: beda)
    kosong = batas - ig.SISAKAN - sum(p["status"] not in ("sent", "error", "draft") for p in di_buffer)
    print(f"Menunggu {len(tunggu)} Reels, tempat yang boleh diisi {max(kosong, 0)}.")
    gagal = []
    for jam, n, k in sorted(tunggu):
        if kosong <= 0:
            print(f"  menunggu tempat: {n} ({yt.ke_lokal(jam)} WIB)")
            continue
        try:
            tb.jadwalkan(n, "", k)
            kosong -= 1
        except yt.Gagal as e:
            print(f"GAGAL {n}: {e}")
            gagal.append(n)
    if gagal:
        raise yt.Gagal("tidak terkirim: " + ", ".join(gagal))


def status():
    org, c, _ = cari_akun()
    tb.perbarui_catatan({p["id"]: p for p in tb.post_di_buffer(org, c["id"])})
    d = tb.gql("query($o: OrganizationId!, $c: [ChannelId!]) { posts(first: 50, input: {organizationId: $o, filter: "
               "{channelIds: $c}}) { edges { node { status dueAt text schedulingType metadata { ... on FacebookPostMetadata "
               "{ type } } } } } }", {"o": org, "c": [c["id"]]})["posts"]["edges"]
    for p in sorted((e["node"] for e in d if e["node"]["status"] == "scheduled"), key=lambda p: p["dueAt"]):
        print(f"{yt.ke_lokal(p['dueAt'])} WIB: {(p['metadata'] or {}).get('type')}, {p['schedulingType']}, {p['text'][:50]!r}")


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
            status()
        elif a.aksi == "antrean":
            antrean()
        elif a.aksi == "geser":
            ig.geser(a.nama, a.kode)
        elif a.aksi == "jadwal":
            tb.jadwalkan(a.nama, a.jadwal, a.kode)
        else:
            with tempfile.TemporaryDirectory() as t:
                semua, _ = tb.siapkan_semua(a.nama, a.jadwal, t)
                if a.aksi == "uji-unggah":
                    org = semua_channel()[0][0]  # tidak butuh Halamannya, jadi bisa diuji sebelum tersambung
                    for post in semua:
                        tb.aset_siap(org, post)
            print("\nTidak ada yang dijadwalkan atau diposting.")
    except yt.Gagal as e:
        yt.berhenti(str(e))


if __name__ == "__main__":
    main()
