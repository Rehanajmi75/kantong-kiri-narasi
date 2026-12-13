"""Suara gratis Teman Dino versi 2: mencari suara yang jernih (tidak serak) dengan VoxCPM2.

Percobaan 1 (suara_gratis.py) terdengar serak: klon dari potongan Ep01 terlalu pendek dan berdesah,
suara rancangan terdengar teredam. Di sini, per deskripsi:
1. Buat beberapa calon suara contoh (seed berbeda, langkah difusi lebih banyak).
2. Nilai tiap calon: Whisper harus benar, lalu skor jernih (periodisitas tinggi, desah/hiss rendah,
   tapi tidak teredam) dan pilih yang terbaik.
3. Semua baris episode meniru calon terbaik (prompt + teks contohnya, plus referensi), dicoba maks
   MAX_TRIES kali, dipilih yang benar menurut Whisper lalu yang paling jernih.
Keluaran: <out>/<varian>/... , <out>/<varian>/kandidat/*.mp3 + nilai.json, <out>/pratinjau-<varian>.mp3

Pakai: python suara_jernih.py naskah/ep08-v2.json --out audio/ep08-v2
"""
import argparse, json, math, os, pathlib, subprocess, sys, time
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from suara_gratis import Cek, baris_episode, ffmpeg  # noqa: E402

STEPS = int(os.environ.get("STEPS", "25"))
CALON = int(os.environ.get("CALON", "4"))
MAX_TRIES = int(os.environ.get("MAX_TRIES", "3"))
CONTOH = "Halo teman-teman! Aku senang sekali hari ini. Ayo kita belajar bareng, seru sekali!"
VARIAN = {
    "anak": "A cheerful young child, clear, bright and smooth voice, sweet tone, no hoarseness, speaking slowly and clearly",
    "pengisi": "A young woman voice actress doing a cute cartoon character, clear, bright and smooth voice, cheerful, no hoarseness, speaking slowly and clearly",
}


def pcm(path, sr):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path), "-f", "f32le", "-ac", "1", "-ar", str(sr), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32)


def nilai(path):
    """Skor jernih. Periodisitas (rendah = serak), rasio energi >4 kHz (terlalu tinggi = desah/hiss,
    terlalu rendah = teredam), kerataan spektrum (tinggi = bising)."""
    x = pcm(path, 16000)
    per = []
    for i in range(0, len(x) - 640, 160):
        s = x[i:i + 640]
        if np.sqrt((s ** 2).mean()) < 0.03:
            continue
        s = s - s.mean()
        ac = np.correlate(s, s, "full")[639:]
        k = 22 + int(np.argmax(ac[22:200]))
        if ac[k] / ac[0] > 0.3:
            per.append(ac[k] / ac[0])
    y = pcm(path, 44100)
    n, hf, flat = 2048, [], []
    f = np.fft.rfftfreq(n, 1 / 44100)
    band = (f > 300) & (f < 8000)
    for i in range(0, len(y) - n, 512):
        s = y[i:i + n]
        if np.sqrt((s ** 2).mean()) < 0.03:
            continue
        S = np.abs(np.fft.rfft(s * np.hanning(n))) ** 2 + 1e-12
        hf.append(S[f > 4000].sum() / S.sum())
        flat.append(np.exp(np.log(S[band]).mean()) / S[band].mean())
    p = float(np.median(per)) if per else 0.0
    h = float(np.mean(hf)) if hf else 0.0
    fl = float(np.mean(flat)) if flat else 1.0
    skor = p - 0.15 * abs(math.log10(max(h, 1e-4) / 0.06)) - 3 * fl
    return {"skor": round(skor, 3), "periodik": round(p, 3), "hf": round(h, 3), "rata": round(fl, 4)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec")
    ap.add_argument("--out", required=True)
    ap.add_argument("--varian", default=",".join(VARIAN))
    o = ap.parse_args()
    lines = baris_episode(json.load(open(o.spec, encoding="utf-8")))
    out = pathlib.Path(o.out)

    import soundfile as sf, torch
    from voxcpm import VoxCPM
    torch.set_num_threads(os.cpu_count() or 4)
    t = time.time()
    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
    sr = model.tts_model.sample_rate
    print(f"Model dimuat dalam {time.time()-t:.0f} detik", flush=True)
    cek = Cek()

    def buat(mp3, seed=0, **kw):
        torch.manual_seed(seed)
        np.random.seed(seed)
        wav = model.generate(cfg_value=2.0, inference_timesteps=STEPS, **kw)
        tmp = mp3.with_suffix(".tmp.wav")
        sf.write(tmp, wav, sr)
        ffmpeg("-i", str(tmp), "-af", "loudnorm=I=-16:TP=-1.5", "-ar", "44100", "-b:a", "160k", str(mp3))
        return tmp  # wav 48 kHz disimpan untuk dipakai sebagai contoh

    for v in [x.strip() for x in o.varian.split(",") if x.strip()]:
        vdir = out / v
        kdir = vdir / "kandidat"
        kdir.mkdir(parents=True, exist_ok=True)
        # 1-2. calon suara contoh
        calon = []
        for c in range(1, CALON + 1):
            mp3 = kdir / f"calon{c}.mp3"
            t = time.time()
            wav = buat(mp3, text=f"({VARIAN[v]}){CONTOH}", seed=1000 + c)
            dengar, masalah = cek(mp3, CONTOH)
            n = nilai(mp3)
            ok = len(masalah) <= 1
            calon.append({"file": mp3.name, "wav": str(wav), "benar": ok, "masalah": masalah, "terdengar": dengar, **n})
            print(f"[{v}] calon {c}: {n} benar={ok} {time.time()-t:.0f} dtk | {dengar}", flush=True)
        calon.sort(key=lambda x: (x["benar"], x["skor"]), reverse=True)
        best = calon[0]
        ref = vdir / "_contoh.wav"
        os.replace(best["wav"], ref)
        for c in calon[1:]:
            pathlib.Path(c["wav"]).unlink(missing_ok=True)
        for c in calon:
            c.pop("wav")
        (kdir / "nilai.json").write_text(json.dumps(calon, indent=1, ensure_ascii=False))
        print(f"[{v}] dipilih {best['file']} skor {best['skor']}", flush=True)
        # 3. baris episode
        hasil = []
        for l in lines:
            mp3 = vdir / f"{l['nama']}.mp3"
            coba = []
            for k in range(1, MAX_TRIES + 1):
                cand = vdir / f"{l['nama']}.coba{k}.mp3"
                t = time.time()
                buat(cand, text=l["teks"], prompt_wav_path=str(ref), prompt_text=CONTOH,
                     reference_wav_path=str(ref), seed=2000 + k).unlink()
                dengar, masalah = cek(cand, l["teks"])
                n = nilai(cand)
                coba.append((not masalah, n["skor"], cand, dengar, masalah, n, k))
                print(f"[{v}] {l['nama']} coba {k}: {len(masalah)} masalah {n} {time.time()-t:.0f} dtk | {dengar}", flush=True)
                if not masalah and n["skor"] >= best["skor"] - 0.05:
                    break
            coba.sort(key=lambda x: (x[0], x[1]), reverse=True)
            ok, _, cand, dengar, masalah, n, k = coba[0]
            for c in coba[1:]:
                c[2].unlink()
            cand.rename(mp3)
            hasil.append({**l, "file": mp3.name, "terdengar": dengar, "masalah": masalah, "percobaan": k, **n})
        (vdir / "cek.json").write_text(json.dumps(hasil, indent=1, ensure_ascii=False))
        ins, filt = [], []
        for k, h in enumerate(hasil):
            ins += ["-i", str(vdir / h["file"])]
            filt.append(f"[{k}:a]aresample=44100,aformat=channel_layouts=stereo,apad=pad_dur={h['jeda']}[a{k}]")
        filt.append("".join(f"[a{k}]" for k in range(len(hasil))) + f"concat=n={len(hasil)}:v=0:a=1[o]")
        ffmpeg(*ins, "-filter_complex", ";".join(filt), "-map", "[o]", "-b:a", "160k", str(out / f"pratinjau-{v}.mp3"))
        print(f"[{v}] selesai: {sum(1 for h in hasil if not h['masalah'])}/{len(hasil)} baris benar", flush=True)


if __name__ == "__main__":
    main()
