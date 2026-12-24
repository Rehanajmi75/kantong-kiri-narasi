# Karakter anime Kantong Kiri 
STATUS: 12 karakter DISETUJUI Raihan 24 Des 14.25 ("Yg lain sudah oke"), boleh dipakai di video baru. **Upi menunggu dia suka gambarnya.**
Berlaku hanya untuk video yang belum dibuat. Video jadi dan Pak Kantong tidak berubah.

## Memuat
Kode ada di branch `karakter-anime` (turunan `draft-akhir-tahun`): `git merge origin/karakter-anime`. `rakit/lapis.js` di branch itu sudah memuat `karakter.js` dan `pemain.js` sesudah `alat.js`, sebelum `wajah.js`, jadi `v<nomor>.js` langsung bisa memakai semua nama di bawah. Tokoh lama dan video 34, 36 sampai 40 tetap termuat (`node uji_muat.js`).

## Memanggil
`psg(c,'jaya',X,Z,1.1,{t,yaw,talk,blink:kedip(t),smile,sendiR:[siku,tangan],...})`, pose sama seperti tokoh lama.
- Angka pose selalu ukuran orang dewasa. Tinggi badan diskala sendiri, jadi pose bisa dipindah antar karakter. Skala `s` di `psg` dipakai sama untuk semua orang supaya beda tingginya benar.
- Benda di tangan (`atasL/R`, `bawahL/R`) tetap ukuran asli walau dipegang anak.
- Ganti baju, wajah tetap: `ganti('jaya','jaya_batik',{baju:'#..',bajuB:'#..',garisB:'#..'})`.
- Satu wajah hanya untuk satu orang per adegan: panggil `cekWajah(['jaya','mira','dodo'])`; error kalau dobel.

- Duduk: `duduk:1,hip:[-6,-164]`. Tinggi kursi sama untuk semua orang, kaki anak menggantung sendiri.
- Lengan: siku sekitar 100 sampai 135 dari bahu (bahu di y -467), jadi siku berdiri di y -350 sampai -375. Kalau siku lebih rendah, lengannya kepanjangan.
- Jalan: contoh `lewat()` di `klip_isi.js`.
- Ekspresi jadi: `...EKSPRESI.penasaran`, `.mikir`, `.paham` ("Oh, gitu kerjanya!"). Angka lepas: `lebar` (mata melebar), `alisNaik` (satu alis, tanda = sisi), `binar`.

## Sifat Upi (kata Raihan, 24 Des)
"pemuda kota berumur 25 tahun", "sangat penasaran akan suatu hal baru dan bagaimana suatu hal bekerja". Jadi dia yang bertanya, mendekat dan membungkuk melihat benda, mata lebar, satu alis naik, lalu "Oh, gitu kerjanya!" saat paham.
Dia tokoh tetap yang selalu bertanya "kok bisa?" (disetujui Raihan 24 Des 14.27); Pak Kantong juga tetap.

| nama | orang | cocok jadi |
|---|---|---|
| damar | 24 th, gondrong, tahi lalat, jenggot tipis | barista, ojol |
| upi | 25 th, rambut mengembang ke samping, sisi tipis, hoodie, headphone | pemuda kota yang penasaran |
| jaya | 48 th, botak, kumis tebal, perut buncit | pedagang, juragan warung |
| karso | 72 th, peci, jenggot putih, bungkuk | kakek, petani, pensiunan |
| ratna | 41 th, kerudung, wajah bulat | ibu rumah tangga, penjual kue |
| mira | 26 th, bob, kacamata bulat | pegawai, kasir |
| elsa | 31 th, ikal besar, bando | dokter, guru, pegawai bank |
| rio | 35 th, jabrik, rahang kotak, kekar | montir, sopir, pelatih |
| hendra | 56 th, beruban, kacamata kotak, tirus | guru, pegawai, apoteker |
| sum | 68 th, sanggul putih, pendek | nenek, penjual jamu |
| wati | 53 th, caping, tulang pipi lebar | petani, penjual sayur |
| dodo | 9 th, gempal, gigi ompong | anak SD |
| nia | 11 th, kepang dua, bintik pipi | anak SD, kakak |

Semuanya orang rekaan. Jangan beri label suku.
Cek gambar: `node lembar.js hasil.jpg resmi|upi|ekspresi|pose|siluet`; adegan uji: `node adegan.js kel.png` lalu `python3 gabung.py latar.png kel.png hasil.jpg`.
