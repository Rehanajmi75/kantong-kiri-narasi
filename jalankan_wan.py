"""Antrekan klip Wan 2.2 TI2V-5B ke ComfyUI lokal lewat API (http://127.0.0.1:8188).
Pakai (dari folder ini, ComfyUI sudah jalan):
  python jalankan_wan.py --input-dir D:\\Raihan\\AI\\comfyui\\ComfyUI_windows_portable\\ComfyUI\\input --tes
      -> hanya C01, 49 frame (2 detik), untuk cek VRAM dan waktu
  python jalankan_wan.py --input-dir ... --klip C01,C02      -> klip tertentu, 121 frame
  python jalankan_wan.py --input-dir ... --semua             -> C01 sampai C12, 121 frame
Opsi: --frame N (4n+1), --steps N, --seed N, --lebar 704 --tinggi 1280, --gguf NAMA_FILE (pakai UnetLoaderGGUF dari ComfyUI-GGUF).
Hasil: ComfyUI/output/kipas/<klip>_*.mp4"""
import argparse, copy, json, os, shutil, sys, time, urllib.request
HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--input-dir', required=True)
ap.add_argument('--server', default='http://127.0.0.1:8188')
ap.add_argument('--klip', default='')
ap.add_argument('--semua', action='store_true')
ap.add_argument('--tes', action='store_true')
ap.add_argument('--frame', type=int, default=121)
ap.add_argument('--steps', type=int, default=20)
ap.add_argument('--seed', type=int, default=2501)
ap.add_argument('--lebar', type=int, default=704)
ap.add_argument('--tinggi', type=int, default=1280)
ap.add_argument('--gguf', default='')
a = ap.parse_args()
P = json.load(open(os.path.join(HERE, 'prompt-wan.json'), encoding='utf-8'))
WF = json.load(open(os.path.join(HERE, 'wan22-ti2v-5b-i2v-api.json'), encoding='utf-8'))
klip = {k['id']: k for k in P['klip']}
if a.tes:
    pilih, a.frame = ['C01'], 49
elif a.semua:
    pilih = list(klip)
else:
    pilih = [x.strip() for x in a.klip.split(',') if x.strip()]
if not pilih:
    sys.exit('Pilih --tes, --semua atau --klip')
if (a.frame - 1) % 4:
    sys.exit('--frame harus 4n+1, misalnya 49, 81, 121')
for i, k in enumerate(pilih):
    src = os.path.join(HERE, 'gambar-awal', f'{k}.png')
    shutil.copy(src, os.path.join(a.input_dir, f'kipas-{k}.png'))
    wf = copy.deepcopy(WF)
    if a.gguf:
        wf['1'] = {'class_type': 'UnetLoaderGGUF', 'inputs': {'unet_name': a.gguf}}
    wf['5']['inputs']['text'] = klip[k]['prompt']
    wf['6']['inputs']['text'] = P['negatif']
    wf['7']['inputs']['image'] = f'kipas-{k}.png'
    wf['8']['inputs'].update(width=a.lebar, height=a.tinggi, length=a.frame)
    wf['9']['inputs'].update(seed=a.seed + i, steps=a.steps)
    wf['12']['inputs']['filename_prefix'] = f'kipas/{k}' + ('-tes' if a.tes else '')
    req = urllib.request.Request(a.server + '/prompt', data=json.dumps({'prompt': wf}).encode(),
                                 headers={'Content-Type': 'application/json'})
    r = json.load(urllib.request.urlopen(req))
    print(k, 'masuk antrean', r.get('prompt_id'), 'seed', a.seed + i, 'frame', a.frame, flush=True)
    time.sleep(0.5)
