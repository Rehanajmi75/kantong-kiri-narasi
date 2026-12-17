"""Bagian bersama untuk alat YouTube Kantong Kiri (hanya pustaka standar Python).

Kunci dan token dibaca dari variabel lingkungan (GitHub Actions) atau dari folder
rahasia/ (PC). Nilai rahasia tidak pernah dicetak.
"""
import json
import os
import struct
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FOLDER_RAHASIA = os.path.join(AKAR, "rahasia")
BERKAS_KLIEN = os.path.join(FOLDER_RAHASIA, "youtube-client.json")
BERKAS_TOKEN = os.path.join(FOLDER_RAHASIA, "youtube-token.json")
BERKAS_STATUS = os.path.join(AKAR, "youtube", "status-unggahan.md")
BERKAS_JSONL = os.path.join(AKAR, "youtube", "status-unggahan.jsonl")
API = "https://www.googleapis.com/youtube/v3"
UNGGAH = "https://www.googleapis.com/upload/youtube/v3/videos"
ZONA_BAWAAN = "Asia/Jakarta"


class Gagal(Exception):
    """Kesalahan yang pesannya aman ditampilkan."""


def berhenti(pesan):
    print("BERHENTI: " + pesan, file=sys.stderr)
    sys.exit(1)


def zona(nama=None):
    nama = nama or os.environ.get("ZONA_WAKTU") or ZONA_BAWAAN
    try:
        from zoneinfo import ZoneInfo
        return ZoneInfo(nama)
    except Exception:
        if nama == "Asia/Jakarta":
            return timezone(timedelta(hours=7), "WIB")
        raise Gagal(f"zona waktu {nama} tidak dikenal")


def ke_lokal(iso, nama_zona=None):
    if not iso:
        return "-"
    t = datetime.fromisoformat(iso.replace("Z", "+00:00"))
    return t.astimezone(zona(nama_zona)).strftime("%Y-%m-%d %H:%M")


def jadwal_ke_utc(teks, nama_zona=None):
    """'YYYY-MM-DD HH:MM' waktu lokal -> '2026-12-16T11:00:00Z'."""
    try:
        lokal = datetime.strptime(teks.strip(), "%Y-%m-%d %H:%M")
    except ValueError:
        raise Gagal(f'format jadwal harus "YYYY-MM-DD HH:MM", bukan "{teks}"')
    utc = lokal.replace(tzinfo=zona(nama_zona)).astimezone(timezone.utc)
    if utc < datetime.now(timezone.utc) + timedelta(minutes=15):
        raise Gagal(f"jadwal {teks} sudah lewat atau kurang dari 15 menit lagi")
    return utc.strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------- kunci dan token ----------

def _baca_json(nama_env, berkas, apa):
    isi = os.environ.get(nama_env)
    if isi:
        try:
            return json.loads(isi)
        except ValueError:
            raise Gagal(f"isi {nama_env} bukan JSON yang sah (isinya tidak ditampilkan)")
    if os.path.exists(berkas):
        with open(berkas, encoding="utf-8") as f:
            return json.load(f)
    raise Gagal(f"{apa} tidak ditemukan: isi secret {nama_env} atau berkas {os.path.relpath(berkas, AKAR)}")


def baca_klien():
    data = _baca_json("YOUTUBE_CLIENT_JSON", BERKAS_KLIEN, "klien OAuth")
    bagian = data.get("installed") or data.get("web") or data
    if not bagian.get("client_id") or not bagian.get("client_secret"):
        raise Gagal("klien OAuth tidak punya client_id/client_secret. Pakai JSON klien jenis Desktop app.")
    bagian.setdefault("token_uri", "https://oauth2.googleapis.com/token")
    bagian.setdefault("auth_uri", "https://accounts.google.com/o/oauth2/auth")
    return bagian


def _sembunyikan(nilai):
    # Di GitHub Actions, perintah ini membuat runner menyamarkan nilai di log.
    if nilai and os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::add-mask::{nilai}")


def access_token():
    klien = baca_klien()
    token = _baca_json("YOUTUBE_TOKEN_JSON", BERKAS_TOKEN, "refresh token")
    refresh = token.get("refresh_token")
    if not refresh:
        raise Gagal("berkas token tidak berisi refresh_token. Jalankan youtube-izin.py lagi.")
    _sembunyikan(refresh)
    _sembunyikan(klien["client_secret"])
    badan = urllib.parse.urlencode({
        "client_id": klien["client_id"],
        "client_secret": klien["client_secret"],
        "refresh_token": refresh,
        "grant_type": "refresh_token",
    }).encode()
    req = urllib.request.Request(klien["token_uri"], data=badan, method="POST",
                                 headers={"Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            hasil = json.load(r)
    except urllib.error.HTTPError as e:
        try:
            kode = json.load(e).get("error", "")
        except Exception:
            kode = ""
        if kode == "invalid_grant":
            raise Gagal("refresh token ditolak Google (kedaluwarsa atau dicabut). Jalankan youtube-izin.py "
                        "lagi di PC dan perbarui secret. Kalau terjadi tiap 7 hari, aplikasi OAuth masih "
                        "berstatus Testing: ubah ke In production.")
        raise Gagal(f"gagal menukar refresh token (HTTP {e.code} {kode})")
    akses = hasil.get("access_token")
    if not akses:
        raise Gagal("Google tidak memberi access token")
    _sembunyikan(akses)
    return akses


# ---------- panggilan API ----------

def panggil(metode, url, akses, badan=None, params=None, coba_ulang=4):
    if params:
        url = url + "?" + urllib.parse.urlencode(params)
    data = json.dumps(badan).encode("utf-8") if badan is not None else None
    for ke in range(coba_ulang + 1):
        req = urllib.request.Request(url, data=data, method=metode, headers={
            "Authorization": f"Bearer {akses}",
            "Content-Type": "application/json; charset=UTF-8",
            "Accept": "application/json",
        })
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                teks = r.read().decode("utf-8")
                return json.loads(teks) if teks else {}
        except urllib.error.HTTPError as e:
            if e.code in (500, 502, 503, 504) and ke < coba_ulang:
                time.sleep(2 ** ke * 3)
                continue
            raise Gagal(pesan_galat(e))
        except urllib.error.URLError as e:
            if ke < coba_ulang:
                time.sleep(2 ** ke * 3)
                continue
            raise Gagal(f"jaringan gagal: {e.reason}")


def pesan_galat(e):
    try:
        isi = json.load(e)
        err = isi.get("error", {})
        alasan = ", ".join(x.get("reason", "") for x in err.get("errors", []) if isinstance(x, dict))
        pesan = f"HTTP {e.code}: {err.get('message', '')} [{alasan}]"
    except Exception:
        pesan = f"HTTP {e.code}"
    if "quotaExceeded" in pesan or "uploadLimitExceeded" in pesan:
        pesan += " (kuota harian habis; reset tengah malam waktu Pasifik = 15.00 WIB)"
    return pesan


def daftar_video(akses, ids):
    hasil = []
    for i in range(0, len(ids), 50):
        r = panggil("GET", f"{API}/videos", akses, params={
            "part": "snippet,status,processingDetails,contentDetails,statistics",
            "id": ",".join(ids[i:i + 50]),
        })
        hasil.extend(r.get("items", []))
    return hasil


def url_video(vid, shorts=True):
    return f"https://youtube.com/shorts/{vid}" if shorts else f"https://www.youtube.com/watch?v={vid}"


# ---------- catatan status ----------

KEPALA_STATUS = (
    "# Catatan unggahan YouTube Kantong Kiri\n\n"
    "Diisi otomatis oleh alat di folder youtube/. Waktu dalam WIB.\n\n"
    "| Waktu (WIB) | Aksi | Judul | ID | URL | privacyStatus | publishAt (WIB) | uploadStatus |\n"
    "|---|---|---|---|---|---|---|---|\n"
)


def catat(aksi, judul, vid, url, privasi, publish_at, upload_status, folder=""):
    sel = lambda s: str(s or "-").replace("|", "/").replace("\n", " ")
    sekarang = datetime.now(zona())
    baris = "| " + " | ".join(sel(x) for x in [
        sekarang.strftime("%Y-%m-%d %H:%M"), aksi, judul, vid, url,
        privasi, ke_lokal(publish_at) if publish_at else "-", upload_status]) + " |\n"
    baru = not os.path.exists(BERKAS_STATUS)
    with open(BERKAS_STATUS, "a", encoding="utf-8") as f:
        if baru:
            f.write(KEPALA_STATUS)
        f.write(baris)
    # Versi mesin, dibaca sesi Claude untuk memperbarui Kalender Shorts.
    with open(BERKAS_JSONL, "a", encoding="utf-8") as f:
        f.write(json.dumps({
            "waktu": sekarang.isoformat(timespec="seconds"), "aksi": aksi, "folder": folder,
            "judul": judul, "id": vid, "url": url, "privacyStatus": privasi, "publishAt": publish_at,
            "uploadStatus": upload_status, "run": os.environ.get("GITHUB_RUN_ID", ""),
        }, ensure_ascii=False) + "\n")


def id_terakhir(n):
    if not os.path.exists(BERKAS_STATUS):
        return []
    ids = []
    with open(BERKAS_STATUS, encoding="utf-8") as f:
        for baris in f:
            kol = [k.strip() for k in baris.strip().strip("|").split("|")]
            if len(kol) >= 4 and len(kol[3]) == 11 and kol[3] not in ids:
                ids.append(kol[3])
    return ids[-n:]


# ---------- membaca ukuran dan durasi MP4 tanpa ffprobe ----------

def _kotak(f, awal, akhir):
    pos = awal
    while pos + 8 <= akhir:
        f.seek(pos)
        kepala = f.read(8)
        if len(kepala) < 8:
            return
        ukuran, jenis = struct.unpack(">I4s", kepala)
        isi = pos + 8
        if ukuran == 1:
            ukuran = struct.unpack(">Q", f.read(8))[0]
            isi = pos + 16
        elif ukuran == 0:
            ukuran = akhir - pos
        if ukuran < 8:
            return
        yield jenis.decode("latin-1"), isi, pos + ukuran
        pos += ukuran


def info_mp4(jalur):
    """Kembalikan (lebar, tinggi, detik) dari trek video pertama."""
    besar = os.path.getsize(jalur)
    with open(jalur, "rb") as f:
        moov = next(((a, b) for j, a, b in _kotak(f, 0, besar) if j == "moov"), None)
        if not moov:
            raise Gagal("berkas bukan MP4 yang sah (tidak ada moov)")
        detik = None
        for j, a, b in _kotak(f, *moov):
            if j == "mvhd":
                f.seek(a)
                versi = f.read(1)[0]
                if versi == 1:
                    f.seek(a + 20)
                    skala, dur = struct.unpack(">IQ", f.read(12))
                else:
                    f.seek(a + 12)
                    skala, dur = struct.unpack(">II", f.read(8))
                detik = dur / skala if skala else None
        for j, a, b in _kotak(f, *moov):
            if j != "trak":
                continue
            lebar = tinggi = None
            jenis_trek = None
            for j2, a2, b2 in _kotak(f, a, b):
                if j2 == "tkhd":
                    f.seek(a2)
                    versi = f.read(1)[0]
                    f.seek(a2 + (88 if versi == 1 else 76))
                    w, h = struct.unpack(">II", f.read(8))
                    lebar, tinggi = w >> 16, h >> 16
                    f.seek(a2 + (52 if versi == 1 else 40))
                    m = struct.unpack(">9i", f.read(36))
                    if m[0] == 0 and m[1] != 0:  # diputar 90/270 derajat
                        lebar, tinggi = tinggi, lebar
                elif j2 == "mdia":
                    for j3, a3, b3 in _kotak(f, a2, b2):
                        if j3 == "hdlr":
                            f.seek(a3 + 8)
                            jenis_trek = f.read(4).decode("latin-1")
            if jenis_trek == "vide" and lebar:
                return lebar, tinggi, detik
    raise Gagal("tidak menemukan trek video di MP4")
