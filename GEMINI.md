# Panduan produksi Short Kantong Kiri untuk agent Gemini

Baca file ini sampai habis sebelum mengerjakan apa pun. Isinya cukup untuk membuat satu Short dari ide sampai siap tayang. Kalau README lain di repo ini berbeda dengan file ini, yang berlaku file ini.

Keadaan di bagian 12 dibaca **23 Desember 2026, sekitar 12.30 WIB**. Cek ulang sebelum dipakai.

## 1. Ringkasan

- **Channel:** Kantong Kiri, https://www.youtube.com/@kantongkiriid. Tanpa wajah asli, penonton Gen Z dan bapak-bapak, bahasa Indonesia santai.
- **Tujuan:** pendapatan iklan YouTube. Short yang sama juga tayang sebagai Reels Instagram.
- **Target:** 2 Short sehari, jam **12.00 dan 18.00 WIB**. Kualitas lebih penting daripada buru-buru.
- **Pemilik:** Raihan. Bicara dengannya dalam bahasa Indonesia, singkat dan jelas.
- **Untuk tugas yang dia berikan ke kamu**, putuskan sendiri hal-hal kecil. Jangan minta dia memilih satu per satu.

### Yang harus menunggu "ya" dari Raihan
1. **Tayang ke publik**, per batch. Sebutkan judul, hook satu baris, dan jam tayang tiap video.
2. **Sampel pertama** dari batch atau gaya baru. Kirim 1 dulu, sisanya setelah dia oke.
3. Pengeluaran uang, langganan, atau memasang sesuatu di komputernya.
4. Menghapus video, branch, atau file yang bukan buatanmu.

### Pembagian peran (keputusan Raihan, 23 Desember 2026)
- **Claude memegang seluruh produksi**, termasuk memilih topik dan mengisi slot harian.
- **Unggah, jadwal, Reels, dan kalender juga tetap di Claude.** Jangan jalankan aksi `youtube.yml` selain `coba` dan `daftar`.
- **Gemini hanya mengerjakan tugas yang langsung diberikan Raihan.** Tanpa tugas dari dia, jangan mulai produksi. Panduan di bawah dipakai untuk tugas itu.
- Kalau tugasnya membuat Short, kerjakan langkah 1 sampai 9, siapkan batch sampai `aksi=coba` lolos, lalu berhenti dan laporkan. Claude yang melanjutkan setelah Raihan bilang "ya".
- Jangan ubah file atau branch yang sedang dipakai Claude (lihat bagian 12).

## 2. Larangan

- **Repo ini publik.** Jangan pernah menulis API key, token, isi `rahasia/`, atau data pribadi ke file, commit, log, atau issue.
- Jangan minta Raihan menempelkan key atau token di chat. Key hanya disimpan sebagai secret GitHub.
- **Jangan ada file video di `main`.** Video hanya boleh lewat branch sementara, lalu branch itu dihapus.
- Jangan render atau menjalankan model di PC Raihan. Semua render lewat GitHub Actions.
- Jangan menulis ulang riwayat git atau force-push ke `main`. Selalu `git pull --rebase origin main` tepat sebelum push.
- Jangan sentuh folder `teman-dino/` dan workflow-nya. Itu milik channel lain.
- Jangan mengarang angka, skor, atau sumber. Kalau tidak bisa dicek, katakan.

## 3. Isi repo

| Lokasi | Isi |
|---|---|
| `naskah/` | Naskah per video, `short-NN-topik.txt` |
| `audio/` | Narasi yang dipakai (`.mp3`), hasil cek Whisper (`.cek.json`), data suara (`.json`) |
| `audio-draf/` | Narasi lama atau versi gratis yang sudah diganti |
| `voice/` | Contoh suara Raihan untuk narasi gratis |
| `animasi2d/` | Mesin animasi lukis 2D dan 2.5D dari kode, plus contoh jadi |
| `tools3d/` | Mesin 3D Pak Kantong. `film_maggot.py` adalah contoh jadinya |
| `gambar-prompt/` | Prompt gambar gaya anime 1990-an |
| `scripts/` | Narasi, cek narasi, nilai suara, gambar, sampul |
| `youtube/` | Alat unggah, jadwal, statistik. Catatan unggahan ada di `status-unggahan.jsonl` |
| `.github/workflows/` | Semua pekerjaan yang jalan di GitHub Actions |

### Workflow yang dipakai

| File | Guna | Input |
|---|---|---|
| `narasi-gratis.yml` | Suara gratis. **Jalan sendiri** saat ada push ke `naskah/*.txt` | - |
| `narasi.yml` | Suara ElevenLabs, manual, memakai kredit | - |
| `cek-narasi.yml` | Transkrip Whisper dibandingkan dengan naskah | `files`, `model` (`medium` atau `large-v3`) |
| `nilai-suara.yml` | Ukur serak, datar, dan derau | `files` |
| `animasi25.yml` | Cek frame atau render animasi 2.5D | `mode`, `waktu`, `halaman`, `suara`, `narasi`, `nama` |
| `gambar-gratis.yml` | Gambar gaya anime | `set`, `jumlah`, `jenis`, `hanya` |
| `maggot-3d.yml` | Render contoh 3D maggot | `mode`, `waktu`, `cari`, `audio` |
| `youtube.yml` | Cek, unggah, jadwal, statistik, thumbnail | `aksi`, `cabang`, `folder`, `jadwal`, `video_id`, `bukan_shorts`, `teks`, `hapus_cabang` |

## 4. Yang kamu butuhkan

| Kebutuhan | Untuk apa | Kalau tidak ada |
|---|---|---|
| Git dan `gh` yang login dengan akses tulis ke repo dan izin menjalankan Actions | Semua langkah | Tidak bisa produksi. Minta Raihan menjalankan `gh auth login` sendiri di terminalnya |
| Python 3 dengan Pillow dan numpy, serta ffmpeg | Sampul, cek video | Buat naskah dan render dulu, lalu sebutkan bahwa sampul belum bisa dibuat |
| Secret repo `ELEVENLABS_API_KEY` | Suara final | Pakai suara gratis, dan sebutkan itu di laporan batch |
| Secret `YOUTUBE_CLIENT_JSON` dan `YOUTUBE_TOKEN_JSON` di environment `youtube-unggah` | Semua aksi `youtube.yml` selain `coba` | Berhenti di `aksi=coba`, laporkan ke Raihan |
| vidIQ | Riset kata kunci dan nilai judul, unggah Reels | Lihat bagian 9 dan 11 |
| Sheet "Kalender Shorts Kantong Kiri" di claude.ai | Jadwal lengkap | Lihat bagian 11 |

Di Windows, ganti `python3` dengan `python` di semua perintah.

Kamu tidak bisa membaca isi secret, dan memang tidak perlu. Workflow memakainya sendiri.

## 5. Langkah produksi satu Short

1. Pilih topik (bagian 6).
2. Tulis naskah dan analisa hook (bagian 6).
3. Push naskah, tunggu narasi gratis, cek hasil Whisper (bagian 7).
4. Buat file waktu kata (bagian 8).
5. Tulis adegan dan efek suara (bagian 8).
6. Cek 8 sampai 12 frame penting, perbaiki sampai bersih (bagian 8).
7. Ganti ke suara final ElevenLabs, buat ulang file waktu (bagian 7).
8. Render penuh, cek video, buat sampul (bagian 8 dan 10).
9. Tulis paket unggah: judul, deskripsi, tag, caption Instagram (bagian 9).
10. Siapkan batch, jalankan `aksi=coba`, lalu minta "ya" (bagian 11).
11. Setelah "ya": jadwalkan YouTube dan Reels di jam yang sama (bagian 11).
12. Pastikan jadwal tersimpan, perbarui kalender, bersihkan branch sementara (bagian 11).

## 6. Topik, naskah, dan hook

**Jalur konten.** Campuran per minggu kira-kira 2 A, 1 B, 2 C.
- **A, uang dan bisnis:** "untung/gaji/omzet usaha X ternyata segini". Sejauh ini lebih kuat daripada topik ekonomi makro.
- **B, sejarah dan misteri:** sejarah uang, asal-usul merek lokal, nostalgia 1990-an sampai awal 2000-an. Untuk merek, jangan pakai logo atau kemasan asli.
- **C, bikin sendiri di rumah:** praktik langkah demi langkah, biasanya bersama Pak Kantong.

**Fakta.** Setiap angka harus punya sumber yang benar-benar kamu buka. Sebut sumbernya di deskripsi. Kalau angkanya pengalaman satu orang, katakan begitu. Bedakan omzet dari untung.

**Naskah.**
- Panjang **minimal 40 detik**, biasanya 110 sampai 160 kata. Kalau kurang panjang, tambah isi. Jangan memperlambat tempo.
- Tulis semua angka dengan huruf ("dua juta rupiah"), satu paragraf, kalimat pendek.
- Hook selesai dalam 3 detik pertama.
- Tiap kalimat harus bisa ditunjukkan sebagai aksi.
- Tutup dengan pertanyaan yang gampang dijawab, biasanya pilihan tim A atau tim B, lalu "Jawab di komen." dan "Follow Kantong Kiri buat ...".
- Nama file: `naskah/short-NN-topik-singkat.txt`. Lihat nomor terakhir di `naskah/`, lalu lanjutkan.

**Analisa hook, wajib untuk tiap video.** Tulis 3 kandidat. Nilai masing-masing 0 sampai 2 untuk: celah rasa ingin tahu, spesifik, jujur, pas untuk penonton, enak diucapkan, dan tarikan visual. Pakai nilai tertinggi, lalu catat apa yang terlihat di detik 0 dan kapan janji hook dibayar. Ringkasan satu barisnya masuk ke pesan persetujuan.

**Format yang sedang dicoba:** rantai masalah dan solusi. Contohnya `naskah/short-31-gorengan-25d.txt`: masalah muncul, dipasang solusinya, "Ini namanya ...", lalu masalah berikutnya.

## 7. Narasi

### Draf dengan suara gratis
Push naskah ke `main`. `narasi-gratis.yml` membuat `audio/<nama>.mp3` dan `audio/<nama>.cek.json`, dan mengulang sampai 3 kali kalau ada kata yang beda.

```
git add naskah/short-NN-topik.txt
git commit -m "Naskah short NN"
git pull --rebase origin main
git push origin HEAD:main
gh run list --workflow narasi-gratis.yml --limit 3
```

Setelah selesai, `git pull`, lalu buka `.cek.json`:
- `lolos: true` berarti aman.
- Kalau `masalah` berisi kata, cek ulang dengan model besar. Path harus lengkap:

```
gh workflow run cek-narasi.yml -f files="audio/short-NN-topik.mp3" -f model=large-v3
```

- Beda ejaan yang bunyinya sama (`kali` jadi `x`, `nggak` jadi `gak`) bukan masalah. Kata yang benar-benar salah: hapus MP3-nya, push, lalu jalankan `gh workflow run narasi-gratis.yml`.
- Kalau suaranya terdengar serak atau datar, jalankan `nilai-suara.yml`. Vonis "ragu" berarti potongannya perlu didengar Raihan.

### Suara final dengan ElevenLabs
Aturan Raihan (22 Des 2026): pakai ElevenLabs, tapi jangan boros. **Satu kali per Short, setelah naskah dan frame sudah final**, sebelum masuk batch persetujuan.

`narasi.yml` membuat suara untuk **semua** naskah yang belum punya MP3. Jadi pastikan hanya satu yang kosong:

```
mkdir -p audio-draf/short-NN-gratis
git mv audio/short-NN-topik.mp3 audio/short-NN-topik.json audio/short-NN-topik.cek.json audio-draf/short-NN-gratis/
git commit -m "Short NN: siap suara final"
git pull --rebase origin main
git push origin HEAD:main
python3 -c "import pathlib as p; print([t.stem for t in p.Path('naskah').glob('*.txt') if not p.Path('audio', t.stem + '.mp3').exists()])"
gh workflow run narasi.yml
```

Jalankan `narasi.yml` hanya kalau daftar yang tercetak berisi satu nama itu saja. Jangan push perubahan naskah di antara dua langkah ini, karena suara gratis akan terbuat lagi.

Setelah selesai, jalankan `cek-narasi.yml` untuk MP3 baru. Durasinya berubah, jadi file waktu di bagian 8 harus dibuat ulang. Buat ulang suara hanya kalau ada kata yang benar-benar salah. Kalau muncul `quota_exceeded`, kembalikan suara gratis ke `audio/` dan beri tahu Raihan. Sisa kredit tidak bisa dibaca dari workflow, jadi laporkan jumlah karakter yang terpakai (`chars` di `audio/<nama>.json`).

## 8. Visual

### Gaya
| Gaya | Cocok untuk | Bisa dibuat dari repo ini? |
|---|---|---|
| **Lukis 2.5D dari kode** (`animasi2d/`) | Cerita usaha, langkah demi langkah, Pak Kantong | **Ya, penuh. Pakai ini dulu** |
| 3D Pak Kantong (`tools3d/`) | Praktik bikin sendiri | Contohnya ada, tapi adegan baru harus ditulis sendiri |
| Anime lukis 1990-an | Cerita dan sejarah | **Belum.** Prompt dan pembuat gambar ada, tapi alat penyusun videonya belum ada di repo |

Yang berlaku untuk semua gaya:
- 9:16, 1080x1920, 60 fps, gerakan halus dengan easing.
- **Semua harus bergerak.** Bukan gambar diam yang diganti-ganti atau cuma di-zoom.
- Medium shot, jangan terlalu dekat. Isi adegan dengan banyak properti kecil khas Indonesia.
- Jangan ada tulisan atau suasana Jepang yang tidak sengaja muncul.
- Warna pekat, tidak pudar, tapi jangan berlebihan.

**Pak Kantong**, maskot channel, memakai suara narasi yang biasa. Saat menjelaskan, matanya menatap kamera. Saat praktik, dia cukup bekerja tanpa bicara. Jangan ubah bentuk, proporsi, atau warnanya.

### Aturan animasi 2.5D
- Jangan pakai generator gambar atau video AI. Gambar, musik, dan efek suara semuanya dari kode.
- Pakai ulang mesin lukis `paint()`, Pak Kantong, dan latar dari `lib.js`, `art.js`, dan `world25.js`. Benda baru wajib lewat `paint()` supaya teksturnya sama.
- Tokoh sudah terlihat di frame pertama. Ganti adegan atau aksi besar tiap 2 sampai 4 detik. Sisipkan minimal satu momen lucu dan satu kejutan.
- Tiap kalimat punya aksi yang dimengerti tanpa suara, dan aksi, caption, serta efek suara dikunci ke waktu kata dari Whisper.
- Kamera selalu bergerak pelan (`orbit()`, `CAM.y`, `CAM.hz`). Benda yang dibahas harus tajam (`CAM.focus`, `CAM.ap`). Lewati benda depan seperti daun di awal adegan.
- Susun benda di ruang 3D dengan `spr()`, `cyl()`, `quad3()`, dan `plane()`. Tanah di Y=0, ke atas negatif, Z menjauh dari kamera.
- Pak Kantong (`pakW()`) menoleh maksimal sekitar 30 derajat ke benda yang dibahas. Tidak ada benda atau tangan yang menutupi wajahnya. Dia tidak pernah diam total.
- Mulut mengikuti volume narasi dari `env.json`, yang dibuat otomatis oleh skrip suara.
- Caption 1 sampai 4 kata di area atas, kata kunci kuning, tidak menutupi wajah. Musik mengecil saat ada narasi.

### Membuat adegan baru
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

### Cek frame, lalu render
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

## 9. Judul, tag, dan paket unggah

- Kata kunci utama ada di **40 karakter pertama** judul. Tambahkan `#shorts` di akhir, total maksimal 100 karakter.
- Judul tidak boleh menjanjikan hal yang tidak ada di video.
- **Dengan vidIQ:** cek volume dan persaingan kata kunci, bandingkan beberapa judul, pakai yang terbaik. Kreditnya terbatas, jadi untuk Short utamakan pengecekan yang gratis.
- **Tanpa vidIQ:** pakai saran pencarian YouTube, Google Trends, dan judul Short sejenis yang ramai. Tulis bahwa skor vidIQ tidak dicek. Jangan mengarang skor.
- Tag 5 sampai 8 buah, dan selalu sertakan `kantong kiri`. Tag di `youtube/tag-terlarang.txt` membuat unggahan ditolak.

Simpan paketnya **di luar repo** sebagai `short-NN-upload.md`, dengan bentuk persis seperti ini. Urutannya penting, karena deskripsi dibaca sampai baris `Tag:`.

```
Judul: Kata Kunci di Depan, Lalu Janjinya #shorts
Deskripsi:
Isi video dalam 2 sampai 4 kalimat, lengkap dengan angkanya.

Pertanyaan penutup yang sama dengan di video. Jawab di komen.

Sumber: nama media dan tanggalnya.

Follow Kantong Kiri buat ...

#topik #topiklain #kantongkiri
Tag: kata kunci, kata kunci lain, kantong kiri
Kategori: Education (27)

Caption IG:
Versi pendek deskripsi, ditambah pertanyaan dan tagar.
```

## 10. Sampul

Aturan Raihan (22 Des 2026):
- Gambar penuh satu layar. **Jangan ada pita atau latar biru** yang menutupi gambar.
- Judul maksimal **3 kata**, garis tepi tebal, langsung di atas gambar.
- Kalau ada Pak Kantong: dia besar di depan memegang bendanya, judul kuning melengkung di atas (opsi `--pk`).
- Thumbnail YouTube dan sampul Reels harus sama.

```
python3 scripts/sampul_reel.py ../short-NN-topik.mp4 ../short-NN-reel.mp4 "TIGA KATA SAJA" --detik 0.1 --pk
ffmpeg -y -i ../short-NN-reel-sampul.png -q:v 3 ../short-NN-thumb.jpg
```

- `--detik` adalah frame untuk latar. Pilih detik yang bersih dari caption dan label, misalnya 0,1 atau jeda antar kalimat, supaya teksnya tidak bertumpuk dengan judul sampul. `--latar gambar.png` bisa dipakai kalau kamu punya frame bersih sendiri. Hapus `--pk` kalau tidak ada Pak Kantong.
- Hasilnya video Reels (sampul ditempel di frame pertama) dan `...-sampul.png`. Thumbnail harus di bawah 2 MB.
- YouTube memakai video asli tanpa sampul, ditambah thumbnail. Instagram memakai versi `reel`.
- Skrip mencari font Inter di folder font Linux. Di Windows atau Mac, pakai font yang ada di repo:

```
python3 -c "import sys; sys.path.insert(0,'scripts'); import sampul_reel as s; s.FONT='tools3d/fonts/InterDisplay-Black.otf'; s.main()" ../short-NN-topik.mp4 ../short-NN-reel.mp4 "TIGA KATA SAJA" --detik 0.1 --pk
```

## 11. Batch, unggah, dan jadwal

Bagian kamu berhenti setelah "Siapkan batch". Sisanya dikerjakan Claude, dan ditulis di sini sebagai acuan kalau Raihan mengubah pembagian peran.

### Cek slot kosong
Ini mencetak semua video yang dijadwalkan lewat alat di repo dan belum tayang. Jalankan `git pull` dulu.

```
python3 -c "import json,datetime as d; z=d.timezone(d.timedelta(hours=7)); n=d.datetime.now(z); r=[json.loads(x) for x in open('youtube/status-unggahan.jsonl',encoding='utf-8') if x.strip()]; print(*sorted({d.datetime.fromisoformat(x['publishAt'].replace('Z','+00:00')).astimezone(z).strftime('%Y-%m-%d %H:%M ')+x['judul'] for x in r if x.get('publishAt') and d.datetime.fromisoformat(x['publishAt'].replace('Z','+00:00'))>n}),sep='\n')"
```

Slot yang sudah direncanakan tapi belum dijadwalkan tidak muncul di sini, jadi cocokkan juga dengan bagian 12 atau tanya Raihan.

### Siapkan batch
```
python3 youtube/kirim_batch.py --item sNN-topik ../short-NN-topik.mp4 ../short-NN-upload.md "2027-01-05 12:00" --thumbnail sNN-topik ../short-NN-thumb.jpg
```

Skrip ini mengecek paket, menaruh video di branch sementara `video-yt-<waktu>`, dan menjalankan `aksi=coba`. **Belum ada yang diunggah.** Ulangi `--item` dan `--thumbnail` untuk beberapa video sekaligus. Di akhir, skrip mencetak perintah `aksi=jadwal`. Simpan perintah itu.

### Minta persetujuan
Kirim ke Raihan, lengkap dengan videonya:

```
Batch siap, menunggu izinmu:
1. [Judul]: [tanggal], [jam] WIB, YouTube dan Instagram
   Hook: [satu baris]
   Suara: ElevenLabs / gratis
Boleh aku jadwalkan?
```

### Setelah dia bilang "ya"
**PENTING:** environment `youtube-unggah` tidak lagi memakai tombol persetujuan di GitHub, walau `youtube/README.md` masih menulis begitu. `aksi=jadwal` dan `aksi=publik` langsung berjalan. "Ya" dari Raihan di chat adalah satu-satunya pengaman, jadi jangan pernah menjalankannya lebih dulu.

1. Kalau video Reels akan diunggah lewat URL, siapkan dulu (lihat bawah), karena branch video terhapus otomatis setelah unggahan sukses.
2. Jalankan perintah `aksi=jadwal` yang tadi dicetak.
3. `git pull`, lalu cek baris terakhir `youtube/status-unggahan.jsonl`. `publishAt` ditulis dalam UTC: 05:00Z berarti 12.00 WIB, 11:00Z berarti 18.00 WIB.

Video otomatis diberi label bukan untuk anak, konten sintetis, dan kategori 27. Untuk video panjang 16:9 tambahkan `--bukan-shorts` (jadwalnya Sabtu 19.00).

**Kalau gagal dengan pesan "refresh token ditolak":** izin Google habis. Raihan harus menjalankan `python youtube/youtube-izin.py --ke-github` sendiri di komputernya. Video yang sudah terjadwal tetap tayang.

### Reels Instagram
Tayang di jam yang sama dengan YouTube, dalam izin batch yang sama.
- **Dengan vidIQ yang tersambung ke Instagram Raihan:** buat draf dari file `reel`, isi caption, set jam yang sama, lalu terbitkan setelah "ya". Kalau vidIQ butuh URL, taruh filenya di branch sementara tanpa riwayat bernama `tmp-reel-<topik>`, lalu hapus branch itu setelah selesai. Paket gratis dibatasi 3 unggahan per hari.
- **Tanpa vidIQ:** repo ini tidak punya alat unggah Instagram. Serahkan file `reel`, caption, dan jamnya ke Raihan supaya dia jadwalkan sendiri. Jangan meminta kata sandi Instagram.

### Kalender dan statistik
- Sumber jadwal utama adalah Sheet "Kalender Shorts Kantong Kiri" di claude.ai, yang biasanya **tidak bisa kamu buka atau ubah**. Tulis baris barunya di laporan supaya Raihan atau Claude bisa memasukkannya: tanggal, jam, judul, gaya dan durasi, platform, status, link YouTube, link Reels, catatan.
- Status yang dipakai: Rencana, Produksi, Menunggu izin, Disetujui, Terjadwal, Live.
- Statistik gratis, tanpa kredit vidIQ. Hasilnya ada di log job `tulis`:

```
gh workflow run youtube.yml -f aksi=daftar -f video_id=semua
```

### Aksi lain di `youtube.yml`
- `thumbnail`: branch `tmp-...` berisi folder `sampul/<id-video>.jpg`, lalu isi `cabang` dan `video_id`.
- `tambah-deskripsi`: `video_id` satu buah dan `teks` satu baris.
- `jadikan-privat`: membatalkan jadwal tanpa menghapus video.
- Ketiganya mengubah channel, jadi jalankan hanya kalau Raihan memintanya.

## 12. Keadaan per 23 Desember 2026, sekitar 12.30 WIB

**Sudah terjadwal di YouTube dan Instagram. Jangan diubah.**

| Tayang | Video |
|---|---|
| Rab 23 Des 18.00 | Kurir paket |
| Kam 24 Des 12.00 | Pisang keju |
| Kam 24 Des 18.00 | Tukang parkir minimarket |
| Jum 25 Des 12.00 | Maggot (3D Pak Kantong) |
| Min 27 Des 12.00 | Bersihin kipas (3D Pak Kantong) |

**Sedang dikerjakan Claude. Jangan disentuh kecuali Raihan memindahkannya ke kamu.**

| Slot rencana | Video | Posisi |
|---|---|---|
| Belum ditentukan | Short 31, gerobak gorengan 2.5D | Render penuh sedang berjalan, suara masih gratis |
| Jum 25 Des 18.00 | Short 27, Gunting Syafruddin | Suara ElevenLabs sudah ada dan lolos cek dengar, walau `.cek.json` masih `lolos: false`. Video belum jadi |
| Sab 26 Des 12.00 | Short 28, cuci sepatu | Naskah dan suara gratis ada, video belum jadi |
| Sab 26 Des 18.00 | Short 29, guru honorer | Naskah dan suara gratis ada, tapi ucapan "Edunesia Dompet Dhuafa" perlu didengar ulang (detik 6). Video belum jadi |
| Sab 26 Des 19.00 | Video panjang Sanering vs Gunting Syafruddin | Baru naskah, belum diproduksi |

Short 30 adalah uji coba 3D gerobak gorengan yang digantikan Short 31.

**Berikutnya, masih rencana dan belum ada naskahnya di repo:**
- Min 27 Des 18.00: untung kopi keliling (starling)
- Sen 28 Des 12.00: jualan pentol Rp5.000
- Sen 28 Des 18.00: penghasilan tukang jahit keliling
- Slot kosong berikutnya: uang Rp100 ribu plastik 1999
- Slot 29 Desember sampai 1 Januari belum terisi di kalender.
- 2 sampai 4 Januari jam 18.00: asal-usul Indomie, harga bensin dulu, Teh Botol

Draf naskah, sumber, dan hook untuk topik ini ada di tab "Bank Draft" kalender. Minta isinya ke Raihan, jangan menulis ulang dari nol. Nomor Short baru berikutnya adalah **32**.

**Angka sampai 23 Des 12.20 WIB:** 22 video tayang, total 16.651 views dan 188 likes. Short yang jalan biasanya mentok di 1.000 sampai 1.900 views. Gaya anime mendapat likes per view lebih tinggi daripada gaya 2D lama. Sejak 17 Desember beberapa Short hampir tidak mendapat views (gaji naik tetap bokek, uang merah, laundry, krismon, gorengan). Penyebabnya belum diketahui, jadi jangan menyimpulkan topiknya jelek dari situ.

**Belum ada di repo:** alat penyusun video gaya anime, mesin dan adegan kipas 3D, bank draft, catatan analisa hook, dan paket unggah Short 27 sampai 29.

## 13. Laporan ke Raihan

Singkat, dan hasilnya di depan. Sertakan:
- Apa yang siap, dengan video atau lembar frame-nya.
- Apa yang perlu dia putuskan, satu pertanyaan saja.
- Kredit yang terpakai (karakter ElevenLabs, kredit vidIQ).
- Apa yang belum dicek atau gagal, apa adanya.

Jangan bilang "sudah tayang" atau "sudah terjadwal" sebelum melihat `publishAt` di catatan unggahan.
