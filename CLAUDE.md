# Kantong Kiri

Baca [HANDOFF.md](HANDOFF.md) dulu. Di sana ada status, jadwal, aturan, dan cara kerja terbaru.

Yang paling penting:
- **Dua akun Claude dipakai bergantian, dan hanya satu yang bekerja pada satu waktu.** Sebelum membuat suara, render, unggah, jadwal, atau push: `python3 scripts/akun.py cek <akun-1 atau akun-2>`. Kalau bukan giliran akunmu, berhenti. Nama akunmu ada di memori channel; kalau tidak ada, tanya Raihan, jangan menebak. Aturannya di repo privat, `kerja/dua-akun.md`.
- Repo ini **publik**. Jangan menulis key, token, email, link Drive, percakapan, atau video yang belum tayang ke `main`.
- Tidak ada yang tayang publik tanpa "ya" dari Raihan untuk video, tanggal, dan platform itu.
- Tema, topik, dan jadwal diputuskan Claude. Raihan menilai visualnya.
- `git pull --rebase origin main` sebelum push. Jangan force-push ke `main`.
- Jangan sentuh `teman-dino/` dan workflow-nya, itu milik proyek lain.
- Aturan Raihan yang lengkap ada di repo privat `kantong-kiri-privat`, `kerja/keputusan-raihan.md`. Aturan di repo ini ringkasannya. Kalau aturan berubah, ubah di sana dulu, lalu ringkasannya di sini.
- Sebelum bekerja, baca catatan peranmu (produksi, penayangan, atau analisa) di repo privat, mulai dari `tim/ALUR-KERJA.md`. Kalau repo itu tidak bisa dibuka, `HANDOFF.md` dan `panduan/` sudah memuat ringkasannya.
- Setelah mengubah aturan atau keadaan, perbarui bagian tulisan tangan di `HANDOFF.md`.
- Naskah yang videonya belum mulai dibuat, daftar yang menunggu Raihan, dan catatan yang tidak untuk umum juga ada di repo privat `kantong-kiri-privat`. Jangan menyalinnya ke sini.
