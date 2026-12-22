"""Short 26 'Maggot habiskan sampah' versi 3D ringan (Pak Kantong gaya mainan plastik), 1080x1920.
Mesin dan aset dasar dipakai dari kipas-threejs/alat (eng, aset, set3d). Waktu adegan diambil dari narasi (prop_caps).
Properti polyfork (ayam, ember jual, kandang indukan) dipakai bila PF_DIR berisi file GLB (hanya di runner, tidak disimpan).
  python3 film_maggot.py frame T OUT.png
  python3 film_maggot.py sheet OUT.jpg T1 T2 ...
  python3 film_maggot.py render OUTDIR [i0 i1]
Env: AUDIO (mp3 narasi), FPS (60), PF_DIR (opsional)."""
import os, sys, math, subprocess, time, glob
HERE = os.path.dirname(os.path.abspath(__file__))
for p in (os.environ.get("KK_ALAT", os.path.join(HERE, "..", "kipas-threejs", "alat")), os.environ.get("KK_TOOLS", os.path.join(HERE, "..", "tools"))):
    sys.path.insert(0, os.path.abspath(p))
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import eng as E, aset as A, set3d as R
from eng import T, S, RX, RY, RZ, M
import glbmini

W, H = 1080, 1920
FPS = int(os.environ.get("FPS", "60"))
AUDIO = os.environ.get("AUDIO", "/tmp/k15/main/audio/short-26-maggot-sampah.mp3")
PF_DIR = os.environ.get("PF_DIR", "")


# ------------------------------------------------------------------ helpers
def ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


def ease_io(x):
    x = min(1.0, max(0.0, x)); return 0.5 - 0.5 * math.cos(math.pi * x)


def kf(t, keys):
    if t <= keys[0][0]:
        return np.asarray(keys[0][1], float)
    for (t0, v0), (t1, v1) in zip(keys, keys[1:]):
        if t <= t1:
            k = ease_io((t - t0) / max(1e-6, t1 - t0))
            return np.asarray(v0, float) * (1 - k) + np.asarray(v1, float) * k
    return np.asarray(keys[-1][1], float)


def win(t, a, b, d=0.25):
    if t < a or t > b:
        return 0.0
    return ease(min((t - a) / d, (b - t) / d, 1.0))


def pt(m, p):
    return (np.asarray(m) @ np.r_[p, 1.0])[:3]


# ------------------------------------------------------------------ timing from narration
sys.path.insert(0, os.path.join(HERE, "..", "tools", "spek"))
import importlib.util as _iu
_sp = _iu.spec_from_file_location("s26", os.path.join(HERE, "..", "tools", "spek", "short26.py")) if os.path.exists(os.path.join(HERE, "..", "tools", "spek", "short26.py")) \
    else _iu.spec_from_file_location("s26", os.path.join(HERE, "short26.py"))
_m = _iu.module_from_spec(_sp); _sp.loader.exec_module(_m)
TEKS = _m.TEKS
SENT = None; C0 = None; C1 = None; END = None


def timing():
    global SENT, C0, C1, END
    import json
    tj = os.environ.get("KK_TIMING", "")
    if tj and os.path.exists(tj):
        caps = [tuple(x) for x in json.load(open(tj))]
    else:
        import kkshort
        caps = kkshort.prop_caps(AUDIO, TEKS)
        if tj:
            json.dump(caps, open(tj, "w"))
    SENT = [(a, b - 0.15, tx) for a, b, tx in caps]
    C0 = [s[0] for s in SENT]; C1 = [s[1] for s in SENT]
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", AUDIO]).decode())
    END = dur + 0.6


TALK_S = (1, 2, 9, 10, 11, 12, 13, 14)   # sentences where Pak Kantong talks to camera


def talking(t):
    return any(C0[i] - 0.05 <= t <= C1[i] + 0.05 for i in TALK_S)


ENV = None


def load_env():
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", AUDIO, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    hop = 160; n = len(x) // hop
    rms = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1))
    rms = np.convolve(rms, np.ones(5) / 5, "same")
    return rms / (np.percentile(rms, 95) + 1e-6)


def env_at(t):
    i = int(t * 100)
    return float(ENV[i]) if 0 <= i < len(ENV) else 0.0


# ------------------------------------------------------------------ world layout
TRAY = np.array([-0.05, 0.0, -0.62]); TW, TD, TOPY = 0.5, 0.3, 0.46     # half width / half depth / rim height
BED_Y = TOPY - 0.05
PK_HOME = (-0.05, -1.12)
SALE = np.array([0.98, 0.0, -0.68])          # ember maggot dijual
CHICK = [np.array([1.05, 0.0, 0.25]), np.array([1.45, 0.0, -0.05])]
CAGE = np.array([-1.25, 0.0, -0.6])          # kandang indukan
POT = np.array([-1.55, 0.0, 0.2])             # pot tanaman (kasgot)

C = TEX = PKC = RD = None
G = {}
PF = {}


def build_props():
    sph = E.sphere(18, 10); sph_lo = E.sphere(10, 6)
    g = {}
    # wooden biopond tray (box rim + legs + dark bed)
    wood = A.hexc("a8723f"); wood2 = A.hexc("8a5a30")
    parts = []
    for sx in (-1, 1):
        parts.append(E.box().xf(M(T(sx * TW, TOPY - 0.07, 0), S(0.03, 0.075, TD + 0.03)), wood))
    for sz in (-1, 1):
        parts.append(E.box().xf(M(T(0, TOPY - 0.07, sz * TD), S(TW + 0.03, 0.075, 0.03)), wood))
    parts.append(E.box().xf(M(T(0, TOPY - 0.14, 0), S(TW, 0.02, TD)), wood2))
    for sx in (-1, 1):
        for sz in (-1, 1):
            parts.append(E.box().xf(M(T(sx * (TW - 0.04), (TOPY - 0.16) / 2, sz * (TD - 0.04)), S(0.03, (TOPY - 0.16) / 2, 0.03)), wood2))
    g["tray"] = E.Mesh(E.merge(*parts))
    # compost bed (dark, bumpy)
    bed = E.plane(2 * TW - 0.06, 2 * TD - 0.06, 40, 24)
    p = bed.p.copy(); rng = np.random.default_rng(3)
    bump = 0.012 * np.sin(p[:, 0] * 23) * np.cos(p[:, 1] * 19) + 0.006 * np.sin(p[:, 0] * 51 + p[:, 1] * 37)
    bed.p[:, 2] = bump
    bed.c = np.tile(np.array([0.33, 0.22, 0.14, 1], np.float32), (len(p), 1)) * (0.85 + 0.3 * rng.random((len(p), 1))).astype(np.float32)
    bed.c[:, 3] = 1
    g["bed"] = E.Mesh(bed)
    # maggot unit (segmented capsule along x)
    mg = []
    for k in range(5):
        x = -0.8 + 0.4 * k; r = 0.75 - 0.25 * abs(k - 2) / 2
        mg.append(sph_lo.xf(M(T(x, 0, 0), S(0.32, r, r))))
    G["maggot_unit"] = E.merge(*mg)
    # scraps
    g["leaf"] = E.Mesh(E.sphere(14, 8).xf(S(1, 0.25, 0.7)))
    g["peel"] = E.Mesh(E.sphere(14, 8, 0, 0.5))
    g["banana"] = E.Mesh(E.tube([(-1, 0.2, 0), (-0.5, 0.0, 0), (0, -0.05, 0), (0.5, 0.0, 0), (1, 0.2, 0)], 0.25, 10))
    # buckets / tools
    g["bucket"] = E.Mesh(E.lathe([(0.0, 0.0), (0.15, 0.0), (0.18, 0.26), (0.19, 0.27), (0.175, 0.27), (0.165, 0.03), (0.0, 0.03)], 40))
    g["handle"] = E.Mesh(E.torus(0.18, 0.008, 40, 6, 0.5))
    g["trowel"] = E.Mesh(E.merge(E.cylinder(12).xf(M(T(0, 0, 0), S(0.012, 0.16, 0.012)), A.hexc("8a5a30")),
                                 E.lathe([(0.0, 0.0), (0.05, 0.005), (0.055, 0.03), (0.0, 0.03)], 20).xf(M(T(0, 0.16, 0), RX(math.pi / 2), S(1, 1.6, 1), T(0, 0, -0.015)), (0.75, 0.77, 0.8, 1))))
    g["sieve"] = E.Mesh(E.merge(E.torus(0.17, 0.012, 40, 6).xf(np.eye(4), A.hexc("c4924f")),
                                E.cylinder(40, caps=False).xf(M(T(0, -0.05, 0), S(0.17, 0.05, 0.17)), A.hexc("c4924f"))))
    g["sievenet"] = E.Mesh(E.cylinder(40).xf(M(T(0, -0.052, 0), S(0.168, 0.004, 0.168))))
    g["kasgot"] = E.Mesh(E.sphere(24, 12, 0, 0.5).xf(S(1, 0.6, 1)))
    g["pot"] = E.Mesh(E.lathe([(0.0, 0.0), (0.13, 0.0), (0.17, 0.25), (0.19, 0.27), (0.18, 0.29), (0.16, 0.27), (0.0, 0.26)]))
    g["soil"] = E.Mesh(E.cylinder(30).xf(S(0.165, 0.01, 0.165)))
    # code-made chicken
    ch = []
    WHT = A.hexc("f4ede0"); BRN = A.hexc("f2ead8"); RED = A.hexc("e0483a"); ORA = A.hexc("f0a030"); YEL = A.hexc("e8b84a")
    ch.append(sph.xf(M(T(0, 0.2, 0), S(0.13, 0.11, 0.16)), BRN))
    ch.append(sph.xf(M(T(0, 0.24, -0.15), RX(-0.6), S(0.07, 0.11, 0.05)), A.hexc("c9824a")))
    ch.append(sph.xf(M(T(0.0, 0.2, 0.02), S(0.135, 0.07, 0.12)), A.hexc("e6d8c0")))
    G["chick_body"] = E.merge(*ch)
    hd = [sph.xf(M(S(0.065, 0.07, 0.065)), BRN), sph.xf(M(T(0, 0.07, 0.0), S(0.018, 0.03, 0.04)), RED),
          E.lathe([(0.02, 0.0), (0.0, 0.05)], 12).xf(M(T(0, 0.0, 0.055), RX(math.pi / 2)), ORA),
          sph.xf(M(T(0, -0.045, 0.04), S(0.015, 0.022, 0.012)), RED)]
    for sx in (-1, 1):
        hd.append(sph.xf(M(T(sx * 0.05, 0.015, 0.03), S(0.012)), (0.1, 0.08, 0.08, 1)))
    G["chick_head"] = E.merge(*hd)
    lg = []
    for sx in (-1, 1):
        lg.append(E.cylinder(8).xf(M(T(sx * 0.045, 0.0, 0.0), S(0.009, 0.11, 0.009)), YEL))
        lg.append(E.box().xf(M(T(sx * 0.045, 0.003, 0.02), S(0.02, 0.004, 0.03)), YEL))
    G["chick_legs"] = E.merge(*lg)
    for k in ("chick_body", "chick_head", "chick_legs"):
        g[k] = E.Mesh(G[k])
    # cage for breeding (frame + net)
    fr = []
    cw, ch_, cd = 0.32, 0.6, 0.28
    for sx in (-1, 1):
        for sz in (-1, 1):
            fr.append(E.cylinder(10).xf(M(T(sx * cw, 0, sz * cd), S(0.012, ch_, 0.012))))
    for y in (0.0, ch_):
        for sx in (-1, 1):
            fr.append(E.box().xf(M(T(sx * cw, y, 0), S(0.01, 0.01, cd))))
        for sz in (-1, 1):
            fr.append(E.box().xf(M(T(0, y, sz * cd), S(cw, 0.01, 0.01))))
    g["cageframe"] = E.Mesh(E.merge(*fr).xf(np.eye(4), A.hexc("6a3d22")))
    g["cagenet"] = E.Mesh(E.box().xf(M(T(0, ch_ / 2, 0), S(cw, ch_ / 2, cd))))
    # black soldier fly
    fl = [sph.xf(M(T(0, 0, 0), S(0.012, 0.01, 0.034)), (0.08, 0.08, 0.1, 1)), sph.xf(M(T(0, 0.004, 0.036), S(0.012)), (0.1, 0.1, 0.12, 1))]
    G["fly_body"] = E.merge(*fl)
    g["fly_body"] = E.Mesh(G["fly_body"])
    g["wing"] = E.Mesh(E.sphere(10, 6).xf(S(0.035, 0.002, 0.014)))
    g["sack"] = E.Mesh(E.lathe([(0.0, 0.0), (0.16, 0.0), (0.2, 0.15), (0.18, 0.3), (0.12, 0.36), (0.0, 0.36)], 30))
    # plant leaves reuse C['leaf']
    return g


def load_polyfork():
    """GLB (polyfork) -> Mesh, dinormalisasi: alas di y=0, tinggi = target. Hanya bila file ada (runner)."""
    if not PF_DIR:
        return
    want = {"chick": 0.34, "sale": 0.32, "cage": 0.62}
    for name, hgt in want.items():
        fs = sorted(glob.glob(os.path.join(PF_DIR, f"{name}*.glb")))
        if not fs:
            continue
        geo = glbmini.load(fs[0])
        lo = geo.p.min(0); hi = geo.p.max(0)
        s = hgt / max(1e-6, hi[1] - lo[1])
        ctr = (lo + hi) / 2
        geo = geo.xf(M(S(s), T(-ctr[0], -lo[1], -ctr[2])))
        PF[name] = E.Mesh(geo)
        print("polyfork", name, os.path.basename(fs[0]), len(geo.p), flush=True)


# ------------------------------------------------------------------ maggots (instanced into one dynamic mesh)
_MG = None
TMP = []


def maggot_mesh(t, count_frac=1.0):
    global _MG
    unit = G["maggot_unit"]
    if _MG is None:
        r = np.random.default_rng(7); n = 260
        _MG = dict(x=r.uniform(-TW + 0.06, TW - 0.06, n), z=r.uniform(-TD + 0.06, TD - 0.06, n), yaw=r.uniform(0, 6.28, n),
                   ph=r.uniform(0, 6.28, n), sp=r.uniform(0.3, 0.9, n), sz=r.uniform(0.85, 1.15, n))
    d = _MG; n = int(len(d["x"]) * count_frac)
    yaw = d["yaw"][:n] + 0.6 * np.sin(t * d["sp"][:n] + d["ph"][:n])
    x = d["x"][:n] + 0.02 * np.sin(t * d["sp"][:n] * 0.7 + d["ph"][:n]); z = d["z"][:n] + 0.02 * np.cos(t * d["sp"][:n] * 0.6 + d["ph"][:n] * 1.3)
    sc = 0.032 * d["sz"][:n]
    p = unit.p.astype(np.float64)  # (V,3)
    # wiggle: bend along x
    out_p = []; out_n = []
    cy, sy = np.cos(yaw), np.sin(yaw)
    bend = 0.25 * np.sin(t * 6 * d["sp"][:n] + d["ph"][:n])
    px = p[None, :, 0]; pz = p[None, :, 2] + bend[:, None] * (px ** 2)
    py = p[None, :, 1] * 0.36
    X = px * cy[:, None] - pz * sy[:, None]; Z = px * sy[:, None] + pz * cy[:, None]
    P = np.stack([X * sc[:, None] * 1.0, py * sc[:, None] + 0.0, Z * sc[:, None] * 0.46], -1)
    P[..., 0] += x[:, None]; P[..., 2] += z[:, None]; P[..., 1] += 0.006
    N = np.repeat(unit.n[None], n, 0).astype(np.float64)
    Nx = N[..., 0] * cy[:, None] - N[..., 2] * sy[:, None]; Nz = N[..., 0] * sy[:, None] + N[..., 2] * cy[:, None]
    N = np.stack([Nx, N[..., 1], Nz], -1)
    shade = (0.92 + 0.08 * np.sin(np.arange(n) * 1.7))[:, None, None]
    col = np.broadcast_to(np.array([0.93, 0.85, 0.66, 1.0]), (n, len(p), 4)) * np.concatenate([np.repeat(shade, 3, 2), np.ones((n, 1, 1))], 2)
    geo = E.Geo(P.reshape(-1, 3), N.reshape(-1, 3), col.reshape(-1, 4), None)
    return E.Mesh(geo, dynamic=True)


# ------------------------------------------------------------------ scraps pile on the bed
_SC = None


def scraps_items(t, remain):
    global _SC
    if _SC is None:
        r = np.random.default_rng(11); n = 46
        kinds = r.choice(["leaf", "leaf", "peel", "banana"], n)
        _SC = dict(k=kinds, x=r.normal(0.0, 0.16, n).clip(-TW + 0.1, TW - 0.1), z=r.normal(0.0, 0.09, n).clip(-TD + 0.08, TD - 0.08),
                   y=r.uniform(0.0, 0.07, n), yaw=r.uniform(0, 6.28, n), s=r.uniform(0.04, 0.07, n), order=r.permutation(n))
    it = []
    d = _SC; n = len(d["k"])
    cols = {"leaf": [A.hexc("5aa36b"), A.hexc("7cbf5a"), A.hexc("3f8a4e")], "peel": [A.hexc("f0a030")], "banana": [A.hexc("f2d24a")]}
    for j in range(n):
        rank = d["order"][j] / n
        vis = np.clip((remain - rank) * 6, 0, 1)
        if vis <= 0.01:
            continue
        k = d["k"][j]; s = d["s"][j] * (0.4 + 0.6 * vis)
        dark = 1 - 0.35 * (1 - remain)
        c = np.array(cols[k][j % len(cols[k])]); c[:3] *= dark
        mm = M(T(TRAY[0] + d["x"][j], BED_Y + 0.01 + d["y"][j] * remain, TRAY[2] + d["z"][j]), RY(d["yaw"][j]), RX(0.3 * math.sin(j)), S(s, s, s))
        it.append(dict(mesh=G[k], m=mm, col=tuple(c), spec=0.4, shin=40))
    return it


# ------------------------------------------------------------------ chickens / fly / plant
def chicken_items(t, base, k, peck_on=True):
    it = []
    if "chick" in PF:
        bob = 0.03 * max(0, math.sin(t * 5 + k * 1.3)) if peck_on else 0.0
        yaw = -0.7 + 0.4 * math.sin(t * 0.7 + k)
        it.append(dict(mesh=PF["chick"], m=M(T(*base), RY(yaw), RX(0.25 * bob / 0.03 if peck_on else 0)), spec=0.25, shin=20))
        it.append(R.blob(C, TEX, base[0], base[2], 0.45, 0.45, 0.45))
        return it
    yaw = -0.7 + 0.4 * math.sin(t * 0.7 + k)
    root = M(T(*base), RY(yaw))
    peck = max(0, math.sin(t * 5 + k * 1.3)) ** 3 if peck_on else 0.0
    it.append(dict(mesh=G["chick_legs"], m=M(root, T(0, 0, 0)), spec=0.3))
    body = M(root, T(0, 0.02, 0), RX(0.35 * peck))
    it.append(dict(mesh=G["chick_body"], m=body, spec=0.3, shin=20))
    head = M(body, T(0, 0.33 - 0.12 * peck, 0.14 + 0.08 * peck), RX(0.9 * peck))
    it.append(dict(mesh=G["chick_head"], m=head, spec=0.4))
    it.append(R.blob(C, TEX, base[0], base[2], 0.45, 0.45, 0.45))
    return it


def fly_items(t, center, k, rad=0.25):
    ph = t * 1.3 + k * 2.1
    p = np.asarray(center) + np.array([rad * math.cos(ph), 0.05 * math.sin(ph * 2.3), rad * 0.7 * math.sin(ph)])
    yaw = math.atan2(-math.sin(ph), -math.cos(ph) * 0.7) + math.pi / 2
    root = M(T(*p), RY(yaw), S(1.6))
    it = [dict(mesh=G["fly_body"], m=root, spec=0.9, shin=90)]
    fl = math.sin(t * 60 + k) * 0.6
    for sx in (-1, 1):
        it.append(dict(mesh=G["wing"], m=M(root, T(sx * 0.012, 0.012, 0.0), RZ(sx * (0.3 + fl)), T(sx * 0.03, 0, 0), RY(sx * 0.4)),
                       col=(0.85, 0.9, 1.0, 0.45), blend=True, spec=1.0, shin=100, two=True))
    return it


def plant_items(t, grow):
    it = [dict(mesh=G["pot"], m=M(T(*POT), S(1.25)), col=A.hexc("c46a42"), spec=0.3),
          dict(mesh=G["soil"], m=M(T(POT[0], 0.3, POT[2]), S(1.25)), col=(0.25, 0.17, 0.11, 1), spec=0.1)]
    n = 9
    for j in range(n):
        g = np.clip(grow * 1.4 - j / n * 0.4, 0.15, 1.0)
        s = 0.72 * g
        it.append(dict(mesh=C["leaf"], m=M(T(POT[0], 0.3, POT[2]), RY(j * 2.4), RX(-0.3 - 0.07 * (j % 3) + 0.04 * math.sin(t * 1.2 + j)), S(0.8 * s, 0.95 * s, 1)),
                       col=A.hexc("4f9a5a" if j % 2 else "3f8a4e"), two=True, spec=0.4))
    it.append(R.blob(C, TEX, POT[0], POT[2], 0.75, 0.75, 0.4))
    return it


# ------------------------------------------------------------------ set (backyard)
def yard_items(t, extras=()):
    it = []
    WALL_Z = R.WALL_Z
    it.append(dict(mesh=C["floor"], m=M(T(0, 0, 0), RX(-math.pi / 2), S(9, 9, 1)), tex=TEX["tiles"], spec=0.35, shin=40))
    it.append(dict(mesh=C["plane"], m=M(T(0, 2.2, WALL_Z), S(10, 4.4, 1)), col=A.hexc("f1e4c8"), spec=0.05, rim=0.0))
    it.append(dict(mesh=C["wallt"], m=M(T(0, 0.55, WALL_Z + 0.01), S(10, 1.1, 1)), tex=TEX["walltiles"], spec=0.4, shin=50))
    it.append(dict(mesh=C["plane"], m=M(T(0, 2.9, WALL_Z + 0.005), S(10, 1.3, 1)), tex=TEX["sky"], unlit=True))
    it.append(dict(mesh=C["box"], m=M(T(0, 2.25, WALL_Z + 0.06), S(5, 0.08, 0.08)), col=A.hexc("8a5a3c"), spec=0.3))
    for k in range(-4, 5):
        it.append(dict(mesh=C["box"], m=M(T(k * 0.9, 2.8, WALL_Z + 0.06), S(0.05, 0.55, 0.05)), col=A.hexc("8a5a3c"), spec=0.3))
    it.append(dict(mesh=C["box"], m=M(T(0, 3.35, WALL_Z + 0.2), S(5, 0.06, 0.3)), col=A.hexc("7a4a2c"), spec=0.3))
    it.append(dict(mesh=C["cyl"], m=M(T(-2.5, 2.55, WALL_Z + 0.55), RZ(-math.pi / 2), S(0.006, 5, 0.006)), col=A.hexc("dddddd")))
    for k, (x, c) in enumerate(((-1.6, "e0483a"), (-1.1, "6fb3e6"), (1.1, "f6d23c"), (1.6, "5aa36b"))):
        it.append(dict(mesh=C["curtain"], m=M(T(x, 2.3, WALL_Z + 0.55), S(0.38, 0.5, 1)), col=A.hexc(c), wave=0.06, two=True, spec=0.05))
    it.append(dict(mesh=C["tap"], m=M(T(0.6, 0.95, WALL_Z + 0.02)), col=(0.82, 0.82, 0.86, 1), spec=1.2, shin=120))
    for k, (px, pz, s) in enumerate(((1.75, -1.3, 1.3), (-1.95, -1.4, 1.1), (1.9, 0.6, 1.0))):
        it.append(dict(mesh=C["pot"], m=M(T(px, 0, pz), S(s)), col=A.hexc("c46a42" if k != 1 else "4f7fb0"), spec=0.3))
        for j in range(9):
            it.append(dict(mesh=C["leaf"], m=M(T(px, 0.33 * s, pz), RY(j * 2.4 + k), RX(-0.3 - 0.07 * (j % 3) + 0.04 * math.sin(t * 1.2 + j)), S(0.8 * s, 0.9 * s, 1)),
                           col=A.hexc("4f9a5a" if j % 2 else "3f8a4e"), two=True, spec=0.4))
        it.append(R.blob(C, TEX, px, pz, 0.6 * s, 0.6 * s, 0.4))
    # sack of kasgot leaning on wall
    it.append(dict(mesh=G["sack"], m=M(T(0.45, 0, -1.45), S(1.1, 1.0, 0.9)), col=A.hexc("d8c39a"), spec=0.1))
    it.append(R.blob(C, TEX, 0.45, -1.45, 0.5, 0.4, 0.4))
    it += list(extras)
    return it


# ------------------------------------------------------------------ Pak Kantong
def blink(t):
    k = (t * 0.31) % 1.0
    return math.sin(math.pi * k / 0.05) if k < 0.05 else 0.0


def walk(pose, t, keys):
    p = kf(t, keys)
    v = np.linalg.norm(kf(t + 0.03, keys) - kf(t - 0.03, keys)) / 0.06
    pose["pos"] = (p[0], p[1])
    if v > 0.05:
        ph = t * 9.0
        pose["hop"] = 0.035 * abs(math.sin(ph)) * min(1, v / 0.4)
        pose["step"] = 0.03 * max(0, math.sin(ph)) * min(1, v / 0.4)
        pose["tilt"] = 0.05 * math.sin(ph) * min(1, v / 0.4)


def c0(i):
    return C0[i]


def c1(i):
    return C1[i]


SPOT_SALE = (0.62, -1.25); SPOT_CHICK = (1.3, -0.72); SPOT_CAGE = (-0.85, -1.25); SPOT_POT = (-1.05, -0.35); SPOT_TALK = (0.1, -0.25)


def path_keys():
    """walking path (time, (x,z)) built from sentence times."""
    k = [(0.0, PK_HOME), (c1(0), PK_HOME), (c0(1) + 0.3, SPOT_TALK), (c1(2), SPOT_TALK), (c0(3) + 0.6, PK_HOME),
         (c0(4) - 0.1, PK_HOME), (c0(4) + 0.6, SPOT_SALE), (c1(4) - 0.1, SPOT_SALE), (c0(5) + 0.5, SPOT_CHICK), (c1(5), SPOT_CHICK),
         (c0(6) + 0.8, SPOT_CAGE), (c1(6), SPOT_CAGE), (c0(7) + 0.6, PK_HOME), (c1(7) + 0.2, PK_HOME), (c0(8) + 0.9, SPOT_POT), (c1(8), SPOT_POT),
         (c0(9) + 0.6, SPOT_TALK), (c1(9), SPOT_TALK), (c0(10) + 0.8, PK_HOME), (c1(11), PK_HOME), (c0(12) + 0.6, SPOT_TALK), (END, SPOT_TALK)]
    return k


def yaw_to(pos, target):
    return math.atan2(target[0] - pos[0], target[2] - pos[1])


def scoop_pos(t):
    """where the trowel/scoop is (for S4-S6, S8)."""
    return None


def pk_pose(t, cam_eye):
    pose = dict(t=t, blink=blink(t), look="cam", mouth=0.12, brows=0.0)
    if talking(t):
        pose["mouth"] = min(1.0, 0.1 + 1.1 * env_at(t)); pose["squash"] = 0.012 * math.sin(t * 5.3)
    else:
        pose["squash"] = 0.008 * math.sin(t * 2.2)
    walk(pose, t, path_keys())
    pos = pose["pos"]
    tray_c = TRAY + np.array([0, BED_Y, 0])
    sl = PKC.shoulder(pose, 1); sr = PKC.shoulder(pose, -1)
    tool = None
    if t < c0(1):                                                 # S0: pour scraps from bucket, then watch
        pose["yaw"] = 0.0
        tilt = ease_io((t - 0.3) / 0.9) * (1 - ease_io((t - 2.6) / 0.6))
        bm = M(T(TRAY[0] + 0.48, TOPY - 0.02, TRAY[2] - 0.05), RZ(1.5 * tilt))
        if t < 3.3:
            tool = ("bucket_hand", bm)
            pose["handL"] = pt(bm, (0.0, 0.2, -0.17)); pose["handR"] = pt(bm, (0.17, 0.05, 0.0))
        pose["look"] = tray_c
        pose["lean"] = 0.08 * tilt
        if t > 3.3:
            pose["look"] = tray_c if t < c1(0) - 0.6 else "cam"
            pose["brows"] = 0.7 * win(t, 3.5, c1(0) + 0.5)
    elif t < c0(3):                                               # S1-S2: explain to camera
        pose["yaw"] = float(kf(t, [(c0(1), 0.0), (c0(1) + 0.6, -0.25)]))
        pose["brows"] = 0.5
        pose["handR"] = kf(t, [(c0(1) + 0.3, sr + [-0.2, -0.3, 0.2]), (c0(1) + 0.8, sr + [-0.35, 0.05, 0.25]), (c1(1), sr + [-0.35, 0.05, 0.25]),
                               (c0(2) + 0.3, sr + [-0.15, -0.35, 0.2])])
        if t > c0(2) + 0.2:
            pose["handL"] = sl + np.array([0.28, 0.15 + 0.03 * math.sin(t * 4), 0.25]) * ease((t - c0(2) - 0.2) / 0.4)
    elif t < c0(4):                                               # S3: three fingers / back to tray
        pose["yaw"] = float(kf(t, [(c0(3), -0.2), (c0(3) + 0.6, 0.0)]))
        pose["handL"] = sl + np.array([0.2, 0.5, 0.2]) * ease((t - c0(3)) / 0.3)
        pose["brows"] = 0.6
    elif t < c0(5):                                               # S4: scoop from tray to sale bucket
        u = (t - c0(4)) / max(0.5, c1(4) - c0(4))
        pose["yaw"] = float(kf(t, [(c0(4), 0.0), (c0(4) + 0.6, yaw_to(pos, SALE))]))
        a = tray_c + np.array([0.25, 0.04, 0.0]); b = SALE + np.array([0, 0.42, 0])
        hp = kf(t, [(c0(4), a), (c0(4) + 0.5, a + [0, 0.12, 0]), (c1(4) - 0.4, b), (c1(4), b + [0, -0.05, 0])])
        pose["handL"] = hp; tool = ("trowel", hp, 1.0 if t < c1(4) - 0.3 else 0.0)
        pose["look"] = b if u > 0.4 else a
    elif t < c0(6):                                               # S5: feed chickens
        pose["yaw"] = float(kf(t, [(c0(5), 0.6), (c0(5) + 0.5, yaw_to(pos, CHICK[0]))]))
        th = kf(t, [(c0(5) + 0.4, sl + [0.15, -0.1, 0.35]), (c0(5) + 0.9, sl + [0.2, 0.35, 0.45]), (c0(5) + 1.2, sl + [0.25, 0.1, 0.6])])
        pose["handL"] = th; tool = ("trowel", th, 1.0 if t < c0(5) + 1.0 else 0.0)
        pose["look"] = CHICK[0] + [0, 0.2, 0]; pose["lean"] = 0.15 * win(t, c0(5) + 0.7, c1(5))
    elif t < c0(7):                                               # S6: into breeding cage
        pose["yaw"] = float(kf(t, [(c0(6), 1.0), (c0(6) + 0.8, yaw_to(pos, CAGE))]))
        hp = kf(t, [(c0(6) + 0.8, sl + [0.2, -0.1, 0.3]), (c0(6) + 1.4, CAGE + [0.0, 0.75, 0.05]), (c1(6), CAGE + [0.0, 0.7, 0.05])])
        pose["handL"] = hp; tool = ("trowel", hp, 1.0 if t < c0(6) + 1.6 else 0.0)
        pose["look"] = CAGE + [0, 0.5, 0]
    elif t < c0(8):                                               # S7: sieve over tray
        pose["yaw"] = 0.0
        sh = 0.03 * math.sin(t * 22) * win(t, c0(7) + 0.6, c1(7) + 0.2)
        sv = tray_c + np.array([sh, 0.09, 0.08])
        pose["handL"] = sv + [0.17, 0, 0]; pose["handR"] = sv + [-0.17, 0, 0]
        tool = ("sieve", sv); pose["look"] = sv; pose["lean"] = 0.2
    elif t < c0(9):                                               # S8: pour kasgot into plant pot
        pose["yaw"] = float(kf(t, [(c0(8), 0.0), (c0(8) + 0.9, yaw_to(pos, POT))]))
        hp = kf(t, [(c0(8) + 0.8, sl + [0.2, -0.1, 0.3]), (c0(8) + 1.3, POT + [0.05, 0.6, 0.05]), (c1(8), POT + [0.05, 0.55, 0.05])])
        pose["handL"] = hp; tool = ("trowel_k", hp, 1.0 if t < c0(8) + 2.0 else 0.0)
        pose["look"] = POT + [0, 0.35, 0]; pose["lean"] = 0.15 * win(t, c0(8) + 1.0, c1(8))
    else:                                                         # S9-S14: talk to camera, A/B, follow
        pose["yaw"] = float(kf(t, [(c0(9), 0.4), (c0(9) + 0.7, 0.0)]))
        pose["brows"] = 0.5
        if t < c0(10):
            pose["handR"] = sr + np.array([-0.3, 0.3 + 0.03 * math.sin(t * 5), 0.25]) * ease((t - c0(9) - 0.5) / 0.4)
        elif t < c0(12):
            pose["yaw"] = 0.0
            if t > c0(10) + 0.8:
                pose["look"] = tray_c if t < c0(11) + 0.6 else "cam"
                pose["lean"] = 0.18 * win(t, c0(10) + 0.8, c0(11) + 0.8, 0.4)
                pose["handL"] = kf(t, [(c0(10) + 0.8, sl + [0.2, -0.2, 0.3]), (c0(10) + 1.2, tray_c + [0.15, 0.06, 0.05])]) + np.array([0.02 * math.sin(t * 7), 0, 0])
            pose["tilt"] = 0.05 * math.sin(t * 1.5)
        elif t < c0(14):
            hold = c0(12) + 0.4 < t < c0(12) + 2.4
            pose["handL"] = kf(t, [(c0(12), sl + [0.2, -0.2, 0.3]), (c0(12) + 0.5, sl + [-0.18, -0.02, 0.5]), (c0(12) + 2.2, sl + [-0.18, -0.02, 0.5]), (c0(12) + 2.6, sl + [0.15, -0.3, 0.2])])
            if hold:
                tool = ("maggot_hand", pose["handL"])
                pose["look"] = np.asarray(pose["handL"]) if t < c0(12) + 1.4 else "cam"
            pose["handR"] = kf(t, [(c0(12) + 2.2, sr + [-0.15, -0.3, 0.2]), (c0(12) + 2.6, sr + [-0.3, 0.35, 0.3]), (c1(12), sr + [-0.3, 0.35, 0.3])]) + \
                np.array([0.06 * math.sin((t - c0(12)) * 14) * win(t, c0(12) + 2.6, c1(12)), 0, 0])
            pose["brows"] = 0.9
        else:
            pose["handR"] = sr + np.array([-0.25 + 0.12 * math.sin((t - c0(14)) * 10), 0.5, 0.15])
            pose["hop"] = 0.03 * abs(math.sin((t - c0(14)) * 6)) * win(t, c0(14) + 0.2, END)
    return pose, tool


# ------------------------------------------------------------------ camera
def camera(t):
    ov = os.environ.get("KK_KAMERA")   # "ex,ey,ez,tx,ty,tz,fov" untuk frame sampul
    if ov:
        v = [float(x) for x in ov.split(",")]
        return dict(eye=tuple(v[:3]), tgt=tuple(v[3:6]), fov=v[6])
    HIGH = (0.1, 2.25, 2.05, -0.05, 0.5, -0.72, 40)
    TALKC = (0.3, 1.4, 3.4, 0.05, 0.72, -0.4, 38)
    WIDE = (0.25, 1.65, 4.1, -0.05, 0.6, -0.65, 40)
    keys = [(0.0, HIGH), (c1(0) - 0.4, (0.08, 2.2, 2.1, -0.05, 0.52, -0.72, 40)),
            (c0(1) + 0.5, TALKC), (c1(2), (0.28, 1.38, 3.2, 0.06, 0.74, -0.35, 38)),
            (c0(3) + 0.5, WIDE), (c0(4) + 0.6, (0.75, 1.5, 2.9, 0.55, 0.55, -0.85, 40)), (c1(4), (0.75, 1.5, 2.85, 0.58, 0.55, -0.85, 40)),
            (c0(5) + 0.6, (0.85, 1.35, 3.1, 1.18, 0.45, -0.25, 40)), (c1(5), (0.85, 1.33, 3.0, 1.18, 0.45, -0.25, 40)),
            (c0(6) + 0.9, (-0.6, 1.5, 2.7, -1.0, 0.6, -0.8, 40)), (c1(6), (-0.6, 1.48, 2.6, -1.0, 0.6, -0.8, 40)),
            (c0(7) + 0.5, HIGH), (c1(7), (0.08, 2.2, 2.1, -0.05, 0.52, -0.72, 40)),
            (c0(8) + 0.9, (-0.2, 1.6, 3.2, -1.25, 0.5, -0.1, 40)), (c1(8), (-0.22, 1.58, 3.1, -1.25, 0.5, -0.1, 40)),
            (c0(9) + 0.8, (0.2, 1.75, 4.3, 0.0, 0.55, -0.4, 42)), (c1(9), (0.22, 1.7, 4.1, 0.02, 0.56, -0.4, 42)),
            (c0(10) + 0.9, (0.1, 1.85, 2.6, -0.05, 0.56, -0.8, 40)), (c1(11), (0.06, 1.82, 2.5, -0.05, 0.56, -0.8, 40)),
            (c0(12) + 0.6, (0.25, 1.35, 2.9, 0.08, 0.8, -0.3, 38)), (END, (0.22, 1.35, 3.1, 0.08, 0.78, -0.3, 38))]
    v = kf(t, keys)
    dr = np.array([0.012 * math.sin(t * 0.37), 0.008 * math.sin(t * 0.53 + 1), 0.0])
    return dict(eye=tuple(v[:3] + dr), tgt=tuple(v[3:6] + dr * 0.5), fov=float(v[6]))


ENV_YARD = dict(key_dir=(0.45, -0.7, -0.45), key_col=(1.7, 1.48, 1.18), sky=(0.68, 0.74, 0.82), gnd=(0.5, 0.38, 0.3))


def scraps_remain(t):
    # poured at 0.8-2.0 (grows in), eaten time-lapse 2.6..c1(0); later fresh small pile
    if t < 0.8:
        return 0.0
    if t < 2.2:
        return ease((t - 0.8) / 1.4)
    if t < c1(0) + 0.2:
        return 1.0 - 0.8 * ease_io((t - 2.6) / max(0.5, c1(0) - 2.8))
    return 0.2


def frame3d(t):
    cam = camera(t)
    ex = []
    # tray + bed + maggots + scraps
    ex.append(dict(mesh=G["tray"], m=M(T(*TRAY)), spec=0.3, shin=30))
    ex.append(dict(mesh=G["bed"], m=M(T(TRAY[0], BED_Y, TRAY[2]), RX(-math.pi / 2)), spec=0.15))
    ex.append(R.blob(C, TEX, TRAY[0], TRAY[2], 1.3, 0.9, 0.5))
    mm = maggot_mesh(t, 1.0 if t < c0(7) else 0.55)
    ex.append(dict(mesh=mm, m=M(T(TRAY[0], BED_Y, TRAY[2])), spec=0.9, shin=80, rim=0.35))
    ex += scraps_items(t, scraps_remain(t))
    # sale bucket (polyfork or code) with maggots inside after S4
    if "sale" in PF:
        ex.append(dict(mesh=PF["sale"], m=M(T(*SALE), RY(0.4)), spec=0.3))
    else:
        ex.append(dict(mesh=G["bucket"], m=M(T(*SALE), S(1.3)), col=A.hexc("e8b84a"), spec=0.7, shin=60))
        ex.append(dict(mesh=G["handle"], m=M(T(SALE[0], 0.35, SALE[2]), RZ(math.pi / 2), RY(math.pi / 2), S(1.25)), col=(0.75, 0.75, 0.78, 1), spec=1.0))
    ex.append(R.blob(C, TEX, SALE[0], SALE[2], 0.5, 0.5, 0.45))
    # chickens
    for k, cp in enumerate(CHICK):
        ex += chicken_items(t, cp, k, peck_on=True)
    # cage with flies
    if "cage" in PF:
        ex.append(dict(mesh=PF["cage"], m=M(T(*CAGE), RY(0.3)), spec=0.3))
    else:
        ex.append(dict(mesh=G["cageframe"], m=M(T(*CAGE), RY(0.3)), spec=0.3))
        ex.append(dict(mesh=G["cagenet"], m=M(T(*CAGE), RY(0.3)), col=(1, 1, 1, 0.22), blend=True, spec=0.2, two=True))
    ex.append(R.blob(C, TEX, CAGE[0], CAGE[2], 0.8, 0.7, 0.4))
    for k in range(4):
        ex += fly_items(t, CAGE + np.array([0, 0.35 + 0.08 * k, 0]), k, 0.16)
    # flies over tray in S1
    if c0(1) - 0.3 < t < c1(2):
        for k in range(2):
            ex += fly_items(t, TRAY + np.array([0, 0.75 + 0.1 * k, 0]), k + 5, 0.3)
    # plant
    grow = ease((t - (c0(8) + 1.6)) / 2.5) if t > c0(8) else 0.0
    ex += plant_items(t, 0.35 + 0.65 * grow)
    # Pak Kantong + tools
    pose, tool = pk_pose(t, cam["eye"])
    ex += PKC.items(pose, cam["eye"])
    px, pz = pose["pos"]
    ex.append(R.blob(C, TEX, px, pz + 0.02, 0.85 - pose.get("hop", 0) * 3, 0.6, 0.5))
    parts = []
    if tool:
        if tool[0] == "bucket_hand":
            bm = tool[1]
            ex.append(dict(mesh=G["bucket"], m=bm, col=A.hexc("4f97d4"), spec=0.7, shin=60))
            if 0.7 < t < 2.4:
                o = pt(bm, (-0.17, 0.26, 0.0))
                r = np.random.default_rng(int(t * 20)); q = 26
                kk = r.uniform(0, 1, q)
                pos = o + np.c_[r.normal(0, 0.05, q), -kk * 0.3, r.normal(0, 0.05, q)]
                col = np.where(r.random(q)[:, None] > 0.3, [[0.35, 0.65, 0.3, 1]], [[0.95, 0.62, 0.2, 1]])
                parts.append((pos, col, r.uniform(0.02, 0.04, q), False, False))
        elif tool[0] in ("trowel", "trowel_k"):
            hp = tool[1]
            ex.append(dict(mesh=G["trowel"], m=M(T(*hp), RZ(0.9), RX(0.4), T(0, -0.06, 0)), spec=0.6, shin=60))
            if tool[2] > 0:
                tip = pt(M(T(*hp), RZ(0.9), RX(0.4), T(0, -0.06, 0)), (0, 0.17, 0.02))
                r = np.random.default_rng(5); q = 14
                if tool[0] == "trowel":
                    parts.append((tip + r.normal(0, 0.015, (q, 3)), np.tile([0.93, 0.85, 0.66, 1], (q, 1)), r.uniform(0.012, 0.02, q), False, False))
                else:
                    parts.append((tip + r.normal(0, 0.015, (q, 3)), np.tile([0.22, 0.15, 0.1, 1], (q, 1)), r.uniform(0.012, 0.02, q), False, False))
        elif tool[0] == "maggot_hand":
            hp = np.asarray(tool[1])
            wig = 0.25 * math.sin(t * 9)
            mg = E.Mesh(G["maggot_unit"].xf(M(T(*(hp + [0, 0.1, 0.05])), RY(0.6 + wig), S(0.13, 0.05, 0.055)), (0.93, 0.85, 0.66, 1)), dynamic=True)
            ex.append(dict(mesh=mg, m=np.eye(4), spec=0.9, shin=80, rim=0.35)); TMP.append(mg)
        elif tool[0] == "sieve":
            sv = tool[1]
            ex.append(dict(mesh=G["sieve"], m=M(T(*sv)), spec=0.3))
            ex.append(dict(mesh=G["sievenet"], m=M(T(*sv)), col=(0.25, 0.18, 0.12, 0.7), blend=True, spec=0.1))
            r = np.random.default_rng(int(t * 30)); q = 40; kk = r.uniform(0, 1, q)
            pos = sv + np.c_[r.normal(0, 0.07, q), -0.06 - kk * (sv[1] - BED_Y - 0.06), r.normal(0, 0.07, q)]
            parts.append((pos, np.tile([0.22, 0.15, 0.1, 0.95], (q, 1)), r.uniform(0.008, 0.016, q), False, False))
    # kasgot heap in pot after pouring
    if t > c0(8) + 1.4:
        ex.append(dict(mesh=G["kasgot"], m=M(T(POT[0], 0.31, POT[2]), S(0.13 * ease((t - c0(8) - 1.4) / 0.8) + 1e-4, 0.06, 0.13)), col=(0.22, 0.15, 0.1, 1), spec=0.1))
    # thrown maggots to chickens (S5)
    if c0(5) + 1.0 < t < c0(5) + 1.6:
        u = (t - c0(5) - 1.0) / 0.6; r = np.random.default_rng(9); q = 16
        a = np.array([pose["pos"][0], 0.9, pose["pos"][1]]); b = CHICK[0] + [0, 0.02, 0]
        pos = a * (1 - u) + b * u + np.c_[r.normal(0, 0.05, q), 0.3 * math.sin(math.pi * u) * np.ones(q), r.normal(0, 0.05, q)]
        parts.append((pos, np.tile([0.93, 0.85, 0.66, 1], (q, 1)), r.uniform(0.015, 0.025, q), False, False))
    items = yard_items(t, ex)
    parts.append((*R.motes(t, n=70, box=((-1.5, 0.2, -1.6), (1.6, 2.4, 1.0)), seed=8), False, True))
    img = RD.frame(cam, items, parts, dict(ENV_YARD, time=t), bg=(0.85, 0.9, 0.95))
    mm.free()
    while TMP:
        TMP.pop().free()
    return img


# ------------------------------------------------------------------ 2D overlay
FONTS = os.environ.get("KK_FONTS", "/usr/share/fonts/opentype/inter/")
def _f(n, s): return ImageFont.truetype(FONTS + n, s)
F_CAP = _f("Inter-ExtraBold.otf", 60); F_PILL = _f("Inter-Black.otf", 36); F_TAG = _f("Inter-Black.otf", 50)
F_BIG = _f("InterDisplay-Black.otf", 118); F_SM = _f("Inter-ExtraBold.otf", 36)
YELLOW = (255, 214, 64)
HL = {"satu", "kilo", "maggot", "lima", "sepuluh", "sampah", "tentara", "hitam,", "belatung", "detik.", "tiga", "cara.", "dijual", "segar.",
      "pakan", "ternak.", "indukan", "kasgot,", "pupuk", "uang,", "pupuk.", "peternak.", "beda", "komen.", "kantong", "kiri"}


def chunks():
    out = []
    for a, b, (_, s) in [(x, y, z) for x, y, z in zip(C0, C1, TEKS)]:
        words = s.split(); groups, cur = [], []
        for w in words:
            cur.append(w)
            if len(cur) >= 3 or w.endswith((",", ".", "?", ":")):
                groups.append(cur); cur = []
        if cur:
            groups.append(cur)
        n = sum(len(" ".join(g)) + 3 for g in groups); tt = a
        for g in groups:
            d = (b - a) * (len(" ".join(g)) + 3) / n
            out.append((tt, tt + d, g)); tt += d
    return out


CAPS = None


def tag(d, x, y, text, col=(226, 72, 58), fg=(255, 255, 255), f=None, a=1.0):
    f = f or F_TAG
    if a <= 0.01:
        return
    l, tp, r, b = f.getbbox(text)
    w, h = r - l + 56, b - tp + 36
    s = 0.85 + 0.15 * a; w2, h2 = w * s, h * s
    d.rounded_rectangle([x - w2 / 2, y - h2 / 2 + 8, x + w2 / 2, y + h2 / 2 + 8], radius=26, fill=(60, 30, 20, int(120 * a)))
    d.rounded_rectangle([x - w2 / 2, y - h2 / 2, x + w2 / 2, y + h2 / 2], radius=26, fill=col + (int(255 * a),), outline=(74, 40, 30, int(255 * a)), width=4)
    d.text((x, y), text, font=f, fill=fg + (int(255 * a),), anchor="mm")


def fio(t, a, b, d=0.3):
    if t < a or t > b:
        return 0.0
    return ease(min((t - a) / d, (b - t) / d, 1.0))


RED = (226, 72, 58); BRN = (60, 30, 20); WHT = (255, 255, 255); GRN = (70, 160, 90)


def overlay(lay, t):
    d = ImageDraw.Draw(lay)
    if os.environ.get("KK_TANPA_TEKS"):
        return
    d.rounded_rectangle([60, 150, 400, 222], radius=36, fill=RED + (255,))
    d.text((230, 187), "KANTONG KIRI", font=F_PILL, fill=WHT, anchor="mm")
    Y = 340
    # hook: 1 KG vs 10 KG counter
    a = fio(t, 0.1, c1(0) + 0.3)
    if a > 0:
        tag(d, W / 2 - 230, Y, "1 KG MAGGOT", RED, a=a)
        kg = 5 + 5 * ease((t - 0.6) / 1.6)
        tag(d, W / 2 + 230, Y, f"{int(round(kg))} KG SAMPAH", YELLOW, BRN, a=fio(t, 0.6, c1(0) + 0.3))
        tag(d, W / 2 + 230, Y + 95, "SEHARI", WHT, BRN, f=F_SM, a=fio(t, 1.4, c1(0) + 0.3))
        if t > 2.6:   # time-lapse clock
            al = fio(t, 2.6, c1(0) + 0.2)
            cx, cy, r = 170, 700, 70
            d.ellipse([cx - r - 8, cy - r - 8, cx + r + 8, cy + r + 8], fill=(74, 40, 30, int(220 * al)))
            d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 250, 236, int(255 * al)))
            ang = (t - 2.6) * 6.0
            d.line([(cx, cy), (cx + 0.75 * r * math.sin(ang), cy - 0.75 * r * math.cos(ang))], fill=RED + (int(255 * al),), width=8)
            d.line([(cx, cy), (cx + 0.5 * r * math.sin(ang / 12), cy - 0.5 * r * math.cos(ang / 12))], fill=BRN + (int(255 * al),), width=10)
    tag(d, W / 2, Y, "LARVA LALAT TENTARA HITAM", RED, f=F_SM, a=fio(t, c0(1) + 0.1, c1(1) + 0.2))
    tag(d, W / 2, Y + 100, "BUKAN BELATUNG", WHT, BRN, f=F_SM, a=fio(t, c0(1) + 1.6, c1(1) + 0.2))
    tag(d, W / 2, Y, "SUMBER: DETIK", WHT, BRN, f=F_SM, a=fio(t, c0(2) + 0.1, c1(2) + 0.2))
    tag(d, W / 2, Y + 90, "SWARA HIJAU FARM, KLENDER", YELLOW, BRN, f=F_SM, a=fio(t, c0(2) + 0.8, c1(2) + 0.2))
    tag(d, W / 2, Y, "3 CARA", YELLOW, BRN, a=fio(t, c0(3) + 0.1, c1(6) + 0.2))
    for k, (txt, si) in enumerate((("1. JUAL", 4), ("2. PAKAN", 5), ("3. INDUKAN", 6))):
        tag(d, W / 2 - 320 + 320 * k, Y + 100, txt, WHT, BRN, f=F_SM, a=fio(t, c0(si), c1(6) + 0.2))
    tag(d, W / 2, Y, "KASGOT = PUPUK", (140, 90, 50), a=fio(t, c0(8) + 0.2, c1(8) + 0.2))
    tag(d, W / 2, Y + 100, "bekas maggot", WHT, BRN, f=F_SM, a=fio(t, c0(8) + 0.6, c1(8) + 0.2))
    for k, (txt, col) in enumerate((("PAKAN", YELLOW), ("UANG", GRN), ("PUPUK", (190, 120, 70)))):
        tag(d, W / 2 - 300 + 300 * k, Y + 20, txt, col, BRN if k == 0 else WHT, a=fio(t, c0(9) + 1.4 + 0.4 * k, c1(9) + 0.2))
    tag(d, W / 2, Y, "PENGALAMAN 1 PETERNAK", RED, f=F_SM, a=fio(t, c0(10) + 0.1, c1(11) + 0.2))
    tag(d, W / 2, Y + 90, "hasil bisa beda", WHT, BRN, f=F_SM, a=fio(t, c0(11) + 0.1, c1(11) + 0.2))
    ab = fio(t, c0(12), c1(13) + 1.0)
    if ab > 0:
        tag(d, W / 2 - 250, Y, "A", RED, a=ab); tag(d, W / 2 + 250, Y, "B", RED, a=ab)
        tag(d, W / 2 - 250, Y + 100, "BERANI PEGANG", WHT, BRN, f=F_SM, a=ab)
        tag(d, W / 2 + 250, Y + 100, "LIHAT DARI JAUH", WHT, BRN, f=F_SM, a=ab)
        tag(d, W / 2, Y + 50, "VS", YELLOW, BRN, f=F_SM, a=ab)
    if t > c1(13) + 1.0:
        p = ease((t - c1(13) - 1.0) / 0.4)
        tag(d, W / 2, Y - 30, "FOLLOW", YELLOW, BRN, f=F_BIG, a=p)
        tag(d, W / 2, Y + 150, "KANTONG KIRI", RED, a=ease((t - c1(13) - 1.2) / 0.4))
    for a_, b_, g in CAPS:
        if a_ <= t < b_:
            ws = [F_CAP.getlength(w + " ") for w in g]
            x = W / 2 - sum(ws) / 2
            p = ease((t - a_) / 0.12); y = 1560 + 10 * (1 - p)
            for w, wl in zip(g, ws):
                col = YELLOW if w.lower() in HL else WHT
                d.text((x, y), w, font=F_CAP, fill=col + (int(255 * p),), anchor="lm", stroke_width=8, stroke_fill=(30, 20, 16, int(255 * p)))
                x += wl
            break


VIG = None


def finish(img, t):
    global VIG
    if VIG is None:
        y, x = np.mgrid[0:H, 0:W]
        r = np.sqrt(((x - W / 2) / (W * 0.75)) ** 2 + ((y - H * 0.45) / (H * 0.7)) ** 2)
        VIG = (1 - 0.28 * np.clip(r - 0.35, 0, 1) ** 1.5)[..., None].astype(np.float32)
    f = img.astype(np.float32) * VIG
    im = Image.fromarray(f.clip(0, 255).astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    overlay(lay, t)
    im.alpha_composite(lay)
    return np.asarray(im.convert("RGB"))


def setup():
    global PKC, C, TEX, RD, ENV, CAPS
    timing()
    TEX = A.textures(); C = A.build_common(); R.build_set_meshes(C)
    PKC = A.PK(TEX)
    G.update(build_props())
    load_polyfork()
    RD = E.Renderer(W, H, 4)
    ENV = load_env()
    CAPS = chunks()


def frame(t):
    return finish(frame3d(t), t)


def render(outdir, i0=0, i1=None, seg=120):
    os.makedirs(outdir, exist_ok=True)
    nf = int(round(END * FPS)); i1 = nf if i1 is None else i1
    t0 = time.time()
    for s in range(i0, i1, seg):
        e = min(i1, s + seg)
        out = f"{outdir}/seg_{s:06d}.mp4"
        if os.path.exists(out) and os.path.exists(out + ".ok"):
            continue
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        for i in range(s, e):
            p.stdin.write(frame(i / FPS).tobytes())
        p.stdin.close(); p.wait()
        open(out + ".ok", "w").write("1")
        print(f"seg {s}-{e} ok  {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    setup()
    cmd = sys.argv[1]
    if cmd == "frame":
        Image.fromarray(frame(float(sys.argv[2]))).save(sys.argv[3])
    elif cmd == "info":
        for (a, b, tx) in SENT:
            print(f"{a:6.2f} {b:6.2f} {tx[0][:60]}")
        print("END", END)
    elif cmd == "sheet":
        ts = [float(x) for x in sys.argv[3:]]
        th = [Image.fromarray(frame(t)).resize((270, 480), Image.LANCZOS) for t in ts]
        cols = min(8, len(th)); rows = (len(th) + cols - 1) // cols
        sh = Image.new("RGB", (cols * 270, rows * 480), (20, 20, 20))
        dd = ImageDraw.Draw(sh)
        for k, im in enumerate(th):
            sh.paste(im, ((k % cols) * 270, (k // cols) * 480))
            dd.text(((k % cols) * 270 + 8, (k // cols) * 480 + 455), f"{ts[k]:.1f}s", fill=(255, 255, 0), font=_f("Inter-Bold.otf", 20))
        sh.save(sys.argv[2], quality=88)
    elif cmd == "render":
        a = int(sys.argv[3]) if len(sys.argv) > 3 else 0
        b = int(sys.argv[4]) if len(sys.argv) > 4 else None
        render(sys.argv[2], a, b)
