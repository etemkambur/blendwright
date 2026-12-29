# -*- coding: utf-8 -*-
"""Kapali kabuk parca: tuy, gaga, kanat yapragi, bacak. Tek olcu fonksiyonundan uc yogunluk: LOD0, LOD1, pisirme kaynagi (yogun).

    Y = lambda t, f: nokta            # t: boy 0..1, f: kesit acisi (dizi alir); kabarti yalniz yogunda
    k = Kabuk('Tuy1.L', Y, sira=6, kesit=6, renk=lambda t, f, P: C)
    ag([k, ...], 'X', kip)            # kip 0: LOD0 (2 kat), 1: LOD1, 2: yogun
Iki ucu kapali. Dikis f=0 cizgisinde. Kose basina 'kr' (parca, sira, kesit) numarasi yazilir: LOD1, UV'sini LOD0'dan numarayla alir (uv_ver)."""
import bpy, bmesh, numpy as np
V3 = lambda *a: np.array(a if len(a) == 3 else a[0], float)
def bir(a): a = np.asarray(a, float); return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1e-12)
def ara(x, X, Y): return np.interp(x, X, Y)
def yumusak(x, X, Y):
    """Noktalardan gecen yumusak egri (monoton Hermite): tuy eni, kanat eni."""
    X, Y = np.asarray(X, float), np.asarray(Y, float); d = np.diff(Y) / np.diff(X); m = np.r_[d[0], [0 if a * b <= 0 else 2 * a * b / (a + b) for a, b in zip(d, d[1:])], d[-1]]; x = np.clip(x, X[0], X[-1]); i = np.clip(np.searchsorted(X, x, side='right') - 1, 0, len(X) - 2); h = X[i + 1] - X[i]; t = (x - X[i]) / h
    return (2 * t ** 3 - 3 * t ** 2 + 1) * Y[i] + (t ** 3 - 2 * t ** 2 + t) * h * m[i] + (-2 * t ** 3 + 3 * t ** 2) * Y[i + 1] + (t ** 3 - t ** 2) * h * m[i + 1]
class Kabuk:
    def __init__(s, ad, yer, sira=6, kesit=6, renk=None, kabarti=None, sik=(48, 64), uc=0.):
        """yer(t, f, ek)->n x 3. ek: yuzeyin disina kabarti (yalniz yogunda, kabarti(t, f)). sira, kesit: LOD1 sayilari.
        uc: 0 esit aralik .. ~.8 siralar iki uca sikisir. Yuvarlak ya da kut uclu parcada (tuy, gaga) esit aralik ucu koseli birakir; once bunu ac, sonra sayiyi artir."""
        s.ad, s.yer, s.sira, s.kesit, s.renk, s.kabarti, s.sik, s.uc = ad, yer, sira, kesit, renk, kabarti, sik, uc
def egri_kabuk(K, w, h, yan, us=1.):
    """K egrisi boyunca elips kesit. w: 'yan' yonunde yari en, h: kalinlik (t'nin fonksiyonu). us<1 kesit koselenir."""
    from heykel import egri
    Q = egri(np.asarray(K, float), 101); T = bir(np.gradient(Q, axis=0)); U = bir(V3(yan) - T * (T @ V3(yan))[:, None]); N = np.cross(T, U); al = lambda M, t: np.stack([np.interp(t * 100, np.arange(101), M[:, c]) for c in range(3)], -1)
    def yer(t, f, ek=0.): c, z = np.cos(f), np.sin(f); return al(Q, t) + al(U, t) * ((w(t) + ek * np.abs(c)) * np.sign(c) * np.abs(c) ** us)[:, None] + al(N, t) * ((h(t) + ek) * np.sign(z) * np.abs(z) ** us)[:, None]
    return yer
def aynala(k):
    r = Kabuk(k.ad[:-1] + 'R', lambda t, f, ek=0.: k.yer(t, f, ek) * [-1, 1, 1], k.sira, k.kesit, (lambda t, f, P: k.renk(t, f, P * [-1, 1, 1])) if k.renk else None, k.kabarti, k.sik, k.uc); return r
def ag(L, ad, kip, S=1.):
    """Parcalari tek nesnede toplar. Nokta niteligi 'parca': 1.. (0 govdeye kalir)."""
    bm = bmesh.new(); pk = bm.verts.layers.int.new('parca'); kr = bm.loops.layers.int.new('kr'); rn = bm.verts.layers.float_color.new('Renk')
    for no, k in enumerate(L, 1):
        n, m = ((2 * k.sira, 2 * k.kesit), (k.sira, k.kesit), k.sik)[kip]; ad_ = 2 if kip == 1 else 1
        # uclar kutup: ilk ve son sira tek nokta
        t = np.arange(1, n) / n; t = np.repeat(t - k.uc * np.sin(2 * np.pi * t) / (2 * np.pi), m); f = np.tile(np.arange(m) * 2 * np.pi / m, n - 1); ek = k.kabarti(t, f) if kip == 2 and k.kabarti else 0.
        P = k.yer(t, f, ek); u = k.yer(np.array([0., 1.]), np.zeros(2)); C = k.renk(np.r_[t, 0, 1], np.r_[f, 0, 0], np.vstack([P, u])) if k.renk else np.ones((len(P) + 2, 3)) * .5
        V = [bm.verts.new(p * S) for p in np.vstack([P, u])]
        for v, c in zip(V, C): v[pk] = no; v[rn] = (*c, 1)
        g = lambda i, j: V[(i - 1) * m + j % m]; Y = []
        for j in range(m):
            Y.append(([V[-2], g(1, j + 1), g(1, j)], [(0, j + .5), (1, j + 1), (1, j)])); Y.append(([V[-1], g(n - 1, j), g(n - 1, j + 1)], [(n, j + .5), (n - 1, j), (n - 1, j + 1)]))
            Y += [([g(i, j), g(i, j + 1), g(i + 1, j + 1), g(i + 1, j)], [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]) for i in range(1, n - 1)]
        hac = sum(np.dot(np.cross(np.array(a[0].co), np.array(a[1].co)), np.array(a[2].co)) + (np.dot(np.cross(np.array(a[0].co), np.array(a[2].co)), np.array(a[3].co)) if len(a) == 4 else 0) for a, _ in Y)
        for a, q in Y:
            if hac < 0: a, q = a[::-1], q[::-1]
            F = bm.faces.new(a); F.smooth = True
            for l, (i, j) in zip(F.loops, q): l[kr] = no * 1000000 + int(i * ad_) * 1000 + int(j * ad_ * 2)
        for i in range(1, n - 1): bm.edges.get((g(i, 0), g(i + 1, 0))).seam = True
        bm.edges.get((V[-2], g(1, 0))).seam = True; bm.edges.get((V[-1], g(n - 1, 0))).seam = True
    bm.normal_update(); me = bpy.data.meshes.new(ad); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(ad, me); bpy.context.scene.collection.objects.link(o); return o
def kr_oku(o): a = np.empty(len(o.data.loops), np.int32); o.data.attributes['kr'].data.foreach_get('value', a); return a
def uv_ver(lod0, lod1):
    """Kabuk parcalarda UV: ayni (parca, sira, kesit) numarali koseden. Kutup kosesi komsu iki kesitin ortasindan."""
    a, b = kr_oku(lod0), kr_oku(lod1); U = np.empty(len(a) * 2, np.float32); lod0.data.uv_layers.active.data.foreach_get('uv', U); U = U.reshape(-1, 2); D = {}
    for k, u in zip(a, U): D.setdefault(int(k), []).append(u)
    if not lod1.data.uv_layers: lod1.data.uv_layers.new(name='UVMap')
    W = np.zeros((len(b), 2), np.float32); lod1.data.uv_layers.active.data.foreach_get('uv', W.ravel()); W = W.copy(); X = np.empty(len(b) * 2, np.float32); lod1.data.uv_layers.active.data.foreach_get('uv', X); W = X.reshape(-1, 2); eks = 0
    for i, k in enumerate(b):
        k = int(k)
        if k == 0: continue
        u = D.get(k) or [x for d in (-1, 1) for x in D.get(k + d, [])]
        if not u: eks += 1; continue
        W[i] = np.mean(u, 0)
    lod1.data.uv_layers.active.data.foreach_set('uv', W.astype(np.float32).ravel()); print('kabuk UV, eksik kose', eks); assert not eks
def dagit(o, D):
    """Parcalari pisirme icin birbirinden uzaklastirir: D[parca] kaydirma. Geri almak icin -D."""
    n = len(o.data.vertices); P = np.empty(n * 3); o.data.vertices.foreach_get('co', P); a = np.empty(n, np.int32); o.data.attributes['parca'].data.foreach_get('value', a); o.data.vertices.foreach_set('co', (P.reshape(-1, 3) + D[a]).ravel()); o.data.update()
