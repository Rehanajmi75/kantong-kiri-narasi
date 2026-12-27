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

**Actions > Instagram Reels (lewat Buffer) > Run workflow**: `cek-akun`, `coba`, `uji-unggah`, `jadwal`, `geser`, `antrean`, `status`.
Artinya sama dengan di [tiktok/README.md](../tiktok/README.md).

1. Tulis `post/<nama>.md`, dengan caption dari bagian "Caption IG" di paket unggah.
2. `coba` mencetak kode. Tunjukkan video, sampul, caption, dan jam ke Raihan, lalu minta ya.
3. Tambahkan nama dan kode ke `antrean.txt`, atau jalankan `jadwal`.
4. Sesudah jam tayang, jalankan `status` dan pastikan ada link-nya.

Mau memajukan atau memundurkan Reels yang sudah di Buffer: ubah baris `Jadwal:` di berkas post, jalankan `geser` tanpa kode untuk cek, lalu sekali lagi dengan kodenya.

Mengubah caption atau membatalkan Reel yang sudah terjadwal: dari buffer.com.

## Yang perlu diketahui

- Reel tidak bisa tayang sebelum jam YouTube-nya. Semua diberi label konten AI dan masuk grid profil.
- Batas: 10 Reels terjadwal (aksi `antrean` hanya mengisi 9, satu tempat disisakan untuk `jadwal`), 5 tagar, 25 Mbps, 300 MB, dan 1.000 permintaan API Buffer sebulan per channel.
- **Jangan tayang dua kali.** Reels sampai gunting 25 Des 2026 tayang dari jadwal lama vidIQ, jadi cuci sepatu, guru, kipas,
  dan kopi keliling (sampai 27 Des) kemungkinan besar juga tayang sendiri. Buffer menampilkan Reels dari luar, tapi terlambat berjam-jam
  (maggot 12.00 belum ada 15.35, baru ada 19.29). Jadi **"belum ada di Buffer" bukan bukti belum tayang**. Halaman profil
  Instagram tidak bisa dibuka tanpa login. Kalau sesudah semalam masih tidak ada, minta Raihan melihat profilnya sebelum memposting.
- Reel yang diketahui tayang tapi tidak terlihat di Buffer dicatat dengan id `dilihat-<nama>`, supaya alat menolak mengirimnya.
- Horor belum diputuskan untuk Instagram.
