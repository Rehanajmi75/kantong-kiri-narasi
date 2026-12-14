"""Narasi gratis: ubah setiap naskah/*.txt yang belum punya audio/*.mp3 menjadi MP3 dengan VoxCPM2
(openbmb, Apache-2.0), meniru suara re-v1 dari voice/ref-re-v1.wav. Tidak memakai ElevenLabs.
Tempo diperlambat (TEMPO, default 0.87) tanpa mengubah nada, supaya setara narasi ElevenLabs speed 1.2.
Setiap hasil ditranskrip (scripts/cek_narasi.py) dan dibuat ulang sampai 3 kali kalau ada kata yang hilang atau salah.
Untuk membuat ulang satu narasi, hapus file MP3-nya lalu push.
"""
import json, os, pathlib, subprocess, sys, time
import soundfile as sf
import torch

ROOT = pathlib.Path(__file__).resolve().parent.parent
REF = ROOT / "voice" / "ref-re-v1.wav"
TEMPO = float(os.environ.get("TEMPO", "0.87"))
MAX_TRIES = int(os.environ.get("MAX_TRIES", "3"))  # buat ulang kalau transkrip tidak cocok dengan naskah


def main():
    todo = []
    for txt in sorted((ROOT / "naskah").glob("*.txt")):
        mp3 = ROOT / "audio" / (txt.stem + ".mp3")
        text = " ".join(txt.read_text(encoding="utf-8").split())
        hanya = os.environ.get("NASKAH")  # opsional: satu naskah saja (dipakai matrix di workflow)
        if hanya and txt.stem != hanya:
            continue
        if text and not mp3.exists():
            todo.append((txt, mp3, text))
    if not todo:
        print("Tidak ada naskah baru.")
        return
    from voxcpm import VoxCPM
    torch.set_num_threads(os.cpu_count() or 4)
    t = time.time()
    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
    sr = model.tts_model.sample_rate
    print(f"Model dimuat dalam {time.time()-t:.0f} detik")
    sys.path.insert(0, str(ROOT / "scripts"))
    import cek_narasi
    for txt, mp3, text in todo:
        mp3.parent.mkdir(exist_ok=True)
        best = None
        for attempt in range(1, MAX_TRIES + 1):
            t = time.time()
            wav = model.generate(text=text, reference_wav_path=str(REF))
            tmp = mp3.with_suffix(".wav")
            sf.write(tmp, wav, sr)
            cand = mp3.with_name(f"{mp3.stem}.try{attempt}.mp3")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(tmp), "-af", f"atempo={TEMPO}",
                            "-ar", "44100", "-b:a", "160k", str(cand)], check=True)
            tmp.unlink()
            res = cek_narasi.check(cand, txt)
            n = len(res["masalah"])
            print(f"{txt.name} percobaan {attempt}: {n} masalah, {time.time()-t:.0f} detik proses")
            for pr in res["masalah"]:
                print(f"   naskah: {pr['naskah']!r}  terdengar: {pr['terdengar']!r}")
            if best is None or n < best[0]:
                if best:
                    best[1].unlink()
                best = (n, cand, res, attempt)
            else:
                cand.unlink()
            if n == 0:
                break
        n, cand, res, attempt = best
        cand.rename(mp3)
        res["audio"] = str(mp3.relative_to(ROOT))
        res["percobaan"] = attempt
        mp3.with_suffix(".cek.json").write_text(json.dumps(res, indent=1, ensure_ascii=False))
        meta = {"engine": "voxcpm2", "reference": "voice/ref-re-v1.wav", "tempo": TEMPO, "chars": len(text),
                "percobaan": attempt, "masalah": n}
        mp3.with_suffix(".json").write_text(json.dumps(meta, indent=1))
        print(f"{txt.name} -> {mp3.name}: dipakai percobaan {attempt} dengan {n} masalah")

if __name__ == "__main__":
    main()
