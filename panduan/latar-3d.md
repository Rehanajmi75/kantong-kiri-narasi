# Video dengan latar 3D

Tokohnya tetap tokoh 2D yang sama (Upi dan warga). Jalan, rumah, gerobak, dan benda di sekitarnya dibangun dalam 3D bergaya kartun, jadi waktu kamera bergerak tempatnya terasa dalam.
Raihan memilih gaya ini 2 Jan 2027, kira-kira **satu video per hari**, sambil menambah bagian 3D sedikit demi sedikit. Contoh jadinya: Short 73 (`rakit/v73.py`, `rakit/v73.js`).

Kodenya di `animasi2d/anime/tiga-d/`. Semua jalan di CPU dengan Blender dari pip (`bpy`), gratis.

## Urutan kerja

### 1. Cari dulu di daftar

```
cd animasi2d/anime/pustaka
node cari.js "pasar pagi, warung, gerobak bakso"          2D dan 3D sekaligus
node cari.js "pasar, warung" --3d --tempat                hanya tempat 3D
```

| Yang ditemukan | Yang dikerjakan |
|---|---|
| Tempatnya ada di 3D | Pakai. Cukup ganti sudut kamera |
| Tempatnya hanya ada di 2D | Boleh pakai yang 2D untuk video biasa. Untuk video 3D hari itu, susun tempatnya dari bagian 3D |
| **Tempatnya belum ada di 2D maupun 3D** | **Langsung bangun dalam 3D**, jangan buat lukisan 2D baru (aturan Raihan, 2 Jan 2027) |

Foto kecil tiap bagian: `tiga-d/contoh/<nama>.jpg`.

**Supaya hemat:** satu tempat untuk seluruh video, beda sudut kamera tiap adegan. Paling banyak satu tempat baru per video. Jangan membaca `benda3d.py` utuh: cara panggil di daftar sudah cukup.

### 2. Kalau tempatnya belum ada

Tambah satu fungsi di `tiga-d/tempat3d.py`, disusun dari bagian yang ada. Contoh kecil:

```python
def depan_warung():
    """Warung di pinggir jalan, siang."""
    c=C.siang_kampung();tanah();tanah(-60,60,17,120,g='jauh')
    rumah(0,14,0,18,12,9,5.6,'#f0cf9a','#b8604a',depan=(('pintu',-5),('jendela',0,2),('jendela',5,2)))
    meja_kayu(-3,6);stoples(-4,6,z=3.21,g='depan');bangku_plastik(2,5,15);pohon_kelapa(12,40)
    awan(((9,150,62,9.5,16),))
    return dict(cahaya=c,kam=[(-5,-22,5),(5,-22,5),(0,-10,5)],uk={},jangkar={})
```

- 1 satuan = 100 satuan gambar tokoh. Orang dewasa sekitar 7,4. Meja 3 sampai 3,2. Pintu 5,9. x ke kanan, y menjauh, z ke atas. Tokoh biasanya di y 0 sampai 7, rumah mulai y 14.
- `kam`: titik-titik tempat kamera akan berdiri. Bidang yang tidak terlihat dari sana dibuang.
- Lihat dulu tanpa panggang, sekitar 10 detik sekali lihat: `python3 siapkan.py depan_warung intip 0 -20 4.6 0 5 2400 1010 /tmp/a.jpg`. Angkanya: kamera x y z, titik yang dituju x y, tele, tinggi cakrawala.
- Sudah bagus: `python3 siapkan.py depan_warung`. Cahayanya dihitung **sekali** (6 sampai 15 menit) dan disimpan di `tiga-d/jadi/<tempat>/`. Simpan folder itu di repo. Kalau hanya satu grup yang berubah: `python3 siapkan.py <tempat> 56 .75 gerobak`.

**Benda baru** ditulis sebagai fungsi sendiri di `benda3d.py`, tidak ditulis langsung di tempatnya: `def nama(x=0,y=0,putar=0,...)`, asal di tengah bawah, depannya menghadap -y. Bentuk dasarnya di `alat3d.py`: `kotak`, `putar` (benda bulat dari garis tepi), `tabung`, `bola`, `teks`, `jala`. Nomor terakhir `garis` memberi garis tepi; beri pada benda di depan, jangan pada rumah. Benda berongga atau lembaran ditutup tepinya, kalau tidak garis tepinya menutupi muka.

Jangan membuat logo, kemasan asli, atau tiruan toko.

### 3. Tag, wajib

Tempat atau bagian baru masuk `pustaka/daftar.txt` di commit yang sama:

```
depan_warung | 3d | tempat | warung pinggir jalan siang jajan kampung toko | depan_warung()
```

Jenisnya: tempat, benda, bangunan, tanaman, langit, cahaya, gerak. Tag paling sedikit tiga kata yang akan dipakai orang untuk mencari. Lalu:

```
python3 animasi2d/anime/tiga-d/periksa3d.py                          semua bagian, kurang dari 1 menit
python3 animasi2d/anime/tiga-d/periksa3d.py depan_warung,stoples     yang baru saja
```

Ia gagal kalau ada yang error, kosong, dobel, kurang tag, atau ada di kode tapi belum masuk daftar. Foto kecilnya ikut dibuat; commit juga. **Video belum selesai sebelum ini BERES.**

### 4. Adegan

Sama dengan video anime biasa ([produksi.md](produksi.md) bagian 3a), dengan tambahan ini. Salin `v73.py` dan `v73.js`.

`v<nomor>.py`:

| Nama | Isi |
|---|---|
| `TIGAD` | Nama tempat |
| `ADEGAN` | Frasa awal tiap adegan, kolom kedua hanya menentukan suara sekitar (`malam`, `kampung`, `pasar`) |
| `KAM` | Kamera awal dan akhir tiap adegan: `(x,y,z, tujuan x,y, tele, cakrawala)` |
| `ORANG` | `{'upi':(x,y),...}` tiap adegan. Yang y-nya lebih kecil berdiri lebih depan |
| `GERAK` | Benda bergerak tiap adegan: `['masak','nasgor']`, `['ayam',x,y,arah,besar]`, atau `[]` |
| `UAP` | Titik wajan, kalau ada yang masak. Siang: tambahkan `PENDAR=0` |

`v<nomor>.js`: `TOKOH[n]={upi:(c,t)=>orang3(c,'upi',{...})}` dengan pose biasa, dan `LAYAR[n]=(c,t)=>{kar(...)}` untuk kartu. `layar3(x,y,z,t)` memberi letak di layar untuk sebuah titik 3D, supaya label bisa menempel di bendanya.

Aturan kamera: bergerak pelan, karena tokohnya gambar datar. Jarak kamera ke orang 11 sampai 14 untuk dekat, 18 sampai 24 untuk utuh. Kartu di y 440 dan teks ucapan di y 100 sampai 300, jadi cakrawala 1100 sampai 1190 untuk adegan dekat.

### 5. Cek, lalu render

```
bash animasi2d/anime/rakit/siap.sh 74
bash animasi2d/anime/rakit/cek.sh 74 cek.jpg 6 1 5 9 14       lembar frame, sekitar 5 detik per frame
python3 r2/render.py mulai 74 && python3 r2/render.py ambil 74
```

Perintahnya sama dengan video biasa: `TIGAD` di `v<nomor>.py` yang membelokkannya ke mesin 3D. Rendernya sekitar 10 kali lebih lama: Short 73 (55 detik) selesai sekitar 1 jam, 10 potongan sekaligus, gratis. Jadi `ambil` perlu diulang beberapa kali. Cek dulu lembar framenya sebelum render, karena mengulang berarti menunggu satu jam lagi.
Lihat satu per satu: kaki menapak, tangan di depan benda yang benar, orang tidak menembus meja, wajah tidak tertutup tiang atau lampu, kartu tidak menutupi wajah.

### 6. Sampul

`BERSIH=1 bash animasi2d/anime/tiga-d/frame.sh 74 /tmp/kerja/smp 20,80 100 32` membuat frame tanpa kartu dan teks (frame = detik x 60). Pasang kata-katanya sesuai [sampul.md](sampul.md).

## Yang mudah salah

- Kamera di `layar3` (js), `render3d.py`, dan `poles3d.py` memakai rumus gerak yang sama. Ubah ketiganya bersama.
- Mengubah `benda3d.py` mengubah semua tempat yang dipanggang ulang sesudahnya. Tambah pilihan baru dengan nilai bawaan yang lama.
- Kamera di luar `kam` bisa melihat benda berlubang. Tambah titiknya lalu panggang ulang.
- Paket `bpy` harus versi yang sama dengan di `siap.sh`, dan versi itu hanya ada untuk Python 3.13. Di GitHub Actions, Python-nya dipasang sendiri oleh `video-draf.yml`.
