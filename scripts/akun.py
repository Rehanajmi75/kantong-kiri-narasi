"""Penanda akun Claude yang sedang memegang kerja Kantong.

    python3 scripts/akun.py                 # siapa yang aktif
    python3 scripts/akun.py cek akun-1      # keluar 0 kalau akun-1 yang aktif, 3 kalau bukan
    python3 scripts/akun.py ambil akun-1    # pindahkan giliran ke akun-1, langsung push ke main
    export KANTONG_AKUN=akun-1              # dibaca r2/render.py mulai dan youtube/kirim_batch.py, yang menolak kalau bukan gilirannya

Dua akun Claude dipakai bergantian, dan hanya satu yang bekerja pada satu waktu. Penandanya akun-aktif.json di main.
Selalu dibaca dari GitHub, bukan dari salinan lokal, karena akun satunya bisa mengubahnya kapan saja.
Giliran diambil oleh akun yang mau mulai, atas pesan Raihan di akun itu. Akun yang ditinggalkan tidak perlu melakukan
apa pun, jadi tetap aman walau kuotanya habis mendadak. Berkas ini publik: isinya hanya nama akun dan jam.
"""
import json
import os
import subprocess
import sys
from datetime import datetime, timedelta, timezone

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BERKAS = "akun-aktif.json"
AKUN = ("akun-1", "akun-2")


def git(*a):
    r = subprocess.run(["git", "-C", AKAR, *a], capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(f"git {a[0]} gagal: {r.stderr.strip()[-300:]}")
    return r.stdout


def baca():
    git("fetch", "-q", "origin", "main")
    d = json.loads(git("show", f"FETCH_HEAD:{BERKAS}"))
    if d.get("aktif") not in AKUN:
        raise RuntimeError(f"isi {BERKAS} tidak dikenal")
    return d


def ambil(akun):
    for _ in range(4):
        d = baca()
        if d["aktif"] == akun:
            return d, False
        if git("status", "--porcelain", "--untracked-files=no").strip():
            raise RuntimeError("ada perubahan yang belum di-commit. Commit dulu, atau pakai klon baru")
        git("pull", "-q", "--rebase", "origin", "main")
        baru = {"aktif": akun, "sejak": datetime.now(timezone(timedelta(hours=7))).isoformat(timespec="minutes"), "sebelumnya": d["aktif"]}
        with open(os.path.join(AKAR, BERKAS), "w", encoding="utf-8") as f:
            json.dump(baru, f, indent=1)
            f.write("\n")
        git("commit", "-qm", f"Giliran kerja: {akun} [skip ci]", "--", BERKAS)
        try:
            git("push", "-q", "origin", "HEAD:main")
            return baca(), True
        except RuntimeError:
            git("reset", "-q", "--hard", "HEAD~1")  # keduluan push lain, ulangi dari versi terbaru
    raise RuntimeError("push ditolak empat kali. Giliran BELUM berpindah")


def wajib():
    """Dipanggil alat yang memulai render atau unggahan dari sesi Claude. Berhenti kalau bukan giliran akun ini."""
    if os.environ.get("GITHUB_ACTIONS"):
        return
    akun = os.environ.get("KANTONG_AKUN", "")
    if akun not in AKUN:
        sys.exit("BERHENTI: isi dulu nama akun Claude ini, misalnya: export KANTONG_AKUN=akun-2. "
                 "Namanya ada di memori channel. Kalau tidak tahu, tanya Raihan, jangan menebak.")
    try:
        d = baca()
    except (RuntimeError, ValueError) as e:
        sys.exit(f"BERHENTI: giliran tidak bisa dicek ({e})")
    if d["aktif"] != akun:
        sys.exit(f"BERHENTI: yang aktif {d['aktif']} sejak {d['sejak']}, bukan {akun}. Tidak ada yang dijalankan.")


def main(a):
    if a and (len(a) != 2 or a[0] not in ("cek", "ambil") or a[1] not in AKUN):
        print(__doc__)
        return 2
    if a[:1] == ["ambil"]:
        d, pindah = ambil(a[1])
        print(f"{'Giliran pindah ke' if pindah else 'Giliran memang sudah di'} {d['aktif']}, sejak {d['sejak']}.")
        return 0
    d = baca()
    print(f"Yang aktif: {d['aktif']}, sejak {d['sejak']}.")
    if a and d["aktif"] != a[1]:
        print(f"{a[1]} BUKAN giliran. Berhenti: jangan membuat suara, render, unggah, jadwal, atau push.")
        return 3
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except (RuntimeError, ValueError) as e:
        print(f"GAGAL: {e}. Anggap bukan giliranmu sampai jelas.")
        sys.exit(1)
