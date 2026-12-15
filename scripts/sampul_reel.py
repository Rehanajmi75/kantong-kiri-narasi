#!/usr/bin/env python3
"""Buat sampul (cover) Reel IG dan tempel di frame pertama video.

IG memakai frame pertama video sebagai sampul bila tidak diatur manual,
dan alat unggah kita tidak punya kolom sampul. Jadi frame 0 diganti
dengan gambar sampul (judul besar maks 3 kata) tanpa menggeser audio.

Pakai:
  python3 scripts/sampul_reel.py VIDEO_MASUK VIDEO_KELUAR "JUDUL SAMPUL" [--detik 3] [--sub "teks kecil"]
  python3 scripts/sampul_reel.py VIDEO_MASUK VIDEO_KELUAR --gambar thumbnail-youtube.jpg
Standar (arahan Raihan 15 Des): sampul Reel = thumbnail Short YouTube-nya (--gambar).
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


def buat_sampul(bg_path, judul, sub, keluar):
    img = Image.open(bg_path).convert("RGB")
    W, H = img.size
    # Pita gelap di bawah visual, menutup subtitle, tetap di area potong grid 3:4.
    lapis = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(lapis)
    atas, bawah = int(H * 0.60), int(H * 0.86)
    for y in range(atas - 120, bawah + 60):
        if y < atas:
            a = int(225 * (y - (atas - 120)) / 120)
        elif y > bawah:
            a = int(225 * (1 - (y - bawah) / 60))
        else:
            a = 225
        d.line([(0, y), (W, y)], fill=GELAP + (max(0, min(255, a)),))
    img = Image.alpha_composite(img.convert("RGBA"), lapis)
    d = ImageDraw.Draw(img)

    judul = judul.upper()
    ukuran = 190
    while True:
        f = ImageFont.truetype(FONT, ukuran)
        baris = bungkus(judul, f, W - 120, d)
        tinggi = len(baris) * int(ukuran * 1.05)
        if (len(baris) <= 3 and tinggi <= (bawah - atas) - (80 if sub else 0)) or ukuran <= 90:
            break
        ukuran -= 6
    y = atas + ((bawah - atas) - tinggi - (90 if sub else 0)) // 2
    for b in baris:
        w = d.textlength(b, font=f)
        x = (W - w) / 2
        d.text((x, y), b, font=f, fill=KUNING, stroke_width=10, stroke_fill=GELAP)
        y += int(ukuran * 1.05)
    if sub:
        fk = ImageFont.truetype(FONT_KECIL, 58)
        w = d.textlength(sub, font=fk)
        px, py = 34, 16
        x0 = (W - w) / 2 - px
        y0 = y + 18
        d.rounded_rectangle([x0, y0, x0 + w + 2 * px, y0 + 58 + 2 * py + 10], radius=26, fill=MERAH)
        d.text((x0 + px, y0 + py), sub, font=fk, fill=(255, 255, 255))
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
    p.add_argument("--sub", default="")
    a = p.parse_args()
    if a.gambar:
        tempel(a.masuk, a.gambar, a.keluar)
        print(a.keluar)
        return
    with tempfile.TemporaryDirectory() as t:
        bg = os.path.join(t, "bg.png")
        ambil_frame(a.masuk, a.detik, bg)
        sampul = os.path.splitext(a.keluar)[0] + "-sampul.png"
        buat_sampul(bg, a.judul, a.sub, sampul)
        tempel(a.masuk, sampul, a.keluar)
    print(a.keluar)


if __name__ == "__main__":
    main()
