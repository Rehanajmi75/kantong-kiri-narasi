"""Pembaca GLB (glTF 2.0 biner) minimal -> eng.Geo (segitiga lepas, warna per verteks).
Mendukung: node hierarchy (matrix / TRS), mesh primitives TRIANGLES, POSITION, NORMAL, TEXCOORD_0, COLOR_0, indices,
material baseColorFactor + baseColorTexture (gambar tertanam, warna diambil per verteks dari UV)."""
import json, struct, io, math
import numpy as np
from PIL import Image
import eng as E

_CT = {5120: np.int8, 5121: np.uint8, 5122: np.int16, 5123: np.uint16, 5125: np.uint32, 5126: np.float32}
_NC = {"SCALAR": 1, "VEC2": 2, "VEC3": 3, "VEC4": 4, "MAT4": 16}


def _read(path):
    b = open(path, "rb").read()
    magic, ver, ln = struct.unpack_from("<4sII", b, 0)
    assert magic == b"glTF", "bukan GLB"
    off = 12; js = None; bin_ = b""
    while off < ln:
        cl, ct = struct.unpack_from("<I4s", b, off); off += 8
        chunk = b[off:off + cl]; off += cl
        if ct == b"JSON":
            js = json.loads(chunk.decode("utf-8"))
        elif ct.startswith(b"BIN"):
            bin_ = chunk
    return js, bin_


def _acc(js, bin_, i):
    a = js["accessors"][i]
    bv = js["bufferViews"][a["bufferView"]]
    dt = _CT[a["componentType"]]; nc = _NC[a["type"]]
    start = bv.get("byteOffset", 0) + a.get("byteOffset", 0)
    item = np.dtype(dt).itemsize * nc
    stride = bv.get("byteStride", item)
    cnt = a["count"]
    if stride == item:
        arr = np.frombuffer(bin_, dt, cnt * nc, start).reshape(cnt, nc)
    else:
        raw = np.frombuffer(bin_, np.uint8, stride * (cnt - 1) + item, start)
        arr = np.stack([np.frombuffer(raw[k * stride:k * stride + item].tobytes(), dt) for k in range(cnt)])
    arr = arr.astype(np.float64)
    if a.get("normalized"):
        arr /= float(np.iinfo(dt).max)
    return arr


def _trs(n):
    if "matrix" in n:
        return np.array(n["matrix"], float).reshape(4, 4).T
    m = np.eye(4)
    if "scale" in n:
        m = np.diag([*n["scale"], 1.0]) @ m
    if "rotation" in n:
        x, y, z, w = n["rotation"]
        r = np.array([[1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
                      [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
                      [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])
        R = np.eye(4); R[:3, :3] = r; m = R @ m
    if "translation" in n:
        Tm = np.eye(4); Tm[:3, 3] = n["translation"]; m = Tm @ m
    return m


def _image(js, bin_, tex_idx):
    tex = js["textures"][tex_idx]; img = js["images"][tex["source"]]
    bv = js["bufferViews"][img["bufferView"]]
    data = bin_[bv.get("byteOffset", 0):bv.get("byteOffset", 0) + bv["byteLength"]]
    return np.asarray(Image.open(io.BytesIO(data)).convert("RGBA")).astype(np.float32) / 255


def _srgb_to_lin(c):
    return np.where(c <= 0.04045, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)


def load(path):
    js, bin_ = _read(path)
    imgs = {}
    geos = []
    scene = js.get("scenes", [{}])[js.get("scene", 0)] if js.get("scenes") else {"nodes": list(range(len(js.get("nodes", []))))}

    def walk(ni, parent):
        n = js["nodes"][ni]
        m = parent @ _trs(n)
        if "mesh" in n:
            for pr in js["meshes"][n["mesh"]]["primitives"]:
                if pr.get("mode", 4) != 4:
                    continue
                at = pr["attributes"]
                P = _acc(js, bin_, at["POSITION"])
                idx = _acc(js, bin_, pr["indices"]).astype(np.int64).ravel() if "indices" in pr else np.arange(len(P))
                Nn = _acc(js, bin_, at["NORMAL"]) if "NORMAL" in at else None
                UV = _acc(js, bin_, at["TEXCOORD_0"]) if "TEXCOORD_0" in at else None
                CC = _acc(js, bin_, at["COLOR_0"]) if "COLOR_0" in at else None
                col = np.ones((len(P), 4))
                if CC is not None:
                    col[:, :CC.shape[1]] = CC
                mat = js["materials"][pr["material"]] if "material" in pr and js.get("materials") else {}
                pbr = mat.get("pbrMetallicRoughness", {})
                col *= np.array(pbr.get("baseColorFactor", [1, 1, 1, 1]))
                bt = pbr.get("baseColorTexture")
                if bt is not None and UV is not None:
                    ti = bt["index"]
                    if ti not in imgs:
                        imgs[ti] = _image(js, bin_, ti)
                    im = imgs[ti]; h, w = im.shape[:2]
                    u = np.mod(UV[:, 0], 1.0); v = np.mod(UV[:, 1], 1.0)
                    px = im[(v * (h - 1)).astype(int), (u * (w - 1)).astype(int)]
                    col[:, :3] *= px[:, :3]
                # engine shader treats vertex colour as sRGB (converts with pow 2.2), glTF factors/textures are linear/sRGB: keep texture sRGB, convert factor-only colours
                if bt is None and CC is None:
                    col[:, :3] = np.clip(col[:, :3], 0, 1) ** (1 / 2.2)
                Pw = (np.c_[P, np.ones(len(P))] @ m.T)[:, :3]
                tri = idx.reshape(-1, 3)
                p = Pw[tri].reshape(-1, 3)
                if Nn is not None:
                    nm = np.linalg.inv(m[:3, :3]).T
                    nn = (Nn @ nm.T)[tri].reshape(-1, 3)
                else:
                    a, b, c = Pw[tri[:, 0]], Pw[tri[:, 1]], Pw[tri[:, 2]]
                    fn = np.cross(b - a, c - a); fn /= np.maximum(np.linalg.norm(fn, axis=1, keepdims=True), 1e-12)
                    nn = np.repeat(fn, 3, 0)
                nn /= np.maximum(np.linalg.norm(nn, axis=1, keepdims=True), 1e-12)
                cc = col[tri].reshape(-1, 4)
                geos.append(E.Geo(p, nn, cc, None))
        for ch in n.get("children", []):
            walk(ch, m)

    for ni in scene.get("nodes", []):
        walk(ni, np.eye(4))
    return E.merge(*geos)
