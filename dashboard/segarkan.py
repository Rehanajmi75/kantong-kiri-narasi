"""Mengambil status terbaru dan menyusun jadwal.json. Tidak mengubah YouTube, TikTok, atau dashboard.

    python3 -I dashboard/segarkan.py <folder kerja kosong> [--tiktok]

Perlu: gh dengan akses ke repo (add_repo access=push). --tiktok juga menjalankan aksi=status, yang
hanya membaca Buffer dan bisa menambah catatan di tiktok/status-tiktok.jsonl.
Hasil: <folder kerja>/jadwal.json. Keluar dengan kode 1 kalau sumber tidak terbaca; jangan unggah apa pun kalau begitu.
"""
import json, os, re, subprocess, sys, time

REPO = "Rehanajmi75/kantong-kiri-narasi"
sini = os.path.dirname(os.path.abspath(__file__))
kerja = os.path.abspath(sys.argv[1])
os.makedirs(kerja, exist_ok=True)


def gh(*a):
    r = subprocess.run(["gh", "api", *a], capture_output=True, text=True)
    if r.returncode:
        sys.exit("BERHENTI: gh gagal: " + (r.stderr or r.stdout)[:300])
    return r.stdout


def runs(wf, n=10):
    return json.loads(gh(f"repos/{REPO}/actions/workflows/{wf}/runs?per_page={n}"))["workflow_runs"]


def log(run, job):
    for j in json.loads(gh(f"repos/{REPO}/actions/runs/{run}/jobs"))["jobs"]:
        if j["name"] == job:
            return gh(f"repos/{REPO}/actions/jobs/{j['id']}/logs")
    return ""


def jalankan(wf, **input_):
    """Dispatch lalu tunggu. Kalau sudah ada run lain yang berjalan, tunggu dulu supaya tidak membatalkannya."""
    for _ in range(18):
        r = runs(wf)
        if all(x["status"] == "completed" for x in r):
            break
        time.sleep(10)
    else:
        return None
    lama = max(x["id"] for x in r)
    gh("-X", "POST", f"repos/{REPO}/actions/workflows/{wf}/dispatches", "-f", "ref=main", *sum((["-f", f"inputs[{k}]={v}"] for k, v in input_.items()), []))
    for _ in range(30):
        time.sleep(8)
        baru = [x for x in runs(wf) if x["id"] > lama]
        if baru and min(baru, key=lambda x: x["id"])["status"] == "completed":
            x = min(baru, key=lambda x: x["id"])
            return x["id"] if x["conclusion"] == "success" else None
    return None


yt = jalankan("youtube.yml", aksi="daftar", video_id="semua", hapus_cabang="false")
if not yt:
    sys.exit("BERHENTI: daftar video YouTube tidak terbaca")
open(f"{kerja}/youtube.log", "w").write(log(yt, "tulis"))
if "--tiktok" in sys.argv and not jalankan("tiktok.yml", aksi="status"):
    print("Catatan: status TikTok baru tidak terbaca, memakai pembacaan terakhir")

pola = re.compile(r"Z [\w-]+: (sent|scheduled|sending|error|tidak ada di Buffer), ")
tt = []
for x in runs("tiktok.yml"):
    if x["status"] == "completed":
        isi = log(x["id"], "tiktok")
        if pola.search(isi):
            open(f"{kerja}/tiktok.log", "w").write(isi)
            tt = [f"{kerja}/tiktok.log"]
            break

repo = f"{kerja}/repo"
if os.path.isdir(repo):
    subprocess.run(["git", "-C", repo, "pull", "-q", "--rebase", "origin", "main"], check=True)
else:
    subprocess.run(["git", "clone", "-q", "--depth", "1", f"https://github.com/{REPO}", repo], check=True)
subprocess.run([sys.executable, "-I", f"{sini}/jadwal.py", repo, f"{kerja}/youtube.log", f"{kerja}/jadwal.json", *tt], check=True)

baru = {(h["platform"], h["waktu"], h["video"]): h for h in json.load(open(f"{kerja}/jadwal.json"))["rows"]}
try:
    lama = {(h["platform"], h["waktu"], h["video"]): h for h in json.load(open(f"{sini}/jadwal.json"))["rows"]}
except FileNotFoundError:
    lama = {}
for k in sorted(set(baru) | set(lama), key=lambda k: (k[1], k[0])):
    a, b = lama.get(k), baru.get(k)
    if not a or not b or (a["status"], a["video"]) != (b["status"], b["video"]):
        print("BERUBAH", k[1], k[0], a and f"{a['video']} {a['status']}", "->", b and f"{b['video']} {b['status']}")

from datetime import datetime, timedelta, timezone
batas = (datetime.now(timezone.utc) + timedelta(hours=7) - timedelta(minutes=5)).strftime("%Y-%m-%d %H:%M")
telat = [h for h in baru.values() if h["status"] == "Terjadwal" and h["waktu"] <= batas]
for h in telat:
    print("BELUM TAYANG", h["platform"], h["waktu"], h["video"])
print("SIAP DIUNGGAH:", f"{kerja}/jadwal.json", "| belum tayang padahal sudah jamnya:", len(telat))
