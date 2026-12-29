# Unggah YouTube Kantong Kiri tanpa vidIQ

Alat ini mengunggah dan menjadwalkan video (termasuk Shorts) langsung lewat YouTube Data API v3.
Reels Instagram lewat Buffer, lihat [instagram/README.md](../instagram/README.md).

| Berkas | Fungsi |
|---|---|
| `youtube-izin.py` | Izin OAuth sekali jalan, **di PC**. Menyimpan refresh token ke `rahasia/youtube-token.json`. |
| `unggah-youtube.py <folder>` | Unggah satu video. Bawaan privat. `--coba`, `--jadwal`, `--publik`, `--bukan-shorts`. |
| `youtube-daftar.py [id ...]` | Cek status: privat/publik, jadwal tayang, sudah diproses atau belum. |
| `youtube-publik.py <id ...>` | Jadikan video sendiri publik sekarang. |
| `tag-terlarang.txt` | Tag yang membuat unggahan berhenti. |
| `status-unggahan.md` | Catatan tiap unggahan (dibuat otomatis). |
| `../.github/workflows/youtube.yml` | Menjalankan semua di atas di GitHub Actions. Hanya dijalankan sesudah Raihan bilang "ya". |

Folder `rahasia/` tidak pernah masuk git (ada di `.gitignore`). Token dan client secret tidak pernah dicetak.

## Isi folder video

**Video baru tidak pernah ditaruh sebagai .mp4 di branch mana pun**, karena repo ini publik. Videonya diambil dari R2 dengan `r2:<sha256>:<byte>`, dan `kirim_batch.py` hanya menaruh judul, deskripsi, dan jadwalnya di branch sementara. Caranya: [r2/README.md](../r2/README.md).

Susunan lama, hanya untuk memahami batch lama. Satu folder = satu video:

```
unggah/s17-laundry/
  short-17-modal-laundry-kiloan.mp4   (tepat satu .mp4)
  info.md atau short-17-upload.md     (Judul:, Deskripsi:, Tag:, Kategori:, Jadwal:)
  caption.txt                         (opsional, menggantikan Deskripsi)
```

`Jadwal: 2027-01-08 17:00` dibaca sebagai WIB. Semua video diberi label "bukan untuk anak"
dan "berisi konten sintetis/AI", kategori bawaan 27 (Education), bahasa Indonesia.

## Setup sekali saja (dikerjakan Raihan)

### 1. Proyek Google Cloud baru, khusus Kantong Kiri
Proyek terpisah dari channel lain, karena kuota dihitung per proyek.

1. Buka console.cloud.google.com, klik pemilih proyek di atas, **New project**, beri nama misalnya `kantong-kiri-unggah`.
2. **APIs & Services > Library**, cari **YouTube Data API v3**, klik **Enable**.
3. **Google Auth Platform** (dulu "OAuth consent screen"), klik **Get started**:
   nama aplikasi `Kantong Kiri Unggah`, email kamu, Audience **External**, lalu selesaikan.
4. **Audience > Test users**: tambahkan email akun pemilik channel @kantongkiriid.
5. Masih di **Audience**, klik **Publish app** supaya statusnya **In production**.
   Ini penting: selama statusnya Testing, refresh token mati tiap 7 hari dan unggahan otomatis gagal.
   Untuk akun sendiri tidak perlu verifikasi Google.
6. **Clients > Create client**, jenis **Desktop app**, beri nama, **Create**, lalu **Download JSON**.
7. Simpan berkas itu sebagai `rahasia\youtube-client.json` di folder repo `kantong-kiri-narasi` di PC.

### 2. Environment dengan persetujuan (buat SEBELUM mengisi secret)
Di repo `kantong-kiri-narasi` di GitHub: **Settings > Environments > New environment**, nama `youtube-unggah`, lalu:
1. Centang **Required reviewers**, tambahkan `Rehanajmi75`. Biarkan "Prevent self-review" tidak dicentang.
2. **Deployment branches and tags**: pilih **Selected branches and tags**, **Add deployment branch or tag rule**, isi `main`.
3. **Save protection rules**.

Secret YouTube disimpan di environment ini, jadi hanya workflow dari `main` yang bisa memakainya,
dan GitHub bisa menahan run sampai kamu setujui, selama aturan reviewer itu terpasang.

### 3. Beri izin (di PC, sekali)
Di folder repo (sesudah `git pull`):

```
python youtube/youtube-izin.py --ke-github
```

- Browser terbuka. Masuk dengan akun pemilik channel. Kalau channel-nya Brand Account, pilih **Kantong Kiri**.
- Akan muncul layar "Google belum memverifikasi aplikasi ini". Itu aplikasi buatanmu sendiri:
  klik **Lanjutan**, lalu **Buka Kantong Kiri Unggah**, dan centang semua izin.
- Terminal harus menampilkan `Channel yang diberi izin: Kantong Kiri (UC9-hY57NOQcREweXsoeJDCQ)`.
  Kalau nama channel lain yang muncul, jalankan lagi dan pilih channel yang benar.
- Dengan `--ke-github`, dua secret langsung diisi lewat `gh` (perlu `gh auth login` sekali).
  Isinya dikirim lewat stdin, tidak tampil di layar.

Kalau tidak pakai `gh`: buka repo di GitHub, **Settings > Environments > youtube-unggah > Add environment secret**.
- `YOUTUBE_CLIENT_JSON`: buka `rahasia\youtube-client.json` di Notepad, salin semua isinya, tempel.
- `YOUTUBE_TOKEN_JSON`: sama, dari `rahasia\youtube-token.json`.

Jangan pernah menempel isi kedua berkas itu di chat, issue, atau commit.

## Cara pakai

GitHub > **Actions > YouTube Kantong Kiri > Run workflow**, pilih `aksi`:

| aksi | Arti | Perlu persetujuan |
|---|---|---|
| `coba` | Cek metadata, ukuran 9:16, durasi, tag terlarang. Tidak mengunggah. | Tidak |
| `privat` | Unggah privat | Ya |
| `jadwal` | Unggah privat lalu tayang otomatis sesuai `Jadwal:` (atau input `jadwal` untuk satu video) | Ya |
| `publik` | Unggah langsung publik | Ya |
| `daftar` | Cek status video | Ya |
| `jadikan-publik` | Ubah video privat jadi publik | Ya |
| `jadikan-privat` | Jadikan privat dan batalkan jadwal tayang (video tidak dihapus) | Ya |
| `ganti-jam` | Ganti jam tayang video yang masih privat dan terjadwal: `video_id` boleh beberapa, `jadwal` = `17:00` (tanggal tetap). Tanpa unggah ulang, dibaca ulang dari YouTube, lalu dicatat. Untuk memindah tanggal: `YYYY-MM-DD HH:MM`, satu video | Ya |

Satu run bisa berisi satu batch (beberapa folder). Semua folder dicek dulu; kalau satu salah, tidak ada yang diunggah.
Sesudah semua berhasil, branch video dihapus dan `status-unggahan.md` diperbarui di `main`.

Aksi yang menayangkan hanya dijalankan sesudah "ya" dari Raihan untuk video itu, apa pun setelan persetujuan di GitHub.
Kalau GitHub meminta persetujuan: buka run-nya, klik **Review deployments**, centang `youtube-unggah`, **Approve and deploy**.

## Alur produksi harian (dikerjakan Claude)

Sesudah setup di atas selesai dan unggahan tes pertama berhasil, Shorts naik lewat API:

1. Video final dan paket unggahnya (judul, deskripsi, tag) disiapkan menurut [panduan/produksi.md](../panduan/produksi.md).
2. `python3 youtube/kirim_batch.py --item <nama> r2:<sha256>:<byte> <paket.md> "<YYYY-MM-DD HH:MM>" ...`
   mengecek tiap video, menaruh batch di branch sementara `video-yt-<waktu>`, dan menjalankan `aksi=coba`.
3. Claude meminta "ya" untuk semua video hari itu, dengan judul, tanggal, jam, dan platform tiap video disebut.
4. Setelah "ya", Claude menjalankan `aksi=jadwal` untuk semua folder batch.
5. Setelah run selesai, branch video terhapus otomatis, dan `status-unggahan.jsonl` di `main` berisi id, URL
   dan jam tayang tiap video. Papan jadwal dan `HANDOFF.md` membacanya sendiri.

## Kuota (dicek 15 Des 2026 di Quota Calculator resmi)
- `videos.insert` sekarang punya ember kuota sendiri: 1 unit per unggahan, batas bawaan **100 unggahan per hari** per proyek.
- Sisanya dari kuota 10.000 unit/hari: `videos.list` 1 unit, `videos.update` (jadikan publik) 50 unit.
- Kuota reset tengah malam waktu Pasifik, sekitar 15.00 WIB.
- YouTube juga punya batas unggah harian per channel di luar API; kalau kena, pesannya `uploadLimitExceeded`.

## Video terkunci privat
Dokumentasi saat ini menyebut video dari proyek API yang belum diverifikasi tidak lagi dibatasi privat.
Tetap periksa sesudah unggahan pertama: skrip memberi PERINGATAN kalau jadwal tayang atau status publik
tidak tersimpan. Kalau di YouTube Studio videonya berlabel terkunci, ajukan audit
"YouTube API Services" lewat formulir audit dan kepatuhan di dokumentasi YouTube API.

## Mencabut izin
myaccount.google.com/permissions, hapus "Kantong Kiri Unggah". Lalu hapus kedua secret di environment.
