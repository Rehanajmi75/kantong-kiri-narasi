# Gaya anime lukis 2.5D

Dipakai produksi sejak Short 33. Cara membuat video baru ada di `panduan/produksi.md`.

| Folder | Isi |
|---|---|
| `rakit/` | Penyusun video: waktu kata, lapisan, kamera, suara, sampul. `v34` sampai `v42` adalah contoh jadinya |
| `karakter/` | 13 karakter dengan wajah berbeda |
| `latar/` | Latar lukisan yang sudah dipilih, dan isi prompt-nya |
| `draf/` | Komposisi latar (acuan) dan gambar kunci Short 34 sampai 40 |
| `draf-benda/` | Gambar kunci Short 41 sampai 45 |
| `susun/` | Mesin parallax, dan video Short 33 pentol (path masih `/tmp/kerja`) |

## Mesin tokoh dan latar

Tokoh dan latar digambar penuh dari kode, memakai kamera 2.5D di `../world25.js` dan alat di `../lib.js`. File mesin bersama tidak diubah.
- `tokoh.js`: orang dengan sendi. Isi rata, satu nada bayangan, garis tipis. `orang(c, 'bang'|'anak', pose)`; kepala menoleh lewat `yaw` -1..1; `talk`, `blink`, `sedih`, `smile`, `look` untuk wajah; `sendiL/R` untuk siku dan pergelangan yang ditentukan sendiri.
- `dunia.js`: alat latar lukis (awan, daun, genteng, rumput, pisang, kelapa, tanah berbintik, serat kertas).
- `pentol.js`: tiga adegan contoh `sSD`, `sBR`, `sSP`, lembar pose, dan pembanding `adeganAI` dengan latar gambar.
- `cek.js`, `jalan.js`: cek frame tanpa browser. Perlu `npm i @napi-rs/canvas` dan `baloo.ttf` (hasil ubah dari `../baloo.woff2`).
  `node cek.js "lapSekolah();buatGerobak()" sSD hasil 0.4 1.4`
- Gaya ini asli buatan sendiri. Jangan meniru tokoh, adegan, atau logo studio mana pun, dan jangan pakai nama studio di judul, caption, atau nama file.
