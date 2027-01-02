# Reels Halaman Facebook Kantong Cerita lewat Buffer

Video yang sama dengan YouTube, TikTok, dan Instagram, pada jam yang sama (12.00 dan 17.00 WIB). **Setiap Reel langsung publik.**
Aksi `jadwal` dan isi `antrean.txt` menunggu ya dari Raihan untuk video, tanggal, jam, **dan Facebook**. Izin platform lain tidak berlaku di sini.

| Berkas | Isi |
|---|---|
| `antrean.txt` | Reels yang sudah disetujui dan menunggu tempat di Buffer: nama dan kode dari `coba` |
| `status-facebook.jsonl` | Catatan, format sama dengan TikTok dan Instagram. |
| `facebook-buffer.py` | Alatnya. Memakai `instagram/instagram-buffer.py` dan `tiktok/tiktok-buffer.py` |
| `../.github/workflows/facebook.yml` | Menjalankan alat. Antrean jalan sendiri sekitar 12.47 dan 17.47 WIB |
| `../.github/workflows/facebook-catat.yml` | Hanya mencatat yang sudah tayang (aksi `status`), 21.47 WIB, untuk slot 21.00. Berhenti kalau bukan giliran `akun-2` |

Jam dan caption diambil dari `instagram/post/<nama>.md`, video dan sampul dari `tiktok/post/<nama>.md`.
Untuk video lama yang tayang di Facebook pada jam lain, tulis `facebook/post/<nama>.md` (`Jadwal:` dan `Caption:`). Berkas itu yang dipakai kalau ada. Adanya berkas bukan izin.

## Cara pakai

**Actions > Facebook Reels (lewat Buffer) > Run workflow**: `cek-akun`, `coba`, `uji-unggah`, `jadwal`, `geser`, `antrean`, `status`.
Artinya sama dengan di [instagram/README.md](../instagram/README.md).

1. Sesudah berkas Instagram-nya ada dan YouTube-nya terjadwal, `coba` mencetak kode. Kodenya berbeda dari kode Instagram.
2. Sesudah "ya" yang menyebut Facebook, tambahkan nama dan kode ke `antrean.txt`.
3. Sesudah jam tayang, pastikan ada link-nya di catatan.

Kalau jam Instagram sebuah video dipindah, kode Facebook-nya ikut berubah: hitung ulang, atau jalankan `geser` kalau sudah di Buffer.

## Yang perlu diketahui

- Reels Facebook 3 sampai 90 detik (Instagram 15 menit). Yang lebih panjang ditolak alat.
- Halaman dicari dengan nama persis `Kantong Cerita`. Kalau namanya diganti, ubah `AKUN` di alatnya. Harus Halaman, bukan profil pribadi.
- Buffer tidak punya label AI untuk Facebook, jadi alat menambahkan satu kalimat keterangan AI di caption.
  Kalimat itu bukan label resmi Facebook. Label resminya hanya bisa dipasang dari Facebook.
- Sampul tidak bisa dipilih lewat Buffer. Gambar sampul tetap ditempel di 0,1 detik pertama video, dan Facebook memilih sendiri yang ditampilkan.
- Yang jamnya sudah lewat dilewati, tidak disusulkan. Hapus barisnya dari `antrean.txt`, supaya R2 tidak menunggunya.
- Batas: 10 Reels terjadwal (antrean mengisi 9). Jatah API Buffer gratis 1.000 permintaan per 30 hari per channel, dipakai bersama. `cek-akun` mencetak sisanya. Run tanpa kerja tidak memanggil Buffer.
- Angka tiap Reel dibaca `dashboard/angka-buffer.py` dua kali sehari dan tampil di halaman Rapor. Lihat [dashboard/README.md](../dashboard/README.md#angka-tiktok-instagram-dan-facebook).
- Horor tidak ditayangkan di sini.
