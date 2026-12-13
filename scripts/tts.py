"""Ubah setiap naskah/*.txt yang belum punya audio/*.mp3 menjadi MP3 lewat ElevenLabs.

Kunci API dibaca dari env ELEVENLABS_API_KEY (GitHub Actions secret), tidak pernah dicetak.
Untuk membuat ulang satu narasi, hapus file MP3-nya lalu push.
"""
import json
import os
import pathlib
import sys
import urllib.parse
import urllib.request

API = "https://api.elevenlabs.io"
VOICE_NAME = os.environ.get("VOICE_NAME", "Maliq - Indonesian Social Media Narrator")
MODEL_ID = os.environ.get("MODEL_ID", "eleven_multilingual_v2")
SPEED = float(os.environ.get("SPEED", "1.2"))  # 0.7 sampai 1.2; 1.2 = paling cepat yang diizinkan ElevenLabs
ROOT = pathlib.Path(__file__).resolve().parent.parent
KEY = os.environ.get("ELEVENLABS_API_KEY", "")


def call(method, path, body=None, accept="application/json"):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(API + path, data=data, method=method)
    req.add_header("xi-api-key", KEY)
    req.add_header("Accept", accept)
    if data is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=300) as r:
            return r.read()
    except urllib.error.HTTPError as e:
        detail = e.read().decode(errors="replace")[:500]
        sys.exit(f"ElevenLabs {method} {path.split('?')[0]} gagal: HTTP {e.code} {detail}")


def find_voice_id():
    if os.environ.get("VOICE_ID"):
        return os.environ["VOICE_ID"]
    q = urllib.parse.quote(VOICE_NAME.split(" - ")[0])
    mine = json.loads(call("GET", f"/v2/voices?search={q}&page_size=50"))
    for v in mine.get("voices", []):
        if v.get("name", "").strip().lower() == VOICE_NAME.lower():
            return v["voice_id"]
    for v in mine.get("voices", []):
        if v.get("name", "").lower().startswith(VOICE_NAME.split(" - ")[0].lower()):
            return v["voice_id"]
    shared = json.loads(call("GET", f"/v1/shared-voices?search={q}&page_size=50"))
    for v in shared.get("voices", []):
        if v.get("name", "").strip().lower() == VOICE_NAME.lower():
            added = json.loads(call("POST", f"/v1/voices/add/{v['public_owner_id']}/{v['voice_id']}",
                                    {"new_name": VOICE_NAME}))
            return added["voice_id"]
    sys.exit(f"Suara '{VOICE_NAME}' tidak ditemukan. Isi VOICE_ID di workflow.")


def main():
    if not KEY:
        sys.exit("Secret ELEVENLABS_API_KEY belum diisi di Settings > Secrets and variables > Actions.")
    todo = []
    for txt in sorted((ROOT / "naskah").glob("*.txt")):
        mp3 = ROOT / "audio" / (txt.stem + ".mp3")
        text = txt.read_text(encoding="utf-8").strip()
        if text and not mp3.exists():
            todo.append((txt, mp3, text))
    if not todo:
        print("Tidak ada naskah baru.")
        return
    voice_id = find_voice_id()
    for txt, mp3, text in todo:
        body = {
            "text": text,
            "model_id": MODEL_ID,
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "speed": SPEED},
        }
        audio = call("POST", f"/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128", body,
                     accept="audio/mpeg")
        mp3.parent.mkdir(exist_ok=True)
        mp3.write_bytes(audio)
        print(f"{txt.name} -> {mp3.name} ({len(text)} karakter, {len(audio)} byte)")


if __name__ == "__main__":
    main()
