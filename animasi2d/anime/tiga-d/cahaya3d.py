"""Susunan cahaya. Tiap fungsi = satu baris di daftar.txt (3d cahaya). Kembali: keterangan untuk langit, kabut, dan warna tokoh 2D."""
from alat3d import *
def malam_kampung():
    """Bulan biru dari kiri depan, isian hangat lembut. Lampu gerobak, teras, dan jendela yang menyala memberi warna."""
    lampu('SUN',(0,0,50),2.3,'#a9bcff',.06,(.62,.62,-.95));lampu('AREA',(-9,-10,13),2600,'#ffcf9a',6,(.62,.75,-.62));latar_cahaya('#7d8ce0',.62)
    return dict(nama='malam',langit='malam',sekitar=(.56,.57,.78),kabut='#6f72c0',lantai_awan=(.05,.06,.12),dasar=(.035,.04,.09),daun=(.13,.17,.24),bayang=(.10,.08,.24),arah=(.55,.55))
def siang_kampung():
    """Matahari hangat dari kiri depan, langit biru. Jendela pakai nyala=2, lampu pakai nyl=0."""
    lampu('SUN',(0,0,50),4.6,'#fff0cf',.03,(.55,.62,-1.05));latar_cahaya('#a9d2f2',.95)
    return dict(nama='siang',langit='siang',sekitar=(.99,.97,.93),kabut='#c3dcea',lantai_awan=(.3,.33,.38),dasar=(.12,.13,.15),daun=(.22,.26,.2),bayang=(.20,.16,.20),arah=(.55,.6))
