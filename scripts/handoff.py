"""Menyusun bagian otomatis HANDOFF.md dari catatan di repo. Hanya pustaka standar, tidak memakai jaringan atau kunci.

    python3 scripts/handoff.py            # tulis HANDOFF.md kalau isinya berubah
    python3 scripts/handoff.py --cek      # hanya memeriksa, kode keluar 1 kalau HANDOFF.md sudah usang
    python3 scripts/handoff.py --jam "2026-12-28 13:00"   # untuk uji

Sumber: youtube/status-unggahan.jsonl, youtube/tayang-awal.json, tiktok/status-tiktok.jsonl, tiktok/antrean.txt,
tiktok/post/*.md, berkas yang sama di instagram/, rencana.txt, dan adanya berkas naskah, suara, serta adegan.
Hanya teks di antara tanda OTOMATIS yang diganti. Tulisan tangan di luar tanda itu tidak pernah disentuh.
"""
import argparse
import json
import pathlib
import re
import sys
from datetime import datetime, timedelta, timezone

AKAR = pathlib.Path(__file__).resolve().parent.parent
BERKAS = AKAR / "HANDOFF.md"
BUKA, TUTUP = "<!-- OTOMATIS: jangan diubah tangan -->", "<!-- /OTOMATIS -->"
WIB = timezone(timedelta(hours=7))
HARI = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]
BULAN = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
SLOT = {"YouTube": ["12:00", "17:00"], "TikTok": ["12:00", "17:00", "21:00"]}
HARI_KE_DEPAN = 14


def jam(d):
    return f"{HARI[d.weekday()]} {d.day} {BULAN[d.month - 1]} {d:%H.%M}"


def z(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(WIB)


def lokal(s):
    return datetime.strptime(s.strip(), "%Y-%m-%d %H:%M").replace(tzinfo=WIB)


def jsonl(p):
    return [json.loads(x) for x in (AKAR / p).read_text(encoding="utf-8").splitlines() if x.strip()]


def aman(t):
    return re.sub(r"\s+", " ", t).replace("|", "/").replace("<", "").replace(">", "").replace(" #shorts", "").strip()


def youtube():
    """id -> (judul, waktu). Baris terakhir per id yang berlaku, jadi video yang dijadikan privat hilang dari daftar."""
    ada = {x["id"]: (aman(x["judul"]), lokal(x["tayang"])) for x in json.loads((AKAR / "youtube/tayang-awal.json").read_text(encoding="utf-8"))}
    for b in jsonl("youtube/status-unggahan.jsonl"):
        if b.get("publishAt"):
            ada[b["id"]] = (aman(b["judul"]), z(b["publishAt"]))
        elif b.get("privacyStatus") == "public":
            ada[b["id"]] = (aman(b["judul"]), z(b["waktu"]))
        else:
            ada.pop(b["id"], None)
    return ada


def buffer(p):
    akhir = {}
    for b in jsonl(f"{p}/status-{p}.jsonl"):
        akhir[b["nama"]] = b
    izin = [m[1] for x in (AKAR / p / "antrean.txt").read_text(encoding="utf-8").splitlines() if (m := re.match(r"([\w-]+)\s+[0-9a-f]{8}\b", x))]
    antre, belum = [], []
    post = {f.stem: f for q in (("instagram", p) if p == "facebook" else (p,)) for f in (AKAR / q / "post").glob("*.md")}  # Facebook memakai berkas Instagram, kecuali punya sendiri
    for f in sorted(post.values()):
        if f.stem in akhir:
            continue
        m = re.search(r"^Jadwal: (\d{4}-\d\d-\d\d \d\d:\d\d)", f.read_text(encoding="utf-8"), re.M)
        (antre if f.stem in izin else belum).append((lokal(m[1]) if m else None, f.stem))
    kunci = lambda x: (x[0] is None, x[0] or 0, x[1])
    return akhir, sorted(antre, key=kunci), sorted(belum, key=kunci)


def bersyarat(p):
    """Post yang diizinkan hanya kalau belum muncul sendiri: baris "# bersyarat: nama nama" di antrean.txt."""
    return {n for x in re.findall(r"^# bersyarat:(.*)$", (AKAR / p / "antrean.txt").read_text(encoding="utf-8"), re.M) for n in x.split()}


def rencana():
    r = []
    for x in (AKAR / "rencana.txt").read_text(encoding="utf-8").splitlines():
        if x.strip() and not x.startswith("#"):
            w, n, k = [q.strip() for q in x.split("|", 2)]
            r.append((lokal(w), n, aman(k)))
    return sorted(r)


def bahan(n, k=""):
    no = (re.match(r"short-(\d+)", n) or [0, ""])[1]
    ada = lambda *p: "ada" if any(AKAR.glob(q) and list(AKAR.glob(q)) for q in p) else "belum"
    if "repo privat" in k and not (AKAR / f"naskah/{n}.txt").exists():
        return ("repo privat", ada(f"audio-final/short-{no}-*.mp3"), ada(f"animasi2d/anime/rakit/v{no}.js"), "repo privat")
    return (ada(f"naskah/{n}.txt"), ada(f"audio-final/short-{no}-*.mp3"), ada(f"animasi2d/anime/rakit/v{no}.js"), ada(f"paket-unggah/{n}/upload.md"))


def susun(kini):
    yt = youtube()
    akhir, antre, belum = buffer("tiktok")
    ig, ig_antre, ig_belum = buffer("instagram")
    syarat = bersyarat("instagram")
    ig_syarat = [x for x in ig_belum if x[1] in syarat]
    ig_belum = [x for x in ig_belum if x[1] not in syarat]
    ren = rencana()
    lewat = sorted(((w, j, i) for i, (j, w) in yt.items() if w <= kini), reverse=True)
    nanti = sorted((w, j, i) for i, (j, w) in yt.items() if w > kini)
    tt_nanti = sorted((z(b["dueAt"]), n) for n, b in akhir.items() if b["status"] in ("scheduled", "sending"))
    tt_sudah = sorted(((z(b["dueAt"]), n, b.get("url")) for n, b in akhir.items() if b["status"] == "sent"), reverse=True)
    tt_salah = sorted((z(b["dueAt"]), n, b["status"]) for n, b in akhir.items() if b["status"] not in ("scheduled", "sending", "sent"))
    o = ["### Terjadwal di YouTube", "", "| Tayang (WIB) | Video | id |", "|---|---|---|"]
    o += [f"| {jam(w)} | {j} | `{i}` |" for w, j, i in nanti] or ["| - | Tidak ada | |"]
    o += ["", f"### TikTok, sudah masuk Buffer ({len(tt_nanti)} dari 10 tempat)", "", "| Tayang (WIB) | Post |", "|---|---|"]
    o += [f"| {jam(w)} | [{n}](tiktok/post/{n}.md){' (jamnya sudah lewat, jalankan aksi=status)' if w <= kini else ''} |" for w, n in tt_nanti] or ["| - | Tidak ada |"]
    o += ["", "### TikTok, sudah diizinkan dan menunggu tempat di Buffer", "", "| Tayang (WIB) | Post |", "|---|---|"]
    o += [f"| {jam(w) if w else 'tanpa tanggal'} | [{n}](tiktok/post/{n}.md) |" for w, n in antre] or ["| - | Tidak ada |"]
    ig_nanti = sorted([(z(b["dueAt"]), n, "di Buffer") for n, b in ig.items() if b["status"] in ("scheduled", "sending")]
                      + [(w, n, "menunggu tempat di Buffer") for w, n in ig_antre if w])
    ig_salah = sorted(f"{n} ({b['status']})" for n, b in ig.items() if b["status"] not in ("scheduled", "sending", "sent"))
    o += ["", "### Instagram, sudah diizinkan", "", "| Tayang (WIB) | Reel | Keadaan |", "|---|---|---|"]
    o += [f"| {jam(w)} | [{n}](instagram/post/{n}.md) | {k} |" for w, n, k in ig_nanti] or ["| - | Tidak ada | |"]
    o += ["", f"Sudah tayang di Instagram: {sum(b['status'] == 'sent' for b in ig.values())} Reels. Link-nya di [catatan](instagram/status-instagram.jsonl)."]
    fb, fb_antre, _ = buffer("facebook")
    fb_nanti = sorted([(z(b["dueAt"]), n, "di Buffer") for n, b in fb.items() if b["status"] in ("scheduled", "sending")]
                      + [(w, n, "menunggu tempat di Buffer") for w, n in fb_antre if w and w > kini])
    o += ["", "### Facebook, sudah diizinkan", "", "| Tayang (WIB) | Reel | Keadaan |", "|---|---|---|"]
    o += [f"| {jam(w)} | [{n}]({'facebook' if (AKAR / f'facebook/post/{n}.md').exists() else 'instagram'}/post/{n}.md) | {k} |" for w, n, k in fb_nanti] or ["| - | Tidak ada | |"]
    fb_salah = sorted(f"{n} ({b['status']})" for n, b in fb.items() if b["status"] not in ("scheduled", "sending", "sent"))
    if fb_salah:
        o += ["", "**Perlu dicek di Facebook:** " + ", ".join(fb_salah)]
    if ig_syarat:
        o += ["", "**Reels yang diizinkan dengan syarat:** " + ", ".join(f"{n} ({jam(w)})" if w else n for w, n in ig_syarat) + ". Kemungkinan besar tayang sendiri dari jadwal vidIQ lama. Posting hanya setelah Raihan melihat profilnya dan bilang belum ada; Buffer tidak menampilkan Reels dari luar tepat waktu."]
    if ig_belum:
        o += ["", "**Berkas Reels yang belum diizinkan Raihan:** " + ", ".join(f"{n} ({jam(w)})" if w else n for w, n in ig_belum) + "."]
    if ig_salah:
        o += ["", "**Perlu dicek di Instagram:** " + ", ".join(ig_salah)]
    if tt_salah:
        o += ["", "**Perlu dicek di TikTok:** " + ", ".join(f"{n} ({jam(w)}, {s})" for w, n, s in tt_salah)]
    o += ["", "### Rencana, belum dijadwalkan", "", "| Slot usulan | Video | Naskah | Suara final | Adegan | Paket unggah | Keadaan |", "|---|---|---|---|---|---|---|"]
    o += [f"| {jam(w)} | {n} | {' | '.join(bahan(n, k))} | {k} |" for w, n, k in ren] or ["| - | Tidak ada | | | | | |"]
    if belum:
        o += ["", "**Berkas post TikTok yang belum diizinkan Raihan:** " + ", ".join(f"{n} ({jam(w)})" if w else n for w, n in belum) + "."]
    isi_yt = {w.strftime("%Y-%m-%d %H:%M") for w, _, _ in nanti} | {w.strftime("%Y-%m-%d %H:%M") for w, _, _ in ren}
    isi_tt = {w.strftime("%Y-%m-%d %H:%M") for w, _ in tt_nanti + [q for q in antre + belum if q[0]]} | {w.strftime("%Y-%m-%d %H:%M") for w, _, _ in ren}
    o += ["", f"### Slot kosong, {HARI_KE_DEPAN} hari ke depan", "", "\"Penuh\" ikut menghitung rencana dan berkas post yang belum jadi atau belum diizinkan. Yang pasti tayang hanya yang ada di tabel terjadwal dan antrean.", "", "| Tanggal | YouTube | TikTok |", "|---|---|---|"]
    ada = False
    for k in range(HARI_KE_DEPAN):
        d = kini + timedelta(days=k)
        sel = []
        for p, isi in (("YouTube", isi_yt), ("TikTok", isi_tt)):
            q = []
            for s in SLOT[p]:
                w = lokal(f"{d:%Y-%m-%d} {s}")
                if w > kini and f"{d:%Y-%m-%d} {s}" not in isi:
                    q.append(s.replace(":", ".") + (" (khusus horor)" if p == "TikTok" and s == "21:00" and d.weekday() == 3 else ""))
            sel.append(", ".join(q) or "penuh")
        if sel != ["penuh", "penuh"]:
            ada = True
            o.append(f"| {HARI[d.weekday()]} {d.day} {BULAN[d.month - 1]} | {sel[0]} | {sel[1]} |")
    if not ada:
        o.append("| - | penuh | penuh |")
    o += ["", "### Sudah tayang", "", f"<details><summary>YouTube, {len(lewat)} video (menurut jam jadwal di catatan)</summary>", "", "| Tayang (WIB) | Video | id |", "|---|---|---|"]
    o += [f"| {jam(w)} | {j} | `{i}` |" for w, j, i in lewat]
    o += ["", "</details>", "", f"<details><summary>TikTok, {len(tt_sudah)} video (menurut Buffer)</summary>", "", "| Tayang (WIB) | Post | Link |", "|---|---|---|"]
    o += [f"| {jam(w)} | {n} | {u or ''} |" for w, n, u in tt_sudah]
    o += ["", "</details>"]
    return "\n".join(o)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--cek", action="store_true")
    p.add_argument("--jam", help="YYYY-MM-DD HH:MM WIB")
    a = p.parse_args()
    kini = lokal(a.jam) if a.jam else datetime.now(WIB)
    teks = BERKAS.read_text(encoding="utf-8")
    if teks.count(BUKA) != 1 or teks.count(TUTUP) != 1 or teks.index(BUKA) > teks.index(TUTUP):
        sys.exit("BERHENTI: tanda OTOMATIS di HANDOFF.md hilang atau dobel. Tidak ada yang diubah.")
    depan, sisa = teks.split(BUKA)
    lama, belakang = sisa.split(TUTUP)
    isi = susun(kini)
    tanpa_jam = re.sub(r"\n\*Disusun otomatis .*?\*\n", "", lama).strip()
    if tanpa_jam == isi.strip():
        print("HANDOFF.md sudah terbaru")
        return
    if a.cek:
        sys.exit("HANDOFF.md usang. Jalankan: python3 scripts/handoff.py")
    cap = f"\n*Disusun otomatis {HARI[kini.weekday()]} {kini.day} {BULAN[kini.month - 1]} {kini.year} {kini:%H.%M} WIB oleh `scripts/handoff.py`. Sumbernya catatan di repo, bukan YouTube atau TikTok langsung.*\n"
    BERKAS.write_text(depan + BUKA + "\n" + cap + "\n" + isi + "\n\n" + TUTUP + belakang, encoding="utf-8")
    print("HANDOFF.md diperbarui")


if __name__ == "__main__":
    main()
