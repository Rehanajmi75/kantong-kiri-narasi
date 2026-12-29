"""Aturan simpan video di R2 (keputusan Raihan, 24 Des 2026): paling lama 7 hari sesudah tayang.

    python r2/rapikan.py             # daftar saja, tidak mengubah apa pun
    python r2/rapikan.py terapkan    # salin bahan, pindahkan, dan hapus sesuai daftar itu

Untuk tiap video di arsip.tsv, dibaca dari catatan di repo:
- belum tayang di semua tempatnya        -> kantong-kiri/menunggu-tayang/
- sudah tayang, belum 7 hari             -> kantong-kiri/video-jadi/
- lewat 7 hari dan bisa dibuat ulang     -> dihapus dari R2, bahannya tetap di kantong-kiri/bahan/<video>/
- lewat 7 hari, tidak bisa dibuat ulang  -> tetap di video-jadi/ (lihat bahan-video.tsv)
- tercatat di hapus.tsv                  -> langsung dihapus, atas permintaan Raihan

"Sudah tayang" = YouTube terpastikan publik (dashboard/publik.json), TikTok berstatus sent dan punya link, dan
Instagram dan Facebook berstatus sent kalau videonya punya post atau antrean di sana. Tujuh hari dihitung dari yang paling akhir.
kantong-horor tidak disentuh. Aslinya di luar R2 juga tidak disentuh.
"""
import glob
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timedelta, timezone

import r2
from r2 import AKAR, Gagal

HARI = 7
PALING_BANYAK_HAPUS = 6  # per run, supaya catatan yang salah tidak menghapus semuanya sekaligus
TANPA_TIKTOK = {"warung-madura-panjang", "warung-madura-teaser"}
RAKIT = "animasi2d/anime/rakit"
JADI, TUNGGU, RENDER, BAHAN = (f"kantong-kiri/{x}/" for x in ("video-jadi", "menunggu-tayang", "hasil-render", "bahan"))


def baca(jalur):
    p = os.path.join(AKAR, jalur)
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as f:
        return [json.loads(b) for b in f if b.strip()] if jalur.endswith("l") else json.load(f)


def jam(teks):
    return datetime.fromisoformat(teks.replace("Z", "+00:00"))


def nama_video(berkas):
    return os.path.basename(berkas)[:-4]


# ---------- kapan tayang ----------

def jam_youtube():
    """{nama: jam tayang} untuk video yang terpastikan publik."""
    nama, waktu, publik = dict(baca("dashboard/rencana.json")["id_awal"]), {}, set(baca("dashboard/publik.json"))
    for x in baca("youtube/tayang-awal.json"):
        waktu[x["id"]] = datetime.strptime(x["tayang"], "%Y-%m-%d %H:%M").replace(tzinfo=timezone(timedelta(hours=7)))
    for u in baca("youtube/status-unggahan.jsonl"):
        if (u.get("folder") or "").startswith("unggah/"):
            nama[u["id"]] = u["folder"].split("/", 1)[1]
        if u.get("publishAt"):
            waktu[u["id"]] = jam(u["publishAt"])
        elif u.get("privacyStatus") == "private":
            waktu.pop(u["id"], None)
    return {nama[i]: waktu[i] for i in publik if i in nama and i in waktu}


def jam_buffer(folder):
    """({nama: jam} yang sudah tayang, {nama} yang punya post) dari catatan bergaya tiktok/status-tiktok.jsonl."""
    akhir, tayang = {}, {}
    for p in sorted(glob.glob(os.path.join(AKAR, folder, "status-*.jsonl"))):
        for b in baca(os.path.relpath(p, AKAR)):
            akhir[b["id"]] = b
    for b in akhir.values():
        if b["status"] == "sent" and b.get("url"):
            tayang[b["nama"]] = max(jam(b["dueAt"]), tayang.get(b["nama"], jam(b["dueAt"])))
    punya = {b["nama"] for b in akhir.values()}
    antre = os.path.join(AKAR, folder, "antrean.txt")
    if os.path.exists(antre):
        with open(antre, encoding="utf-8") as f:
            punya |= {b.split()[0] for b in f if b.strip() and not b.startswith("#")}
    return tayang, punya


def selesai_tayang():
    """nama -> jam tayang paling akhir, atau None kalau masih ada yang ditunggu."""
    yt, (tt, _), (ig, ig_punya), (fb, fb_punya) = jam_youtube(), jam_buffer("tiktok"), jam_buffer("instagram"), jam_buffer("facebook")

    def cek(nama):
        perlu = [yt.get(nama)] + ([] if nama in TANPA_TIKTOK else [tt.get(nama)]) + ([ig.get(nama)] if nama in ig_punya else []) + ([fb.get(nama)] if nama in fb_punya else [])
        return None if None in perlu else max(perlu)
    return cek


# ---------- bahan untuk membuat ulang ----------

def bahan(nama):
    """(berkas bahan yang ada, yang kurang). Yang kurang harus kosong sebelum videonya boleh dihapus."""
    ada = lambda *pola: sorted(p for x in pola for p in glob.glob(os.path.join(AKAR, x)) if os.path.isfile(p))
    m = re.match(r"s(\d+)", nama)
    dasar = f"short-{m.group(1)}-*" if m else {"warung-madura-panjang": "panjang-01-*", "warung-madura-teaser": "teaser-01-*"}.get(nama, "-")
    paket = dasar if m else nama
    wajib = {"naskah": ada(f"naskah/{dasar}.txt"), "suara": ada(f"audio/{dasar}.mp3"), "waktu kata": ada(f"audio/{dasar}.cek.json"),
             "judul dan deskripsi": ada(f"paket-unggah/{paket}/upload.md")}
    lain = ada(f"tiktok/post/{nama}.md", f"tiktok/sampul/{nama}.jpg", f"audio-final/{dasar}", f"paket-unggah/{paket}/*")
    khusus = {b[0]: b[1] for b in r2.baca_tsv("bahan-video.tsv", 3)}
    catatan = {b[0]: b[2] for b in r2.baca_tsv("bahan-video.tsv", 3)}
    if nama in khusus:
        for p in khusus[nama].split():
            wajib[p if p != "-" else catatan[nama]] = ada(p) if p != "-" else []
    elif m and int(m.group(1)) >= 34:
        n = m.group(1)
        wajib["susunan adegan"] = ada(f"{RAKIT}/v{n}.py")
        wajib["gambar adegan"] = ada(f"{RAKIT}/v{n}.js")
        if wajib["susunan adegan"]:
            for g in latar(n):
                wajib[f"latar {g}"] = ada(g)
    else:
        wajib["kode penyusun"] = []
    kurang = [k for k, v in wajib.items() if not v]
    return sorted({p for v in [*wajib.values(), lain] for p in v}), kurang


def latar(n):
    """Latar lukisan yang dipakai v<n>.py. Video Pak Kantong (PK=1) tidak memakai lukisan."""
    s = importlib.util.spec_from_file_location("v" + n, os.path.join(AKAR, RAKIT, f"v{n}.py"))
    c = importlib.util.module_from_spec(s)
    sys.dont_write_bytecode = True
    s.loader.exec_module(c)
    if getattr(c, "PK", 0):
        return []
    with open(os.path.join(AKAR, RAKIT, "latar.txt"), encoding="utf-8") as f:
        pilih = dict(b.split() for b in f if b.strip())
    return [f"animasi2d/anime/latar/{x}-{pilih.get(x, '?')}.png" for x in sorted({a[1].rstrip("-") for a in c.ADEGAN})]


def cara(nama):
    n = (re.match(r"s(\d+)", nama) or [None, ""])[1]
    kurang = bahan(nama)[1]
    catatan = {b[0]: b[2] for b in r2.baca_tsv("bahan-video.tsv", 3)}.get(nama)
    kode = subprocess.run(["git", "-C", AKAR, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
    return (f"Bahan {nama}\n\nRepo: github.com/{r2.REPO}\nVersi kode: {kode}\n" + (
        f"Belum bisa dibuat ulang: {', '.join(kurang)}. Videonya disimpan.\n" if kurang else
        f"Cara membuat ulang: {catatan or f'GitHub Actions, video-draf.yml, video={n}, mode=render'}\n"))


def salin_bahan(namas):
    """Salin bahan tiap video ke bahan/<nama>/ dan bahan bersama, lalu buang salinan lama yang isinya sudah pindah."""
    ada, mau = {k: md5 for k, _, _, md5 in r2.daftar(BAHAN, rinci=True)}, {}
    for nama in namas:
        for p in bahan(nama)[0]:
            akhir = os.path.basename(p) if not p.endswith("upload.md") else "judul-dan-deskripsi.md"
            mau[f"{BAHAN}{nama}/{akhir}"] = p
    for pola, folder in r2.baca_tsv("bahan.tsv", 2):
        for p in glob.glob(os.path.join(AKAR, pola)):
            mau[f"{BAHAN}{folder}/{os.path.basename(p)}"] = p
    berubah = set()
    for k, p in sorted(mau.items()):
        with open(p, "rb") as f:
            sama = ada.get(k) == hashlib.md5(f.read()).hexdigest()  # dari daftar, supaya tidak bertanya per berkas
        if not sama and r2.simpan(p, k, r2.sha_berkas(p), ganti=True):
            berubah.add(k.split("/")[2])
    for nama in namas:
        k = f"{BAHAN}{nama}/cara-membuat-ulang.txt"
        if nama in berubah or k not in ada:
            with tempfile.NamedTemporaryFile("w", suffix=".txt", encoding="utf-8") as f:
                f.write(cara(nama))
                f.flush()
                r2.simpan(f.name, k, r2.sha_berkas(f.name), ganti=True)
    isi = {r2.sha_berkas(p) for p in mau.values()}
    pindah = 0
    for k in sorted(set(ada) - set(mau)):
        if not k.endswith("cara-membuat-ulang.txt") and (r2.lihat(k) or {}).get("x-amz-meta-sha256") in isi:
            r2.minta("DELETE", k)
            pindah += 1
    print(f"Bahan: {len(mau)} berkas, {len(berubah)} folder diperbarui, {pindah} salinan lama dirapikan.")


# ---------- rencana ----------

def tempat(nama, berkas, sha, sudah):
    """Kunci yang benar untuk video ini, menurut sudah tayang atau belum."""
    return JADI + berkas if sudah else r2.kunci_titipan(TUNGGU + nama + ".mp4", sha)


def rencana(kini=None):
    """[(tindakan, nama, sha, kunci sekarang, kunci tujuan, alasan)]. Tindakan: tetap, pindah, hapus, belum ada."""
    kini = kini or datetime.now(timezone.utc)
    cek = selesai_tayang()
    ada = dict(r2.daftar("kantong-kiri/"))
    hasil = []
    diminta = {b[0]: b[1] for b in r2.baca_tsv("hapus.tsv", 2)}
    for berkas, _, _, ukuran, sha in r2.baca_tsv("arsip.tsv", 5):
        nama = nama_video(berkas)
        t = cek(nama)
        tuju = tempat(nama, berkas, sha, t is not None)
        kini_di = [k for k in ada if k in (JADI + berkas, r2.kunci_titipan(TUNGGU + nama + ".mp4", sha))
                   or k.startswith(RENDER) and f"--{sha[:16]}." in k]
        if nama in diminta:
            hasil += [("hapus diminta", nama, sha, k, "", diminta[nama]) for k in kini_di]
            continue
        kurang = bahan(nama)[1]
        wib = t and t.astimezone(timezone(timedelta(hours=7)))
        if t is None:
            alasan = "belum tayang di semua tempat"
        elif kurang:
            alasan = "disimpan, tidak bisa dibuat ulang: " + ", ".join(kurang)
        elif kini < t + timedelta(days=HARI):
            alasan = f"tayang terakhir {wib:%d-%m-%Y %H.%M}, dihapus sesudah {wib + timedelta(days=HARI):%d-%m-%Y %H.%M}"
        else:
            hasil += [("hapus", nama, sha, k, "", f"tayang terakhir {wib:%d-%m-%Y %H.%M}, sudah lewat {HARI} hari") for k in kini_di]
            continue
        if not kini_di:
            hasil.append(("belum ada", nama, sha, "", tuju, alasan))
        for k in kini_di:
            hasil.append(("tetap" if k == tuju else "pindah", nama, sha, k, tuju, alasan))
    # Hasil render yang tidak dipakai: hanya versi terbaru tiap nomor yang disimpan.
    dikenal = {s[:16] for _, _, s, *_ in hasil}
    terbaru = {}
    for k, _, w, _ in r2.daftar(RENDER, rinci=True):
        m = re.fullmatch(re.escape(RENDER) + r"(short-\d+)--([0-9a-f]{16})\.mp4", k)
        if m and m.group(2) not in dikenal:
            terbaru.setdefault(m.group(1), []).append((w, k, m.group(2)))
        elif k.startswith(RENDER + "bagian/") and jam(w) < kini - timedelta(days=2):
            hasil.append(("hapus render", "potongan render", "", k, "", "sisa render yang tidak selesai"))
    for n, v in terbaru.items():
        for w, k, s in sorted(v)[:-1]:
            hasil.append(("hapus render", n, s, k, "", "diganti render yang lebih baru"))
        w, k, s = max(v)
        if jam(w) < kini - timedelta(days=14):
            hasil.append(("hapus render", n, s, k, "", "14 hari tidak dicatat di arsip.tsv"))
    return hasil


def pindahkan(asal, tujuan, sha):
    if r2.lihat(tujuan) is None:
        r2.salin(asal, tujuan)
    r2.baca_ulang(tujuan, sha)
    r2.minta("DELETE", asal)


def main():
    terapkan = sys.argv[1:] == ["terapkan"]
    if sys.argv[1:] and not terapkan:
        r2.berhenti("isian hanya boleh kosong atau terapkan")
    namas = [nama_video(b[0]) for b in r2.baca_tsv("arsip.tsv", 5)]
    if terapkan:
        salin_bahan(namas)
    r, gagal, hapus = rencana(), 0, 0
    for apa, nama, sha, asal, tujuan, alasan in r:
        if apa == "tetap" and terapkan:
            continue
        print(f"  {apa:13} {nama:26} {alasan}", flush=True)
        if not terapkan or apa in ("tetap", "belum ada"):
            continue
        try:
            if apa == "pindah":
                pindahkan(asal, tujuan, sha)
                continue
            if hapus >= PALING_BANYAK_HAPUS and apa != "hapus diminta":
                print("               ditunda ke run berikutnya, batas hapus per run tercapai")
                continue
            if apa in ("hapus", "hapus diminta") and not any(k.endswith("cara-membuat-ulang.txt") for k, _ in r2.daftar(f"{BAHAN}{nama}/")):
                raise Gagal("bahannya belum ada di R2, tidak dihapus")
            r2.minta("DELETE", asal)
            hapus += 1
        except Gagal as e:
            gagal += 1
            print(f"               GAGAL: {e}")
    jumlah = {a: sum(x[0] == a for x in r) for a in dict.fromkeys(x[0] for x in r)}
    print(("Selesai: " if terapkan else "Baru daftar, belum ada yang diubah: ") + ", ".join(f"{n} {a}" for a, n in jumlah.items()))
    if gagal:
        raise Gagal(f"{gagal} gagal")


if __name__ == "__main__":
    try:
        main()
    except Gagal as e:
        r2.berhenti(str(e))
