# Dashboard "Rapor YouTube Kantong Kiri"

Halaman pribadi di claude.ai milik Raihan. Isinya papan jadwal (Draft, Produksi, Siap, Terjadwal, Published) untuk YouTube dan TikTok, plus tab angka views.
Alamat halamannya sengaja tidak ditulis di sini karena repo ini publik. Di sesi Claude yang masuk ke akun Raihan, cari artifact berjudul **Rapor YouTube Kantong Kiri**.
Di akun Claude lain halaman itu tidak bisa dibuka. Buat yang baru dari `index.html` dan data di folder ini.

| Berkas | Isi |
|---|---|
| `index.html` | Halamannya. Data dibaca dari penyimpanan artifact: `datasets/jadwal`, `datasets/video`, `datasets/pembacaan` |
| `rencana.json` | Isian tangan: nama, genre, slot, dan draf |
| `sampul.json`, `thumb/` | Gambar kartu 180x320. `url` hanya berlaku di halaman yang lama |
| `segarkan.py`, `jadwal.py` | Mengambil status terbaru dan menyusun `jadwal.json` |
| `parse.py`, `build.py`, `emit.py` | Angka views. Path di dalamnya masih folder kerja lama, sesuaikan dulu |
| `video.json`, `pembacaan.json` | Angka terakhir, 23 Des 2026 21.21 WIB |

## Memperbarui papan jadwal
1. Kalau ada rencana baru, ubah `rencana.json`. Tanggal draf dibaca dari baris `Slot usulan:` di `paket-unggah/short-NN-.../hook.md`.
2. `python3 -I dashboard/segarkan.py <folder kerja kosong> --tiktok`. Skrip menjalankan `youtube.yml` aksi=daftar dan `tiktok.yml` aksi=status, keduanya hanya membaca. Kalau muncul `BERHENTI`, jangan unggah apa pun.
3. Unggah `jadwal.json` hasilnya ke artifact, lalu arahkan `datasets/jadwal` ke berkas itu.

Raihan meminta pembaruan tiap hari 10 menit setelah jam tayang (12.10, 18.10, 21.10 WIB). Kabari dia hanya kalau ada video yang belum tayang padahal sudah jamnya.

## Aturan papan
- Published hanya kalau YouTube bilang public atau Buffer bilang sent. Terjadwal kalau ada `publishAt` atau post Buffer berstatus scheduled.
- Produksi harus sama di tab YouTube dan TikTok, karena videonya satu (Raihan, 24 Des).
- Kartu di satu tab tidak menampilkan status platform lain (Raihan, 24 Des).

Kartu pindah kolom sendiri dari `youtube/status-unggahan.jsonl`, log aksi=daftar, dan `tiktok/status-tiktok.jsonl`. Izin tayang TikTok dibaca dari `tiktok/antrean.txt`. Video baru: tambahkan ke `slot` di `rencana.json` (status Draft, Produksi, atau Siap) dan namanya ke `nama`, dengan kode yang sama seperti nama folder unggahnya.
