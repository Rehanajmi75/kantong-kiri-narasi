# Wan 2.2 TI2V-5B: render 12 klip Short "Bersihin Kipas Angin" di Desktop-Raihan

Cabang sementara. Tidak ada audio atau video di sini. Hapus cabang ini setelah render selesai.

## Isi
- gambar-awal/C01.png sampai C12.png: gambar awal 704x1280 (Pak Kantong v3 + kipas 3D di atas latar).
- prompt-wan.json: prompt positif per klip, negatif, dan bagian narasi yang dipakai tiap klip.
- wan22-ti2v-5b-i2v-api.json: workflow ComfyUI format API (node bawaan ComfyUI).
- jalankan_wan.py: menyalin gambar ke folder input ComfyUI dan mengantrekan klip lewat API lokal.

## Setelan
| Setelan | Nilai | Catatan |
| --- | --- | --- |
| Model | wan2.2_ti2v_5B_fp16.safetensors (models/diffusion_models) | |
| Text encoder | umt5_xxl_fp8_e4m3fn_scaled.safetensors (models/text_encoders), CLIPLoader type wan | |
| VAE | wan2.2_vae.safetensors (models/vae) | |
| Ukuran | 704 x 1280 (potret) | template resmi 1280 x 704 (lanskap), dibalik |
| Frame | 121 (5 detik) | harus 4n+1; tes pertama 49 |
| FPS | 24 | CreateVideo |
| Sampler | KSampler: steps 20, cfg 5, uni_pc, simple, denoise 1 | sama dengan template resmi |
| ModelSamplingSD3 shift | 8 | BELUM dicek ke template di PC; samakan dengan template "Wan 2.2 5B" bawaan ComfyUI |
| Seed | 2501 + urutan klip | simpan seed klip yang bagus |
| Decode | VAEDecodeTiled: tile 512, overlap 64, temporal 64, temporal overlap 8 | hemat VRAM |
| Output | ComfyUI/output/kipas/<klip>_*.mp4 | SaveVideo auto/auto |

Belum pernah dites di RTX 4060 8 GB. Panduan ComfyUI bilang model 5B muat di 8 GB dengan offloading bawaan ComfyUI.

## Urutan tes
1. Jalankan ComfyUI dengan run_nvidia_gpu.bat. Kalau nanti kehabisan memori, tambah `--lowvram` di baris perintah file .bat itu.
2. Bandingkan node di wan22-ti2v-5b-i2v-api.json dengan template "Wan 2.2 5B" di ComfyUI (terutama shift dan nama node CreateVideo/SaveVideo). Kalau beda, ikuti template.
3. Tes: `python jalankan_wan.py --input-dir <ComfyUI>\ComfyUI\input --tes` (C01, 49 frame). Catat waktu dan VRAM.
4. Kalau lancar: `--klip C01` (121 frame), lihat hasilnya, lalu `--semua`.
5. Kalau kehabisan memori, berurutan: `--lowvram`; tutup aplikasi lain; GGUF QuantStack Q5_K_M di models/unet + custom node ComfyUI-GGUF lalu `--gguf Wan2.2-TI2V-5B-Q5_K_M.gguf`; terakhir `--lebar 480 --tinggi 864`.
6. Hasil yang aneh (tangan berubah bentuk, jeruji kipas bergetar): ulang klip itu dengan `--seed` lain.

## Setelah render
Kirim 12 MP4 untuk dirakit di Remotion (caption, panah, label) dengan narasi. Narasi final ganti ElevenLabs setelah Raihan bilang oke.
