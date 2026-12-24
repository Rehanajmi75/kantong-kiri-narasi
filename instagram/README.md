# Reels @kantongkiriid lewat Buffer

Sama seperti TikTok: video diunggah dari GitHub ke Buffer, lalu Buffer menayangkannya sendiri pada jamnya.
**Setiap Reel langsung publik.** Aksi `jadwal` dan isi `antrean.txt` menunggu ya dari Raihan untuk video, caption,
jam, **dan Instagram**. Izin untuk YouTube dan TikTok tidak otomatis berlaku untuk Instagram.

| Berkas | Isi |
|---|---|
| `post/<nama>.md` | `Jadwal:` dan `Caption:`. Video dan sampul diambil dari `tiktok/post/<nama>.md` yang bernama sama |
| `antrean.txt` | Reels yang sudah disetujui dan menunggu tempat di Buffer: nama dan kode dari `coba` |
| `status-instagram.jsonl` | Catatan, format sama dengan TikTok. Aksi `luar` = tayang bukan dari alat ini |
| `instagram-buffer.py` | Alatnya. Memakai fungsi di `tiktok/tiktok-buffer.py` |
| `../.github/workflows/instagram.yml` | Menjalankan alat. Antrean jalan sendiri sekitar 12.27, 18.27, dan 21.27 WIB |

## Cara pakai

**Actions > Instagram Reels (lewat Buffer) > Run workflow**: `cek-akun`, `coba`, `uji-unggah`, `jadwal`, `antrean`, `status`.
Artinya sama dengan di [tiktok/README.md](../tiktok/README.md).

1. Tulis `post/<nama>.md`, dengan caption dari bagian "Caption IG" di paket unggah.
2. `coba` mencetak kode. Tunjukkan video, sampul, caption, dan jam ke Raihan, lalu minta ya.
3. Tambahkan nama dan kode ke `antrean.txt`, atau jalankan `jadwal`.
4. Sesudah jam tayang, jalankan `status` dan pastikan ada link-nya.

Mengubah atau membatalkan Reel yang sudah terjadwal: dari buffer.com.

## Yang perlu diketahui

- Reel tidak bisa tayang sebelum jam YouTube-nya. Semua diberi label konten AI dan masuk grid profil.
- Batas: 10 Reels terjadwal (aksi `antrean` hanya mengisi 9, satu tempat disisakan untuk `jadwal`), 5 tagar, 25 Mbps, 300 MB, dan 1.000 permintaan API Buffer sebulan per channel.
- **Jangan tayang dua kali.** Reels sampai 24 Des 2026 tayang lewat vidIQ dari akun Claude lama, dan jadwal vidIQ untuk
  25 sampai 27 Des mungkin masih ada. Alat ini menolak caption yang mirip dengan yang sudah terlihat di Buffer, tapi belum
  diketahui secepat apa Buffer melihat post dari luar. Halaman profil Instagram tidak bisa dibuka tanpa login.
- Horor belum diputuskan untuk Instagram.
