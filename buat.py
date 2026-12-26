"""Cek izin kunci saja. Semua permintaan pembuatan di sini sengaja tidak sah, jadi tidak memakai kredit."""
import json, os, pathlib, urllib.request, urllib.error
A = "https://api.elevenlabs.io"; K = os.environ["ELEVENLABS_API_KEY"]
H = pathlib.Path("hasil"); H.mkdir(exist_ok=True)
def minta(m, p, b=None):
    r = urllib.request.Request(A + p, method=m, data=json.dumps(b).encode() if b is not None else None)
    r.add_header("xi-api-key", K)
    if b is not None: r.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(r, timeout=60) as x: return x.status, x.read(4000).decode(errors="replace")
    except urllib.error.HTTPError as e: return e.code, e.read(1500).decode(errors="replace")
out = {}
out["langganan"] = minta("GET", "/v1/user/subscription")
out["efek"] = minta("POST", "/v1/sound-generation", {"text": "x", "duration_seconds": 999})
out["musik"] = minta("POST", "/v1/music", {"prompt": "x", "music_length_ms": 1, "model_id": "music_v2_5"})
(H / "cek.json").write_text(json.dumps(out, indent=1))
print("LOG", {k: v[0] for k, v in out.items()})
