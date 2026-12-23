# Animasi 2D Pak Kantong
- `lib.js` mesin lukis dan easing; `art.js` tokoh dan latar; `film.js` adegan, caption, kamera; `audio.py` musik, efek, gerak mulut.
- Cek frame: `python3 shot.py cek.jpg 0 2.4 4.8` (perlu voice.mp3 dan `python3 audio.py` dulu)
- Render: `./buat.sh ../audio/maskot-pak-kantong-lele.mp3 hasil.mp4`
- Perlu: ffmpeg, `pip install playwright numpy scipy opencv-python`, `playwright install chromium`
- Narasi mulai di detik 0,2 (`D` di film.js dan audio.py). `DUR` (film.js) = `T` (audio.py).
