"""Buat contoh musik dan efek. Berhenti pada penolakan pertama atau kalau perkiraan biaya melewati BATAS."""
import json, os, pathlib, sys, urllib.request, urllib.error
A = "https://api.elevenlabs.io"; K = os.environ["ELEVENLABS_API_KEY"]; BATAS = 2500
H = pathlib.Path("hasil"); H.mkdir(exist_ok=True)
daftar = json.load(open("daftar.json")); catat = []; kira = 0
for d in daftar:
    if d["jenis"] == "efek":
        b = {"text": d["teks"], "duration_seconds": d["detik"], "loop": d.get("ulang", False), "prompt_influence": d.get("patuh", 0.4), "model_id": "eleven_text_to_sound_v3"}
        p = "/v1/sound-generation?output_format=mp3_44100_192"; harga = 10 * d["detik"]
    else:
        b = {"prompt": d["teks"], "music_length_ms": int(d["detik"] * 1000), "force_instrumental": True, "model_id": "music_v2_5"}
        p = "/v1/music?output_format=mp3_48000_192"; harga = 900 * d["detik"] / 60
    if kira + harga > BATAS: catat.append({"nama": d["nama"], "lewat": "batas biaya"}); break
    r = urllib.request.Request(A + p, method="POST", data=json.dumps(b).encode(), headers={"xi-api-key": K, "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(r, timeout=400) as x:
            (H / (d["nama"] + ".mp3")).write_bytes(x.read())
            biaya = {k: v for k, v in x.headers.items() if "cost" in k.lower() or "credit" in k.lower() or "character" in k.lower()}
        kira += harga; catat.append({"nama": d["nama"], "status": 200, "perkiraan": harga, "biaya": biaya})
    except urllib.error.HTTPError as e:
        catat.append({"nama": d["nama"], "status": e.code, "pesan": e.read(1500).decode(errors="replace")}); break
(H / "catatan.json").write_text(json.dumps(catat, indent=1))
print("LOG", [(c["nama"], c.get("status")) for c in catat], flush=True)
