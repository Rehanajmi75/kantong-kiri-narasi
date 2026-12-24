# Video Kantong di Cloudflare R2

Bucket `kantong-cerita`, privat. Raihan membuka dan mengunduhnya dari dashboard Cloudflare, menu R2.
Alatnya hanya jalan di GitHub Actions, karena kuncinya ada di sana. Sesi Claude tidak memegang kunci R2.

## Aturan simpan (keputusan Raihan, 24 Des 2026)

- **Video disimpan paling lama 7 hari sesudah tayang.** Dihitung dari yang paling akhir: YouTube, TikTok, dan Instagram kalau ada post-nya di sana.
- **Bahan ringannya tetap ada:** naskah, suara, judul dan deskripsi, sampul, adegan, latar, dan cara membuat ulang.
- **Video yang tidak bisa dibuat ulang tidak pernah dihapus.** Daftarnya di `bahan-video.tsv`, ditambah semua video di bawah Short 34 yang tidak tercatat di sana.
- **Pengecualian:** video di `hapus.tsv` dihapus dari R2 saat itu juga, hanya atas permintaan Raihan dan sesudah aslinya di arsip privat dicek.
- **Jalur gratis dulu.** Jatahnya 10 GB, dan setiap unggahan ditolak kalau hasilnya lewat 9 GB.

## Susunan

`kantong-kiri` dan `kantong-horor` dibuat Raihan, namanya jangan diubah.

| Folder di `kantong-kiri/` | Isi |
|---|---|
| `menunggu-tayang/` | Video final yang belum tayang di semua tempatnya. Namanya diberi awal sha256 |
| `video-jadi/` | Sudah tayang: menunggu 7 hari, atau disimpan karena tidak bisa dibuat ulang |
| `hasil-render/` | Hasil render sementara. Hanya versi terbaru tiap nomor, paling lama 14 hari |
| `bahan/<video>/` | Bahan ringan tiap video, termasuk `cara-membuat-ulang.txt` |
| `bahan/latar/`, `bahan/karakter-dan-gaya/` | Bahan bersama |

`kantong-horor/` memakai nama folder yang sama, tapi untuk sekarang kosong: Raihan memilih (24 Des) episode horor diserahkan lewat
folder channel horor, tidak lewat repo ini. R2 tidak menyimpan folder kosong, jadi sebuah folder muncul setelah ada isinya.

## Berkas

| Berkas | Isi |
|---|---|
| `arsip.tsv` | Daftar video final: nama, asal, ukuran, sha256. `-` berarti asalnya hasil render di R2 |
| `bahan-video.tsv` | Video yang tidak memakai `animasi2d/anime/rakit/`: berkas yang wajib ada, atau `-` kalau bahannya hilang |
| `hapus.tsv` | Video yang diminta Raihan dihapus lebih cepat, dan alasannya |
| `bahan.tsv` | Bahan bersama yang disalin dari `main` |
| `rapikan.py` | Aturan simpan di atas, dibaca dari catatan tayang di repo |
| `pemakaian.json` | Pemakaian terakhir dalam byte, per folder, tanpa nama berkas. Ditulis sesudah tiap unggahan dan tiap hari |

## Workflow

**`r2-rapikan.yml`** menyalin bahan, memindahkan, dan menghapus sesuai aturan. Jalan sesudah workflow YouTube, TikTok, dan
render, dan tiap pagi. Dijalankan tangan tanpa mencentang `terapkan`, hasilnya hanya daftar. Paling banyak 6 video dihapus per run.

**`r2.yml`**, satu run pada satu waktu:

| aksi | Isian | Arti |
|---|---|---|
| `cek` | - | Kunci, izin, dan pemakaian |
| `arsip` | - | Menyalin video di `arsip.tsv` yang belum ada, dibaca ulang dan dicocokkan. Yang sudah waktunya dihapus dilewati |
| `periksa` | - | Mengunduh ulang semua video dan mencocokkan sha256-nya |
| `selesai` | `nama` = sha256 | Memindahkan titipan horor yang sudah tayang ke `video-jadi/` |
| `titip` | `nama`, `kunci` | Dijalankan oleh `r2.py kirim` |

## Video baru, tanpa terlihat di repo publik

Dipakai untuk semua render baru sejak 24 Des 2026, atas permintaan Raihan. Sesi Claude tidak bisa mengunduh dari R2, jadi sesi
mengambil hasil rendernya sebagai salinan terkunci lewat branch `tertutup-render-46` (diizinkan Raihan, 24 Des 2026).

1. Render: `python3 r2/render.py mulai 46`, lalu di sesi yang sama `python3 r2/render.py ambil 46`. Keluarannya `video-46.mp4` dan
   `r2:<sha256>:<byte>`. Lembar 20 frame ada di cabang `cek-sementara-46`.
   - Kuncinya dibuat di mesin sesi (`~/.kantong-render/`), dan hanya bagian publiknya yang dikirim ke workflow. Jangan menyalin isi folder itu ke mana pun.
   - `r2-rapikan.yml` menghapus branch `tertutup-render-<nomor>` yang lebih tua dari 1 hari. Branch lain tidak disentuhnya.
2. Catat: `python3 r2/r2.py catat s46-topik.mp4 r2 <sha256> <byte>`, lalu push. Sesudah itu videonya pindah sendiri ke `menunggu-tayang/`.
3. YouTube: `kirim_batch.py --item s46-topik r2:<sha256>:<byte> paket.md "2027-01-01 12:00"`. Branch-nya hanya berisi
   judul, deskripsi, dan jadwal. Persetujuan di environment `youtube-unggah` tetap ada.
4. TikTok dan Instagram: di berkas post tulis `Sumber: r2 <sha256>` dan `YouTube: unggah/s46-topik`.

Video final yang masih lewat branch publik dicatat dengan commit-nya, lalu `r2.yml` aksi=arsip:

```
python3 r2/r2.py catat s46-topik.mp4 <commit> unggah/s46-topik/video-46.mp4 video-46.mp4
```

## Membaca video R2 dari alat lain di Actions

Beri step-nya tiga secret di bawah, lalu:

- Shell: `python3 r2/r2.py ambil <sha256> keluar.mp4`
- Python: `sys.path.insert(0, "r2"); import r2; r2.ambil(sha256, "keluar.mp4")`

Letaknya dicari sendiri di `video-jadi`, `menunggu-tayang`, dan `hasil-render`, dan sha256-nya dicocokkan. Galatnya `yt_umum.Gagal`.

Supaya aturan 7 hari menunggu sebuah post Instagram, catatannya ada di `instagram/status-*.jsonl` (kolom `id`, `nama`, `status`, `dueAt`,
`url`) atau namanya ada di `instagram/antrean.txt`. `nama` harus sama dengan nama video di `arsip.tsv` tanpa `.mp4`.

## Kunci

Secret repo `R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID`, dan `R2_SECRET_ACCESS_KEY`. Token-nya Object Read & Write, khusus
bucket ini. Repo dan log ini publik: jangan menulis kunci, link unduhan, atau judul video yang masih rahasia.
