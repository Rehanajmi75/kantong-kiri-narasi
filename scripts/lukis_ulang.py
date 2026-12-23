"""Lukis ulang satu gambar acuan utuh dengan Animagine XL 4.0 (img2img di CPU). Komposisi mengikuti acuan.
Pakai: python scripts/lukis_ulang.py <acuan.png> <keluar.png> <kekuatan 0..1> <seed> "<isi adegan>"
"""
import json, pathlib, sys, time
import torch
from PIL import Image
from diffusers import StableDiffusionXLImg2ImgPipeline, EulerAncestralDiscreteScheduler
acuan, keluar, kuat, seed, isi = sys.argv[1], pathlib.Path(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
cfg = json.loads(pathlib.Path("gambar-prompt/pentol-lukis-master.json").read_text())
pipe = StableDiffusionXLImg2ImgPipeline.from_pretrained(cfg["model"], torch_dtype=torch.float32, use_safetensors=True)
pipe.scheduler = EulerAncestralDiscreteScheduler.from_config(pipe.scheduler.config)
pipe.enable_attention_slicing()
for f in ("enable_slicing", "enable_tiling"):
    if hasattr(pipe.vae, f): getattr(pipe.vae, f)()
t = time.time()
im = Image.open(acuan).convert("RGB")
hasil = pipe(prompt=cfg["gaya"].replace("{adegan}", isi), negative_prompt=cfg["negatif"] + ", outlines, lineart, flat color, vector", image=im,
             strength=kuat, num_inference_steps=28, guidance_scale=5.5, generator=torch.Generator().manual_seed(seed)).images[0]
keluar.parent.mkdir(parents=True, exist_ok=True); hasil.save(keluar)
print(f"{keluar} jadi dalam {time.time() - t:.0f} detik")
