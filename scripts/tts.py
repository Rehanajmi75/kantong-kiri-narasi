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
VOICE_NAME = os.environ.get("VOICE_NAME", "re-v1")
MODEL_ID = os.environ.get("MODEL_ID", "")  # kosong = cari model "Eleven v4" lewat API
MODEL_NAME = os.environ.get("MODEL_NAME", "Eleven v4")
STABILITY = float(os.environ.get("STABILITY", "1.0"))  # Robust
SIMILARITY = float(os.environ.get("SIMILARITY", "0.8"))
LANGUAGE = os.environ.get("LANGUAGE", "id")
SPEED = float(os.environ.get("SPEED", "1.2"))  # 0.7 sampai 1.2; 1.2 = paling cepat yang diizinkan ElevenLabs
ROOT = pathlib.Path(__file__).resolve().parent.parent
KEY = os.environ.get("ELEVENLABS_API_KEY", "")


def call(method, path, body=None, accept="application/json", soft=False):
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
        if soft:
            return e.code, detail
        sys.exit(f"ElevenLabs {method} {path.split('?')[0]} gagal: HTTP {e.code} {detail}")


def find_model_id():
    if MODEL_ID:
        return MODEL_ID
    res = call("GET", "/v1/models", soft=True)
    if not isinstance(res, bytes):
        print(f"Daftar model tidak bisa dibaca (HTTP {res[0]}), pakai eleven_v4")
        return "eleven_v4"
    models = json.loads(res)
    print("Model tersedia:", ", ".join(f"{m.get('name')}={m.get('model_id')}" for m in models))
    for m in models:
        if m.get("name", "").strip().lower() == MODEL_NAME.lower():
            return m["model_id"]
    sys.exit(f"Model '{MODEL_NAME}' tidak ditemukan di API.")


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


def save_quota():
    """Catat sisa kredit karakter ElevenLabs ke audio/_kuota.json (hanya angka, tanpa kunci)."""
    import datetime
    res = call("GET", "/v1/user/subscription", soft=True)
    if not isinstance(res, bytes):
        print(f"Sisa kredit tidak bisa dibaca (HTTP {res[0]})")
        return
    sub = json.loads(res)
    used, limit = sub.get("character_count"), sub.get("character_limit")
    q = {"checked_at": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
         "character_count": used, "character_limit": limit,
         "remaining": (limit - used) if isinstance(used, int) and isinstance(limit, int) else None,
         "next_reset_unix": sub.get("next_character_count_reset_unix")}
    (ROOT / "audio").mkdir(exist_ok=True)
    (ROOT / "audio" / "_kuota.json").write_text(json.dumps(q, indent=1))
    print(f"Sisa kredit ElevenLabs: {q['remaining']} dari {limit}")


def main():
    if not KEY:
        sys.exit("Secret ELEVENLABS_API_KEY belum diisi di Settings > Secrets and variables > Actions.")
    hanya = set(os.environ.get("HANYA", "").split())  # kosong = semua naskah yang belum punya MP3
    tak_ada = [n for n in sorted(hanya) if not (ROOT / "naskah" / f"{n}.txt").is_file()]
    if tak_ada:
        sys.exit(f"Naskah tidak ada: {', '.join(tak_ada)}")
    todo = []
    for txt in sorted((ROOT / "naskah").glob("*.txt")):
        if hanya and txt.stem not in hanya:
            continue
        mp3 = ROOT / "audio" / (txt.stem + ".mp3")
        text = txt.read_text(encoding="utf-8").strip()
        if text and not mp3.exists():
            todo.append((txt, mp3, text))
    if not todo:
        print("Tidak ada naskah baru.")
        save_quota()
        return
    voice_id = find_voice_id()
    model_id = find_model_id()
    print(f"Suara {VOICE_NAME} = {voice_id}, model = {model_id}")
    for txt, mp3, text in todo:
        settings = {"stability": STABILITY, "similarity_boost": SIMILARITY, "speed": SPEED}
        body = {"text": text, "model_id": model_id, "voice_settings": settings, "language_code": LANGUAGE}
        dropped = []
        path = f"/v1/text-to-speech/{voice_id}?output_format=mp3_44100_128"
        while True:
            res = call("POST", path, body, accept="audio/mpeg", soft=True)
            if isinstance(res, bytes):
                break
            code, detail = res
            print(f"HTTP {code}: {detail}")
            if code in (400, 422) and "language_code" in body:
                body.pop("language_code"); dropped.append("language_code"); continue
            if code in (400, 422) and "speed" in settings:
                settings.pop("speed"); dropped.append("speed"); continue
            sys.exit(f"ElevenLabs menolak {txt.name}: HTTP {code}")
        mp3.parent.mkdir(exist_ok=True)
        mp3.write_bytes(res)
        meta = {"voice": VOICE_NAME, "voice_id": voice_id, "model_id": model_id, "voice_settings": settings,
                "language_code": body.get("language_code"), "dropped": dropped, "chars": len(text)}
        mp3.with_suffix(".json").write_text(json.dumps(meta, indent=1))
        print(f"{txt.name} -> {mp3.name} ({len(text)} karakter, {len(res)} byte), dilewati: {dropped}")

    save_quota()

if __name__ == "__main__":
    main()
