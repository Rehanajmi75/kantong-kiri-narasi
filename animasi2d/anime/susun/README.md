# Uji panduan gaya 2.5D (23 Des 2026), satu adegan pentol
Lima langkah dari Raihan:
1. Lukisan utama utuh: `siapUtama()` dan `utama()` di `../lukis.js`, diekspor `master.js`.
2. Lapisan: `siap.py` (guas dan masker goyang). `pisah.py` untuk memotong satu gambar jadi lapisan dan mengisi bagian yang tertutup.
3. Paralaks, 4. gerak awan, daun, rumput, uap, debu, 5. kamera dan cahaya: `susun.py`, pengaturan di `adegan.json`.
Lapisan tokoh dan gerobak: `kelompok()` di `../lukis.js`, dirender `grup.js`, lalu disatukan dengan latar oleh `poles.py`.
`render.sh <adegan> <grup> <keluar> <jumlah frame>`; `cekklip.py` mengukur kedip antar frame.
Path di skrip masih menunjuk ke `/tmp/kerja`; rapikan sebelum dipakai di GitHub Actions. Perlu `@napi-rs/canvas`, `opencv-python-headless`, `numpy`, `ffmpeg`.

Garis tepi tokoh terlihat (pilihan Raihan, 23 Des): `SET="GARIS=1" node grup.js ...` lalu `SAPU=.35 python susun.py ...`.

Dua adegan lain (teras brosur, lapak sepi): `../dua.js`, `node dua_run.js` untuk latar acuan dan kelompok, `python diam.py <Brosur|Sepi> <latar> <keluar.jpg>` untuk gambar diam.

PILIHAN RAIHAN (24 Des): tokoh, gerobak, dan benda persis gaya awal, latar tetap lukisan. Pakai `ASLI=1` di semua langkah (`SET="ASLI=1" node grup.js`, `ASLI=1 node dua_run.js g`, `ASLI=1 python diam.py / susun.py`).

Sampel 14,6 detik tiga adegan (24 Des): `pisah3.py` (lapisan teras T dan sepi S), `sampel.js teks`, `jalansampel.sh`, `suara_sampel.py`, lalu ffmpeg. Waktu dan teks di `sampel.json`.

Short 33 penuh, 48 detik, 12 adegan (24 Des): `../pentol33.js`, `waktu33.py` (waktu kata, kamera, teks), `penuh.js teks`, `jalanpenuh.sh`, `suara33.py`, lalu ffmpeg loudnorm I=-16.
