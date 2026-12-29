# -*- coding: utf-8 -*-
"""Hayvan formu: parcalar uzaklik alani (SDF) olarak yazilir, her birinin birlesim yumusakligi ayri verilir. Bas -Y, yukari +Z, H = cidago = 1.

    A = Alan((hx, y0, y1, z1), dx)                     # +X yarisi hesaplanir, ayna kendiliginden
    A.ekle(et(K, ra, rb), k)                           # egri boyunca oval kesitli et: govde, bacak, kuyruk, tutam
    A.ekle(yumru(c, r, don), k)                        # donuk elipsoit: omuz, uyluk, yanak
    A.oy(parca, k)                                     # cikar: goz acikligi, kulak ici
    o = A.ag('tilki')                                  # kapali ag
k: birlesimde eriyen genislik. Kucuk k = kutle ayri okunur, buyuk k = hamur."""
import sys, os
for y in ((__import__('os').environ.get('KODLA_SKILLS') or str(__import__('pathlib').Path(__file__).resolve().parents[2]))+'/kodla-sculpt/scripts',):
    if y not in sys.path: sys.path.insert(0, y)
import bpy, numpy as np, openvdb
from mathutils import Euler, Vector
from heykel import egri, Heykel
V3 = lambda *a: np.array(a if len(a) == 3 else a[0], float)
def bir(a): a = np.asarray(a, float); return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-12)
def sm(x, a=0., b=1.): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def smin(a, b, k):
    if k <= 0: return np.minimum(a, b)
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)

class Parca:
    """f(p)->uzaklik, lo/hi kutu"""
    def __init__(s, f, lo, hi): s.f, s.lo, s.hi, s.tutam = f, V3(lo), V3(hi), None
    def __call__(s, p): return s.f(p)
def yumru(c, r, don=(0, 0, 0)):
    """Donuk elipsoit. don: derece (x, y, z). +x: ust ucu -Y'ye... isaretini gorselde dogrula."""
    c = V3(c); r = np.ones(3) * r; M = np.array(Euler(np.radians(don)).to_matrix()); R = np.sqrt(((M * r) ** 2).sum(1))
    def f(p): q = (p - c) @ M; k0 = np.linalg.norm(q / r, axis=1); return k0 * (k0 - 1) / np.maximum(np.linalg.norm(q / r ** 2, axis=1), 1e-6)
    return Parca(f, c - R, c + R)
def et(K, ra, rb=None, yan=(1, 0, 0), n=28, uc=1.):
    """K egrisi boyunca oval kesit: ra 'yan' yonunde yari en, rb ona dik yari kalinlik (verilmezse yuvarlak). yan: tek yon ya da nokta basina yon (kivrilan tutam). uc: uclarin uzunluguna carpi."""
    K = np.asarray(K, float); ra = np.broadcast_to(np.asarray(ra, float), len(K)); rb = ra if rb is None else np.broadcast_to(np.asarray(rb, float), len(K))
    Q = egri(np.c_[K, ra, rb], n + 1); P, A, B = Q[:, :3], np.maximum(Q[:, 3], .002), np.maximum(Q[:, 4], .002)
    T = bir(np.gradient(P, axis=0)); yan = np.asarray(yan, float); yan = egri(yan, n + 1) if yan.ndim == 2 else np.tile(yan, (n + 1, 1)); U = bir(yan - T * (T * yan).sum(1)[:, None]); W = np.cross(T, U); E = P[1:] - P[:-1]; L = (E * E).sum(1)
    def f(p):
        en = np.full(len(p), 1e9); j = np.zeros(len(p), int); t = np.zeros(len(p))
        for i in range(n):
            u = np.clip(((p - P[i]) @ E[i]) / L[i], 0, 1); d = ((p - P[i] - u[:, None] * E[i]) ** 2).sum(1); g = d < en; en[g] = d[g]; j[g] = i; t[g] = u[g]
        m = lambda X: X[j] * (1 - t)[:, None] + X[j + 1] * t[:, None]; v = p - m(P); a = A[j] * (1 - t) + A[j + 1] * t; b = B[j] * (1 - t) + B[j + 1] * t; c = np.minimum(a, b) * uc
        q = np.c_[(v * m(U)).sum(1), (v * m(W)).sum(1), (v * m(T)).sum(1)]; r = np.c_[a, b, c]; k0 = np.linalg.norm(q / r, axis=1); return k0 * (k0 - 1) / np.maximum(np.linalg.norm(q / r ** 2, axis=1), 1e-6)
    y = np.maximum(A, B)[:, None] * max(1, uc); return Parca(f, (P - y).min(0), (P + y).max(0))

class Alan:
    def __init__(s, kutu, dx, pay=.12):
        """kutu: (x yarisi, y0, y1, z1). dx: voksel. pay: birlesimlerin bakacagi en uzak mesafe (k'dan buyuk)."""
        s.dx, s.pay = dx, pay; s.lo = V3(0, kutu[1], -6 * dx); hi = V3(kutu[0], kutu[2], kutu[3]); s.n = np.ceil((hi - s.lo) / dx).astype(int) + 1; s.D = np.full(s.n, pay, np.float32)
        print('alan %s = %.1f M nokta' % (s.n, s.n.prod() / 1e6), flush=True)
    def _bolge(s, p, k):
        a = np.floor((p.lo - s.pay - k - s.lo) / s.dx).astype(int).clip(0); b = (np.ceil((p.hi + s.pay + k - s.lo) / s.dx).astype(int) + 1).clip(0); b = np.minimum(b, s.n); return a, b
    def _uygula(s, p, k, is_, m=16):
        """m^3'luk bloklarla gezer; parcanin degemeyecegi bloklari ortasindan sorup atlar."""
        a, b = s._bolge(p, k)
        if (b <= a).any(): return
        ayna = is_ == 'ekle' and p.lo[0] < k and p.hi[0] > .001 and abs(p.lo[0] + p.hi[0]) > 1e-3; f = lambda q: np.minimum(p(q), s.pay)
        R = [np.arange(a[i], b[i], m) for i in range(3)]; bl = np.stack(np.meshgrid(*R, indexing='ij'), -1).reshape(-1, 3); c = s.lo + (bl + m / 2) * s.dx; dc = p(c)
        if ayna: dc = np.minimum(dc, p(c * [-1, 1, 1]))
        for (x, y, z) in bl[.6 * dc < s.pay + k + m * s.dx * .9]:
            S = (slice(x, min(x + m, b[0])), slice(y, min(y + m, b[1])), slice(z, min(z + m, b[2]))); D = s.D[S]
            if D.max() < -.16 or (is_ == 'oy' and D.min() > k + 5 * s.dx): continue
            g = np.stack(np.meshgrid(*[s.lo[i] + s.dx * np.arange(S[i].start, S[i].stop) for i in range(3)], indexing='ij'), -1).reshape(-1, 3); d = f(g); D0 = D.reshape(-1).astype(float)
            if ayna: d = smin(d, f(g * [-1, 1, 1]), k)                                       # orta cizgiyi asan yan parca: aynasiyla yumusak birlesir, dikis kalmaz
            s.D[S] = np.minimum(smin(D0, d, k) if is_ == 'ekle' else -smin(-D0, d, k), s.pay).reshape(D.shape)
    def ekle(s, p, k=.04): s._uygula(p, k, 'ekle'); return p
    def oy(s, p, k=.01): s._uygula(p, k, 'oy'); return p
    def duzle(s, z=0.):
        """z'nin altini kes: pati tabani"""
        i = s.lo[2] + s.dx * np.arange(s.n[2]); s.D = np.maximum(s.D, (z - i)[None, None].astype(np.float32))
    def ag(s, ad):
        b = 4 * s.dx; D = np.concatenate([s.D[:0:-1], s.D]).clip(-b, b); D[0] = D[-1] = b; D[:, 0] = D[:, -1] = b; D[:, :, 0] = D[:, :, -1] = b; G = openvdb.FloatGrid(float(b)); G.copyFromArray(D); v, q = G.convertToQuads(isovalue=0); v = v * s.dx + s.lo - [(s.n[0] - 1) * s.dx, 0, 0]
        me = bpy.data.meshes.new(ad); me.vertices.add(len(v)); me.vertices.foreach_set('co', v.astype(np.float32).ravel()); me.loops.add(len(q) * 4); me.polygons.add(len(q)); me.loops.foreach_set('vertex_index', q[:, ::-1].astype(np.int32).ravel()); me.polygons.foreach_set('loop_start', np.arange(len(q), dtype=np.int32) * 4); me.update(calc_edges=True); me.validate(); disa_cevir(me)
        o = bpy.data.objects.new(ad, me); bpy.context.scene.collection.objects.link(o); me.polygons.foreach_set('use_smooth', np.ones(len(q), bool)); print(ad, len(v), 'nokta', flush=True); return o

# ---- hayvan parcalari
def tutam(kok, uc, en, n, kal=.55, kiv=0., kabar=.12, kok_en=.62):
    """Kurk tutami: yaprak bicimli, uc sivri. kok: yuzeyin ICINDE, uc: disarida. en: en genis yeri. n: tutamin yassi yuzunun baktigi yon.
    kal: kalinlik/en. kiv: yana S kivrim, kabar: n yonunde bombe (ikisi de boya oran)."""
    a, b = V3(kok), V3(uc); L = np.linalg.norm(b - a); y = (b - a) / L; n = V3(n); n = bir(n - y * (n @ y)); s = np.cross(n, y); t = np.array([0, .2, .42, .68, .88, 1.])
    K = a + np.outer(t * L, y) + np.outer(kabar * L * np.sin(np.pi * t), n) + np.outer(kiv * L * np.sin(np.pi * t * 1.35), s); w = en / 2 * np.array([kok_en, .9, 1., .72, .36, .03]); p = et(K, w, w * kal, yan=s, n=22); p.tutam = (K, w, w * kal, s); return p      # tutam: oyun agi ayni olcuden kurulur (oyun.tutam_kaynak)
def goz_yeri(A, c, R, bak, ust=.62, alt=.60, gen=1.05, egim=12, et_=1.17, k=.03, derin=.15):
    """Goz yuvasi + kapak: kurenin ustune et sarar, badem acar. ust/alt/gen: acikligin R'ye orani. egim: dis kose yukari (derece; av hayvaninda 0, tilki ve kedide 8; 14 kizgin durur). Goz kuresi ayri konur (sahne.goz(c, R, bak))."""
    c, bak = V3(c), bir(bak); u = bir(np.cross((0, 0, 1), bak)); w = np.cross(bak, u); tg = np.tan(np.radians(egim)); A.ekle(yumru(c, R * et_), k)
    def f(p):
        q = p - c; a = (q @ u) / R; b = (q @ w) / R - tg * a; e = 1 - (a / gen) ** 2; eg = np.sqrt(1 + (2 * a / gen ** 2 * .6) ** 2); return R * np.maximum(np.maximum(b - ust * e, -alt * e - b) / eg, derin - (q @ bak) / R)
    A.oy(Parca(f, c - 1.7 * R, c + 1.7 * R), .12 * R)
    return lambda p: f(p) / R                                                                # boyada kapak kenari: |deger| kucuk
def pati(A, bilek, r, boy=1.45, parmak=4, k=.030, aci=0):
    """Dort parmakli pati. bilek: ayak bileginin ekseni (x, y, yukseklik); r: pati yari eni. Tabani A.duzle() keser."""
    x, y, z = bilek; c, s = np.cos(np.radians(aci)), np.sin(np.radians(aci)); D = lambda a, b, h: V3(x + a * c + b * s, y - b * c + a * s, h)
    A.ekle(yumru(D(0, .45 * r, .62 * r), (.92 * r, 1.05 * r, .72 * r)), k)
    for i in range(parmak):
        t = (i - (parmak - 1) / 2) / ((parmak - 1) / 2); o = 1 - .22 * abs(t); A.ekle(et([D(.50 * r * t, .55 * r, .50 * r), D(.70 * r * t, boy * r * o, .36 * r)], [.34 * r, .33 * r], [.42 * r, .40 * r], n=8), .16 * r)
def kulak(A, kok, uc, en, kal, yuz, k=.04, oyuk=.62, one=.5, uclu=.10):
    """Ucgen kulak: yuz = ic yuzunun baktigi yon. en: kokteki yari en. Ic yuz oyulur. uclu: uc yuvarlakligi (en'e oran)."""
    a, b = V3(kok), V3(uc); y = b - a; n = V3(yuz); n = bir(n - y * (n @ y) / (y @ y)); s = np.cross(n, bir(y)); t = np.array([0, .3, .65, 1.])
    w = en * np.array([.92, 1., .66, uclu]); K = a + np.outer(t, y) - np.outer(np.sin(np.pi * t) * .05 * np.linalg.norm(y), n); A.ekle(et(K, w, kal * np.array([1.2, 1., .75, .35]), yan=s), k)
    t = np.array([.24, .45, .7, .93]); w = en * oyuk * np.array([.75, .95, .62, .06]); A.oy(et(a + np.outer(t, y) + n * kal * (1 + one * .4), w, kal * np.array([.9, 1.1, .9, .4]), yan=s, uc=.6), .015)
def tek_parca(o):
    """En buyuk parca disindakileri siler; yerlerini yazar (kopuk tutam ucu, ic bosluk)."""
    import bmesh
    bm = bmesh.new(); bm.from_mesh(o.data); kal = set(bm.verts); L = []
    while kal:
        s = [kal.pop()]; a = [s[0]]
        while s:
            for e in s.pop().link_edges:
                for v in e.verts:
                    if v in kal: kal.discard(v); s.append(v); a.append(v)
        L.append(a)
    L.sort(key=len); [(print('kopuk parca silindi:', len(a), 'nokta', tuple(round(c, 3) for c in a[0].co)), bmesh.ops.delete(bm, geom=a, context='VERTS')) for a in L[:-1]]; bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-6); bm.to_mesh(o.data); bm.free(); return o
def firca_kuyruk(A, K, R, sira=((.16, .56, 0), (.34, .74, 1), (.52, .90, 0), (.68, 1.0, 1)), adet=6, en=1.05, tas=1.24, k=.02, burgu=0.):
    """Tuylu kuyruk: once govde borusu, sonra cevresini saran uzun tutam siralari (bas_t, uc_t, yarim adim kaydir). K: egri, R: yaricaplar. adet: cevredeki tutam (cift).
    en: tutam eni / o yerdeki yaricap. tas: ucun yaricapa gore disari cikmasi. Uc nokta egrinin ucunda birlesir."""
    K = np.asarray(K, float); R = np.asarray(R, float); A.ekle(et(K, R * .86, n=60), .06); Q = egri(np.c_[K, R], 201); T = bir(np.gradient(Q[:, :3], axis=0)); X = V3(1, 0, 0); at = lambda M, t: M[int(round(np.clip(t, 0, 1) * 200))]
    for a, b, kay in sira:
        for i in range(adet):
            th = np.radians(90 - (i + .5 * kay) * 360 / adet); c, s_ = np.cos(th), np.sin(th)
            if c < -1e-6: continue                                                           # -X yarisi aynadan gelir
            P, W, U = [], [], []
            for u in (0, .22, .48, .75, 1.):
                t = a + (b - a) * u; q = at(Q, t); y = np.cross(at(T, t), X); y = y * np.sign(y[2] if abs(y[2]) > .2 else -y[1]); ro = q[3] * (.62 + (tas - .62) * u ** 1.6) if b < .99 else q[3] * (.62 + .25 * np.sin(np.pi * u)) * (1 - u ** 4)
                t2 = th + burgu * u; d = np.cos(t2) * X + np.sin(t2) * y; P.append(q[:3] + d * ro); U.append(-np.sin(t2) * X + np.cos(t2) * y); W.append(at(Q, a + (b - a) * min(u, .6))[3] * en / 2)
            W = np.array(W) * [.55, .95, 1., .66, .03]; A.ekle(et(P, W, W * .62, yan=np.array(U), n=22), k)
def disa_cevir(me):
    """Isaretli hacim eksiyse yuzleri cevirir. Ters agda kil/tutam iceri basar, retopoloji 'forma ters bakiyor' der."""
    n = len(me.polygons); c = np.empty(n * 3); m = np.empty(n * 3); a = np.empty(n); me.polygons.foreach_get('center', c); me.polygons.foreach_get('normal', m); me.polygons.foreach_get('area', a); h = float(((c * m).reshape(-1, 3).sum(1) * a).sum())
    if h < 0: me.flip_normals(); print('yuzler disa cevrildi')
