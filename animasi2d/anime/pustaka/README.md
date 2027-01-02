# Pustaka gambar Kantong Kiri

Gambar yang sudah pernah dibuat, diberi nama dan label, supaya video baru memanggilnya dan tidak menggambar atau membaca ulang. Untuk Short 48 ke atas; video lama tidak memakainya dan tidak berubah.

**Jangan baca `anime.js`, `pk.js`, atau `daftar.txt` utuh.** Cari saja:

```
node cari.js "pasar pagi, payung, kucing" --anime    beberapa benda sekaligus
node cari.js kulkas --pk                             versi Pak Kantong
node cari.js --pose --anime                          semua satu jenis
```

**Latar kartun 3D** (tempat, benda, gerak; tokohnya tetap 2D): tambah `--3d`, misalnya `node cari.js "malam, gerobak, kursi" --3d`. Kodenya di `../tiga-d/`, diperiksa dengan `python3 ../tiga-d/periksa3d.py <nama>`, contoh gambarnya di `../tiga-d/contoh/`. Cara membuat videonya: [panduan/latar-3d.md](../../../panduan/latar-3d.md).

Pilihan: `--anime --pk` dan jenisnya `--latar --orang --baju --pakaian --pose --ekspresi --uang --kartu --benda --efek`. Yang tercetak hanya yang cocok, lengkap dengan cara panggilnya. `c, t, X, Z, x, y` adalah variabel biasa di `ADEGAN`.

- Dimuat sendiri oleh `../rakit/lapis.js` (anime) dan `../rakit/pk.js` (Pak Kantong) mulai Short 48.
- Fungsi ada di `PUS`, pose di `POSE`, wajah di `EKSPRESI`, baju di `BAJU`. Angka di belakang menang: `{...POSE.sorak(t),...EKSPRESI.girang,talk:0}`.
- Latar anime dipakai di kolom kedua `ADEGAN` pada `v<nomor>.py`; akhiran `-` berarti dicerminkan.
- Anime: benda tanpa `X` atau `x` berpusat di tengah bawah; tempatkan dengan `di(c,X,Y,Z,c=>{PUS.koper(c)},besar)`.
- Pak Kantong: tempat (`--latar`) dipanggil paling awal karena mengatur kamera. Gambar `taruh(c,'kunci',...)` baru dibuat saat dipakai.

## Aturan: gambar baru masuk daftar
Setiap benda, latar, pose, atau baju baru yang mungkin dipakai lagi:
1. Salin fungsinya ke `anime.js` atau `pk.js` dengan nama jelas, tanpa mengubah yang sudah ada.
2. Tambah satu baris di `daftar.txt`: `nama | anime atau pk | jenis | kata kunci | cara panggil`. Kalau ada pilihan, tulis di baris berikutnya diawali `>`.
3. Jalankan `node periksa.js nama --lembar cek.jpg`, lalu lihat gambarnya.

`node periksa.js anime` memeriksa semua gambar anime (sekitar 10 detik). Untuk Pak Kantong bagi tiga: `node periksa.js pk 0/3`, `1/3`, `2/3` (masing-masing sekitar 1 menit, 2 sampai 4 GB). Gagal kalau ada yang error, kosong, dobel, atau belum masuk daftar. Butuh `KERJA` dan `NM` seperti di `../rakit/siap.sh`.

Jangan taruh kunci, tautan pribadi, atau gambar horor di sini: repo ini publik.
