# Video Kantong di Cloudflare R2

Bucket `kantong-cerita`, privat. Raihan membuka dan mengunduhnya dari dashboard Cloudflare, di R2.
Alatnya dijalankan lewat GitHub **Actions > R2 (arsip dan titipan video)**.

## Susunan

`kantong-kiri` dan `kantong-horor` dibuat Raihan, namanya jangan diubah. Isi keduanya sama:

| Folder | Isi |
|---|---|
| `video-jadi/` | Video final yang sudah tayang atau terjadwal di YouTube. Video panjang di `panjang/` |
| `menunggu-tayang/` | Titipan yang belum tayang dan belum boleh terlihat. Pindah ke `video-jadi/` sesudah tayang |
| `bahan/` | `suara/`, `latar/`, `karakter/`, `sampul/` |

R2 tidak menyimpan folder kosong, jadi sebuah folder baru muncul setelah ada isinya.

## Aksi

| aksi | Isian | Arti |
|---|---|---|
| `cek` | - | Kunci, izin, isi tiap folder, dan pemakaian dari jatah gratis 10 GB |
| `arsip` | - | Menyalin video di `arsip.tsv` dan bahan di `bahan.tsv` yang belum ada, lalu membaca ulang dan mencocokkannya. Aman diulang |
| `periksa` | - | Mengunduh ulang semua video arsip dan mencocokkan sha256-nya |
| `titip` | `nama`, `kunci` | Dijalankan sendiri oleh `kirim`, lihat di bawah |
| `selesai` | `nama` = sha256 | Sesudah tayang: memindahkan titipan ke `video-jadi/` |

Video tidak pernah ditimpa dengan isi lain, dan alat ini berhenti sebelum jatah gratis habis.
Jangan menjalankan beberapa run sekaligus: GitHub hanya menyimpan satu yang menunggu.

## Menambah video final Kantong Kiri

Sesudah videonya terunggah ke YouTube, dengan commit dari branch `video-yt-...` yang masih ada:

```
python3 r2/r2.py catat s46-topik.mp4 <commit> unggah/s46-topik/video-46.mp4 video-46.mp4
```

Push `arsip.tsv`, lalu jalankan aksi `arsip`.

## Menitipkan video yang belum boleh terlihat

Dari sesi Claude yang memegang videonya:

```
python3 r2/r2.py kirim video.mp4 kantong-horor/menunggu-tayang/ep03.mp4
```

Videonya dienkripsi, dikirim lewat branch sementara, dibuka oleh workflow, disimpan di R2, lalu branch-nya dihapus.
Kunci enkripsinya hanya dipakai sekali dan tidak ditulis di mana pun. sha256 yang tercetak dipakai di berkas post
TikTok: `Sumber: r2 <sha256>`. Tunggu run-nya selesai sebelum mengirim yang berikutnya.

## Kunci

Secret repo `R2_ACCOUNT_ID`, `R2_ACCESS_KEY_ID`, dan `R2_SECRET_ACCESS_KEY`. Token-nya Object Read & Write, khusus
bucket ini. Repo dan log ini publik: jangan menulis kunci, link unduhan, atau judul video yang masih rahasia.
