# Karakter anime Kantong Kiri (STATUS: menunggu Raihan suka wajahnya, jangan dipakai di video dulu)
Berlaku hanya untuk video yang belum dibuat. Video jadi dan Pak Kantong tidak berubah.

## Memuat
Tambahkan `karakter.js` lalu `pemain.js` SETELAH `gambar.js` dan `alat.js` di daftar file (lihat `lembar.js`), dan folder `karakter` ke daftar folder. File mesin lain tidak diubah; tokoh lama tetap jalan.

## Memanggil
`psg(c,'jaya',X,Z,1.1,{t,yaw,talk,blink:kedip(t),smile,sendiR:[siku,tangan],...})`, pose sama seperti tokoh lama.
- Angka pose selalu ukuran orang dewasa. Tinggi badan diskala sendiri, jadi pose bisa dipindah antar karakter. Skala `s` di `psg` dipakai sama untuk semua orang supaya beda tingginya benar.
- Benda di tangan (`atasL/R`, `bawahL/R`) tetap ukuran asli walau dipegang anak.
- Ganti baju, wajah tetap: `ganti('jaya','jaya_batik',{baju:'#..',bajuB:'#..',garisB:'#..'})`.
- Satu wajah hanya untuk satu orang per adegan: panggil `cekWajah(['jaya','sinta','dodo'])`; error kalau dobel.

| nama | orang | cocok jadi |
|---|---|---|
| damar | 24 th, gondrong, tahi lalat, jenggot tipis | barista, ojol |
| jaya | 48 th, botak, kumis tebal, perut buncit | pedagang, juragan warung |
| karso | 72 th, peci, jenggot putih, bungkuk | kakek, petani, pensiunan |
| ratna | 41 th, kerudung, wajah bulat | ibu rumah tangga, penjual kue |
| sinta | 26 th, bob, kacamata bulat | pegawai, kasir |
| elsa | 31 th, ikal besar, bando | dokter, guru, pegawai bank |
| rio | 35 th, jabrik, rahang kotak, kekar | montir, sopir, pelatih |
| hendra | 56 th, beruban, kacamata kotak, tirus | guru, pegawai, apoteker |
| sum | 68 th, sanggul putih, pendek | nenek, penjual jamu |
| wati | 53 th, caping, tulang pipi lebar | petani, penjual sayur |
| dodo | 9 th, gempal, gigi ompong | anak SD |
| nia | 11 th, kepang dua, bintik pipi | anak SD, kakak |

Semuanya orang rekaan. Jangan beri label suku.
Cek gambar: `node lembar.js hasil.jpg resmi|ekspresi|pose|siluet`; adegan uji: `node adegan.js kel.png` lalu `python3 gabung.py latar.png kel.png hasil.jpg`.
