# Animasi 2D Pak Kantong
- `lib.js` mesin lukis dan easing; `art.js` tokoh dan latar; `film.js` adegan, caption, kamera; `audio.py` musik, efek, gerak mulut.
- Cek frame: `python3 shot.py cek.jpg 0 2.4 4.8` (perlu voice.mp3 dan `python3 audio.py` dulu)
- Render: `./buat.sh ../audio/maskot-pak-kantong-lele.mp3 hasil.mp4`
- Perlu: ffmpeg, `pip install playwright numpy scipy opencv-python`, `playwright install chromium`
- Narasi mulai di detik 0,2 (`D` di film.js dan audio.py). `DUR` (film.js) = `T` (audio.py).

## Versi 2.5D
- `world25.js` kamera perspektif, tanah, silinder, blur fokus, Pak Kantong yang bisa menoleh (`pakW`), lele 3D (`fish3`); `front25.js` lele tampak depan; `film25.js` adegan contoh.
- Tetap memuat lib.js, art.js, film.js (caption, transisi, waktu narasi).
- Cek frame: `python3 shot25.py cek.jpg 0 2.4 4.8`. Render: `./buat25.sh narasi.mp3 hasil.mp4`
- Dunia: tanah Y=0, ke atas negatif, Z menjauh dari kamera. Atur kamera dengan `orbit()`, `CAM.y`, `CAM.hz`, fokus dengan `CAM.focus`, blur dengan `CAM.ap`.
