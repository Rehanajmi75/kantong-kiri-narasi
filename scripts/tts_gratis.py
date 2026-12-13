"""Narasi gratis: ubah setiap naskah/*.txt yang belum punya audio/*.mp3 menjadi MP3 dengan VoxCPM2
(openbmb, Apache-2.0), meniru suara re-v1 dari voice/ref-re-v1.wav. Tidak memakai ElevenLabs.
Tempo diperlambat (TEMPO, default 0.87) tanpa mengubah nada, supaya setara narasi ElevenLabs speed 1.2.
Untuk membuat ulang satu narasi, hapus file MP3-nya lalu push.
"""
import json, os, pathlib, subprocess, time
import soundfile as sf
import torch

ROOT = pathlib.Path(__file__).resolve().parent.parent
REF = ROOT / "voice" / "ref-re-v1.wav"
TEMPO = float(os.environ.get("TEMPO", "0.87"))


def main():
    todo = []
    for txt in sorted((ROOT / "naskah").glob("*.txt")):
        mp3 = ROOT / "audio" / (txt.stem + ".mp3")
        text = " ".join(txt.read_text(encoding="utf-8").split())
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
    for txt, mp3, text in todo:
        t = time.time()
        wav = model.generate(text=text, reference_wav_path=str(REF))
        tmp = mp3.with_suffix(".wav")
        mp3.parent.mkdir(exist_ok=True)
        sf.write(tmp, wav, sr)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", str(tmp), "-af", f"atempo={TEMPO}",
                        "-ar", "44100", "-b:a", "160k", str(mp3)], check=True)
        tmp.unlink()
        meta = {"engine": "voxcpm2", "reference": "voice/ref-re-v1.wav", "tempo": TEMPO, "chars": len(text)}
        mp3.with_suffix(".json").write_text(json.dumps(meta, indent=1))
        print(f"{txt.name} -> {mp3.name} ({len(text)} karakter, {len(wav)/sr/TEMPO:.1f} detik, {time.time()-t:.0f} detik proses)")


if __name__ == "__main__":
    main()
