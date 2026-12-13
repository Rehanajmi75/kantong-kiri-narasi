"""Suara gratis Teman Dino dengan VoxCPM2 (openbmb, Apache-2.0), tanpa kredit ElevenLabs.

Membaca adegan.json satu episode dan membuat setiap baris ucapan dalam dua varian:
- klon   : meniru suara tokoh yang sudah dipakai di Ep01-Ep07 (contoh di ref/<dino>.wav,
           potongan suara ElevenLabs Voice Design milik proyek, bukan suara orang sungguhan).
- desain : suara tokoh baru dari deskripsi teks. Satu kalimat contoh dibuat dulu dari deskripsi,
           lalu semua baris meniru contoh itu supaya suaranya sama di setiap baris.
Setiap baris ditranskrip dengan Whisper dan dibuat ulang (maks MAX_TRIES) kalau ada kata yang meleset.
Keluaran: <out>/<varian>/<nama>.mp3, <out>/<varian>/cek.json, dan <out>/pratinjau-<varian>.mp3
(semua baris berurutan dengan jeda dari adegan.json).

Pakai: python suara_gratis.py naskah/ep08.json --ref-dir ref --out audio/ep08 [--varian klon,desain]
"""
import argparse, difflib, json, os, pathlib, re, subprocess, sys, time

TEMPO = float(os.environ.get("TEMPO", "1.0"))
MAX_TRIES = int(os.environ.get("MAX_TRIES", "3"))
DESKRIPSI = {
    # Tokoh fiksi kartun. Tidak meniru orang sungguhan.
    "pipo": "A cute cartoon mascot voice, high-pitched, bright, cheerful and playful, clear and slow",
    "dimo": "A cute cartoon mascot voice, warm, friendly and bouncy, clear and slow",
    "tito": "A cute cartoon mascot voice, energetic and confident, clear and slow",
    "bubu": "A cute cartoon mascot voice, soft, gentle and calm, clear and slow",
    "tesa": "A cute cartoon mascot voice, smart, sweet and lively, clear and slow",
}
CONTOH_DESAIN = "Halo teman-teman! Ayo kita belajar bareng hari ini, seru sekali!"


def baris_episode(spec):
    """Urutan ucapan + jeda setelah tiap adegan."""
    out = []
    for i, a in enumerate(spec["adegan"], 1):
        uc = a.get("ucapan", [])
        for j, b in enumerate(uc):
            nama = b.get("pustaka") or os.path.basename(b["file"])
            nama = pathlib.Path(nama).stem
            jeda = a.get("jeda", 0.5) if j == len(uc) - 1 else 0.3
            out.append({"dino": b["dino"], "teks": b["teks"], "nama": f"{i:02d}-{nama}", "jeda": jeda})
    return out


NAMA_HURUF = {"a": "a", "be": "b", "ce": "c", "de": "d", "e": "e", "ef": "f", "ge": "g", "ha": "h", "i": "i",
              "je": "j", "ka": "k", "el": "l", "em": "m", "en": "n", "o": "o", "pe": "p", "ki": "q", "er": "r",
              "es": "s", "te": "t", "u": "u", "ve": "v", "we": "w", "eks": "x", "ye": "y", "zet": "z"}


def kata(t, huruf=()):
    """Kata huruf kecil; nama huruf yang diajarkan episode ("pe") disamakan dengan hurufnya ("p")."""
    w = re.findall(r"[a-zà-ÿ]+", t.lower())
    return [NAMA_HURUF.get(x, x) if NAMA_HURUF.get(x) in huruf else x for x in w]


def ffmpeg(*args):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", *args], check=True)


class Cek:
    def __init__(self):
        from faster_whisper import WhisperModel
        self.m = WhisperModel(os.environ.get("WHISPER_MODEL", "medium"), device="cpu", compute_type="int8")

    def __call__(self, mp3, teks):
        import numpy as np
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(mp3), "-f", "s16le", "-ac", "1",
                              "-ar", "16000", "-"], capture_output=True, check=True).stdout
        audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0
        segs, _ = self.m.transcribe(audio, language="id", beam_size=5, initial_prompt=teks)
        dengar = " ".join(s.text.strip() for s in segs)
        huruf = {x for x in kata(teks) if len(x) == 1}
        a, b = kata(teks, huruf), kata(dengar, huruf)
        masalah = []
        for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b).get_opcodes():
            if op != "equal":
                masalah.append({"naskah": " ".join(a[i1:i2]), "terdengar": " ".join(b[j1:j2])})
        return dengar, masalah


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--ref-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--varian", default="klon,desain")
    o = ap.parse_args()
    spec = json.load(open(o.spec, encoding="utf-8"))
    lines = baris_episode(spec)
    ref_dir, out = pathlib.Path(o.ref_dir), pathlib.Path(o.out)
    varian = [v.strip() for v in o.varian.split(",") if v.strip()]

    import soundfile as sf, torch
    from voxcpm import VoxCPM
    torch.set_num_threads(os.cpu_count() or 4)
    t = time.time()
    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
    sr = model.tts_model.sample_rate
    print(f"Model dimuat dalam {time.time()-t:.0f} detik", flush=True)
    cek = Cek()

    def ke_mp3(wav, mp3):
        tmp = mp3.with_suffix(".wav")
        sf.write(tmp, wav, sr)
        af = f"atempo={TEMPO}," if TEMPO != 1.0 else ""
        ffmpeg("-i", str(tmp), "-af", af + "loudnorm=I=-16:TP=-1.5", "-ar", "44100", "-b:a", "160k", str(mp3))
        tmp.unlink()

    for v in varian:
        vdir = out / v
        vdir.mkdir(parents=True, exist_ok=True)
        refs = {}
        for d in sorted({l["dino"] for l in lines}):
            if v == "klon":
                refs[d] = ref_dir / f"{d}.wav"
            else:
                r = vdir / f"_contoh-{d}.wav"
                if not r.exists():
                    wav = model.generate(text=f"({DESKRIPSI[d]}){CONTOH_DESAIN}", cfg_value=2.0, inference_timesteps=10)
                    sf.write(r, wav, sr)
                    print(f"[{v}] contoh suara {d} dibuat", flush=True)
                refs[d] = r
        hasil = []
        for l in lines:
            mp3 = vdir / f"{l['nama']}.mp3"
            best = None
            for coba in range(1, MAX_TRIES + 1):
                t = time.time()
                wav = model.generate(text=l["teks"], reference_wav_path=str(refs[l["dino"]]))
                cand = vdir / f"{l['nama']}.coba{coba}.mp3"
                ke_mp3(wav, cand)
                dengar, masalah = cek(cand, l["teks"])
                print(f"[{v}] {l['nama']} coba {coba}: {len(masalah)} masalah, {time.time()-t:.0f} dtk | {dengar}", flush=True)
                if best is None or len(masalah) < len(best[1]):
                    if best:
                        best[0].unlink()
                    best = (cand, masalah, dengar, coba)
                else:
                    cand.unlink()
                if not masalah:
                    break
            best[0].rename(mp3)
            hasil.append({**l, "file": mp3.name, "terdengar": best[2], "masalah": best[1], "percobaan": best[3]})
        (vdir / "cek.json").write_text(json.dumps(hasil, indent=1, ensure_ascii=False))
        # pratinjau: semua baris berurutan dengan jeda adegan
        ins, filt = [], []
        for k, h in enumerate(hasil):
            ins += ["-i", str(vdir / h["file"])]
            filt.append(f"[{k}:a]aresample=44100,aformat=channel_layouts=stereo,apad=pad_dur={h['jeda']}[a{k}]")
        filt.append("".join(f"[a{k}]" for k in range(len(hasil))) + f"concat=n={len(hasil)}:v=0:a=1[o]")
        ffmpeg(*ins, "-filter_complex", ";".join(filt), "-map", "[o]", "-b:a", "160k", str(out / f"pratinjau-{v}.mp3"))
        print(f"[{v}] selesai: {sum(1 for h in hasil if not h['masalah'])}/{len(hasil)} baris tanpa masalah", flush=True)


if __name__ == "__main__":
    main()
