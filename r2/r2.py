"""Simpan video Kantong di Cloudflare R2, bucket privat (hanya pustaka standar Python).

Dijalankan oleh .github/workflows/r2.yml:

    python r2/r2.py cek                 # sambungan, izin tulis dan baca, isi bucket, pemakaian
    python r2/r2.py arsip               # salin video di arsip.tsv yang belum ada
    python r2/r2.py pakai               # tulis pemakaian.json
    python r2/r2.py periksa             # baca ulang semua video arsip dan cocokkan sha256-nya
    python r2/r2.py titip <branch>      # buka kiriman terenkripsi dari branch tertutup-r2-..., simpan, hapus branch-nya
    python r2/r2.py selesai <sha256>    # sesudah tayang: pindahkan titipan ke video-jadi

Dijalankan oleh sesi Claude, tanpa kunci R2:

    python r2/r2.py kirim <berkas> <kunci tujuan>                       # simpan ke R2 lewat jalur terenkripsi
    python r2/r2.py catat <nama.mp4> <commit> <jalur> <berkas lokal>    # tambah satu video final ke arsip.tsv

Kuncinya dibaca dari R2_ACCOUNT_ID, R2_ACCESS_KEY_ID, R2_SECRET_ACCESS_KEY dan tidak pernah dicetak.
Repo dan log Actions PUBLIK: skrip ini tidak mencetak link, dan untuk titipan dan isi kantong-horor hanya
mencetak jumlah, ukuran, dan awal sha256, bukan namanya.
"""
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
from datetime import datetime, timedelta, timezone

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
POLA_KUNCI = re.compile(r"(kantong-kiri|kantong-horor)/(video-jadi|menunggu-tayang|hasil-render|bahan)(/[A-Za-z0-9][A-Za-z0-9._-]*){1,4}")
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
    k = ("AWS4" + rahasia).encode()
    for b in (hari, "auto", "s3", "aws4_request"):
        k = hmac.new(k, b.encode(), hashlib.sha256).digest()
    ttd = hmac.new(k, teks.encode(), hashlib.sha256).hexdigest()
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


def daftar(awalan="", rinci=False):
    """[(kunci, ukuran)] semua objek dengan awalan ini, atau [(kunci, ukuran, waktu diunggah, md5)]."""
    hasil, lanjut = [], None
    while True:
        q = {"list-type": "2", "prefix": awalan, **({"continuation-token": lanjut} if lanjut else {})}
        akar = ET.fromstring(minta("GET", kueri=q)[1])
        ns = {"s": akar.tag[1:].split("}")[0]} if akar.tag.startswith("{") else {}
        p = "s:" if ns else ""
        hasil += [(c.find(p + "Key", ns).text, int(c.find(p + "Size", ns).text)) +
                  ((c.find(p + "LastModified", ns).text, c.find(p + "ETag", ns).text.strip('"')) if rinci else ()) for c in akar.findall(p + "Contents", ns)]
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


def salin(asal, tujuan):
    """Salin di dalam bucket, metadatanya ikut."""
    _, isi = minta("PUT", tujuan, kepala={"x-amz-copy-source": f"/{BUCKET}/" + urllib.parse.quote(asal, safe="/-_.~")})
    if b"<Error>" in isi:
        raise Gagal("R2 gagal menyalin")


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
    cocok = [k for d in ("kantong-kiri/menunggu-tayang/", "kantong-horor/menunggu-tayang/", "kantong-kiri/hasil-render/")
             for k, _ in daftar(d) if re.search(rf"--{sha[:16]}\.\w+$", k)]
    if not cocok:
        raise Gagal(f"video {sha[:12]} tidak ada di R2")
    return cocok[0]


def cari(sha):
    """Kunci video dengan sha256 ini, di mana pun letaknya: arsip, titipan, atau hasil render."""
    for b in baca_tsv("arsip.tsv", 5):
        if b[4] == sha and lihat("kantong-kiri/video-jadi/" + b[0]) is not None:
            return "kantong-kiri/video-jadi/" + b[0]
    return cari_titipan(sha)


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
    for f, n in pemakaian().items():
        print(f"  {f:32} {n / 1e6:9.1f} MB")


def belum_selesai():
    """Ukuran unggahan bertahap yang belum selesai. Ikut memakan tempat sampai R2 membuangnya sesudah 7 hari."""
    total = 0
    akar = ET.fromstring(minta("GET", kueri={"uploads": ""})[1])
    ns = akar.tag.split("}")[0] + "}" if akar.tag.startswith("{") else ""
    for u in akar.findall(ns + "Upload"):
        q = {"uploadId": u.findtext(ns + "UploadId")}
        b = ET.fromstring(minta("GET", u.findtext(ns + "Key"), kueri=q)[1])
        total += sum(int(x.findtext(ns + "Size") or 0) for x in b.findall(ns + "Part"))
    return total


def pemakaian():
    """{folder: byte}, tanpa nama berkas."""
    per = {}
    for k, n in daftar():
        b = k.split("/")
        f = "/".join(b[:2]) if b[0] in UTAMA and len(b) > 2 else b[0] if b[0] in UTAMA else "lainnya"
        per[f] = per.get(f, 0) + n
    per["unggahan-belum-selesai"] = belum_selesai()
    return dict(sorted(per.items()))


def cukup(tambahan):
    pakai = sum(pemakaian().values())
    if pakai + tambahan > REM:
        raise Gagal(f"rem pemakaian: terpakai {pakai / 1e9:.2f} GB, tambahan {tambahan / 1e9:.2f} GB, "
                    f"padahal batasnya {REM / 1e9:.0f} GB")


def pakai():
    """Tulis r2/pemakaian.json. Dipakai pantauan harian."""
    per = pemakaian()
    with open(os.path.join(AKAR, "r2", "pemakaian.json"), "w", encoding="utf-8") as f:
        json.dump({"waktu": datetime.now(timezone(timedelta(hours=7))).isoformat(timespec="seconds"),
                   "total_byte": sum(per.values()), "per_folder": per}, f, indent=1)
        f.write("\n")
    print(f"Terpakai {sum(per.values()) / 1e9:.2f} GB dari jatah gratis {BATAS_GRATIS / 1e9:.0f} GB")


def arsip():
    """Salin video di arsip.tsv yang belum ada di R2, kecuali yang memang sudah waktunya dihapus."""
    import rapikan
    baris = {b[4]: b for b in baca_tsv("arsip.tsv", 5)}
    tunggu = [(nama, baris[sha], tujuan) for apa, nama, sha, _, tujuan, _ in rapikan.rencana() if apa == "belum ada"]
    cukup(sum(int(b[3]) for _, b, _ in tunggu))
    gagal = 0
    for nama, (_, ref, jalur, ukuran, sha), tujuan in tunggu:
        try:
            if ref == "-":
                raise Gagal("tidak ada di R2, padahal asalnya dari R2")
            with tempfile.TemporaryDirectory() as t:
                b = os.path.join(t, "v.mp4")
                ambil_git(ref, jalur, b)
                if sha_berkas(b) != sha:
                    raise Gagal("yang diambil dari GitHub tidak cocok dengan arsip.tsv")
                simpan(b, tujuan, sha)
            print(f"  disalin, dibaca ulang, cocok   {nama}  {int(ukuran) / 1e6:.1f} MB", flush=True)
        except Gagal as e:
            gagal += 1
            print(f"  GAGAL   {nama}: {e}", flush=True)
    print(f"{len(tunggu) - gagal} video baru disalin, {gagal} gagal.")
    if gagal:
        raise Gagal("ada yang gagal, jalankan arsip lagi")


def periksa():
    """Unduh ulang semua video arsip yang ada di R2 dan cocokkan."""
    import rapikan
    salah = n = 0
    for apa, nama, sha, asal, _, _ in rapikan.rencana():
        if not asal or apa == "hapus render":
            continue
        n += 1
        try:
            baca_ulang(asal, sha)
        except Gagal as e:
            salah += 1
            print(f"  SALAH   {nama}: {e}", flush=True)
    if salah:
        raise Gagal(f"{salah} dari {n} video tidak cocok")
    print(f"Semua {n} video cocok.")


def sandi_isian():
    """Sandi sekali pakai dari isian workflow, dibaca dari berkas event supaya tidak ikut tercetak di log."""
    with open(os.environ["GITHUB_EVENT_PATH"], encoding="utf-8") as f:
        sandi = ((json.load(f).get("inputs") or {}).get("kunci") or "").strip()
    if len(sandi) < 32:
        raise Gagal("isian kunci kosong atau terlalu pendek")
    sembunyikan(sandi)
    return sandi


def enkripsi_ke_branch(kepala, berkas, sandi, cabang, alamat):
    """Push berkas terenkripsi, per 90 MB, ke branch yatim. Baris pertama isinya: kepala (JSON)."""
    with tempfile.TemporaryDirectory() as t:
        utuh, kerja = os.path.join(t, "utuh"), os.path.join(t, "git")
        with open(utuh, "wb") as keluar:
            enc = subprocess.Popen(["openssl", "enc", "-aes-256-cbc", "-pbkdf2", "-salt", "-pass", "env:SANDI"],
                                   stdin=subprocess.PIPE, stdout=keluar, env={**os.environ, "SANDI": sandi})
            enc.stdin.write(json.dumps(kepala).encode() + b"\n")
            with open(berkas, "rb") as f:
                shutil.copyfileobj(f, enc.stdin, 1 << 20)
            enc.stdin.close()
            if enc.wait():
                raise Gagal("openssl gagal mengenkripsi")
        os.mkdir(kerja)
        with open(utuh, "rb") as f:
            i = 0
            while blok := f.read(BAGIAN):
                with open(os.path.join(kerja, f"isi.enc.part-{i:03d}"), "wb") as o:
                    o.write(blok)
                i += 1
        os.remove(utuh)
        g = ["git", "-C", kerja, "-c", "user.name=Claude", "-c", "user.email=noreply@anthropic.com"]
        for p in (["init", "-q"], ["checkout", "-q", "--orphan", cabang], ["add", "."],
                  ["commit", "-q", "-m", "Kiriman sementara (terenkripsi)"], ["push", "-q", alamat, f"HEAD:refs/heads/{cabang}"]):
            if subprocess.run(g + p, capture_output=True).returncode:
                raise Gagal(f"git {p[0]} gagal")


def buka_dari_branch(cabang, sandi, keluar):
    """Kebalikan enkripsi_ke_branch: tulis berkasnya, kembalikan kepalanya sesudah sha256-nya cocok."""
    with tempfile.TemporaryDirectory() as t:
        enc, buka = os.path.join(t, "enc"), os.path.join(t, "isi")
        ambil_git(cabang, "isi.enc", enc)
        r = subprocess.run(["openssl", "enc", "-d", "-aes-256-cbc", "-pbkdf2", "-pass", "env:SANDI", "-in", enc, "-out", buka],
                           capture_output=True, env={**os.environ, "SANDI": sandi})
        if r.returncode:
            raise Gagal("kiriman tidak bisa dibuka, sandinya salah")
        with open(buka, "rb") as f, open(keluar, "wb") as o:
            try:
                kepala = json.loads(f.readline(4000))
                sha = kepala["sha256"]
            except (ValueError, KeyError, TypeError):
                raise Gagal("isi kiriman tidak dikenali")
            shutil.copyfileobj(f, o, 1 << 20)
    if sha_berkas(keluar) != sha:
        raise Gagal("isi kiriman berbeda dari sha256-nya")
    return kepala


def nama_branch(cabang):
    if not re.fullmatch(r"tertutup-r2-[0-9a-f]{12}", cabang or ""):
        raise Gagal("branch harus bernama tertutup-r2-<12 huruf>")
    return cabang


def buang(cabang):
    github(f"git/refs/heads/{nama_branch(cabang)}", metode="DELETE")
    print("Branch terenkripsinya sudah dihapus.")


def titip(cabang):
    nama_branch(cabang)
    with tempfile.TemporaryDirectory() as t:
        video = os.path.join(t, "video")
        kepala = buka_dari_branch(cabang, sandi_isian(), video)
        kunci, sha = kepala.get("kunci") or "", kepala["sha256"]
        if not POLA_KUNCI.fullmatch(kunci):
            raise Gagal("tujuan kiriman di luar susunan folder")
        if "/menunggu-tayang/" in kunci:
            kunci = kunci_titipan(kunci, sha)
        cukup(os.path.getsize(video))
        baru = simpan(video, kunci, sha)
        print(f"Kiriman {sha[:12]} ({os.path.getsize(video) / 1e6:.1f} MB) " +
              ("tersimpan dan dibaca ulang, cocok" if baru else "sudah ada sebelumnya"))
    buang(cabang)


def selesai(sha):
    asal = cari_titipan(sha)
    dasar, akhiran = os.path.splitext(asal.replace("/menunggu-tayang/", "/video-jadi/", 1))
    tujuan = dasar.rsplit("--", 1)[0] + akhiran
    ada = lihat(tujuan)
    if ada is not None and ada.get("x-amz-meta-sha256") != sha:
        raise Gagal("di video-jadi sudah ada berkas lain dengan nama itu, titipan tidak dipindahkan")
    if ada is None:
        salin(asal, tujuan)
    baca_ulang(tujuan, sha)
    minta("DELETE", asal)
    print(f"Titipan {sha[:12]} pindah ke video-jadi, isinya cocok.")


def gh(*a, **k):
    r = subprocess.run(["gh", "api", *a], capture_output=True, **k)
    if r.returncode:
        raise Gagal("gh gagal: " + r.stderr.decode("utf-8", "replace")[:200])
    return r.stdout


def jalankan_aksi(aksi, nama, sandi=""):
    """Jalankan r2.yml dari sesi Claude dan tunggu sampai berhasil."""
    awal = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    gh("-X", "POST", f"repos/{REPO}/actions/workflows/r2.yml/dispatches", "--input", "-",
       input=json.dumps({"ref": "main", "inputs": {"aksi": aksi, "nama": nama, "kunci": sandi}}).encode())
    for _ in range(100):
        time.sleep(5)
        for r in json.loads(gh(f"repos/{REPO}/actions/workflows/r2.yml/runs?per_page=5&created=%3E%3D{awal}"))["workflow_runs"]:
            if r["status"] != "completed":
                continue
            j = json.loads(gh(f"repos/{REPO}/actions/runs/{r['id']}/jobs"))["jobs"]
            log = gh(f"repos/{REPO}/actions/jobs/{j[0]['id']}/logs").decode("utf-8", "replace") if j else ""
            if nama in log:
                if r["conclusion"] != "success":
                    raise Gagal("run gagal: " + (re.findall(r"BERHENTI: (.+)", log) or [r["conclusion"]])[-1])
                return
    raise Gagal("run belum selesai dalam 8 menit, cek r2.yml")


def kirim(berkas, kunci):
    """Dari sesi Claude: simpan berkas ke R2 tanpa pernah terlihat di repo publik."""
    if not POLA_KUNCI.fullmatch(kunci):
        raise Gagal("tujuan harus seperti kantong-horor/menunggu-tayang/ep03.mp4 (lihat r2/README.md)")
    sha, sandi, cabang = sha_berkas(berkas), secrets.token_hex(32), "tertutup-r2-" + secrets.token_hex(6)
    enkripsi_ke_branch({"kunci": kunci, "sha256": sha}, berkas, sandi, cabang, f"https://github.com/{REPO}")
    jalankan_aksi("titip", cabang, sandi)
    print(f"Tersimpan di R2 dan cocok.\nsha256 {sha}")


def taruh_render(video, berkas):
    """Dipakai video-draf.yml: simpan hasil render privat di hasil-render/."""
    if not re.fullmatch(r"\d+", video):
        raise Gagal("nomor video salah")
    sha = sha_berkas(berkas)
    cukup(os.path.getsize(berkas))
    simpan(berkas, kunci_titipan(f"kantong-kiri/hasil-render/short-{video}.mp4", sha), sha)
    print(f"Tersimpan di R2, dibaca ulang, cocok: short-{video}, {os.path.getsize(berkas) / 1e6:.1f} MB")
    print(f"r2:{sha}:{os.path.getsize(berkas)}")


def taruh_bagian(run, nama, berkas):
    """Dipakai video-draf.yml: titip satu potongan render sampai semuanya digabung."""
    if not re.fullmatch(r"\d+", run) or not re.fullmatch(r"\d+-\d+", nama):
        raise Gagal("nama potongan salah")
    cukup(os.path.getsize(berkas))
    simpan(berkas, f"kantong-kiri/hasil-render/bagian/{run}/{nama}.mp4", sha_berkas(berkas), ganti=True)


def ambil_bagian(run, video, folder):
    for k, _ in daftar(f"kantong-kiri/hasil-render/bagian/{int(run)}/{int(video)}-"):
        minta("GET", k, simpan=os.path.join(folder, f"b-{k.rsplit('-', 1)[1]}"))


def buang_bagian(run, video):
    for k, _ in daftar(f"kantong-kiri/hasil-render/bagian/{int(run)}/{int(video)}-"):
        minta("DELETE", k)


def catat(nama, commit, jalur, berkas):
    """Tambah satu baris arsip.tsv. jalur = berkas mp4 di commit itu, tanpa .part-000.

    Untuk hasil render yang sudah ada di R2: catat <nama.mp4> r2 <sha256> <ukuran byte>.
    """
    if not re.fullmatch(r"(panjang/)?[a-z0-9][a-z0-9-]*\.mp4", nama) or not re.fullmatch(r"r2|[0-9a-f]{40}", commit):
        raise Gagal("nama harus seperti s46-topik.mp4, dan commit harus 40 huruf atau r2")
    if nama in [b[0] for b in baca_tsv("arsip.tsv", 5)]:
        raise Gagal(f"{nama} sudah ada di arsip.tsv")
    if commit == "r2":
        if not re.fullmatch(r"[0-9a-f]{64}", jalur) or not berkas.isdigit():
            raise Gagal("sha256 atau ukurannya salah")
        baris = [nama, "-", "-", berkas, jalur]
    else:
        baris = [nama, commit, jalur, str(os.path.getsize(berkas)), sha_berkas(berkas)]
    sha = baris[4]
    with open(os.path.join(AKAR, "r2", "arsip.tsv"), "a", encoding="utf-8") as f:
        f.write("\t".join(baris) + "\n")
    print(f"{nama} tercatat di r2/arsip.tsv, sha256 {sha}. Push ke main.")


def main():
    aksi = {"cek": cek, "arsip": arsip, "periksa": periksa, "titip": titip, "selesai": selesai, "kirim": kirim, "catat": catat, "buang": buang, "pakai": pakai,
            "ambil": ambil, "taruh-render": taruh_render, "taruh-bagian": taruh_bagian, "ambil-bagian": ambil_bagian,
            "buang-bagian": buang_bagian}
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
