"""Mesin 3D ringan (pengganti Three.js): OpenGL 3.3 core lewat ctypes di Mesa llvmpipe (tanpa GPU).
Mesh dari numpy, shader plastik mainan, bayangan palsu, partikel titik, MSAA 4x, baca piksel ke numpy."""
import ctypes as C, math, os
import numpy as np

# ------------------------------------------------------------------ context (GLX pbuffer on Xvfb)
_X = C.CDLL("libX11.so.6"); _GL = C.CDLL("libGL.so.1")
_X.XOpenDisplay.restype = C.c_void_p
_GL.glXChooseFBConfig.restype = C.POINTER(C.c_void_p)
_GL.glXGetProcAddressARB.restype = C.c_void_p
_GL.glXGetProcAddressARB.argtypes = [C.c_char_p]
_GL.glXCreatePbuffer.restype = C.c_void_p
_GL.glXMakeContextCurrent.argtypes = [C.c_void_p] * 4


def _ctx():
    d = _X.XOpenDisplay(None)
    if not d:
        raise RuntimeError("no X display (start Xvfb and set DISPLAY)")
    n = C.c_int()
    cfg = _GL.glXChooseFBConfig(C.c_void_p(d), 0, (C.c_int * 3)(0x8010, 0x0004, 0), C.byref(n))
    f = C.CFUNCTYPE(C.c_void_p, C.c_void_p, C.c_void_p, C.c_void_p, C.c_int, C.POINTER(C.c_int))(
        _GL.glXGetProcAddressARB(b"glXCreateContextAttribsARB"))
    ctx = f(d, cfg[0], None, 1, (C.c_int * 7)(0x2091, 3, 0x2092, 3, 0x9126, 1, 0))
    pb = _GL.glXCreatePbuffer(C.c_void_p(d), C.c_void_p(cfg[0]), (C.c_int * 5)(0x8041, 16, 0x8040, 16, 0))
    assert _GL.glXMakeContextCurrent(d, pb, pb, ctx)


_ctx()


class _G:
    pass


gl = _G()
_SIG = {
    "glGenBuffers": (None, C.c_int, C.POINTER(C.c_uint)), "glBindBuffer": (None, C.c_uint, C.c_uint),
    "glBufferData": (None, C.c_uint, C.c_ssize_t, C.c_void_p, C.c_uint), "glBufferSubData": (None, C.c_uint, C.c_ssize_t, C.c_ssize_t, C.c_void_p),
    "glGenVertexArrays": (None, C.c_int, C.POINTER(C.c_uint)), "glBindVertexArray": (None, C.c_uint),
    "glEnableVertexAttribArray": (None, C.c_uint), "glVertexAttribPointer": (None, C.c_uint, C.c_int, C.c_uint, C.c_ubyte, C.c_int, C.c_void_p),
    "glCreateShader": (C.c_uint, C.c_uint), "glShaderSource": (None, C.c_uint, C.c_int, C.POINTER(C.c_char_p), C.c_void_p),
    "glCompileShader": (None, C.c_uint), "glGetShaderiv": (None, C.c_uint, C.c_uint, C.POINTER(C.c_int)),
    "glGetShaderInfoLog": (None, C.c_uint, C.c_int, C.c_void_p, C.c_char_p), "glCreateProgram": (C.c_uint,),
    "glAttachShader": (None, C.c_uint, C.c_uint), "glLinkProgram": (None, C.c_uint), "glUseProgram": (None, C.c_uint),
    "glGetProgramiv": (None, C.c_uint, C.c_uint, C.POINTER(C.c_int)), "glGetProgramInfoLog": (None, C.c_uint, C.c_int, C.c_void_p, C.c_char_p),
    "glGetUniformLocation": (C.c_int, C.c_uint, C.c_char_p), "glUniformMatrix4fv": (None, C.c_int, C.c_int, C.c_ubyte, C.c_void_p),
    "glUniformMatrix3fv": (None, C.c_int, C.c_int, C.c_ubyte, C.c_void_p), "glUniform4f": (None, C.c_int, C.c_float, C.c_float, C.c_float, C.c_float),
    "glUniform3f": (None, C.c_int, C.c_float, C.c_float, C.c_float), "glUniform1f": (None, C.c_int, C.c_float), "glUniform1i": (None, C.c_int, C.c_int),
    "glDrawArrays": (None, C.c_uint, C.c_int, C.c_int), "glEnable": (None, C.c_uint), "glDisable": (None, C.c_uint),
    "glBlendFunc": (None, C.c_uint, C.c_uint), "glDepthMask": (None, C.c_ubyte), "glClearColor": (None, C.c_float, C.c_float, C.c_float, C.c_float),
    "glClear": (None, C.c_uint), "glViewport": (None, C.c_int, C.c_int, C.c_int, C.c_int),
    "glGenFramebuffers": (None, C.c_int, C.POINTER(C.c_uint)), "glBindFramebuffer": (None, C.c_uint, C.c_uint),
    "glGenRenderbuffers": (None, C.c_int, C.POINTER(C.c_uint)), "glBindRenderbuffer": (None, C.c_uint, C.c_uint),
    "glRenderbufferStorageMultisample": (None, C.c_uint, C.c_int, C.c_uint, C.c_int, C.c_int),
    "glRenderbufferStorage": (None, C.c_uint, C.c_uint, C.c_int, C.c_int),
    "glFramebufferRenderbuffer": (None, C.c_uint, C.c_uint, C.c_uint, C.c_uint), "glCheckFramebufferStatus": (C.c_uint, C.c_uint),
    "glBlitFramebuffer": (None, C.c_int, C.c_int, C.c_int, C.c_int, C.c_int, C.c_int, C.c_int, C.c_int, C.c_uint, C.c_uint),
    "glReadPixels": (None, C.c_int, C.c_int, C.c_int, C.c_int, C.c_uint, C.c_uint, C.c_void_p), "glFinish": (None,),
    "glGenTextures": (None, C.c_int, C.POINTER(C.c_uint)), "glBindTexture": (None, C.c_uint, C.c_uint), "glActiveTexture": (None, C.c_uint),
    "glTexImage2D": (None, C.c_uint, C.c_int, C.c_int, C.c_int, C.c_int, C.c_int, C.c_uint, C.c_uint, C.c_void_p),
    "glTexParameteri": (None, C.c_uint, C.c_uint, C.c_int), "glGenerateMipmap": (None, C.c_uint), "glPixelStorei": (None, C.c_uint, C.c_int),
    "glDeleteBuffers": (None, C.c_int, C.POINTER(C.c_uint)), "glDeleteVertexArrays": (None, C.c_int, C.POINTER(C.c_uint)),
    "glPolygonOffset": (None, C.c_float, C.c_float), "glCullFace": (None, C.c_uint), "glGetError": (C.c_uint,),
}
for _n, (_r, *_a) in _SIG.items():
    _p = _GL.glXGetProcAddressARB(_n.encode())
    setattr(gl, _n[2:], C.CFUNCTYPE(_r, *_a)(_p))

FLOAT, TRI, POINTS = 0x1406, 0x0004, 0x0000

# ------------------------------------------------------------------ shaders
VS = """#version 330 core
layout(location=0) in vec3 aP; layout(location=1) in vec3 aN; layout(location=2) in vec4 aC; layout(location=3) in vec2 aUV;
uniform mat4 uM, uVP; uniform mat3 uNM; uniform float uWave, uTime;
out vec3 vN; out vec3 vW; out vec3 vL; out vec4 vC; out vec2 vUV;
void main(){
  vec3 p = aP;
  if (uWave > 0.0) { float k = (1.0 - aUV.y); p.z += uWave * k * (sin(aP.x*7.0 + uTime*1.7) * 0.6 + sin(aP.x*13.0 - uTime*2.3 + aP.y*3.0) * 0.4); }
  vec4 w = uM * vec4(p, 1.0); vW = w.xyz; vL = aP; vN = normalize(uNM * aN); vC = aC; vUV = aUV;
  gl_Position = uVP * w;
}"""
FS = """#version 330 core
in vec3 vN; in vec3 vW; in vec3 vL; in vec4 vC; in vec2 vUV;
uniform vec4 uCol; uniform vec3 uCam, uKeyDir, uKeyCol, uSky, uGnd, uDustCol, uEmis;
uniform float uTwoSide, uDust, uSpec, uShin, uUnlit, uUseTex, uRim, uAlpha;
uniform vec4 uClean; uniform vec3 uCleanA, uCleanB;  // wipe band in local space (radius in uClean.x, amount in .y)
uniform sampler2D uTex;
out vec4 o;
float h(vec3 p){ return fract(sin(dot(p, vec3(12.9898,78.233,37.719)))*43758.5453); }
float vn(vec3 p){ vec3 i=floor(p), f=fract(p); f=f*f*(3.0-2.0*f);
  return mix(mix(mix(h(i),h(i+vec3(1,0,0)),f.x),mix(h(i+vec3(0,1,0)),h(i+vec3(1,1,0)),f.x),f.y),
             mix(mix(h(i+vec3(0,0,1)),h(i+vec3(1,0,1)),f.x),mix(h(i+vec3(0,1,1)),h(i+vec3(1,1,1)),f.x),f.y),f.z); }
vec3 toLin(vec3 c){ return pow(c, vec3(2.2)); }
void main(){
  vec4 base = uCol * vC;
  if (uUseTex > 0.5) { vec4 tx = texture(uTex, vUV); base *= vec4(tx.rgb, tx.a); }
  float a = base.a * uAlpha;
  if (a < 0.01) discard;
  vec3 b = toLin(base.rgb);
  if (uUnlit > 0.5) { o = vec4(pow(b + uEmis, vec3(1.0/2.2)), a); return; }
  float d = uDust;
  if (uClean.y > 0.0) { vec3 ab = uCleanB - uCleanA; float t = clamp(dot(vL - uCleanA, ab)/max(dot(ab,ab),1e-6), 0.0, uClean.z);
    float dd = length(vL - (uCleanA + ab*t)); d *= mix(1.0, smoothstep(uClean.x*0.6, uClean.x, dd), uClean.y); }
  if (d > 0.0) { float n = vn(vL*38.0)*0.6 + vn(vL*9.0)*0.4; b = mix(b, toLin(uDustCol)*(0.7+0.55*n), clamp(d*(0.7+0.6*n),0.0,1.0)); }
  vec3 N = normalize(vN); if (uTwoSide > 0.5 && dot(N, uCam - vW) < 0.0) N = -N;
  vec3 V = normalize(uCam - vW); vec3 L = normalize(-uKeyDir);
  float nl = dot(N, L); float diff = pow(clamp(nl*0.6+0.4, 0.0, 1.0), 1.6);
  vec3 amb = mix(toLin(uGnd), toLin(uSky), N.y*0.5+0.5);
  vec3 H = normalize(L + V); float sp = pow(max(dot(N,H),0.0), uShin) * uSpec * (1.0 - clamp(d,0.0,1.0)) * step(0.0, nl);
  float rim = pow(1.0 - max(dot(N,V),0.0), 3.0) * uRim;
  vec3 c = b * (amb + diff * uKeyCol) + sp * uKeyCol + rim * toLin(vec3(1.0,0.86,0.66)) + uEmis;
  c = c / (1.0 + 0.18*c);  // soft shoulder
  o = vec4(pow(c, vec3(1.0/2.2)), a);
}"""
PVS = """#version 330 core
layout(location=0) in vec3 aP; layout(location=1) in vec4 aC; layout(location=2) in float aS;
uniform mat4 uVP; uniform float uScale; out vec4 vC;
void main(){ vec4 c = uVP * vec4(aP,1.0); gl_Position = c; gl_PointSize = max(1.0, aS * uScale / c.w); vC = aC; }"""
PFS = """#version 330 core
in vec4 vC; uniform float uRing; out vec4 o;
void main(){ vec2 q = gl_PointCoord*2.0-1.0; float r = length(q); if (r>1.0) discard;
  float a = smoothstep(1.0, 0.35, r);
  if (uRing > 0.5) { a = smoothstep(1.0,0.82,r)*smoothstep(0.55,0.8,r)*0.9 + 0.15*smoothstep(1.0,0.0,r);
     a += 0.8*smoothstep(0.22,0.0,length(q-vec2(-0.35,0.35))); }
  o = vec4(vC.rgb, vC.a*a); }"""


def _shader(src, kind):
    s = gl.CreateShader(kind)
    b = C.c_char_p(src.encode())
    gl.ShaderSource(s, 1, C.byref(b), None)
    gl.CompileShader(s)
    ok = C.c_int(); gl.GetShaderiv(s, 0x8B81, C.byref(ok))
    if not ok.value:
        log = C.create_string_buffer(4096); gl.GetShaderInfoLog(s, 4096, None, log)
        raise RuntimeError(log.value.decode())
    return s


def _program(vs, fs):
    p = gl.CreateProgram()
    gl.AttachShader(p, _shader(vs, 0x8B31)); gl.AttachShader(p, _shader(fs, 0x8B30)); gl.LinkProgram(p)
    ok = C.c_int(); gl.GetProgramiv(p, 0x8B82, C.byref(ok))
    if not ok.value:
        log = C.create_string_buffer(4096); gl.GetProgramInfoLog(p, 4096, None, log)
        raise RuntimeError(log.value.decode())
    return p


class Prog:
    def __init__(self, vs, fs):
        self.p = _program(vs, fs); self.loc = {}

    def u(self, name):
        if name not in self.loc:
            self.loc[name] = gl.GetUniformLocation(self.p, name.encode())
        return self.loc[name]


MESH_P = Prog(VS, FS)
PART_P = Prog(PVS, PFS)

# ------------------------------------------------------------------ math
def persp(fovy, asp, n, f):
    t = 1 / math.tan(math.radians(fovy) / 2)
    return np.array([[t / asp, 0, 0, 0], [0, t, 0, 0], [0, 0, (f + n) / (n - f), 2 * f * n / (n - f)], [0, 0, -1, 0]], np.float32)


def look_at(eye, tgt, up=(0, 1, 0)):
    eye, tgt, up = map(lambda v: np.asarray(v, np.float64), (eye, tgt, up))
    f = tgt - eye; f /= np.linalg.norm(f)
    s = np.cross(f, up); s /= np.linalg.norm(s)
    u = np.cross(s, f)
    m = np.eye(4)
    m[0, :3], m[1, :3], m[2, :3] = s, u, -f
    m[:3, 3] = -m[:3, :3] @ eye
    return m


def T(x=0, y=0, z=0):
    m = np.eye(4); m[:3, 3] = (x, y, z); return m


def S(x, y=None, z=None):
    y = x if y is None else y; z = x if z is None else z
    return np.diag([x, y, z, 1.0])


def RX(a):
    c, s = math.cos(a), math.sin(a); return np.array([[1, 0, 0, 0], [0, c, -s, 0], [0, s, c, 0], [0, 0, 0, 1.0]])


def RY(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c, 0, s, 0], [0, 1, 0, 0], [-s, 0, c, 0], [0, 0, 0, 1.0]])


def RZ(a):
    c, s = math.cos(a), math.sin(a); return np.array([[c, -s, 0, 0], [s, c, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1.0]])


def M(*ms):
    r = np.eye(4)
    for m in ms:
        r = r @ m
    return r


def align_y(a, b):
    """matrix that maps unit Y segment [0,1] onto a->b (scale y only)."""
    a, b = np.asarray(a, float), np.asarray(b, float)
    d = b - a; L = np.linalg.norm(d) + 1e-9; y = d / L
    x = np.cross(y, [0, 0, 1.0]) if abs(y[2]) < 0.9 else np.cross(y, [1.0, 0, 0])
    x /= np.linalg.norm(x); z = np.cross(x, y)
    m = np.eye(4); m[:3, 0], m[:3, 1], m[:3, 2], m[:3, 3] = x, y * L, z, a
    return m

# ------------------------------------------------------------------ geometry (param surfaces, normals from derivatives)
def grid(fn, nu, nv, uv_scale=(1, 1), flip=False):
    u = np.linspace(0, 1, nu + 1); v = np.linspace(0, 1, nv + 1)
    U, V = np.meshgrid(u, v, indexing="ij")
    P = fn(U, V)
    e = 1e-4
    du = (fn(U + e, V) - fn(U - e, V)); dv = (fn(U, V + e) - fn(U, V - e))
    N = np.cross(du, dv)
    ln = np.linalg.norm(N, axis=-1, keepdims=True)
    bad = ln[..., 0] < 1e-12
    N = N / np.maximum(ln, 1e-12)
    if flip:
        N = -N
    if bad.any():  # poles: use position direction
        pp = P / np.maximum(np.linalg.norm(P, axis=-1, keepdims=True), 1e-9)
        N[bad] = pp[bad]
    UV = np.stack([U * uv_scale[0], V * uv_scale[1]], -1)
    idx = []
    for i in range(nu):
        for j in range(nv):
            a, b, c, d = (i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)
            idx += [a, b, c, a, c, d]
    idx = np.array(idx)
    p = P[idx[:, 0], idx[:, 1]]; n = N[idx[:, 0], idx[:, 1]]; t = UV[idx[:, 0], idx[:, 1]]
    return Geo(p, n, None, t)


class Geo:
    def __init__(self, p, n, c=None, uv=None):
        self.p = np.asarray(p, np.float32); self.n = np.asarray(n, np.float32)
        k = len(self.p)
        self.c = np.ones((k, 4), np.float32) if c is None else np.asarray(c, np.float32)
        self.uv = np.zeros((k, 2), np.float32) if uv is None else np.asarray(uv, np.float32)

    def xf(self, m, col=None):
        m = np.asarray(m, np.float64)
        p = (np.c_[self.p, np.ones(len(self.p))] @ m.T)[:, :3]
        nm = np.linalg.inv(m[:3, :3]).T
        n = self.n @ nm.T; n /= np.maximum(np.linalg.norm(n, axis=1, keepdims=True), 1e-9)
        c = self.c.copy()
        if col is not None:
            col = np.asarray(col, np.float32)
            if col.shape == (3,):
                col = np.r_[col, 1.0]
            c = c * col
        return Geo(p, n, c, self.uv)

    def colorize(self, fn):
        """fn(p)->rgba per vertex in local space"""
        g = Geo(self.p, self.n, fn(self.p), self.uv); return g


def merge(*gs):
    gs = [g for g in gs if g is not None]
    return Geo(np.concatenate([g.p for g in gs]), np.concatenate([g.n for g in gs]),
               np.concatenate([g.c for g in gs]), np.concatenate([g.uv for g in gs]))


def sphere(nu=48, nv=24, vmin=0.0, vmax=1.0):
    def f(U, V):
        th = U * 2 * math.pi; ph = (vmin + (vmax - vmin) * V) * math.pi
        return np.stack([np.sin(ph) * np.sin(th), np.cos(ph), np.sin(ph) * np.cos(th)], -1)
    return grid(f, nu, nv, flip=True)


def superq(e1=0.3, e2=0.3, nu=40, nv=24):
    """rounded box-ish superellipsoid in [-1,1]^3"""
    def sg(x, e):
        return np.sign(x) * np.abs(x) ** e
    def f(U, V):
        th = U * 2 * math.pi - math.pi; ph = V * math.pi - math.pi / 2
        x = sg(np.cos(ph), e1) * sg(np.cos(th), e2); z = sg(np.cos(ph), e1) * sg(np.sin(th), e2); y = sg(np.sin(ph), e1)
        return np.stack([x, -y, z], -1)
    return grid(f, nu, nv)


def cylinder(n=32, caps=True, r0=1.0, r1=1.0):
    def f(U, V):
        th = U * 2 * math.pi; r = r0 + (r1 - r0) * V
        return np.stack([r * np.sin(th), V, r * np.cos(th)], -1)
    g = grid(f, n, 1)
    gs = [g]
    if caps:
        for y, r, s in ((0.0, r0, -1), (1.0, r1, 1)):
            if r <= 0:
                continue
            th = np.linspace(0, 2 * math.pi, n + 1)
            ps, ns = [], []
            for i in range(n):
                a, b = th[i], th[i + 1]
                tri = [(0, y, 0), (r * math.sin(a), y, r * math.cos(a)), (r * math.sin(b), y, r * math.cos(b))]
                if s < 0:
                    tri = [tri[0], tri[2], tri[1]]
                ps += tri; ns += [(0, s, 0)] * 3
            gs.append(Geo(ps, ns))
    return merge(*gs)


def torus(R=1.0, r=0.1, nu=64, nv=12, arc=1.0):
    def f(U, V):
        th = U * 2 * math.pi * arc; ph = V * 2 * math.pi
        return np.stack([(R + r * np.cos(ph)) * np.sin(th), r * np.sin(ph), (R + r * np.cos(ph)) * np.cos(th)], -1)
    return grid(f, nu, nv)


def lathe(prof, n=48):
    """prof: list of (r, y) points, revolved around Y."""
    pr = np.asarray(prof, float)
    def f(U, V):
        th = U * 2 * math.pi
        k = V * (len(pr) - 1); i = np.clip(np.floor(k).astype(int), 0, len(pr) - 2); t = k - i
        r = pr[i, 0] * (1 - t) + pr[i + 1, 0] * t; y = pr[i, 1] * (1 - t) + pr[i + 1, 1] * t
        return np.stack([r * np.sin(th), y, r * np.cos(th)], -1)
    return grid(f, n, (len(pr) - 1) * 4)


def plane(w=1.0, h=1.0, nx=1, ny=1, uvs=(1, 1)):
    """XY plane facing +Z, centred bottom at y=0? no: centred at origin."""
    def f(U, V):
        return np.stack([(U - 0.5) * w, (V - 0.5) * h, np.zeros_like(U)], -1)
    g = grid(f, nx, ny, uvs)
    g.n[:] = (0, 0, 1)
    return g


def box(n=1):
    return superq(0.12, 0.12, 24, 12)


def tube(pts, r=0.02, n=10):
    pts = np.asarray(pts, float)
    def f(U, V):
        k = U * (len(pts) - 1); i = np.clip(np.floor(k).astype(int), 0, len(pts) - 2); t = (k - i)[..., None]
        c = pts[i] * (1 - t) + pts[i + 1] * t
        d = pts[np.minimum(i + 1, len(pts) - 1)] - pts[i]
        d = d / np.maximum(np.linalg.norm(d, axis=-1, keepdims=True), 1e-9)
        a = np.cross(d, np.array([0, 1.0, 0])); bad = np.linalg.norm(a, axis=-1) < 1e-3
        a[bad] = np.cross(d[bad], np.array([1.0, 0, 0]))
        a /= np.linalg.norm(a, axis=-1, keepdims=True); b = np.cross(d, a)
        ph = (V * 2 * math.pi)[..., None]
        return c + r * (np.cos(ph) * a + np.sin(ph) * b)
    return grid(f, (len(pts) - 1) * 2, n, flip=True)

# ------------------------------------------------------------------ GPU objects
class Mesh:
    def __init__(self, g, dynamic=False):
        self.n = len(g.p)
        data = np.concatenate([g.p, g.n, g.c, g.uv], 1).astype(np.float32)
        vao = C.c_uint(); gl.GenVertexArrays(1, C.byref(vao)); self.vao = vao.value
        vbo = C.c_uint(); gl.GenBuffers(1, C.byref(vbo)); self.vbo = vbo.value
        gl.BindVertexArray(self.vao); gl.BindBuffer(0x8892, self.vbo)
        gl.BufferData(0x8892, data.nbytes, data.ctypes.data, 0x88E8 if dynamic else 0x88E4)
        st = 12 * 4
        for loc, sz, off in ((0, 3, 0), (1, 3, 12), (2, 4, 24), (3, 2, 40)):
            gl.EnableVertexAttribArray(loc); gl.VertexAttribPointer(loc, sz, FLOAT, 0, st, C.c_void_p(off))
        gl.BindVertexArray(0)

    def free(self):
        b = C.c_uint(self.vbo); gl.DeleteBuffers(1, C.byref(b))
        v = C.c_uint(self.vao); gl.DeleteVertexArrays(1, C.byref(v))


def texture(img):
    """PIL RGBA image -> texture id (mipmapped)."""
    a = np.asarray(img.convert("RGBA"))[::-1].copy()
    t = C.c_uint(); gl.GenTextures(1, C.byref(t))
    gl.BindTexture(0x0DE1, t.value); gl.PixelStorei(0x0CF5, 1)
    gl.TexImage2D(0x0DE1, 0, 0x8058, a.shape[1], a.shape[0], 0, 0x1908, 0x1401, a.ctypes.data)
    gl.GenerateMipmap(0x0DE1)
    gl.TexParameteri(0x0DE1, 0x2801, 0x2703); gl.TexParameteri(0x0DE1, 0x2800, 0x2601)
    gl.TexParameteri(0x0DE1, 0x2802, 0x2901); gl.TexParameteri(0x0DE1, 0x2803, 0x2901)
    return t.value


class Target:
    def __init__(self, w, h, samples=4):
        self.w, self.h = w, h
        def rb(fmt, ms):
            r = C.c_uint(); gl.GenRenderbuffers(1, C.byref(r)); gl.BindRenderbuffer(0x8D41, r.value)
            if ms:
                gl.RenderbufferStorageMultisample(0x8D41, samples, fmt, w, h)
            else:
                gl.RenderbufferStorage(0x8D41, fmt, w, h)
            return r.value
        f = C.c_uint(); gl.GenFramebuffers(1, C.byref(f)); self.ms = f.value
        gl.BindFramebuffer(0x8D40, self.ms)
        gl.FramebufferRenderbuffer(0x8D40, 0x8CE0, 0x8D41, rb(0x8058, True))
        gl.FramebufferRenderbuffer(0x8D40, 0x8D00, 0x8D41, rb(0x81A6, True))
        assert gl.CheckFramebufferStatus(0x8D40) == 0x8CD5
        f2 = C.c_uint(); gl.GenFramebuffers(1, C.byref(f2)); self.rs = f2.value
        gl.BindFramebuffer(0x8D40, self.rs)
        gl.FramebufferRenderbuffer(0x8D40, 0x8CE0, 0x8D41, rb(0x8058, False))
        assert gl.CheckFramebufferStatus(0x8D40) == 0x8CD5
        self.buf = np.empty((h, w, 3), np.uint8)

    def begin(self, bg):
        gl.BindFramebuffer(0x8D40, self.ms); gl.Viewport(0, 0, self.w, self.h)
        gl.ClearColor(*bg, 1.0); gl.Clear(0x4000 | 0x100)

    def read(self):
        gl.BindFramebuffer(0x8CA8, self.ms); gl.BindFramebuffer(0x8CA9, self.rs)
        gl.BlitFramebuffer(0, 0, self.w, self.h, 0, 0, self.w, self.h, 0x4000, 0x2601)
        gl.BindFramebuffer(0x8D40, self.rs)
        gl.PixelStorei(0x0D05, 1)
        gl.ReadPixels(0, 0, self.w, self.h, 0x1907, 0x1401, self.buf.ctypes.data)
        return self.buf[::-1]


class Renderer:
    def __init__(self, w, h, samples=4):
        self.t = Target(w, h, samples)
        self.w, self.h = w, h

    def frame(self, cam, items, parts=(), env=None, bg=(0.8, 0.8, 0.8)):
        """cam: dict eye,tgt,fov. items: list of dict(mesh, m, col, ...). parts: list of (pos Nx3, rgba Nx4, size N, ring)."""
        env = env or {}
        V = look_at(cam["eye"], cam["tgt"], cam.get("up", (0, 1, 0)))
        P = persp(cam.get("fov", 35), self.w / self.h, 0.05, 80)
        VP = (P @ V).astype(np.float32)
        self.t.begin(bg)
        gl.Enable(0x0B71)  # depth
        gl.Enable(0x0BE2); gl.BlendFunc(0x0302, 0x0303)
        p = MESH_P; gl.UseProgram(p.p)
        gl.UniformMatrix4fv(p.u("uVP"), 1, 1, VP.ctypes.data)
        gl.Uniform3f(p.u("uCam"), *cam["eye"])
        gl.Uniform3f(p.u("uKeyDir"), *env.get("key_dir", (0.5, -0.6, -0.4)))
        gl.Uniform3f(p.u("uKeyCol"), *env.get("key_col", (1.6, 1.4, 1.15)))
        gl.Uniform3f(p.u("uSky"), *env.get("sky", (0.62, 0.66, 0.72)))
        gl.Uniform3f(p.u("uGnd"), *env.get("gnd", (0.42, 0.33, 0.26)))
        gl.Uniform3f(p.u("uDustCol"), 0.52, 0.49, 0.44)
        gl.Uniform1f(p.u("uTime"), env.get("time", 0.0))
        gl.Uniform1i(p.u("uTex"), 0)
        # opaque first, then transparent sorted back to front
        eye = np.asarray(cam["eye"])
        op = [i for i in items if not i.get("blend")]
        tr = [i for i in items if i.get("blend")]
        tr.sort(key=lambda i: -np.linalg.norm(np.asarray(i["m"])[:3, 3] - eye) + i.get("bias", 0))
        for it in op:
            self._draw(it)
        gl.DepthMask(0)
        for it in tr:
            if it.get("add"):
                gl.BlendFunc(0x0302, 1)
            gl.Enable(0x8037); gl.PolygonOffset(-1, -2 - it.get("off", 0))
            self._draw(it)
            gl.Disable(0x8037)
            if it.get("add"):
                gl.BlendFunc(0x0302, 0x0303)
        # particles
        if parts:
            gl.Enable(0x8642)  # program point size
            q = PART_P; gl.UseProgram(q.p)
            gl.UniformMatrix4fv(q.u("uVP"), 1, 1, VP.ctypes.data)
            gl.Uniform1f(q.u("uScale"), self.h / (2 * math.tan(math.radians(cam.get("fov", 35)) / 2)))
            for pos, rgba, size, ring, add in parts:
                if len(pos) == 0:
                    continue
                gl.Uniform1f(q.u("uRing"), 1.0 if ring else 0.0)
                if add:
                    gl.BlendFunc(0x0302, 1)
                self._points(pos, rgba, size)
                if add:
                    gl.BlendFunc(0x0302, 0x0303)
        gl.DepthMask(1)
        gl.Finish()
        return self.t.read()

    def _draw(self, it):
        p = MESH_P
        m = np.asarray(it["m"], np.float64)
        if abs(np.linalg.det(m[:3, :3])) < 1e-12:
            return
        nm = np.linalg.inv(m[:3, :3]).T.astype(np.float32)
        mf = m.astype(np.float32)
        gl.UniformMatrix4fv(p.u("uM"), 1, 1, mf.ctypes.data)
        gl.UniformMatrix3fv(p.u("uNM"), 1, 1, nm.ctypes.data)
        c = it.get("col", (1, 1, 1, 1))
        if len(c) == 3:
            c = (*c, 1.0)
        gl.Uniform4f(p.u("uCol"), *c)
        gl.Uniform1f(p.u("uDust"), it.get("dust", 0.0))
        gl.Uniform1f(p.u("uSpec"), it.get("spec", 0.35))
        gl.Uniform1f(p.u("uShin"), it.get("shin", 40.0))
        gl.Uniform1f(p.u("uRim"), it.get("rim", 0.22))
        gl.Uniform1f(p.u("uUnlit"), 1.0 if it.get("unlit") else 0.0)
        gl.Uniform1f(p.u("uAlpha"), it.get("alpha", 1.0))
        gl.Uniform1f(p.u("uWave"), it.get("wave", 0.0))
        gl.Uniform1f(p.u("uTwoSide"), 1.0 if it.get("two") else 0.0)
        e = it.get("emis", (0, 0, 0)); gl.Uniform3f(p.u("uEmis"), *e)
        cl = it.get("clean")
        if cl:
            a, b, r, amt, frac = cl
            gl.Uniform4f(p.u("uClean"), r, amt, frac, 0); gl.Uniform3f(p.u("uCleanA"), *a); gl.Uniform3f(p.u("uCleanB"), *b)
        else:
            gl.Uniform4f(p.u("uClean"), 0, 0, 0, 0)
        tx = it.get("tex")
        gl.Uniform1f(p.u("uUseTex"), 1.0 if tx else 0.0)
        if tx:
            gl.ActiveTexture(0x84C0); gl.BindTexture(0x0DE1, tx)
        if it.get("cull"):
            gl.Enable(0x0B44)
        gl.BindVertexArray(it["mesh"].vao)
        gl.DrawArrays(TRI, 0, it["mesh"].n)
        if it.get("cull"):
            gl.Disable(0x0B44)

    _pbuf = None

    def _points(self, pos, rgba, size):
        data = np.concatenate([np.asarray(pos, np.float32), np.asarray(rgba, np.float32), np.asarray(size, np.float32)[:, None]], 1)
        data = np.ascontiguousarray(data, np.float32)
        if self._pbuf is None:
            vao = C.c_uint(); gl.GenVertexArrays(1, C.byref(vao)); vbo = C.c_uint(); gl.GenBuffers(1, C.byref(vbo))
            self._pbuf = (vao.value, vbo.value)
            gl.BindVertexArray(vao.value); gl.BindBuffer(0x8892, vbo.value)
            st = 8 * 4
            for loc, sz, off in ((0, 3, 0), (1, 4, 12), (2, 1, 28)):
                gl.EnableVertexAttribArray(loc); gl.VertexAttribPointer(loc, sz, FLOAT, 0, st, C.c_void_p(off))
        vao, vbo = self._pbuf
        gl.BindVertexArray(vao); gl.BindBuffer(0x8892, vbo)
        gl.BufferData(0x8892, data.nbytes, data.ctypes.data, 0x88E8)
        gl.DrawArrays(POINTS, 0, len(data))


