"""Aset 3D gaya mainan plastik: Pak Kantong, kipas berdiri, ruang tamu, teras. Semua dibuat dari kode (tanpa model unduhan)."""
import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import eng as E
from eng import T, S, RX, RY, RZ, M, Mesh, merge

import os as _os
FONTS = _os.environ.get("KK_FONTS", "/usr/share/fonts/opentype/inter/")


def font(n, s):
    return ImageFont.truetype(FONTS + n, s)


def hexc(h, a=1.0):
    h = h.lstrip("#"); return (int(h[0:2], 16) / 255, int(h[2:4], 16) / 255, int(h[4:6], 16) / 255, a)


# palette (sRGB)
YEL = hexc("f6d23c"); NAVY = hexc("27357a"); NAVY2 = hexc("1f2a63"); BROWN = hexc("6a3d22"); RED = hexc("e0483a")
PINK = hexc("f2a0a0"); ORANGE = hexc("eea64a"); WHITE = hexc("fbf7ef"); BLACK = hexc("1d1a22"); GOLD = hexc("f2b632")
FANW = hexc("f1efe8"); FANB = hexc("6fb3e6"); FANB2 = hexc("4f97d4")

# ------------------------------------------------------------------ textures
def tex_wood(w=1024, h=1024, seed=1):
    rnd = random.Random(seed)
    im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    ph = 128
    for j in range(h // ph):
        x = -rnd.randint(0, 400)
        while x < w:
            L = rnd.randint(380, 700)
            base = (176 + rnd.randint(-14, 10), 120 + rnd.randint(-12, 8), 74 + rnd.randint(-10, 8))
            d.rectangle([x, j * ph, x + L, j * ph + ph], fill=base)
            for k in range(14):
                yy = j * ph + rnd.randint(4, ph - 4)
                c = tuple(int(v * rnd.uniform(0.86, 1.04)) for v in base)
                d.line([(x, yy), (x + L, yy + rnd.randint(-3, 3))], fill=c, width=rnd.randint(1, 3))
            d.line([(x, j * ph), (x, j * ph + ph)], fill=(110, 70, 42), width=3)
            x += L
        d.line([(0, j * ph), (w, j * ph)], fill=(104, 66, 40), width=4)
    return im.filter(ImageFilter.GaussianBlur(0.7))


def tex_rug(w=512, h=512):
    im = Image.new("RGB", (w, h), (196, 88, 70)); d = ImageDraw.Draw(im)
    d.rectangle([24, 24, w - 24, h - 24], outline=(240, 214, 150), width=14)
    d.rectangle([60, 60, w - 60, h - 60], fill=(214, 116, 84), outline=(120, 50, 44), width=8)
    for i in range(5):
        cx, cy = w / 2, h / 2
        r = 40 + i * 34
        d.polygon([(cx, cy - r), (cx + r, cy), (cx, cy + r), (cx - r, cy)], outline=(244, 214, 150) if i % 2 == 0 else (120, 50, 44), width=8)
    for x in range(0, w, 16):
        d.line([(x, 0), (x, 12)], fill=(240, 220, 180), width=4); d.line([(x, h - 12), (x, h)], fill=(240, 220, 180), width=4)
    return im.filter(ImageFilter.GaussianBlur(1.0))


def tex_tiles(w=1024, h=1024):
    im = Image.new("RGB", (w, h), (220, 200, 170)); d = ImageDraw.Draw(im)
    rnd = random.Random(4); n = 8; s = w // n
    for i in range(n):
        for j in range(n):
            c = (196 + rnd.randint(-10, 10), 108 + rnd.randint(-8, 8), 74 + rnd.randint(-6, 6)) if (i + j) % 2 else (226 + rnd.randint(-6, 6), 196 + rnd.randint(-6, 6), 160 + rnd.randint(-6, 6))
            d.rectangle([i * s + 3, j * s + 3, i * s + s - 3, j * s + s - 3], fill=c)
    return im.filter(ImageFilter.GaussianBlur(0.8))


def tex_wall_tiles(w=512, h=512):
    im = Image.new("RGB", (w, h), (232, 236, 226)); d = ImageDraw.Draw(im)
    s = 64
    for i in range(w // s):
        for j in range(h // s):
            c = (110, 170, 160) if (i + j) % 2 else (236, 240, 230)
            d.rectangle([i * s + 2, j * s + 2, i * s + s - 2, j * s + s - 2], fill=c)
    return im.filter(ImageFilter.GaussianBlur(0.6))


def tex_sky(w=512, h=640):
    a = np.zeros((h, w, 3))
    y = np.linspace(0, 1, h)[:, None]
    a[:] = (np.array([150, 205, 245]) * (1 - y) + np.array([235, 245, 240]) * y)[:, None, :] if False else 0
    top = np.array([120, 190, 240.0]); bot = np.array([226, 240, 236.0])
    a = (top * (1 - y[..., None]) + bot * y[..., None]) * np.ones((h, w, 1))
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    rnd = random.Random(7)
    for _ in range(5):  # clouds
        cx, cy = rnd.randint(0, w), rnd.randint(40, 260)
        for k in range(6):
            r = rnd.randint(26, 52)
            d.ellipse([cx + k * 30 - r, cy - r * 0.6 + rnd.randint(-10, 10), cx + k * 30 + r, cy + r * 0.6], fill=(250, 252, 252))
    for k in range(40):  # tree canopy
        cx = rnd.randint(-40, w + 40); cy = rnd.randint(int(h * 0.62), int(h * 0.8)); r = rnd.randint(50, 110)
        g = rnd.randint(-20, 20)
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(84 + g, 150 + g, 86 + g))
    d.rectangle([0, int(h * 0.86), w, h], fill=(196, 170, 140))
    return im.filter(ImageFilter.GaussianBlur(2.0))


def tex_picture(w=512, h=384):
    im = Image.new("RGB", (w, h)); a = np.asarray(im).copy()
    y = np.linspace(0, 1, h)[:, None, None]
    a = ((1 - y) * np.array([250, 200, 140]) + y * np.array([250, 236, 200])) * np.ones((1, w, 1))
    im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im)
    d.ellipse([300, 70, 380, 150], fill=(250, 236, 170))
    d.polygon([(0, 230), (120, 120), (240, 220), (360, 140), (512, 240), (512, 384), (0, 384)], fill=(110, 150, 120))
    for i in range(9):
        yy = 260 + i * 14
        d.rectangle([0, yy, w, yy + 10], fill=(120 + i * 6, 180 + i * 3, 90))
    return im.filter(ImageFilter.GaussianBlur(1.2))


def tex_clock(s=256):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([4, 4, s - 4, s - 4], fill=(252, 248, 236, 255))
    f = font("Inter-Bold.otf", 30)
    for k in range(12):
        a = k / 12 * 2 * math.pi
        x, y = s / 2 + math.sin(a) * s * 0.36, s / 2 - math.cos(a) * s * 0.36
        if k % 3 == 0:
            d.text((x, y), str(12 if k == 0 else k), font=f, fill=(60, 40, 30, 255), anchor="mm")
        else:
            d.ellipse([x - 4, y - 4, x + 4, y + 4], fill=(60, 40, 30, 255))
    return im


def tex_cap_logo(s=256):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.text((s / 2, s / 2), "Rp", font=font("Inter-Black.otf", 150), fill=(246, 214, 90, 255), anchor="mm")
    return im


def tex_coin(s=128):
    im = Image.new("RGBA", (s, s), (242, 182, 50, 255)); d = ImageDraw.Draw(im)
    d.ellipse([10, 10, s - 10, s - 10], outline=(200, 130, 30, 255), width=6)
    d.text((s / 2, s / 2), "Rp", font=font("Inter-Black.otf", 52), fill=(196, 120, 24, 255), anchor="mm")
    return im


def tex_blob(s=256):
    y, x = np.mgrid[0:s, 0:s] / (s - 1) * 2 - 1
    r = np.sqrt(x * x + y * y)
    a = np.clip(1 - r, 0, 1) ** 1.6
    out = np.zeros((s, s, 4), np.uint8); out[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(out)


def tex_beam(w=64, h=256):
    y = np.linspace(0, 1, h)[:, None]; x = np.linspace(-1, 1, w)[None, :]
    a = (np.clip(1 - np.abs(x) ** 2, 0, 1) * (0.25 + 0.75 * (1 - y)) * np.clip(y * 6, 0, 1))
    out = np.zeros((h, w, 4), np.uint8); out[..., :3] = (255, 236, 190); out[..., 3] = (a * 255).astype(np.uint8)
    return Image.fromarray(out)


def tex_towel(w=256, h=256, col=(120, 180, 210)):
    im = Image.new("RGB", (w, h), (246, 242, 232)); d = ImageDraw.Draw(im)
    for x in range(0, w, 64):
        d.rectangle([x, 0, x + 22, h], fill=col)
    return im.filter(ImageFilter.GaussianBlur(1.2))


def tex_cloth(w=128, h=128):
    im = Image.new("RGB", (w, h), (236, 90, 80)); d = ImageDraw.Draw(im)
    for i in range(0, w, 16):
        d.line([(i, 0), (i, h)], fill=(250, 220, 200), width=3); d.line([(0, i), (w, i)], fill=(250, 220, 200), width=3)
    return im


def tex_poster(w=384, h=512):
    im = Image.new("RGB", (w, h), (250, 240, 214)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, w, 120], fill=(224, 72, 58))
    d.text((w / 2, 60), "KANTONG", font=font("Inter-Black.otf", 60), fill=(255, 255, 255), anchor="mm")
    d.text((w / 2, 180), "KIRI", font=font("Inter-Black.otf", 90), fill=(39, 53, 122), anchor="mm")
    d.ellipse([w / 2 - 90, 260, w / 2 + 90, 440], fill=(242, 182, 50), outline=(196, 120, 24), width=10)
    d.text((w / 2, 350), "Rp", font=font("Inter-Black.otf", 90), fill=(196, 120, 24), anchor="mm")
    return im


# ------------------------------------------------------------------ Pak Kantong
RX_, RY_, RZ_ = 0.40, 0.50, 0.37
HIP = 0.27
PKS = 0.86
BODY_C = HIP + RY_ * 0.96


def egg_surface(x, y, out=0.0):
    yn = y / RY_; s = 1 - 0.09 * yn
    v = 1 - (x / (RX_ * s)) ** 2 - yn ** 2
    return (RZ_ * s) * math.sqrt(max(v, 0.0)) + out


def _egg():
    g = E.sphere(72, 110)
    p = g.p.copy()
    s = 1 - 0.09 * p[:, 1]
    p[:, 0] *= RX_ * s; p[:, 2] *= RZ_ * s; p[:, 1] *= RY_
    g2 = E.Geo(p, g.n, None, g.uv)
    # recompute normals for taper by finite approximation: use gradient of implicit
    yn = p[:, 1] / RY_; ss = 1 - 0.09 * yn
    n = np.stack([p[:, 0] / (RX_ * ss) ** 2, yn / RY_ + 0.0, p[:, 2] / (RZ_ * ss) ** 2], 1)
    g2.n = (n / np.linalg.norm(n, axis=1, keepdims=True)).astype(np.float32)
    def col(pp):
        y = pp[:, 1] / RY_
        c = np.tile(np.array(YEL, np.float32), (len(pp), 1))
        c[y < -0.66] = NAVY
        band = (y >= -0.66) & (y < -0.56)
        c[band] = BROWN
        return c
    return g2.colorize(col)


def build_pk():
    sph = E.sphere(32, 16)
    g = {}
    body = [_egg()]
    # belt buckle
    zb = egg_surface(0, -0.61 * RY_, 0.0)
    body.append(E.box().xf(M(T(0, -0.61 * RY_, zb), S(0.05, 0.03, 0.018)), GOLD))
    # pocket + stitching + coin
    px, py = 0.18, -0.17
    zp = egg_surface(px, py)
    nrm = np.array([px / RX_ ** 2, py / RY_ ** 2, zp / RZ_ ** 2]); nrm /= np.linalg.norm(nrm)
    yaw = math.atan2(nrm[0], nrm[2]); pitch = -math.asin(nrm[1])
    body.append(E.superq(0.25, 0.4).xf(M(T(px, py, zp), RY(yaw), RX(pitch), S(0.105, 0.085, 0.025)), RED))
    body.append(E.cylinder(24).xf(M(T(px + 0.03, py + 0.075, zp - 0.012), RX(math.pi / 2), RY(0.2), S(0.055, 0.016, 0.055)), GOLD))
    # cheeks
    for sx in (-1, 1):
        cx, cy = sx * 0.22, 0.05
        body.append(sph.xf(M(T(cx, cy, egg_surface(cx, cy) - 0.012), S(0.045, 0.028, 0.012)), (0.98, 0.68, 0.62, 1)))
    g["body"] = Mesh(merge(*body))
    # face parts (separate for animation)
    g["eye_white"] = Mesh(sph.xf(S(1.0), WHITE))
    g["pupil"] = Mesh(merge(sph.xf(S(1.0), BLACK), sph.xf(M(T(0.32, 0.38, 0.72), S(0.3)), (1, 1, 1, 1))))
    g["brow"] = Mesh(E.superq(0.6, 0.6).xf(S(1.0), (0.18, 0.12, 0.10, 1)))
    g["nose"] = Mesh(sph.xf(S(1.0), ORANGE))
    g["mous"] = Mesh(sph.xf(S(1.0), (0.42, 0.24, 0.14, 1)))
    g["mouth"] = Mesh(merge(sph.xf(S(1.0), (0.40, 0.10, 0.12, 1)), sph.xf(M(T(0, -0.4, 0.45), S(0.55, 0.45, 0.5)), PINK)))
    # cap
    cap = [E.sphere(48, 20, 0, 0.5).xf(S(1.0), NAVY)]
    cap.append(E.cylinder(40).xf(M(T(0, -0.02, 0), S(1.0, 0.04, 1.0)), NAVY2))
    cap.append(E.superq(0.9, 0.9, 40, 12).xf(M(T(0, 0.03, 0.95), RX(0.12), S(0.8, 0.05, 0.55)), NAVY2))
    cap.append(sph.xf(M(T(0, 1.0, 0), S(0.09)), RED))
    g["cap"] = Mesh(merge(*cap))
    g["logo"] = Mesh(E.plane(1, 1))
    g["limb"] = Mesh(E.cylinder(20, caps=False).xf(S(1.0), YEL))
    g["hand"] = Mesh(sph.xf(S(1.0), YEL))
    g["shoe"] = Mesh(merge(E.superq(0.5, 0.6).xf(S(1.0), (0.93, 0.36, 0.33, 1)),
                           E.cylinder(24).xf(M(T(0, -1.0, 0), S(1.0, 0.25, 1.0)), (0.98, 0.86, 0.8, 1))))
    return g


class PK:
    """Pose: pos (x,z), yaw, lean, squash, look (world pt or 'cam'), handL/handR world targets or None, mouth 0..1,
    brows 0..1 raise, blink 0..1, cap tilt."""
    def __init__(self, tex):
        self.g = build_pk(); self.tex = tex

    def items(self, pose, cam_eye):
        g = self.g; out = []
        x, z = pose["pos"]; yaw = pose.get("yaw", 0.0); lean = pose.get("lean", 0.0); hop = pose.get("hop", 0.0)
        sq = pose.get("squash", 0.0)
        root = M(T(x, hop, z), RY(yaw), S(PKS))
        # body pivot at hip, lean forward (around local x)
        body = M(root, T(0, HIP, 0), RX(lean), RZ(pose.get("tilt", 0.0)), T(0, BODY_C - HIP, 0), S(1 + sq * 0.5, 1 - sq, 1 + sq * 0.5))
        out.append(dict(mesh=g["body"], m=body, spec=0.45, shin=50))
        bw = body
        # gaze
        look = pose.get("look", "cam")
        tgt = np.asarray(cam_eye if isinstance(look, str) else look, float)
        inv = np.linalg.inv(bw)
        lt = (inv @ np.r_[tgt, 1])[:3]
        blink = pose.get("blink", 0.0)
        for sx in (-1, 1):
            ex, ey = sx * 0.125, 0.215
            ez = egg_surface(ex, ey) - 0.025
            em = M(bw, T(ex, ey, ez), RY(sx * 0.18), S(0.098, 0.118 * (1 - 0.92 * blink), 0.05))
            out.append(dict(mesh=g["eye_white"], m=em, spec=0.6, shin=80, rim=0.0))
            d = lt - np.array([ex, ey, ez]); d /= np.linalg.norm(d)
            ox, oy = np.clip(d[0] * 0.05, -0.035, 0.035), np.clip(d[1] * 0.05, -0.045, 0.035)
            if blink < 0.6:
                pm = M(bw, T(ex + ox, ey + oy - 0.005, ez + 0.043), S(0.052, 0.062 * (1 - 0.9 * blink), 0.02))
                out.append(dict(mesh=g["pupil"], m=pm, spec=0.9, shin=120, rim=0.0))
            br = pose.get("brows", 0.0) * 0.05 + 0.0
            bang = sx * (0.12 + pose.get("frown", 0.0) * -0.35) + sx * pose.get("brows", 0.0) * -0.12
            by = 0.31 + br
            bm = M(bw, T(sx * 0.13, by, egg_surface(sx * 0.13, by) + 0.012), RY(sx * 0.2), RZ(bang), S(0.085, 0.02, 0.022))
            out.append(dict(mesh=g["brow"], m=bm, spec=0.2))
            # moustache
            mm = M(bw, T(sx * 0.075, 0.025, egg_surface(sx * 0.075, 0.025) + 0.012), RY(sx * 0.25), RZ(sx * -0.32 + sx * pose.get("mous", 0.0)), S(0.095, 0.035, 0.04))
            out.append(dict(mesh=g["mous"], m=mm, spec=0.15))
        out.append(dict(mesh=g["nose"], m=M(bw, T(0, 0.085, egg_surface(0, 0.085) + 0.025), S(0.055, 0.05, 0.05)), spec=0.6, shin=60))
        mo = pose.get("mouth", 0.15)
        out.append(dict(mesh=g["mouth"], m=M(bw, T(0, -0.065, egg_surface(0, -0.065) - 0.012), S(0.075, 0.02 + 0.05 * mo, 0.03)), spec=0.3))
        # cap
        cm = M(bw, T(0, 0.37, -0.02), RX(0.10 + pose.get("captilt", 0.0)), S(0.345, 0.25, 0.33))
        out.append(dict(mesh=g["cap"], m=cm, spec=0.3, shin=20))
        out.append(dict(mesh=g["logo"], m=M(cm, T(0, 0.52, 0.86), RX(-0.55), S(0.5, 0.5 * 0.345 / 0.25, 1)), tex=self.tex["logo"], blend=True, spec=0.1, off=2))
        # legs + shoes
        for sx in (-1, 1):
            hip = (root @ np.r_[sx * 0.14, HIP + 0.04, 0, 1])[:3]
            foot = (root @ np.r_[sx * 0.15, 0.07 + pose.get("step", 0.0) * (sx > 0), 0.0, 1])[:3]
            out.append(dict(mesh=g["limb"], m=M(E.align_y(foot, hip), S(0.04 * PKS, 1, 0.04 * PKS)), spec=0.4))
            out.append(dict(mesh=g["shoe"], m=M(T(*foot), RY(yaw), S(PKS), T(0, -0.005, 0.045), S(0.1, 0.065, 0.15)), spec=0.6, shin=60))
        # arms
        for side, key in ((-1, "handR"), (1, "handL")):
            sh = (bw @ np.r_[side * (RX_ - 0.03), -0.06, 0.0, 1])[:3]
            h = pose.get(key)
            if h is None:
                h = (bw @ np.r_[side * (RX_ + 0.17), -0.42, 0.06, 1])[:3]
                h = h + np.array([0, math.sin(pose.get("t", 0) * 2.1 + side) * 0.008, 0])
            h = np.asarray(h, float)
            d = h - sh; L = np.linalg.norm(d)
            if L > 0.85:
                h = sh + d / L * 0.85
            out.append(dict(mesh=g["limb"], m=M(E.align_y(sh, h), S(0.034 * PKS, 1, 0.034 * PKS)), spec=0.4))
            out.append(dict(mesh=g["hand"], m=M(T(*h), S(0.072 * PKS, 0.068 * PKS, 0.072 * PKS)), spec=0.5, shin=50))
        return out

    def shoulder(self, pose, side):
        x, z = pose["pos"]
        root = M(T(x, pose.get("hop", 0.0), z), RY(pose.get("yaw", 0.0)), S(PKS))
        bw = M(root, T(0, HIP, 0), RX(pose.get("lean", 0.0)), T(0, BODY_C - HIP, 0))
        return (bw @ np.r_[side * (RX_ - 0.03), -0.06, 0.0, 1])[:3]


# ------------------------------------------------------------------ fan
GR = 0.36       # grille radius
def _dome(r, z0, h):
    return z0 + h * (1 - (r / GR) ** 2)


def build_fan():
    g = {}
    # stand (world-static relative to fan base)
    base = merge(E.lathe([(0.0, 0.07), (0.20, 0.07), (0.27, 0.05), (0.28, 0.02), (0.27, 0.0), (0.0, 0.0)]).xf(np.eye(4), FANW),
                 E.cylinder(24).xf(M(T(0, 0.0, 0), S(0.035, 0.8, 0.035)), FANW),
                 E.cylinder(24).xf(M(T(0, 0.45, 0), S(0.05, 0.08, 0.05)), (0.85, 0.84, 0.8, 1)),
                 E.superq(0.3, 0.3).xf(M(T(0.0, 0.08, 0.17), RX(-0.35), S(0.13, 0.025, 0.05)), (0.9, 0.88, 0.84, 1)))
    g["stand"] = Mesh(base)
    g["button"] = Mesh(E.superq(0.25, 0.25).xf(S(1.0), (0.4, 0.6, 0.85, 1)))
    # motor housing (head-local, hub at origin, +z forward)
    mot = merge(E.sphere(40, 24).xf(M(T(0, 0, -0.21), S(0.135, 0.135, 0.15)), FANW),
                E.cylinder(32).xf(M(T(0, 0, -0.10), RX(math.pi / 2), S(0.085, 0.07, 0.085)), FANW),
                E.cylinder(16).xf(M(T(0, 0, -0.06), RX(math.pi / 2), S(0.012, 0.09, 0.012)), (0.7, 0.7, 0.72, 1)),
                E.cylinder(16).xf(M(T(0, -0.14, -0.2), S(0.04, 0.12, 0.04)), FANW).xf(T(0, -0.1, 0)),
                E.cylinder(20).xf(M(T(0, 0.12, -0.25), S(0.02, 0.05, 0.02)), (0.85, 0.84, 0.8, 1)))
    # vents ridges on housing
    for k in range(7):
        mot = merge(mot, E.torus(1.0, 0.06, 40, 8).xf(M(T(0, 0, -0.27 + k * 0.022), RX(math.pi / 2), S(0.125 * math.sin(0.5 + k * 0.17), 0.12, 0.125 * math.sin(0.5 + k * 0.17))), (0.86, 0.85, 0.8, 1)))
    g["motor"] = Mesh(mot)
    # rear grille
    rg = [E.torus(GR, 0.013, 72, 10).xf(M(T(0, 0, -0.075), RX(math.pi / 2)), FANW)]
    for r in (0.28, 0.20, 0.12):
        rg.append(E.torus(r, 0.0045, 64, 6).xf(M(T(0, 0, -0.075 - 0.03 * (1 - r / GR)), RX(math.pi / 2)), FANW))
    for k in range(28):
        a = k / 28 * 2 * math.pi
        pts = [(math.cos(a) * r, math.sin(a) * r, -0.075 - 0.03 * (1 - r / GR)) for r in np.linspace(0.06, GR, 6)]
        rg.append(E.tube(pts, 0.0045, 6).xf(np.eye(4), FANW))
    rg.append(E.cylinder(32).xf(M(T(0, 0, -0.115), RX(math.pi / 2), S(0.075, 0.012, 0.075)), FANW))
    g["rear"] = Mesh(merge(*rg))
    g["nut"] = Mesh(merge(E.torus(0.07, 0.02, 40, 10).xf(RX(math.pi / 2), (0.86, 0.86, 0.9, 1)),
                          *[E.box().xf(M(RZ(k / 8 * 2 * math.pi), T(0.092, 0, 0), S(0.012, 0.016, 0.02)), (0.8, 0.8, 0.85, 1)) for k in range(8)]))
    # blades
    bl = [E.cylinder(32).xf(M(T(0, 0, -0.01), RX(math.pi / 2), S(0.065, 0.06, 0.065)), FANB2)]
    for k in range(3):
        a = k / 3 * 2 * math.pi
        bl.append(E.superq(0.9, 0.85, 40, 16).xf(M(RZ(a), T(0.0, 0.175, 0.02), RY(0.38), RZ(0.18), S(0.115, 0.16, 0.011)), FANB))
    g["blade"] = Mesh(merge(*bl))
    g["blur"] = Mesh(E.cylinder(64).xf(M(RX(math.pi / 2), S(0.31, 0.01, 0.31)), FANB))
    g["cap"] = Mesh(merge(E.cylinder(32).xf(M(RX(math.pi / 2), S(0.055, 0.035, 0.055)), (0.94, 0.94, 0.96, 1)),
                          E.sphere(32, 12, 0, 0.5).xf(M(T(0, 0, 0.035), RX(math.pi / 2), S(0.055, 0.03, 0.055)), (0.94, 0.94, 0.96, 1)),
                          *[E.box().xf(M(RZ(k / 10 * 2 * math.pi), T(0.056, 0, 0.018), S(0.006, 0.01, 0.016)), (0.8, 0.82, 0.86, 1)) for k in range(10)]))
    # front grille (domed)
    fg = [E.torus(GR, 0.014, 72, 10).xf(M(T(0, 0, 0.10), RX(math.pi / 2)), FANW)]
    for r in (0.29, 0.21, 0.13):
        fg.append(E.torus(r, 0.0045, 64, 6).xf(M(T(0, 0, _dome(r, 0.10, 0.07)), RX(math.pi / 2)), FANW))
    for k in range(36):
        a = k / 36 * 2 * math.pi
        a2 = a + 0.25
        pts = [(math.cos(a + (a2 - a) * (1 - r / GR)) * r, math.sin(a + (a2 - a) * (1 - r / GR)) * r, _dome(r, 0.10, 0.07)) for r in np.linspace(0.07, GR, 7)]
        fg.append(E.tube(pts, 0.0042, 6).xf(np.eye(4), FANW))
    fg.append(E.cylinder(32).xf(M(T(0, 0, 0.165), RX(math.pi / 2), S(0.075, 0.012, 0.075)), (0.96, 0.95, 0.92, 1)))
    g["front"] = Mesh(merge(*fg))
    g["badge"] = Mesh(E.plane(1, 1))
    g["clip"] = Mesh(E.superq(0.3, 0.3).xf(S(1.0), (0.85, 0.85, 0.82, 1)))
    return g


class Fan:
    """state: base (x,z), yaw, tilt; parts dict with keys rear,nut,blade,cap,front each: None (attached) or world matrix;
    spin angle; capturn; nutturn; clips open 0..1 x4; dust per part; clean band progress."""
    def __init__(self, tex):
        self.g = build_fan(); self.tex = tex

    def head(self, st):
        x, z = st["base"]
        return M(T(x, 0, z), RY(st.get("yaw", 0.0)), T(0, 0.98, 0.0), RX(st.get("tilt", 0.08)))

    def items(self, st):
        g = self.g; out = []
        x, z = st["base"]
        sm = M(T(x, 0, z), RY(st.get("yaw", 0.0)))
        dust = st.get("dust", {})
        out.append(dict(mesh=g["stand"], m=sm, spec=0.5, shin=60, dust=dust.get("stand", 0) * 0.5))
        for i in range(4):
            press = st.get("press", 0.0) if i == 1 else 0.0
            out.append(dict(mesh=g["button"], m=M(sm, T(-0.06 + i * 0.04, 0.095 - press * 0.012, 0.18), RX(-0.35), S(0.016, 0.012, 0.022)),
                            col=(0.95, 0.35, 0.3, 1) if i == 0 else (1, 1, 1, 1), spec=0.6))
        H = self.head(st)
        out.append(dict(mesh=g["motor"], m=H, spec=0.5, shin=60, dust=dust.get("motor", 0)))
        P = st.get("parts", {})
        def place(name, local):
            w = P.get(name)
            return w if w is not None else M(H, local)
        out.append(dict(mesh=g["rear"], m=place("rear", np.eye(4)), spec=0.4, dust=dust.get("rear", 0)))
        out.append(dict(mesh=g["nut"], m=place("nut", M(T(0, 0, -0.035), RZ(st.get("nutturn", 0.0)))), spec=0.4, dust=dust.get("nut", 0)))
        spin = st.get("spin", 0.0); speed = st.get("speed", 0.0)
        bm = place("blade", RZ(spin))
        if speed > 6:
            out.append(dict(mesh=g["blade"], m=bm, spec=0.6, alpha=0.38, blend=True, dust=0))
            out.append(dict(mesh=g["blur"], m=bm, spec=0.3, alpha=0.22, blend=True, bias=0.01))
        else:
            out.append(dict(mesh=g["blade"], m=bm, spec=0.6, shin=70, dust=dust.get("blade", 0)))
        out.append(dict(mesh=g["cap"], m=place("cap", M(T(0, 0, 0.055), RZ(st.get("capturn", 0.0)))), spec=0.7, shin=80, dust=dust.get("cap", 0)))
        fm = place("front", np.eye(4))
        cl = st.get("clean")
        out.append(dict(mesh=g["front"], m=fm, spec=0.4, dust=dust.get("front", 0), clean=cl))
        out.append(dict(mesh=g["badge"], m=M(fm, T(0, 0, 0.172), S(0.13)), tex=self.tex["badge"], blend=True, spec=0.3, off=2))
        clips = st.get("clips", [0, 0, 0, 0])
        for k in range(4):
            a = math.pi / 4 + k * math.pi / 2
            op = clips[k]
            cm = M(fm, RZ(a), T(GR + 0.012, 0, 0.105), RY(-op * 1.3), T(0.0, 0, 0.012), S(0.018, 0.03, 0.026))
            out.append(dict(mesh=g["clip"], m=cm, spec=0.5))
        return out

    def part_local(self, st, name):
        H = self.head(st)
        loc = {"rear": np.eye(4), "nut": T(0, 0, -0.035), "blade": np.eye(4), "cap": T(0, 0, 0.055), "front": np.eye(4)}[name]
        return M(H, loc)


# ------------------------------------------------------------------ sets
def build_common():
    sph = E.sphere(24, 12)
    g = {}
    g["plane"] = Mesh(E.plane(1, 1))
    g["blob"] = Mesh(E.plane(1, 1).xf(RX(-math.pi / 2)))
    g["box"] = Mesh(E.box())
    g["sph"] = Mesh(sph)
    g["cyl"] = Mesh(E.cylinder(32))
    g["cylo"] = Mesh(E.cylinder(32, caps=False))
    g["leaf"] = Mesh(E.sphere(16, 8).xf(M(T(0, 0.5, 0), S(0.25, 0.5, 0.06))))
    g["disc"] = Mesh(E.cylinder(48).xf(S(1, 0.02, 1)))
    g["curtain"] = Mesh(E.plane(1, 1, 24, 24))
    g["beam"] = Mesh(E.plane(1, 1))
    g["glass"] = Mesh(E.lathe([(0.0, 0.0), (0.045, 0.0), (0.05, 0.02), (0.055, 0.12), (0.0, 0.12)]))
    g["tea"] = Mesh(E.cylinder(24).xf(S(0.048, 0.085, 0.048)))
    g["basin"] = Mesh(E.lathe([(0.0, 0.0), (0.30, 0.0), (0.34, 0.03), (0.40, 0.20), (0.43, 0.22), (0.40, 0.23), (0.37, 0.205), (0.31, 0.04), (0.0, 0.04)], 64))
    g["pot"] = Mesh(E.lathe([(0.0, 0.0), (0.13, 0.0), (0.17, 0.25), (0.19, 0.27), (0.18, 0.29), (0.16, 0.27), (0.0, 0.26)]))
    g["tap"] = Mesh(merge(E.cylinder(16).xf(M(RX(math.pi / 2), S(0.025, 0.12, 0.025))), E.cylinder(16).xf(M(T(0, -0.0, 0.12), S(0.022, -0.07, 0.022))),
                          E.box().xf(M(T(0, 0.04, 0.05), S(0.05, 0.012, 0.012))), E.cylinder(16).xf(M(T(0, -0.0, 0), RX(math.pi / 2), S(0.05, 0.01, 0.05)))))
    g["bottle"] = Mesh(merge(E.lathe([(0.0, 0.0), (0.05, 0.0), (0.055, 0.05), (0.055, 0.17), (0.03, 0.21), (0.0, 0.21)]).xf(np.eye(4), (0.4, 0.75, 0.45, 1)),
                             E.cylinder(12).xf(M(T(0, 0.21, 0), S(0.018, 0.04, 0.018)), (0.95, 0.95, 0.95, 1))))
    g["brush"] = Mesh(merge(E.box().xf(M(T(0, 0.0, 0), S(0.02, 0.13, 0.02)), (0.92, 0.6, 0.25, 1)),
                            E.box().xf(M(T(0, 0.15, 0.0), S(0.04, 0.03, 0.03)), (0.95, 0.92, 0.8, 1))))
    g["sponge"] = Mesh(merge(E.box().xf(M(S(0.07, 0.03, 0.045)), (0.98, 0.86, 0.3, 1)), E.box().xf(M(T(0, 0.035, 0), S(0.07, 0.008, 0.045)), (0.3, 0.7, 0.4, 1))))
    g["cloth"] = Mesh(E.superq(0.2, 0.5).xf(S(0.08, 0.02, 0.06)))
    g["plug"] = Mesh(merge(E.box().xf(M(S(0.04, 0.03, 0.055)), (0.15, 0.15, 0.17, 1)),
                           E.cylinder(8).xf(M(T(-0.012, 0, -0.05), RX(-math.pi / 2), S(0.004, 0.035, 0.004)), (0.8, 0.8, 0.8, 1)),
                           E.cylinder(8).xf(M(T(0.012, 0, -0.05), RX(-math.pi / 2), S(0.004, 0.035, 0.004)), (0.8, 0.8, 0.8, 1))))
    strip = [E.box().xf(M(S(0.22, 0.03, 0.06)), (0.96, 0.95, 0.92, 1))]
    for k in range(3):
        strip.append(E.cylinder(16).xf(M(T(-0.1 + k * 0.1 + 0.02, 0.03, 0), S(0.025, 0.004, 0.025)), (0.85, 0.84, 0.82, 1)))
    strip.append(E.box().xf(M(T(-0.19, 0.032, 0), S(0.018, 0.006, 0.02)), (0.9, 0.2, 0.2, 1)))
    g["strip"] = Mesh(merge(*strip))
    return g


def textures():
    t = {}
    t["wood"] = E.texture(tex_wood()); t["rug"] = E.texture(tex_rug()); t["tiles"] = E.texture(tex_tiles())
    t["walltiles"] = E.texture(tex_wall_tiles()); t["sky"] = E.texture(tex_sky()); t["pic"] = E.texture(tex_picture())
    t["clock"] = E.texture(tex_clock()); t["logo"] = E.texture(tex_cap_logo()); t["blob"] = E.texture(tex_blob())
    t["beam"] = E.texture(tex_beam()); t["towel"] = E.texture(tex_towel()); t["towel2"] = E.texture(tex_towel(col=(236, 140, 90)))
    t["cloth"] = E.texture(tex_cloth()); t["poster"] = E.texture(tex_poster())
    bd = Image.new("RGBA", (128, 128), (0, 0, 0, 0)); d = ImageDraw.Draw(bd)
    d.ellipse([4, 4, 124, 124], fill=(240, 238, 230, 255), outline=(200, 200, 195, 255), width=4)
    d.text((64, 64), "KK", font=font("Inter-Black.otf", 52), fill=(224, 72, 58, 255), anchor="mm")
    t["badge"] = E.texture(bd)
    return t
