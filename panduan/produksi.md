# Cara membuat dan menayangkan satu video

Contoh di bawah memakai nomor **46** dan nama `short-46-topik`. Nomor baru: lihat nomor terakhir di `naskah/` dan di `belum-tayang/` repo privat, lalu lanjutkan.
Semua langkah berat jalan di GitHub Actions, jadi bisa dari perangkat mana pun. Tidak ada langkah di sini yang menayangkan video sebelum bagian 6.

`gh` dipakai di semua contoh. Kalau `gh workflow run` ditolak di sesi Claude, pakai bentuk ini, yang terbukti jalan:

```
gh api -X POST repos/Rehanajmi75/kantong-kiri-narasi/actions/workflows/video-draf.yml/dispatches -f ref=main -f 'inputs[video]=46' -f 'inputs[mode]=cek'
```

**Dua akun Claude dipakai bergantian.** Sebelum bagian 2, 4, dan 6, dan sebelum tiap push: `export KANTONG_AKUN=<akun-1 atau akun-2>`, lalu `python3 scripts/akun.py cek $KANTONG_AKUN`. Bukan giliran akunmu: berhenti. `render.py mulai` dan `kirim_batch.py` mengeceknya sendiri, workflow suara tidak.

## 1. Naskah dan paket unggah
**Sejak 29 Des 2026** naskah dan paket baru ditulis dulu di repo privat `kantong-kiri-privat`, folder `belum-tayang/`, dengan susunan folder yang sama. Pindahkan ke sini waktu suaranya mau dibuat, karena langkah 2 dan seterusnya membacanya dari repo ini. Cara memindahkannya ada di README folder itu.

1. Pilih topik sesuai [genre-dan-gaya.md](genre-dan-gaya.md). Buka sendiri sumber setiap angkanya.
2. Tulis `naskah/short-46-topik.txt`: satu paragraf, angka dengan huruf. Kata asing dieja sesuai bunyinya supaya dibaca benar (`cup` jadi `kap`, `Khong Guan` jadi `Kong Guan`). Tulisan di layar tetap ejaan asli.
3. Tulis `paket-unggah/short-46-topik/hook.md`: 3 kandidat hook dengan nilai (aturannya di [Pembuka](genre-dan-gaya.md#pembuka)), apa yang terlihat dan teks layar di detik 0, dan baris `Slot usulan: Sab 2 Jan 12.00`.
4. Tulis `paket-unggah/short-46-topik/upload.md`. Contoh: `paket-unggah/short-41-wc-rumah/`. Judul paling panjang 100 karakter dengan kata kunci di 40 karakter pertama. Tag 5 sampai 8, selalu ada `kantong kiri`. Tag di `youtube/tag-terlarang.txt` membuat unggahan ditolak.
5. Tambahkan satu baris di `rencana.txt` repo ini. Selama naskahnya di repo privat, tulis "repo privat" di keadaannya, dan tambahkan nama serta genrenya di `nama` dalam `dashboard/rencana.json`.

Commit dengan **`[skip ci]`** di pesannya. Tanpa itu, push naskah otomatis membuat suara gratis yang tidak dipakai lagi.

## 2. Suara
1. `gh workflow run narasi.yml -f nama=short-46-topik`. **Memakai kredit ElevenLabs.** Jalankan sekali saja, setelah naskah final. Kalau `audio/short-46-topik.mp3` sudah ada, tidak dibuat lagi. Pastikan itu suara ElevenLabs: `"engine": "voxcpm2"` di `audio/short-46-topik.json` berarti suara gratis yang tidak sengaja terbuat. Isian `nama` jangan dikosongkan, karena kosong berarti semua naskah tanpa MP3.
2. `gh workflow run cek-narasi.yml -f files=audio/short-46-topik.mp3 -f model=large-v3`, lalu `git pull` dan baca `masalah` di `audio/short-46-topik.cek.json`. Beda ejaan yang bunyinya sama bukan masalah.
3. Simpan aslinya dan pendekkan jeda yang panjang (perlu ffmpeg). **Kalau `audio-final/short-46-elevenlabs-asli.mp3` sudah ada, langkah ini sudah selesai:** mengulangnya menimpa suara asli dengan yang sudah dipendekkan.

```
cp audio/short-46-topik.mp3 audio-final/short-46-elevenlabs-asli.mp3
python3 animasi2d/anime/rakit/rapat.py audio-final/short-46-elevenlabs-asli.mp3 audio/short-46-topik.cek.json audio/short-46-topik
```

Commit ketiga berkas itu.

## 3. Cari dulu gambar yang sudah ada (Short 48 ke atas)
Hampir semua benda, latar, pose, ekspresi, dan baju dari Short 34 sampai 47 sudah punya nama dan label, juga gambar Pak Kantong. Cari sebelum menggambar, dan jangan membaca ulang berkas video lama:

```
node animasi2d/anime/pustaka/cari.js "pasar pagi, payung, kucing" --anime
node animasi2d/anime/pustaka/cari.js "kulkas, meja, menunjuk" --pk
```

Yang tercetak hanya yang cocok beserta cara panggilnya, dan bisa langsung dipakai di `v<nomor>.js`. Semua pilihan: [pustaka/README.md](../animasi2d/anime/pustaka/README.md).

**Video berlatar kartun 3D** (satu per hari sejak 3 Jan 2027, tokoh tetap 2D): ikuti [latar-3d.md](latar-3d.md), cari bagiannya dengan `cari.js ... --3d`.

**Aturan: gambar baru yang mungkin dipakai lagi harus masuk daftar**, di commit yang sama dengan videonya. Salin fungsinya ke `pustaka/anime.js` atau `pustaka/pk.js`, tambah satu baris di `pustaka/daftar.txt`, lalu jalankan `node animasi2d/anime/pustaka/periksa.js <nama>`.

## 3a. Adegan video anime
Dua berkas di `animasi2d/anime/rakit/`. Untuk susunannya cukup lihat satu contoh pendek: `v46.py`, dan dua atau tiga adegan pertama di `v46.js`.

**`v46.py`, pengaturan:**

| Nama | Isi |
|---|---|
| `NAMA` | Nama naskah tanpa `.txt` |
| `ADEGAN` | Satu baris per adegan: frasa naskah tempat adegan mulai, latar (akhiran `-` = dibalik kiri-kanan), geser kamera awal dan akhir, zoom awal dan akhir, naik-turun awal dan akhir |
| `GANTI`, `KUNCI` | Angka yang ditulis pendek di layar, dan kata yang dikuningkan |
| `SFX` | Efek suara: nomor adegan, frasa atau detik, jenis. Daftar jenis ada di `suara.py` |
| `TEMPO`, `MURUNG` | Tempo musik, dan nomor adegan yang musiknya sedih |

**`v46.js`, gambar:** isi `ADEGAN[n]=(c,t)=>{...}` untuk tiap adegan. Tokoh dipanggil dengan `psg(c,'upi',X,Z,1.1,{...})`, waktu kata dengan `w('frasa')`. Cara memakai karakter: [CARA-PAKAI.md](../animasi2d/anime/karakter/CARA-PAKAI.md).

**Latar yang sudah ada** (18): `node animasi2d/anime/pustaka/cari.js --latar --anime`.

**Latar baru:**
1. Tulis komposisinya sebagai `L_<nama>` di `animasi2d/anime/draf/latar.js`, lalu buat acuannya dengan `node animasi2d/anime/draf/latar_run.js <folder> <nama>` dan simpan di `gambar-prompt/acuan-draf/<nama>.png` (768x1344).
2. Tambahkan isinya di `animasi2d/anime/latar/isi.txt`, commit, lalu `gh workflow run lukis-latar.yml -f nama=<nama>`. Gratis, sekitar 25 menit.
3. Ambil dari cabang `latar-sementara-<nama>`, pilih satu, simpan di `animasi2d/anime/latar/<nama>-<ragam>.png`, tambahkan di `rakit/latar.txt`.
4. Daftarkan garis lantai dan jendelanya di `LUAR` atau `DALAM` dalam `rakit/potong.py`. Latar luar ruang juga perlu masuk ke daftar di `rakit/masker.js`.
5. Tambahkan satu baris di `pustaka/daftar.txt`.

## 3b. Adegan video Pak Kantong
Tempatnya sama, tapi `v46.py` berisi `PK=1` dan `ADEGAN` hanya berisi frasanya. Semua latar dan benda digambar dari kode di `v46.js`. Contoh: `v35` (halaman), `v39` (ember lele), `v41` (rumah terpotong). Benda bersama untuk genre 6 ada di `alatbenda.js`, dan dimuat otomatis mulai nomor 41. Tempat dan benda dari Short 35 sampai 45 ada di pustaka (`cari.js ... --pk`), dimuat otomatis mulai nomor 48.

- Tanah di Y=0, ke atas negatif, Z menjauh dari kamera.
- Pak Kantong menoleh paling banyak sekitar 30 derajat. Tidak ada benda atau tangan yang menutupi wajahnya, dan dia tidak pernah diam total.
- Mulutnya mengikuti volume suara, otomatis.

Video Pak Kantong yang lebih lama (`gorengan25`, `kopi25`) memakai `animasi25.yml` dan Chromium. Tetap bisa dirender, tapi untuk video baru pakai cara di atas.

## 4. Cek, lalu render
1. `gh workflow run video-draf.yml -f video=46 -f mode=cek -f waktu="0 3 8 14 20 27 34 41"`. Lembar frame-nya ada di cabang `cek-sementara-46`:

```
git fetch origin cek-sementara-46 && git show FETCH_HEAD:cek-46.jpg > cek-46.jpg
```

2. Lihat satu per satu: benda melayang atau terpotong, wajah tertutup, teks bertabrakan, tangan tidak menempel. Perbaiki sampai bersih. Cek biasanya selesai dalam 2 menit. Kalau satu pekerjaan macet lebih dari 5 menit, batalkan dan jalankan lagi.
3. Render dan ambil videonya, dari sesi yang sama:

```
python3 r2/render.py mulai 46 47
python3 r2/render.py ambil 46
```

   `mulai` menjalankan `video-draf.yml`. `ambil` menunggu paling lama 9 menit, jadi jalankan lagi kalau rendernya belum selesai. Hasilnya `video-46.mp4`
   dan baris `r2:<sha256>:<byte>` untuk langkah 6. Videonya privat di R2 dan **tidak pernah terlihat di repo** (permintaan Raihan, 24 Des 2026).
   Yang lewat GitHub hanya salinan terkunci di `tertutup-render-46`, terhapus sendiri setelah sehari. Kuncinya hanya ada di mesin sesi itu,
   jadi kalau sesinya diganti sebelum `ambil`, ulangi `mulai`. Jangan push berkas mp4 ke repo.
4. Cek videonya: 1080x1920, 60 fps, ada suara, sekitar -14 sampai -16 LUFS, di bawah 100 MB. Tonton dari awal sampai akhir.
5. Buat sampul: [sampul.md](sampul.md).

**Merender di komputer atau sesi sendiri** (Linux dengan Node dan Python): `bash animasi2d/anime/rakit/siap.sh 46`, lalu `bash animasi2d/anime/rakit/cek.sh 46 cek.jpg 4 0 5 10 20`. `siap.sh` memasang paket lewat apt, pip, dan npm. Di PC Raihan jangan dijalankan, pakai Actions.

## 5. Minta izin tayang
**Sekali sehari untuk semua video hari itu, tidak satu per satu.** Tunggu sampai semua video hari itu jadi, lalu kirim bersama.

Kirim ke Raihan: videonya, sampulnya, judul, tanggal dan jam, dan platformnya. Satu pertanyaan untuk semuanya, misalnya "Visualnya sudah oke, dan boleh tayang publik Sabtu 2 Januari 12.00 di YouTube, TikTok, Instagram, dan Facebook?". Platform yang tidak disebut tidak ikut diizinkan. **Tanpa "ya" darinya, berhenti di sini.**

## 6. Tayang
Sesudah videonya final, catat dulu supaya tidak ikut terhapus dari `hasil-render/`: `python3 r2/r2.py catat s46-topik.mp4 r2 <sha256> <byte>`, lalu push.

### YouTube
1. Siapkan batch. Ini belum mengunggah apa pun:

```
python3 youtube/kirim_batch.py --item s46-topik r2:<sha256>:<byte> paket-unggah/short-46-topik/upload.md "2027-01-02 12:00" --thumbnail s46-topik tiktok/sampul/s46-topik.jpg
```

2. Setelah "ya", jalankan perintah `aksi=jadwal` yang dicetak skrip itu.
3. `git pull`, lalu cek baris terakhir `youtube/status-unggahan.jsonl`. `publishAt` ditulis dalam UTC: 05:00Z = 12.00 WIB, 10:00Z = 17.00 WIB. Slot harian: 12.00 dan 17.00 WIB (sebelum 27 Des 2026 slot kedua 18.00). Jam video yang sudah terjadwal diganti dengan `aksi=ganti-jam`, tanpa unggah ulang ([youtube/README.md](../youtube/README.md)).
4. Kalau muncul "refresh token ditolak", Raihan menjalankan `python youtube/youtube-izin.py --ke-github` sendiri di komputernya.

Rincian: [youtube/README.md](../youtube/README.md).

### TikTok (@kantongceritaid, lewat Buffer)
1. Sesudah videonya terunggah ke YouTube, tulis `tiktok/post/s46-topik.md`: `Sumber: r2 <sha256>`, `YouTube: unggah/s46-topik`, `Jadwal:`, `Sampul: gambar`, `Caption:`.
2. `gh workflow run tiktok.yml -f aksi=coba -f nama=s46-topik` mencetak kode 8 huruf.
3. Setelah "ya", tambahkan nama dan kodenya ke `tiktok/antrean.txt`. Workflow mengisi tempat kosong di Buffer sendiri beberapa kali sehari. Jamnya sering terlambat, dan itu tidak menunda tayang.
4. Sesudah tayang, jalankan `aksi=status` dan pastikan ada link-nya.

Batas paket gratis Buffer: 10 post terjadwal. Jangan menjalankan dua run `tiktok.yml` bersamaan. Rincian: [tiktok/README.md](../tiktok/README.md).

### Instagram (@kantongkiriid, lewat Buffer)
1. Tulis `instagram/post/s46-topik.md`: `Jadwal:` dan `Caption:` dari "Caption IG" di paket unggah. Video dan sampulnya memakai `tiktok/post/s46-topik.md`.
2. `gh workflow run instagram.yml -f aksi=coba -f nama=s46-topik` mencetak kode.
3. Setelah "ya" yang menyebut Instagram, tambahkan nama dan kodenya ke `instagram/antrean.txt`.

Rincian: [instagram/README.md](../instagram/README.md).

## 7. Sesudahnya
1. Hapus barisnya dari `rencana.txt`.
2. `HANDOFF.md` memperbarui bagian statusnya sendiri lewat `handoff.yml`. Bagian tulisan tangannya perbarui kalau ada aturan atau keadaan yang berubah.
3. Dashboard: [dashboard/README.md](../dashboard/README.md).
4. Videonya sudah di R2 sejak dirender dan terhapus sendiri 7 hari sesudah tayang. Rincian: [r2/README.md](../r2/README.md).
5. Jangan membuat cabang berisi video lagi. Cabang lama yang masih ada dan siapa yang menghapusnya ditulis di `HANDOFF.md`, bagian Cabang.
