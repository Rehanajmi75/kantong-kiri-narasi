# Untuk agent Gemini

Baca [HANDOFF.md](HANDOFF.md) dulu. Status, jadwal, aturan, dan cara kerja ada di sana dan di folder `panduan/`. Panduan panjang yang dulu ada di berkas ini sudah usang dan diganti.

Pembagian peran (keputusan Raihan, 23 Desember 2026):
- **Claude memegang seluruh produksi**, termasuk topik, slot, unggah, dan jadwal.
- **Gemini hanya mengerjakan tugas yang langsung diberikan Raihan.** Tanpa tugas dari dia, jangan mulai apa pun.
- Kalau tugasnya membuat Short, ikuti [panduan/produksi.md](panduan/produksi.md) bagian 1 sampai 5, lalu berhenti dan laporkan. Kalau repo privat di bagian 1 tidak bisa dibuka, minta naskahnya ke Raihan. Bagian 6 (tayang) dikerjakan Claude setelah Raihan bilang "ya".
- Jangan jalankan aksi `youtube.yml` selain `coba` dan `daftar`, dan jangan jalankan aksi `tiktok.yml` selain `coba` dan `cek-akun`.

Larangan:
- Repo ini publik. Jangan menulis key, token, atau data pribadi ke berkas, commit, log, atau issue, dan jangan minta Raihan menempelkannya di chat.
- Jangan ada berkas video di `main`. Jangan force-push ke `main`.
- Jangan render atau memasang apa pun di PC Raihan. Semua render lewat GitHub Actions.
- Jangan sentuh `teman-dino/` dan workflow-nya.
- Jangan mengarang angka, skor, atau sumber.
