"""Klip gerak pendek gratis: AnimateDiff (motion adapter v1.5-2, Apache-2.0) + Stable Diffusion 1.5 di CPU.
Pakai: python scripts/gerak_gratis.py gambar-prompt/<set>.json <nomor>
Hasil: gambar/<set>/<nama>/frame-XX.png (16 frame, 8 fps = 2 detik)
"""
import json, pathlib, sys, time
import torch
from diffusers import AnimateDiffPipeline, DDIMScheduler, MotionAdapter

cfg_path, idx = pathlib.Path(sys.argv[1]), int(sys.argv[2])
cfg = json.loads(cfg_path.read_text())
scene = cfg["adegan"][idx]
out = pathlib.Path("gambar") / cfg_path.stem / scene["nama"]
out.mkdir(parents=True, exist_ok=True)

adapter = MotionAdapter.from_pretrained("guoyww/animatediff-motion-adapter-v1-5-2", torch_dtype=torch.float32)
pipe = AnimateDiffPipeline.from_pretrained("stable-diffusion-v1-5/stable-diffusion-v1-5", motion_adapter=adapter,
                                           torch_dtype=torch.float32)
pipe.scheduler = DDIMScheduler.from_pretrained("stable-diffusion-v1-5/stable-diffusion-v1-5", subfolder="scheduler",
                                               clip_sample=False, timestep_spacing="linspace", beta_schedule="linear",
                                               steps_offset=1)
pipe.vae.enable_slicing() if hasattr(pipe.vae, "enable_slicing") else None
t = time.time()
frames = pipe(prompt=f"{scene['prompt']}, {cfg['gaya']}", negative_prompt=cfg["negatif"], num_frames=16,
              width=cfg.get("lebar", 512), height=cfg.get("tinggi", 768), num_inference_steps=cfg.get("langkah", 20),
              guidance_scale=cfg.get("cfg", 7.5), generator=torch.Generator().manual_seed(cfg.get("seed", 5) + idx)).frames[0]
for i, f in enumerate(frames):
    f.save(out / f"frame-{i:02d}.png")
print(f"{out} jadi dalam {time.time() - t:.0f} detik")
