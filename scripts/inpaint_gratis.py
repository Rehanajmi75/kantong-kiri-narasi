"""Hapus bagian gambar (inpaint) dengan SDXL base 1.0 di CPU (CreativeML Open RAIL++-M, boleh komersial).
JSON: {"gaya": "...", "negatif": "...", "langkah": 30, "adegan": [{"nama": "...", "gambar": "gambar-input/x.png",
       "mask": "gambar-input/m.png", "prompt": "...", "kekuatan": 0.99, "seed": 5}]}
Area putih di mask diganti. Hasil: gambar/<set>/<nama>.png (ukuran asli gambar).
Pakai: python scripts/inpaint_gratis.py gambar-prompt/<set>.json <nomor>
"""
import json, pathlib, sys, time
import torch
from PIL import Image
from diffusers import StableDiffusionXLInpaintPipeline, DPMSolverMultistepScheduler

cfg_path, idx = pathlib.Path(sys.argv[1]), int(sys.argv[2])
cfg = json.loads(cfg_path.read_text())
sc = cfg["adegan"][idx]
out = pathlib.Path("gambar") / cfg_path.stem / f"{sc['nama']}.png"
out.parent.mkdir(parents=True, exist_ok=True)
img = Image.open(sc["gambar"]).convert("RGB")
mask = Image.open(sc["mask"]).convert("L")
W0, H0 = img.size
# kerja di ukuran kelipatan 8, sisi panjang ~1344
s = 1344 / max(W0, H0)
W, H = int(W0 * s) // 8 * 8, int(H0 * s) // 8 * 8
pipe = StableDiffusionXLInpaintPipeline.from_pretrained("stabilityai/stable-diffusion-xl-base-1.0",
                                                        torch_dtype=torch.float32, use_safetensors=True)
pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config, use_karras_sigmas=True)
pipe.enable_attention_slicing()
for nama in ("enable_slicing", "enable_tiling"):
    f = getattr(pipe.vae, nama, None) or getattr(pipe, nama.replace("enable_", "enable_vae_"), None)
    if f: f()
t = time.time()
teks = f"{sc['prompt']}, {cfg['gaya']}"
hasil = pipe(prompt=teks, negative_prompt=cfg["negatif"], image=img.resize((W, H), Image.LANCZOS),
             mask_image=mask.resize((W, H), Image.LANCZOS), width=W, height=H,
             strength=sc.get("kekuatan", 0.99), num_inference_steps=cfg.get("langkah", 30),
             guidance_scale=cfg.get("cfg", 7.0), generator=torch.Generator().manual_seed(sc.get("seed", 5))).images[0]
hasil = hasil.resize((W0, H0), Image.LANCZOS)
# tempel kembali bagian asli di luar mask supaya tetap tajam
hasil = Image.composite(hasil, img, mask)
hasil.save(out)
print(f"{out} jadi dalam {time.time() - t:.0f} detik")
