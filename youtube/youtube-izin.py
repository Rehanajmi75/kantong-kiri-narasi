"""Izin OAuth sekali jalan untuk channel Kantong Kiri. Jalankan di PC, bukan di Actions.

    python youtube/youtube-izin.py              # buka browser, simpan refresh token
    python youtube/youtube-izin.py --ke-github  # sekalian isi secret GitHub lewat gh

Butuh rahasia/youtube-client.json (klien OAuth jenis "Desktop app").
Hanya refresh token yang disimpan, ke rahasia/youtube-token.json.
Token dan client secret tidak pernah dicetak.
"""
import argparse
import base64
import hashlib
import http.server
import json
import os
import secrets
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import webbrowser

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yt_umum as yt  # noqa: E402

SCOPE = "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube"
REPO = "Rehanajmi75/kantong-kiri-narasi"
ENV = "youtube-unggah"


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--ke-github", action="store_true",
                   help=f"isi secret YOUTUBE_CLIENT_JSON dan YOUTUBE_TOKEN_JSON di environment {ENV} lewat gh")
    a = p.parse_args()
    if os.environ.get("GITHUB_ACTIONS") == "true":
        yt.berhenti("skrip ini dijalankan di PC, bukan di GitHub Actions.")
    try:
        klien = yt.baca_klien() if os.path.exists(yt.BERKAS_KLIEN) else None
        if not klien:
            yt.berhenti(f"simpan dulu JSON klien Desktop app sebagai {os.path.relpath(yt.BERKAS_KLIEN)}")
        refresh, akses = izin(klien)
        os.makedirs(yt.FOLDER_RAHASIA, exist_ok=True)
        with open(yt.BERKAS_TOKEN, "w", encoding="utf-8") as f:
            json.dump({"refresh_token": refresh}, f)
        try:
            os.chmod(yt.BERKAS_TOKEN, 0o600)
        except OSError:
            pass
        print(f"Refresh token disimpan di {os.path.relpath(yt.BERKAS_TOKEN)} (isinya tidak ditampilkan).")
        ch = yt.panggil("GET", f"{yt.API}/channels", akses, params={"part": "snippet", "mine": "true"})
        for item in ch.get("items", []):
            print(f"Channel yang diberi izin: {item['snippet']['title']} ({item['id']})")
        if not ch.get("items"):
            print("Peringatan: akun ini tidak punya channel. Ulangi dan pilih channel Kantong Kiri.")
        if a.ke_github:
            ke_github()
    except yt.Gagal as e:
        yt.berhenti(str(e))


def izin(klien):
    verifier = secrets.token_urlsafe(64)[:96]
    challenge = base64.urlsafe_b64encode(hashlib.sha256(verifier.encode()).digest()).rstrip(b"=").decode()
    state = secrets.token_urlsafe(24)
    hasil = {}

    class Penangkap(http.server.BaseHTTPRequestHandler):
        def do_GET(self):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            if "state" in q or "error" in q:
                hasil.update({k: v[0] for k, v in q.items()})
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            self.wfile.write("<p>Izin diterima. Jendela ini boleh ditutup dan kembali ke terminal.</p>".encode())

        def log_message(self, *args):  # jangan cetak URL yang berisi kode
            pass

    server = http.server.HTTPServer(("127.0.0.1", 0), Penangkap)
    redirect = f"http://127.0.0.1:{server.server_address[1]}"
    url = klien["auth_uri"] + "?" + urllib.parse.urlencode({
        "client_id": klien["client_id"],
        "redirect_uri": redirect,
        "response_type": "code",
        "scope": SCOPE,
        "access_type": "offline",
        "prompt": "consent",
        "state": state,
        "code_challenge": challenge,
        "code_challenge_method": "S256",
    })
    print("Browser akan terbuka. Masuk dengan akun pemilik channel, lalu pilih channel Kantong Kiri.")
    print("Kalau browser tidak terbuka, salin alamat ini ke browser:\n" + url + "\n")
    webbrowser.open(url)
    server.timeout = 30
    batas = time.time() + 600
    while "state" not in hasil and "error" not in hasil and time.time() < batas:
        server.handle_request()
    server.server_close()
    if not hasil:
        raise yt.Gagal("tidak ada jawaban dari browser dalam 10 menit, jalankan lagi")
    if "error" in hasil:
        raise yt.Gagal(f"izin ditolak: {hasil['error']}")
    if hasil.get("state") != state:
        raise yt.Gagal("state tidak cocok, izin dibatalkan demi keamanan")
    badan = urllib.parse.urlencode({
        "code": hasil["code"],
        "client_id": klien["client_id"],
        "client_secret": klien["client_secret"],
        "redirect_uri": redirect,
        "grant_type": "authorization_code",
        "code_verifier": verifier,
    }).encode()
    req = urllib.request.Request(klien["token_uri"], data=badan, method="POST",
                                 headers={"Content-Type": "application/x-www-form-urlencoded"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            token = json.load(r)
    except urllib.error.HTTPError as e:
        raise yt.Gagal(f"gagal menukar kode izin ({yt.pesan_galat(e)})")
    if not token.get("refresh_token"):
        raise yt.Gagal("Google tidak memberi refresh token. Cabut akses aplikasi di "
                       "myaccount.google.com/permissions lalu ulangi.")
    diberi = set(token.get("scope", "").split())
    kurang = set(SCOPE.split()) - diberi
    if kurang:
        raise yt.Gagal("izin yang dicentang kurang: " + ", ".join(sorted(kurang)) + ". Ulangi dan centang semua.")
    return token["refresh_token"], token["access_token"]


def ke_github():
    gh = shutil.which("gh")
    if not gh:
        print("gh belum terpasang. Isi secret lewat halaman GitHub (lihat youtube/README.md).")
        return
    for nama, berkas in (("YOUTUBE_CLIENT_JSON", yt.BERKAS_KLIEN), ("YOUTUBE_TOKEN_JSON", yt.BERKAS_TOKEN)):
        with open(berkas, "rb") as f:
            isi = f.read()
        r = subprocess.run([gh, "secret", "set", nama, "--env", ENV, "--repo", REPO],
                           input=isi, capture_output=True)
        print(f"Secret {nama}: " + ("tersimpan" if r.returncode == 0 else "gagal, isi lewat halaman GitHub"))


if __name__ == "__main__":
    main()
