"""Tes kloning suara gratis (VoxCPM2, Apache-2.0) dari contoh narasi re-v1. Tidak memakai ElevenLabs."""
import sys, time
import soundfile as sf
import torch
from voxcpm import VoxCPM

torch.set_num_threads(4)
naskah = sys.argv[1]
out = sys.argv[2]
text = " ".join(open(naskah, encoding="utf-8").read().split())
t = time.time()
model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
print(f"Model dimuat dalam {time.time()-t:.0f} detik")
t = time.time()
wav = model.generate(text=text, reference_wav_path="tes-suara/ref.wav")
sr = model.tts_model.sample_rate
sf.write(out, wav, sr)
print(f"Selesai dalam {time.time()-t:.0f} detik, panjang audio {len(wav)/sr:.1f} detik")
