# TikTok @kantongceritaid lewat Buffer

Video diunggah dari GitHub ke Buffer, lalu Buffer menayangkannya sendiri di TikTok pada jam yang ditentukan.
**Setiap post langsung publik**, jadi aksi `jadwal` hanya dijalankan sesudah Raihan bilang ya untuk video,
caption, dan jam itu. Hal yang sama berlaku untuk isi `antrean.txt`.

| Berkas | Isi |
|---|---|
| `post/<nama>.md` | Satu post: sumber video, jam tayang, sampul (opsional), caption |
| `sampul/<nama>.jpg` | Gambar sampul 1080x1920, dipakai kalau berkas post berisi `Sampul: gambar` |
| `antrean.txt` | Post yang **sudah disetujui Raihan** dan menunggu tempat di Buffer: nama dan kode dari `coba` |
| `tiktok-buffer.py` | Alatnya. Format berkas post ada di bagian atas skrip |
| `status-tiktok.jsonl` | Catatan post yang sudah dikirim, diisi otomatis. Mencegah kirim dua kali |
| `../.github/workflows/tiktok.yml` | Menjalankan alat di GitHub Actions |

Key disimpan sebagai secret repo `BUFFER_API_KEY`. Jangan ditulis di chat, berkas, atau log.

## Cara pakai

GitHub > **Actions > TikTok kantongceritaid (lewat Buffer) > Run workflow**, pilih `aksi`:

| aksi | Isian | Arti |
|---|---|---|
| `cek-akun` | - | Hanya membaca: key, channel yang tersambung, sisa kuota jadwal |
| `coba` | `nama`, `jadwal` | Cek video, caption, dan jam, lalu mencetak kode. Tidak memakai key |
| `uji-unggah` | `nama` | Mengunggah file ke Buffer tanpa membuat post. Buffer menghapusnya sendiri setelah 7 hari |
| `unggah-tertutup` | `nama`, `kunci` | Seperti `uji-unggah`, tapi dari berkas terenkripsi. Lihat "Video yang belum boleh terlihat" |
| `jadwal` | `nama`, `jadwal`, `kode` | **Menjadwalkan post publik.** Ditolak kalau kode tidak cocok, sudah pernah dikirim, atau antrean penuh |
| `ganti` | `nama`, `kode` | Mengganti video dan sampul post yang **masih terjadwal**. Caption dan jam tetap. Perlu ya dari Raihan. Terbukti jalan 24 Des 2026 |
| `geser` | `nama`, `jadwal`, `kode` | Memindahkan jam tayang post yang **masih terjadwal**, satu jam untuk semua nama. Jalankan tanpa kode dulu untuk mengecek dan mendapat kodenya |
| `antrean` | - | **Menjadwalkan post publik** dari `antrean.txt` selama ada tempat kosong, jam tayang terdekat dulu. Post yang baru tayang dan link-nya juga dicatat. Jalan sendiri sekitar 12.17, 18.17, dan 21.17 WIB, diulang 30 menit kemudian; GitHub bisa terlambat |
| `status` | - | Membaca hasil tayang dan link TikTok dari Buffer, memperbarui catatan, dan membaca ulang label AI serta sampul post terjadwal |

`nama` boleh berisi beberapa nama dipisah spasi. Semua dicek dulu, lalu dikirim dengan satu kode. `jadwal` boleh
kosong kalau berkas post punya baris `Jadwal:`. Paket gratis Buffer hanya menampung 10 post terjadwal sekaligus.

Alur satu video atau satu batch:

1. Buat `post/<nama>.md` di `main`. Video diambil dari commit branch `video-yt-...`, walau branch-nya sudah
   terhapus. Commit lama bisa dibersihkan GitHub sewaktu-waktu, jadi jangan menunggu berminggu-minggu.
2. Jalankan `coba`, dengan jam tayang WIB di isian `jadwal` atau di berkas post.
3. Tunjukkan video, caption, dan jam ke Raihan, minta ya.
4. Jalankan `jadwal` dengan isian yang sama dan kode dari langkah 2.
   Kalau Buffer penuh, tambahkan nama dan kodenya ke `antrean.txt`, hanya sesudah Raihan bilang ya.
5. Sesudah jam tayang, jalankan `status` dan pastikan ada link TikTok-nya.

## Sampul

TikTok lewat Buffer hanya bisa memakai frame dari videonya sendiri, dan banyak video mulai dari frame yang hampir
kosong. Dengan `Sampul: gambar`, alat menempelkan `sampul/<nama>.jpg` di 0,1 detik pertama lalu memilihnya sebagai
sampul. Gaya sampul (keputusan Raihan, 24 Des 2026): gambar utuh, judul pendek bergaris tepi tebal, tanpa pita biru tua.
Sampul post yang sudah tayang tidak bisa diganti dari Buffer.

## Video dari R2

`Sumber: r2 <sha256>` mengambil video dari bucket privat di Cloudflare R2, jadi branch videonya boleh dihapus dan
salinannya tidak kedaluwarsa. Berlaku untuk video di `r2/arsip.tsv` dan titipan di `menunggu-tayang`.
Tambahkan `YouTube: unggah/<folder>` kalau videonya juga tayang di YouTube, supaya TikTok tidak mendahului.
Setelah itu alurnya sama: `coba`, izin Raihan, `antrean.txt`. Lihat [r2/README.md](../r2/README.md).

## Video dari Google Drive

`Sumber: drive <id berkas>` mengambil video dari Drive kalau aksesnya "siapa saja yang punya link". Repo ini publik,
jadi begitu id-nya masuk `main`, siapa pun bisa menonton videonya sebelum tayang. Baru diuji dengan berkas tiruan.

## Video yang belum boleh terlihat

Repo ini publik, jadi video horor tidak ditaruh di sini sebelum tayang. Cara yang dipakai sekarang: titip di R2
dengan `r2/r2.py kirim`, lalu `Sumber: r2 <sha256>`. Salinannya tidak punya batas 7 hari.

Cara lama lewat Buffer, masih jalan dan dipakai h01:

1. Tempel sampul di 0,1 detik pertama video di komputer sendiri (fungsi `tempel_sampul`).
2. Tulis `post/<nama>.md` dengan `Sumber: buffer <sha256 video itu>` dan `Sampul: 0.05`.
3. Enkripsi videonya (`openssl enc -aes-256-cbc -pbkdf2`) jadi `<nama>.enc` dan push ke branch `tertutup-<nama>`.
4. Jalankan `unggah-tertutup` dengan kuncinya, lalu hapus branch itu. Buffer sekarang memegang salinannya.
5. Lanjut seperti biasa: `coba`, izin Raihan, lalu `antrean.txt`. Salinan yang belum terjadwal hanya bertahan 7 hari,
   jadi alat menolaknya sesudah 6 hari dan langkah 3 dan 4 perlu diulang.

Kuncinya jangan ditulis di repo, catatan, atau log.

Kamis 21.00 khusus horor (keputusan Raihan, 23 Des 2026), jadi video lama Kantong Kiri melewati hari Kamis.

Semua post diberi label konten AI. Video tidak bisa tayang di TikTok sebelum jam tayang YouTube-nya.
Untuk membatalkan post yang terjadwal, hapus dari antrean di buffer.com.
