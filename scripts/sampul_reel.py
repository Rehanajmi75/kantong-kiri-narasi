#!/usr/bin/env python3
"""Buat sampul (cover) Reel IG dan tempel di frame pertama video.

IG memakai frame pertama video sebagai sampul bila tidak diatur manual,
dan alat unggah kita tidak punya kolom sampul. Jadi frame 0 diganti
dengan gambar sampul (judul besar maks 3 kata) tanpa menggeser audio.

Pakai:
  python3 scripts/sampul_reel.py VIDEO_MASUK VIDEO_KELUAR "JUDUL SAMPUL" [--detik 3] [--sub "teks kecil"]
  python3 scripts/sampul_reel.py VIDEO_MASUK VIDEO_KELUAR --gambar thumbnail-youtube.jpg
Standar (arahan Raihan 15 Des): sampul Reel = thumbnail Short YouTube-nya (--gambar).
Sejak 22 Des: gambar penuh tanpa pita biru, judul maks 3 kata bergaris tepi tebal di atas gambar.
--latar frame.png memakai frame bersih (tanpa label/subtitle) sebagai latar.
Hasil tambahan: VIDEO_KELUAR dengan akhiran -sampul.png (gambar sampulnya).
"""
import argparse
import os
import subprocess
import tempfile

from PIL import Image, ImageDraw, ImageFilter, ImageFont

FONT = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
FONT_KECIL = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
KUNING = (255, 214, 64)
MERAH = (226, 54, 54)
GELAP = (12, 18, 48)


def ambil_frame(video, detik, keluar):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(detik), "-i", video,
                    "-frames:v", "1", keluar], check=True)


def bungkus(teks, font, lebar_maks, draw):
    kata, baris, sekarang = teks.split(), [], ""
    for k in kata:
        coba = (sekarang + " " + k).strip()
        if draw.textlength(coba, font=font) <= lebar_maks or not sekarang:
            sekarang = coba
        else:
            baris.append(sekarang)
            sekarang = k
    if sekarang:
        baris.append(sekarang)
    return baris


def buat_sampul(bg_path, judul, sub, keluar, posisi="atas"):
    """Gaya sampul sejak 22 Des (arahan Raihan): gambar penuh tanpa pita gelap, judul maks 3 kata
    langsung di atas gambar dengan garis tepi tebal dan bayangan. sub diabaikan (tetap maks 3 kata)."""
    img = Image.open(bg_path).convert("RGB")
    W, H = img.size
    img = img.convert("RGBA")
    judul = judul.upper()
    if len(judul.split()) > 3:
        print("PERINGATAN: judul sampul lebih dari 3 kata:", judul)
    d0 = ImageDraw.Draw(img)
    ukuran = 230
    while True:
        f = ImageFont.truetype(FONT, ukuran)
        baris = bungkus(judul, f, W - 110, d0)
        if (len(baris) <= 2 and all(d0.textlength(b, font=f) <= W - 110 for b in baris)) or ukuran <= 110:
            break
        ukuran -= 6
    langkah = int(ukuran * 1.02)
    tinggi = len(baris) * langkah
    y0 = int(H * 0.115) if posisi == "atas" else int(H * 0.62)
    # bayangan lembut di belakang teks (bukan pita)
    bay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); db = ImageDraw.Draw(bay)
    y = y0
    for b in baris:
        w = db.textlength(b, font=f)
        db.text(((W - w) / 2 + 10, y + 14), b, font=f, fill=(0, 0, 0, 170), stroke_width=22, stroke_fill=(0, 0, 0, 170))
        y += langkah
    bay = bay.filter(ImageFilter.GaussianBlur(14))
    img = Image.alpha_composite(img, bay)
    d = ImageDraw.Draw(img)
    y = y0
    for k, b in enumerate(baris):
        w = d.textlength(b, font=f)
        warna = KUNING if k == len(baris) - 1 or len(baris) == 1 else (255, 255, 255)
        d.text(((W - w) / 2, y), b, font=f, fill=warna, stroke_width=16, stroke_fill=(28, 18, 12))
        y += langkah
    img.convert("RGB").save(keluar)


def _lengkung(lapis, tinggi_lengkung):
    """Lengkungkan lapisan teks ke atas (tengah naik), seperti judul sampul Pak Kantong."""
    import numpy as np
    a = np.array(lapis); h, w = a.shape[:2]
    out = np.zeros((h + abs(tinggi_lengkung) + 4, w, 4), dtype=a.dtype)
    xs = np.arange(w); u = (xs - w / 2) / (w / 2)
    geser = (tinggi_lengkung * (u ** 2)).astype(int)
    for x in range(w):
        out[geser[x]:geser[x] + h, x] = a[:, x]
    return Image.fromarray(out)


def buat_sampul_pk(bg_path, judul, keluar):
    """Gaya sampul Short Pak Kantong (arahan Raihan 22 Des, contoh KOMPOS KERANJANG): Pak Kantong besar di depan,
    adegan penuh di belakang, judul kuning bergaris gelap tebal melengkung di atas, tanpa pita."""
    img = Image.open(bg_path).convert("RGBA")
    W, H = img.size
    kata = judul.upper().split()
    if len(kata) > 3:
        print("PERINGATAN: judul sampul lebih dari 3 kata:", judul)
    # baris 1 kata-kata awal (putih), baris 2 kata terakhir (kuning, terbesar)
    baris = [" ".join(kata[:-1]), kata[-1]] if len(kata) > 1 else [kata[0]]
    warna = [(255, 255, 255), KUNING] if len(baris) == 2 else [KUNING]
    y = int(H * 0.075)
    for k, (b, wr) in enumerate(zip(baris, warna)):
        uk = 250 if k == len(baris) - 1 else 190
        while True:
            f = ImageFont.truetype(FONT, uk)
            l, t, r, bt = f.getbbox(b, stroke_width=18)
            if r - l <= W - 70 or uk <= 100:
                break
            uk -= 6
        lap = Image.new("RGBA", (r - l + 60, bt - t + 60), (0, 0, 0, 0)); d = ImageDraw.Draw(lap)
        d.text((30 - l, 30 - t), b, font=f, fill=wr + (255,), stroke_width=18, stroke_fill=(30, 20, 14, 255))
        lap = _lengkung(lap, 46 if k == len(baris) - 1 else 30)
        lap = lap.rotate(-3 if k == 0 else 2, resample=Image.BICUBIC, expand=True)
        bay = Image.new("RGBA", lap.size, (0, 0, 0, 0)); bay.putalpha(lap.getchannel("A").point(lambda v: int(v * 0.6)))
        bay = bay.filter(ImageFilter.GaussianBlur(10))
        x = (W - lap.width) // 2
        img.alpha_composite(bay, (x + 10, y + 14)); img.alpha_composite(lap, (x, y))
        y += lap.height - 70
    # kilau kecil di kiri-kanan judul
    d = ImageDraw.Draw(img)
    for (cx, cy, rr) in ((70, int(H * 0.11), 34), (W - 70, int(H * 0.2), 30)):
        for ang in (0, 1):
            dx, dy = (rr, 0) if ang == 0 else (0, rr)
            d.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], fill=(30, 20, 14), width=16)
            d.line([(cx - dx, cy - dy), (cx + dx, cy + dy)], fill=KUNING, width=8)
    img.convert("RGB").save(keluar)


def tempel(video, sampul, keluar):
    # Ganti frame pertama saja; audio disalin apa adanya.
    subprocess.run([
        "ffmpeg", "-v", "error", "-y", "-i", video, "-i", sampul,
        "-filter_complex", "[1:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1[s];[0:v][s]overlay=0:0:enable='eq(n,0)'[v]",
        "-map", "[v]", "-map", "0:a?", "-c:v", "libx264", "-preset", "medium", "-crf", "18",
        "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", keluar], check=True)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("masuk")
    p.add_argument("keluar")
    p.add_argument("judul", nargs="?", default="")
    p.add_argument("--gambar", help="pakai gambar ini (mis. thumbnail YouTube) sebagai sampul")
    p.add_argument("--detik", type=float, default=3.0, help="frame latar sampul")
    p.add_argument("--sub", default="", help="(diabaikan sejak 22 Des, sampul maks 3 kata)")
    p.add_argument("--posisi", default="atas", choices=["atas", "bawah"])
    p.add_argument("--pk", action="store_true", help="gaya sampul Pak Kantong (judul melengkung, contoh kompos keranjang)")
    p.add_argument("--latar", help="pakai gambar ini sebagai latar sampul (frame bersih tanpa teks)")
    a = p.parse_args()
    if a.gambar:
        tempel(a.masuk, a.gambar, a.keluar)
        print(a.keluar)
        return
    with tempfile.TemporaryDirectory() as t:
        bg = os.path.join(t, "bg.png")
        if a.latar:
            Image.open(a.latar).convert("RGB").resize((1080, 1920)).save(bg)
        else:
            ambil_frame(a.masuk, a.detik, bg)
        sampul = os.path.splitext(a.keluar)[0] + "-sampul.png"
        (buat_sampul_pk(bg, a.judul, sampul) if a.pk else buat_sampul(bg, a.judul, a.sub, sampul, a.posisi))
        tempel(a.masuk, sampul, a.keluar)
    print(a.keluar)


if __name__ == "__main__":
    main()
