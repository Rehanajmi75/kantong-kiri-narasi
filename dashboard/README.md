# Dashboard "Rapor YouTube Kantong Kiri"

Halaman pribadi di claude.ai milik Raihan. Isinya papan jadwal (Draft, Produksi, Siap, Terjadwal, Published) untuk YouTube, TikTok, dan Instagram, plus tab angka views.
Alamat halamannya sengaja tidak ditulis di sini karena repo ini publik. Di sesi Claude yang masuk ke akun Raihan, cari artifact berjudul **Rapor YouTube Kantong Kiri**.
Di akun Claude lain halaman itu tidak bisa dibuka. Buat yang baru dari `index.html` dan data di folder ini.

| Berkas | Isi |
|---|---|
| `index.html` | Halamannya. Data dibaca dari penyimpanan artifact: `datasets/jadwal`, `datasets/video`, `datasets/pembacaan` |
| `rencana.json` | Isian tangan: nama, genre, slot, dan draf |
| `sampul.json`, `thumb/` | Gambar kartu 180x320. `url` hanya berlaku di halaman yang lama |
| `jadwal.py` | Menyusun `jadwal.json` dari isi repo |
| `instagram-awal.jsonl` | 25 Reels yang sudah tayang menurut Buffer, 24 Des 2026 20.06 WIB |
| `publik.json` | Id video YouTube yang sudah dipastikan publik, diisi otomatis |
| `segarkan.py` | Cara lama lewat workflow, untuk pemeriksaan silang |
| `angka.py` | Dipakai `papan.yml`: mencatat views dan like 15 video terbaru dari feed resmi YouTube (RSS, tanpa kunci) |
| `bacaan.jsonl`, `pembacaan-awal.json` | Semua bacaan angka. `feed` = otomatis, `lengkap` = semua video termasuk komentar |
| `video-info.json` | Isian per video: gaya, durasi, dan nama yang tidak bisa dibaca otomatis |
| `rapor.py` | Menyusun `video.json` dan `pembacaan.json` untuk tab Rapor views |

## Memperbarui papan jadwal
Cukup salinan repo ini. Tidak perlu masuk GitHub, menjalankan workflow, atau folder lain.

1. `git clone --depth 1 https://github.com/Rehanajmi75/kantong-kiri-narasi`, lalu dari dalamnya `python3 -I dashboard/jadwal.py . - <folder kerja>/jadwal.json`.
2. Kalau muncul `CEK YOUTUBE`, buka alamat itu. Kalau videonya memang publik, ulangi langkah 1 dengan `--publik <id>`. Kalau tidak, biarkan.
3. Unggah `jadwal.json` ke artifact, lalu `update` dokumen `datasets/jadwal`: `source.url` ke berkas baru, `updated.at` jam sekarang (UTC).

Isi papan datang dari `youtube/status-unggahan.jsonl`, `dashboard/publik.json` (diisi `papan.yml` sesudah jam tayang), `tiktok/status-tiktok.jsonl`, `tiktok/antrean.txt`, `instagram/status-instagram.jsonl`, dan `rencana.txt`.
Ukuran penyimpanan R2 di atas papan datang dari `r2/pemakaian.json` lewat `jadwal.py` yang sama, jadi tidak ada langkah tambahan. Merah mulai 8 GB.
Video baru cukup ditulis di `rencana.txt`. Kolomnya mengikuti keadaan: diawali "video jadi" = Siap, berisi "video sedang" (misalnya "video sedang dibuat") = Produksi, selain itu Draft. Gambar yang sudah disetujui tetap Draft sampai videonya benar-benar mulai dibuat (Raihan, 24 Des). Nama pendek yang lebih enak dibaca bisa ditambah di `nama` pada `rencana.json`.
Tab Instagram terisi sendiri: 25 Reels pertama dari `instagram-awal.jsonl`, sesudahnya dari `instagram/status-instagram.jsonl` (satu baris JSON per kejadian seperti catatan TikTok: `waktu`, `nama`, `status`, `dueAt`, `url`; baris terakhir per `nama` yang berlaku). Reels tanpa `nama` dikenali dari link atau jam tayangnya. Selama catatan itu belum menyebut sebuah video, kartunya mengikuti Draft atau Produksi di YouTube, atau Siap dengan alasannya. Jam dan izinnya dibaca dari `instagram/post/*.md` dan `instagram/antrean.txt`. Tidak pernah ditulis Terjadwal tanpa catatan.
`segarkan.py` adalah cara lama yang membaca daftar lengkap lewat workflow, untuk pemeriksaan silang.

Raihan meminta pembaruan tiap hari 10 menit setelah jam tayang (12.10, 17.10, 21.10 WIB; slot 18.00 pindah ke 17.00 sejak 27 Des 2026). Kabari dia hanya kalau ada video yang belum tayang padahal sudah jamnya.

## Memperbarui tab Rapor views
Sesudah langkah 1 di atas, dari folder yang sama:

1. `python3 -I dashboard/rapor.py . <folder kerja>`. Skrip ini memakai `<folder kerja>/jadwal.json` dan menulis `video.json` dan `pembacaan.json`.
2. Unggah keduanya ke artifact, lalu `update` dokumen `datasets/video` dan `datasets/pembacaan` dengan cara yang sama seperti papan.
3. Kalau muncul `ANGKA BASI`, bacaan otomatisnya lebih dari 30 jam yang lalu: cek run `papan.yml`.

Angkanya otomatis, analisanya tidak. Bagian Analisa, Perbanyak, Tahan dulu, dan Uji di `index.html` ditulis tangan dan punya tanggal. Kalau ditulis ulang, ganti juga tanggalnya dan `ANALISA` di skrip halaman.
Komentar dan video di luar 15 terbaru hanya berubah lewat bacaan lengkap (`youtube.yml` aksi=daftar, video_id=semua), ditambahkan sebagai baris `lengkap` di `bacaan.jsonl`. Lama tonton dan retensi tidak terbaca, jangan ditebak.
Gaya video baru diisi dari genrenya. Kalau berbeda, atau untuk mencatat durasinya, tambah id-nya di `video-info.json`.

## Aturan papan
- Published hanya kalau YouTube bilang public atau Buffer bilang sent. Terjadwal kalau ada `publishAt` atau post Buffer berstatus scheduled.
- Produksi harus sama di tiap tab, karena videonya satu (Raihan, 24 Des).
- Kartu di satu tab tidak menampilkan status platform lain (Raihan, 24 Des).
