# Teman Dino: suara gratis (tes)

Folder ini terpisah dari narasi Kantong Kiri. Push `teman-dino/naskah/<ep>.json` (salinan `video/<ep>/adegan.json`
dari repo teman-dino) dan workflow `teman-dino-suara.yml` membuat `teman-dino/audio/<ep>/` dengan VoxCPM2 di CPU gratis.

- `klon/`: meniru suara tokoh yang dipakai sejak Ep01 (`ref/<dino>.wav`, potongan suara ElevenLabs Voice Design proyek, bukan suara orang sungguhan).
- `desain/`: suara tokoh baru dari deskripsi teks "cartoon mascot voice".
- `pratinjau-<varian>.mp3`: semua baris berurutan dengan jeda adegan. `cek.json`: hasil cek Whisper per baris.

Untuk membuat ulang, hapus folder `audio/<ep>` lalu push.
