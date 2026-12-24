"""Simpan video Kantong di Cloudflare R2, bucket privat (hanya pustaka standar Python).

Dijalankan oleh .github/workflows/r2.yml:

    python r2/r2.py cek                 # sambungan, izin tulis dan baca, isi bucket, pemakaian
    python r2/r2.py arsip               # salin video di arsip.tsv dan bahan di bahan.tsv yang belum ada
    python r2/r2.py periksa             # baca ulang semua video arsip dan cocokkan sha256-nya
    python r2/r2.py titip <branch>      # buka kiriman terenkripsi dari branch tertutup-r2-..., simpan, hapus branch-nya
    python r2/r2.py selesai <sha256>    # sesudah tayang: pindahkan titipan ke video-jadi

Dijalankan oleh sesi Claude, tanpa kunci R2:

    python r2/r2.py kirim <berkas> <kunci tujuan>                       # kirim video rahasia lewat jalur terenkripsi
    python r2/r2.py catat <nama.mp4> <commit> <jalur> <berkas lokal>    # tambah satu video final ke arsip.tsv

Kuncinya dibaca dari R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY dan tidak pernah dicetak.
Repo dan log Actions PUBLIK: skrip ini tidak mencetak link, dan untuk titipan dan isi kantong-horor hanya
mencetak jumlah, ukuran, dan awal sha256, bukan namanya.
"""
import glob
import hashlib
import hmac
import http.client
import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(AKAR, "youtube"))
from yt_umum import Gagal, berhenti  # noqa: E402

REPO = "Rehanajmi75/kantong-kiri-narasi"
BUCKET = os.environ.get("R2_BUCKET") or "kantong-cerita"
UTAMA = ("kantong-kiri", "kantong-horor")  # dibuat Raihan, namanya jangan diubah
UA = "kantong-kiri-r2/1.0"
KOSONG = hashlib.sha256(b"").hexdigest()
BAGIAN = 90 * 1024 * 1024  # GitHub menolak berkas di atas 100 MB
BATAS_GRATIS = 10e9
REM = 9e9  # unggahan ditolak kalau hasilnya lewat ini
POLA_KUNCI = re.compile(r"(kantong-kiri|kantong-horor)/(video-jadi|menunggu-tayang|bahan)(/[A-Za-z0-9][A-Za-z0-9._-]*){1,4}")
TIPE = {".mp4": "video/mp4", ".mp3": "audio/mpeg", ".wav": "audio/wav", ".jpg": "image/jpeg", ".png": "image/png",
        ".txt": "text/plain; charset=utf-8", ".md": "text/markdown; charset=utf-8"}


# ---------- S3 ----------

def sembunyikan(nilai):
    if nilai and os.environ.get("GITHUB_ACTIONS") == "true":
        print(f"::add-mask::{nilai}", flush=True)


def akses():
    nilai = []
    for n in ("R2_ACCOUNT_ID", "R2_ACCESS_KEY_ID", "R2_SECRET_ACCESS_KEY"):
        v = (os.environ.get(n) or "").strip()
        if not v:
            raise Gagal(f"secret {n} kosong atau belum ada di Settings > Secrets and variables > Actions")
        sembunyikan(v)
        nilai.append(v)
    # Bentuknya saja yang dicek, supaya isian yang tertukar ketahuan tanpa mencetak isinya.
    for n, v, p in zip(("R2_ACCOUNT_ID", "R2_ACCESS_KEY_ID", "R2_SECRET_ACCESS_KEY"), nilai, (32, 32, 64)):
        if not re.fullmatch(r"[0-9a-f]{%d}" % p, v) and not os.environ.get("R2_ENDPOINT"):
            raise Gagal(f"bentuk {n} tidak seperti biasanya (seharusnya {p} huruf dan angka, isinya {len(v)} karakter). "
                        "Mungkin tertukar atau ada yang ikut tersalin")
    return nilai


def endpoint():
    if os.environ.get("R2_ENDPOINT"):  # hanya untuk uji di komputer sendiri
        return os.environ["R2_ENDPOINT"].rstrip("/")
    return f"https://{akses()[0]}.r2.cloudflarestorage.com"


def kunci_ttd(rahasia, hari):
    k = ("AWS4" + rahasia).encode()
    for b in (hari, "auto", "s3", "aws4_request"):
        k = hmac.new(k, b.encode(), hashlib.sha256).digest()
    return k


def link_sementara(metode, kunci, detik, kepala=None):
    """Link bertanda tangan yang berlaku sebentar. RAHASIA: jangan pernah dicetak tanpa enkripsi."""
    dasar = endpoint()
    _, id_kunci, rahasia = akses()
    waktu = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    h = {"host": urllib.parse.urlsplit(dasar).netloc, **(kepala or {})}
    nama, lingkup = ";".join(sorted(h)), f"{waktu[:8]}/auto/s3/aws4_request"
    jalur = f"/{BUCKET}/" + urllib.parse.quote(kunci, safe="/-_.~")
    q = {"X-Amz-Algorithm": "AWS4-HMAC-SHA256", "X-Amz-Credential": f"{id_kunci}/{lingkup}", "X-Amz-Date": waktu,
         "X-Amz-Expires": str(detik), "X-Amz-SignedHeaders": nama}
    q = "&".join(f"{k}={urllib.parse.quote(v, safe='-_.~')}" for k, v in sorted(q.items()))
    kanonik = "\n".join([metode, jalur, q, "".join(f"{k}:{h[k]}\n" for k in sorted(h)), nama, "UNSIGNED-PAYLOAD"])
    teks = "\n".join(["AWS4-HMAC-SHA256", waktu, lingkup, hashlib.sha256(kanonik.encode()).hexdigest()])
    ttd = hmac.new(kunci_ttd(rahasia, waktu[:8]), teks.encode(), hashlib.sha256).hexdigest()
    return f"{dasar}{jalur}?{q}&X-Amz-Signature={ttd}"


def tanda_tangan(metode, host, jalur, kueri, kepala, sidik, waktu):
    """AWS Signature V4 untuk satu permintaan. Kembalikan semua header yang harus dikirim."""
    _, id_kunci, rahasia = akses()
    hari = waktu[:8]
    h = {k.lower(): " ".join(str(v).split()) for k, v in kepala.items()}
    h.update({"host": host, "x-amz-date": waktu, "x-amz-content-sha256": sidik})
    nama = ";".join(sorted(h))
    kanonik = "\n".join([metode, jalur, kueri, "".join(f"{k}:{h[k]}\n" for k in sorted(h)), nama, sidik])
    lingkup = f"{hari}/auto/s3/aws4_request"
    teks = "\n".join(["AWS4-HMAC-SHA256", waktu, lingkup, hashlib.sha256(kanonik.encode()).hexdigest()])
    ttd = hmac.new(kunci_ttd(rahasia, hari), teks.encode(), hashlib.sha256).hexdigest()
    del h["host"]  # diisi sendiri oleh urllib, dengan nilai yang sama
    h["authorization"] = f"AWS4-HMAC-SHA256 Credential={id_kunci}/{lingkup}, SignedHeaders={nama}, Signature={ttd}"
    return h


ARTI = {
    "NoSuchBucket": f"bucket {BUCKET} tidak ditemukan di akun ini. Cek R2_ACCOUNT_ID dan nama bucket-nya",
    "InvalidAccessKeyId": "R2_ACCESS_KEY_ID tidak dikenal di akun ini",
    "SignatureDoesNotMatch": "R2_SECRET_ACCESS_KEY tidak cocok dengan R2_ACCESS_KEY_ID",
    "AccessDenied": f"token tidak punya izin untuk ini. Harus Object Read & Write dan mencakup bucket {BUCKET}",
    "Unauthorized": "R2 menolak kuncinya. Cek R2_ACCESS_KEY_ID dan R2_SECRET_ACCESS_KEY",
    "InvalidArgument": "R2 menolak bentuk permintaan atau kuncinya. Cek R2_ACCESS_KEY_ID",
}


class S3Gagal(Gagal):
    def __init__(self, pesan, http, kode):
        super().__init__(pesan)
        self.http, self.kode = http, kode


def minta(metode, kunci="", kueri=None, kepala=None, berkas=None, isi=b"", sidik=None, simpan=None):
    """Satu permintaan ke R2, diulang kalau jaringan atau servernya terganggu. Kembalikan (header, isi).

    berkas: jalur berkas yang dikirim. simpan: jalur tempat menaruh jawaban (isi lalu berisi sha256-nya).
    Galat hanya menyebut kode dari R2, tidak pernah alamat atau nama berkas.
    """
    dasar = endpoint()
    host = urllib.parse.urlsplit(dasar).netloc
    jalur = "/" + BUCKET + ("/" + urllib.parse.quote(kunci, safe="/-_.~") if kunci else "")
    q = "&".join(f"{urllib.parse.quote(k, safe='-_.~')}={urllib.parse.quote(str(v), safe='-_.~')}"
                 for k, v in sorted((kueri or {}).items()))
    sidik = sidik or (hashlib.sha256(isi).hexdigest() if isi else KOSONG)
    kepala = dict(kepala or {})
    if metode == "PUT":
        kepala["content-length"] = os.path.getsize(berkas) if berkas else len(isi)
    for coba in range(4):
        waktu = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
        h = tanda_tangan(metode, host, jalur, q, kepala, sidik, waktu)
        badan = open(berkas, "rb") if berkas else (isi if metode == "PUT" else None)
        try:
            req = urllib.request.Request(dasar + jalur + ("?" + q if q else ""), data=badan, method=metode,
                                         headers={**h, "user-agent": UA})
            with urllib.request.urlopen(req, timeout=300) as r:
                if not simpan:
                    return r.headers, r.read()
                s = hashlib.sha256()
                with open(simpan, "wb") as f:
                    while blok := r.read(1 << 20):
                        s.update(blok)
                        f.write(blok)
                if r.headers["content-length"] and os.path.getsize(simpan) != int(r.headers["content-length"]):
                    raise ConnectionError("unduhan terputus")
                return r.headers, s.hexdigest()
        except urllib.error.HTTPError as e:
            m = re.search(rb"<Code>(\w+)</Code>", e.read(4000))
            kode = m.group(1).decode() if m else ""
            if e.code < 500 and e.code != 429 or coba == 3:
                raise S3Gagal(ARTI.get(kode) or f"R2 menjawab HTTP {e.code} {kode}".strip(), e.code, kode)
        except (http.client.HTTPException, OSError) as e:  # termasuk URLError, waktu habis, dan putus di tengah
            if coba == 3:
                raise Gagal(f"jaringan ke R2 gagal ({type(getattr(e, 'reason', e)).__name__})")
        finally:
            if berkas:
                badan.close()
        time.sleep(2 ** coba * 2)


def lihat(kunci):
    """Header objek, atau None kalau belum ada."""
    try:
        return minta("HEAD", kunci)[0]
    except S3Gagal as e:
        if e.http == 404:
            return None
        raise


def daftar(awalan=""):
    """[(kunci, ukuran)] semua objek dengan awalan ini."""
    hasil, lanjut = [], None
    while True:
        q = {"list-type": "2", "prefix": awalan, **({"continuation-token": lanjut} if lanjut else {})}
        akar = ET.fromstring(minta("GET", kueri=q)[1])
        ns = {"s": akar.tag[1:].split("}")[0]} if akar.tag.startswith("{") else {}
        p = "s:" if ns else ""
        hasil += [(c.find(p + "Key", ns).text, int(c.find(p + "Size", ns).text)) for c in akar.findall(p + "Contents", ns)]
        if (akar.findtext(p + "IsTruncated", "false", ns)) != "true":
            return hasil
        lanjut = akar.findtext(p + "NextContinuationToken", None, ns)


def sha_berkas(jalur):
    s = hashlib.sha256()
    with open(jalur, "rb") as f:
        while blok := f.read(1 << 20):
            s.update(blok)
    return s.hexdigest()


def simpan(berkas, kunci, sha, ganti=False):
    """Unggah, lalu unduh lagi dan cocokkan. Tidak pernah menimpa isi lain, kecuali ganti=True. True = baru disalin."""
    ada = lihat(kunci)
    if ada is not None and ada.get("x-amz-meta-sha256") == sha and int(ada["content-length"]) == os.path.getsize(berkas):
        return False
    if ada is not None and not (ganti and ada.get("x-amz-meta-sha256")):
        raise Gagal("di tempat itu sudah ada berkas lain, tidak ditimpa")
    kepala = {"content-type": TIPE.get(os.path.splitext(kunci)[1], "application/octet-stream"), "x-amz-meta-sha256": sha}
    if ada is None:
        kepala["if-none-match"] = "*"
    try:
        minta("PUT", kunci, kepala=kepala, berkas=berkas, sidik=sha)
    except S3Gagal as e:
        # 412 bisa juga berarti percobaan sebelumnya sebenarnya masuk; dibaca ulang di bawah.
        if e.http != 412:
            raise
    baca_ulang(kunci, sha)
    return True


def baca_ulang(kunci, sha):
    with tempfile.TemporaryDirectory() as t:
        if minta("GET", kunci, simpan=os.path.join(t, "isi"))[1] != sha:
            raise Gagal("isi di R2 berbeda dari aslinya")


# ---------- titipan ----------

def kunci_titipan(kunci, sha):
    """Nama titipan diberi 16 huruf awal sha256, supaya bisa dicari tanpa menulis namanya di repo."""
    dasar, akhiran = os.path.splitext(kunci)
    return f"{dasar}--{sha[:16]}{akhiran}"


def cari_titipan(sha):
    if not re.fullmatch(r"[0-9a-f]{64}", sha or ""):
        raise Gagal("sha256 harus 64 huruf")
    cocok = [k for u in UTAMA for k, _ in daftar(f"{u}/menunggu-tayang/") if re.search(rf"--{sha[:16]}\.\w+$", k)]
    if len(cocok) != 1:
        raise Gagal(f"titipan {sha[:12]} " + ("ada lebih dari satu" if cocok else "tidak ada di menunggu-tayang"))
    return cocok[0]


def cari(sha):
    """Kunci video dengan sha256 ini: arsip yang tercatat di arsip.tsv, atau titipan."""
    arsip_ = ["kantong-kiri/video-jadi/" + b[0] for b in baca_tsv("arsip.tsv", 5) if b[4] == sha]
    return arsip_[0] if arsip_ and lihat(arsip_[0]) is not None else cari_titipan(sha)


def ambil(sha, berkas):
    """Dipakai alat lain di Actions: unduh video dan pastikan isinya."""
    if minta("GET", cari(sha), simpan=berkas)[1] != sha:
        raise Gagal("isi video di R2 berbeda dari sha256-nya")
    return berkas


# ---------- GitHub ----------

def github(jalur, terima="application/vnd.github+json", metode="GET"):
    kepala = {"Accept": terima, "User-Agent": UA}
    if os.environ.get("GITHUB_TOKEN"):
        kepala["Authorization"] = f"Bearer {os.environ['GITHUB_TOKEN']}"
    for coba in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(
                    f"https://api.github.com/repos/{REPO}/{jalur}", headers=kepala, method=metode), timeout=300) as r:
                return r.read()
        except (http.client.HTTPException, OSError) as e:
            if coba == 3 or isinstance(e, urllib.error.HTTPError) and e.code in (401, 404, 422):
                raise Gagal(f"GitHub gagal ({e})")
            time.sleep(5 * (coba + 1))


def ambil_git(ref, jalur, tujuan):
    """Tulis berkas di ref itu ke tujuan. Berkas besar disimpan sebagai <jalur>.part-000 dan seterusnya."""
    pohon = json.loads(github(f"git/trees/{ref}?recursive=1"))["tree"]
    bagian = sorted((x["path"], x["sha"]) for x in pohon if x["type"] == "blob"
                    and re.fullmatch(re.escape(jalur) + r"(\.part-\d+)?", x["path"]))
    if not bagian:
        raise Gagal(f"{jalur} tidak ada di {ref[:10]}")
    with open(tujuan, "wb") as f:
        for _, sha in bagian:
            f.write(github(f"git/blobs/{sha}", "application/vnd.github.raw"))


# ---------- aksi ----------

def baca_tsv(nama, kolom):
    with open(os.path.join(AKAR, "r2", nama), encoding="utf-8") as f:
        baris = [b.rstrip("\n").split("\t") for b in f if b.strip() and not b.startswith("#")]
    if any(len(b) != kolom for b in baris):
        raise Gagal(f"{nama}: tiap baris harus {kolom} kolom, dipisah tab")
    return baris


def cek():
    print(f"Bucket {BUCKET}")
    semua = daftar()
    print("OK: kunci diterima, bucket ketemu, isinya bisa dibaca")
    uji, isi = f"kantong-kiri/.cek-{secrets.token_hex(6)}.txt", b"cek sambungan"
    minta("PUT", uji, isi=isi, kepala={"content-type": "text/plain"})
    try:
        if minta("GET", uji)[1] != isi:
            raise Gagal("tulisan uji terbaca berbeda")
    finally:
        minta("DELETE", uji)
    print("OK: bisa menulis, membaca lagi, dan menghapus berkas ujinya sendiri")
    kelompok = {}
    for k, n in semua:
        g = "/".join(k.split("/")[:2]) if k.startswith(tuple(u + "/" for u in UTAMA)) and k.count("/") > 1 else (
            k.split("/")[0] + "/" if "/" in k else "(di luar folder)")
        a = kelompok.setdefault(g, [0, 0])
        a[0] += not k.endswith("/")
        a[1] += n
    for g, (n, b) in sorted(kelompok.items()):
        print(f"  {g:36} {n:4} berkas  {b / 1e6:9.1f} MB")
    total = sum(n for _, n in semua)
    print(f"Terpakai {total / 1e9:.2f} GB dari jatah gratis {BATAS_GRATIS / 1e9:.0f} GB")


def cukup(tambahan):
    pakai = sum(n for _, n in daftar())
    if pakai + tambahan > REM:
        raise Gagal(f"rem pemakaian: terpakai {pakai / 1e9:.2f} GB, tambahan {tambahan / 1e9:.2f} GB, "
                    f"padahal batasnya {REM / 1e9:.0f} GB")


def arsip():
    baris = baca_tsv("arsip.tsv", 5)
    ada = dict(daftar("kantong-kiri/video-jadi/"))
    cukup(sum(int(b[3]) for b in baris if "kantong-kiri/video-jadi/" + b[0] not in ada))
    baru, gagal = 0, []
    for nama, ref, jalur, ukuran, sha in baris:
        kunci = "kantong-kiri/video-jadi/" + nama
        try:
            h = lihat(kunci) if kunci in ada else None
            if h is not None and h.get("x-amz-meta-sha256") == sha and h["content-length"] == ukuran:
                print(f"  sudah ada   {nama}", flush=True)
                continue
            with tempfile.TemporaryDirectory() as t:
                b = os.path.join(t, "v.mp4")
                ambil_git(ref, jalur, b)
                if sha_berkas(b) != sha:
                    raise Gagal("yang diambil dari GitHub tidak cocok dengan arsip.tsv")
                simpan(b, kunci, sha)
            baru += 1
            print(f"  disalin, dibaca ulang, cocok   {nama}  {int(ukuran) / 1e6:.1f} MB", flush=True)
        except Gagal as e:
            gagal.append(nama)
            print(f"  GAGAL   {nama}: {e}", flush=True)
    print(f"Video: {baru} baru disalin, {len(baris) - baru - len(gagal)} sudah ada, {len(gagal)} gagal, dari {len(baris)}.")
    n = m = 0
    for pola, folder in baca_tsv("bahan.tsv", 2):
        for b in sorted(glob.glob(os.path.join(AKAR, pola))):
            try:
                n += simpan(b, f"kantong-kiri/bahan/{folder}/{os.path.basename(b)}", sha_berkas(b), ganti=True)
                m += 1
            except Gagal as e:
                gagal.append(b)
                print(f"  GAGAL   {os.path.relpath(b, AKAR)}: {e}", flush=True)
    print(f"Bahan: {m} berkas ada di R2, {n} di antaranya baru disalin.")
    if gagal:
        raise Gagal(f"{len(gagal)} berkas gagal, jalankan arsip lagi")


def periksa():
    baris = baca_tsv("arsip.tsv", 5)
    salah = 0
    for nama, _, _, _, sha in baris:
        try:
            baca_ulang("kantong-kiri/video-jadi/" + nama, sha)
            print(f"  cocok   {nama}", flush=True)
        except Gagal as e:
            salah += 1
            print(f"  SALAH   {nama}: {e}", flush=True)
    if salah:
        raise Gagal(f"{salah} dari {len(baris)} video tidak cocok")
    print(f"Semua {len(baris)} video cocok.")


def sandi_isian():
    """Sandi sekali pakai dari isian workflow, dibaca dari berkas event supaya tidak ikut tercetak di log."""
    with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as f:
        sandi = ((json.load(f).get("inputs") or {}).get("kunci") or "").strip()
    if len(sandi) < 32:
        raise Gagal("isian kunci kosong atau terlalu pendek")
    sembunyikan(sandi)
    return sandi


def sandikan(isi, sandi, buka=False):
    r = subprocess.run(["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-a", "-A", *(["-d"] if buka else ["-salt"]),
                        "-pass", "env:SANDI"], input=isi, capture_output=True, env={**os.environ, "SANDI": sandi})
    if r.returncode:
        raise Gagal("tidak bisa dibuka, sandinya salah" if buka else "openssl gagal")
    return r.stdout


def tiket(permintaan):
    """Buat link sementara untuk sesi Claude. Permintaan dan jawabannya terenkripsi, karena log ini publik."""
    sandi = sandi_isian()
    m = json.loads(sandikan(permintaan.encode(), sandi, buka=True))
    if m["metode"] == "GET":
        kunci = cari(m["sha256"]) if m.get("sha256") else m["kunci"]
        h = lihat(kunci) if kunci.startswith(tuple(u + "/" for u in UTAMA)) else None
        if h is None:
            raise Gagal("yang diminta tidak ada di R2")
        jawab = {"link": link_sementara("GET", kunci, 1800), "sha256": h.get("x-amz-meta-sha256"), "kunci": kunci}
    elif m["metode"] == "PUT":
        if not POLA_KUNCI.fullmatch(m["kunci"]) or not re.fullmatch(r"[0-9a-f]{64}", m["sha256"]):
            raise Gagal("tujuan di luar susunan folder")
        cukup(int(m["ukuran"]))
        kepala = {"content-length": str(int(m["ukuran"])), "if-none-match": "*", "x-amz-meta-sha256": m["sha256"],
                  "content-type": TIPE.get(os.path.splitext(m["kunci"])[1], "application/octet-stream")}
        jawab = {"link": link_sementara("PUT", m["kunci"], 1800, kepala), "kepala": kepala}
    else:
        raise Gagal("permintaan tidak dikenali")
    print("TIKET " + sandikan(json.dumps(jawab).encode(), sandi).decode())


def titip(cabang):
    if not re.fullmatch(r"tertutup-r2-[0-9a-f]{12}", cabang or ""):
        raise Gagal("branch harus bernama tertutup-r2-<12 huruf>")
    sandi = sandi_isian()
    with tempfile.TemporaryDirectory() as t:
        enc, buka, video = (os.path.join(t, n) for n in ("isi.enc", "isi", "video"))
        ambil_git(cabang, "isi.enc", enc)
        r = subprocess.run(["openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-pass", "stdin", "-in", enc, "-out", buka],
                           input=sandi.encode(), capture_output=True)
        if r.returncode:
            raise Gagal("kiriman tidak bisa dibuka, kuncinya salah")
        with open(buka, "rb") as f, open(video, "wb") as o:
            try:
                kepala = json.loads(f.readline(4000))
                kunci, sha = kepala["kunci"], kepala["sha256"]
            except (ValueError, KeyError, TypeError):
                raise Gagal("isi kiriman tidak dikenali")
            shutil.copyfileobj(f, o, 1 << 20)
        if not POLA_KUNCI.fullmatch(kunci):
            raise Gagal("tujuan kiriman di luar susunan folder")
        if sha_berkas(video) != sha:
            raise Gagal("isi kiriman berbeda dari sha256-nya")
        if "/menunggu-tayang/" in kunci:
            kunci = kunci_titipan(kunci, sha)
        cukup(os.path.getsize(video))
        baru = simpan(video, kunci, sha)
        print(f"Kiriman {sha[:12]} ({os.path.getsize(video) / 1e6:.1f} MB) " +
              ("tersimpan dan dibaca ulang, cocok" if baru else "sudah ada sebelumnya"))
    github(f"git/refs/heads/{cabang}", metode="DELETE")
    print("Branch terenkripsinya sudah dihapus.")


def selesai(sha):
    asal = cari_titipan(sha)
    dasar, akhiran = os.path.splitext(asal.replace("/menunggu-tayang/", "/video-jadi/", 1))
    tujuan = dasar.rsplit("--", 1)[0] + akhiran
    ada = lihat(tujuan)
    if ada is not None and ada.get("x-amz-meta-sha256") != sha:
        raise Gagal("di video-jadi sudah ada berkas lain dengan nama itu, titipan tidak dipindahkan")
    if ada is None:
        _, isi = minta("PUT", tujuan, kepala={"x-amz-copy-source": f"/{BUCKET}/" + urllib.parse.quote(asal, safe="/-_.~")})
        if b"<Error>" in isi:
            raise Gagal("R2 gagal menyalin titipan")
    baca_ulang(tujuan, sha)
    minta("DELETE", asal)
    print(f"Titipan {sha[:12]} pindah ke video-jadi, isinya cocok.")


def kirim(berkas, kunci):
    """Enkripsi berkas, push ke branch sementara, lalu jalankan aksi titip. Kunci enkripsinya tidak ditulis di mana pun."""
    if not POLA_KUNCI.fullmatch(kunci):
        raise Gagal("tujuan harus seperti kantong-horor/menunggu-tayang/ep03.mp4 (lihat r2/README.md)")
    sha, sandi = sha_berkas(berkas), secrets.token_hex(32)
    cabang = "tertutup-r2-" + secrets.token_hex(6)
    with tempfile.TemporaryDirectory() as t:
        enc = subprocess.Popen(["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-salt", "-pass", "env:SANDI"],
                               stdin=subprocess.PIPE, stdout=open(os.path.join(t, "utuh"), "wb"),
                               env={**os.environ, "SANDI": sandi})
        enc.stdin.write(json.dumps({"kunci": kunci, "sha256": sha}).encode() + b"\n")
        with open(berkas, "rb") as f:
            shutil.copyfileobj(f, enc.stdin, 1 << 20)
        enc.stdin.close()
        if enc.wait():
            raise Gagal("openssl gagal mengenkripsi")
        kerja = os.path.join(t, "git")
        os.mkdir(kerja)
        with open(os.path.join(t, "utuh"), "rb") as f:
            i = 0
            while blok := f.read(BAGIAN):
                with open(os.path.join(kerja, f"isi.enc.part-{i:03d}"), "wb") as o:
                    o.write(blok)
                i += 1
        g = ["git", "-C", kerja, "-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com"]
        for p in (["init", "-q"], ["checkout", "-q", "--orphan", cabang], ["add", "."],
                  ["commit", "-q", "-m", "Kiriman sementara (terenkripsi)"],
                  ["push", "-q", f"https://github.com/{REPO}", f"HEAD:refs/heads/{cabang}"]):
            subprocess.run(g + p, check=True)
    isi = json.dumps({"ref": "main", "inputs": {"aksi": "titip", "nama": cabang, "kunci": sandi}})
    subprocess.run(["gh", "api", "-X", "POST", f"repos/{REPO}/actions/workflows/r2.yml/dispatches", "--input", "-"],
                   input=isi.encode(), check=True)
    print(f"Terkirim: branch {cabang}, aksi titip dijalankan. Cek run terbaru r2.yml.\nsha256 {sha}")


def jalankan_aksi(aksi, nama, sandi):
    """Jalankan r2.yml dari sesi Claude, tunggu selesai, kembalikan log-nya."""
    awal = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    gh = lambda *a, **k: subprocess.run(["gh", "api", *a], check=True, capture_output=True, **k).stdout
    gh("-X", "POST", f"repos/{REPO}/actions/workflows/r2.yml/dispatches", "--input", "-",
       input=json.dumps({"ref": "main", "inputs": {"aksi": aksi, "nama": nama, "kunci": sandi}}).encode())
    for _ in range(90):
        time.sleep(5)
        for r in json.loads(gh(f"repos/{REPO}/actions/workflows/r2.yml/runs?per_page=5&created=%3E%3D{awal}"))["workflow_runs"]:
            j = json.loads(gh(f"repos/{REPO}/actions/runs/{r['id']}/jobs"))["jobs"] if r["status"] == "completed" else []
            if j:
                log = gh(f"repos/{REPO}/actions/jobs/{j[0]['id']}/logs").decode("utf-8", "replace")
                if nama in log:
                    if r["conclusion"] != "success":
                        raise Gagal("run gagal: " + (re.findall(r"BERHENTI: (.+)", log) or [r["conclusion"]])[-1])
                    return log
    raise Gagal("run tidak selesai dalam 8 menit")


def minta_tiket(**m):
    sandi = secrets.token_hex(32)
    log = jalankan_aksi("tiket", sandikan(json.dumps(m).encode(), sandi).decode(), sandi)
    return json.loads(sandikan(re.search(r"TIKET (\S+)", log).group(1).encode(), sandi, buka=True))


def unduh(apa, berkas):
    """Dari sesi Claude: ambil video dari R2. apa = sha256 atau kunci lengkapnya."""
    t = minta_tiket(metode="GET", **({"sha256": apa} if re.fullmatch(r"[0-9a-f]{64}", apa) else {"kunci": apa}))
    try:
        with urllib.request.urlopen(t["link"], timeout=300) as r, open(berkas, "wb") as f:
            shutil.copyfileobj(r, f, 1 << 20)
    except urllib.error.HTTPError as e:
        raise Gagal(f"R2 menjawab HTTP {e.code}")
    except (http.client.HTTPException, OSError) as e:
        raise Gagal(f"R2 tidak terjangkau dari sini ({getattr(e, 'reason', type(e).__name__)})")
    if t["sha256"] and sha_berkas(berkas) != t["sha256"]:
        raise Gagal("isi yang terunduh berbeda")
    print(f"Terunduh: {berkas}, {os.path.getsize(berkas) / 1e6:.1f} MB, sha256 {sha_berkas(berkas)}")


def catat(nama, commit, jalur, berkas):
    """Tambah satu baris arsip.tsv. jalur = berkas mp4 di commit itu, tanpa .part-000."""
    if not re.fullmatch(r"(panjang/)?[a-z0-9][a-z0-9-]*\.mp4", nama) or not re.fullmatch(r"[0-9a-f]{40}", commit):
        raise Gagal("nama harus seperti s46-topik.mp4, dan commit harus 40 huruf")
    if nama in [b[0] for b in baca_tsv("arsip.tsv", 5)]:
        raise Gagal(f"{nama} sudah ada di arsip.tsv")
    sha = sha_berkas(berkas)
    with open(os.path.join(AKAR, "r2", "arsip.tsv"), "a", encoding="utf-8") as f:
        f.write("\t".join([nama, commit, jalur, str(os.path.getsize(berkas)), sha]) + "\n")
    print(f"{nama} tercatat. Push, lalu jalankan r2.yml aksi=arsip.\nsha256 {sha}")


def main():
    aksi = {"cek": cek, "arsip": arsip, "periksa": periksa, "titip": titip, "selesai": selesai, "kirim": kirim, "catat": catat, "tiket": tiket,
            "unduh": unduh}
    arg = [a for a in sys.argv[1:] if a]
    if not arg or arg[0] not in aksi:
        berhenti("aksi: " + ", ".join(aksi))
    try:
        aksi[arg[0]](*arg[1:])
    except TypeError:
        berhenti(f"isian untuk {arg[0]} kurang atau berlebih")
    except (ValueError, KeyError):
        berhenti("isian tidak dikenali")
    except Gagal as e:
        berhenti(str(e))


if __name__ == "__main__":
    main()
