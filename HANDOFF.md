# HANDOFF Kantong Kiri

**Baca berkas ini dulu.** Isinya cukup untuk melanjutkan kerja dari perangkat atau akun Claude mana pun.

Bagian tulisan tangan terakhir diperbarui: **Sabtu 2 Januari 2027, 21.55 WIB**. Bagian [status dan jadwal](#status-dan-jadwal) menyusun dirinya sendiri dan punya jamnya sendiri.

## Mulai di sesi Claude baru

1. Buka sesi Claude Code (claude.ai/code, aplikasi, atau terminal) dengan repo `Rehanajmi75/kantong-kiri-narasi`. GitHub harus tersambung ke akun Claude itu.
2. Tempel ini:

```
Lanjutkan Kantong Kiri dari repo Rehanajmi75/kantong-kiri-narasi. Baca HANDOFF.md sampai habis, lalu panduan/genre-dan-gaya.md dan panduan/produksi.md. Cek dulu apakah status di HANDOFF.md masih cocok dengan catatan terbaru di main. Kalau repo privat kantong-kiri-privat bisa dibuka, baca juga MULAI.md di sana. Kerjakan hanya kalau akun ini yang sedang aktif di akun-aktif.json. Setelah itu laporkan singkat: apa yang tayang berikutnya, slot mana yang kosong, dan apa yang menunggu aku. Jangan menayangkan apa pun tanpa izinku.
```

Riwayat repo ini besar. Kalau mengklon sendiri, ambil yang perlu saja:

```
git clone --depth 1 --single-branch https://github.com/Rehanajmi75/kantong-kiri-narasi
```

## Dua akun Claude bergantian

Sejak 29 Desember 2026 Kantong dikerjakan dari dua akun Claude, `akun-1` (utama) dan `akun-2` (cadangan). Hanya satu yang bekerja pada satu waktu.
Yang sedang memegang kerja tertulis di [akun-aktif.json](akun-aktif.json). Sesi Claude mengeceknya dengan `python3 scripts/akun.py cek <nama akun>` sebelum membuat suara, render, unggah, jadwal, atau push, dan berhenti kalau bukan gilirannya.
Giliran berpindah hanya atas pesan Raihan di akun yang mau mulai: `python3 scripts/akun.py ambil <nama akun>`. Workflow GitHub tidak terpengaruh, jadi yang sudah terjadwal dan mengantre tetap tayang.
Cara lengkapnya di repo privat, `kerja/dua-akun.md`.

## Pembagian kerja

- **Claude:** tema, genre, topik, jadwal, naskah, suara, gambar, video, judul, deskripsi, tag, caption, dan sampul. Dikerjakan sendiri, tanpa bertanya satu per satu.
- **Raihan:** menilai apakah visualnya oke, memberi masukan, dan membawa ide baru untuk dibahas bersama.
- **Tayang publik selalu menunggu "ya" dari Raihan.** Izinnya diminta **sekali sehari untuk semua video hari itu**, tidak satu per satu (aturan Raihan, 26 Des). Satu pesan itu menyebut tiap video, tanggal, jam, dan platformnya, sekalian gambar yang perlu dinilai hari itu.
- **Jangan mengunggah atau menjadwalkan video, termasuk ke YouTube, tanpa izin tayang dari Raihan untuk video itu.** Pastikan izinnya sudah ada sebelum menjalankan workflow unggah.
- Raihan memasang sendiri profil TikTok. Reels Instagram ditayangkan lewat Buffer, tidak diunggah dengan tangan.
- Bicara dengan Raihan dalam bahasa Indonesia, singkat, hasilnya di depan.

## Aturan yang berlaku

Ini ringkasannya. Rinciannya di [panduan/genre-dan-gaya.md](panduan/genre-dan-gaya.md) dan [panduan/sampul.md](panduan/sampul.md). Aturan lengkapnya di repo privat `kantong-kiri-privat`, `kerja/keputusan-raihan.md`; kalau berbeda, yang di sana yang benar.
Catatan kerja dipisah per peran (produksi, penayangan, analisa) di repo privat, folder `tim/`. Mulai dari `tim/ALUR-KERJA.md`.

- Enam genre. Genre 1 sampai 3 anime 2.5D, genre 4 dan 6 Pak Kantong 2.5D, genre 5 horor di repo lain.
- Dua tokoh tetap: Pak Kantong, dan Upi yang selalu bertanya "kok bisa?".
- 13 karakter anime yang disetujui. Wajah dalam satu video harus berbeda.
- Gambar dulu, baru video: gambar kunci dinilai Raihan sekaligus per kelompok video. Sekitar 3 latar per video.
- Pembuka video dibuat bikin penasaran: hal yang janggal, pertanyaan, satu petunjuk, jawabannya belakangan. Berlaku untuk video yang dibuat mulai 3 Januari 2027; yang sudah terjadwal tidak diubah. Aturannya di `panduan/genre-dan-gaya.md` bagian Pembuka.
- **Latar kartun 3D, mulai 3 Januari 2027:** satu dari dua video harian memakai latar 3D bergaya kartun (bukan realistis), yang satu lagi tetap latar lukisan. Upi dan warga tetap 2D di keduanya. Tempat yang belum ada di pustaka 2D langsung dibangun dalam 3D. Setiap bagian 3D baru wajib masuk daftar bertag di `animasi2d/anime/pustaka/`. Caranya di [panduan/latar-3d.md](panduan/latar-3d.md).
- Suara langsung ElevenLabs, sekali saja setelah naskah final. Pengecualian: cerita lele jadi ketua RT (Short 70) dicoba dengan suara gratis dulu.
- Video di Cloudflare R2 disimpan paling lama 7 hari sesudah tayang, bahan ringannya tetap. Pemakaian R2 tidak boleh lewat 10 GB. Rinciannya di [r2/README.md](r2/README.md).
- **Video tidak boleh terlihat publik di GitHub** (Raihan, 24 Des). Render baru selalu lewat `r2/render.py`: videonya privat di R2, dan yang lewat GitHub hanya salinan terkunci yang terhapus setelah sehari. Video tidak pernah ditaruh terbuka di cabang.
- Stok video paling banyak untuk dua minggu ke depan. Sesudah stok itu aman, cukup dua video baru per hari.
- Sampul berisi hook: benda, angka, pertanyaan. Tanpa pita biru tua. Sampul video lama yang diposting ulang di TikTok mengikuti gaya isi videonya; sampul video baru selalu 2.5D.
- Di genre 6, "selamat" hanya sekali di akhir solusi. Topiknya bergantian.
- Setiap angka punya sumber yang dibuka sendiri. Omzet bukan untung.

**Jam tayang (WIB):**

| Platform | Jam |
|---|---|
| YouTube | 12.00 dan 17.00 tiap hari (sebelum 27 Des: 18.00) |
| TikTok | 12.00 dan 17.00 sama dengan YouTube, 21.00 satu video lama |
| Instagram | 12.00 dan 17.00 (sebelum 28 Des: 18.00) sama dengan YouTube. 21.00 hanya kalau ada video yang belum tayang di sana |
| Facebook (Halaman Kantong Cerita) | 12.00 dan 17.00 sama dengan YouTube, dengan izin yang menyebut Facebook. 21.00 satu video lama, Kamis kosong |
| TikTok, Kamis 21.00 | Khusus horor. Video lama melewati hari Kamis |

Slot kedua dipindah dari 18.00 ke 17.00 di semua platform atas permintaan Raihan (27 Des). Jadwal dan antrean yang sudah ada ikut dipindah.

**Percobaan panjang video, mulai Selasa 5 Januari:** video slot 12.00 dibuat 30 sampai 40 detik, slot 17.00 tetap sekitar 1 menit. Raihan menyetujui percobaan di satu slot per hari; tanggal mulai dan panjang detiknya ditentukan Claude dan sudah disampaikan ke Raihan. Hasilnya dibandingkan di analisa mingguan, dengan video 12.00 yang isinya sejenis. Short 43 (8 Januari) dan 45 (15 Januari) sudah jadi sebelum percobaan ini, jadi panjangnya tidak diubah.

Izin horor cukup satu kali per episode. Kalau sudah diberikan waktu episodenya diserahkan, tidak ditanyakan lagi.
Horor pertama sudah diizinkan Raihan (24 Des) untuk TikTok **Kamis 31 Desember 21.00**. Jangan isi slot itu dengan video lain. Horor kedua (`h02`) juga sudah boleh tayang di TikTok, **Kamis 7 Januari 21.00**. Horor ketiga (`h03`) juga sudah boleh tayang di TikTok, **Kamis 14 Januari 21.00**, dan horor keempat (`h04`), **Kamis 21 Januari 2027 21.00**. `h02` sampai `h04` sudah ada di antrean. Status keempatnya muncul di tabel TikTok di bawah setelah masuk Buffer.

Reels Halaman Facebook sudah terbukti tayang sendiri: yang pertama 29 Desember 21.00, dan link-nya ada di [catatan](facebook/status-facebook.jsonl).

## Status dan jadwal

Sumbernya [catatan YouTube](youtube/status-unggahan.jsonl), [catatan TikTok](tiktok/status-tiktok.jsonl), [antrean TikTok](tiktok/antrean.txt), dan [rencana](rencana.txt). Setelah jam tayang, pastikan lagi dengan `youtube.yml` aksi=daftar dan `tiktok.yml` aksi=status.

<!-- OTOMATIS: jangan diubah tangan -->

*Disusun otomatis Sab 2 Jan 2027 21.53 WIB oleh `scripts/handoff.py`. Sumbernya catatan di repo, bukan YouTube atau TikTok langsung.*

### Terjadwal di YouTube

| Tayang (WIB) | Video | id |
|---|---|---|
| Min 3 Jan 12.00 | Jebakan Nyamuk dari Botol Bekas, Jangan Lupa Langkah Terakhir | `LHdi4tJf2H8` |
| Min 3 Jan 17.00 | Ojek Payung Pernah Dibayar Rp250 Ribu, Biasanya Berapa? | `vwtLiIUd1lo` |
| Sen 4 Jan 12.00 | Sepatu Bata Bukan Merek Indonesia? Ini Asal Namanya | `-VNMkWJsRVI` |
| Sen 4 Jan 17.00 | Uang Kebon: Gaji Kuli Zaman Belanda yang Cuma Laku di Satu Warung | `AgOPU2mUcdQ` |
| Sel 5 Jan 12.00 | Penghasilan Tukang Cukur Sehari, dan Kenapa Banyak dari Garut | `aRgw8ho0gaA` |
| Sel 5 Jan 17.00 | Kenapa Tiang Rumah Panggung Nggak Ditanam? | `sO3-0ojLjEM` |
| Rab 6 Jan 12.00 | Harga Bensin 1999 Cuma Rp1.000, Dulu Lebih Enak? | `IBKbyvawqtw` |
| Rab 6 Jan 17.00 | Bikin Tempe Sendiri: Kenapa Bungkusnya Harus Ditusuk? | `RZpprPm3O60` |
| Kam 7 Jan 12.00 | Uang Kain Buton: Dipalsukan, Hukumannya Mati | `QoE5ZPBuqSU` |
| Kam 7 Jan 17.00 | Untung Konter Pulsa Cuma Rp1.000, Kok Bisa Punya 8 Pegawai? | `n9qq9Y2wj00` |
| Jum 8 Jan 12.00 | Helm Bekas Jatuh Masih Mulus, Kok Harus Diganti? | `mQiI-R3dYho` |
| Jum 8 Jan 17.00 | Penghasilan Tukang Sol Sepatu: Dulu Sehari Setengah Gram Emas | `AENdHcGxpOY` |
| Sab 9 Jan 12.00 | Odol Itu Ternyata Nama Merek, Bukan Pasta Gigi | `SGRLANAmkg4` |
| Sab 9 Jan 17.00 | Bikin Telur Asin di Rumah, Kok Bisa Asin Sampai Dalam? | `TtFTIH30314` |
| Min 10 Jan 12.00 | Jualan Cilok, Nabung Rp10 Ribu Sehari, Bisa Naik Haji? | `pFF0yqWfeDM` |
| Min 10 Jan 17.00 | Kopi Kapal Api: Berani Utang Demi Mesin Seharga 80 Kali Lipat | `19pREH6Tx2I` |
| Sen 11 Jan 12.00 | Uang Rp500 Gambar Monyet, Masih Laku Nggak Sekarang? | `CozuPTgItek` |
| Sen 11 Jan 17.00 | Kenapa Rel Kereta Penuh Kerikil? Batunya Sengaja Dipecah | `SJr1XZqwZf8` |
| Sel 12 Jan 12.00 | Kembalian Diganti Permen, Boleh Ditolak Nggak? | `xDtowCAjOU4` |
| Sel 12 Jan 17.00 | Mesin ATM Pertama Belum Pakai Kartu, Terus Pakai Apa? | `BUkVznkFFzs` |
| Jum 15 Jan 12.00 | Kenapa Karet Pintu Kulkas Ada Magnetnya? | `LDjnuOq-kY8` |
| Min 17 Jan 17.00 | Obat Nyamuk Bakar Dulunya Lurus, Kok Jadi Melingkar? | `-N3OGY96cVU` |

### TikTok, sudah masuk Buffer (10 dari 10 tempat)

| Tayang (WIB) | Post |
|---|---|
| Sab 2 Jan 17.00 | [s48-aqua](tiktok/post/s48-aqua.md) (jamnya sudah lewat, jalankan aksi=status) |
| Sab 2 Jan 21.00 | [s13-lele](tiktok/post/s13-lele.md) (jamnya sudah lewat, jalankan aksi=status) |
| Min 3 Jan 12.00 | [s49-jebakan-nyamuk](tiktok/post/s49-jebakan-nyamuk.md) |
| Min 3 Jan 17.00 | [s50-ojek-payung](tiktok/post/s50-ojek-payung.md) |
| Min 3 Jan 21.00 | [s05-krismon](tiktok/post/s05-krismon.md) |
| Sen 4 Jan 12.00 | [s51-sepatu-bata](tiktok/post/s51-sepatu-bata.md) |
| Sen 4 Jan 17.00 | [s52-uang-kebon](tiktok/post/s52-uang-kebon.md) |
| Sen 4 Jan 21.00 | [s16-kopi](tiktok/post/s16-kopi.md) |
| Sel 5 Jan 12.00 | [s53-tukang-cukur](tiktok/post/s53-tukang-cukur.md) |
| Sel 5 Jan 17.00 | [s42-rumah-panggung](tiktok/post/s42-rumah-panggung.md) |

### TikTok, sudah diizinkan dan menunggu tempat di Buffer

| Tayang (WIB) | Post |
|---|---|
| Sel 5 Jan 21.00 | [s19-gorengan](tiktok/post/s19-gorengan.md) |
| Rab 6 Jan 12.00 | [s54-harga-bensin](tiktok/post/s54-harga-bensin.md) |
| Rab 6 Jan 17.00 | [s55-bikin-tempe](tiktok/post/s55-bikin-tempe.md) |
| Rab 6 Jan 21.00 | [s20-ojol](tiktok/post/s20-ojol.md) |
| Kam 7 Jan 12.00 | [s56-uang-kain-buton](tiktok/post/s56-uang-kain-buton.md) |
| Kam 7 Jan 17.00 | [s57-konter-pulsa](tiktok/post/s57-konter-pulsa.md) |
| Kam 7 Jan 21.00 | [h02](tiktok/post/h02.md) |
| Jum 8 Jan 12.00 | [s43-helm](tiktok/post/s43-helm.md) |
| Jum 8 Jan 17.00 | [s58-sol-sepatu](tiktok/post/s58-sol-sepatu.md) |
| Jum 8 Jan 21.00 | [s21-koin](tiktok/post/s21-koin.md) |
| Sab 9 Jan 12.00 | [s59-odol](tiktok/post/s59-odol.md) |
| Sab 9 Jan 17.00 | [s60-telur-asin](tiktok/post/s60-telur-asin.md) |
| Sab 9 Jan 21.00 | [s31-gerobak-gorengan](tiktok/post/s31-gerobak-gorengan.md) |
| Min 10 Jan 12.00 | [s61-cilok-haji](tiktok/post/s61-cilok-haji.md) |
| Min 10 Jan 17.00 | [s62-kapal-api](tiktok/post/s62-kapal-api.md) |
| Min 10 Jan 21.00 | [s22-kurir](tiktok/post/s22-kurir.md) |
| Sen 11 Jan 12.00 | [s63-uang-500-orang-utan](tiktok/post/s63-uang-500-orang-utan.md) |
| Sen 11 Jan 17.00 | [s64-kerikil-rel](tiktok/post/s64-kerikil-rel.md) |
| Sel 12 Jan 12.00 | [s65-kembalian-permen](tiktok/post/s65-kembalian-permen.md) |
| Sel 12 Jan 17.00 | [s44-mesin-atm](tiktok/post/s44-mesin-atm.md) |
| Kam 14 Jan 21.00 | [h03](tiktok/post/h03.md) |
| Jum 15 Jan 12.00 | [s45-kulkas](tiktok/post/s45-kulkas.md) |
| Min 17 Jan 17.00 | [s202-obat-nyamuk](tiktok/post/s202-obat-nyamuk.md) |
| Kam 21 Jan 21.00 | [h04](tiktok/post/h04.md) |

### Instagram, sudah diizinkan

| Tayang (WIB) | Reel | Keadaan |
|---|---|---|
| Min 3 Jan 12.00 | [s49-jebakan-nyamuk](instagram/post/s49-jebakan-nyamuk.md) | di Buffer |
| Min 3 Jan 17.00 | [s50-ojek-payung](instagram/post/s50-ojek-payung.md) | di Buffer |
| Sen 4 Jan 12.00 | [s51-sepatu-bata](instagram/post/s51-sepatu-bata.md) | di Buffer |
| Sen 4 Jan 17.00 | [s52-uang-kebon](instagram/post/s52-uang-kebon.md) | di Buffer |
| Sel 5 Jan 12.00 | [s53-tukang-cukur](instagram/post/s53-tukang-cukur.md) | di Buffer |
| Sel 5 Jan 17.00 | [s42-rumah-panggung](instagram/post/s42-rumah-panggung.md) | di Buffer |
| Rab 6 Jan 12.00 | [s54-harga-bensin](instagram/post/s54-harga-bensin.md) | di Buffer |
| Rab 6 Jan 17.00 | [s55-bikin-tempe](instagram/post/s55-bikin-tempe.md) | di Buffer |
| Kam 7 Jan 12.00 | [s56-uang-kain-buton](instagram/post/s56-uang-kain-buton.md) | di Buffer |
| Kam 7 Jan 17.00 | [s57-konter-pulsa](instagram/post/s57-konter-pulsa.md) | menunggu tempat di Buffer |
| Jum 8 Jan 12.00 | [s43-helm](instagram/post/s43-helm.md) | menunggu tempat di Buffer |
| Jum 8 Jan 17.00 | [s58-sol-sepatu](instagram/post/s58-sol-sepatu.md) | menunggu tempat di Buffer |
| Sab 9 Jan 12.00 | [s59-odol](instagram/post/s59-odol.md) | menunggu tempat di Buffer |
| Sab 9 Jan 17.00 | [s60-telur-asin](instagram/post/s60-telur-asin.md) | menunggu tempat di Buffer |
| Min 10 Jan 12.00 | [s61-cilok-haji](instagram/post/s61-cilok-haji.md) | menunggu tempat di Buffer |
| Min 10 Jan 17.00 | [s62-kapal-api](instagram/post/s62-kapal-api.md) | menunggu tempat di Buffer |
| Sen 11 Jan 12.00 | [s63-uang-500-orang-utan](instagram/post/s63-uang-500-orang-utan.md) | menunggu tempat di Buffer |
| Sen 11 Jan 17.00 | [s64-kerikil-rel](instagram/post/s64-kerikil-rel.md) | menunggu tempat di Buffer |
| Sel 12 Jan 12.00 | [s65-kembalian-permen](instagram/post/s65-kembalian-permen.md) | menunggu tempat di Buffer |
| Sel 12 Jan 17.00 | [s44-mesin-atm](instagram/post/s44-mesin-atm.md) | menunggu tempat di Buffer |
| Jum 15 Jan 12.00 | [s45-kulkas](instagram/post/s45-kulkas.md) | menunggu tempat di Buffer |
| Min 17 Jan 17.00 | [s202-obat-nyamuk](instagram/post/s202-obat-nyamuk.md) | menunggu tempat di Buffer |

Sudah tayang di Instagram: 44 Reels. Link-nya di [catatan](instagram/status-instagram.jsonl).

### Facebook, sudah diizinkan

| Tayang (WIB) | Reel | Keadaan |
|---|---|---|
| Sab 2 Jan 21.00 | [s24-parkir](facebook/post/s24-parkir.md) | di Buffer |
| Min 3 Jan 12.00 | [s49-jebakan-nyamuk](instagram/post/s49-jebakan-nyamuk.md) | di Buffer |
| Min 3 Jan 17.00 | [s50-ojek-payung](instagram/post/s50-ojek-payung.md) | di Buffer |
| Min 3 Jan 21.00 | [s07-seribu-jadi-satu](facebook/post/s07-seribu-jadi-satu.md) | di Buffer |
| Sen 4 Jan 12.00 | [s51-sepatu-bata](instagram/post/s51-sepatu-bata.md) | di Buffer |
| Sen 4 Jan 17.00 | [s52-uang-kebon](instagram/post/s52-uang-kebon.md) | di Buffer |
| Sen 4 Jan 21.00 | [s23-pisang](facebook/post/s23-pisang.md) | di Buffer |
| Sel 5 Jan 12.00 | [s53-tukang-cukur](instagram/post/s53-tukang-cukur.md) | di Buffer |
| Sel 5 Jan 17.00 | [s42-rumah-panggung](instagram/post/s42-rumah-panggung.md) | di Buffer |
| Sel 5 Jan 21.00 | [s21-koin](facebook/post/s21-koin.md) | menunggu tempat di Buffer |
| Rab 6 Jan 12.00 | [s54-harga-bensin](instagram/post/s54-harga-bensin.md) | menunggu tempat di Buffer |
| Rab 6 Jan 17.00 | [s55-bikin-tempe](instagram/post/s55-bikin-tempe.md) | menunggu tempat di Buffer |
| Kam 7 Jan 12.00 | [s56-uang-kain-buton](instagram/post/s56-uang-kain-buton.md) | menunggu tempat di Buffer |
| Kam 7 Jan 17.00 | [s57-konter-pulsa](instagram/post/s57-konter-pulsa.md) | menunggu tempat di Buffer |
| Jum 8 Jan 12.00 | [s43-helm](instagram/post/s43-helm.md) | menunggu tempat di Buffer |
| Jum 8 Jan 17.00 | [s58-sol-sepatu](instagram/post/s58-sol-sepatu.md) | menunggu tempat di Buffer |
| Sab 9 Jan 12.00 | [s59-odol](instagram/post/s59-odol.md) | menunggu tempat di Buffer |
| Sab 9 Jan 17.00 | [s60-telur-asin](instagram/post/s60-telur-asin.md) | menunggu tempat di Buffer |
| Min 10 Jan 12.00 | [s61-cilok-haji](instagram/post/s61-cilok-haji.md) | menunggu tempat di Buffer |
| Min 10 Jan 17.00 | [s62-kapal-api](instagram/post/s62-kapal-api.md) | menunggu tempat di Buffer |
| Sen 11 Jan 12.00 | [s63-uang-500-orang-utan](instagram/post/s63-uang-500-orang-utan.md) | menunggu tempat di Buffer |
| Sen 11 Jan 17.00 | [s64-kerikil-rel](instagram/post/s64-kerikil-rel.md) | menunggu tempat di Buffer |
| Sel 12 Jan 12.00 | [s65-kembalian-permen](instagram/post/s65-kembalian-permen.md) | menunggu tempat di Buffer |
| Sel 12 Jan 17.00 | [s44-mesin-atm](instagram/post/s44-mesin-atm.md) | menunggu tempat di Buffer |
| Jum 15 Jan 12.00 | [s45-kulkas](instagram/post/s45-kulkas.md) | menunggu tempat di Buffer |
| Min 17 Jan 17.00 | [s202-obat-nyamuk](instagram/post/s202-obat-nyamuk.md) | menunggu tempat di Buffer |

### Rencana, belum dijadwalkan

| Slot usulan | Video | Naskah | Suara final | Adegan | Paket unggah | Keadaan |
|---|---|---|---|---|---|---|
| Rab 13 Jan 12.00 | short-66-tutup-pulpen | repo privat | belum | belum | repo privat | naskah, paket, dan gambar jadi di repo privat, gambar disetujui 29 Des, video boleh dibuat |
| Rab 13 Jan 17.00 | short-67-uang-pertama-1946 | repo privat | belum | belum | repo privat | naskah, paket, dan gambar jadi di repo privat, gambar disetujui 29 Des, video boleh dibuat |
| Kam 14 Jan 12.00 | short-68-kopiko-luar-angkasa | repo privat | belum | belum | repo privat | naskah, paket, dan gambar jadi di repo privat, gambar disetujui 29 Des, video boleh dibuat |
| Kam 14 Jan 17.00 | short-69-bikin-tauge | repo privat | belum | belum | repo privat | naskah, paket, dan gambar jadi di repo privat, gambar disetujui 29 Des, video boleh dibuat |
| Jum 15 Jan 17.00 | short-71-koin-kerokan-benggol | repo privat | belum | belum | repo privat | naskah, paket, dan gambar jadi di repo privat, gambar disetujui 2 Jan, video boleh dibuat |
| Sab 16 Jan 12.00 | short-72-cap-lang-jerman | repo privat | belum | belum | repo privat | naskah, paket, dan gambar jadi di repo privat, gambar disetujui 2 Jan, video boleh dibuat |
| Sab 16 Jan 17.00 | short-73-nasgor-keliling | ada | ada | ada | ada | video jadi 2 Jan, latar 3D kartun, menunggu izin tayang dari Raihan |
| Min 17 Jan 12.00 | short-74-gerigi-koin | repo privat | belum | belum | repo privat | naskah, paket, dan gambar jadi di repo privat, gambar disetujui 2 Jan, video boleh dibuat |

### Slot kosong, 14 hari ke depan

"Penuh" ikut menghitung rencana dan berkas post yang belum jadi atau belum diizinkan. Yang pasti tayang hanya yang ada di tabel terjadwal dan antrean.

| Tanggal | YouTube | TikTok |
|---|---|---|
| Sen 11 Jan | penuh | 21.00 |
| Sel 12 Jan | penuh | 21.00 |
| Rab 13 Jan | penuh | 21.00 |
| Jum 15 Jan | penuh | 21.00 |

### Sudah tayang

<details><summary>YouTube, 45 video (menurut jam jadwal di catatan)</summary>

| Tayang (WIB) | Video | id |
|---|---|---|
| Sab 2 Jan 17.00 | Aqua Dulu Lebih Mahal dari Bensin, Kok Bisa Laku? | `Fg0lrpejdN8` |
| Sab 2 Jan 12.00 | Kenapa Pipa WC Sengaja Dibengkokin? Ini Rahasianya | `BeGLEfROkJ8` |
| Jum 1 Jan 17.00 | Kenapa Celengan Bentuknya Babi? Jejaknya Ada di Majapahit | `GdjRnibwasI` |
| Jum 1 Jan 12.00 | Gaji Pasukan Oranye: 91 Ton Sampah Tahun Baru Bersih Sebelum Subuh | `mMu__gXhIBU` |
| Kam 31 Des 19.00 | Desember Artinya Sepuluh, Kok Jadi Bulan ke-12? | `A7fv0eZvQaM` |
| Kam 31 Des 17.00 | Jualan Jagung Tahun Baru: 1 Ton Habis Sehari, Untungnya? | `y6vQn1w7MjM` |
| Kam 31 Des 12.00 | Ternak Lele di Ember 80 Liter, Atasnya Panen Kangkung | `dbc9-CgxLQw` |
| Rab 30 Des 17.00 | Kaleng Khong Guan: Kenapa Ayahnya Nggak Ada? | `JOOn26is0jA` |
| Rab 30 Des 12.00 | Indomie Awalnya Bukan Buatan Indofood, Ini Pembuatnya | `StMr0M40lpU` |
| Sel 29 Des 17.00 | Uang Plastik Rp100 Ribu 1999, Kenapa Balik ke Kertas? | `fjCXdnfq5Qs` |
| Sel 29 Des 12.00 | Halaman Becek Tiap Hujan? Bikin Lubang Biopori 1 Meter | `0M7xYnRxqVE` |
| Sen 28 Des 17.00 | Penghasilan Tukang Jahit Keliling: Rp50 Ribu Sehari, Kadang Nol | `Zjed67f2qtY` |
| Sen 28 Des 12.00 | Jualan Pentol Modal Rp3,5 Juta, Benar Laku 300 Cup Sehari? | `IQcMz6nIbeU` |
| Min 27 Des 17.00 | Untung Starling Kopi Keliling Sehari, Modal Rp3 Juta | `uhpmSr_yhus` |
| Min 27 Des 12.00 | Cara Bersihin Kipas Angin Sampai Tuntas, 7 Langkah | `i9in4Qh3o4Q` |
| Sab 26 Des 18.00 | Gaji Guru Honorer Ternyata Segini, 1 dari 5 di Bawah Rp500 Ribu | `6YK0Qt36qBE` |
| Sab 26 Des 12.00 | Untung Jasa Cuci Sepatu per Pasang, Modal Rp2 Juta | `0iQHYiMW7xs` |
| Jum 25 Des 18.00 | Uang Digunting Jadi Dua, Kisah Gunting Syafruddin 1950 | `bAmySctZ2Yc` |
| Jum 25 Des 12.00 | 1 Kilo Maggot Habiskan Sampai 10 Kilo Sampah Sehari | `AUj5_l7JZRk` |
| Kam 24 Des 18.00 | Penghasilan Tukang Parkir Minimarket Sehari, Rp2.000 x 100 Motor | `o9oErzJ_T6w` |
| Kam 24 Des 12.00 | Pisang Keju Rp10 Ribu Laku 700 Porsi Sehari, Dulu Kuli Bata | `sNFJKZVRZ0M` |
| Rab 23 Des 18.00 | Kurir Paket Dibayar Segini per Paket, Cuma Rp2.000? | `skCXQgsA3k0` |
| Rab 23 Des 15.00 | Rahasia Gerobak Gorengan Biar Laris Sampai Malam | `whwBxFZjqTE` |
| Rab 23 Des 12.00 | Koin Rp1.000 Kelapa Sawit Sudah Tidak Berlaku, Masih Bisa Ditukar? | `TDhFXr3w_8k` |
| Sel 22 Des 18.00 | Penghasilan Ojol Sehari Ternyata Segini, 73% di Bawah Rp100 Ribu | `_AlnPN2DvtA` |
| Sel 22 Des 12.00 | Omzet Gorengan Sehari Bisa Rp2 Juta dari 1 Gerobak | `v2nuJ9r2l8k` |
| Sen 21 Des 18.00 | Omzet Warung Madura 150 Juta Sebulan, Untungnya Berapa? | `P_0SWKApRl0` |
| Sen 21 Des 12.00 | Kopi Susu Rp25 Ribu Tiap Hari = Rp6,6 Juta Setahun | `759X1wGI17o` |
| Min 20 Des 18.00 | Krismon 1998 dalam 60 Detik | `UubCVOS9x-I` |
| Min 20 Des 12.00 | Cara Bikin Kolam Terpal Lele, Jangan Lewatkan Ini | `kMOXLO-8dSk` |
| Sab 19 Des 19.00 | Siapa Bilang Warung Madura Sepi? Ini Hitungan Omzet Aslinya! | `BYykpB1TmMQ` |
| Sab 19 Des 18.00 | Modal Laundry Kiloan di Bawah Rp4 Juta, Isinya Apa? | `VcrnHNzOeBk` |
| Sab 19 Des 12.00 | Untung Warmindo Sebulan Ternyata Segini | `7mWGpHJtbkw` |
| Jum 18 Des 18.00 | Uang Merah vs Uang Putih: Perang Uang 1946 | `8Z-ZbVAq3sE` |
| Jum 18 Des 12.00 | Cara Bikin Kompos Keranjang dari Sisa Dapur | `erUC75ntWK4` |
| Kam 17 Des 18.00 | Kenapa Gaji Naik Tapi Tetap Bokek? | `H-w0oYzXZGc` |
| Kam 17 Des 12.00 | Sayur Paling Cepat Panen di Rumah, Ternyata Ini | `auyZ_ljxFos` |
| Rab 16 Des 18.00 | Beda Sanering dan Redenominasi dalam 40 Detik | `2Y1usbYp_nk` |
| Rab 16 Des 15.00 | Untung Es Teh Jumbo: 20 Gelas Pertama Belum Untung | `xg1PSroPF1U` |
| Sel 15 Des 18.00 | Cara Tanam Sayur di Paralon, 1 Pipa 10 Tanaman | `Kn-imFliBpk` |
| Sel 15 Des 17.12 | Modal Bakso Rp200 Ribu, Omzet Rp27 Juta Sebulan | `GpGW_gr3rCU` |
| Sen 14 Des 19.00 | Gaji Penjaga Warung Madura Ternyata Segini | `S_a-xkfAHv4` |
| Sen 14 Des 13.48 | Kalau Rp1.000 Jadi Rp1, Gaji Kamu Turun? | `MWTKahgVY3A` |
| Min 13 Des 18.08 | Kenapa Rupiah Punya Banyak Angka Nol? | `Hulh7Kts5Pg` |
| Min 13 Des 15.10 | Untung Jualan Air Galon Isi Ulang Ternyata Segini | `jIAJ6ZtVKPI` |

</details>

<details><summary>TikTok, 35 video (menurut Buffer)</summary>

| Tayang (WIB) | Post | Link |
|---|---|---|
| Sab 2 Jan 12.00 | s41-wc-rumah | https://tiktok.com/@kantongceritaid/video/7726071264623824136 |
| Jum 1 Jan 21.00 | s17-laundry | https://tiktok.com/@kantongceritaid/video/7725840134905597190 |
| Jum 1 Jan 17.00 | s47-celengan | https://tiktok.com/@kantongceritaid/video/7725777744960703751 |
| Jum 1 Jan 12.00 | s46-gaji-oranye | https://www.tiktok.com/@kantongceritaid/video/7725700107924016404?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Kam 31 Des 21.00 | h01-palasik | https://www.tiktok.com/@kantongceritaid/video/7725469184083234069?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Kam 31 Des 19.00 | s201-desember | https://www.tiktok.com/@kantongceritaid/video/7725436887464299796?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Kam 31 Des 17.00 | s40-jagung | https://www.tiktok.com/@kantongceritaid/video/7725406666807659797?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Kam 31 Des 12.00 | s39-lele-ember | https://www.tiktok.com/@kantongceritaid/video/7725328909390187783?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Rab 30 Des 21.00 | s15b-kompos-3d | https://www.tiktok.com/@kantongceritaid/video/7725098083201109254?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Rab 30 Des 17.00 | s38-khong-guan | https://www.tiktok.com/@kantongceritaid/video/7725035550524116245?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Rab 30 Des 12.00 | s37-indomie | https://www.tiktok.com/@kantongceritaid/video/7724957931011050758?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Sel 29 Des 21.00 | s03-gaji-bokek | https://www.tiktok.com/@kantongceritaid/video/7724726800634432788?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Sel 29 Des 17.00 | s36-uang-plastik | https://www.tiktok.com/@kantongceritaid/video/7724664455497272596?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Sel 29 Des 12.00 | s35-biopori | https://www.tiktok.com/@kantongceritaid/video/7724586656786943284?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Sen 28 Des 21.00 | s14-uang | https://www.tiktok.com/@kantongceritaid/video/7724355853930859794?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Sen 28 Des 17.00 | s34-penjahit | https://www.tiktok.com/@kantongceritaid/video/7724293401348164870?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Sen 28 Des 12.00 | s33-pentol | https://www.tiktok.com/@kantongceritaid/video/7724215603401198855?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Min 27 Des 21.00 | s08-sanering | https://www.tiktok.com/@kantongceritaid/video/7723984705183403265?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Min 27 Des 17.00 | s32-kopikeliling | https://www.tiktok.com/@kantongceritaid/video/7723922138092129556?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Min 27 Des 12.00 | s25-kipas | https://www.tiktok.com/@kantongceritaid/video/7723844472932437268?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Sab 26 Des 21.00 | s10-sayur-cepat | https://www.tiktok.com/@kantongceritaid/video/7723613289954954516?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Sab 26 Des 18.00 | s29-guru | https://www.tiktok.com/@kantongceritaid/video/7723566735688764673?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Sab 26 Des 12.00 | s28-cucisepatu | https://www.tiktok.com/@kantongceritaid/video/7723473292346133767?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Jum 25 Des 21.00 | s18-warmindo | https://www.tiktok.com/@kantongceritaid/video/7723241946931531029?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Jum 25 Des 18.00 | s27-gunting | https://www.tiktok.com/@kantongceritaid/video/7723195482180242709?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Jum 25 Des 12.00 | s26-maggot | https://www.tiktok.com/@kantongceritaid/video/7723102240470355221?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Kam 24 Des 21.00 | s12-esteh | https://www.tiktok.com/@kantongceritaid/video/7722870409103772929?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Kam 24 Des 18.00 | s24-parkir | https://www.tiktok.com/@kantongceritaid/video/7722824044197793042?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Kam 24 Des 15.00 | s11-bakso | https://www.tiktok.com/@kantongceritaid/video/7722777439616634113?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Kam 24 Des 15.00 | s09-paralon | https://www.tiktok.com/@kantongceritaid/video/7722777410982120756?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Kam 24 Des 15.00 | s06-penjaga-warung | https://www.tiktok.com/@kantongceritaid/video/7722777430330494260?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Kam 24 Des 12.00 | s23-pisang | https://www.tiktok.com/@kantongceritaid/video/7722730855680036117?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Rab 23 Des 22.00 | s07-seribu-jadi-satu | https://www.tiktok.com/@kantongceritaid/video/7722514631528434950?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Rab 23 Des 21.00 | s01-nol-rupiah | https://www.tiktok.com/@kantongceritaid/video/7722498965077347592?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |
| Rab 23 Des 20.00 | s02-galon | https://www.tiktok.com/@kantongceritaid/video/7722483517787098420?utm_campaign=tt4d_open_api&utm_source=7103819247981182978 |

</details>

<!-- /OTOMATIS -->

## Yang menunggu Raihan dan yang harus dilanjutkan

Sejak 29 Desember 2026 ada di repo privat `kantong-kiri-privat`: yang menunggu Raihan di `kerja/terbuka.md`, yang harus dilanjutkan di `tim/<peran>/CATATAN.md`. Perbarui di sana, bukan di sini.
Naskah dan paket unggah yang videonya belum mulai dibuat (sekarang Short 66 sampai 69, 71, 72, dan 74) juga di sana, folder `belum-tayang/`. Cara memindahkannya ke sini saat suaranya mau dibuat ada di README folder itu.

Keadaan per 2 Januari 2027:

- **Sudah diizinkan di YouTube, TikTok, Instagram, dan Facebook:** Short 60 sampai 65 (9 Januari 17.00 sampai 12 Januari 12.00) dan obat nyamuk bakar, `s202` (17 Januari 17.00). Semuanya sudah terjadwal atau mengantre, lihat tabel di atas.
- **Gambar sudah disetujui, video boleh dibuat:** Short 66 sampai 69, 71, 72, dan 74, dua per hari. Berikutnya Short 66 dan 67. Izin tayangnya belum ada.
- **Video jadi, izin tayang belum ada:** Short 73 nasgor keliling, video pertama berlatar 3D, rencananya 16 Januari 17.00. Izinnya ditanyakan di permintaan harian 3 Januari. Jangan diunggah atau dijadwalkan sebelum itu.

## Cara kerja

Langkah demi langkah ada di [panduan/produksi.md](panduan/produksi.md): naskah, suara, adegan anime, adegan Pak Kantong, cek, render, izin, YouTube, TikTok, dan sesudahnya.

**Sebelum menggambar apa pun, cari di daftar gambar:** `node animasi2d/anime/pustaka/cari.js "pasar pagi, payung"`. Benda, latar, pose, ekspresi, dan baju dari video lama tinggal dipanggil namanya mulai Short 48, jadi tidak perlu membaca ulang kode video lama. Short 48 sudah dibuat utuh dengan cara ini, dan video berikutnya mengikutinya. Gambar baru yang bisa dipakai lagi wajib masuk daftar itu, caranya di [pustaka/README.md](animasi2d/anime/pustaka/README.md).

| Pekerjaan | Workflow di GitHub Actions |
|---|---|
| Suara ElevenLabs (memakai kredit) | `narasi.yml` dengan isian `nama` |
| Cek suara terhadap naskah | `cek-narasi.yml` |
| Cek frame dan render video baru | `video-draf.yml`. Render dijalankan lewat `r2/render.py`, hasilnya selalu privat |
| Lukis latar anime | `lukis-latar.yml` |
| Unggah dan jadwalkan YouTube | `youtube.yml` |
| Simpan video privat di R2, dan rapikan sesuai aturan 7 hari | `r2.yml`, dan `r2-rapikan.yml` yang jalan sendiri |
| Jadwalkan TikTok | `tiktok.yml`, juga jalan sendiri enam kali sehari, tapi GitHub sering terlambat berjam-jam. Tayangnya tidak ikut telat, karena Buffer memegang sekitar 3 hari ke depan |
| Jadwalkan Reels Instagram | `instagram.yml`, juga jalan sendiri 12.27, 18.27, 21.27 |
| Jadwalkan Reels Halaman Facebook | `facebook.yml`, juga jalan sendiri 12.47 dan 17.47. `facebook-catat.yml` (21.47) hanya mencatat yang sudah tayang. Lihat [facebook/README.md](facebook/README.md) |
| Memperbarui status di berkas ini | `handoff.yml`, jalan sendiri setelah catatan berubah |

## Secret yang dibutuhkan

Hanya namanya. Isinya tidak pernah ditulis di repo, chat, atau log. Secret tetap ada di repo ini, jadi pindah akun Claude tidak perlu memasangnya lagi.

| Nama | Tempat | Untuk |
|---|---|---|
| `ELEVENLABS_API_KEY` | Settings > Secrets and variables > Actions | Suara |
| `BUFFER_API_KEY` | Settings > Secrets and variables > Actions | TikTok, Instagram, dan Facebook |
| `R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID`, `R2_SECRET_ACCESS_KEY` | Settings > Secrets and variables > Actions | Video privat di R2, bucket `kantong-cerita` |
| `YOUTUBE_CLIENT_JSON`, `YOUTUBE_TOKEN_JSON` | Settings > Environments > `youtube-unggah` | YouTube |
| `PRIVAT_TOKEN` | Settings > Secrets and variables > Actions | `catat-privat.yml`. Belum dipasang per 29 Des, dan tanpa itu workflow-nya tidak melakukan apa-apa |

Kalau izin YouTube habis, Raihan menjalankan `python youtube/youtube-izin.py --ke-github` di komputernya.

## Yang tidak ada di repo ini

| Apa | Di mana | Kalau hilang |
|---|---|---|
| Video final Short 34 sampai 40 | R2 dan arsip privat Raihan | Render ulang dengan `video-draf.yml` |
| Video final Short 41 dan seterusnya | R2 | Render ulang dengan `video-draf.yml` |
| Video final Short 1 sampai 33 | Arsip privat Raihan (sebagian juga di R2, yang sudah tayang di mana-mana dihapus dari sana), lengkap kecuali Short 4 (tidak ditemukan) dan Short 30 (tidak pernah tayang). Commit lama di cabang yang sudah terhapus bisa dibersihkan GitHub kapan saja | Unduh dari YouTube Studio, atau arsipkan ke PC dengan `ARSIP-PC.md` di repo privat |
| Gambar video gaya anime 1990-an (sebagian Short 11 sampai 32) | Cabang `gambar-sementara` | Buat ulang dengan `gambar-gratis.yml` |
| Penyusun video gaya anime 1990-an | Tidak ditemukan. Hilang bersama akun lama | Tidak perlu, gaya itu sudah diganti anime 2.5D |
| Kode 3D kipas, kolam lele, dan kompos | Tidak ditemukan. Hilang bersama akun lama | Tidak perlu, genre itu sekarang Pak Kantong 2.5D |
| Kalender dan bank draft lama | Sheet di akun Claude lama | Raihan akan mengambilnya nanti |
| Halaman dashboard | Akun claude.ai Raihan. Halamannya di repo privat, `dashboard/index.html`. Alat datanya di [dashboard/](dashboard/) | Buat ulang dari keduanya |
| Rutin harian | Akun Claude ini. Daftarnya di [Rutin harian](#rutin-harian) | Pasang lagi di akun baru. Antrean TikTok dan Instagram, perapian R2, dan status di berkas ini tetap jalan karena ada di GitHub |
| Semua soal horor | Repo `kantong-horor` | |
| Aturan lengkap, catatan tiap peran, dan catatan yang tidak untuk umum | Repo privat terpisah, `kantong-kiri-privat`. Akun baru mulai dari `MULAI.md` di sana | |

## Rutin harian

Dijalankan akun Claude, di luar GitHub Actions. Dipasang di dua akun; yang membuat atau menayangkan sesuatu hanya jalan di akun yang sedang aktif. Pembagiannya di repo privat, `kerja/rutin.md`.

| Jam (WIB) | Rutin |
|---|---|
| 09.19 | Membuat dua video untuk tujuh hari ke depan |
| 09.40 | Mengecek pemakaian R2, memberi peringatan mulai 8 GB |
| 12.10, 17.10, 21.10 | Memperbarui papan jadwal, angka YouTube, dan ukuran R2 di dashboard |
| (GitHub) 09.13, 20.13 | `angka-buffer.yml` mencatat views, like, dan komentar TikTok dan Instagram dari Buffer. Ikut ke dashboard bersama papan jadwal. Lama tonton tidak ditulis di repo, caranya di [dashboard/README.md](dashboard/README.md) |
| 12.56, 17.56, 21.56 | Mengecek antrean TikTok terisi ke Buffer, dan memperbarui papan jadwal sekali lagi |
| 21.51 | Mencocokkan berkas ini dengan keadaan terbaru |
| Senin 09.47 | Analisa mingguan dan perapian catatan, mulai 4 Januari 2027 |

## Cabang

Kerja di `main`. Tarik dulu sebelum push, jangan force-push. Sesi Claude tidak bisa menghapus cabang; jangan cari jalan lain, minta Raihan yang menghapus.

Semua cabang lama yang berisi video sudah dihapus Raihan (24 Des). Jangan membuat cabang berisi video lagi.

| Cabang | Guna |
|---|---|
| `cek-sementara-NN`, `latar-sementara-...` | Lembar frame dan latar dari workflow, tanpa video |
| `tertutup-render-NN` | Salinan render terkunci, terhapus sendiri setelah sehari |
| `video-yt-...` lainnya | Batch unggah YouTube, terhapus otomatis |
| `gambar-sementara` | Semua gambar AI lama, sekitar 600 MB. Jangan diklon kalau tidak perlu |
| `anime-lukis-sampel`, `draft-akhir-tahun`, `karakter-anime`, `benda-sehari-hari` | Sudah digabung ke `main` |

## Memperbarui berkas ini

- Bagian status menyusun dirinya sendiri lewat `handoff.yml`. Manual: `python3 scripts/handoff.py`.
- Bagian lain ditulis tangan dan tidak pernah ditimpa skrip. Perbarui, termasuk tanggal di atas, setiap kali ada aturan, izin, atau keadaan yang berubah.
- Video baru yang belum dijadwalkan ditulis di `rencana.txt`.
- Repo ini publik. Jangan menulis percakapan, email, link Drive, atau rencana yang masih rahasia di sini.
