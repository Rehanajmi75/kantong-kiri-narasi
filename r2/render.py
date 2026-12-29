"""Ambil hasil render video-draf.yml ke sesi Claude tanpa memperlihatkannya di repo publik (pustaka standar dan openssl).

Dijalankan sesi Claude:

    export KANTONG_AKUN=akun-1              # nama akun Claude ini, lihat scripts/akun.py
    python3 r2/render.py mulai 46 47        # buat kunci sekali pakai di mesin ini, lalu jalankan render
    python3 r2/render.py ambil 46 [folder]  # tunggu, buka, dan cocokkan: folder/video-46.mp4

Dijalankan video-draf.yml:

    python3 r2/render.py kunci <nomor> <video.mp4>   # KUNCI_PUBLIK, GITHUB_TOKEN
    python3 r2/render.py sapu                        # hapus salinan terkunci yang lebih tua dari 1 hari

Repo hanya pernah memuat salinan yang terkunci, di branch tertutup-render-<nomor>. Pembukanya (kunci privat) dibuat di mesin
sesi, disimpan di ~/.kantong-render/, dan tidak pernah dikirim ke mana pun. Kalau mesinnya hilang sebelum `ambil`,
jalankan `mulai` lagi. Video aslinya tetap di R2, hasil-render/.
"""
import base64
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r2 import BAGIAN, REPO, github, gh, sha_berkas  # noqa: E402
from yt_umum import Gagal, berhenti  # noqa: E402
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import akun  # noqa: E402

RUMAH = os.path.expanduser("~/.kantong-render")
OAEP = ["-pkeyopt", "rsa_padding_mode:oaep", "-pkeyopt", "rsa_oaep_md:sha256"]
AES = ["-aes-256-cbc", "-pbkdf2", "-iter", "200000"]


def openssl(*a, isi=None, env=None):
    r = subprocess.run(["openssl", *a], input=isi, capture_output=True, env={**os.environ, **(env or {})})
    if r.returncode:
        raise Gagal(f"openssl {a[0]} gagal")
    return r.stdout


def cabang(nomor):
    if not re.fullmatch(r"[0-9]{1,4}", nomor or ""):
        raise Gagal(f"nomor video salah: {nomor}")
    return f"tertutup-render-{nomor}"


def sidik(der):
    return hashlib.sha256(der).hexdigest()[:16]


def git(folder, *a):
    r = subprocess.run(["git", "-C", folder, "-c", "user.name=github-actions[bot]",
                        "-c", "user.email=41898283+github-actions[bot]@users.noreply.github.com", *a], capture_output=True)
    if r.returncode:
        raise Gagal(f"git {a[0]} gagal")
    return r.stdout


# ---------- Actions ----------

def kunci(nomor, video, alamat=None):
    der = base64.b64decode(os.environ["KUNCI_PUBLIK"], validate=True)
    b = cabang(nomor)
    alamat = alamat or f"https://x-access-token:{os.environ['GITHUB_TOKEN']}@github.com/{REPO}"
    with tempfile.TemporaryDirectory() as t:
        kerja, pub, utuh = os.path.join(t, "git"), os.path.join(t, "pub.der"), os.path.join(t, "utuh")
        os.mkdir(kerja)
        with open(pub, "wb") as f:
            f.write(der)
        sandi = os.urandom(32).hex()
        rahasia = openssl("pkeyutl", "-encrypt", "-pubin", "-keyform", "DER", "-inkey", pub, *OAEP, isi=sandi.encode())
        openssl("enc", *AES, "-salt", "-pass", "env:SANDI", "-in", video, "-out", utuh, env={"SANDI": sandi})
        with open(os.path.join(kerja, "info.json"), "w") as f:
            json.dump({"untuk": sidik(der), "sandi": base64.b64encode(rahasia).decode(), "sha256": sha_berkas(video),
                       "byte": os.path.getsize(video)}, f)
        with open(utuh, "rb") as f:
            i = 0
            while blok := f.read(BAGIAN):
                with open(os.path.join(kerja, f"isi.enc.part-{i:03d}"), "wb") as o:
                    o.write(blok)
                i += 1
        for p in (["init", "-q"], ["checkout", "-q", "--orphan", b], ["add", "."],
                  ["commit", "-q", "-m", "Salinan terkunci, terhapus sendiri"], ["push", "-qf", alamat, f"HEAD:refs/heads/{b}"]):
            git(kerja, *p)
    print(f"Salinan terkunci ada di {b}.")


def sapu(jam=24):
    """Hapus branch tertutup-render-<nomor> buatan workflow ini yang sudah lewat waktunya. Branch lain tidak disentuh."""
    for r in json.loads(github("git/matching-refs/heads/tertutup-render-")):
        nama = r["ref"].removeprefix("refs/heads/")
        if not re.fullmatch(r"tertutup-render-[0-9]{1,4}", nama):
            continue
        waktu = json.loads(github(f"git/commits/{r['object']['sha']}"))["committer"]["date"]
        umur = datetime.now(timezone.utc) - datetime.fromisoformat(waktu.replace("Z", "+00:00"))
        if umur.total_seconds() > jam * 3600:
            github(f"git/refs/heads/{nama}", metode="DELETE")
            print(f"{nama} dihapus.")


# ---------- sesi Claude ----------

def mulai(nomor):
    akun.wajib()  # dua akun Claude bergantian, lihat scripts/akun.py
    for n in nomor:
        cabang(n)
    os.makedirs(RUMAH, mode=0o700, exist_ok=True)
    pem = openssl("genpkey", "-algorithm", "RSA", "-pkeyopt", "rsa_keygen_bits:3072")
    der = openssl("pkey", "-pubout", "-outform", "DER", isi=pem)
    for n in nomor:
        with open(os.open(os.path.join(RUMAH, f"{n}.pem"), os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), "wb") as f:
            f.write(pem)
    gh("-X", "POST", f"repos/{REPO}/actions/workflows/video-draf.yml/dispatches", "--input", "-",
       input=json.dumps({"ref": "main", "inputs": {"video": " ".join(nomor), "mode": "render",
                                                   "kunci_publik": base64.b64encode(der).decode()}}).encode())
    print(f"Render {' '.join(nomor)} dijalankan. Lanjutkan dengan: python3 r2/render.py ambil {nomor[0]}")


def ambil(nomor, folder=".", tunggu=540, alamat=None):
    b, pem = cabang(nomor), os.path.join(RUMAH, f"{nomor}.pem")
    if not os.path.isfile(pem):
        raise Gagal(f"kunci untuk video {nomor} tidak ada di mesin ini, jalankan `mulai {nomor}` lagi")
    der = openssl("pkey", "-in", pem, "-pubout", "-outform", "DER")
    alamat = alamat or f"https://github.com/{REPO}"
    habis = time.time() + tunggu
    with tempfile.TemporaryDirectory() as t:
        git(t, "init", "-q")
        while True:
            try:
                git(t, "fetch", "-q", "--depth=1", alamat, b)
                info = json.loads(git(t, "show", "FETCH_HEAD:info.json"))
                if info["untuk"] == sidik(der):
                    break
            except Gagal:
                pass
            if time.time() > habis:
                raise Gagal(f"hasil render {nomor} belum ada. Cek run video-draf.yml, lalu jalankan `ambil {nomor}` lagi")
            time.sleep(15)
        git(t, "checkout", "-q", "FETCH_HEAD")
        utuh = os.path.join(t, "utuh")
        with open(utuh, "wb") as o:
            for p in sorted(x for x in os.listdir(t) if x.startswith("isi.enc.part-")):
                with open(os.path.join(t, p), "rb") as f:
                    shutil.copyfileobj(f, o, 1 << 20)
        sandi = openssl("pkeyutl", "-decrypt", "-inkey", pem, *OAEP, isi=base64.b64decode(info["sandi"])).decode()
        buka = os.path.join(t, "video")
        openssl("enc", "-d", *AES, "-pass", "env:SANDI", "-in", utuh, "-out", buka, env={"SANDI": sandi})
        if sha_berkas(buka) != info["sha256"]:
            raise Gagal("isi video berbeda dari sha256-nya")
        os.makedirs(folder, exist_ok=True)
        tujuan = os.path.join(folder, f"video-{nomor}.mp4")
        shutil.move(buka, tujuan)
    print(f"{tujuan} cocok. Untuk langkah berikutnya: r2:{info['sha256']}:{info['byte']}")


if __name__ == "__main__":
    try:
        a = sys.argv[1:]
        if a[:1] == ["mulai"] and len(a) > 1:
            mulai(a[1:])
        elif a[:1] == ["ambil"] and len(a) in (2, 3):
            ambil(*a[1:])
        elif a[:1] == ["kunci"] and len(a) == 3:
            kunci(*a[1:])
        elif a == ["sapu"]:
            sapu()
        else:
            berhenti(__doc__)
    except Gagal as e:
        berhenti(str(e))
