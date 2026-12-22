"""Set ruang tamu dan teras + partikel."""
import math
import numpy as np
import eng as E
from eng import T, S, RX, RY, RZ, M
from aset import hexc

WALL_Z = -1.7


def blob(C, tex, x, z, sx, sz, a=0.45, y=0.003):
    return dict(mesh=C["blob"], m=M(T(x, y, z), S(sx, 1, sz)), col=(0.16, 0.1, 0.07, a), tex=tex["blob"], blend=True, unlit=True, bias=-50)


def room_items(C, tex, t, wind=0.0, extras=()):
    it = []
    # floor
    it.append(dict(mesh=C["plane"], m=M(T(0, 0, 0), RX(-math.pi / 2), S(9, 9, 1)), tex=tex["wood"], spec=0.25, shin=30, uvs=None))
    it[-1]["mesh"] = C["floor"]
    # rug
    it.append(dict(mesh=C["flat"], m=M(T(-0.15, 0.004, 0.35), RX(-math.pi / 2), S(2.4, 1.6, 1)), tex=tex["rug"], spec=0.05, rim=0.05, off=1, blend=True, bias=-60))
    # back wall (mint) + wainscot + skirting + crown
    it.append(dict(mesh=C["plane"], m=M(T(0, 2.2, WALL_Z), S(10, 4.4, 1)), col=hexc("b9d8c4"), spec=0.05, rim=0.0))
    it.append(dict(mesh=C["box"], m=M(T(0, 0.45, WALL_Z + 0.02), S(5, 0.45, 0.02)), col=hexc("8a5a3c"), spec=0.3, shin=30))
    it.append(dict(mesh=C["box"], m=M(T(0, 0.92, WALL_Z + 0.04), S(5, 0.03, 0.04)), col=hexc("6e4428"), spec=0.3))
    for k in range(-6, 7):
        it.append(dict(mesh=C["box"], m=M(T(k * 0.42, 0.45, WALL_Z + 0.045), S(0.17, 0.36, 0.006)), col=hexc("9a6a48"), spec=0.3))
    it.append(dict(mesh=C["box"], m=M(T(0, 3.25, WALL_Z + 0.04), S(5, 0.05, 0.05)), col=hexc("f2ead8"), spec=0.1))
    # window (left of centre)
    wx, wy, ww, wh = -0.85, 1.85, 0.95, 1.25
    it.append(dict(mesh=C["plane"], m=M(T(wx, wy, WALL_Z + 0.01), S(ww, wh, 1)), tex=tex["sky"], unlit=True, emis=(0.05, 0.05, 0.04)))
    for (x, y, sx, sy) in ((wx, wy + wh / 2, ww / 2 + 0.06, 0.05), (wx, wy - wh / 2, ww / 2 + 0.1, 0.06), (wx - ww / 2, wy, 0.05, wh / 2 + 0.05),
                           (wx + ww / 2, wy, 0.05, wh / 2 + 0.05), (wx, wy, 0.025, wh / 2), (wx, wy + 0.15, ww / 2, 0.025)):
        it.append(dict(mesh=C["box"], m=M(T(x, y, WALL_Z + 0.05), S(sx, sy, 0.05)), col=hexc("fbf6ea"), spec=0.3))
    # curtain rod + curtains (wave)
    it.append(dict(mesh=C["cyl"], m=M(T(wx - 0.75, wy + wh / 2 + 0.16, WALL_Z + 0.16), RZ(-math.pi / 2), S(0.018, 1.5, 0.018)), col=hexc("7a4a2c"), spec=0.6))
    for sx in (-1, 1):
        cm = M(T(wx + sx * (ww / 2 + 0.05), wy - 0.12, WALL_Z + 0.15), S(0.42, wh + 0.5, 1))
        it.append(dict(mesh=C["curtain"], m=cm, col=(0.98, 0.95, 0.86, 0.88), wave=0.03 + 0.09 * wind, two=True, blend=True, spec=0.05, rim=0.1))
    # sunbeam from window to floor (additive)
    bm = M(T(wx + 0.55, 1.05, -0.45), RY(0.35), RX(-0.62), RZ(-0.25), S(0.95, 2.6, 1))
    it.append(dict(mesh=C["beam"], m=bm, tex=tex["beam"], unlit=True, blend=True, add=True, alpha=0.22, two=True, bias=-10))
    # clock (right upper)
    cx, cy = 0.95, 2.55
    it.append(dict(mesh=C["cyl"], m=M(T(cx, cy, WALL_Z + 0.02), RX(math.pi / 2), S(0.22, 0.05, 0.22)), col=hexc("8a5a3c"), spec=0.4))
    it.append(dict(mesh=C["plane"], m=M(T(cx, cy, WALL_Z + 0.075), S(0.38, 0.38, 1)), tex=tex["clock"], blend=True, spec=0.2))
    sec = t * 2 * math.pi / 60; mn = (t / 60 + 0.15) * 2 * math.pi / 60 * 60 / 6
    for ang, L, w in ((-(mn + 1.3), 0.12, 0.009), (-(mn * 12 + 0.4), 0.15, 0.006), (-sec * 6, 0.16, 0.003)):
        it.append(dict(mesh=C["box"], m=M(T(cx, cy, WALL_Z + 0.09), RZ(ang), T(0, L / 2, 0), S(w, L / 2, 0.004)), col=hexc("2a1e18")))
    # poster + picture frame
    it.append(dict(mesh=C["box"], m=M(T(0.55, 1.75, WALL_Z + 0.02), S(0.27, 0.35, 0.015)), col=hexc("6e4428"), spec=0.4))
    it.append(dict(mesh=C["plane"], m=M(T(0.55, 1.75, WALL_Z + 0.04), S(0.46, 0.62, 1)), tex=tex["poster"], spec=0.15))
    it.append(dict(mesh=C["box"], m=M(T(1.35, 1.75, WALL_Z + 0.02), S(0.33, 0.25, 0.015)), col=hexc("f6efe0"), spec=0.3))
    it.append(dict(mesh=C["plane"], m=M(T(1.35, 1.75, WALL_Z + 0.04), S(0.56, 0.42, 1)), tex=tex["pic"], spec=0.1))
    # shelf with books (left top)
    it.append(dict(mesh=C["box"], m=M(T(-1.7, 2.75, WALL_Z + 0.12), S(0.45, 0.025, 0.12)), col=hexc("8a5a3c"), spec=0.3))
    cols = ["e0483a", "27357a", "f6d23c", "5aa36b", "e89a4a", "7b5ea7"]
    for k in range(6):
        h = 0.18 + 0.04 * ((k * 7) % 3)
        it.append(dict(mesh=C["box"], m=M(T(-2.05 + k * 0.075, 2.775 + h / 2, WALL_Z + 0.12), RZ(0.05 * ((k % 3) - 1)), S(0.03, h / 2, 0.09)), col=hexc(cols[k]), spec=0.3))
    # bench under window (rattan seat)
    it.append(dict(mesh=C["box"], m=M(T(-1.45, 0.42, WALL_Z + 0.32), S(0.62, 0.05, 0.26)), col=hexc("a5683c"), spec=0.35))
    it.append(dict(mesh=C["box"], m=M(T(-1.45, 0.50, WALL_Z + 0.32), S(0.58, 0.04, 0.24)), col=hexc("e7c27a"), spec=0.1))
    for sx in (-1, 1):
        for sz in (-1, 1):
            it.append(dict(mesh=C["box"], m=M(T(-1.45 + sx * 0.55, 0.2, WALL_Z + 0.32 + sz * 0.2), S(0.03, 0.2, 0.03)), col=hexc("7a4a2c")))
    it.append(dict(mesh=C["sph"], m=M(T(-1.2, 0.62, WALL_Z + 0.3), RZ(0.3), S(0.16, 0.12, 0.08)), col=hexc("f2a24a"), spec=0.2))
    it.append(blob(C, tex, -1.45, WALL_Z + 0.34, 1.4, 0.6, 0.35))
    # side table right + tea + steam source
    tx, tz = 1.35, -0.75
    it.append(dict(mesh=C["cyl"], m=M(T(tx, 0.55, tz), S(0.3, 0.035, 0.3)), col=hexc("b07a4a"), spec=0.5, shin=40))
    it.append(dict(mesh=C["cyl"], m=M(T(tx, 0.0, tz), S(0.035, 0.55, 0.035)), col=hexc("7a4a2c"), spec=0.4))
    it.append(dict(mesh=C["cyl"], m=M(T(tx, 0.0, tz), S(0.17, 0.02, 0.17)), col=hexc("7a4a2c"), spec=0.4))
    it.append(dict(mesh=C["tea"], m=M(T(tx - 0.08, 0.585, tz + 0.06)), col=hexc("b8642a", 0.95), spec=0.6, shin=90))
    it.append(dict(mesh=C["glass"], m=M(T(tx - 0.08, 0.585, tz + 0.06), S(1.0, 0.9, 1.0)), col=(0.9, 0.95, 1.0, 0.35), blend=True, spec=1.0, shin=120, rim=0.4))
    it.append(dict(mesh=C["cyl"], m=M(T(tx + 0.1, 0.585, tz - 0.05), S(0.1, 0.012, 0.1)), col=hexc("f2efe8"), spec=0.6))
    for k in range(3):
        it.append(dict(mesh=C["sph"], m=M(T(tx + 0.07 + 0.05 * k, 0.62, tz - 0.05 + 0.02 * (k % 2)), S(0.04, 0.025, 0.03)), col=hexc("e9a84a"), spec=0.3))
    it.append(blob(C, tex, tx, tz, 0.75, 0.75, 0.35))
    # plant (corner right back)
    px, pz = 1.75, -1.25
    it.append(dict(mesh=C["pot"], m=M(T(px, 0, pz), S(1.3)), col=hexc("c46a42"), spec=0.3))
    for k in range(11):
        a = k * 2.4; sway = 0.04 * math.sin(t * 1.3 + k) * (1 + 3 * wind)
        it.append(dict(mesh=C["leaf"], m=M(T(px, 0.34, pz), RY(a), RX(-0.35 - 0.06 * (k % 3) + sway), S(0.9 + 0.1 * (k % 2), 1.0 + 0.25 * (k % 3), 1)), col=hexc("4f9a5a" if k % 2 else "3f8a4e"), spec=0.4, two=True))
    it.append(blob(C, tex, px, pz, 0.7, 0.7, 0.4))
    # small plant on shelf left
    it.append(dict(mesh=C["pot"], m=M(T(-1.6, 2.78, WALL_Z + 0.12), S(0.45)), col=hexc("e8e2d4"), spec=0.3))
    for k in range(6):
        it.append(dict(mesh=C["leaf"], m=M(T(-1.6, 2.9, WALL_Z + 0.12), RY(k * 1.1), RX(-0.6 + 0.05 * math.sin(t + k)), S(0.35, 0.45, 0.4)), col=hexc("5aa36b"), two=True))
    it += list(extras)
    return it


def terrace_items(C, tex, t, sun=0.0, extras=()):
    it = []
    it.append(dict(mesh=C["floor"], m=M(T(0, 0, 0), RX(-math.pi / 2), S(9, 9, 1)), tex=tex["tiles"], spec=0.35, shin=40))
    it.append(dict(mesh=C["plane"], m=M(T(0, 2.2, WALL_Z), S(10, 4.4, 1)), col=hexc("f1e4c8"), spec=0.05, rim=0.0))
    it.append(dict(mesh=C["wallt"], m=M(T(0, 0.55, WALL_Z + 0.01), S(10, 1.1, 1)), tex=tex["walltiles"], spec=0.4, shin=50))
    # open sky strip on top (half-wall terrace) with roof beam
    it.append(dict(mesh=C["plane"], m=M(T(0, 2.9, WALL_Z + 0.005), S(10, 1.3, 1)), tex=tex["sky"], unlit=True))
    it.append(dict(mesh=C["box"], m=M(T(0, 2.25, WALL_Z + 0.06), S(5, 0.08, 0.08)), col=hexc("8a5a3c"), spec=0.3))
    for k in range(-4, 5):
        it.append(dict(mesh=C["box"], m=M(T(k * 0.9, 2.8, WALL_Z + 0.06), S(0.05, 0.55, 0.05)), col=hexc("8a5a3c"), spec=0.3))
    it.append(dict(mesh=C["box"], m=M(T(0, 3.35, WALL_Z + 0.2), S(5, 0.06, 0.3)), col=hexc("7a4a2c"), spec=0.3))
    # laundry line + clothes (sway)
    it.append(dict(mesh=C["cyl"], m=M(T(-2.5, 2.55, WALL_Z + 0.55), RZ(-math.pi / 2), S(0.006, 5, 0.006)), col=hexc("dddddd")))
    for k, (x, c) in enumerate(((-1.4, "e0483a"), (-0.9, "6fb3e6"), (0.9, "f6d23c"), (1.45, "5aa36b"))):
        it.append(dict(mesh=C["curtain"], m=M(T(x, 2.3, WALL_Z + 0.55), S(0.38, 0.5, 1)), col=hexc(c), wave=0.06, two=True, spec=0.05))
    # tap on wall + bucket hook
    it.append(dict(mesh=C["tap"], m=M(T(-0.35, 0.95, WALL_Z + 0.02)), col=(0.82, 0.82, 0.86, 1), spec=1.2, shin=120))
    # potted plants
    for k, (px, pz, s) in enumerate(((1.4, -1.25, 1.4), (1.8, -0.9, 1.0), (-1.7, -1.2, 1.2))):
        it.append(dict(mesh=C["pot"], m=M(T(px, 0, pz), S(s)), col=hexc("c46a42" if k != 1 else "4f7fb0"), spec=0.3))
        for j in range(9):
            it.append(dict(mesh=C["leaf"], m=M(T(px, 0.33 * s, pz), RY(j * 2.4 + k), RX(-0.3 - 0.07 * (j % 3) + 0.04 * math.sin(t * 1.2 + j)), S(0.8 * s, 0.9 * s, 1)),
                            col=hexc("4f9a5a" if j % 2 else "3f8a4e"), two=True, spec=0.4))
        it.append(blob(C, tex, px, pz, 0.6 * s, 0.6 * s, 0.4))
    # soap bottle near basin
    it.append(dict(mesh=C["bottle"], m=M(T(0.55, 0, 0.05)), spec=0.7, shin=80))
    it.append(blob(C, tex, 0.55, 0.05, 0.18, 0.18, 0.4))
    it += list(extras)
    return it


def build_set_meshes(C):
    C["floor"] = E.Mesh(E.plane(1, 1, 1, 1, uvs=(5, 5)))
    C["flat"] = E.Mesh(E.plane(1, 1))
    C["wallt"] = E.Mesh(E.plane(1, 1, 1, 1, uvs=(10, 1.1)))


# ------------------------------------------------------------------ particles (deterministic in t)
def motes(t, n=120, box=((-1.4, 0.2, -1.4), (1.0, 2.6, 0.9)), wind=0.0, seed=3):
    r = np.random.default_rng(seed)
    lo, hi = np.array(box[0]), np.array(box[1])
    base = r.uniform(0, 1, (n, 3)); ph = r.uniform(0, 6.28, (n, 3))
    sp = r.uniform(0.01, 0.03, (n, 1))
    q = base + sp * np.array([[0.6, -0.25, 0.3]]) * t + 0.02 * np.sin(t * 0.5 + ph)
    q[:, 0] += wind * 0.35 * t
    q = np.mod(q, 1.0)
    pos = lo + q * (hi - lo)
    # brighter inside the window beam region (x around -0.5..0.6)
    inbeam = np.exp(-((pos[:, 0] + 0.2 - 0.25 * (pos[:, 1] - 1.4)) ** 2) / 0.25)
    a = (0.25 + 0.75 * inbeam) * (0.5 + 0.5 * np.sin(t * 1.5 + ph[:, 0])) * 0.85
    col = np.c_[np.tile([1.0, 0.93, 0.78], (n, 1)), a]
    size = r.uniform(0.006, 0.016, n)
    return pos, col, size


def burst(t, t0, origin, n=60, seed=1, col=(0.62, 0.58, 0.54), vel=(0.25, 0.25, 0.25), drift=(0.1, 0.12, 0.1), life=1.6, size=(0.01, 0.035), grav=-0.05, alpha=0.8):
    if t < t0 or t > t0 + life:
        return None
    r = np.random.default_rng(seed)
    dt = t - t0
    v = r.normal(0, 1, (n, 3)) * np.array(vel) + np.array(drift)
    damp = (1 - np.exp(-2.2 * dt)) / 2.2
    pos = np.asarray(origin) + v * damp + np.array([0, grav, 0]) * dt * dt
    lf = r.uniform(0.6, 1.0, n) * life
    a = np.clip(1 - dt / lf, 0, 1) ** 1.5 * np.clip(dt / 0.08, 0, 1) * alpha
    s = r.uniform(*size, n) * (1 + dt * 1.2)
    return pos, np.c_[np.tile(col, (n, 1)), a], s


def steam(t, origin, n=26, seed=9):
    r = np.random.default_rng(seed)
    ph = r.uniform(0, 1, n); per = 2.4
    k = np.mod(t / per + ph, 1.0)
    pos = np.asarray(origin) + np.c_[0.02 * np.sin(k * 7 + ph * 6) + 0.015 * k, k * 0.35, 0.01 * np.cos(k * 5 + ph * 3)]
    a = np.sin(k * math.pi) * 0.22
    return pos, np.c_[np.ones((n, 3)) * 0.98, a], 0.02 + 0.05 * k
