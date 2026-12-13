"""Gambar gratis dengan Stable Diffusion XL base 1.0 (lisensi CreativeML Open RAIL++-M, boleh komersial) di CPU.
Opsional di JSON: "model" (mis. cagliostrolab/animagine-xl-4.0, lisensi sama CreativeML Open RAIL++-M) dan "sampler" ("euler_a" atau "dpm").
Pakai: python scripts/gambar_gratis.py gambar-prompt/<set>.json <nomor>
File JSON: {"gaya": "...", "negatif": "...", "lebar": 768, "tinggi": 1344, "langkah": 24, "adegan": [{"nama": "...", "prompt": "..."}]}
Hasil: gambar/<set>/<nama>.png
"""
import json, pathlib, sys, time
import torch
from diffusers import StableDiffusionXLPipeline, DPMSolverMultistepScheduler, EulerAncestralDiscreteScheduler

cfg_path, idx = pathlib.Path(sys.argv[1]), int(sys.argv[2])
cfg = json.loads(cfg_path.read_text())
scene = cfg["adegan"][idx]
out = pathlib.Path("gambar") / cfg_path.stem / f"{scene['nama']}.png"
out.parent.mkdir(parents=True, exist_ok=True)

torch.set_num_threads(max(1, torch.get_num_threads()))
pipe = StableDiffusionXLPipeline.from_pretrained(cfg.get("model", "stabilityai/stable-diffusion-xl-base-1.0"), torch_dtype=torch.float32,
                                                 use_safetensors=True)
if cfg.get("sampler") == "euler_a":
    pipe.scheduler = EulerAncestralDiscreteScheduler.from_config(pipe.scheduler.config)
else:
    pipe.scheduler = DPMSolverMultistepScheduler.from_config(pipe.scheduler.config, use_karras_sigmas=True)
pipe.enable_attention_slicing()
t = time.time()
img = pipe(prompt=f"{scene['prompt']}, {cfg['gaya']}", negative_prompt=cfg["negatif"],
           width=cfg.get("lebar", 768), height=cfg.get("tinggi", 1344), num_inference_steps=cfg.get("langkah", 24),
           guidance_scale=cfg.get("cfg", 6.5), generator=torch.Generator().manual_seed(cfg.get("seed", 7) + idx)).images[0]
img.save(out)
print(f"{out} jadi dalam {time.time() - t:.0f} detik")
