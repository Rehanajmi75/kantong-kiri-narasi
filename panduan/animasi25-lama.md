# Mesin 2.5D lama (`gorengan25`, `kopi25`) lewat Chromium

Catatan teknis untuk merender ulang atau mengubah Short 31 dan 32. **Video baru memakai [produksi.md](produksi.md)**, bukan cara ini.
Aturan gaya, izin, dan jadwal tidak ada di sini, semuanya di [HANDOFF.md](../HANDOFF.md) dan [genre-dan-gaya.md](genre-dan-gaya.md).

## Aturan animasi 2.5D
- Jangan pakai generator gambar atau video AI. Gambar, musik, dan efek suara semuanya dari kode.
- Pakai ulang mesin lukis `paint()`, Pak Kantong, dan latar dari `lib.js`, `art.js`, dan `world25.js`. Benda baru wajib lewat `paint()` supaya teksturnya sama.
- Tokoh sudah terlihat di frame pertama. Ganti adegan atau aksi besar tiap 2 sampai 4 detik. Sisipkan minimal satu momen lucu dan satu kejutan.
- Tiap kalimat punya aksi yang dimengerti tanpa suara, dan aksi, caption, serta efek suara dikunci ke waktu kata dari Whisper.
- Kamera selalu bergerak pelan (`orbit()`, `CAM.y`, `CAM.hz`). Benda yang dibahas harus tajam (`CAM.focus`, `CAM.ap`). Lewati benda depan seperti daun di awal adegan.
- Susun benda di ruang 3D dengan `spr()`, `cyl()`, `quad3()`, dan `plane()`. Tanah di Y=0, ke atas negatif, Z menjauh dari kamera.
- Pak Kantong (`pakW()`) menoleh maksimal sekitar 30 derajat ke benda yang dibahas. Tidak ada benda atau tangan yang menutupi wajahnya. Dia tidak pernah diam total.
- Mulut mengikuti volume narasi dari `env.json`, yang dibuat otomatis oleh skrip suara.
- Caption 1 sampai 4 kata di area atas, kata kunci kuning, tidak menutupi wajah. Musik mengecil saat ada narasi.

## Membuat adegan baru
Contoh lengkap terbaru adalah Short gorengan. Salin empat bagiannya, lalu tulis ulang isinya:

| Contoh | File barumu | Yang wajib diganti |
|---|---|---|
| `animasi2d/gorengan25.html` | `animasi2d/<topik>25.html` | Nama skrip terakhir jadi `<topik>25.js` |
| `animasi2d/gorengan25.js` | `animasi2d/<topik>25.js` | `GDUR`, nama file waktu di `init25()`, semua adegan, kata kunci caption (`KEY`) |
| `animasi2d/audio_gorengan.py` | `animasi2d/audio_<topik>.py` | `T`, nama file waktu, semua efek suara |
| `animasi2d/waktu_gorengan.json` | `animasi2d/waktu_<topik>.json` | Dibuat dengan skrip di bawah |

`GDUR` di `.js` harus sama dengan `T` di `.py`, kira-kira detik akhir kata terakhir ditambah 0,9. Jangan mengubah `lib.js`, `art.js`, `film.js`, `world25.js`, `film25.html`, atau `audio.py`, karena dipakai bersama.

**File waktu kata.** Simpan skrip ini di luar repo, misalnya `waktu.py`, lalu jalankan dari folder utama repo. Hasilnya sudah dicocokkan persis sama dengan `waktu_gorengan.json`.

```python
import difflib, json, re, sys
nama, keluar = sys.argv[1], sys.argv[2]
D = 0.2  # narasi mulai di detik 0,2, sama dengan D di film.js dan skrip suara
bersih = lambda k: re.sub(r"[^a-z0-9]", "", k.lower())
naskah = open(f"naskah/{nama}.txt", encoding="utf-8").read().split()
dengar = json.load(open(f"audio/{nama}.cek.json", encoding="utf-8"))["kata"]
a, b = [bersih(k) for k in naskah], [bersih(x["kata"]) for x in dengar]
t = [None] * len(a)
for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
    if i1 == i2 or j1 == j2:
        continue
    m, s = dengar[j1]["mulai"], dengar[j2 - 1]["selesai"]
    for n in range(i1, i2):
        if i2 - i1 == j2 - j1:
            x = dengar[j1 + n - i1]; t[n] = [x["mulai"], x["selesai"]]
        else:
            p = (s - m) / (i2 - i1); t[n] = [m + p * (n - i1), m + p * (n - i1 + 1)]
hilang = [naskah[n] for n in range(len(a)) if t[n] is None]
if hilang:
    sys.exit(f"BERHENTI, tidak terdengar di Whisper: {hilang}")
kalimat, kini = [], []
for k, (m, s) in zip(naskah, t):
    kini.append([k, round(m + D, 2), round(s + D, 2)])
    if k[-1] in ".?!":
        kalimat.append(kini); kini = []
if kini:
    kalimat.append(kini)
json.dump([{"t": " ".join(w[0] for w in q), "a": q[0][1], "b": q[-1][2], "w": q} for q in kalimat],
          open(keluar, "w", encoding="utf-8"), ensure_ascii=False)
for i, q in enumerate(kalimat):
    print(i, q[0][1], q[-1][2], " ".join(w[0] for w in q))
```

```
python3 waktu.py short-NN-topik animasi2d/waktu_<topik>.json
```

Kalau muncul `KeyError: 'kata'`, file cek itu versi lama. Jalankan `cek-narasi.yml` untuk MP3 itu, lalu `git pull` dan ulangi.

## Cek frame, lalu render
**Hasil workflow ini terlihat publik di GitHub, jadi jangan dipakai merender video utuh.** Untuk video, pakai `r2/render.py` di [produksi.md](produksi.md).

Push file adegan ke `main` dulu. Workflow ini memakai **satu branch hasil bersama**, `animasi-sementara`, yang ditimpa tiap run. Pastikan tidak ada run lain yang berjalan:

```
gh run list --workflow animasi25.yml --limit 5
gh workflow run animasi25.yml -f mode=cek -f waktu="0.1 2 5 9 13 18 22 27 32 37 42 46" -f halaman=<topik>25.html -f suara=audio_<topik>.py -f narasi=audio/short-NN-topik.mp3 -f nama=<topik>25
```

Ambil hasilnya setelah run sukses:

```
git fetch origin animasi-sementara
git show FETCH_HEAD:<topik>25-cek.jpg > ../<topik>25-cek.jpg
```

Lihat gambarnya satu per satu. Perbaiki benda melayang atau terpotong, wajah tertutup, teks bertabrakan, dan tangan yang tidak menempel ke benda. Ulangi sampai bersih. Untuk gaya atau format baru, kirim lembar frame ini ke Raihan sebelum render penuh.

Setelah suara final terpasang dan file waktu diperbarui, jalankan perintah yang sama dengan `-f mode=render`. Hasilnya `<topik>25.mp4` di branch yang sama:

```
git fetch origin animasi-sementara
git show FETCH_HEAD:<topik>25.mp4 > ../short-NN-topik.mp4
```

Di Windows, jalankan baris `git show ... >` lewat Git Bash. PowerShell versi lama bisa merusak file biner.

Cek video sebelum lanjut: 1080x1920, 60 fps, lebih dari 40 detik, ada suara, dan volumenya sekitar -14 sampai -16 LUFS. Tonton dari awal sampai akhir. Setelah aman, hapus branch hasilnya kalau memang berisi hasilmu: `git push origin --delete animasi-sementara`.
