# Kantong Kiri: narasi otomatis

Setiap file `naskah/<nama>.txt` yang di-push ke `main` otomatis dijadikan `audio/<nama>.mp3`
lewat ElevenLabs (suara "Maliq - Indonesian Social Media Narrator", model Eleven Multilingual v2, kecepatan 1.2).

## Pengaturan sekali saja
1. Di ElevenLabs, buat API key khusus repo ini. Izin yang dibutuhkan: **Text to Speech: Access** dan **Voices: Read**.
   Tambahkan **Voices: Write** hanya kalau workflow gagal karena suara Maliq belum ada di My Voices.
2. Di repo ini: Settings > Secrets and variables > Actions > New repository secret.
   Nama: `ELEVENLABS_API_KEY`, isi: API key tadi.

Jangan pernah menaruh API key sebagai file di repo.

## Catatan
- Angka ditulis dengan huruf di naskah supaya dibaca dengan benar.
- Untuk membuat ulang narasi, hapus MP3-nya lalu push.
- Setiap narasi memakai kredit ElevenLabs dari paket kamu.
