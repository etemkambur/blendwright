"""Hacim alani cekirdegi (yalniz numpy; bpy istemez). vucut.py bunun ustune kurulur.

Fikir: her uzuv dort hatli bir kesit borusu (Boru): dis, ic, on, arka hat ayri verilir, siluet asimetrik olur.
Kaslar iki yolla gelir: 1) Boru olarak ayri hacim (yumusak birlesim)  2) kabart: yuzeyi yumusak kabartir ya da oyar, dikis birakmaz.
Yalniz x>=0 yarisi hesaplanir, ag cikarilirken aynalanir. Olcu metre, on yuz -Y, yukari +Z.
"""
import numpy as np
UZAK = 1.0

def birim(a): a = np.asarray(a, float); return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-12)
def ss(x, a, b): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def smin(a, b, k):
    if k <= 0: return np.minimum(a, b)
    h = np.clip(k - np.abs(a - b), 0, None) / k; return np.minimum(a, b) - h * h * k * .25
def smax(a, b, k): return -smin(-a, -b, k)
def yay(s, K, u):
    """esit aralikli olmayan anahtarlardan gecen yumusak egri (kubik Hermite)"""
    s = np.asarray(s, float); K = np.asarray(K, float); K = K[:, None] if K.ndim == 1 else K
    if len(s) == 1: return np.repeat(K, len(u), 0)
    e = np.diff(s); D = np.diff(K, axis=0) / e[:, None]; m = np.empty_like(K); m[0], m[-1] = D[0], D[-1]
    if len(s) > 2: w = (e[1:] / (e[1:] + e[:-1]))[:, None]; m[1:-1] = D[:-1] * w + D[1:] * (1 - w)
    i = np.clip(np.searchsorted(s, u, 'right') - 1, 0, len(s) - 2); h = e[i][:, None]; t = ((u - s[i]) / e[i])[:, None]
    return (2*t**3-3*t**2+1)*K[i] + (t**3-2*t**2+t)*h*m[i] + (-2*t**3+3*t**2)*K[i+1] + (t**3-t**2)*h*m[i+1]

class Boru:
    """K: eksen noktalari. E: her noktada yari olculer; 2 sayi (a, b) ya da 4 sayi (+a, -a, +b, -b).
    yan: a ekseninin yonu (tek ya da nokta basina); b = eksen x a. us: kesit kosesi (2 elips, 3 koseliye yakin).
    par: anahtarlarin adi olan sayi (z ya da t); yuzey(par, aci) ile yuzeyde yer bulmak icin. uc: 'yuvarlak' ya da 'duz' (son uc temiz kesik). kose: eksen kirigini yuvarlama turu"""
    def __init__(s, K, E, yan=(1, 0, 0), us=2., par=None, uc='yuvarlak', n=None, kose=0):
        K = np.asarray(K, float); E = np.asarray(E, float); m = len(K); E = np.c_[E[:, [0]], E[:, [0]], E[:, [1]], E[:, [1]]] if E.shape[1] == 2 else E
        Y = np.asarray(yan, float); Y = np.tile(Y, (m, 1)) if Y.ndim == 1 else Y; Y = birim(Y)
        for i in range(1, m): Y[i] *= 1 if Y[i] @ Y[i-1] >= 0 else -1          # yon ters donerse serit ortada burulur: diken ve krater
        L = np.r_[0, np.cumsum(np.maximum(np.linalg.norm(np.diff(K, axis=0), axis=1), 1e-6))]
        n = n or int(np.clip(L[-1] / .010, 8, 90)); u = np.linspace(0, L[-1], n); U = np.broadcast_to(np.asarray(us, float), m); par = np.linspace(0, 1, m) if par is None else np.asarray(par, float)
        s.C = yay(L, K, u)
        for _ in range(kose): s.C[1:-1] = (s.C[:-2] + 2*s.C[1:-1] + s.C[2:]) / 4
        s.E = np.maximum(yay(L, E, u), .0008); s.U = yay(L, U, u)[:, 0]; s.par = np.interp(u, L, par); s.ds = L[-1] / (n - 1); s.uc = uc
        s.T = birim(np.gradient(s.C, axis=0)); a = yay(L, Y, u); a = a - s.T * (a * s.T).sum(1)[:, None]; s.A = birim(a); s.B = np.cross(s.T, s.A)
        r = s.E.max(1)[:, None]; s.lo, s.hi = (s.C - r).min(0), (s.C + r).max(0)
    def yer(s, p):
        """en yakin eksen yeri: kesirli sira"""
        c2 = (s.C ** 2).sum(1); k = np.empty(len(p), int)
        for i in range(0, len(p), 200000): k[i:i+200000] = (c2 - 2 * p[i:i+200000] @ s.C.T).argmin(1)
        q = ((p - s.C[k]) * s.T[k]).sum(1) / s.ds; f = np.clip(k + np.clip(q, -.75, .75), 0, len(s.C) - 1); return f
    def ara(s, X, f): i = np.minimum(f.astype(int), len(s.C) - 2); t = f - i; return X[i] * (1 - t) + X[i+1] * t if X.ndim == 1 else X[i] * (1 - t)[:, None] + X[i+1] * t[:, None]
    def d(s, p):
        f = s.yer(p); q = p - s.ara(s.C, f); a = (q * s.ara(s.A, f)).sum(1); b = (q * s.ara(s.B, f)).sum(1); c = (q * s.ara(s.T, f)).sum(1); E = s.ara(s.E, f); u = s.ara(s.U, f)
        ea, eb = np.where(a > 0, E[:, 0], E[:, 1]), np.where(b > 0, E[:, 2], E[:, 3]); x, y = np.abs(a) / ea + 1e-6, np.abs(b) / eb + 1e-6; uc = (f <= 0) | (f >= len(s.C) - 1)
        ec = np.minimum(ea, eb); z = np.where(uc, np.abs(c), np.maximum(np.abs(c) - .5 * s.ds, 0)) / ec + 1e-6; son = f >= len(s.C) - 1; duz = s.uc == 'duz'
        if duz: z = np.where(son, 1e-6, z)
        k = (x ** u + y ** u + z ** u) ** (1 / u); g = k ** (1 - u) * np.sqrt((x ** (u - 1) / ea) ** 2 + (y ** (u - 1) / eb) ** 2 + (z ** (u - 1) / ec) ** 2)
        d = np.maximum((k - 1) / np.maximum(g, 1e-3), -.2); return smax(d, np.where(son, c, -.2), .003) if duz else d
    def _i(s, par): w = 1 if s.par[-1] > s.par[0] else -1; return np.interp(par * w, s.par * w, np.arange(len(s.par)))
    def yuzey(s, par, aci, dis=0.):
        """aci derece: 0 +b yonu, 90 +a yonu, 180 -b, -90 -a. dis: yuzeyden disari kaydirma"""
        f = np.array([s._i(par)]); t = np.radians(aci); a, b = np.sin(t), np.cos(t); E = s.ara(s.E, f)[0]; u = s.ara(s.U, f)[0]; k = ((abs(a) / (E[0] if a > 0 else E[1])) ** u + (abs(b) / (E[2] if b > 0 else E[3])) ** u) ** (1 / u); r = 1 / k + dis
        return s.ara(s.C, f)[0] + r * (a * s.ara(s.A, f)[0] + b * s.ara(s.B, f)[0])
    def kesis(s, par, x, yon, ic=0.):
        """govde icin: verilen yatay x'te on (yon=+1) ya da arka (yon=-1) yuzey noktasi; ic: yuzeyden iceri gomme"""
        f = np.array([s._i(par)]); E = s.ara(s.E, f)[0]; u = s.ara(s.U, f)[0]; e = E[2] if yon > 0 else E[3]; b = e * (1 - min(abs(x) / E[0], .995) ** u) ** (1 / u); return s.ara(s.C, f)[0] + x * s.ara(s.A, f)[0] + yon * (b - ic) * s.ara(s.B, f)[0]

class Yumru:
    """elipsoit. R: sutunlari yerel eksenler"""
    def __init__(s, c, r, R=None): s.c = np.asarray(c, float); s.r = np.asarray(r, float); s.R = np.eye(3) if R is None else np.asarray(R); e = np.abs(s.R) @ s.r; s.lo, s.hi = s.c - e, s.c + e
    def d(s, p): q = (p - s.c) @ s.R; a = np.linalg.norm(q / s.r, axis=1); return a * (a - 1) / np.maximum(np.linalg.norm(q / s.r ** 2, axis=1), 1e-6)

def don(x=0, y=0, z=0):
    """derece; R = Rz Ry Rx"""
    x, y, z = np.radians([x, y, z]); cx, sx, cy, sy, cz, sz = np.cos(x), np.sin(x), np.cos(y), np.sin(y), np.cos(z), np.sin(z)
    return np.array([[cz, -sz, 0], [sz, cz, 0], [0, 0, 1]]) @ np.array([[cy, 0, sy], [0, 1, 0], [-sy, 0, cy]]) @ np.array([[1, 0, 0], [0, cx, -sx], [0, sx, cx]])

class Alan:
    """p noktalarindaki alan degeri F (icerisi eksi)"""
    def __init__(s, p): s.p = p; s.F = np.full(len(p), UZAK)
    def _sec(s, lo, hi, pay): p = s.p; return np.nonzero((p[:, 0] > lo[0]-pay) & (p[:, 0] < hi[0]+pay) & (p[:, 1] > lo[1]-pay) & (p[:, 1] < hi[1]+pay) & (p[:, 2] > lo[2]-pay) & (p[:, 2] < hi[2]+pay))[0]
    def ekle(s, sekil, k=.012, pay=.03):
        L = sekil if isinstance(sekil, (list, tuple)) else [sekil]
        for q in L:
            i = s._sec(q.lo, q.hi, k + pay)
            if len(i): s.F[i] = smin(s.F[i], q.d(s.p[i]), k)
        return s
    def grup(s, L, ki, k, pay=.03):
        """L parcalarini once kendi aralarinda ki ile kaynatir, sonra govdeye k ile"""
        g = Alan(s.p); g.ekle(L, ki, pay + k); s.F = smin(s.F, g.F, k); return s
    def oy(s, sekil, k=.01):
        i = s._sec(sekil.lo, sekil.hi, k + .02)
        if len(i): s.F[i] = smax(s.F[i], -sekil.d(s.p[i]), k)
        return s
    def kabart(s, K, r, h, sert=0., us=2.):
        """K cizgisi boyunca yuzeyi h kadar kabartir (h<0 oluk). r, h tek sayi ya da nokta basina. sert: 0 yumusak tepe, .5 duz tepeli yastik"""
        K = np.asarray(K, float).reshape(-1, 3); m = len(K); r = np.broadcast_to(np.asarray(r, float), m); h = np.broadcast_to(np.asarray(h, float), m)
        if m == 1:
            i = s._sec(K[0], K[0], r[0]); q = np.linalg.norm(s.p[i] - K[0], axis=1) / r[0]; H = h[0]
        else:
            B = Boru(K, np.c_[r, r]); i = s._sec(B.lo, B.hi, 0)
            if not len(i): return s
            f = B.yer(s.p[i]); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(K, axis=0), axis=1))]; H = B.ara(yay(L, h, np.linspace(0, L[-1], len(B.C)))[:, 0], f); q = np.linalg.norm(s.p[i] - B.ara(B.C, f), axis=1) / B.ara(B.E[:, 0], f)
        q = np.clip((np.minimum(q, 1) - sert) / (1 - sert), 0, 1); s.F[i] -= H * (1 - q ** us) ** 2; return s

def izgara(kur, lo, hi, m, h0=.008, bant=3.):
    """kur(p)->F. Once kaba izgara, sonra yalniz yuzey cevresi ince hesaplanir. Doner: dolu ince alan, baslangic, aralik. x=0 ayna duzlemi izgarada durur"""
    lo = np.asarray(lo, float); n = np.ceil((np.asarray(hi) - lo) / h0).astype(int) + 1; g = np.stack(np.meshgrid(*[lo[i] + h0 * np.arange(n[i]) for i in range(3)], indexing='ij'), -1).reshape(-1, 3); F = kur(g).reshape(n); h = h0 / m
    if m == 1: return F.astype(np.float32), lo, h0
    ofs = np.arange(m) - (m // 2); N = n * m; D = np.repeat(np.repeat(np.repeat(np.where(F > 0, bant * h, -bant * h).astype(np.float32), m, 0), m, 1), m, 2); ak = np.argwhere(np.abs(F) < h0 * 1.1 + bant * h)
    o = np.stack(np.meshgrid(ofs, ofs, ofs, indexing='ij'), -1).reshape(-1, 3); ak = ak[np.argsort(ak[:, 2], kind='stable')]; dl = max(4000, 600000 // m ** 3)          # z'ye gore dilim dilim: bellek az kalsin
    for a in range(0, len(ak), dl):
        q = (ak[a:a+dl, None] * m + o[None]).reshape(-1, 3); d = kur(lo + q * h); j = q + m // 2; D[j[:, 0], j[:, 1], j[:, 2]] = np.clip(d, -bant * h, bant * h)
    return D, lo - h * (m // 2), h
def bulanik(D, tur, x0):
    """alani yumusatir. x0: x=0 duzleminin sira no'su (ayna)"""
    for _ in range(tur):
        for a in range(3):
            G = D.copy(); c, l, r = [slice(None)] * 3, [slice(None)] * 3, [slice(None)] * 3; c[a], l[a], r[a] = slice(1, -1), slice(0, -2), slice(2, None); G[tuple(c)] = .5 * D[tuple(c)] + .25 * (D[tuple(l)] + D[tuple(r)]); D = G
        for k in range(1, x0 + 1): D[x0 - k] = D[x0 + k]
    return D
