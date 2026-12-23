"""Cek narasi: transkrip MP3 dengan Whisper (faster-whisper) lalu bandingkan dengan naskah.
Dipakai sendiri (python scripts/cek_narasi.py [mp3 ...]) atau diimpor oleh tts_gratis.py.
Hasil: audio/<nama>.cek.json berisi kata naskah yang tidak terdengar atau terdengar lain.
"""
import difflib, json, os, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
_model = None


def model():
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        _model = WhisperModel(os.environ.get("WHISPER_MODEL", "medium"), device="cpu", compute_type="int8")
    return _model


SATUAN = ["nol", "satu", "dua", "tiga", "empat", "lima", "enam", "tujuh", "delapan", "sembilan"]


def angka_id(n):
    """Bilangan bulat ke kata bahasa Indonesia (tanpa dependensi)."""
    if n < 10:
        return SATUAN[n]
    if n < 20:
        return {10: "sepuluh", 11: "sebelas"}.get(n) or SATUAN[n - 10] + " belas"
    if n < 100:
        return SATUAN[n // 10] + " puluh" + ("" if n % 10 == 0 else " " + SATUAN[n % 10])
    for besar, nama in ((10**12, "triliun"), (10**9, "miliar"), (10**6, "juta"), (1000, "ribu"), (100, "ratus")):
        if n >= besar:
            depan, sisa = divmod(n, besar)
            kata = ("se" + nama) if depan == 1 and besar in (100, 1000) else angka_id(depan) + " " + nama
            return kata + ("" if sisa == 0 else " " + angka_id(sisa))


def _angka(tok):
    """'1.500' -> seribu lima ratus, '1,5' / '1.5' -> satu koma lima."""
    if re.fullmatch(r"\d{1,3}(?:\.\d{3})+", tok):
        return angka_id(int(tok.replace(".", "")))
    m = re.fullmatch(r"(\d+)[.,](\d+)", tok)
    if m:
        return angka_id(int(m.group(1))) + " koma " + " ".join(SATUAN[int(d)] for d in m.group(2))
    return angka_id(int(tok))


def norm_words(text):
    t = text.lower()
    t = re.sub(r"rp\.?\s*([0-9][0-9.,]*)", r"\1 rupiah", t)
    t = re.sub(r"([0-9])\s*%", r"\1 persen", t)
    t = re.sub(r"([0-9])\s*cm\b", r"\1 senti", t)
    t = re.sub(r"\bsentimeter\b", "senti", t)
    t = re.sub(r"([0-9][0-9.,]*)\s*[-\u2013]\s*([0-9])", r"\1 sampai \2", t)
    t = re.sub(r"([0-9])-(an|nya)\b", r"\1\2", t)
    out = []
    for w in re.findall(r"[0-9]+(?:[.,][0-9]+)*(?:an|nya)?|[a-zà-ÿ]+", t):
        if w[0].isdigit():
            akhiran = re.search(r"(an|nya)$", w)
            angka = w[: akhiran.start()] if akhiran else w
            kata = _angka(angka).split()
            if akhiran:
                kata[-1] += akhiran.group(1)
            out += kata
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
    """Kembalikan (teks, daftar kata dengan detik mulai)."""
    segs, _ = model().transcribe(load_audio(mp3), language="id", beam_size=5, vad_filter=False, word_timestamps=True)
    segs = list(segs)
    words = [{"kata": w.word.strip(), "mulai": round(w.start, 2), "selesai": round(w.end, 2)}
             for s in segs for w in (s.words or [])]
    return " ".join(s.text.strip() for s in segs), words


def _detik(problem, words):
    """Cari kapan kata yang terdengar lain itu muncul, supaya bisa didengar ulang."""
    target = (problem["terdengar"] or problem["naskah"]).split()
    if not target:
        return None
    for w in words:
        if norm_words(w["kata"])[:1] == target[:1]:
            return w["mulai"]
    return None


KATA_ANGKA = set(SATUAN) | {"belas", "puluh", "ratus", "ribu", "juta", "miliar", "triliun", "koma", "setengah",
                             "sepuluh", "sebelas", "seratus", "seribu", "sejuta", "puluhan", "ratusan", "ribuan", "nolnya"}


# Kata yang sudah didengar Raihan dan dinyatakan benar, walau Whisper menulisnya lain.
DIZINKAN = {("bokek", "bokeh"), ("sanering", "sunnering"), ("sachet", "saset"), ("nggak", "gak"), ("laundry", "londri")}


def _semua_angka(words):
    return all(w in KATA_ANGKA for w in words)


def compare(script_text, heard_text):
    a, b = norm_words(script_text), norm_words(heard_text)
    problems = []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if op == "equal":
            continue
        sw, hw = a[i1:i2], b[j1:j2]
        if op == "replace" and difflib.SequenceMatcher(None, "".join(sw), "".join(hw)).ratio() >= 0.85:
            continue  # beda ejaan kecil dari Whisper, bukan salah ucap
        if len(sw) == len(hw) and all((x, y) in DIZINKAN for x, y in zip(sw, hw)):
            continue  # sudah dicek telinga, benar
        if _semua_angka(sw) and _semua_angka(hw):
            continue  # beda cara baca angka (1965 = sembilan belas enam lima / seribu sembilan ratus ...), bukan salah kata
        if op == "insert":
            continue  # Whisper menambah kata, biasanya bukan masalah narasi
        problems.append({"naskah": " ".join(sw), "terdengar": " ".join(hw)})
    return problems


def check(mp3, naskah_path):
    heard, words = transcribe(mp3)
    problems = compare(pathlib.Path(naskah_path).read_text(encoding="utf-8"), heard)
    for pr in problems:
        pr["detik"] = _detik(pr, words)
    return {"audio": str(pathlib.Path(mp3).relative_to(ROOT)), "naskah": str(pathlib.Path(naskah_path).relative_to(ROOT)),
            "model": os.environ.get("WHISPER_MODEL", "medium"), "terdengar": heard, "masalah": problems,
            "lolos": not problems, "kata": words}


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
            print(f"   naskah: {p['naskah']!r}  terdengar: {p['terdengar']!r}  detik: {p.get('detik')}")
        summary.append(r)


if __name__ == "__main__":
    main(sys.argv[1:])
