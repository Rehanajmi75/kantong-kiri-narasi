# Simpan frame penuh 1080x1920 (PNG) untuk sampul/thumbnail. Pakai: python3 sampul25.py keluar.png DETIK [DETIK ...]
import sys,base64
from shot25 import page
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b,g=page(p)
    for i,t in enumerate(sys.argv[2:]):
        d=g.evaluate("t=>{frame(t);return document.getElementById('c').toDataURL('image/png')}",float(t))
        open(sys.argv[1].replace('.png',f'-{i}.png'),'wb').write(base64.b64decode(d.split(',')[1]))
    b.close()
