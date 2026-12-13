"""Cek narasi: transkrip MP3 dengan Whisper (faster-whisper) lalu bandingkan dengan naskah.
Dipakai sendiri (python scripts/cek_narasi.py [mp3 ...]) atau diimpor oleh tts_gratis.py.
Hasil: audio/<nama>.cek.json berisi kata naskah yang tidak terdengar atau terdengar lain.
"""
import difflib, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
_model = None


def model():
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel("medium", device="cpu", compute_type="int8")
    return _model


def norm_words(text):
    from num2words import num2words
    text = text.lower().replace("-", " ")
    out = []
    for w in re.findall(r"[0-9]+(?:[.,][0-9]+)*|[a-zà-ÿ]+", text):
        if w[0].isdigit():
            try:
                w = num2words(int(re.sub(r"[.,]", "", w)), lang="id")
            except Exception:
                pass
            out += re.findall(r"[a-z]+", w)
        else:
            out.append(w)
    return out


def load_audio(mp3):
    """Decode ke 16 kHz mono float32 dengan ffmpeg (hindari decoder PyAV yang versinya bisa tidak cocok)."""
    import subprocess
    import numpy as np
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(mp3), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0


def transcribe(mp3):
    segs, _ = model().transcribe(load_audio(mp3), language="id", beam_size=5, vad_filter=False)
    return " ".join(s.text.strip() for s in segs)


def compare(script_text, heard_text):
    a, b = norm_words(script_text), norm_words(heard_text)
    problems = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        sw, hw = a[i1:i2], b[j1:j2]
        if op == "replace" and difflib.SequenceMatcher(None, "".join(sw), "".join(hw)).ratio() >= 0.85:
            continue  # beda ejaan kecil dari Whisper, bukan salah ucap
        if op == "insert":
            continue  # Whisper menambah kata, biasanya bukan masalah narasi
        problems.append({"naskah": " ".join(sw), "terdengar": " ".join(hw)})
    return problems


def check(mp3, naskah_path):
    heard = transcribe(mp3)
    problems = compare(pathlib.Path(naskah_path).read_text(encoding="utf-8"), heard)
    return {"audio": str(pathlib.Path(mp3).relative_to(ROOT)), "naskah": str(pathlib.Path(naskah_path).relative_to(ROOT)),
            "terdengar": heard, "masalah": problems, "lolos": not problems}


def main(paths):
    if not paths:
        paths = sorted((ROOT / "audio").glob("*.mp3")) + sorted((ROOT / "audio-tes").glob("*.mp3"))
    summary = []
    for mp3 in map(pathlib.Path, paths):
        mp3 = mp3.resolve()
        stem = mp3.stem.split("__")[0]
        naskah = ROOT / "naskah" / f"{stem}.txt"
        if not naskah.exists():
            continue
        r = check(mp3, naskah)
        mp3.with_suffix(".cek.json").write_text(json.dumps(r, indent=1, ensure_ascii=False))
        print(("LOLOS " if r["lolos"] else "MASALAH ") + mp3.name)
        for p in r["masalah"]:
            print(f"   naskah: {p['naskah']!r}  terdengar: {p['terdengar']!r}")
        summary.append(r)


if __name__ == "__main__":
    main(sys.argv[1:])
