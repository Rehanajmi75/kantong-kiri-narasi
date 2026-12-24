# Sampul (thumbnail)

![Contoh sampul](gambar/contoh-sampul.jpg)

Berlaku untuk YouTube, TikTok, dan Instagram. Satu gambar yang sama untuk semuanya.

## Kata-kata: selalu hook
Tiga bagian, urutannya tetap:
1. **Bendanya:** apa atau siapa yang dibahas.
2. **Angka atau fakta anehnya:** satu saja.
3. **Pertanyaannya:** pendek, dan dijawab di dalam video.

| Jangan | Pakai |
|---|---|
| 700 PORSI SEHARI | PISANG KEJU / 700 PORSI SEHARI / KOK BISA? |
| GAJI PENJAGA WARUNG | JAGA WARUNG 12 JAM / GAJINYA? |
| MODAL RP200 RIBU | BAKSO MODAL 200 RIBU / OMZET 27 JUTA? |

Angka harus cocok dengan naskah dan sumbernya. Jangan menyebut omzet sebagai untung, dan jangan membuat cerita satu orang terdengar seperti semua orang.

## Tampilan
- Gambar terlihat penuh. **Jangan ada pita atau kotak biru tua** di belakang tulisan.
- Tulisan langsung di atas gambar, tebal, putih dan kuning, garis tepi gelap yang tebal, paling banyak tiga baris.
- Tidak menutupi wajah atau benda utamanya. Jangan ambil frame yang ada subtitlenya.
- Harus terbaca saat lebarnya 120 piksel, dan tidak terpotong di potongan 3:4 (halaman profil).

## Membuatnya untuk video di `animasi2d/anime/rakit/`
Sesudah `siap.sh <nomor>` (lihat [produksi.md](produksi.md)):
1. `bash animasi2d/anime/rakit/sampul.sh 41 0.3 6 14` membuat gambar bersih tanpa teks di `/tmp/kerja/smp/41/`. Pilih satu.
2. Tambahkan satu baris di `S` dalam `animasi2d/anime/rakit/sampul.py`: gambar, geseran, posisi teks, baris atas, baris bawah.
3. `python3 animasi2d/anime/rakit/sampul.py 41` menghasilkan `/tmp/kerja/smp/sampul-41.jpg`.
4. Salin ke `tiktok/sampul/s41-<topik>.jpg`. Gambar yang sama dipakai sebagai thumbnail YouTube, maksimal 2 MB.

Tunjukkan sampul ke Raihan bersama videonya, sebelum dipasang.
